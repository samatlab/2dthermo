import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from amset_utils_all import (load_transport_file, plot_carrier_panels, DIRECTIONS, _root)
import numpy as np

# set direction
TAG = "armchair"
cfg = DIRECTIONS[TAG]

LABEL = cfg["label"]
COMPONENT = cfg["component"]
BASE_DIR = _root()
DATA_DIR = os.path.join(BASE_DIR, cfg["data_dir"])
KAPPA_DIR = os.path.join(BASE_DIR, cfg["kappa_dir"])

SHOW = True

temperatures, seebeck = load_transport_file(os.path.join(DATA_DIR, "seebeck.dat"), COMPONENT)   # microV/K

plot_carrier_panels(
    temperatures, seebeck,
    ylabel=r"Seebeck coefficient $S$ ($\mu$V/K)",
    title=f"Seebeck coefficient: {LABEL}",
    filename=f"seebeck_{TAG}.png",
    log_y=False, sci_y=False, show=SHOW,
)
