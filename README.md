# spikesort-MIV

Reproducing the spike-sorting evaluation of Buccino et al. (2020), *SpikeInterface,
a unified framework for spike sorting* (eLife 61834), with the modern SpikeInterface
framework — MiV project, metrics team.

`reproduce_pipeline.ipynb` runs the canonical workflow (read → preprocess → sort →
evaluate) on a real Neuropixels recording and a simulated MEArec recording, and
reproduces Figures 1, 2 and 3. Sorters: tridesclous2, spykingcircus2, kilosort4.

## Environment
    uv sync                      # recreate from uv.lock
    python -m ipykernel install --user --name miv-env --display-name "MiV (spikesort)"

## Data (not committed — download from DANDI 000034)
    dandi download "dandi://dandi/000034@draft/sub-MEAREC-250neuron-Neuropixels/sub-MEAREC-250neuron-Neuropixels_ecephys.nwb"
    dandi download "dandi://dandi/000034@draft/sub-mouse412804/sub-mouse412804_ecephys.nwb"

## Layout
    reproduce_pipeline.ipynb     main pipeline + Figures 1-3
    run_one_sorter.py            runs one sorter in an isolated process
    scripts/                     standalone / CLI helpers
