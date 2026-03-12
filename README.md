# BASEF MOF Project — Computational Screening of Metal-Organic Frameworks for Hydrogen Storage

A high-throughput computational screening (HTCS) pipeline for discovering Metal-Organic Frameworks (MOFs) with optimal hydrogen (H₂) storage capacity.

## Project Overview

This project uses computational methods to systematically screen hundreds of MOF structures across multiple metals (Al, Zr, Zn, Mg, Mn, Ir), topologies (soc, ftw, csq, pcu, rht), and organic linkers to identify the best candidates for hydrogen storage at 77 K and 100 bar.

### Key Results
- **219 MOFs screened** in the full HTCS pipeline
- **7 different metals** tested (Al, Zr, Zr₆, Zn, Mg, Mn, Ir)
- **6 topologies** explored (soc, ftw, csq, pcu, rht, custom)
- **Best gravimetric capacity:** Zr-csq-Triphenylene-CH₃ at **15.93 wt%**
- **Best volumetric capacity:** Al-soc-E38 at **75.45 g/L**
- **Best balanced performer:** Al-soc-E12 at **14.70 wt%, 67.43 g/L**

## Pipeline Methodology

```
MOF Assembly (pormake) → CHGNet Relaxation → MC Porosity Analysis → Chahine's Rule Filtration
```

1. **Assembly:** MOFs assembled using [pormake](https://github.com/Sangwon91/PORMAKE) with metal nodes and organic linkers on specified topologies
2. **Relaxation:** Structures relaxed using [CHGNet](https://github.com/CederGroupHub/chgnet) universal neural network potential (GPU-accelerated)
3. **Porosity:** Monte Carlo random insertion (200,000 samples) calculates void fraction, surface area, and pore volume
4. **H₂ Uptake:** Chahine's Rule estimates gravimetric (wt%) and volumetric (g/L) hydrogen storage capacity at 77 K, 100 bar

## Repository Structure

```
├── README.md                         # This file
├── MOF_Research_Logbook.md           # Detailed chronological research journal
├── pipeline_scripts/                 # HTCS pipeline Python scripts
│   ├── htcs_full_sweep.py            # Main screening pipeline (219 linkers)
│   ├── fg_screening.py               # Functional group screening on E12
│   ├── relax_E41.py                  # CHGNet relaxation script
│   ├── render_mofs.py                # 3D structure visualization renderer
│   └── ...                           # Helper/utility scripts
├── cif_files/                        # 40 most significant MOF structures (.cif)
│   ├── CHAMPION_Zr-ftw-*.cif         # MatterGen pipeline champion
│   ├── IRMOF-1_relaxed.cif           # Benchmark MOF-5
│   ├── htcs_E12_scaled.cif           # HTCS champion
│   └── ...                           # Other significant structures
├── results/                          # Screening results and data
│   ├── HTCS_Full_Leaderboard.csv     # Complete 219-MOF ranking
│   ├── 40_significant_mofs.csv       # Curated 40 MOFs with significance
│   └── E12_functional_group_screening.csv  # FG screening results
└── mof_images/                       # 3D structure visualizations (PNG)
```

## 40 Most Significant MOFs

The curated dataset spans the entire project timeline (Jan–Mar 2026):

| Phase | Period | MOFs | Highlights |
|-------|--------|------|-----------|
| MatterGen Pipeline | Jan 21–25 | 17 | Zr-ftw, Zr-csq, Mg-rht, Zn-pcu, custom designs |
| HTCS Initial Screen | Feb 15 | 2 | E12 champion, E44 worst performer |
| Full 219-Linker Sweep | Mar 9–10 | 21 | E39 champion, extremes, anomalies |

See [`MOF_Research_Logbook.md`](MOF_Research_Logbook.md) for detailed findings on each MOF.

## Key Scientific Conclusions

1. **Topology > Metal > Linker** in order of importance for H₂ capacity
2. Clean, unsubstituted aromatic linkers outperform functionalized ones
3. The gravimetric–volumetric tradeoff is fundamental — no MOF maximizes both
4. Heavy halogens (I, Br) destroy porosity; light elements (C, N, O, H) are essential
5. Moderate nitrogen content (N₂–N₄ per formula unit) enhances surface interactions

## Dependencies

- Python 3.10+
- [pymatgen](https://pymatgen.org/) — crystal structure manipulation
- [pormake](https://github.com/Sangwon91/PORMAKE) — MOF assembly
- [chgnet](https://github.com/CederGroupHub/chgnet) — neural network potential relaxation
- [ASE](https://wiki.fysik.dtu.dk/ase/) — atomic simulation environment
- matplotlib, numpy — visualization and computation

## License

This project was developed for the Bay Area Science & Engineering Fair (BASEF) 2026.
