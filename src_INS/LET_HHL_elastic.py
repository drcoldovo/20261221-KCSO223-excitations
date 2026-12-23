import matplotlib.pyplot as plt
import matplotlib
import numpy as np
import pandas as pd
from pathlib import Path


# ========================== Settings ==========================
font = {'size': 22}
matplotlib.rc('font', **font)
plt.rcParams.update({
    "text.usetex": True,})
plt.rc('text.latex', preamble=r'\usepackage[cm]{sfmath}'
                              r'\usepackage{xfrac}')

norm2p35 = 1.1943e+05
norm3p7 = 1.7598e+04
norm6p78 = 1.0815e+04
norm15p52 = 1.0037e+04


# ========================== Paths ==========================
# get the project root based on this file’s location
try:
    ROOT = Path(__file__).resolve().parent.parent  # if file inside src/
except NameError:
    ROOT = Path.cwd()  # console fallback

DATA_DIR = ROOT / "data"

data_2K = DATA_DIR / 'LET2_HHL_elastic_3p7_2K.txt'
data_40K = DATA_DIR / 'LET2_HHL_elastic_3p7_40K.txt'




# ========================== data ==========================
x = np.linspace(-1.5, 1.5, 61)
y = np.linspace(-8, 8, 81)
a0 = np.loadtxt(data_2K).T * norm3p7 / 1.2
a = np.loadtxt(data_40K).T * norm3p7 /1.2

for i in range(len(y)):
    for j in range(len(x)):
        if not a0[i][j]:
            a0[i][j] = None

for i in range(len(y)):
    for j in range(len(x)):
        if not a[i][j]:
            a[i][j] = None


# ========================== plot ==========================
fig = plt.figure(figsize=(5.3, 5))
ax = plt.axes([0.2, 0.25, 0.6, 0.6])

map0 = ax.pcolor(-x, -y, a0-a, vmin=0, vmax=80000, cmap='jet')
cbar = plt.colorbar(map0, ticks=[0, 40000, 80000])
cbar.ax.set_yticklabels(['0', '40', '80'], fontsize=18)
cbar.ax.get_yaxis().labelpad = 40
cbar.ax.set_ylabel(r'$\frac{\textup{d} \mathit{\sigma}}'
                   r'{\textup{d} \Omega}$ (arb. u.)', rotation=270, fontsize=18)

ax.set_xlabel('$(hh0)$', fontsize=22)
ax.set_ylabel('$(00l)$', fontsize=22)
ax.set_xlim(-1.2, 1.2)
# ax.set_xticks([-0.4, 0, 0.4])
ax.set_ylim(-6, 6)
ax.set_yticks(np.array([-5, 0, 5]),
              [ '-5.0', '0.0', '5.0', ])

plt.title(r'2 K - 40 K, $E_i = 3.7$ meV, LET', fontsize=18)
# plt.gca().set_aspect('equal', adjustable='box')

ax.tick_params(direction='in', right=True, top=True)
ax.set_axisbelow(False)

# plt.legend(loc=1, frameon=False, fontsize=14)
# plt.savefig(ROOT / 'local_figures/LET2_HHL_elastic_bar.svg')
plt.show()

