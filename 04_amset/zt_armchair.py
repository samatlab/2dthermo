import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from amset_utils import (load_transport_file, load_lattice_kappa, plot_carrier_panels, FACTOR_2D, DIRECTIONS, _root)

# set direction

TAG = "armchair"
cfg = DIRECTIONS[TAG]

LABEL = cfg["label"]
COMPONENT = cfg["component"]
BASE_DIR = _root()
DATA_DIR = os.path.join(BASE_DIR, cfg["data_dir"])
KAPPA_DIR = os.path.join(BASE_DIR, cfg["kappa_dir"])

SHOW = True

temperatures, sigma_3d = load_transport_file(os.path.join(DATA_DIR, "conductivity.dat"), COMPONENT)
_, seebeck = load_transport_file(os.path.join(DATA_DIR, "seebeck.dat"), COMPONENT)
_, kappa_e_3d = load_transport_file(os.path.join(DATA_DIR, "thermal_conductivity.dat"), COMPONENT)
_, kappa_L_2d = load_lattice_kappa(KAPPA_DIR, COMPONENT)

kappa_L = np.array([kappa_L_2d[int(T)] for T in temperatures])[:, None]   # (n_T, 1), same for n and p
ZT = (seebeck * 1e-6) ** 2 * (sigma_3d * FACTOR_2D) * temperatures[:, None] \
     / (kappa_e_3d * FACTOR_2D + kappa_L)

## prin ZT values at all temperatures

print(f"\nZT values ({LABEL})")
print("=" * 85)

carrier_labels = [
    "n = 1e18", "n = 1e19", "n = 1e20", "n = 1e21",
    "p = 1e21", "p = 1e20", "p = 1e19", "p = 1e18"
]

for i, T in enumerate(temperatures):
    print(f"\nTemperature = {T:.0f} K")
    print("-" * 85)

    for j, carrier in enumerate(carrier_labels):
        print(f"{carrier:12s} | ZT = {ZT[i, j]:.6f}")

# Maximum ZT for each carrier concentration

print("\n\nMaximum ZT at each carrier concentration")
print("=" * 85)

for j, carrier in enumerate(carrier_labels):
    idx = np.argmax(ZT[:, j])

    print(
        f"{carrier:12s} | "
        f"Maximum ZT = {ZT[idx, j]:.6f} | "
        f"Temperature = {temperatures[idx]:.0f} K"
    )

# Overall maximum ZT

idx_T, idx_C = np.unravel_index(np.argmax(ZT), ZT.shape)

print("\n\nOverall maximum ZT")
print("=" * 85)
print(f"Carrier concentration : {carrier_labels[idx_C]}")
print(f"Temperature           : {temperatures[idx_T]:.0f} K")
print(f"Maximum ZT            : {ZT[idx_T, idx_C]:.6f}")
####
plot_carrier_panels(
    temperatures, ZT,
    ylabel="ZT",
    title=f"Thermoelectric figure of merit (2D-corrected): {LABEL}",
    filename=f"ZT_2D_{TAG}.png",
    log_y=False, sci_y=False, show=SHOW,
)
