import os, argparse
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("folder")
ap.add_argument("temperature", type=float)
a = ap.parse_args()
T, folder = a.temperature, a.folder

forces = np.load(f"{folder}/forces.npy")
disp   = np.load(f"{folder}/displacements.npy")
ref_pos = np.load(f"{folder}/ref_pos.npy")
ref_cell = np.load(f"{folder}/ref_cell.npy")
E = np.load(f"{folder}/energies.npy")            # eV per cell, from fixed step_E

n_snap, natoms, _ = forces.shape
assert disp.shape == forces.shape and E.shape == (n_snap,)
assert natoms == len(ref_pos), "atom count mismatch with reference"
assert E.std() > 1e-6, "energies are constant -- re-extract them"
print(f"{n_snap} snapshots, {natoms} atoms, "
      f"E std = {E.std()/natoms*1000:.2f} meV/atom")

cart = ref_pos[None] + disp
frac = np.einsum('nij,jk->nik', cart, np.linalg.inv(ref_cell))
frac[:, :, :2] -= np.floor(frac[:, :, :2])       # wrap x,y only

def dump(name, arr):
    with open(f"{folder}/{name}", "w") as f:
        for n in range(n_snap):
            for i in range(natoms):
                f.write("{:20.15f} {:20.15f} {:20.15f}\n".format(*arr[n, i]))

dump("infile.positions", frac)
dump("infile.forces", forces)

# index, time, Etot, Epot, Ekin, T, P, stress(6)
with open(f"{folder}/infile.stat", "w") as f:
    for n in range(n_snap):
        f.write(f"{n+1} {n+1} {E[n]:.8f} {E[n]:.8f} 0.0 {T} "
                "0.0 0.0 0.0 0.0 0.0 0.0 0.0\n")

with open(f"{folder}/infile.meta", "w") as f:
    f.write(f"{natoms}\n{n_snap}\n0\n{T}\n")

print("Wrote positions, forces, stat, meta")
