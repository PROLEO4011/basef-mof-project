"""
Functional Group Screening — Al-soc-E12
========================================
Takes the assembled E12 MOF and substitutes phenyl-ring H atoms
with 14 different functional groups. Re-runs MC porosity + Chahine
analysis for each to find which group improves H2 storage.

Groups: H (baseline), NH2, OH, NO2, CH3, CF3, F, Cl, Br, I, COOH, OMe, SO3H, CN
"""
import os, sys, time, warnings, csv, copy
import numpy as np
warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")

from pymatgen.core import Structure, Lattice
from pymatgen.core.periodic_table import Element

BASE = os.path.dirname(os.path.abspath(__file__))
INPUT_CIF = os.path.join(BASE, "htcs_E12_scaled.cif")
OUTPUT_CSV = os.path.join(BASE, "E12_functional_group_screening.csv")

# ─── Chahine Parameters ───
CHAHINE_SLOPE = 2.28e-3
MAX_UPTAKE = 25.0
RHO_H2_GAS = 39.4
PROBE_RADIUS = 1.45
MC_SAMPLES = 300000
SHELL = 0.5

VDW = {
    "H": 1.20, "C": 1.70, "N": 1.55, "O": 1.52,
    "F": 1.47, "S": 1.80, "Al": 1.84, "Si": 2.10,
    "Cl": 1.75, "Br": 1.85, "I": 1.98, "P": 1.80,
    "B": 1.92, "Zn": 1.39, "Cu": 1.40, "Fe": 1.52,
}

# ─── Functional Group Definitions ───
# Each group: list of (element, offset_vector_angstroms) relative to the H->C bond direction
# The first atom replaces the H; subsequent atoms are added along/around that direction
FUNCTIONAL_GROUPS = {
    "H":     None,  # Baseline — no modification
    "F":     [("F", 0.0)],                      # Replace H with F
    "Cl":    [("Cl", 0.35)],                     # Replace H with Cl (larger)
    "Br":    [("Br", 0.50)],                     # Replace H with Br
    "I":     [("I",  0.70)],                     # Replace H with I
    "OH":    [("O", 0.0), ("H", 0.97)],          # -OH group
    "NH2":   [("N", 0.0), ("H", 1.01), ("H", 1.01)],  # -NH2 group
    "CH3":   [("C", 0.0), ("H", 1.09), ("H", 1.09), ("H", 1.09)],  # -CH3
    "NO2":   [("N", 0.0), ("O", 1.22), ("O", 1.22)],   # -NO2
    "CN":    [("C", 0.0), ("N", 1.16)],          # -CN (cyano)
    "CF3":   [("C", 0.0), ("F", 1.33), ("F", 1.33), ("F", 1.33)],  # -CF3
    "COOH":  [("C", 0.0), ("O", 1.23), ("O", 1.36), ("H", 0.97)],  # -COOH
    "OMe":   [("O", 0.0), ("C", 1.43), ("H", 1.09), ("H", 1.09), ("H", 1.09)],  # -OCH3
    "SO3H":  [("S", 0.0), ("O", 1.46), ("O", 1.46), ("O", 1.46), ("H", 0.97)],  # -SO3H
}

def find_phenyl_H_indices(struct):
    """Find H atoms bonded to C atoms in organic linker (phenyl ring H)."""
    h_indices = []
    c_indices = []
    for i, site in enumerate(struct):
        if str(site.specie) == "H":
            h_indices.append(i)
        elif str(site.specie) == "C":
            c_indices.append(i)

    # For each H, find the nearest C — these are phenyl C-H bonds
    phenyl_h = []
    for h_idx in h_indices:
        h_pos = struct[h_idx].frac_coords
        min_dist = 1e10
        nearest_c = -1
        for c_idx in c_indices:
            c_pos = struct[c_idx].frac_coords
            delta = h_pos - c_pos
            delta -= np.round(delta)
            cart = struct.lattice.get_cartesian_coords(delta)
            dist = np.linalg.norm(cart)
            if dist < min_dist:
                min_dist = dist
                nearest_c = c_idx
        if min_dist < 1.3:  # Typical C-H bond ~1.09 Å
            phenyl_h.append((h_idx, nearest_c, min_dist))

    return phenyl_h


def add_functional_group(struct, fg_name, fg_def, phenyl_h_data, max_substitutions=None):
    """
    Substitute phenyl H atoms with the functional group.
    max_substitutions: how many H atoms to replace (None = all suitable ones, but we limit to keep it reasonable)
    """
    if fg_def is None:
        return struct.copy()  # Baseline — return unchanged

    new_struct = struct.copy()
    lattice = new_struct.lattice

    # Limit substitutions to avoid overcrowding
    # For soc topology with biphenyl, there are many H on linkers
    # We substitute ~25% of phenyl H for a realistic functionalization
    n_sub = max_substitutions or max(1, len(phenyl_h_data) // 4)
    # Pick evenly spaced H atoms for uniform distribution
    step = max(1, len(phenyl_h_data) // n_sub)
    selected = phenyl_h_data[::step][:n_sub]

    sites_to_remove = []
    sites_to_add = []

    for h_idx, c_idx, ch_dist in selected:
        h_cart = lattice.get_cartesian_coords(new_struct[h_idx].frac_coords)
        c_cart = lattice.get_cartesian_coords(new_struct[c_idx].frac_coords)

        # Direction: C -> H (outward from ring)
        direction = h_cart - c_cart
        delta_frac = new_struct[h_idx].frac_coords - new_struct[c_idx].frac_coords
        delta_frac -= np.round(delta_frac)
        direction = lattice.get_cartesian_coords(delta_frac)
        dist = np.linalg.norm(direction)
        if dist < 0.01:
            continue
        unit_dir = direction / dist

        # Generate perpendicular vectors for multi-atom groups
        if abs(unit_dir[0]) < 0.9:
            perp1 = np.cross(unit_dir, [1, 0, 0])
        else:
            perp1 = np.cross(unit_dir, [0, 1, 0])
        perp1 /= np.linalg.norm(perp1)
        perp2 = np.cross(unit_dir, perp1)
        perp2 /= np.linalg.norm(perp2)

        # Mark H for removal
        sites_to_remove.append(h_idx)

        # Place the first atom of the group where H was
        # (with adjusted bond length based on the new element)
        first_elem = fg_def[0][0]
        # Typical bond lengths C-X
        bond_lengths = {"F": 1.35, "Cl": 1.77, "Br": 1.91, "I": 2.10,
                        "O": 1.36, "N": 1.47, "C": 1.54, "S": 1.78}
        bl = bond_lengths.get(first_elem, 1.50)
        first_pos = c_cart + unit_dir * bl
        first_frac = lattice.get_fractional_coords(first_pos)
        sites_to_add.append((first_elem, first_frac))

        # Place additional atoms in the group
        if len(fg_def) > 1:
            angles = np.linspace(0, 2 * np.pi, len(fg_def) - 1, endpoint=False)
            for k, (elem, bond_len) in enumerate(fg_def[1:]):
                # Tetrahedral-ish arrangement
                theta = angles[k]
                offset = (unit_dir * bond_len * 0.5 +
                          perp1 * bond_len * 0.7 * np.cos(theta) +
                          perp2 * bond_len * 0.7 * np.sin(theta))
                pos = first_pos + offset
                frac = lattice.get_fractional_coords(pos)
                sites_to_add.append((elem, frac))

    # Remove H atoms (in reverse order to preserve indices)
    for idx in sorted(sites_to_remove, reverse=True):
        new_struct.remove_sites([idx])

    # Add new atoms
    for elem, frac in sites_to_add:
        new_struct.append(elem, frac)

    return new_struct


def run_porosity(struct):
    """MC porosity + Chahine analysis."""
    density = float(struct.density)
    volume_A3 = float(struct.volume)
    lattice = struct.lattice

    mass_amu = sum(Element(sp.symbol).atomic_mass * struct.composition[sp]
                   for sp in struct.composition)
    mass_g = float(mass_amu) * 1.66054e-24

    species = [str(sp) for sp in struct.species]
    atom_radii = np.array([VDW.get(sp, 1.70) for sp in species])

    np.random.seed(42)
    frac_random = np.random.rand(MC_SAMPLES, 3)

    n_accessible = 0
    n_surface = 0
    BATCH = 10000

    for b_start in range(0, MC_SAMPLES, BATCH):
        b_end = min(b_start + BATCH, MC_SAMPLES)
        batch_frac = frac_random[b_start:b_end]
        batch_n = b_end - b_start
        min_dists = np.full(batch_n, 1e10)
        nearest_radii = np.full(batch_n, 0.0)

        for i_atom in range(len(struct)):
            atom_frac = struct.frac_coords[i_atom]
            delta = batch_frac - atom_frac[np.newaxis, :]
            delta -= np.round(delta)
            delta_cart = lattice.get_cartesian_coords(delta)
            dists = np.linalg.norm(delta_cart, axis=1)
            mask = dists < min_dists
            min_dists[mask] = dists[mask]
            nearest_radii[mask] = atom_radii[i_atom]

        threshold = nearest_radii + PROBE_RADIUS
        accessible = min_dists > threshold
        surface = accessible & (min_dists < threshold + SHELL)
        n_accessible += np.sum(accessible)
        n_surface += np.sum(surface)

    void_fraction = n_accessible / MC_SAMPLES
    void_vol_cm3 = void_fraction * volume_A3 * 1e-24
    pore_volume = void_vol_cm3 / mass_g if mass_g > 0 else 0.0

    surf_frac = n_surface / MC_SAMPLES
    surf_A2 = surf_frac * volume_A3 / SHELL
    surf_m2 = surf_A2 * 1e-20
    surface_area = surf_m2 / mass_g if mass_g > 0 else 0.0

    grav_uptake = min(CHAHINE_SLOPE * surface_area, MAX_UPTAKE)
    vol_adsorbed = (grav_uptake / 100.0) * density * 1000.0
    vol_gas = RHO_H2_GAS * void_fraction
    vol_capacity = vol_adsorbed + vol_gas

    return {
        "density": round(density, 4),
        "void_fraction": round(void_fraction, 4),
        "surface_area": round(surface_area, 1),
        "pore_volume": round(pore_volume, 4),
        "grav_wt": round(grav_uptake, 2),
        "vol_gL": round(vol_capacity, 2),
    }


# ═══════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════
print("=" * 65)
print("FUNCTIONAL GROUP SCREENING — Al-soc-E12")
print("=" * 65)

print(f"\nLoading E12 structure...", flush=True)
base_struct = Structure.from_file(INPUT_CIF)
print(f"  Atoms: {len(base_struct)}, Volume: {base_struct.volume:.0f} Å³")

print(f"  Finding phenyl C-H bonds...", flush=True)
phenyl_h = find_phenyl_H_indices(base_struct)
print(f"  Found {len(phenyl_h)} phenyl H atoms available for substitution")
print(f"  Will substitute ~{max(1, len(phenyl_h)//4)} per group (25%)")
print("=" * 65)
sys.stdout.flush()

results = []
t_total = time.time()

for i, (fg_name, fg_def) in enumerate(FUNCTIONAL_GROUPS.items()):
    print(f"\n  [{i+1}/14] -{'H (baseline)' if fg_name == 'H' else fg_name}...", end=" ", flush=True)
    t0 = time.time()

    try:
        # Modify structure
        modified = add_functional_group(base_struct, fg_name, fg_def, phenyl_h)

        # Run porosity
        props = run_porosity(modified)
        dt = time.time() - t0

        row = {
            "Group": fg_name,
            "N_Atoms": len(modified),
            **props,
            "Time_s": round(dt, 1),
        }
        results.append(row)
        print(f"SA={props['surface_area']:.0f} wt%={props['grav_wt']:.2f} g/L={props['vol_gL']:.2f} ({dt:.0f}s)")

    except Exception as e:
        dt = time.time() - t0
        print(f"FAILED: {e}")
        results.append({"Group": fg_name, "N_Atoms": 0, "density": 0, "void_fraction": 0,
                         "surface_area": 0, "pore_volume": 0, "grav_wt": 0, "vol_gL": 0,
                         "Time_s": round(dt, 1)})
    sys.stdout.flush()

# ─── Save CSV ───
fields = ["Group", "N_Atoms", "density", "void_fraction", "surface_area",
          "pore_volume", "grav_wt", "vol_gL", "Time_s"]
with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for r in sorted(results, key=lambda x: x.get("grav_wt", 0), reverse=True):
        writer.writerow(r)

# ─── Summary ───
total_time = time.time() - t_total
print(f"\n{'='*65}")
print("RESULTS — Sorted by Gravimetric H2 Uptake")
print(f"{'='*65}")
print(f"{'Group':<8} {'Atoms':>6} {'SA(m²/g)':>10} {'Vf':>6} {'wt%':>6} {'g/L':>6}")
print("-" * 50)

baseline_wt = None
for r in sorted(results, key=lambda x: x.get("grav_wt", 0), reverse=True):
    if baseline_wt is None and r["Group"] == "H":
        baseline_wt = r["grav_wt"]
    wt = r["grav_wt"]
    delta = ""
    if baseline_wt and r["Group"] != "H" and wt > 0:
        d = wt - baseline_wt
        delta = f" ({'+' if d > 0 else ''}{d:.2f})"
    print(f"{r['Group']:<8} {r['N_Atoms']:>6} {r['surface_area']:>10.1f} "
          f"{r['void_fraction']:>6.3f} {r['grav_wt']:>6.2f} {r['vol_gL']:>6.2f}{delta}")

print(f"\nTotal time: {total_time:.0f}s ({total_time/60:.1f} min)")
print(f"Saved: {OUTPUT_CSV}")
print("DONE.")
