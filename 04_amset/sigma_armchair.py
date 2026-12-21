import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from amset_utils_all import (load_transport_file, plot_carrier_panels, FACTOR_2D, DIRECTIONS, _root)

# direction
TAG = "armchair"
cfg = DIRECTIONS[TAG]

LABEL = cfg["label"]
COMPONENT = cfg["component"]
BASE_DIR = _root()
DATA_DIR = os.path.join(BASE_DIR, cfg["data_dir"])

SHOW = True

temperatures, sigma_3d = load_transport_file(os.path.join(DATA_DIR, "conductivity.dat"), COMPONENT)
sigma_2d = sigma_3d * FACTOR_2D   # S/m

plot_carrier_panels(
    temperatures, sigma_2d,
    ylabel=r"Electrical conductivity $\sigma_{2D}$ (S/m)",
    title=f"2D-corrected electrical conductivity: {LABEL}",
    filename=f"conductivity_2D_{TAG}.png",
    log_y=True, sci_y=True, show=SHOW,
)
