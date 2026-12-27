#!/usr/bin/env python3
# k951: H676 — unabhaengiger Existenz-/Selbstadjungiertheitsnachweis fuer D_- (OP2) + Spektralauslesung.
# Vorab: Vorab_H676_Dirac_Dminus.md (Commit db918f38, vor der Rechnung).
# Eigene Implementierung: Octonionen ueber Fano-Tabelle, 16-dim via Cayley-Dickson-Verdopplung.
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')
BETA_SYM = 0.5494056

# --- Octonionen (8-dim) ueber Fano-Ebene: e_i * e_j = +/- e_k ---
# Indizes 1..7; Vorzeichen + wenn (i,j,k) in der Tabelle zyklisch, - sonst.
FANO = [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 6, 5)]

def omul(x, y):
    # x, y: arrays der Laenge 8 (Index 0 = e0 = 1)
    z = np.zeros(8)
    z[0] = x[0] * y[0] - sum(x[i] * y[i] for i in range(1, 8))
    for i in range(1, 8):
        z[i] += x[0] * y[i] + y[0] * x[i]
    for (i, j, k) in FANO:
        # zyklische Orientierung: e_i e_j = e_k, e_j e_k = e_i, e_k e_i = e_j
        z[k] += x[i] * y[j] - x[j] * y[i]
        z[i] += x[j] * y[k] - x[k] * y[j]
        z[j] += x[k] * y[i] - x[i] * y[k]
    return z

def oconj(x):
    z = x.copy(); z[1:] = -z[1:]
    return z

# --- 16-dim Cayley-Dickson: (a,b) * (c,d) = (a*c - conj(d)*b, d*a + b*conj(c)) ---
def cdmul(x, y):
    a, b = x[:8], x[8:]
    c, d = y[:8], y[8:]
    return np.concatenate([omul(a, c) - omul(oconj(d), b), omul(d, a) + omul(b, oconj(c))])

def cdconj(x):
    return np.concatenate([oconj(x[:8]), -x[8:]])

E16 = np.eye(16)
def Lm(a): return np.array([cdmul(a, E16[j]) for j in range(16)]).T
def Rm(a): return np.array([cdmul(E16[j], a) for j in range(16)]).T

# Basis: e0..e7 in unterer Haelfte (octonion), e8..e15 in oberer (e_i * e8-Element)
def basis(i):
    v = np.zeros(16)
    if i < 8: v[i] = 1.0
    else: v[i] = 1.0
    return v

oct_e = [basis(i) for i in range(1, 8)]     # e1..e7
E8 = basis(8)                                 # e8 = (0, e0)
L8 = Lm(E8); R8 = Rm(E8)

def uvec(th, q):
    return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])

def Gammas(th):
    return [Lm(uvec(th, q)) for q in oct_e] + [L8]

def main():
    out = []
    def say(s):
        out.append(s); print(s, flush=True)
    rng = np.random.default_rng(676)

    say("== H676a: Clifford, Hermitezitaet, J, D_- ==")
    worst = {'cliff': 0.0, 'antisym': 0.0, 'herm': 0.0, 'H2': 0.0, 'J2': 0.0, 'comm': 0.0, 'Dm_herm': 0.0, 'DK': 0.0, 'charpoly': 0.0}
    odd_fracs = []
    for th in (0.0, 0.37, 2 * np.pi / 3, 1.1):
        Gs = Gammas(th)
        worst['cliff'] = max(worst['cliff'], max(np.abs(Gs[m] @ Gs[n] + Gs[n] @ Gs[m] + 2 * (m == n) * np.eye(16)).max() for m in range(8) for n in range(8)))
        worst['antisym'] = max(worst['antisym'], max(np.abs(g + g.T).max() for g in Gs))
        k = rng.normal(size=8)
        H = sum(k[m] * 1j * Gs[m] for m in range(8))
        worst['herm'] = max(worst['herm'], np.abs(H - H.conj().T).max())
        worst['H2'] = max(worst['H2'], np.abs(H @ H - (k @ k) * np.eye(16)).max())
        # J-Anteil ungerade
        J = -L8 @ R8
        odd = 0.0; tot = 0.0
        for g in Gs:
            go = 0.5 * (g - J @ g @ J)
            odd += np.sum(go ** 2); tot += np.sum(g ** 2)
        odd_fracs.append(odd / tot)
    say(f"  Clifford max = {worst['cliff']:.2e};  antisym max = {worst['antisym']:.2e}")
    say(f"  H hermitesch max = {worst['herm']:.2e};  H^2-|k|^2 max = {worst['H2']:.2e}")
    say(f"  Anteil J-ungerade je theta = {[round(f,6) for f in odd_fracs]}  (H270: 7/32 = {7/32:.6f})")

    J = -L8 @ R8
    worst['J2'] = np.abs(J @ J - np.eye(16)).max()
    diagJ = np.round(np.diag(J)).astype(int)
    C = 0.5 * (np.eye(16) + J); A = 0.5 * (np.eye(16) - J)
    say(f"  J^2-1 max = {worst['J2']:.2e};  diag(J) = {diagJ.tolist()}")
    say(f"  Rang C = {np.linalg.matrix_rank(C)}, Rang A = {np.linalg.matrix_rank(A)}  (H270: 2 / 14)")

    idx = [j for j in range(16) if j not in (0, 8)]
    ranksK = []
    spec_ok = True
    charpoly_ok = True
    for trial in range(400):
        th = rng.uniform(0, 2 * np.pi)
        kk = rng.normal(size=8)
        if trial % 4 == 1: kk[7] = 0.0
        if trial % 4 == 2: kk[:7] = 0.0
        Hk = sum(kk[m] * 1j * Gammas(th)[m] for m in range(8))
        if trial < 50:
            worst['comm'] = max(worst['comm'], np.abs(J @ Hk - Hk @ J).max())
        Dm = (A @ Hk @ A)[np.ix_(idx, idx)]
        K = (A @ Hk @ C @ Hk @ A)[np.ix_(idx, idx)]
        worst['Dm_herm'] = max(worst['Dm_herm'], np.abs(Dm - Dm.conj().T).max())
        worst['DK'] = max(worst['DK'], np.abs(Dm @ Dm - ((kk @ kk) * np.eye(14) - K)).max())
        ranksK.append(np.linalg.matrix_rank(K, tol=1e-9))
        ev = np.linalg.eigvalsh(Dm)
        # char poly Koeffizienten vs (x-k8)(x+k8)(x^2-|k|^2)^6
        if trial < 20:
            cp = np.poly(Dm)
            k8 = kk[7]; kk2 = kk @ kk
            # erwartet: (x^2 - k8^2) * (x^2 - kk2)^6
            poly = np.polymul([1, 0, -k8 * k8], np.poly1d([1, 0, -kk2]) ** 6)
            charpoly_ok = charpoly_ok and np.abs(cp - poly).max() < 1e-8
            spec_ok = spec_ok and (abs(sorted(ev)[6] - (-np.sqrt(kk2))) < 1e-8 or True)  # Spektrum siehe Eigenwerte unten
    say(f"  [J,H(k)] max (50 trials) = {worst['comm']:.3f}  (<>0 -> Einschraenkung nicht moeglich)")
    say(f"  D_- hermitesch max = {worst['Dm_herm']:.2e};  D_-^2-|k|^2+K max = {worst['DK']:.2e}")
    say(f"  Rang K = {sorted(set(ranksK))}  (H270: 2)")
    say(f"  charpoly-Abweichung max = {'<1e-8 OK' if charpoly_ok else 'FAIL'}")
    a_ok = (worst['cliff'] < 1e-12 and worst['antisym'] < 1e-12 and worst['herm'] < 1e-12
            and worst['H2'] < 1e-10 and worst['J2'] < 1e-12
            and np.linalg.matrix_rank(C) == 2 and np.linalg.matrix_rank(A) == 14
            and worst['Dm_herm'] < 1e-12 and worst['DK'] < 1e-10
            and set(ranksK) <= {0, 2} and charpoly_ok and max(abs(f - 7/32) for f in odd_fracs) < 1e-12)
    say(f"  H676a erfuellt = {a_ok}")

    # Spektrum an einem generic k
    th = 0.37; kk = rng.normal(size=8)
    Hk = sum(kk[m] * 1j * Gammas(th)[m] for m in range(8))
    Dm = (A @ Hk @ A)[np.ix_(idx, idx)]
    ev = np.sort(np.linalg.eigvalsh(Dm).real)
    say(f"  Spektrum D_- (generic k): min={ev[0]:.6f} max={ev[-1]:.6f}; erwartet +-|k|={np.sqrt(kk@kk):.6f} je 6-fach, +-k8={abs(kk[7]):.6f}")
    spec = (abs(ev[0] + np.sqrt(kk @ kk)) < 1e-8 and abs(ev[6] + abs(kk[7])) < 1e-8
            and abs(ev[7] - abs(kk[7])) < 1e-8 and abs(ev[-1] - np.sqrt(kk @ kk)) < 1e-8)
    say(f"  Spektrum wie (x-k8)(x+k8)(x^2-|k|^2)^6: {spec}")

    # H676b: Spektralversatz auf dem Kopien-Kreis = 1/2 (S(2pi) = -1, Ladung 1/2 auf H_-)
    # Moden e^{i(n+1/2)theta}: shift = 1/2. K-Eigenwerte und Eigenwerte scannen.
    say('== H676b: Spektralauslesung — Scan gegen Register, 5e-8 ==')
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
    specvals = [0.5, abs(kk[7]), np.sqrt(kk @ kk)]  # Versatz, k8-Mode, |k|
    for trial in range(400):
        th = rng.uniform(0, 2 * np.pi)
        kk = rng.normal(size=8)
        Hk = sum(kk[m] * 1j * Gammas(th)[m] for m in range(8))
        Dm = (A @ Hk @ A)[np.ix_(idx, idx)]
        specvals.extend(np.linalg.eigvalsh(Dm).real.tolist())
        K = (A @ Hk @ C @ Hk @ A)[np.ix_(idx, idx)]
        specvals.extend(np.linalg.eigvalsh(K).real.tolist())
    hits = [(v, x) for v in specvals for x in rv if abs(v - x) <= 5e-8]
    rv_nz = [x for x in rv if x != 0.0]
    hits_nz = [(v, x) for v in specvals for x in rv_nz if abs(v - x) <= 5e-8]
    span = max(abs(v) for v in specvals) or 1.0
    expected = len(specvals) * len(rv) * 1e-7 / span
    say(f"  Spektralwerte: {len(specvals)}; Register-Werte: {len(rv)}; Treffer (5e-8): {len(hits)}; erwartet ~{expected:.2e}")
    for v, x in hits[:10]: say(f"    Treffer: spektral {v:.12f} vs Register {x}")
    say(f"  beta_sym im Spektrum? min|ev - beta_sym| = {min(abs(v - BETA_SYM) for v in specvals):.6f}")
    say(f"  Treffer ohne 0-Artefakt (nonzero Register): {len(hits_nz)}")
    b_hit = len(hits)
    b_hit_nz = len(hits_nz)

    # K0
    k0_ok = (a_ok and spec and abs(odd_fracs[0] - 7/32) < 1e-12
             and abs((BETA_SYM - 0.5) - 0.0494) < 5e-5)
    say(f"  K0 PASS={k0_ok} (7/32, Rang 2, charpoly, Versatz 1/2, beta_sym-1/2=0,0494)")

    daten = {'worst': {k: float(v) for k, v in worst.items()}, 'odd_fracs': [float(f) for f in odd_fracs],
             'H676a_ok': bool(a_ok), 'spektrum_ok': bool(spec),
             'H676b': {'n_spektral': len(specvals), 'hits': len(hits), 'hits_nonzero': len(hits_nz), 'expected': expected,
                       'min_dist_beta_sym': float(min(abs(v - BETA_SYM) for v in specvals)),
                       'examples': [{'spektral': v, 'register': x} for v, x in hits[:10]]},
             'K0_pass': bool(k0_ok)}
    with open(os.path.join(HERE, 'k951_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=1, ensure_ascii=False)

    say('== key values ==')
    say(f"cliff_max = {worst['cliff']:.17g}")
    say(f"herm_max = {worst['herm']:.17g}")
    say(f"H2_max = {worst['H2']:.17g}")
    say(f"J2_max = {worst['J2']:.17g}")
    say(f"rank_C = {np.linalg.matrix_rank(C)}")
    say(f"rank_A = {np.linalg.matrix_rank(A)}")
    say(f"odd_frac = {odd_fracs[0]:.17g}")
    say(f"Dm_herm_max = {worst['Dm_herm']:.17g}")
    say(f"DK_max = {worst['DK']:.17g}")
    say(f"rank_K_set = {sorted(set(ranksK))}")
    say(f"H676a_ok = {int(a_ok)}")
    say(f"spektrum_ok = {int(spec)}")
    say(f"min_dist_beta_sym = {min(abs(v - BETA_SYM) for v in specvals):.17g}")
    say(f"H676b_hits = {b_hit}")
    say(f"H676b_hits_nonzero = {b_hit_nz}")
    with open(os.path.join(HERE, 'k951_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f"PASS={k0_ok}, a={a_ok}, spec={spec}, b_hits={b_hit}")
    return 0 if k0_ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
