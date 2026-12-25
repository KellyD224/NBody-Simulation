# Computational Modeling of Gravitational N-Body Systems: Integrators and Scaling

## Reproducibility files

This package contains the numerical implementation notebooks, original exported analysis data, supporting figures, and software requirements. The original raw trajectory arrays are in a companion archive, NBody_Raw_Trajectories.zip. Extract both archives into the same folder to obtain the complete package; the companion archive populates data/integrator_results/ with the seven NPZ files. The conservation CSV files and the summary results are in the main archive.

## Notebooks

- NBody_Integrator_Comparison.ipynb: original first-order scheme and kick-drift-kick leapfrog with direct summation, two-body analytical validation, three-body conservation, timestep refinement, and close-encounter analysis.
- NBody_Force_Solver_Comparison.ipynb: REBOUND leapfrog with direct summation and Barnes-Hut tree gravity, runtime measurements, opening-angle accuracy, and speedup.

## Running the notebooks

The original experiments were performed in Google Colab. Open each notebook separately in Colab, use a fresh Python runtime, and run the cells in order. The force-solver notebook installs REBOUND 5.2.5. The final cells export and download the numerical results. For local Jupyter, install the dependencies in requirements.txt; the Colab-specific download cells must be skipped or adapted, and hardware information commands assume Linux.

The recorded force-solver environment was Python 3.13.18, REBOUND 5.2.5, NumPy 2.4.6, Linux x86-64, Intel Xeon 2.20 GHz, with two available logical CPUs. The integrator experiment's parameters.json also records NumPy 2.4.6. Matplotlib and pandas versions were not recorded in the supplied notebook outputs; they are left unpinned. Exact wall-clock times depend on hardware and runtime conditions; use the original runtime_benchmark.csv to reproduce the reported benchmark values rather than substituting new timings.

## Data and figures

See data/README.md for the data inventory. The CSV, JSON, TXT, and NPZ data files are unchanged copies of the exported files. The nine figure PNGs are extracted from the supplied manuscript PDF at their embedded resolution, with transparency restored, rather than taken from a rerun. Both notebooks contain plotting code.

## Preparation and verification notes

The notebook copies remove three stray index expressions from the integrator initialization, which caused a NameError in the earlier notebook. The later uploaded integrator notebook already had those expressions removed. The force-solver notebook pins REBOUND to the recorded version and computes speedup using the current benchmark results rather than manually copied rounded runtimes. Saved outputs and nonessential notebook metadata are cleared. The numerical integrators, force solvers, initial conditions, simulation parameters, and data-export calculations were not changed.

The cleaned notebooks were syntax-checked and small smoke tests were conducted on the integrator stepping and speedup calculation. The full experiments were not rerun. The original exports were checked for consistency: 70 recorded timing measurements reproduce their means and sample standard deviations, the speedup values reproduce the runtime ratios, six timestep-refinement histories reproduce the reported convergence and closest-approach results, and the three-body trajectories reproduce the energy and angular momentum CSVs. Two-body analytical position error histories also agree with the stored trajectories. SHA256SUMS.txt contains hashes for every original numerical export, including the companion archive's NPZ files. The author should verify the notebooks and confirm the journal's rules on AI assistance before sharing or submission.
