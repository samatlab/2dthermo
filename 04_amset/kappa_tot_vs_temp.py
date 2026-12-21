from amset_utils import load_all_directions, choose_common_concentration, compare_plot

SHOW = True     # False: save the figure without opening a window

data = load_all_directions()
opt = choose_common_concentration(data)
compare_plot(
    data, opt, "kappa_tot",
    ylabel=r"Total thermal conductivity $\kappa_{2D}$ (W/mK)",
    #title="2D-corrected total thermal conductivity",
    filename="kappa_total_vs_T.png", show=SHOW,
)
