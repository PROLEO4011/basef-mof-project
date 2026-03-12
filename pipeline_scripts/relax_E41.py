"""Relax E41 champion MOF with CHGNet on GPU."""
import os, sys, time, warnings
import numpy as np
warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")

BASE = os.path.dirname(os.path.abspath(__file__))
INPUT_CIF = os.path.join(BASE, "htcs_cifs", "htcs_E41_scaled.cif")
OUTPUT_CIF = os.path.join(BASE, "htcs_cifs", "htcs_E41_relaxed.cif")

print("=" * 60)
print("CHGNet Relaxation — E41 Champion MOF")
print("=" * 60)

print("\nLoading CHGNet...", flush=True)
from chgnet.model import CHGNet
from chgnet.graph import CrystalGraphConverter
from chgnet.model.dynamics import CHGNetCalculator
from ase.io import read as ase_read, write as ase_write
from ase.optimize import FIRE
from ase.filters import FrechetCellFilter

model = CHGNet.load()
model.graph_converter = CrystalGraphConverter(algorithm="legacy")

atoms = ase_read(INPUT_CIF)
print(f"  Atoms: {len(atoms)}")
print(f"  Cell volume: {atoms.get_volume():.0f} Å³")

# Try GPU first
device = "cuda"
try:
    import torch
    if not torch.cuda.is_available():
        device = "cpu"
except:
    device = "cpu"

atoms.calc = CHGNetCalculator(model=model, use_device=device)
print(f"  Device: {device}")
sys.stdout.flush()

t0 = time.time()

# Stage 1: atoms-only
print(f"\nStage 1: Atoms-only (80 steps, fmax=5.0)...", flush=True)
opt1 = FIRE(atoms, logfile=None)
opt1.run(fmax=5.0, steps=80)
e1 = atoms.get_potential_energy()
f1 = np.max(np.abs(atoms.get_forces()))
print(f"  E={e1:.1f} eV, |F|max={f1:.2f} eV/Å")
print(f"  Time: {time.time()-t0:.0f}s")
sys.stdout.flush()

# Stage 2: full cell
print(f"\nStage 2: Full cell (120 steps, fmax=0.5)...", flush=True)
t1 = time.time()
opt2 = FIRE(FrechetCellFilter(atoms), logfile=None)
opt2.run(fmax=0.5, steps=120)
e2 = atoms.get_potential_energy()
f2 = np.max(np.abs(atoms.get_forces()))
print(f"  E={e2:.1f} eV, |F|max={f2:.2f} eV/Å")
print(f"  Time: {time.time()-t1:.0f}s")
sys.stdout.flush()

# Save
ase_write(OUTPUT_CIF, atoms)

total = time.time() - t0
print(f"\n{'='*60}")
print(f"DONE in {total:.0f}s ({total/60:.1f} min)")
print(f"Saved: {OUTPUT_CIF}")
print(f"{'='*60}")
