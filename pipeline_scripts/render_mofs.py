"""
Render 3D structure images of all 40 significant MOFs from CIF files.
Uses matplotlib 3D projection with element-specific colors and sizes.
"""
import os, sys, csv, warnings
import numpy as np
warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from pymatgen.core import Structure
from pymatgen.core.periodic_table import Element

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "40_significant_mofs.csv")
OUT_DIR = os.path.join(BASE, "mof_images")
os.makedirs(OUT_DIR, exist_ok=True)

# Element colors (CPK coloring scheme)
ELEMENT_COLORS = {
    "H": "#FFFFFF", "C": "#909090", "N": "#3050F8", "O": "#FF0D0D",
    "F": "#90E050", "S": "#FFFF30", "Cl": "#1FF01F", "Br": "#A62929",
    "I": "#940094", "Al": "#BFA6A6", "Zr": "#94FFFF", "Zn": "#7D80B0",
    "Mg": "#8AFF00", "Mn": "#9C7AC7", "Ir": "#175487", "Fe": "#E06633",
    "Cu": "#C88033", "Si": "#F0C8A0", "P": "#FF8000", "B": "#FFB5B5",
    "Ca": "#3DFF00", "Ti": "#BFC2C7",
}

ELEMENT_SIZES = {
    "H": 15, "C": 40, "N": 40, "O": 40, "F": 35, "S": 50,
    "Cl": 45, "Br": 55, "I": 60, "Al": 55, "Zr": 65, "Zn": 55,
    "Mg": 55, "Mn": 55, "Ir": 65, "Fe": 55, "Cu": 55,
}

MAX_ATOMS_DISPLAY = 500  # Cap for readability

def render_mof(struct, name, out_path, wt_pct="", vol_gl=""):
    """Render a single MOF structure as a 3D image."""
    fig = plt.figure(figsize=(10, 8), facecolor="#1a1a2e")
    ax = fig.add_subplot(111, projection="3d", facecolor="#1a1a2e")

    # Get cartesian coords
    coords = struct.cart_coords
    species = [str(sp) for sp in struct.species]

    # Subsample if too many atoms
    n = len(coords)
    if n > MAX_ATOMS_DISPLAY:
        idx = np.random.RandomState(42).choice(n, MAX_ATOMS_DISPLAY, replace=False)
        coords = coords[idx]
        species = [species[i] for i in idx]
        n = MAX_ATOMS_DISPLAY

    # Colors and sizes
    colors = [ELEMENT_COLORS.get(sp, "#CCCCCC") for sp in species]
    sizes = [ELEMENT_SIZES.get(sp, 40) for sp in species]

    # Plot atoms
    ax.scatter(
        coords[:, 0], coords[:, 1], coords[:, 2],
        c=colors, s=sizes, alpha=0.85, edgecolors="black", linewidths=0.3,
        depthshade=True
    )

    # Draw bonds (connect atoms within 1.8 Angstrom, skip H-H)
    bond_cutoff = 1.85
    if n <= 300:
        for i in range(n):
            for j in range(i + 1, n):
                d = np.linalg.norm(coords[i] - coords[j])
                if d < bond_cutoff and not (species[i] == "H" and species[j] == "H"):
                    ax.plot(
                        [coords[i, 0], coords[j, 0]],
                        [coords[i, 1], coords[j, 1]],
                        [coords[i, 2], coords[j, 2]],
                        color="#555555", alpha=0.3, linewidth=0.5
                    )

    # Draw unit cell edges
    lattice = struct.lattice
    origin = np.array([0, 0, 0])
    a, b, c = lattice.matrix
    corners = [
        origin, a, b, c,
        a + b, a + c, b + c,
        a + b + c
    ]
    edges = [
        (0, 1), (0, 2), (0, 3),
        (1, 4), (1, 5), (2, 4),
        (2, 6), (3, 5), (3, 6),
        (4, 7), (5, 7), (6, 7)
    ]
    for i, j in edges:
        ax.plot(
            [corners[i][0], corners[j][0]],
            [corners[i][1], corners[j][1]],
            [corners[i][2], corners[j][2]],
            color="#4ecdc4", alpha=0.6, linewidth=1.0, linestyle="--"
        )

    # Style axes
    ax.set_xlabel("x (Å)", color="white", fontsize=8)
    ax.set_ylabel("y (Å)", color="white", fontsize=8)
    ax.set_zlabel("z (Å)", color="white", fontsize=8)
    ax.tick_params(colors="white", labelsize=6)
    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.xaxis.pane.set_edgecolor("#333333")
    ax.yaxis.pane.set_edgecolor("#333333")
    ax.zaxis.pane.set_edgecolor("#333333")
    ax.grid(True, alpha=0.15, color="white")

    # Title
    comp = struct.composition.reduced_formula
    title = f"{name}\n{comp}  |  {len(struct)} atoms"
    if wt_pct:
        title += f"  |  {wt_pct} wt%  |  {vol_gl} g/L"
    ax.set_title(title, color="white", fontsize=11, fontweight="bold", pad=15)

    # Legend for elements present
    unique_sp = sorted(set(species))
    legend_elements = []
    for sp in unique_sp[:8]:  # max 8 legend items
        c = ELEMENT_COLORS.get(sp, "#CCCCCC")
        legend_elements.append(plt.Line2D([0], [0], marker="o", color="w",
                               markerfacecolor=c, markersize=8, label=sp,
                               markeredgecolor="black", markeredgewidth=0.5))
    ax.legend(handles=legend_elements, loc="upper left", fontsize=7,
              facecolor="#2a2a3e", edgecolor="#4ecdc4", labelcolor="white",
              framealpha=0.8)

    plt.tight_layout()
    plt.savefig(out_path, dpi=150, bbox_inches="tight", facecolor="#1a1a2e")
    plt.close()

# ─── Main ───
with open(CSV_FILE) as f:
    rows = list(csv.DictReader(f))

print(f"{'='*80}")
print(f"Rendering 3D structures for {len(rows)} MOFs")
print(f"Output: {OUT_DIR}")
print(f"{'='*80}")

for i, row in enumerate(rows):
    name = row["MOF_Name"]
    cif_file = row["CIF_File"]

    # Find CIF
    cif_path = None
    for d in [
        os.path.join(BASE, "htcs_cifs"),
        BASE,
        os.path.join(os.path.dirname(BASE), "temp_uploads"),
        os.path.join(os.path.dirname(BASE), "backend", "temp_uploads"),
    ]:
        p = os.path.join(d, cif_file)
        if os.path.exists(p):
            cif_path = p
            break

    if not cif_path:
        print(f"  [{i+1}/{len(rows)}] {name}: CIF NOT FOUND ({cif_file})")
        continue

    out_file = os.path.join(OUT_DIR, f"{name.replace(' ', '_').replace('/', '-')}.png")
    print(f"  [{i+1}/{len(rows)}] {name}...", end=" ", flush=True)

    try:
        s = Structure.from_file(cif_path)
        wt = row.get("H2_wt_pct", "")
        gl = row.get("H2_g_L", "")
        render_mof(s, name, out_file, wt, gl)
        print(f"OK ({len(s)} atoms)")
    except Exception as e:
        print(f"ERROR: {e}")

print(f"\n{'='*80}")
print(f"Done! Images saved to: {OUT_DIR}")
print(f"{'='*80}")
