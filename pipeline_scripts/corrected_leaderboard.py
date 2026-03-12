"""
Corrected HTCS Leaderboard — Strict Thermodynamic Formulas (77 K, 100 bar)
==========================================================================
Recalculates H2 uptake for all htcs_*_relaxed.cif structures using:

  1. Excess Gravimetric Uptake (n_exc):
     Chahine Rule:  n_exc (wt%) = surface_area (m2/g) / 500

  2. Total Volumetric Capacity (n_tot):
     n_tot (g/L) = n_adsorbed + n_gas_in_pores
     n_adsorbed  = (n_exc / 100) * rho_MOF * 1000   [g H2 / L MOF]
     n_gas       = rho_H2 * void_fraction            [g H2 / L MOF]

  Conditions:  T = 77 K,  P = 100 bar
  rho_H2(77K, 100bar) = 31.0 g/L

OUTPUT: Corrected_Leaderboard.csv
"""

if __name__ == '__main__':
    import os, sys, time, glob, warnings
    import numpy as np
    import pandas as pd

    warnings.filterwarnings("ignore")
    sys.stdout.reconfigure(encoding='utf-8')

    BASE = os.path.dirname(os.path.abspath(__file__))

    # ═══ Thermodynamic Conditions ═══
    T_K   = 77      # Temperature (K)
    P_bar = 100     # Pressure (bar)

    # ═══ Chahine Rule: n_exc = SA / 500 ═══
    CHAHINE_DIVISOR = 500.0   # wt% = SA(m2/g) / 500

    # ═══ H2 Gas Density at 77K / 100 bar ═══
    RHO_H2 = 31.0   # g/L

    # ═══ MC Porosity Parameters ═══
    PROBE_RADIUS = 1.45    # Angstrom (H2 kinetic radius)
    MC_SAMPLES   = 300000
    SHELL        = 0.5     # Angstrom (surface shell thickness)

    VDW = {
        "H": 1.20, "C": 1.70, "N": 1.55, "O": 1.52,
        "F": 1.47, "S": 1.80, "Al": 1.84, "Si": 2.10,
    }

    # ═══ Linker Names ═══
    LINKER_NAMES = {
        "E12": "Biphenyl-14",  "E16": "Stilbene-14",  "E18": "Tolan-14",
        "E43": "Phenylacetylene-14", "E44": "Acetylene-2",
        "E23": "Naphthalene-12", "E26": "Ethynylbenzene-8",
        "E14": "BDC-like-10", "E50": "Vinylbenzene-6", "E92": "Anthracene-10",
    }

    print("=" * 70)
    print("CORRECTED LEADERBOARD — Chahine Rule (77 K, 100 bar)")
    print("=" * 70)
    print(f"  T = {T_K} K,  P = {P_bar} bar")
    print(f"  Chahine rule:  n_exc (wt%) = SA (m2/g) / {CHAHINE_DIVISOR:.0f}")
    print(f"  H2 gas density: {RHO_H2} g/L")
    print(f"  n_tot = (n_exc/100)*rho_MOF*1000 + rho_H2*void_fraction")
    print(f"  MC samples: {MC_SAMPLES:,},  probe: {PROBE_RADIUS} A")
    print("=" * 70)
    sys.stdout.flush()

    from pymatgen.core import Structure
    from pymatgen.core.periodic_table import Element

    # Find all relaxed CIFs
    cif_files = sorted(glob.glob(os.path.join(BASE, "htcs_*_relaxed.cif")))
    print(f"\nFound {len(cif_files)} relaxed CIF files:")
    for f in cif_files:
        print(f"  - {os.path.basename(f)}")
    print()
    sys.stdout.flush()

    results = []

    for cif_path in cif_files:
        basename  = os.path.basename(cif_path)
        linker_id = basename.replace("htcs_", "").replace("_relaxed.cif", "")
        linker_name = LINKER_NAMES.get(linker_id, "Unknown")

        print(f"--- {linker_id} ({linker_name}) ---")
        sys.stdout.flush()
        t0 = time.time()

        try:
            # ── Load structure ──
            s = Structure.from_file(cif_path)
            density_gcm3 = float(s.density)      # g/cm3
            volume_A3    = float(s.volume)        # A3
            lattice      = s.lattice
            n_atoms      = len(s)

            mass_amu = sum(Element(sp.symbol).atomic_mass * s.composition[sp]
                          for sp in s.composition)
            mass_g = float(mass_amu) * 1.66054e-24   # grams

            species    = [str(sp) for sp in s.species]
            atom_radii = np.array([VDW.get(sp, 1.70) for sp in species])

            # ── Monte Carlo Porosity ──
            np.random.seed(42)
            frac_random = np.random.rand(MC_SAMPLES, 3)

            n_accessible = 0
            n_surface    = 0
            BATCH = 10000

            for b_start in range(0, MC_SAMPLES, BATCH):
                b_end     = min(b_start + BATCH, MC_SAMPLES)
                batch_frac = frac_random[b_start:b_end]
                batch_n    = b_end - b_start
                min_dists    = np.full(batch_n, 1e10)
                nearest_radii = np.full(batch_n, 0.0)

                for i_atom in range(len(s)):
                    atom_frac  = s.frac_coords[i_atom]
                    delta      = batch_frac - atom_frac[np.newaxis, :]
                    delta     -= np.round(delta)
                    delta_cart = lattice.get_cartesian_coords(delta)
                    dists      = np.linalg.norm(delta_cart, axis=1)
                    mask       = dists < min_dists
                    min_dists[mask]    = dists[mask]
                    nearest_radii[mask] = atom_radii[i_atom]

                threshold  = nearest_radii + PROBE_RADIUS
                accessible = min_dists > threshold
                surface    = accessible & (min_dists < threshold + SHELL)
                n_accessible += np.sum(accessible)
                n_surface    += np.sum(surface)

            void_fraction = n_accessible / MC_SAMPLES
            void_vol_cm3  = void_fraction * volume_A3 * 1e-24
            pore_volume   = void_vol_cm3 / mass_g if mass_g > 0 else 0.0   # cm3/g

            surf_frac    = n_surface / MC_SAMPLES
            surf_A2      = surf_frac * volume_A3 / SHELL
            surf_m2      = surf_A2 * 1e-20
            surface_area = surf_m2 / mass_g if mass_g > 0 else 0.0   # m2/g

            # ══════════════════════════════════════════════════════════
            # CHAHINE RULE: n_exc (wt%) = surface_area (m2/g) / 500
            # ══════════════════════════════════════════════════════════
            n_exc = surface_area / CHAHINE_DIVISOR   # wt% (excess gravimetric)

            # ══════════════════════════════════════════════════════════
            # TOTAL VOLUMETRIC CAPACITY (g/L)
            # n_tot = n_adsorbed + n_gas_in_pores
            # ══════════════════════════════════════════════════════════
            n_adsorbed = (n_exc / 100.0) * density_gcm3 * 1000.0   # g H2 / L MOF
            n_gas      = RHO_H2 * void_fraction                     # g H2 / L MOF
            n_tot      = n_adsorbed + n_gas                          # g H2 / L MOF

            dt = time.time() - t0
            print(f"  Atoms: {n_atoms},  Density: {density_gcm3:.4f} g/cm3")
            print(f"  Void fraction: {void_fraction:.4f}")
            print(f"  Surface area:  {surface_area:.1f} m2/g")
            print(f"  Pore volume:   {pore_volume:.4f} cm3/g")
            print(f"  -- H2 Uptake (Chahine, {T_K}K / {P_bar}bar) --")
            print(f"  n_exc (gravimetric): {n_exc:.2f} wt%")
            print(f"  n_tot (volumetric):  {n_tot:.2f} g/L")
            print(f"    n_adsorbed:  {n_adsorbed:.2f} g/L")
            print(f"    n_gas:       {n_gas:.2f} g/L  (rho_H2={RHO_H2} * VF={void_fraction:.4f})")
            print(f"  Time: {dt:.1f}s")
            print()
            sys.stdout.flush()

            results.append({
                "Linker_ID":        linker_id,
                "Linker_Name":      linker_name,
                "Status":           "OK",
                "Relaxed_Density_gcm3": round(density_gcm3, 4),
                "Void_Fraction":    round(void_fraction, 4),
                "Surface_Area_m2g": round(surface_area, 1),
                "Pore_Volume_cm3g": round(pore_volume, 4),
                "Excess_Gravimetric_wt": round(n_exc, 2),
                "Total_Volumetric_gL":   round(n_tot, 2),
                "T_K":   T_K,
                "P_bar": P_bar,
                "Method": "Chahine_SA_div_500",
                "rho_H2_gL": RHO_H2,
            })

        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"  FAILED: {e}\n")
            results.append({
                "Linker_ID":        linker_id,
                "Linker_Name":      linker_name,
                "Status":           f"FAILED: {str(e)[:80]}",
                "Relaxed_Density_gcm3": np.nan,
                "Void_Fraction":    np.nan,
                "Surface_Area_m2g": np.nan,
                "Pore_Volume_cm3g": np.nan,
                "Excess_Gravimetric_wt": np.nan,
                "Total_Volumetric_gL":   np.nan,
                "T_K":   T_K,
                "P_bar": P_bar,
                "Method": "Chahine_SA_div_500",
                "rho_H2_gL": RHO_H2,
            })

    # ── Save Corrected_Leaderboard.csv ──
    df = pd.DataFrame(results)
    df_sorted = df.sort_values("Excess_Gravimetric_wt", ascending=False, na_position="last")
    out_csv = os.path.join(BASE, "Corrected_Leaderboard.csv")
    df_sorted.to_csv(out_csv, index=False)

    print("=" * 70)
    print(f"CORRECTED LEADERBOARD (Chahine Rule, {T_K}K / {P_bar}bar, rho_H2={RHO_H2} g/L)")
    print("=" * 70)
    print(df_sorted.to_string(index=False))
    print(f"\nSaved: {out_csv}")
    print("DONE.")
