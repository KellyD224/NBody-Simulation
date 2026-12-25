# Computational Modeling of Gravitational N-Body Systems: Integrators and Scaling

## Reproducibility files

This repository contains the Python notebooks, original numerical results, simulation parameters, figures, and software requirements used in this study. The raw trajectory data and integrator comparison results are located in data/integrator_results/.

## Notebooks

- NBody_Integrator_Comparison.ipynb: original first-order scheme and kick-drift-kick leapfrog with direct summation, two-body analytical validation, three-body conservation, timestep refinement, and close-encounter analysis.
- NBody_Force_Solver_Comparison.ipynb: REBOUND leapfrog with direct summation and Barnes-Hut tree gravity, runtime measurements, opening-angle accuracy, and speedup.

## Running the notebooks

The original experiments were performed in Google Colab. Open each notebook separately in Colab, use a fresh Python runtime, and run the cells in order. The force-solver notebook installs REBOUND 5.2.5. The final cells export and download the numerical results. 

The recorded force-solver environment was Python 3.13.18, REBOUND 5.2.5, NumPy 2.4.6, Linux x86-64, Intel Xeon 2.20 GHz, with two available logical CPUs. The integrator experiment's parameters.json also records NumPy 2.4.6. The versions of Matplotlib and pandas were not recorded. Runtime measurements may vary depending on hardware and computational conditions. The original benchmark results are provided in runtime_benchmark.csv.

## Data and figures

See data/README.md for a description of the numerical data files. The figures included in the manuscript are provided in the figures folder. Both notebooks also contain the corresponding plotting code.
