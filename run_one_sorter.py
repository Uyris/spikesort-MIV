
import sys, numpy as np, probeinterface as pi
import spikeinterface.full as si
from spikeinterface.sorters import run_sorter
binary_folder, sorter_name, out_folder = sys.argv[1], sys.argv[2], sys.argv[3]
si.set_global_job_kwargs(n_jobs=16, chunk_duration="1s", progress_bar=False)
rec = si.load(binary_folder)
locs = rec.get_channel_locations()
probe = pi.Probe(ndim=2, si_units="um")
probe.set_contacts(positions=locs, shapes="circle", shape_params={"radius": 6})
probe.set_device_channel_indices(np.arange(rec.get_num_channels()))
rec = rec.set_probe(probe)
extra = dict(do_correction=False) if sorter_name == "kilosort4" else {}
s = run_sorter(sorter_name, rec, folder=out_folder, remove_existing_folder=True, verbose=True, **extra)
print("DONE", sorter_name, s.get_num_units())
