from amset_utils import load_all_directions, choose_common_concentration, compare_plot

SHOW = True     # False: save the figure without opening a window

data = load_all_directions()
opt = choose_common_concentration(data)
compare_plot(
    data, opt, "pf",
    ylabel=r"Power factor $S^2\sigma_{2D}$ (W/mK$^2$)",
    filename="power_factor_vs_T.png", sci_y=True, show=SHOW,
)
