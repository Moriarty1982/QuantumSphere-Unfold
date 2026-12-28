#!/usr/bin/env python3
# k959: H684 — D3-Bruecke: liest das D_-Spektrum die OP1-Ketten-Werte? Versatz 1/2 = Bit j=1/2?
# Vorab: Vorab_H684_D3_Spektral.md (Commit 8df905fe, vor der Rechnung).
# Hauptlauf (numpy, Saat 684). Gegenprobe: k959b_gegenprobe.py (rekursiver CD-Pfad).
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = 0.5494056
BETA_SYM_FULL = 0.5494056410
BETA_PAIR = 0.54940564097452899867
GAMMA_L = 1.86469976460937
GAMMA_T = 0.12738402314094803
GAMMA_M = 0.237532957965920664
GAMMA_P = 0.27406685823282999
LN3_2 = math.log(3) / 2          # = artanh(1/2)
INV_SQRT3 = 1 / math.sqrt(3)
FIXPUNKT = 0.549315451920
TWO_1_GAMMAL = 0.549160679313
TOL = 5e-8

# --- Octonionen (Fano) + 16-dim Cayley-Dickson, wie k951 ---
FANO = [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 6, 5)]

def omul(x, y):
    z = np.zeros(8)
    z[0] = x[0] * y[0] - sum(x[i] * y[i] for i in range(1, 8))
    for i in range(1, 8):
        z[i] += x[0] * y[i] + y[0] * x[i]
    for (i, j, k) in FANO:
        z[k] += x[i] * y[j] - x[j] * y[i]
        z[i] += x[j] * y[k] - x[k] * y[j]
        z[j] += x[k] * y[i] - x[i] * y[k]
    return z

def oconj(x):
    z = x.copy(); z[1:] = -z[1:]
    return z

def cdmul(x, y):
    a, b = x[:8], x[8:]
    c, d = y[:8], y[8:]
    return np.concatenate([omul(a, c) - omul(oconj(d), b), omul(d, a) + omul(b, oconj(c))])

E16 = np.eye(16)
def Lm(a): return np.array([cdmul(a, E16[j]) for j in range(16)]).T

def basis(i):
    v = np.zeros(16); v[i] = 1.0
    return v

oct_e = [basis(i) for i in range(1, 8)]
E8 = basis(8)
L8 = Lm(E8)
R8 = np.array([np.array([cdmul(E16[j], E8) for j in range(16)])]).reshape(16, 16).T

def uvec(th, q):
    return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])

def Gammas(th):
    return [Lm(uvec(th, q)) for q in oct_e] + [L8]

def main():
    out = []
    def say(s):
        out.append(s); print(s, flush=True)
    rng = np.random.default_rng(684)

    # K0: H676-Struktur
    say('== K0: H676/k951-Struktur ==')
    J = -L8 @ R8
    j2 = np.abs(J @ J - np.eye(16)).max()
    C = 0.5 * (np.eye(16) + J); A = 0.5 * (np.eye(16) - J)
    rC = np.linalg.matrix_rank(C); rA = np.linalg.matrix_rank(A)
    diagJ = np.round(np.diag(J)).astype(int)
    idx = [j for j in range(16) if j not in (0, 8)]
    idxJ = diagJ[idx]
    th0 = 0.37
    Gs = Gammas(th0)
    cliff = max(np.abs(Gs[m] @ Gs[n] + Gs[n] @ Gs[m] + 2 * (m == n) * np.eye(16)).max() for m in range(8) for n in range(8))
    k = rng.normal(size=8)
    H = sum(k[m] * 1j * Gs[m] for m in range(8))
    h2 = np.abs(H @ H - (k @ k) * np.eye(16)).max()
    say(f'  Clifford max = {cliff:.2e}; J^2-1 max = {j2:.2e}; H^2-|k|^2 max = {h2:.2e}')
    say(f'  Rang C/A = {rC}/{rA}; diag(J) = {diagJ.tolist()}')
    say(f'  J auf idx (14-dim Sektor) = {sorted(set(idxJ.tolist()))}')
    k0_ok = (cliff < 1e-12 and j2 < 1e-12 and rC == 2 and rA == 14 and all(v == -1 for v in idxJ))
    say(f'K0 PASS={k0_ok}')

    # H684b: R(2 pi) = exp(i pi J) auf dem Sektor: J = -1 dort -> -I -> halbzahlig -> Versatz 1/2 gezwungen
    # (J diagonal +/-1, also exp(i pi J) diagonal mit e^{+-i pi} = -1)
    R2pi_diag = np.exp(1j * math.pi * diagJ)
    r2pi_idx = R2pi_diag[idx]
    versatz_gezwungen = bool(np.allclose(r2pi_idx, -1.0))
    say(f'== H684b: R(2pi) auf idx = {sorted(set(np.round(r2pi_idx.real, 12).tolist()))} -> Versatz 1/2 gezwungen: {versatz_gezwungen}')

    # H684a: erweiterter Spektral-Scan
    say('== H684a: Spektral-Scan gegen Register + Ketten-Werte ==')
    reg = json.load(open(REG, encoding='utf-8'))
    rvals = []
    def walk(o):
        if isinstance(o, dict):
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
        elif isinstance(o, (int, float)) and not isinstance(o, bool): rvals.append(float(o))
        elif isinstance(o, str):
            try: rvals.append(float(o))
            except ValueError: pass
    walk(reg)
    chain = {'beta_pair_voll': BETA_PAIR, 'beta_sym_voll': BETA_SYM_FULL, 'gamma_L': GAMMA_L,
             'gamma_T': GAMMA_T, 'gamma_M': GAMMA_M, 'gamma_P': GAMMA_P, 'ln3/2': LN3_2,
             '1/sqrt3': INV_SQRT3, 'fixpunkt': FIXPUNKT, '2^(1-gamma_L)': TWO_1_GAMMAL}
    candidates = list(rvals) + list(chain.values())
    specvals = [0.5]
    for trial in range(400):
        th = rng.uniform(0, 2 * np.pi)
        kk = rng.normal(size=8)
        Hk = sum(kk[m] * 1j * Gammas(th)[m] for m in range(8))
        Dm = (A @ Hk @ A)[np.ix_(idx, idx)]
        K = (A @ Hk @ C @ Hk @ A)[np.ix_(idx, idx)]
        specvals.extend(np.linalg.eigvalsh(Dm).real.tolist())
        specvals.extend(np.linalg.eigvalsh(K).real.tolist())
        specvals.extend([abs(kk[7]), float(np.sqrt(kk @ kk))])
    specvals = np.array(specvals)
    hits = [(float(v), float(x)) for v in specvals for x in candidates if abs(v - x) <= TOL and v != 0.0 and x != 0.0]
    hits_chain = [(float(v), nm) for v in specvals for nm, x in chain.items() if abs(v - x) <= TOL and v != 0.0]
    min_bp = float(np.min(np.abs(specvals - BETA_PAIR)))
    min_bs = float(np.min(np.abs(specvals - BETA_SYM_FULL)))
    span = float(np.max(np.abs(specvals))) or 1.0
    candidates_nz = [x for x in candidates if x != 0.0]
    specvals_nz = specvals[specvals != 0.0]
    expected = len(specvals_nz) * len(candidates_nz) * 2 * TOL / span
    say(f'  Spektralwerte: {len(specvals)}; Kandidaten: {len(candidates)} (83 Register + {len(chain)} Kette)')
    say(f'  Treffer (5e-8): {len(hits)} (davon Ketten-Werte: {len(hits_chain)}) {hits_chain[:5]}')
    say(f'  min|ev - beta_pair_voll| = {min_bp:.6e}')
    say(f'  min|ev - beta_sym_voll| = {min_bs:.6e}')
    say(f'  erwartet ~{expected:.2e}')

    say('== key values ==')
    say(f'K0_pass = {k0_ok}')
    say(f'versatz_gezwungen = {versatz_gezwungen}')
    say(f'n_spec = {len(specvals)}')
    say(f'H684a_hits = {len(hits)}')
    say(f'H684a_chain_hits = {len(hits_chain)}')
    say(f'min_ev_beta_pair = {min_bp!r}')
    say(f'min_ev_beta_sym = {min_bs!r}')
    say(f'expected = {expected!r}')

    with open(os.path.join(HERE, 'k959_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    daten = {'K0': {'pass': k0_ok, 'cliff': float(cliff), 'j2': float(j2), 'rank': [int(rC), int(rA)]},
             'H684b': {'versatz_gezwungen': versatz_gezwungen},
             'H684a': {'n_spec': int(len(specvals)), 'hits': int(len(hits)), 'chain_hits': int(len(hits_chain)),
                       'min_ev_beta_pair': min_bp, 'min_ev_beta_sym': min_bs, 'expected': expected}}
    with open(os.path.join(HERE, 'k959_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=2, ensure_ascii=False)

main()
