from amset_utils import load_all_directions, choose_common_concentration, compare_plot

SHOW = True

data = load_all_directions()
opt = choose_common_concentration(data)
compare_plot(
    data, opt, "kappa_e",
    ylabel=r"Electronic thermal conductivity $\kappa_{e,2D}$ (W/mK)",
    #title="2D-corrected electronic thermal conductivity",
    filename="thermal_conductivity_vs_T.png", sci_y=True, show=SHOW,
)
