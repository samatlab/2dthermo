from amset_utils import load_all_directions, choose_common_concentration, compare_plot

SHOW = True

data = load_all_directions()
opt = choose_common_concentration(data)
compare_plot(
    data, opt, "sigma",
    ylabel=r"Electrical conductivity $\sigma_{2D}$ (S/m)",
    #title="2D-corrected electrical conductivity",
    filename="conductivity_vs_T.png", sci_y=True, show=SHOW,
)
