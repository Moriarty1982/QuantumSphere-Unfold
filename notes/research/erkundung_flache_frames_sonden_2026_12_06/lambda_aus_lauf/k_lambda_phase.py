"""Vary only the e8 phase in three initial states from point 93."""
import numpy as np
from multiprocessing import Pool
import k_lambda_oben as model


def scan(job):
    index, shift, state = job
    j0 = model.JC(state, model.Cp)
    if j0 <= 1e-5:
        return index, shift, j0, "Start unter Mindestwert"

    def hit(c):
        result = model.back(state, c * model.T0_**4 / j0, 16.0)
        if result["status"] < 0:
            raise RuntimeError("Integration offen")
        return result["hit"]

    try:
        grid = [64, 96, 144, 216, 324, 512]
        events = [hit(c) for c in grid]
        if events != sorted(events) or all(events) or not any(events):
            return index, shift, j0, events
        upper = events.index(True)
        lo, hi = grid[upper - 1], grid[upper]
        for _ in range(5):
            mid = np.sqrt(lo * hi)
            if hit(mid):
                hi = mid
            else:
                lo = mid
        return index, shift, j0, (round(float(lo), 2), round(float(hi), 2))
    except RuntimeError as error:
        return index, shift, j0, str(error)


if __name__ == "__main__":
    states = model.hitsC(538, model.Cp)
    jobs = []
    for index in (17, 22, 42):
        for shift in range(8):
            state = states[index].copy()
            state[model.e8, 1] *= np.exp(1j * shift * np.pi / 4)
            jobs.append((index, shift, state))
    print("Lauf, Phasenversatz in π/4, J(1/2), c*-Intervall", flush=True)
    with Pool(4) as pool:
        for index, shift, j0, result in pool.imap_unordered(scan, jobs, chunksize=1):
            print(f"{index:3d} {shift} {j0:+.8g} {result}", flush=True)
