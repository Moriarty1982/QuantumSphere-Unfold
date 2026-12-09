"""Repeat the phase probe within the original start selection."""
import numpy as np
from multiprocessing import Pool

from k_lambda_phase import model, scan


if __name__ == "__main__":
    states = model.hitsC(538, model.Cp)
    jobs = []
    for index in (17, 22, 42):
        state = states[index]
        admitted = []
        for offset in range(-4096, 4096):
            trial = state.copy()
            trial[model.e8, 1] *= np.exp(1j * np.pi * offset / 4096)
            if model.crit(*model.jets(model.M0, model.Cp, trial))[0]:
                admitted.append((offset, trial))
        coarse = sorted(set(range(-4096, 4096, 1024)) & {i for i, _ in admitted})
        print(f"Lauf {index}: Rasterpunkte {len(admitted)}, grobe Phase {coarse}, "
              f"Randwinkel {admitted[0][0]}, {admitted[-1][0]} (in π/4096)", flush=True)
        for offset, trial in (admitted[0], admitted[-1]):
            jobs.append((index, offset, trial))
    with Pool(4) as pool:
        for result in pool.imap_unordered(scan, jobs, chunksize=1):
            print(result, flush=True)
