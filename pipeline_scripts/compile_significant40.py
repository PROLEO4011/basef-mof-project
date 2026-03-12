"""
Curate 40 Most Significant MOFs — DIVERSE metals, topologies, linkers.
Pulls from ALL pipeline phases across the entire project.
"""
import os, sys, csv, warnings
from datetime import datetime
import numpy as np
warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")

from pymatgen.core import Structure
from pymatgen.core.periodic_table import Element

BASE = os.path.dirname(os.path.abspath(__file__))
TEMP = os.path.join(os.path.dirname(BASE), "temp_uploads")
BACKEND_TEMP = os.path.join(os.path.dirname(BASE), "backend", "temp_uploads")
CIF_DIR = os.path.join(BASE, "htcs_cifs")
LEADERBOARD = os.path.join(BASE, "HTCS_Full_Leaderboard.csv")
OUTPUT = os.path.join(BASE, "40_significant_mofs.csv")
EXCLUDE = {"E41", "E10", "E36", "E33"}

# ─── Chahine parameters ───
CHAHINE_SLOPE = 2.28e-3
MAX_UPTAKE = 25.0
RHO_H2_GAS = 39.4
PROBE_RADIUS = 1.45
MC_SAMPLES = 200000  # Slightly fewer for speed
SHELL = 0.5
VDW = {
    "H": 1.20, "C": 1.70, "N": 1.55, "O": 1.52,
    "F": 1.47, "S": 1.80, "Al": 1.84, "Si": 2.10,
    "Cl": 1.75, "Br": 1.85, "I": 1.98, "P": 1.80,
    "B": 1.92, "Zn": 1.39, "Cu": 1.40, "Fe": 1.52,
    "Mg": 1.73, "Ca": 2.31, "Ti": 1.87, "Zr": 2.16,
}

def run_porosity(struct):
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

def get_date(path):
    mtime = os.path.getmtime(path)
    return datetime.fromtimestamp(mtime).strftime("%Y-%m-%d")

# ─── Load leaderboard data for Al-soc MOFs ───
al_soc_data = {}
with open(LEADERBOARD, "r") as f:
    for r in csv.DictReader(f):
        if r["Status"] == "OK":
            al_soc_data[r["Linker_ID"]] = r

# ═══════════════════════════════════════════════════════
# CURATED LIST — diverse metals, topologies, linkers
# ═══════════════════════════════════════════════════════

entries = []  # (name, cif_path, metal, topology, linker, significance)

# --- EARLIER PIPELINE: Diverse metals & topologies ---
earlier = [
    ("Zr-ftw-Triphenylene-Hz", os.path.join(TEMP, "CHAMPION_Zr-ftw-Triphenylene-Hz-gen28-7880_relaxed.cif"),
     "Zr", "ftw", "Triphenylene-Hz", "CHAMPION of initial MatterGen pipeline — Zr-ftw topology, best performer before Al-soc pivot"),
    ("Zr-ftw-Pyrene-NH2-v4248", os.path.join(TEMP, "Zr-ftw-Pyrene-NH2-v4248_raw_relaxed.cif"),
     "Zr", "ftw", "Pyrene-NH2", "NH2-functionalized Pyrene on Zr-ftw — tested amine enhancement on Zr framework"),
    ("Zr-ftw-Pyrene-NH2-v2676", os.path.join(TEMP, "Zr-ftw-Pyrene-NH2-v2676_raw_relaxed.cif"),
     "Zr", "ftw", "Pyrene-NH2", "Second Pyrene-NH2 variant — showed assembly variability on same chemistry"),
    ("Zr-ftw-Pyrene-CH3-v9016", os.path.join(TEMP, "Zr-ftw-Pyrene-CH3-v9016_raw_relaxed.cif"),
     "Zr", "ftw", "Pyrene-CH3", "CH3-functionalized Pyrene on Zr-ftw — methyl group impact on Zr framework"),
    ("Zr-ftw-Triphenylene-NH2", os.path.join(TEMP, "Zr-ftw-Triphenylene-NH2-v361899_raw_relaxed.cif"),
     "Zr", "ftw", "Triphenylene-NH2", "NH2-functionalized variant of champion Triphenylene linker on Zr-ftw"),
    ("Zr-ftw-Triphenylene-Hz-raw", os.path.join(TEMP, "Zr-ftw-Triphenylene-Hz-gen28-7880_raw_relaxed.cif"),
     "Zr", "ftw", "Triphenylene-Hz", "Raw relaxed version of champion — showed relaxation impact on Zr-ftw"),
    ("Zr-csq-Triphenylene-CH3", os.path.join(TEMP, "Zr-csq-Triphenylene-CH3-v951658_raw_relaxed.cif"),
     "Zr", "csq", "Triphenylene-CH3", "Different topology (csq) with Zr — tested topology switching with same metal"),
    ("Zr6-soc-BDC", os.path.join(TEMP, "Zr6-soc-Benzene-1,4-dicarboxylate-H-gen105-833_relaxed.cif"),
     "Zr6", "soc", "BDC", "Zr6 cluster on soc topology — tested heavier metal cluster on soc"),
    ("Zr-ftw-Pyrene-F", os.path.join(BACKEND_TEMP, "Zr-ftw-Pyrene-F_relaxed.cif"),
     "Zr", "ftw", "Pyrene-F", "Fluorinated Pyrene on Zr-ftw — tested halogen effects on Zr framework"),
    ("Mg-BBC-rht-NH2", os.path.join(BACKEND_TEMP, "Mg-BBC-V592-rht-NH2_relaxed.cif"),
     "Mg", "rht", "BBC-NH2", "Magnesium metal with rht topology — tested lightweight metal alternative"),
    ("IRMOF-1", os.path.join(BACKEND_TEMP, "IRMOF-1_relaxed.cif"),
     "Zn", "pcu", "BDC", "IRMOF-1 (MOF-5) — benchmark reference MOF, Zn-based, gold standard comparison"),
    ("Al-soc-Porphyrin", os.path.join(TEMP, "Al_soc_Porphyrin_CLEAN_relaxed.cif"),
     "Al", "soc", "Porphyrin", "Large porphyrin linker on Al-soc — tested bio-inspired linker"),
    ("Al-soc-Goldilocks-v3", os.path.join(TEMP, "Al_soc_Goldilocks_v3_relaxed.cif"),
     "Al", "soc", "Goldilocks", "Hand-designed 'Goldilocks' linker — balanced size/porosity hypothesis"),
    ("Al-Candidate-v1", os.path.join(TEMP, "Al_Candidate_v1_relaxed.cif"),
     "Al", "soc", "Candidate-v1", "First Al candidate from design iteration — initial Al exploration"),
    ("HolyGrail-Corrected", os.path.join(TEMP, "HolyGrail_Corrected_relaxed.cif"),
     "Mixed", "custom", "HolyGrail", "Engineered 'Holy Grail' MOF — theoretical maximum capacity design attempt"),
    ("HolyGrail-v2", os.path.join(TEMP, "Revised_HolyGrail_v2_relaxed.cif"),
     "Mixed", "custom", "HolyGrail-v2", "Revised Holy Grail — corrected geometry from v1 feedback"),
    ("GodTier-with-N", os.path.join(TEMP, "Corrected_GodTier_with_N_relaxed.cif"),
     "Mixed", "custom", "GodTier-N", "Nitrogen-enhanced 'God Tier' design — pushed theoretical limits with N-functionalization"),
    ("Engineered-MOF", os.path.join(BACKEND_TEMP, "engineered_mof_relaxed.cif"),
     "Mixed", "custom", "Engineered", "First engineered MOF attempt — early pipeline prototype"),
]

# --- Al-soc from HTCS full sweep (diverse linker chemistry) ---
al_soc_picks = [
    ("E12", "Original Champion — highest gravimetric in first HTCS run, defined project direction"),
    ("E44", "Worst performer from original run — defined lower bound, near-zero porosity"),
    ("E39", "Full Sweep gravimetric champion — surpassed E12, validated extended linkers"),
    ("E22", "First nitrogen-containing linker in top 5 — N-functionalization works on Al-soc"),
    ("E38", "Smallest viable MOF (828 atoms) — highest volumetric among compact MOFs (75.45 g/L)"),
    ("E7", "Most nitrogen-rich framework in top 20 (N8) — extreme N-functionalization"),
    ("E194", "Only sulfur-containing MOF in top 40 — S8 coordination, unique chemistry"),
    ("E172", "Manganese-containing small MOF (972 atoms, 9.41 wt%) — efficiency champion"),
    ("E102", "Iodine-rich worst performer (0.92 wt%) — showed halogens kill capacity at scale"),
    ("E103", "Iridium-containing MOF — anomalous high density (1.19) but decent capacity"),
    ("E59", "Triple-oxygen linker (N2O3) — unusual multi-oxygen composition"),
    ("E42", "Same composition as E12 but different assembly — isomer effect demonstration"),
    ("E23", "Naphthalene-based linker — E12's aromatic cousin, ring system effects"),
    ("E9", "Most nitrogen-dense linker (N12) — extreme functionalization stress test"),
    ("E27", "Smallest MOF tested (732 atoms) — minimum size for useful porosity"),
    ("E161", "Largest structure screened (3324 atoms) — scalability stress test"),
    ("E185", "Bromine-containing anomaly — very high density (2.18) with some porosity"),
    ("E57", "Small but high SA (3953 m²/g at 924 atoms) — compact efficiency"),
    ("E77", "Largest structure in dataset (2748 atoms) with triple-oxygen linker"),
    ("E170", "3rd overall — showed aromatic ring count drives surface area"),
    ("E111", "Highest volumetric in top 20 (73.0 g/L) — compact but highly porous"),
    ("E229", "Highest void fraction (0.758) — ultra-porous limit of soc topology"),
]

# Trim to exactly 40
total_earlier = len(earlier)
total_al_soc_needed = 40 - total_earlier
al_soc_picks = al_soc_picks[:total_al_soc_needed]

print(f"{'='*90}")
print(f"40 SIGNIFICANT MOFs — Diverse Metals, Topologies, Linkers")
print(f"{'='*90}")
print(f"  Earlier pipeline MOFs: {total_earlier}")
print(f"  Al-soc HTCS sweep:    {len(al_soc_picks)}")
print(f"{'='*90}")

results = []
rank = 0

# Process earlier pipeline MOFs
for name, cif_path, metal, topology, linker, significance in earlier:
    rank += 1
    print(f"  [{rank}/40] {name}...", end=" ", flush=True)
    try:
        if not os.path.exists(cif_path):
            print(f"CIF NOT FOUND: {cif_path}")
            continue
        s = Structure.from_file(cif_path)
        date = get_date(cif_path)
        composition = s.composition.reduced_formula
        props = run_porosity(s)
        results.append({
            "Rank": rank,
            "MOF_Name": name,
            "Date_Created": date,
            "Metal": metal,
            "Topology": topology,
            "Linker": linker,
            "Significance": significance,
            "Composition": composition,
            "N_Atoms": len(s),
            "Density_g_cm3": props["density"],
            "Void_Fraction": props["void_fraction"],
            "Surface_Area_m2_g": props["surface_area"],
            "Pore_Volume_cm3_g": props["pore_volume"],
            "H2_wt_pct": props["grav_wt"],
            "H2_g_L": props["vol_gL"],
            "CIF_File": os.path.basename(cif_path),
        })
        print(f"{composition} | {props['grav_wt']} wt% | {props['vol_gL']} g/L")
    except Exception as e:
        print(f"ERROR: {e}")

# Process Al-soc picks
for lid, significance in al_soc_picks:
    if lid in EXCLUDE:
        continue
    rank += 1
    print(f"  [{rank}/40] Al-soc-{lid}...", end=" ", flush=True)
    
    # Find CIF
    cif_path = None
    for candidate in [
        os.path.join(CIF_DIR, f"htcs_{lid}_scaled.cif"),
        os.path.join(BASE, f"htcs_{lid}_scaled.cif"),
        os.path.join(BASE, f"htcs_{lid}_relaxed.cif"),
    ]:
        if os.path.exists(candidate):
            cif_path = candidate
            break
    
    if not cif_path:
        print("CIF NOT FOUND")
        continue

    try:
        s = Structure.from_file(cif_path)
        date = get_date(cif_path)
        composition = s.composition.reduced_formula
        data = al_soc_data.get(lid, {})
        
        results.append({
            "Rank": rank,
            "MOF_Name": f"Al-soc-{lid}",
            "Date_Created": date,
            "Metal": "Al",
            "Topology": "soc",
            "Linker": lid,
            "Significance": significance,
            "Composition": composition,
            "N_Atoms": data.get("N_Atoms", len(s)),
            "Density_g_cm3": data.get("Relaxed_Density", round(float(s.density), 4)),
            "Void_Fraction": data.get("Void_Fraction", ""),
            "Surface_Area_m2_g": data.get("Surface_Area_m2g", ""),
            "Pore_Volume_cm3_g": data.get("Pore_Volume_cm3g", ""),
            "H2_wt_pct": data.get("Gravimetric_wt", ""),
            "H2_g_L": data.get("Volumetric_gL", ""),
            "CIF_File": os.path.basename(cif_path),
        })
        print(f"{composition} | {data.get('Gravimetric_wt', '?')} wt%")
    except Exception as e:
        print(f"ERROR: {e}")

# Write CSV
if results:
    fields = list(results[0].keys())
    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in results:
            writer.writerow(r)

print(f"\n{'='*90}")
print(f"Saved: {OUTPUT}")
print(f"Total: {len(results)} MOFs")

# Count metals
metals = {}
for r in results:
    m = r.get("Metal", "Unknown")
    metals[m] = metals.get(m, 0) + 1
print(f"\nMetal diversity: {metals}")

topos = {}
for r in results:
    t = r.get("Topology", "Unknown")
    topos[t] = topos.get(t, 0) + 1
print(f"Topology diversity: {topos}")
print("DONE.")
