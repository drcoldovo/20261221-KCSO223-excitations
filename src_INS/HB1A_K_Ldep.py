import matplotlib.pyplot as plt
import matplotlib
import numpy as np
import pandas as pd
from pathlib import Path

import re
from scipy.optimize import curve_fit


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
    ROOT = Path(__file__).resolve().parent.parent  # if file inside src/
except NameError:
    ROOT = Path.cwd()  # console fallback

DATA_DIR = ROOT / "data"

data_0 = DATA_DIR / 'HB1A_exp0974_scan0179.dat'
data_1 = DATA_DIR / 'HB1A_exp0974_scan0160.dat'
data_2 = DATA_DIR / 'HB1A_exp0974_scan0188.dat'



# ========================== data ==========================
names = ['#', 'h', 'k', 'l', 'time', 'detector', 'monitor', 'mcu', 'm2', 's1', 's2', 'sgl', 'sgu', 'slita_bt', 'slita_lf',
         'slita_rt', 'slita_tp', 'stl', 'stu', 'a1', 'a2', 'q', 'ei', 'ef', 'e', 'vti', 'sample', 'temp', 'dr_tsample', 'dr_temp']
names_s1 = ['#', 's1', 'time', 'detector', 'monitor', 'mcu', 'm2', 's2', 'sgl', 'sgu', 'slita_bt', 'slita_lf',
         'slita_rt', 'slita_tp', 'stl', 'stu', 'a1', 'a2', 'q', 'h', 'k', 'l', 'ei', 'ef', 'e', 'vti', 'sample', 'temp', 'dr_tsample', 'dr_temp']
df = pd.read_csv(data_0, sep='\s+', skiprows=30, skipfooter=4, names=names)
df1 = pd.read_csv(data_1, sep='\s+', skiprows=30, skipfooter=4, names=names)
df2 = pd.read_csv(data_2, sep='\s+', skiprows=30, skipfooter=4, names=names)


# ========================== plot ==========================
fig = plt.figure(figsize=(5.3, 5))
ax = plt.axes([0.25, 0.25, 0.6, 0.6])


ax.errorbar(x=df1['l'][:141], y=(df1['detector'][:141] + df2['detector'])/1.5,
            yerr=np.sqrt(df1['detector'][:141] + df2['detector'])/1.5,
            color='#66ba46', marker='o', mfc='w', ms=4, capsize=3, lw=0.5, label='1.5 K', zorder=2)
ax.errorbar(x=df['l'], y=df['detector']/1.5, yerr=np.sqrt(df['detector'])/1.5,
            color='#1240AB', marker='o', mfc='w', ms=4, capsize=3, lw=0.5, label='8 K', zorder=1.5)

ax.set_xlim(0, 6)
# ax.set_xticks([0.2, 0.4, 0.6, 0.8, 1.0, 1.2])
ax.set_ylim(0, 300)
# ax.set_yticks([])

ax.set_xlabel(r'$(\frac{1}{3}\frac{1}{3}l)$', fontsize=22)
ax.set_ylabel(r'Intensity (counts/ min)', fontsize=22)
ax.set_title(' ', fontsize=22)

ax.tick_params(direction='in', right=True, top=True)
ax.set_axisbelow(False)

plt.legend(loc=1, frameon=False, fontsize=18)
# plt.savefig(ROOT / 'local_figures/HB1A_lcut.svg')
plt.show()