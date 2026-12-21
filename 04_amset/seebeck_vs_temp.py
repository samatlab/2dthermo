from amset_utils import load_all_directions, choose_common_concentration, compare_plot

SHOW = True

data = load_all_directions()
opt = choose_common_concentration(data)
compare_plot(
    data, opt, "seebeck",
    ylabel=r"Seebeck coefficient $S$ ($\mu$V/K)",
    #title="Seebeck coefficient",
    filename="seebeck_vs_T.png", show=SHOW,
)
