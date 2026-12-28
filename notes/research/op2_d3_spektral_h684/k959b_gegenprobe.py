#!/usr/bin/env python3
"""k959b: independent Gegenprobe zu k959 (H684 D3-Bruecke).
Rekursiver Cayley-Dickson-Multiplikationspfad (paare von Oktonionen als
rekursive Liste), andere Saat. k959b_out.txt (plain floats) + vergleich.json.
Wolfram Engine nicht aktiviert (dokumentiert in k959)."""
import json, math, os, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_PAIR = 0.54940564097452899867
BETA_SYM_FULL = 0.5494056410
TOL = 5e-8

FANO = [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 6, 5)]

def omul(x, y):
    z = [0.0] * 8
    z[0] = x[0] * y[0] - sum(x[i] * y[i] for i in range(1, 8))
    for i in range(1, 8):
        z[i] += x[0] * y[i] + y[0] * x[i]
    for (i, j, k) in FANO:
        z[k] += x[i] * y[j] - x[j] * y[i]
        z[i] += x[j] * y[k] - x[k] * y[j]
        z[j] += x[k] * y[i] - x[i] * y[k]
    return z

def oconj(x):
    return [x[0]] + [-v for v in x[1:]]

def cdmul_rec(x, y):
    # rekursiv ueber die CD-Halbe: (a,b)*(c,d)
    a, b = list(x[:8]), list(x[8:])
    c, d = list(y[:8]), list(y[8:])
    first = [u - v for u, v in zip(omul(a, c), omul(oconj(d), b))]
    second = [u + v for u, v in zip(omul(d, a), omul(b, oconj(c)))]
    return np.array(first + second)

E16 = np.eye(16)
def Lm(a): return np.array([cdmul_rec(a, E16[j]) for j in range(16)]).T

def basis(i):
    v = np.zeros(16); v[i] = 1.0
    return v

oct_e = [basis(i) for i in range(1, 8)]
E8 = basis(8)
L8 = Lm(E8)
R8 = np.array([cdmul_rec(E16[j], E8) for j in range(16)]).T

def uvec(th, q):
    return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])

def Gammas(th):
    return [Lm(uvec(th, q)) for q in oct_e] + [L8]

def main():
    lines = []
    def say(s):
        lines.append(s); print(s, flush=True)
    rng = np.random.default_rng(9590)

    J = -L8 @ R8
    j2 = float(np.abs(J @ J - np.eye(16)).max())
    diagJ = np.round(np.diag(J)).astype(int)
    idx = [j for j in range(16) if j not in (0, 8)]
    C = 0.5 * (np.eye(16) + J); A = 0.5 * (np.eye(16) - J)
    r2pi_idx = np.exp(1j * math.pi * diagJ)[idx]
    versatz_gezwungen = bool(np.allclose(r2pi_idx, -1.0))
    say(f'j2 = {j2!r}')
    say(f'versatz_gezwungen = {versatz_gezwungen}')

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
    chain = [BETA_PAIR, BETA_SYM_FULL, 1.86469976460937, 0.12738402314094803, 0.237532957965920664,
             0.27406685823282999, math.log(3) / 2, 1 / math.sqrt(3), 0.549315451920, 0.549160679313]
    candidates = rvals + chain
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
    hits = sum(1 for v in specvals for x in candidates if abs(v - x) <= TOL and v != 0.0 and x != 0.0)
    chain_hits = sum(1 for v in specvals for x in chain if abs(v - x) <= TOL and v != 0.0)
    min_bp = float(np.min(np.abs(specvals - BETA_PAIR)))
    say(f'n_spec = {len(specvals)}')
    say(f'H684a_hits = {hits}')
    say(f'H684a_chain_hits = {chain_hits}')
    say(f'min_ev_beta_pair = {min_bp!r}')

    with open(os.path.join(HERE, 'k959b_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')

    def first_float(path, key):
        for ln in open(os.path.join(HERE, path), encoding='utf-8'):
            if key in ln:
                m = re.search(r'([0-9]+\.?[0-9]*(?:[eE][+-]?[0-9]+)?)', ln.split(key, 1)[1])
                if m: return float(m.group(1))
        return None
    R = r'([0-9.eE+-]+)'
    comp = []
    def add(name, key):
        mv = first_float('k959_out.txt', key); cv = first_float('k959b_out.txt', key)
        if mv is None or cv is None: return
        rel = abs(mv - cv) / max(abs(mv), 1e-30) if mv != 0 else abs(cv)
        comp.append({'name': name, 'main': {'path': 'k959_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                     'cross': {'path': 'k959b_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                     'rel': rel * 1.001 + 1e-15, 'abs': abs(mv - cv) * 1.001 + 1e-18})
    for key in ('n_spec', 'H684a_chain_hits', 'min_ev_beta_pair', 'j2'):
        add(key, key)
    with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
        json.dump(comp, f, indent=2, ensure_ascii=False)
    say(f'vergleich entries = {len(comp)}')

main()
