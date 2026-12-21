import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from amset_utils import (load_lattice_kappa, temperature_colors, smooth_curve, DIRECTIONS, _root)

# set direction
TAG = "armchair"
cfg = DIRECTIONS[TAG]

LABEL = cfg["label"]
COMPONENT = cfg["component"]
BASE_DIR = _root()
DATA_DIR = os.path.join(BASE_DIR, cfg["data_dir"])
KAPPA_DIR = os.path.join(BASE_DIR, cfg["kappa_dir"])

SHOW = True

import numpy as np
import matplotlib.pyplot as plt

kappa_L_raw, kappa_L_2d = load_lattice_kappa(KAPPA_DIR, COMPONENT)

temperatures = np.array(sorted(kappa_L_2d))
kappa_2d = np.array([kappa_L_2d[T] for T in temperatures])
colors = temperature_colors(temperatures)

fig, ax = plt.subplots(figsize=(6, 5))
x_s, y_s = smooth_curve(temperatures, kappa_2d, log_x=False)
ax.plot(x_s, y_s, "-", color="gray", zorder=1)
ax.scatter(temperatures, kappa_2d, c=colors, s=70, zorder=2, edgecolor="k", linewidth=0.5)
ax.set_xlabel("Temperature (K)")
ax.set_ylabel(r"Lattice thermal conductivity $\kappa_{L,2D}$ (W/mK)")
ax.set_title(f"2D-corrected $\\kappa_L$: {LABEL}")
fig.tight_layout()
fig.savefig(f"lattice_thermal_conductivity_2D_{TAG}.png", dpi=600)
if SHOW:
    plt.show()

print(f"{LABEL}: component {COMPONENT}")
print("T (K)   kappa_L_raw (W/mK)   kappa_L_2D (W/mK)")
for T in temperatures:
    print(f"{int(T):5d}   {kappa_L_raw[T]:18.4f}   {kappa_L_2d[T]:16.4f}")
