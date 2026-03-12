"""
Recalculate HTCS Leaderboard — Chahine Rule (77 K, 100 bar)
============================================================
Reads HTCS_Leaderboard.csv, recalculates:
  Gravimetric_wt = Surface_Area_m2g / 500          (Chahine rule)
  Volumetric_gL  = (Gravimetric_wt/100)*density*1000 + 31.0*Void_Fraction
Saves: Corrected_Leaderboard.csv
"""
import os
import sys
import pandas as pd

sys.stdout.reconfigure(encoding='utf-8')

BASE = os.path.dirname(os.path.abspath(__file__))

# === Thermodynamic conditions ===
T_K       = 77     # K
P_bar     = 100    # bar
RHO_H2    = 31.0   # g/L — H2 gas density at 77K, 100bar

# === Read existing leaderboard ===
input_csv = os.path.join(BASE, "HTCS_Leaderboard.csv")
print(f"Reading: {input_csv}")
df = pd.read_csv(input_csv)
print(f"  Found {len(df)} entries\n")

# Normalize column names (handle both old and new column formats)
# Need: density, void_fraction, surface_area
col_map = {}
for c in df.columns:
    cl = c.lower().strip()
    if 'density' in cl:
        col_map['density'] = c
    if 'void' in cl and 'frac' in cl:
        col_map['void_fraction'] = c
    if 'surface' in cl and 'area' in cl:
        col_map['surface_area'] = c

density_col = col_map.get('density', 'Relaxed_Density')
vf_col      = col_map.get('void_fraction', 'Void_Fraction')
sa_col      = col_map.get('surface_area', 'Surface_Area_m2g')

print("Column mapping:")
print(f"  Density:      {density_col}")
print(f"  Void Fraction: {vf_col}")
print(f"  Surface Area:  {sa_col}")
print()

# === Recalculate using Chahine Rule ===
# n_exc (wt%) = surface_area (m2/g) / 500
df['Gravimetric_wt'] = df[sa_col] / 500.0

# n_tot (g/L) = (n_exc/100) * density(g/cm3) * 1000 + rho_H2 * void_fraction
df['Volumetric_gL'] = (df['Gravimetric_wt'] / 100.0) * df[density_col] * 1000.0 \
                     + RHO_H2 * df[vf_col]

# Add condition metadata
df['T_K']       = T_K
df['P_bar']     = P_bar
df['rho_H2_gL'] = RHO_H2
df['Method']    = 'Chahine_SA_div_500'

# Round for cleanliness
df['Gravimetric_wt'] = df['Gravimetric_wt'].round(2)
df['Volumetric_gL']  = df['Volumetric_gL'].round(2)

# Sort by gravimetric uptake descending
df = df.sort_values('Gravimetric_wt', ascending=False)

# === Save Corrected_Leaderboard.csv ===
output_csv = os.path.join(BASE, "Corrected_Leaderboard.csv")
df.to_csv(output_csv, index=False)

# === Print results ===
print("=" * 70)
print(f"CORRECTED LEADERBOARD (Chahine SA/500, {T_K}K/{P_bar}bar, rho_H2={RHO_H2} g/L)")
print("=" * 70)
print()
print(f"{'Linker':<10} {'SA(m2/g)':>10} {'Grav(wt%)':>10} {'Vol(g/L)':>10} {'Density':>10} {'VoidFrac':>10}")
print("-" * 62)
for _, row in df.iterrows():
    lid = row.get('Linker_ID', 'N/A')
    sa  = row[sa_col]
    gw  = row['Gravimetric_wt']
    vl  = row['Volumetric_gL']
    den = row[density_col]
    vf  = row[vf_col]
    print(f"{lid:<10} {sa:>10.1f} {gw:>10.2f} {vl:>10.2f} {den:>10.4f} {vf:>10.4f}")

print()
print(f"Formulas used:")
print(f"  Gravimetric_wt = Surface_Area / 500")
print(f"  Volumetric_gL  = (Gravimetric_wt/100)*density*1000 + {RHO_H2}*Void_Fraction")
print()
print(f"Saved: {output_csv}")
print("DONE.")
