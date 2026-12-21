#Shared helpers for the armchair (a = xx) and zigzag (b = yy) transport plots.

import os
import warnings
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter


plt.rcParams.update({
    "font.family": "Times New Roman",
    "font.size": 14,
    "axes.titlesize": 14,
    "axes.labelsize": 14,
    "xtick.labelsize": 14,
    "ytick.labelsize": 14,
    "legend.fontsize": 14,
    "lines.linewidth": 2,
    "axes.linewidth": 2,
    "xtick.major.width": 2,
    "ytick.major.width": 2,
    "mathtext.fontset": "custom",
    "mathtext.rm": "Times New Roman",
    "mathtext.it": "Times New Roman:italic",
    "mathtext.bf": "Times New Roman:bold",
})

# Carrier grid used in every plot (cm^-3), in the order of the 8-column layout.

CONCENTRATIONS = np.array([
     1e18,  1e19,  1e20,  1e21,      # p-type (holes), ascending
    -1e21, -1e20, -1e19, -1e18,      # n-type (electrons), descending
])

# AMSET columns layout
_FILE_LAYOUTS = {
    8:  np.array([1e18, 1e19, 1e20, 1e21, -1e21, -1e20, -1e19, -1e18]) 
}

# 2D thickness normalization

LZ = 22.635    # simulation cell height along z (A)
D = 2.881           # physical monolayer thickness (A)
FACTOR_2D = LZ / D

# TDEP: one folder per temperature
TDEP_TEMPERATURES = (300, 500, 700, 900)
TDEP_FILE_PATTERN = "{T}K/outfile.thermal_conductivity"

_COMPONENT_INDEX = {"xx": 0, "yy": 1}

# The two transport directions and files path
ROOT_DIR = None

ROOT_DIR = None
DIRECTIONS = {
    "armchair": dict(
        label="armchair (a)",
        component="xx",
        data_dir="armchair",
        kappa_dir="armchair/KAPPA_DIR",
    ),
    "zigzag": dict(
        label="zigzag (b)",
        component="yy",
        data_dir="zigzag",
        kappa_dir="zigzag/KAPPA_DIR",
    ),
}

# Plot style of the combined figures: colour = carrier type, line style = direction
CARRIER_COLOR = {"n": "tab:blue", "p": "tab:red"}
DIRECTION_STYLE = {"armchair": dict(ls="-", marker="o"), "zigzag": dict(ls="--", marker="s")}

# Choice of the common concentration shared by all four curve
OPT_TEMPERATURE = None

COMMON_CONCENTRATION = None
# any of the four reaches its single highest ZT.
COMMON_RULE = "sum"


def _root():
    return ROOT_DIR if ROOT_DIR is not None else os.path.dirname(os.path.abspath(__file__))


def _check_component(component):
    if component not in _COMPONENT_INDEX:
        raise ValueError("component must be 'xx' (armchair/a) or 'yy' (zigzag/b)")

# Read files

def load_transport_file(path, component):
    _check_component(component)
    data = np.loadtxt(path, comments="#")
    temperatures = data[:, 0]
    props = data[:, 1:]
    if props.shape[1] % 3:
        raise ValueError(f"{path}: {props.shape[1]} property columns is not a multiple of 3")
    n_file = props.shape[1] // 3
    layout = _FILE_LAYOUTS.get(n_file)
    if layout is None:
        raise ValueError(f"{path}: {n_file} concentrations per file; supported layouts: "
                         f"{sorted(_FILE_LAYOUTS)}. Add yours to _FILE_LAYOUTS in amset_utils.py.")
    props = props.reshape(len(temperatures), n_file, 3)
    cols = []
    for c in CONCENTRATIONS:
        hit = np.where(np.isclose(layout, c, rtol=1e-9))[0]
        if len(hit) != 1:
            raise ValueError(f"{path}: concentration {c:g} cm^-3 is not in the file layout.")
        cols.append(int(hit[0]))
    return temperatures, props[:, cols, _COMPONENT_INDEX[component]]


def parse_tdep_thermal_conductivity(path, component):
    #Parse one TDEP outfile.thermal_conductivity
    _check_component(component)
    data = np.atleast_1d(np.loadtxt(path))
    return float(data[0]), float(data[1 + _COMPONENT_INDEX[component]])


def load_lattice_kappa(kappa_dir, component, temperatures=TDEP_TEMPERATURES):
    #Returns (kappa_L_raw, kappa_L_2d)
    kappa_L_raw = {}
    for expected_T in temperatures:
        path = os.path.join(kappa_dir, TDEP_FILE_PATTERN.format(T=expected_T))
        T_found, kappa = parse_tdep_thermal_conductivity(path, component)
        T_found = int(round(T_found))
        if T_found != expected_T:
            print(f"Warning: {path} reports T={T_found} K, but was listed under {expected_T} K.")
        kappa_L_raw[T_found] = kappa
    return kappa_L_raw, {T: k * FACTOR_2D for T, k in kappa_L_raw.items()}


def _check_carrier_signs(seebeck, source):
    for name, sign in (("p", +1), ("n", -1)):
        cols = [i for i, c in enumerate(CONCENTRATIONS) if np.sign(c) == sign and abs(c) <= 1e19]
        if np.any(np.sign(seebeck[:, cols]) != sign):
            warnings.warn(f"{source}: Seebeck of the {name}-type columns has the wrong sign at "
                          "low doping. Check the column order of the .dat file.")


def load_properties(data_dir, kappa_dir, component):
    #2D-corrected transport properties for one direction (component 'xx' or 'yy').
    T, sig3 = load_transport_file(os.path.join(data_dir, "conductivity.dat"), component)
    _, seebeck = load_transport_file(os.path.join(data_dir, "seebeck.dat"), component)
    _, ke3 = load_transport_file(os.path.join(data_dir, "thermal_conductivity.dat"), component)
    _, kL_2d = load_lattice_kappa(kappa_dir, component)
    _check_carrier_signs(seebeck, os.path.join(data_dir, "seebeck.dat"))

    missing = [t for t in T if int(round(t)) not in kL_2d]
    if missing:
        raise ValueError(f"No TDEP lattice kappa for T = {missing} K (have {sorted(kL_2d)}).")
    kappa_L = np.array([kL_2d[int(round(t))] for t in T])

    sigma = sig3 * FACTOR_2D
    kappa_e = ke3 * FACTOR_2D
    kappa_tot = kappa_e + kappa_L[:, None]
    pf = (seebeck * 1e-6) ** 2 * sigma
    zt = pf * T[:, None] / kappa_tot
    return dict(T=T, sigma=sigma, seebeck=seebeck, kappa_e=kappa_e, kappa_L=kappa_L,
                kappa_tot=kappa_tot, pf=pf, zt=zt)


def load_all_directions():
    #Read both directions from their folders
    out = {}
    for name, cfg in DIRECTIONS.items():
        out[name] = load_properties(os.path.join(_root(), cfg["data_dir"]),
                                    os.path.join(_root(), cfg["kappa_dir"]),
                                    cfg["component"])
    Ts = [np.asarray(p["T"]) for p in out.values()]
    for name, t in zip(out, Ts):
        if t.shape != Ts[0].shape or not np.allclose(t, Ts[0]):
            raise ValueError(f"Temperature grid of '{name}' differs from the first direction: {t} vs {Ts[0]}")
    return out

# Generic helpers
def split_carriers(values, concentrations=CONCENTRATIONS):
    #Split into n and p-type
    out = {}
    for key, mask in (("n", concentrations < 0), ("p", concentrations > 0)):
        idx = np.where(mask)[0]
        idx = idx[np.argsort(np.abs(concentrations[idx]))]
        out[key] = (np.abs(concentrations[idx]), values[:, idx])
    return out


def temperature_colors(temperatures, cmap_name="coolwarm"):
    #Map each temperature to a color (low T = cool, high T = warm).
    cmap = matplotlib.colormaps[cmap_name]
    t = np.asarray(temperatures, dtype=float)
    norm = (t - t.min()) / (t.max() - t.min())
    return [cmap(n) for n in norm]


def smooth_curve(x, y, n_points=300, log_x=True, log_y=False):
    # smooth plotting
    from scipy.interpolate import PchipInterpolator

    x_fit = np.log10(x) if log_x else np.asarray(x, dtype=float)
    y_fit = np.log10(y) if log_y else y
    pchip = PchipInterpolator(x_fit, y_fit)
    x_fit_smooth = np.linspace(x_fit.min(), x_fit.max(), n_points)
    y_smooth = pchip(x_fit_smooth)
    if log_y:
        y_smooth = 10 ** y_smooth
    return (10 ** x_fit_smooth if log_x else x_fit_smooth), y_smooth


def conc_tex(c):
    #1e20 to '10^{20}',  2e21 to '2\\times10^{21}'
    m, e = f"{abs(c):.0e}".split("e")
    return f"10^{{{int(e)}}}" if m == "1" else rf"{m}\times10^{{{int(e)}}}"


def plot_carrier_panels(temperatures, values, ylabel, title, filename,
                        log_y=False, sci_y=False, dpi=600, show=True):
    #Property vs carrier 
    colors = temperature_colors(temperatures)
    branches = split_carriers(values)

    fig, axes = plt.subplots(1, 2, figsize=(11, 5), sharey=True)
    panels = [
        ("n", "Electron concentration $|n|$ (cm$^{-3}$)", "n-type"),
        ("p", "Hole concentration $p$ (cm$^{-3}$)", "p-type"),
    ]
    for ax, (key, xlabel, name) in zip(axes, panels):
        conc, vals = branches[key]
        for T, v, color in zip(temperatures, vals, colors):
            x_s, y_s = smooth_curve(conc, v, log_y=log_y)
            ax.plot(x_s, y_s, "-", color=color, label=f"{int(T)} K")
        ax.set_xscale("log")
        ax.set_xlabel(xlabel)
        ax.set_title(name)

    if sci_y:
        fmt = ScalarFormatter(useMathText=True)
        fmt.set_scientific(True)
        fmt.set_powerlimits((0, 0))
        axes[0].yaxis.set_major_formatter(fmt)

    axes[0].set_ylabel(ylabel)
    axes[1].legend(title="Temperature")
    fig.suptitle(title)
    fig.tight_layout()

    print("Saving figure to:", os.path.abspath(filename))
    fig.savefig(filename, dpi=dpi, bbox_inches="tight")

    if show:
        plt.show()
    return fig, axes

# Combined plots vs TEMPERATURE: n/p x armchair/zigzag at ONE common concentration

def choose_common_concentration(all_props, opt_T=None, fixed_conc=None, rule=None,
                                concentrations=CONCENTRATIONS):
    #Choosing common carrier concentration
    opt_T = OPT_TEMPERATURE if opt_T is None else opt_T
    fixed_conc = COMMON_CONCENTRATION if fixed_conc is None else fixed_conc
    rule = COMMON_RULE if rule is None else rule
    if rule not in ("sum", "max"):
        raise ValueError("COMMON_RULE must be 'sum' or 'max'")
    names = list(all_props)
    T = np.asarray(all_props[names[0]]["T"])
    it_fixed = None if opt_T is None else int(np.argmin(np.abs(T - opt_T)))

    def best(zt, col):
        if it_fixed is None:
            it = int(np.argmax(zt[:, col]))
            return float(zt[it, col]), it
        return float(zt[it_fixed, col]), it_fixed

    cols = {}                                   # |n| -> (column n-type, column p-type)
    for a in sorted(set(np.abs(concentrations))):
        cn = np.where(np.isclose(concentrations, -a, rtol=1e-9))[0]
        cp = np.where(np.isclose(concentrations, +a, rtol=1e-9))[0]
        if len(cn) == 1 and len(cp) == 1:
            cols[float(a)] = (int(cn[0]), int(cp[0]))
    if not cols:
        raise ValueError("No |n| value exists for both n- and p-type in CONCENTRATIONS.")

    def score(a):
        vals = [best(all_props[d]["zt"], cols[a][j])[0] for d in names for j in (0, 1)]
        return sum(vals) if rule == "sum" else max(vals)

    if fixed_conc is not None:
        a_sel = next((a for a in cols if np.isclose(a, abs(fixed_conc), rtol=1e-6)), None)
        if a_sel is None:
            raise ValueError(f"COMMON_CONCENTRATION = {fixed_conc:g} is not on the grid for both "
                             f"carriers; available |n|: {sorted(cols)}")
        used_rule = "fixed"
    else:
        a_sel = max(cols, key=score)
        used_rule = rule

    out = {"common": a_sel, "rule": used_rule, "at_edge": a_sel in (min(cols), max(cols)),
           "idx": {"n": cols[a_sel][0], "p": cols[a_sel][1]}, "info": {}}
    for d in names:
        zt = all_props[d]["zt"]
        out["info"][d] = {}
        for key, j in (("n", 0), ("p", 1)):
            zmax, it = best(zt, cols[a_sel][j])
            own_a = max(cols, key=lambda a, j=j, zt=zt: best(zt, cols[a][j])[0])
            out["info"][d][key] = dict(zt_max=zmax, T_best=float(T[it]),
                                       own_conc=own_a, own_zt=best(zt, cols[own_a][j])[0])
    return out


def print_common(opt):
    how = {"sum": "highest total ZT of the four curves", "max": "highest single ZT",
           "fixed": "set by COMMON_CONCENTRATION"}[opt["rule"]]
    print(f"Common concentration |n| = {opt['common']:.0e} cm^-3 for n/p and armchair/zigzag  ({how})")
    for d, cfg in DIRECTIONS.items():
        for key, name in (("p", "p-type"), ("n", "n-type")):
            o = opt["info"][d][key]
            line = f"  {cfg['label']:14s} {name}: ZT = {o['zt_max']:.4f} at {o['T_best']:.0f} K"
            if not np.isclose(o["own_conc"], opt["common"], rtol=1e-6):
                loss = 100 * (1 - o["zt_max"] / o["own_zt"])
                line += (f"   (own optimum |n| = {o['own_conc']:.0e}, ZT = {o['own_zt']:.4f}; "
                         f"{loss:.1f}% lower here)")
            print(line)
    if opt["at_edge"]:
        print("  WARNING: the common |n| is at the edge of the computed range; "
              "the true optimum may lie outside it.")


def zt_table(T, zt, concentrations=CONCENTRATIONS):
    #Print ZT for every temperature and concentration, n- and p-type separately.
    branches = split_carriers(zt, concentrations)
    for key, name in (("n", "n-type"), ("p", "p-type")):
        conc, vals = branches[key]
        print(f"\nZT, {name}  (columns: |n| in cm^-3)")
        print("  T (K) | " + " ".join(f"{c:9.0e}" for c in conc))
        for t, row in zip(T, vals):
            print(f"  {int(t):5d} | " + " ".join(f"{v:9.4f}" for v in row))


def compare_plot(all_props, opt, key, ylabel, filename, title=None, sci_y=False, dpi=600, show=True):
    #one axes, four curves at the common concentration: p/n-type x armchair/zigzag.
    T = np.asarray(next(iter(all_props.values()))["T"])
    fig, ax = plt.subplots(figsize=(6, 5))
    for d, cfg in DIRECTIONS.items():
        st = DIRECTION_STYLE[d]
        for ck, cname in (("p", "p-type"), ("n", "n-type")):
            y = all_props[d][key][:, opt["idx"][ck]]
            ## print  values
            print(f"\n{d} | {cname}")
            for temp, val in zip(T, y):
                print(f"  T = {temp:6.1f} K  {key} = {val:.8e}") 
            ## print values
            x_s, y_s = smooth_curve(T, y, log_x=False)
            ax.plot(x_s, y_s, ls=st["ls"], color=CARRIER_COLOR[ck], label=f"{cname}, {cfg['label']}")
            ax.plot(T, y, st["marker"], color=CARRIER_COLOR[ck], ms=6)

    if sci_y:
        fmt = ScalarFormatter(useMathText=True)
        fmt.set_scientific(True)
        fmt.set_powerlimits((0, 0))
        ax.yaxis.set_major_formatter(fmt)

    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel(ylabel)

    if title:
        ax.set_title(
            title + "\n" + rf"$|n|$ = ${conc_tex(opt['common'])}$ cm$^{{-3}}$",
            fontsize=13,
        )

    ax.legend(fontsize=12, loc="best")
    fig.tight_layout()
    fig.savefig(filename, dpi=dpi)
    print("saved", filename)
    if show:
        plt.show()
    return fig, ax


def compare_lattice_plot(all_props, ylabel, filename, title=None, dpi=600, show=True):
    #Lattice thermal conductivity vs T, armchair and zigzag (independent of doping)
    T = np.asarray(next(iter(all_props.values()))["T"])
    fig, ax = plt.subplots(figsize=(6, 5))
    for d, cfg in DIRECTIONS.items():
        st = DIRECTION_STYLE[d]
        y = all_props[d]["kappa_L"]
        ## print  values
        print(f"\n{d}")
        for temp, val in zip(T, y):
            print(f"  T = {temp:6.1f} K  kappa_L = {val:.8e} W/mK")
        ## print values
        x_s, y_s = smooth_curve(T, y, log_x=False)
        ax.plot(x_s, y_s, ls=st["ls"], color="black", label=cfg["label"])
        ax.plot(T, y, st["marker"], color="black", ms=6)
    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=13)
    ax.legend(fontsize=12, loc="best")
    fig.tight_layout()
    fig.savefig(filename, dpi=dpi)
    print("saved", filename)
    if show:
        plt.show()
    return fig, ax
