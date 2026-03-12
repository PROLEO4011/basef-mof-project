"""
HTCS Full Sweep v2 — All 219 Linkers (NO relaxation)
=====================================================
Assembly + MC Porosity + Chahine Rule ONLY.
Skips CHGNet relaxation (too slow for 1200-2000 atom soc MOFs on 8GB GPU).
Uses scaled structures directly — ~30-60s per MOF.
"""

if __name__ == '__main__':
    import os, sys, time, warnings, traceback, json, csv
    import numpy as np

    sys.stdout.reconfigure(encoding="utf-8")
    warnings.filterwarnings("ignore")

    BASE = os.path.dirname(os.path.abspath(__file__))
    CIF_DIR = os.path.join(BASE, "htcs_cifs")
    os.makedirs(CIF_DIR, exist_ok=True)

    # ─── Configuration ───
    NODE0_ID = "N50"
    NODE1_ID = "N244"
    TOPOLOGY = "soc"
    SCALE_FACTOR = 0.80

    # Chahine Rule Parameters (77 K, 100 bar)
    T_K = 77
    P_bar = 100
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
        "Mg": 1.73, "Ca": 2.31, "Ti": 1.87, "Zr": 2.16,
        "V": 1.79, "Cr": 1.89, "Mn": 1.61, "Co": 1.52,
        "Ni": 1.63, "Ga": 1.87, "Ge": 2.11, "As": 1.85,
        "Se": 1.90, "In": 1.93, "Sn": 2.17, "Sb": 2.06,
    }

    LEADERBOARD_CSV = os.path.join(BASE, "HTCS_Full_Leaderboard.csv")
    CHECKPOINT_FILE = os.path.join(BASE, "htcs_sweep_checkpoint.json")

    CSV_FIELDS = [
        "Linker_ID", "Status", "N_Atoms",
        "Relaxed_Density", "Void_Fraction", "Surface_Area_m2g",
        "Pore_Volume_cm3g", "Gravimetric_wt", "Volumetric_gL",
        "T_K", "P_bar", "Method", "Time_s"
    ]

    # ─── Load checkpoint ───
    completed = set()
    results = []
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE, "r") as f:
            checkpoint = json.load(f)
            completed = set(checkpoint.get("completed", []))
            results = checkpoint.get("results", [])

    # Pre-seed original 5 results
    ORIGINAL_RESULTS = [
        {"Linker_ID": "E12", "Status": "OK", "N_Atoms": 0,
         "Relaxed_Density": 0.2949, "Void_Fraction": 0.6108,
         "Surface_Area_m2g": 6449.4, "Pore_Volume_cm3g": 2.0716,
         "Gravimetric_wt": 14.7, "Volumetric_gL": 67.43,
         "T_K": 77, "P_bar": 100, "Method": "Chahine_77K_100bar", "Time_s": 0},
        {"Linker_ID": "E16", "Status": "OK", "N_Atoms": 0,
         "Relaxed_Density": 0.8644, "Void_Fraction": 0.149,
         "Surface_Area_m2g": 1893.8, "Pore_Volume_cm3g": 0.1723,
         "Gravimetric_wt": 4.32, "Volumetric_gL": 43.2,
         "T_K": 77, "P_bar": 100, "Method": "Chahine_77K_100bar", "Time_s": 0},
        {"Linker_ID": "E43", "Status": "OK", "N_Atoms": 0,
         "Relaxed_Density": 0.8943, "Void_Fraction": 0.1099,
         "Surface_Area_m2g": 1637.1, "Pore_Volume_cm3g": 0.1229,
         "Gravimetric_wt": 3.73, "Volumetric_gL": 37.71,
         "T_K": 77, "P_bar": 100, "Method": "Chahine_77K_100bar", "Time_s": 0},
        {"Linker_ID": "E18", "Status": "OK", "N_Atoms": 0,
         "Relaxed_Density": 0.9527, "Void_Fraction": 0.0872,
         "Surface_Area_m2g": 1229.2, "Pore_Volume_cm3g": 0.0915,
         "Gravimetric_wt": 2.8, "Volumetric_gL": 30.13,
         "T_K": 77, "P_bar": 100, "Method": "Chahine_77K_100bar", "Time_s": 0},
        {"Linker_ID": "E44", "Status": "OK", "N_Atoms": 0,
         "Relaxed_Density": 1.2002, "Void_Fraction": 0.0202,
         "Surface_Area_m2g": 288.1, "Pore_Volume_cm3g": 0.0168,
         "Gravimetric_wt": 0.66, "Volumetric_gL": 8.68,
         "T_K": 77, "P_bar": 100, "Method": "Chahine_77K_100bar", "Time_s": 0},
    ]
    for orig in ORIGINAL_RESULTS:
        if orig["Linker_ID"] not in completed:
            completed.add(orig["Linker_ID"])
            results.append(orig)

    def save_checkpoint():
        with open(CHECKPOINT_FILE, "w") as f:
            json.dump({"completed": list(completed), "results": results}, f, indent=2)
        with open(LEADERBOARD_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
            writer.writeheader()
            sorted_results = sorted(results,
                                    key=lambda r: r.get("Gravimetric_wt", 0) or 0,
                                    reverse=True)
            for r in sorted_results:
                writer.writerow(r)

    save_checkpoint()

    # ─── Load libraries ───
    print("=" * 70)
    print("HTCS FULL SWEEP v2 — No Relaxation (Assembly + Porosity only)")
    print("=" * 70)
    sys.stdout.flush()

    print("\nLoading libraries...", flush=True)
    import pormake as pm
    from pymatgen.core import Structure
    from pymatgen.core.periodic_table import Element

    db = pm.Database()
    topo = db.get_topo(TOPOLOGY)
    node0 = db.get_bb(NODE0_ID)
    node1 = db.get_bb(NODE1_ID)
    builder = pm.Builder()
    node_bbs = {0: node0, 1: node1}

    all_edges = sorted(
        [b for b in db.bb_list if b.startswith("E")],
        key=lambda x: int(x[1:])
    )
    remaining = [e for e in all_edges if e not in completed]

    print(f"  Total linkers: {len(all_edges)}")
    print(f"  Completed:     {len(completed)}")
    print(f"  Remaining:     {len(remaining)}")
    print(f"  Est. time:     ~{len(remaining) * 45 // 60} min")
    print("=" * 70)
    sys.stdout.flush()

    t_total = time.time()
    n_ok = 0
    n_fail = 0

    for idx, linker_id in enumerate(remaining):
        print(f"\n{'='*60}")
        print(f"  [{idx+1}/{len(remaining)}] {linker_id}  "
              f"(Total {len(completed)+1}/{len(all_edges)})")
        print(f"{'='*60}")
        sys.stdout.flush()

        t_start = time.time()
        row = {
            "Linker_ID": linker_id, "Status": "FAILED", "N_Atoms": 0,
            "Relaxed_Density": None, "Void_Fraction": None,
            "Surface_Area_m2g": None, "Pore_Volume_cm3g": None,
            "Gravimetric_wt": None, "Volumetric_gL": None,
            "T_K": T_K, "P_bar": P_bar,
            "Method": "Chahine_77K_100bar", "Time_s": 0,
        }

        try:
            # ─── PHASE 1: Assembly ───
            print(f"  Assembly...", end=" ", flush=True)
            edge_bb = db.get_bb(linker_id)
            edge_bbs = {(0, 1): edge_bb}
            mof = builder.build_by_type(topology=topo, node_bbs=node_bbs, edge_bbs=edge_bbs)

            raw_cif = os.path.join(CIF_DIR, f"htcs_{linker_id}_raw.cif")
            mof.write_cif(raw_cif)

            s = Structure.from_file(raw_cif)
            s.scale_lattice(s.volume * SCALE_FACTOR**3)
            scaled_cif = os.path.join(CIF_DIR, f"htcs_{linker_id}_scaled.cif")
            s.to(filename=scaled_cif)
            n_atoms = len(s)
            row["N_Atoms"] = n_atoms
            print(f"OK ({n_atoms} atoms)", end=" ", flush=True)

            # ─── PHASE 2: MC Porosity + Chahine (no relaxation) ───
            print(f"→ Porosity...", end=" ", flush=True)
            density = float(s.density)
            volume_A3 = float(s.volume)
            lattice = s.lattice

            mass_amu = sum(Element(sp.symbol).atomic_mass * s.composition[sp]
                           for sp in s.composition)
            mass_g = float(mass_amu) * 1.66054e-24

            species = [str(sp) for sp in s.species]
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

                for i_atom in range(len(s)):
                    atom_frac = s.frac_coords[i_atom]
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

            dt = time.time() - t_start
            print(f"DONE ({dt:.0f}s)")
            print(f"    ρ={density:.3f} Vf={void_fraction:.3f} "
                  f"SA={surface_area:.0f} wt%={grav_uptake:.2f} g/L={vol_capacity:.2f}")
            sys.stdout.flush()

            row.update({
                "Status": "OK",
                "Relaxed_Density": round(density, 4),
                "Void_Fraction": round(void_fraction, 4),
                "Surface_Area_m2g": round(surface_area, 1),
                "Pore_Volume_cm3g": round(pore_volume, 4),
                "Gravimetric_wt": round(grav_uptake, 2),
                "Volumetric_gL": round(vol_capacity, 2),
                "Time_s": round(dt, 1),
            })
            n_ok += 1

        except Exception as e:
            dt = time.time() - t_start
            err_msg = str(e)[:120]
            print(f"FAILED ({dt:.0f}s): {err_msg}")
            traceback.print_exc()
            row["Status"] = f"FAILED: {err_msg}"
            row["Time_s"] = round(dt, 1)
            n_fail += 1
            sys.stdout.flush()

        completed.add(linker_id)
        results.append(row)
        save_checkpoint()

        # Progress bar
        pct = len(completed) / len(all_edges) * 100
        elapsed = time.time() - t_total
        avg = elapsed / (idx + 1) if idx > 0 else elapsed
        eta = avg * (len(remaining) - idx - 1)
        print(f"  [{pct:.0f}%] OK={n_ok} FAIL={n_fail} "
              f"ETA={eta/60:.0f}min", flush=True)

    # ─── Final Summary ───
    total_time = time.time() - t_total
    print(f"\n{'='*70}")
    print("HTCS FULL SWEEP — COMPLETE")
    print(f"{'='*70}")
    print(f"  Tested: {len(completed)}/{len(all_edges)}")
    print(f"  OK: {n_ok}   FAILED: {n_fail}")
    print(f"  Time: {total_time:.0f}s ({total_time/60:.1f} min)")

    ok_results = [r for r in results if r.get("Status") == "OK" and r.get("Gravimetric_wt")]
    ok_results.sort(key=lambda r: r["Gravimetric_wt"], reverse=True)
    print(f"\n  TOP 10:")
    for i, r in enumerate(ok_results[:10]):
        print(f"    {i+1}. {r['Linker_ID']:>5s}: {r['Gravimetric_wt']:.2f} wt%, "
              f"{r['Volumetric_gL']:.2f} g/L, SA={r['Surface_Area_m2g']:.0f}")

    save_checkpoint()
    print(f"\n  Saved: {LEADERBOARD_CSV}")
    print("DONE.")
