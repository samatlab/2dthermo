import os, re, sys, glob, argparse
import numpy as np
from ase.io import read

ap = argparse.ArgumentParser()
ap.add_argument("results_dir")
ap.add_argument("out_folder")
ap.add_argument("--ref", default="infile.ssposcar")
ap.add_argument("--pattern", default="vasprun.xml")
a = ap.parse_args()

def natural_key(s):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]

paths = sorted(glob.glob(os.path.join(a.results_dir, "**", a.pattern),
                         recursive=True), key=natural_key)
if not paths:
    sys.exit(f"No files matching {a.pattern} under {a.results_dir}")

ref = read(a.ref, format="vasp")
natoms, ref_pos, ref_cell = len(ref), ref.get_positions(), np.array(ref.cell)
ref_sym = ref.get_chemical_symbols()

def mic_2d(vec, cell):
    frac = np.linalg.solve(cell.T, vec)
    frac[:2] -= np.round(frac[:2])      # x,y periodic; z not wrapped
    return cell.T @ frac

F, U, E, names = [], [], [], []
for p in paths:
    try:
        s = read(p, format="vasp-xml")
        f = s.get_forces()
        e = s.get_potential_energy()
    except Exception as ex:
        print(f"{p} FAILED ({type(ex).__name__}: {ex})"); continue
    if len(s) != natoms or s.get_chemical_symbols() != ref_sym:
        print(f"{p} SKIPPED (atom count/species order mismatch)"); continue
    u = np.array([mic_2d(d, ref_cell) for d in s.get_positions() - ref_pos])
    F.append(f); U.append(u); E.append(e); names.append(p)

F, U, E = map(np.array, (F, U, E))
print(f"{len(E)} ok / {len(paths)} found")
print(f"Energy per atom (eV): mean {E.mean()/natoms:.5f}, "
      f"std {E.std()/natoms*1000:.3f} meV/atom")
if E.std() < 1e-6:
    sys.exit("Energies are constant -- something is wrong, nothing saved.")
print(f"max |u| = {np.abs(U).max():.3f} A, force rms = {np.sqrt((F**2).mean()):.3f} eV/A")

os.makedirs(a.out_folder, exist_ok=True)
np.save(f"{a.out_folder}/forces.npy", F)
np.save(f"{a.out_folder}/displacements.npy", U)
np.save(f"{a.out_folder}/energies.npy", E)          # eV per cell
np.save(f"{a.out_folder}/ref_pos.npy", ref_pos)
np.save(f"{a.out_folder}/ref_cell.npy", ref_cell)
open(f"{a.out_folder}/snapshot_order.txt", "w").write("\n".join(names))
