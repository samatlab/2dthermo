import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from amset_utils import (load_transport_file, plot_carrier_panels, FACTOR_2D, DIRECTIONS, _root)

# set  direction
TAG = "zigzag"
cfg = DIRECTIONS[TAG]

LABEL = cfg["label"]
COMPONENT = cfg["component"]
BASE_DIR = _root()
DATA_DIR = os.path.join(BASE_DIR, cfg["data_dir"])

SHOW = True

temperatures, sigma_3d = load_transport_file(os.path.join(DATA_DIR, "conductivity.dat"), COMPONENT)
_, seebeck = load_transport_file(os.path.join(DATA_DIR, "seebeck.dat"), COMPONENT)   # microV/K

power_factor = (seebeck * 1e-6) ** 2 * (sigma_3d * FACTOR_2D)   # W/(m K^2)

plot_carrier_panels(
    temperatures, power_factor,
    ylabel=r"Power factor $S^2\sigma_{2D}$ (W/mK$^2$)",
    title=f"2D-corrected power factor: {LABEL}",
    filename=f"power_factor_2D_{TAG}.png",
    log_y=True, sci_y=True, show=SHOW,
)
