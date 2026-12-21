import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from amset_utils import (load_transport_file, plot_carrier_panels, FACTOR_2D, DIRECTIONS, _root)

# set direction
TAG = "armchair"
cfg = DIRECTIONS[TAG]

LABEL = cfg["label"]
COMPONENT = cfg["component"]
BASE_DIR = _root()
DATA_DIR = os.path.join(BASE_DIR, cfg["data_dir"])

SHOW = True

temperatures, kappa_e_3d = load_transport_file(os.path.join(DATA_DIR, "thermal_conductivity.dat"), COMPONENT)
kappa_e_2d = kappa_e_3d * FACTOR_2D   # W/mK

plot_carrier_panels(
    temperatures, kappa_e_2d,
    ylabel=r"Electronic thermal conductivity $\kappa_{e,2D}$ (W/mK)",
    title=f"2D-corrected electronic thermal conductivity: {LABEL}",
    filename=f"thermal_conductivity_2D_{TAG}.png",
    log_y=True, sci_y=True, show=SHOW,
)
