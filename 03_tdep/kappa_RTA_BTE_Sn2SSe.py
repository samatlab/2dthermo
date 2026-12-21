import numpy as np
import matplotlib.pyplot as plt

# Temperatures (K)
T = np.array([300, 500, 700, 900])

# Sn2SSe physical thickness normalization

Lz = 22.633424658       # Angstrom, simulation cell height
d  = 2.880723142        # Angstrom, physical monolayer thickness

normalization_factor = Lz / d

print(f"\n2D normalization factor Lz/d = {normalization_factor:.6f}")
# RTA (Single Mode Approximation)
RTA_kxx = np.array([
    1.0745,   # 300 K
    0.6556,   # 500 K
    0.4127,    # 700 K
    0.3089    # 900 K
])

RTA_kyy = np.array([
    0.6725,     # 300 K
    0.4603,   # 500 K
    0.2419,     # 700 K
    0.1972    # 900 K
])

# Total thermal conductivity
# Full iterative BTE + coherent contribution
TOTAL_kxx = np.array([
    1.6145,    # 300 K
    0.9702,   # 500 K
    0.7035,     # 700 K
    0.5530    # 900 K
])

TOTAL_kyy = np.array([
    0.8599,     # 300 K
    0.6075,   # 500 K
    0.3724,   # 700 K
    0.3112    # 900 K
])

# Apply physical-thickness normalization separately by direction
# (no in-plane averaging)

RTA_kxx_2D = RTA_kxx * normalization_factor
RTA_kyy_2D = RTA_kyy * normalization_factor
TOTAL_kxx_2D = TOTAL_kxx * normalization_factor
TOTAL_kyy_2D = TOTAL_kyy * normalization_factor

# Plot normalized directional thermal conductivity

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
plt.figure(figsize=(6, 5))

plt.plot(T, RTA_kxx_2D, color='#D62728', linestyle='-', marker='o', label='armchair - single mode RTA')

plt.plot(T, RTA_kyy_2D, color='#1F77B4', linestyle='-', marker='o', label='zigzag - single mode RTA')

plt.plot(T, TOTAL_kxx_2D, color='#D62728', linestyle='--', marker='s', label='armchair - full BTE')

plt.plot(T, TOTAL_kyy_2D, color='#1F77B4', linestyle='--', marker='s', label='zigzag - full BTE')

ax = plt.gca()
for spine in ax.spines.values():
    spine.set_linewidth(2)

plt.xlabel('Temperature (K)', fontsize=14)
plt.ylabel(
    r'Thermal conductivity $\kappa_L$ (W m$^{-1}$ K$^{-1}$)',
    fontsize=14
)

ax.tick_params(axis='both', which='major',
               width=2, length=3, direction='out')

plt.legend(fontsize=12)
plt.tight_layout()

# Save
plt.savefig(
    'kl_rta_bte_Sn2SSe.png',
    dpi=600,
    bbox_inches='tight'
)

plt.show()
