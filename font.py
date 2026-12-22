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


# ========================== Paths ==========================
# get the project root based on this file’s location
try:
    ROOT = Path(__file__).resolve().parent  # if file inside src/
except NameError:
    ROOT = Path.cwd()  # console fallback

DATA_DIR = ROOT / "data/Pmatrix"


# ========================== Plot ==========================
fig = plt.figure(figsize=(5, 6))
ax = plt.axes([0.22, 0.2, 0.67, 0.6])

ax.text(0.05, 0.85, r"$J_{1,1}\ J_{1,2}\ \eta_p=+1\ \eta_p=-1$",)
ax.text(0.05, 0.65, r'$J_{1,1}=J_1(1+\Delta)$',)
ax.text(0.05, 0.45, r'$J_{1,2}=J_1(1-\Delta)$',)
ax.text(0.05, 0.25, r'$J_{1,1}=J_1(1-\Delta)$',)
ax.text(0.05, 0.05, r'$J_{1,2}=J_1(1+\Delta)$',)


plt.savefig(ROOT / 'local_figures/font.svg')
plt.show()

