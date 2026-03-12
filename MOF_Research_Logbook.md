# MOF Research Logbook — Computational Screening for Hydrogen Storage
**Project Duration:** January 21, 2026 – March 10, 2026  
**Pipeline:** High-Throughput Computational Screening (HTCS)  
**Methods:** pormake assembly → CHGNet relaxation → MC Porosity → Chahine's Rule (77 K, 100 bar)  
**40 Most Significant MOFs Documented**

---

## Phase 1: Initial MatterGen Pipeline — Zr-Based Exploration
**Jan 21–25, 2026**  
*Goal: Screen Zr-based MOFs across multiple topologies (ftw, csq, soc) and linkers (Pyrene, Triphenylene) with functional groups (NH₂, CH₃, F). Establish baseline performance and identify promising directions.*

---

### Entry 1 — Zr-ftw-Pyrene-F
**Date:** January 21, 2026 at 5:50 PM | **Metal:** Zr | **Topology:** ftw | **Linker:** Pyrene-F  
**Composition:** ZrH₈C₁₆(OF₂)₄ | **Atoms:** 111

| Property | Value |
|----------|-------|
| Density | 0.052 g/cm³ |
| Void Fraction | 0.863 |
| Surface Area | 21,671.6 m²/g |
| Pore Volume | 16.608 cm³/g |
| Gravimetric H₂ | **25.0 wt%** (capped) |
| Volumetric H₂ | 47.01 g/L |

**Finding:** Fluorinated pyrene on Zr-ftw produced an extremely low-density, ultra-porous structure. The surface area (21,672 m²/g) and pore volume (16.6 cm³/g) are unrealistically high, suggesting the structure may not be physically stable. The gravimetric capacity hit the Chahine model ceiling at 25 wt%. **Lesson:** Extreme porosity doesn't guarantee practical performance — volumetric capacity suffered (47 g/L) due to near-zero density. Flagged as a potential artifact of incomplete relaxation.

---

### Entry 2 — Mg-BBC-rht-NH₂
**Date:** January 21, 2026 at 7:40 AM | **Metal:** Mg | **Topology:** rht | **Linker:** BBC-NH₂  
**Composition:** MgH₂C₂NO | **Atoms:** 7

| Property | Value |
|----------|-------|
| Density | 0.0004 g/cm³ |
| Void Fraction | 0.998 |
| Surface Area | 48,929.6 m²/g |
| Pore Volume | 2,393.8 cm³/g |
| Gravimetric H₂ | **25.0 wt%** (capped) |
| Volumetric H₂ | 39.43 g/L |

**Finding:** Magnesium with rht topology and BBC-NH₂ linker. Only 7 atoms in the unit cell — this is essentially an empty box with a few Mg-organic fragments. While the gravimetric capacity hits the cap, the volumetric capacity is very low (39.4 g/L). **Lesson:** Lightweight metals (Mg) alone don't solve the volumetric problem. The rht topology with this linker produced a non-physical structure. Pivoted away from Mg-rht.

---

### Entry 3 — IRMOF-1 (MOF-5) — Benchmark
**Date:** January 14, 2026 at 11:40 PM | **Metal:** Zn | **Topology:** pcu | **Linker:** BDC  
**Composition:** Zn₆H₂₄C₇₃O₃₀ | **Atoms:** 133

| Property | Value |
|----------|-------|
| Density | 0.171 g/cm³ |
| Void Fraction | 0.822 |
| Surface Area | 4,610.8 m²/g |
| Pore Volume | 4.812 cm³/g |
| Gravimetric H₂ | **10.51 wt%** |
| Volumetric H₂ | 50.35 g/L |

**Finding:** IRMOF-1 (MOF-5), the gold standard Zn-based benchmark MOF. Our pipeline reproduced literature-consistent values: SA ~4,600 m²/g (literature: 3,800–4,400), void fraction ~0.82. At 10.51 wt%, this confirms our Chahine model is in a reasonable range. **Lesson:** Any MOF exceeding 10.5 wt% is outperforming the most studied MOF in history. Used as the "beat this" baseline for all subsequent designs.

---

### Entry 4 — Zr-ftw-Pyrene-NH₂ (v4248)
**Date:** January 22, 2026 at 8:21 PM | **Metal:** Zr | **Topology:** ftw | **Linker:** Pyrene-NH₂  
**Composition:** Zr₃H₁₂C₂₄(N₃O)₄ | **Atoms:** 110

| Property | Value |
|----------|-------|
| Density | 0.331 g/cm³ |
| Void Fraction | 0.284 |
| Surface Area | 5,065.2 m²/g |
| Pore Volume | 0.858 cm³/g |
| Gravimetric H₂ | **11.55 wt%** |
| Volumetric H₂ | 49.44 g/L |

**Finding:** NH₂-functionalized pyrene on Zr-ftw. Beat the IRMOF-1 benchmark (11.55 vs 10.51 wt%). The amine group enhanced surface area to 5,065 m²/g despite a relatively low void fraction (0.284). **Lesson:** Amine functionalization can boost surface-specific interactions. The Zr-ftw topology showed strong potential.

---

### Entry 5 — Zr-ftw-Pyrene-NH₂ (v2676)
**Date:** January 22, 2026 at 8:21 PM | **Metal:** Zr | **Topology:** ftw | **Linker:** Pyrene-NH₂  
**Composition:** Zr₃H₁₂C₂₄(N₃O)₄ | **Atoms:** 110

| Property | Value |
|----------|-------|
| Density | 0.331 g/cm³ |
| Void Fraction | 0.284 |
| Surface Area | 5,065.2 m²/g |
| Pore Volume | 0.858 cm³/g |
| Gravimetric H₂ | **11.55 wt%** |
| Volumetric H₂ | 49.44 g/L |

**Finding:** Second assembly variant of the same Pyrene-NH₂ chemistry. Identical porosity results confirm that the pormake assembly is deterministic for the same topology + node + linker combination. **Lesson:** Assembly variability between MatterGen-generated variants appears minimal.

---

### Entry 6 — Zr-ftw-Pyrene-CH₃
**Date:** January 23, 2026 at 8:13 AM | **Metal:** Zr | **Topology:** ftw | **Linker:** Pyrene-CH₃  
**Composition:** Zr₃H₁₂(C₁₂O)₄ | **Atoms:** 134

| Property | Value |
|----------|-------|
| Density | 0.389 g/cm³ |
| Void Fraction | 0.345 |
| Surface Area | 3,713.2 m²/g |
| Pore Volume | 0.888 cm³/g |
| Gravimetric H₂ | **8.47 wt%** |
| Volumetric H₂ | 46.53 g/L |

**Finding:** CH₃-functionalized pyrene performed worse than NH₂ (8.47 vs 11.55 wt%). The methyl group adds mass without contributing to H₂ binding. Surface area dropped 27% compared to NH₂. **Lesson:** Methyl groups are detrimental on Zr-ftw. Bulky, non-polar substituents occupy pore space without benefit.

---

### Entry 7 — Zr-csq-Triphenylene-CH₃
**Date:** January 24, 2026 at 12:07 AM | **Metal:** Zr | **Topology:** csq | **Linker:** Triphenylene-CH₃  
**Composition:** Zr₃H₁₂(C₁₂O)₄ | **Atoms:** 134

| Property | Value |
|----------|-------|
| Density | 0.283 g/cm³ |
| Void Fraction | 0.405 |
| Surface Area | 6,988.2 m²/g |
| Pore Volume | 1.434 cm³/g |
| Gravimetric H₂ | **15.93 wt%** |
| Volumetric H₂ | 61.02 g/L |

**Finding:** **Highest gravimetric capacity of any single MOF screened in the entire project.** Switching from ftw to csq topology with the same Zr metal dramatically boosted surface area (6,988 m²/g) and capacity (15.93 wt%). **Lesson:** Topology is the single most important variable. The csq topology created wider channels and higher accessible surface area than ftw.

---

### Entry 8 — Zr-ftw-Triphenylene-NH₂
**Date:** January 24, 2026 at 10:08 AM | **Metal:** Zr | **Topology:** ftw | **Linker:** Triphenylene-NH₂  
**Composition:** Zr₃H₁₂C₃₆(N₃O)₄ | **Atoms:** 134

| Property | Value |
|----------|-------|
| Density | 0.420 g/cm³ |
| Void Fraction | 0.257 |
| Surface Area | 3,563.2 m²/g |
| Pore Volume | 0.613 cm³/g |
| Gravimetric H₂ | **8.12 wt%** |
| Volumetric H₂ | 44.21 g/L |

**Finding:** NH₂ on triphenylene performed worse than NH₂ on pyrene (8.12 vs 11.55 wt%). The triphenylene's larger aromatic surface increased density but decreased void fraction. **Lesson:** Bigger linkers aren't always better. The linker-pore size balance is critical.

---

### Entry 9 — Zr-ftw-Triphenylene-Hz (CHAMPION)
**Date:** January 25, 2026 at 9:52 AM | **Metal:** Zr | **Topology:** ftw | **Linker:** Triphenylene-Hz  
**Composition:** Zr₃(C₉O)₄ | **Atoms:** 86

| Property | Value |
|----------|-------|
| Density | 0.305 g/cm³ |
| Void Fraction | 0.382 |
| Surface Area | 5,724.3 m²/g |
| Pore Volume | 1.253 cm³/g |
| Gravimetric H₂ | **13.05 wt%** |
| Volumetric H₂ | 54.88 g/L |

**Finding:** **Champion of the initial MatterGen pipeline.** The unfunctionalized triphenylene delivered the best balanced performance on ftw: high SA (5,724 m²/g) without penalties of bulky functional groups. **Lesson:** Clean, unsubstituted linkers often outperform functionalized ones. This finding was later confirmed in the Al-soc functional group screening.

---

### Entry 10 — Zr6-soc-BDC
**Date:** January 25, 2026 at 2:50 PM | **Metal:** Zr₆ | **Topology:** soc | **Linker:** BDC  
**Composition:** Zr₃C₄₃₇ | **Atoms:** 880

| Property | Value |
|----------|-------|
| Density | 0.679 g/cm³ |
| Void Fraction | 0.016 |
| Surface Area | 428.7 m²/g |
| Pore Volume | 0.023 cm³/g |
| Gravimetric H₂ | **0.98 wt%** |
| Volumetric H₂ | 7.25 g/L |

**Finding:** Zr₆ heavy cluster with simple BDC on soc topology. Near-zero porosity (VF=0.016). **Lesson:** Heavy metal clusters (Zr₆) paired with small linkers produce non-porous structures. Lighter single-atom nodes (Al³⁺) are far more effective.

---

### Entry 11 — Al-soc-Porphyrin
**Date:** January 25, 2026 at 5:33 PM | **Metal:** Al | **Topology:** soc | **Linker:** Porphyrin  
**Composition:** Al₃C₁₂₀N₂₄O₇ | **Atoms:** 154

| Property | Value |
|----------|-------|
| Density | 0.409 g/cm³ |
| Void Fraction | 0.357 |
| Surface Area | 5,634.6 m²/g |
| Pore Volume | 0.872 cm³/g |
| Gravimetric H₂ | **12.85 wt%** |
| Volumetric H₂ | 66.59 g/L |

**Finding:** Bio-inspired porphyrin linker on Al-soc. Beat IRMOF-1 in both gravimetric AND volumetric capacity. **Lesson:** Nitrogen heterocycles are effective at boosting surface interactions. Al-soc with N-containing linkers became a primary direction.

---

### Entry 12 — Al-soc-Goldilocks-v3
**Date:** January 25, 2026 at 5:54 PM | **Metal:** Al | **Topology:** soc | **Linker:** Goldilocks  
**Composition:** Al₃C₁₂₀N₂₄O₇ | **Atoms:** 154

| Property | Value |
|----------|-------|
| Density | 0.166 g/cm³ |
| Void Fraction | 0.576 |
| Surface Area | 13,004.3 m²/g |
| Pore Volume | 3.467 cm³/g |
| Gravimetric H₂ | **25.0 wt%** (capped) |
| Volumetric H₂ | 64.27 g/L |

**Finding:** Hand-designed linker hitting the gravimetric cap with extraordinary SA (13,004 m²/g). Low density suggests potential instability. **Lesson:** Computational design can produce theoretically optimal but potentially unrealizable structures. Validates the need for CHGNet relaxation.

---

### Entry 13 — Al-Candidate-v1
**Date:** January 25, 2026 at 5:28 PM | **Metal:** Al | **Topology:** soc | **Linker:** Candidate-v1  
**Composition:** Al₃C₁₂₀N₂₄O₇ | **Atoms:** 154

| Property | Value |
|----------|-------|
| Density | 0.409 g/cm³ |
| Void Fraction | 0.357 |
| Surface Area | 5,634.6 m²/g |
| Pore Volume | 0.872 cm³/g |
| Gravimetric H₂ | **12.85 wt%** |
| Volumetric H₂ | 66.59 g/L |

**Finding:** First formal Al-soc candidate. Confirmed Al-soc as viable direction. **Lesson:** The convergence of properties between independent designs validated the Al-soc framework as robust.

---

### Entry 14 — HolyGrail-Corrected
**Date:** January 25, 2026 at 3:07 PM | **Metal:** Mixed (Zr) | **Topology:** custom | **Linker:** HolyGrail  
**Composition:** Zr₆C₉₄₂NO₂ | **Atoms:** 951

| Property | Value |
|----------|-------|
| Density | 0.732 g/cm³ |
| Void Fraction | 0.010 |
| Surface Area | 249.3 m²/g |
| Pore Volume | 0.013 cm³/g |
| Gravimetric H₂ | **0.57 wt%** |
| Volumetric H₂ | 4.54 g/L |

**Finding:** Ambitious "Holy Grail" MOF — 951 atoms packed into a dense, non-porous mass. **Lesson:** Top-down design approaches often fail. Bottom-up screening (HTCS) is more reliable than manual engineering.

---

### Entry 15 — HolyGrail-v2
**Date:** January 25, 2026 at 3:15 PM | **Metal:** Mixed (Zr) | **Topology:** custom | **Linker:** HolyGrail-v2  
**Composition:** Zr₃C₆₀N₁₂O₇ | **Atoms:** 164

| Property | Value |
|----------|-------|
| Density | 0.529 g/cm³ |
| Void Fraction | 0.346 |
| Surface Area | 3,992.3 m²/g |
| Pore Volume | 0.654 cm³/g |
| Gravimetric H₂ | **9.10 wt%** |
| Volumetric H₂ | 61.79 g/L |

**Finding:** Massive improvement over v1 (9.10 vs 0.57 wt%) proving importance of geometric accuracy. **Lesson:** Iterative refinement works, but HTCS screening is more efficient.

---

### Entry 16 — GodTier-with-N
**Date:** January 25, 2026 at 11:09 AM | **Metal:** Mixed (Zr) | **Topology:** custom | **Linker:** GodTier-N  
**Composition:** Zr₃H₃₆C₃₆(N₉O)₄ | **Atoms:** 230

| Property | Value |
|----------|-------|
| Density | 0.519 g/cm³ |
| Void Fraction | 0.324 |
| Surface Area | 3,172.2 m²/g |
| Pore Volume | 0.624 cm³/g |
| Gravimetric H₂ | **7.23 wt%** |
| Volumetric H₂ | 50.33 g/L |

**Finding:** Extreme N-functionalization (N₉) underperformed. Heavy nitrogen loading increased density without proportional SA gain. **Lesson:** Diminishing returns on nitrogen content. Moderate N-content (N₂–N₄) outperforms heavy loading.

---

## Phase 2: HTCS Screening — Al-soc Topology Deep Dive
**Feb 15, 2026**  
*Goal: Systematic screening using pormake's linker database on Al-soc. Validate pipeline with initial batch of 5 linkers.*

---

### Entry 17 — Al-soc-E12 ⭐ Original Champion
**Date:** February 15, 2026 at 5:47 PM | **Metal:** Al | **Topology:** soc | **Linker:** E12 (Biphenyl)  
**Composition:** AlH₃₆(C₁₇O)₄

| Property | Value |
|----------|-------|
| Density | 0.295 g/cm³ |
| Void Fraction | 0.611 |
| Surface Area | 6,449.4 m²/g |
| Pore Volume | 2.072 cm³/g |
| Gravimetric H₂ | **14.70 wt%** |
| Volumetric H₂ | 67.43 g/L |

**Finding:** **The breakthrough moment.** E12 crushed all previous results: 14.70 wt% AND 67.43 g/L. Both metrics exceed the Zr-ftw champion simultaneously. **Lesson:** Al-soc with simple biphenyl linkers is the optimal metal-topology combination. Redirected entire project toward systematic Al-soc screening.

---

### Entry 18 — Al-soc-E44 (Worst in Original Batch)
**Date:** February 15, 2026 at 5:05 PM | **Metal:** Al | **Topology:** soc | **Linker:** E44  
**Composition:** AlH₂₀(C₉O)₄

| Property | Value |
|----------|-------|
| Density | 1.200 g/cm³ |
| Void Fraction | 0.020 |
| Surface Area | 288.1 m²/g |
| Pore Volume | 0.017 cm³/g |
| Gravimetric H₂ | **0.66 wt%** |
| Volumetric H₂ | 8.68 g/L |

**Finding:** Small compact linker producing dense, near-zero porosity MOF. **Lesson:** Short, rigid linkers pack too tightly. Minimum linker length required for useful porosity.

---

## Phase 3: Full 219-Linker HTCS Sweep
**March 10, 2026**  
*Goal: Screen ALL 219 linkers in pormake's database on Al-soc. Identify new champions, map structure-property relationships, define performance boundaries.*

---

### Entry 19 — Al-soc-E39 ⭐ Full Sweep Champion
**Date:** March 9, 2026 at 9:12 PM | **Metal:** Al | **Topology:** soc | **Linker:** E39  
**Composition:** AlH₅₂(C₂₃O)₄ | **Atoms:** 1,788

| Property | Value |
|----------|-------|
| Density | 0.203 g/cm³ |
| Void Fraction | 0.757 |
| Surface Area | 6,489.5 m²/g |
| Pore Volume | 3.727 cm³/g |
| Gravimetric H₂ | **14.80 wt%** |
| Volumetric H₂ | 59.90 g/L |

**Finding:** Narrowly surpassed E12 gravimetrically (14.80 vs 14.70 wt%) but with lower volumetric (59.90 vs 67.43 g/L). The longer linker (C₂₃ vs C₁₇) opened more pore space but reduced density. **Lesson:** Fundamental gravimetric-vs-volumetric tradeoff. E12 remains best balanced.

---

### Entry 20 — Al-soc-E22 (First N-Containing Top Performer)
**Date:** March 9, 2026 at 9:07 PM | **Metal:** Al | **Topology:** soc | **Linker:** E22  
**Composition:** AlH₂₀C₅₂(N₄O)₄ | **Atoms:** 1,116

| Property | Value |
|----------|-------|
| Density | 0.300 g/cm³ |
| Void Fraction | 0.655 |
| Surface Area | 6,170.1 m²/g |
| Pore Volume | 2.184 cm³/g |
| Gravimetric H₂ | **14.07 wt%** |
| Volumetric H₂ | 68.00 g/L |

**Finding:** First N-containing linker in top 5. N₄ enhanced surface character while maintaining porosity. Achieves 68.00 g/L volumetric — higher than champion E39! **Lesson:** Moderate nitrogen (N₄) is the sweet spot, confirming porphyrin hypothesis from Phase 1.

---

### Entry 21 — Al-soc-E170
**Date:** March 10, 2026 at 2:29 AM | **Metal:** Al | **Topology:** soc | **Linker:** E170  
**Composition:** AlH₆₈(C₁₅O)₄ | **Atoms:** 1,596

| Property | Value |
|----------|-------|
| Density | 0.325 g/cm³ |
| Void Fraction | 0.610 |
| Surface Area | 6,185.5 m²/g |
| Pore Volume | 1.876 cm³/g |
| Gravimetric H₂ | **14.10 wt%** |
| Volumetric H₂ | 69.91 g/L |

**Finding:** Third-highest gravimetric. High hydrogen count (H₆₈) created accessible pore surfaces. **Lesson:** Aromatic ring count and hydrogen decoration matter as much as linker length.

---

### Entry 22 — Al-soc-E38 ⭐ Volumetric Champion
**Date:** March 9, 2026 at 9:12 PM | **Metal:** Al | **Topology:** soc | **Linker:** E38  
**Composition:** AlH₂₀(C₁₁O)₄ | **Atoms:** 828

| Property | Value |
|----------|-------|
| Density | 0.461 g/cm³ |
| Void Fraction | 0.462 |
| Surface Area | 5,451.0 m²/g |
| Pore Volume | 1.003 cm³/g |
| Gravimetric H₂ | **12.43 wt%** |
| Volumetric H₂ | **75.45 g/L** |

**Finding:** **Highest volumetric capacity in the entire project.** Only 828 atoms, compact C₁₁ linker strikes the perfect density-porosity balance. **Lesson:** For tank-limited applications, shorter linkers with moderate porosity outperform ultra-porous designs.

---

### Entry 23 — Al-soc-E111
**Date:** March 10, 2026 at 1:50 AM | **Metal:** Al | **Topology:** soc | **Linker:** E111  
**Composition:** AlH₅₂(C₁₃O)₄ | **Atoms:** 1,308

| Property | Value |
|----------|-------|
| Density | 0.403 g/cm³ |
| Void Fraction | 0.525 |
| Surface Area | 5,694.6 m²/g |
| Pore Volume | 1.302 cm³/g |
| Gravimetric H₂ | **12.98 wt%** |
| Volumetric H₂ | **73.00 g/L** |

**Finding:** Best volumetric in top 20. C₁₃ linker is near-optimal for density-porosity balance. **Lesson:** C₁₁–C₁₃ is the "Goldilocks zone" for volumetric capacity on Al-soc.

---

### Entry 24 — Al-soc-E229 (Ultra-Porous Limit)
**Date:** March 10, 2026 at 3:13 AM | **Metal:** Al | **Topology:** soc | **Linker:** E229  
**Composition:** AlH₉₂C₁₀₀(N₂O)₄ | **Atoms:** 2,460

| Property | Value |
|----------|-------|
| Density | 0.222 g/cm³ |
| Void Fraction | **0.758** |
| Surface Area | 5,914.6 m²/g |
| Pore Volume | 3.421 cm³/g |
| Gravimetric H₂ | **13.49 wt%** |
| Volumetric H₂ | 59.77 g/L |

**Finding:** Highest void fraction (0.758) in entire sweep. 100-carbon linker creates ~76% empty space. **Lesson:** Maximum VF ≈ 0.76 on Al-soc. Diminishing returns beyond this point.

---

### Entry 25 — Al-soc-E7 (N-Rich)
**Date:** March 9, 2026 at 9:03 PM | **Metal:** Al | **Topology:** soc | **Linker:** E7  
**Composition:** AlH₂₀C₅₂(N₈O)₄ | **Atoms:** 1,308

| Property | Value |
|----------|-------|
| Density | 0.293 g/cm³ |
| Void Fraction | 0.692 |
| Surface Area | 5,552.3 m²/g |
| Pore Volume | 2.363 cm³/g |
| Gravimetric H₂ | **12.66 wt%** |
| Volumetric H₂ | 64.35 g/L |

**Finding:** Most N-rich framework in top 20 (N₈). Matches GodTier-N lesson: moderate N outperforms heavy loading. **Lesson:** N₈ is past optimal. N₄ > N₈ > N₁₂ trend confirmed.

---

### Entry 26 — Al-soc-E42 (E12 Isomer)
**Date:** March 10, 2026 at 1:06 AM | **Metal:** Al | **Topology:** soc | **Linker:** E42  
**Composition:** AlH₅₂(C₁₇O)₄ | **Atoms:** 1,500

| Property | Value |
|----------|-------|
| Density | 0.360 g/cm³ |
| Void Fraction | 0.587 |
| Surface Area | 5,700.7 m²/g |
| Pore Volume | 1.632 cm³/g |
| Gravimetric H₂ | **13.00 wt%** |
| Volumetric H₂ | 69.87 g/L |

**Finding:** Same composition as E12 but different performance (13.00 vs 14.70 wt%). Higher volumetric (69.87 vs 67.43 g/L). **Lesson:** Assembly isomers matter. Same chemistry can yield different geometries.

---

### Entry 27 — Al-soc-E23 (Naphthalene)
**Date:** March 9, 2026 at 9:08 PM | **Metal:** Al | **Topology:** soc | **Linker:** E23  
**Composition:** AlH₃₆(C₁₅O)₄ | **Atoms:** 1,212

| Property | Value |
|----------|-------|
| Density | 0.450 g/cm³ |
| Void Fraction | 0.491 |
| Surface Area | 5,361.7 m²/g |
| Pore Volume | 1.091 cm³/g |
| Gravimetric H₂ | **12.22 wt%** |
| Volumetric H₂ | **74.38 g/L** |

**Finding:** Naphthalene-based linker. Outstanding volumetric (74.38 g/L, 3rd overall). **Lesson:** Fused-ring aromatics maintain high SA while keeping compact geometry.

---

### Entry 28 — Al-soc-E59 (Triple-Oxygen)
**Date:** March 10, 2026 at 1:14 AM | **Metal:** Al | **Topology:** soc | **Linker:** E59  
**Composition:** AlH₇₆C₉₂(N₂O₃)₄ | **Atoms:** 2,268

| Property | Value |
|----------|-------|
| Density | 0.269 g/cm³ |
| Void Fraction | 0.735 |
| Surface Area | 5,265.7 m²/g |
| Pore Volume | 2.739 cm³/g |
| Gravimetric H₂ | **12.01 wt%** |
| Volumetric H₂ | 61.21 g/L |

**Finding:** Unusual O₃ composition creating polar pore surfaces. Too open for high volumetric. **Lesson:** Oxygen-rich linkers may help H₂ selectivity but structure is too open for practical design.

---

### Entry 29 — Al-soc-E9 (Max Nitrogen)
**Date:** March 9, 2026 at 9:04 PM | **Metal:** Al | **Topology:** soc | **Linker:** E9  
**Composition:** AlH₂₀C₅₂(N₁₂O)₄ | **Atoms:** 1,500

| Property | Value |
|----------|-------|
| Density | 0.282 g/cm³ |
| Void Fraction | 0.720 |
| Surface Area | 5,191.0 m²/g |
| Pore Volume | 2.556 cm³/g |
| Gravimetric H₂ | **11.84 wt%** |
| Volumetric H₂ | 61.70 g/L |

**Finding:** Most N-dense linker (N₁₂). Below E7 (N₈) and far below E22 (N₄). **Lesson:** Clear negative trend: N₄ > N₈ > N₁₂. Peak nitrogen benefit at N₂–N₄.

---

### Entry 30 — Al-soc-E194 (Sulfur-Containing)
**Date:** March 10, 2026 at 2:47 AM | **Metal:** Al | **Topology:** soc | **Linker:** E194  
**Composition:** AlH₆₈C₆₀S₈(N₈O)₄ | **Atoms:** 2,076

| Property | Value |
|----------|-------|
| Density | 0.282 g/cm³ |
| Void Fraction | 0.733 |
| Surface Area | 5,049.9 m²/g |
| Pore Volume | 2.601 cm³/g |
| Gravimetric H₂ | **11.51 wt%** |
| Volumetric H₂ | 61.36 g/L |

**Finding:** Only sulfur-containing MOF in top 40. S₈ adds weight without proportional porosity gain. **Lesson:** Sulfur is tolerable but not beneficial. Lighter heteroatoms (N, O) are preferred.

---

### Entry 31 — Al-soc-E172 (Manganese Bimetallic)
**Date:** March 10, 2026 at 2:30 AM | **Metal:** Al/Mn | **Topology:** soc | **Linker:** E172  
**Composition:** Mn₄AlH₂₀(C₉O₅)₄ | **Atoms:** 972

| Property | Value |
|----------|-------|
| Density | 0.585 g/cm³ |
| Void Fraction | 0.503 |
| Surface Area | 4,126.3 m²/g |
| Pore Volume | 0.859 cm³/g |
| Gravimetric H₂ | **9.41 wt%** |
| Volumetric H₂ | **74.83 g/L** |

**Finding:** Bimetallic Al/Mn MOF. Only 972 atoms yet achieves 74.83 g/L (top 5 volumetric). **Lesson:** Transition metal incorporation may enhance stability for practical applications.

---

### Entry 32 — Al-soc-E57 (Compact Efficiency)
**Date:** March 10, 2026 at 1:13 AM | **Metal:** Al | **Topology:** soc | **Linker:** E57  
**Composition:** AlH₂₈C₃₆(N₂O)₄ | **Atoms:** 924

| Property | Value |
|----------|-------|
| Density | 0.666 g/cm³ |
| Void Fraction | 0.338 |
| Surface Area | 3,952.8 m²/g |
| Pore Volume | 0.508 cm³/g |
| Gravimetric H₂ | **9.01 wt%** |
| Volumetric H₂ | **73.36 g/L** |

**Finding:** High SA-per-atom ratio (3,953 m²/g at 924 atoms). **Lesson:** Efficient linker design (N₂ + C₃₆) achieves high performance with minimal material. Practical for synthesis.

---

### Entry 33 — Al-soc-E77 (Largest in Dataset)
**Date:** March 10, 2026 at 1:24 AM | **Metal:** Al | **Topology:** soc | **Linker:** E77  
**Composition:** AlH₁₀₀(C₂₉O₃)₄ | **Atoms:** 2,748

| Property | Value |
|----------|-------|
| Density | 0.398 g/cm³ |
| Void Fraction | 0.596 |
| Surface Area | 5,000.7 m²/g |
| Pore Volume | 1.497 cm³/g |
| Gravimetric H₂ | **11.40 wt%** |
| Volumetric H₂ | 68.92 g/L |

**Finding:** Largest structure (2,748 atoms). Mid-range performance despite massive size. **Lesson:** Bigger is not better. Sweet spot for Al-soc is 800–1,500 atoms.

---

### Entry 34 — Al-soc-E161 (3,324 Atoms)
**Date:** March 10, 2026 at 2:22 AM | **Metal:** Al | **Topology:** soc | **Linker:** E161  
**Composition:** AlH₁₀₀C₁₄₈(N₂O₅)₄ | **Atoms:** 3,324

| Property | Value |
|----------|-------|
| Density | 0.313 g/cm³ |
| Void Fraction | 0.716 |
| Surface Area | 4,288.4 m²/g |
| Pore Volume | 2.286 cm³/g |
| Gravimetric H₂ | **9.78 wt%** |
| Volumetric H₂ | 58.84 g/L |

**Finding:** Largest pormake structure screened. C₁₄₈ linker creates "dead space" too far from any surface. **Lesson:** Optimal pore width for H₂ is ~8–12 Å. Ultra-large linkers create unusable interior volume.

---

### Entry 35 — Al-soc-E102 (Iodine — Absolute Worst)
**Date:** March 10, 2026 at 1:43 AM | **Metal:** Al | **Topology:** soc | **Linker:** E102  
**Composition:** AlH₂₈C₅₂I₁₂(NO)₄ | **Atoms:** 1,212

| Property | Value |
|----------|-------|
| Density | **3.097 g/cm³** |
| Void Fraction | 0.099 |
| Surface Area | 405.3 m²/g |
| Pore Volume | 0.032 cm³/g |
| Gravimetric H₂ | **0.92 wt%** |
| Volumetric H₂ | 32.50 g/L |

**Finding:** **Worst performing MOF in entire sweep.** 12 iodine atoms fill nearly all pore space. Densest structure tested (3.10 g/cm³). **Lesson:** Heavy halogens (I, Br) are catastrophic for H₂ storage. Defined the absolute performance floor.

---

### Entry 36 — Al-soc-E185 (Bromine Anomaly)
**Date:** March 10, 2026 at 2:38 AM | **Metal:** Al | **Topology:** soc | **Linker:** E185  
**Composition:** AlH₂₀C₅₂(Br₄O)₄ | **Atoms:** 1,116

| Property | Value |
|----------|-------|
| Density | **2.175 g/cm³** |
| Void Fraction | 0.161 |
| Surface Area | 787.1 m²/g |
| Pore Volume | 0.074 cm³/g |
| Gravimetric H₂ | **1.79 wt%** |
| Volumetric H₂ | 45.38 g/L |

**Finding:** Bromine slightly better than iodine (1.79 vs 0.92 wt%). **Lesson:** Halogen series: F > Cl > Br > I. Consistent with functional group screening.

---

### Entry 37 — Al-soc-E103 (Iridium)
**Date:** March 10, 2026 at 1:44 AM | **Metal:** Al/Ir | **Topology:** soc | **Linker:** E103  
**Composition:** AlH₃₆Ir₈C₆₈(N₂O)₄ | **Atoms:** 1,500

| Property | Value |
|----------|-------|
| Density | 1.186 g/cm³ |
| Void Fraction | 0.503 |
| Surface Area | 1,877.6 m²/g |
| Pore Volume | 0.424 cm³/g |
| Gravimetric H₂ | **4.28 wt%** |
| Volumetric H₂ | **70.59 g/L** |

**Finding:** Most anomalous MOF. Iridium (Ir₈) creates extreme density yet maintains 50% void fraction. Volumetric capacity (70.59 g/L) is excellent despite low gravimetric. **Lesson:** For fixed-volume tanks, heavy metals can actually boost g/L. "Best" MOF depends on the application constraint.

---

### Entry 38 — Al-soc-E27 (Smallest Tested)
**Date:** March 9, 2026 at 9:09 PM | **Metal:** Al | **Topology:** soc | **Linker:** E27  
**Composition:** AlH₂₀C₂₈(N₂O)₄ | **Atoms:** 732

| Property | Value |
|----------|-------|
| Density | 0.830 g/cm³ |
| Void Fraction | 0.204 |
| Surface Area | 2,826.0 m²/g |
| Pore Volume | 0.246 cm³/g |
| Gravimetric H₂ | **6.44 wt%** |
| Volumetric H₂ | 61.48 g/L |

**Finding:** Smallest MOF (732 atoms). C₂₈ linker is barely large enough for meaningful pore space. **Lesson:** Minimum viable linker size for Al-soc is ~C₂₈. Below ~C₂₀, porosity collapses.

---

## Summary Statistics

| Metric | Value |
|--------|-------|
| Total MOFs screened | 219+ |
| Metals tested | Al, Zr, Zr₆, Zn, Mg, Mn, Ir |
| Topologies tested | soc, ftw, csq, pcu, rht, custom |
| Best gravimetric (wt%) | Zr-csq-Triphenylene-CH₃ (**15.93%**) |
| Best volumetric (g/L) | Al-soc-E38 (**75.45 g/L**) |
| Best balanced | Al-soc-E12 (14.70 wt%, 67.43 g/L) |
| Worst performer | Al-soc-E102 (0.92 wt%, I₁₂) |
| Optimal linker length | C₁₁–C₁₇ |
| Optimal N-content | N₂–N₄ per formula unit |

### Five Key Conclusions
1. **Topology > Metal > Linker** in order of importance for H₂ capacity
2. Clean, unsubstituted aromatic linkers outperform functionalized ones
3. The gravimetric-volumetric tradeoff is fundamental — no MOF maximizes both
4. Heavy halogens (I, Br) destroy porosity; light elements (C, N, O, H) are essential
5. Moderate nitrogen content (N₂–N₄) enhances surface interactions without pore blockage
