
import sys, os, tempfile, numpy as np, probeinterface as pi
import spikeinterface.full as si
from spikeinterface.sorters import run_sorter

def main():
    # Compute-node /tmp is tiny; mountainsort4/5 write large temporaries
    # (HDF5 copy of the recording, whitened binary). Send them to /scratch.
    TMP = "/scratch/uyris/tmp"; os.makedirs(TMP, exist_ok=True)
    os.environ["TMPDIR"] = TMP; tempfile.tempdir = TMP
    try: si.set_global_tmp_folder(TMP)
    except Exception: pass
    binary_folder, sorter_name, out_folder = sys.argv[1], sys.argv[2], sys.argv[3]
    si.set_global_job_kwargs(n_jobs=16, chunk_duration="1s", progress_bar=False)
    rec = si.load(binary_folder)
    locs = rec.get_channel_locations()
    probe = pi.Probe(ndim=2, si_units="um")
    probe.set_contacts(positions=locs, shapes="circle", shape_params={"radius": 6})
    probe.set_device_channel_indices(np.arange(rec.get_num_channels()))
    rec = rec.set_probe(probe)
    # Per-sorter overrides. NOTE: `rec` is ALREADY bandpass-filtered (300-6000 Hz) and
    # cached to binary (is_filtered()==True). Sorters that filter internally would
    # band-pass a second time -> distorted waveforms; so ms4/ms5 get filter=False.
    # whiten stays True (cache is filtered but NOT whitened; both expect whitened input).
    #   kilosort4:     recompute templates from data (no drift correction on static MEArec).
    #   herdingspikes: raise threshold + meanshift bandwidth (defaults over-split on Neuropixels).
    #   mountainsort5: filter=False; keep whitening. (no num_workers: ms5 is single-process.)
    #   mountainsort4: filter=False + whitening; adjacency_radius caps the neighborhood
    #                  (default -1 = all 384 ch -> huge & slow on Neuropixels); num_workers>1
    #                  parallelises the dask clustering (safe now that this script is guarded).
    SORTER_PARAMS = {
        "kilosort4": dict(do_correction=False),
        "herdingspikes": dict(threshold=10.0, clustering_bandwidth=6.0),
        "mountainsort5": dict(filter=False, whiten=True),
        "mountainsort4": dict(filter=False, whiten=True, adjacency_radius=100.0, num_workers=4),
    }
    extra = SORTER_PARAMS.get(sorter_name, {})
    s = run_sorter(sorter_name, rec, folder=out_folder, remove_existing_folder=True, verbose=True, **extra)
    print("DONE", sorter_name, s.get_num_units())

if __name__ == "__main__":
    main()
