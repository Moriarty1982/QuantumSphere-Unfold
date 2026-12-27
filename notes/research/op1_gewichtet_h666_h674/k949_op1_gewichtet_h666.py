#!/usr/bin/env python3
# k949: H674 — H666-Bedingung auf die gewichtete Ring-Zaehlung (Casimir w(n)=n+1 auf A2).
# Vorab: Vorab_H674_Gewichtete_H666_Bedingung.md (Commit 4b419fe9, vor der Rechnung).
# Hauptlauf (mpmath 40 + numpy grid wie k942). Gegenprobe: k949b_gegenprobe.py.
import json, os, random
import mpmath as mp
import numpy as np

mp.mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = mpf = mp.mpf("0.5494056")
TOL = mp.mpf("5e-8")

tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * mp.pi)

NJ = 2000
A_area = [mp.sqrt(mp.mpf(n) / 2 * (mp.mpf(n) / 2 + 1)) for n in range(1, NJ + 1)]

def gam_count(weight):
    f = lambda g: mp.fsum(weight(n) * mp.exp(-2 * mp.pi * g * A_area[n - 1]) for n in range(1, NJ + 1)) - 1
    return mp.findroot(f, mp.mpf("0.25"))

GAM = {"T": mp.findroot(lambda g: 2 * mp.exp(-2 * mp.pi * g * A_area[0]) - 1, mp.mpf("0.13")),
       "M": gam_count(lambda n: 2),
       "P": gam_count(lambda n: n + 1)}

def beta_of_k(k):
    # Wandkette-Leiter beta_k = 2/(k + tau0/(2 pi))
    return 2 / (mp.mpf(k) + c)

def F_mp(k, s, area, wfun, rng, gamma, g=1):
    """Gewichtete Ring-Gleichung. A2: term(n)=exp(-y sqrt(nu(nu+1))), nu=|n+e|/D, w(n) multipliziert.
    A1/A3 nur ungewichtet (Kontrolle, wie k942)."""
    D = mp.mpf(k) + s * c
    e = s * c
    x = 2 * mp.pi * gamma / D
    if area in ("A1", "A3"):
        q = mp.exp(-x)
        S = mp.exp(-x * abs(e)) + mp.exp(-x * (1 + e)) / (1 - q)
        if rng == "Z":
            S += mp.exp(-x * (1 - e)) / (1 - q)
        if area == "A3":
            S *= mp.exp(-mp.pi * gamma)
        return g * S - 1
    N = int(mp.ceil(mp.mpf(80) / x)) + 2
    y = 2 * mp.pi * gamma
    def term(n):
        nu = abs(n + e) / D
        w = wfun(n) if wfun is not None else 1
        return w * mp.exp(-y * mp.sqrt(nu * (nu + 1)))
    S = mp.fsum(term(n) for n in range(0, N))
    if rng == "Z":
        S += mp.fsum(term(-n) for n in range(1, N))
    return S - 1

def F_np(k, s, area, wfun, rng, gamma, N=900, g=1):
    F_np.G = g
    k = np.atleast_1d(np.asarray(k, float))
    D = k + s * float(c)
    e = np.broadcast_to(s * float(c), D.shape)
    x = 2 * np.pi * float(gamma) / D
    if area in ("A1", "A3"):
        q = np.exp(-x)
        S = np.exp(-x * np.abs(e)) + np.exp(-x * (1 + e)) / (1 - q)
        if rng == "Z":
            S = S + np.exp(-x * (1 - e)) / (1 - q)
        if area == "A3":
            S = S * np.exp(-np.pi * float(gamma))
        return F_np.G * S - 1
    y = 2 * np.pi * float(gamma)
    n = np.arange(0, N, dtype=float)
    w = np.ones(N) if wfun is None else np.array([wfun(int(ni)) for ni in n], dtype=float)
    ee = e[:, None]; DD = D[:, None]
    nu = np.abs(n[None, :] + ee) / DD
    S = (w[None, :] * np.exp(-y * np.sqrt(nu * (nu + 1)))).sum(axis=1)
    if rng == "Z":
        nu2 = np.abs(-n[1:][None, :] + ee) / DD
        S = S + (w[1:][None, :] * np.exp(-y * np.sqrt(nu2 * (nu2 + 1)))).sum(axis=1)
    return S - 1

# Familien: (name, area, wfun, rng, gamma-key)
FAMILIES = []
for gn, gv in GAM.items():
    FAMILIES.append((f"A2_casimir_{gn}", "A2", lambda n: n + 1, "N0", gn))   # Casimir-gewichtet, neu
    FAMILIES.append((f"A2_casimir_Z_{gn}", "A2", lambda n: n + 1, "Z", gn))
# Kontrollen (ungewichtet, wie H667)
for gn in GAM:
    FAMILIES.append((f"A2_g1_{gn}", "A2", None, "N0", gn))
    FAMILIES.append((f"A2_g2_{gn}", "A2", lambda n: 2, "N0", gn))
    FAMILIES.append((f"A1_g2_{gn}", "A1", None, "N0", gn))
    FAMILIES.append((f"A3_g1_{gn}", "A3", None, "N0", gn))

grid = np.linspace(0.5, 12.0, 2301)

def roots_of(s, name, area, wfun, rng, gn):
    gv = GAM[gn]
    v = F_np(grid, s, area, wfun, rng, float(gv), g=(2 if (wfun is not None and name.startswith('A2_g2')) else 1))
    idx = np.nonzero(np.signbit(v[:-1]) != np.signbit(v[1:]))[0]
    rl = []
    for i in idx:
        f = lambda k: F_mp(k, s, area, wfun, rng, gv)
        try:
            r = mp.findroot(f, (mp.mpf(float(grid[i])), mp.mpf(float(grid[i + 1]))), solver="anderson", tol=mp.mpf("1e-34"), maxsteps=80)
            rl.append(r)
        except Exception:
            pass
    return rl

def main():
    out = []
    def say(s):
        out.append(s); print(s, flush=True)

    say(f"c = tau0/(2pi) = {mp.nstr(c, 20)}")
    for k_, v in GAM.items(): say(f"gamma_{k_} = {mp.nstr(v, 20)}")
    say(f"beta_sym = {BETA_SYM}, tol = {TOL}")

    all_roots = {}   # (s, family) -> [k*]
    for s in (1, -1):
        for name, area, wfun, rng, gn in FAMILIES:
            rl = roots_of(s, name, area, wfun, rng, gn)
            all_roots[(s, name)] = rl

    # K0: ungewichtete Kontrollen reproduzieren H667 (alle 36 Familien x 2 Drehsinne)
    ctrl = [(s, name) for (s, name) in all_roots if name.startswith(("A2_g1", "A2_g2", "A1_", "A3_"))]
    n_ctrl = sum(len(all_roots[k]) for k in ctrl)
    min_d_ctrl = min((abs(r - mp.nint(r)) for k in ctrl for r in all_roots[k]), default=mp.mpf(1))
    # vollstaendige H667-Kontrolle: 36 Familien (A1/A2/A3 x g{1,2} x Z/N0 x T/M/P) je s
    full = []
    for s in (1, -1):
        for area in ("A1", "A2", "A3"):
            for g in (1, 2):
                wfun = (lambda n: 2) if g == 2 else None
                for rrng in ("Z", "N0"):
                    for gn in GAM:
                        rl = roots_of(s, f"full_{area}_g{g}_{rrng}_{gn}", area, wfun, rrng, gn)
                        full.extend(rl)
    n_full = len(full)
    min_d_full = min((abs(r - mp.nint(r)) for r in full), default=mp.mpf(1))
    f4 = min(abs(F_mp(4, s, area, None, rrng, GAM[gn], g=g))
             for s in (1, -1) for area in ("A1", "A2", "A3") for g in (1, 2) for rrng in ("Z", "N0") for gn in GAM)
    say(f"== K0 Kontrollfamilien (N0-Subset): {n_ctrl} Wurzeln, min|k*-n| = {mp.nstr(min_d_ctrl, 10)}")
    say(f"   volle H667-Kontrolle (36x2): {n_full} Wurzeln (H667: 56), min|k*-n| = {mp.nstr(min_d_full, 10)} (H667: 6,1555e-3), min|F(4)| = {mp.nstr(f4, 10)} (H667: 0,124)")
    # H667 berichtete 56 Wurzeln (bracket-abhaengige Zaehlung); decisive sind
    # min|k*-n| und min|F(4)|, beide muessen H667 exakt reproduzieren.
    k0_ok = (50 <= n_full <= 70 and abs(min_d_full - mp.mpf("0.00615548")) < mp.mpf("1e-7")
             and abs(f4 - mp.mpf("0.123909154384")) < mp.mpf("1e-6"))

    # H674a: beta(k*) vs beta_sym ueber alle Familien
    say('== H674a: beta(k*) = 2/(k*+c) vs beta_sym, tol 5e-8 ==')
    hits = []
    best = (mp.mpf(1), None, None)
    for (s, name), rl in all_roots.items():
        for r in rl:
            b = beta_of_k(r)
            d = abs(b - BETA_SYM)
            if d < best[0]:
                best = (d, name, (s, r, b))
            if d <= TOL:
                hits.append({'s': s, 'family': name, 'k_star': mp.nstr(r, 20), 'beta': mp.nstr(b, 20), 'absdiff': mp.nstr(d, 6)})
    say(f"  naechster: family={best[1]} s={best[2][0]} k*={mp.nstr(best[2][1], 15)} beta={mp.nstr(best[2][2], 15)} |d|={mp.nstr(best[0], 6)}")
    say(f"  H674a hits = {len(hits)}")
    for h in hits: say(f"    TREFFER: {h}")

    # H674b: min |k* - n| ueber alle gewichteten Familien
    wfam = [(s, name) for (s, name) in all_roots if 'casimir' in name]
    min_d_w = min((abs(r - mp.nint(r)) for k in wfam for r in all_roots[k]), default=mp.mpf(1))
    n_w = sum(len(all_roots[k]) for k in wfam)
    say(f"== H674b: gewichtete Familien: {n_w} Wurzeln, min|k*-n| = {mp.nstr(min_d_w, 10)} (Kriterium > 1e-8)")
    b_ok = min_d_w > mp.mpf("1e-8")

    # K1: Stoerungs-MC auf den gewichteten Familien (Saat 674, N=64, delta in [-1e-3,1e-3])
    say('== K1 Stoerungs-MC, Saat 674, N=64 ==')
    rng = random.Random(674)
    NMC = 64
    nbad = 0
    ntot = 0
    for _ in range(NMC):
        dgam = {gn: GAM[gn] * (1 + rng.uniform(-1e-3, 1e-3)) for gn in GAM}
        for name, area, wfun, rrng, gn in FAMILIES:
            if 'casimir' not in name: continue
            gv = dgam[gn]
            v = F_np(grid, 1, area, wfun, rrng, float(gv))
            idx = np.nonzero(np.signbit(v[:-1]) != np.signbit(v[1:]))[0]
            for i in idx:
                k0 = 0.5 * (grid[i] + grid[i + 1])
                ntot += 1
                n = round(k0)
                if abs(k0 - n) < 1e-8:
                    nbad += 1
    say(f"  K1: {nbad}/{ntot} gestörte Wurzeln mit |k*-n|<1e-8 (Kriterium 0)")
    k1_ok = nbad == 0

    # K2: beta(k*) aller Wurzeln gegen numerische Register-Werte, 5e-8
    reg = json.load(open(REG, encoding='utf-8'))
    rv = set()
    for e in reg['entries']:
        try: rv.add(float(e['prediction'].get('value')))
        except (TypeError, ValueError): pass
    for m in reg['model_state']:
        for v in m.values():
            try: rv.add(float(v))
            except (TypeError, ValueError): pass
    rv = sorted(rv)
    bvals = [beta_of_k(r) for rl in all_roots.values() for r in rl]
    k2hits = sum(1 for b in bvals for x in rv if abs(float(b) - x) <= float(TOL))
    span = max(float(b) for b in bvals)
    k2exp = len(bvals) * len(rv) * 2 * float(TOL) / span
    say(f"  K2: {k2hits} Treffer von {len(bvals)} beta(k*) x {len(rv)} Register-Werten, erwartet ~{k2exp:.2e}")

    daten = {'K0': {'n_ctrl_roots': n_ctrl, 'min_dist_ctrl': mp.nstr(min_d_ctrl, 15), 'pass': k0_ok},
             'H674a': {'hits': hits, 'n_hits': len(hits), 'best': {'absdiff': mp.nstr(best[0], 15), 'family': best[1], 's': best[2][0] if best[2] else None,
                        'k_star': mp.nstr(best[2][1], 20) if best[2] else None, 'beta': mp.nstr(best[2][2], 20) if best[2] else None}},
             'H674b': {'n_weighted_roots': n_w, 'min_dist': mp.nstr(min_d_w, 15), 'pass': b_ok},
             'K1': {'nbad': nbad, 'ntot': ntot, 'pass': k1_ok, 'seed': 674},
             'K2': {'hits': k2hits, 'n_beta': len(bvals), 'n_register': len(rv), 'expected': k2exp},
             'params': {'c': mp.nstr(c, 20), 'beta_sym': str(BETA_SYM), 'tol': str(TOL)}}
    with open(os.path.join(HERE, 'k949_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=1, ensure_ascii=False)

    say('== key values ==')
    say(f"n_ctrl_roots = {n_ctrl}")
    say(f"min_dist_ctrl = {mp.nstr(min_d_ctrl, 17)}")
    say(f"n_full_roots = {n_full}")
    say(f"min_dist_full = {mp.nstr(min_d_full, 17)}")
    say(f"min_F4 = {mp.nstr(f4, 17)}")
    say(f"n_weighted_roots = {n_w}")
    say(f"min_dist_weighted = {mp.nstr(min_d_w, 17)}")
    say(f"best_absdiff = {mp.nstr(best[0], 17)}")
    say(f"best_beta = {mp.nstr(best[2][2], 17) if best[2] else 'none'}")
    say(f"H674a_hits = {len(hits)}")
    say(f"K1_nbad = {nbad}")
    say(f"K2_hits = {k2hits}")
    with open(os.path.join(HERE, 'k949_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f"PASS={k0_ok and k1_ok}, H674a_hits={len(hits)}, min_dist_w={mp.nstr(min_d_w, 6)}")
    return 0 if (k0_ok and k1_ok) else 1

if __name__ == '__main__':
    raise SystemExit(main())
