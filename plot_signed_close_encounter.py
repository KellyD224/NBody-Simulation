from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt

# Run from the root of the repository.
root = Path(__file__).resolve().parent
data_dir = root / "data" / "integrator_results"
fig_dir = root / "figures"

with (data_dir / "parameters.json").open() as f:
    AU = json.load(f)["AU_m"]

with np.load(data_dir / "simulation_data.npz") as data:
    t = data["t_leapfrog"]
    r = data["r_leapfrog"]

# Distances in the leapfrog simulation.
d1 = np.linalg.norm(r[:, 2] - r[:, 0], axis=1) / AU
d2 = np.linalg.norm(r[:, 2] - r[:, 1], axis=1) / AU

# Calculate the signed relative energy error from the saved total energies.
t_csv, E = np.loadtxt(
    data_dir / "leapfrog_conservation.csv",
    delimiter=",", skiprows=1, usecols=(0, 4), unpack=True
)
if not np.array_equal(t, t_csv):
    raise ValueError("The trajectory and energy time samples do not match.")
energy_error = (E - E[0]) / E[0]

fig, axes = plt.subplots(2, 1, figsize=(9, 7), sharex=True)
axes[0].plot(t / 86400, d1, label="Third body - Sun 1")
axes[0].plot(t / 86400, d2, label="Third body - Sun 2")
axes[0].set_ylabel("Separation (AU)")
axes[0].legend()
axes[0].grid(True, alpha=0.3)

axes[1].plot(t / 86400, energy_error, color="tab:orange")
axes[1].set_xlabel("Time (days)")
axes[1].set_ylabel(r"$E(t)/E(0)-1$")
axes[1].grid(True, alpha=0.3)

fig.tight_layout()
fig_dir.mkdir(exist_ok=True)
fig.savefig(fig_dir / "close_encounter_analysis_signed.png", dpi=300)
plt.close(fig)
