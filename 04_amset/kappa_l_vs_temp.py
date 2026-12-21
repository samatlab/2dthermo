from amset_utils import load_all_directions, choose_common_concentration, compare_plot

SHOW = True

data = load_all_directions()
opt = choose_common_concentration(data)
from amset_utils import compare_lattice_plot

compare_lattice_plot(
    data,
    ylabel=r"Lattice thermal conductivity $\kappa_{L,2D}$ (W/mK)",
    #title="2D-corrected lattice thermal conductivity",
    filename="lattice_thermal_conductivity_vs_T.png", show=SHOW,
)
