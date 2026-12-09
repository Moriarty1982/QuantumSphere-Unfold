"""Check the phase effect with a longer horizon and regularized time."""
from multiprocessing import Pool
from time import monotonic

import numpy as np
from scipy.integrate import solve_ivp

from k_lambda_phase import model


def integrate(job):
    offset, state, c, rtol = job
    j0 = model.JC(state, model.Cp)
    lam = c * model.T0_**4 / j0
    deadline = monotonic() + 40

    def rhs(s, y):
        if monotonic() > deadline:
            raise TimeoutError
        t = y[0].real
        u = y[1:].reshape(16, 2)
        speed = model.JC(u, model.Cp) / j0
        du = -1j * (speed * model.M0 + model.Cp * t / (lam * j0)) @ u
        return np.r_[speed, du.ravel()]

    def falls(s, y):
        return model.JC(y[1:].reshape(16, 2), model.Cp) - model.EPS

    def reaches_end(s, y):
        return y[0].real - 32

    falls.terminal, falls.direction = True, -1
    reaches_end.terminal, reaches_end.direction = True, 1
    initial = np.r_[model.T0_, state.ravel()]
    try:
        sol = solve_ivp(rhs, (0, (32 - model.T0_) * j0 / model.EPS + 1),
                        initial, method="DOP853", events=(falls, reaches_end),
                        rtol=rtol, atol=rtol * 1e-3)
    except TimeoutError:
        return offset, c, rtol, "Zeitgrenze"
    if sol.t_events[0].size:
        outcome = "fällt"
    elif sol.t_events[1].size:
        outcome = "hält"
    else:
        outcome = "offen"
    return offset, c, rtol, outcome, float(sol.y[0, -1].real)


if __name__ == "__main__":
    state = model.hitsC(538, model.Cp)[42]
    jobs = []
    for offset in (-149, 213):
        trial = state.copy()
        trial[model.e8, 1] *= np.exp(1j * np.pi * offset / 4096)
        assert model.crit(*model.jets(model.M0, model.Cp, trial))[0]
        for c in (64, 96, 324, 512):
            for rtol in (1e-8, 1e-10):
                jobs.append((offset, trial, c, rtol))
    print("Phasenversatz in π/4096, c, rtol, Ausgang, Endzeit", flush=True)
    with Pool(4) as pool:
        for result in pool.imap_unordered(integrate, jobs, chunksize=1):
            print(result, flush=True)
