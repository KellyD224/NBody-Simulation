# Original numerical exports

## Integrator comparison (integrator_results/)

- original_conservation.csv, leapfrog_conservation.csv: 315361 time samples each, with time in seconds/days, energy in joules, angular momentum in kg m^2/s, and signed relative errors.
- two_body_convergence.csv: maximum position errors versus timestep.
- three_body_robustness.csv: maximum absolute relative conservation errors versus timestep.
- trajectory_convergence.csv: final and maximum position differences for successive timestep refinements.
- close_encounters.csv: minimum separations and time of closest approach for each pair of bodies.
- parameters.json: constants, masses, positions, velocities, timesteps, duration and NumPy version.

The companion NBody_Raw_Trajectories.zip contains the following files for the same directory:

- simulation_data.npz: 100-second trajectories, velocities and times for the main two-body and three-body experiments, analytical positions, and position errors.
- original_scheme_200s.npz, original_scheme_100s.npz, original_scheme_50s.npz: time, positions and conservation errors for the original scheme at each timestep.
- leapfrog_200s.npz, leapfrog_100s.npz, leapfrog_50s.npz: corresponding leapfrog arrays.

## Force-solver comparison (this directory)

- runtime_benchmark.csv: 14 solver/particle-count combinations, each with all five timing trials, mean, and sample standard deviation.
- opening_angle_accuracy.csv: six opening angles with relative force error summaries.
- speedup_analysis.csv: seven particle counts with measured mean runtime and speedup.
- hardware_software.txt: recorded software versions and benchmark CPU information.
- rebound_parameters.json: benchmark simulation and force accuracy parameters.

All numerical data files are original exports. No values were regenerated from the rounded manuscript text.
