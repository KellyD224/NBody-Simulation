"""Plot signed conservation changes from the original CSV results, without rerunning simulations."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--data-dir', type=Path, default=root / 'data/integrator_results')
parser.add_argument('--output', type=Path, default=root / 'figures/three_body_conservation_signed.png')
args = parser.parse_args()

fig, axes = plt.subplots(2, 1, figsize=(4.2, 5.6), sharex=True, layout='constrained')
for name, label, color in [('original', 'Original scheme', '#1f77b4'), ('leapfrog', 'Leapfrog', '#ff7f0e')]:
    time, E, L = np.loadtxt(args.data_dir / f'{name}_conservation.csv', delimiter=',', skiprows=1, usecols=(1, 4, 5), unpack=True)
    # These expressions are algebraically E/E0 - 1 and L/L0 - 1.
    # Subtract first to preserve accuracy for very small changes.
    relative_E = (E - E[0]) / E[0]
    relative_L = (L - L[0]) / L[0]
    for ax, values in zip(axes, (relative_E, relative_L)):
        ax.plot(time, values, label=label, color=color, linewidth=0.9)

# A symmetric log scale displays negative, positive, and zero changes.
# Values close to zero are shown on a linear scale.
def tick_label(y, pos):
    if y == 0:
        return '0'
    e = int(round(np.log10(abs(y))))
    return rf'$'+ ('-' if y < 0 else '') + rf'10^{{{e}}}$'

for ax, ylabel in zip(axes, (r'$E(t)/E(0)-1$', r'$L_z(t)/L_z(0)-1$')):
    ax.set_yscale('symlog', linthresh=1e-15, linscale=0.5)
    ax.set_ylim(-4e-4, 4e-4)
    ax.set_xlim(0, 365)
    ax.yaxis.set_major_locator(FixedLocator([-1e-4,-1e-8,-1e-12,0,1e-12,1e-8,1e-4]))
    ax.yaxis.set_major_formatter(FuncFormatter(tick_label))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_ylabel(ylabel, fontsize=11)
    ax.tick_params(labelsize=10)
    ax.grid(True, color='0.8', linewidth=0.5, alpha=0.7)
    ax.axhline(0, color='0.35', linewidth=0.6, linestyle='--', zorder=0)
axes[0].legend(loc='upper left', fontsize=9, frameon=True)
axes[-1].set_xlabel('Time (days)', fontsize=11)
args.output.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(args.output, dpi=300, bbox_inches='tight', facecolor='white')
