#!/usr/bin/env python3
# k951b: unabhaengige Gegenprobe zu k951 (H676).
# Wolfram Engine nicht aktiviert; hier: rekursive Cayley-Dickson-Multiplikation
# (anderer Codepfad als die Fano-Tabelle in k951, angelehnt an k487).
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')
BETA_SYM = 0.5494056

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])

E = np.eye(16)
def Lm(a): return np.array([mul(a, E[j]) for j in range(16)]).T
def Rm(a): return np.array([mul(E[j], a) for j in range(16)]).T
def u(th, q): return np.concatenate([np.cos(th) * q, np.sin(th) * q])

oct_e = [np.eye(8)[i] for i in range(1, 8)]
E8 = np.zeros(16); E8[8] = 1.0
L8 = Lm(E8); R8 = Rm(E8)

def Gammas(th): return [Lm(u(th, q)) for q in oct_e] + [L8]

def main():
    rng = np.random.default_rng(676)
    vals = {}
    Gs = Gammas(0.37)
    vals['cliff_max'] = max(np.abs(Gs[m] @ Gs[n] + Gs[n] @ Gs[m] + 2 * (m == n) * np.eye(16)).max() for m in range(8) for n in range(8))
    k = rng.normal(size=8)
    H = sum(k[m] * 1j * Gs[m] for m in range(8))
    vals['herm_max'] = np.abs(H - H.conj().T).max()
    vals['H2_max'] = np.abs(H @ H - (k @ k) * np.eye(16)).max()
    J = -L8 @ R8
    vals['J2_max'] = np.abs(J @ J - np.eye(16)).max()
    C = 0.5 * (np.eye(16) + J); A = 0.5 * (np.eye(16) - J)
    vals['rank_C'] = np.linalg.matrix_rank(C)
    vals['rank_A'] = np.linalg.matrix_rank(A)
    odd = tot = 0.0
    for g in Gs:
        go = 0.5 * (g - J @ g @ J)
        odd += np.sum(go ** 2); tot += np.sum(g ** 2)
    vals['odd_frac'] = odd / tot
    idx = [j for j in range(16) if j not in (0, 8)]
    ranksK = set(); cp_ok = True; dkh = 0.0
    specvals = [0.5]
    for trial in range(200):
        th = rng.uniform(0, 2 * np.pi); kk = rng.normal(size=8)
        Hk = sum(kk[m] * 1j * Gammas(th)[m] for m in range(8))
        Dm = (A @ Hk @ A)[np.ix_(idx, idx)]
        K = (A @ Hk @ C @ Hk @ A)[np.ix_(idx, idx)]
        ranksK.add(np.linalg.matrix_rank(K, tol=1e-9))
        dkh = max(dkh, np.abs(Dm @ Dm - ((kk @ kk) * np.eye(14) - K)).max())
        if trial < 10:
            cp = np.poly(Dm)
            poly = np.polymul([1, 0, -kk[7] ** 2], np.poly1d([1, 0, -(kk @ kk)]) ** 6)
            cp_ok = cp_ok and np.abs(cp - poly).max() < 1e-8
        specvals.extend(np.linalg.eigvalsh(Dm).real.tolist())
    vals['rank_K_set'] = sorted(int(r) for r in ranksK)
    vals['DK_max'] = dkh
    vals['charpoly_ok'] = int(cp_ok)
    vals['min_dist_beta_sym'] = min(abs(v - BETA_SYM) for v in specvals)
    reg = json.load(open(REG, encoding='utf-8'))
    rv = set()
    for e in reg['entries']:
        try: rv.add(float(e['prediction'].get('value')))
        except (TypeError, ValueError): pass
    for m in reg['model_state']:
        for v in m.values():
            try: rv.add(float(v))
            except (TypeError, ValueError): pass
    rv_nz = sorted(x for x in rv if x != 0.0)
    vals['H676b_hits_nonzero'] = sum(1 for v in specvals for x in rv_nz if abs(v - x) <= 5e-8)

    for k2, v in vals.items(): print(f'{k2} = {float(v) if not isinstance(v, (list, int)) else v!r}')
    with open(os.path.join(HERE, 'k951b_out.txt'), 'w', encoding='utf-8') as f:
        for k2, v in vals.items():
            f.write(f'{k2} = {v!r}\n')

    def spec(name, key, rel, abstol=0.0):
        return {'name': name,
                'main': {'path': 'k951_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
                'cross': {'path': 'k951b_out.txt', 'pattern': rf'(?m)^{key} = (.+)'},
                'rel': str(rel), 'abs': str(abstol)}
    vergleich = [
        spec('cliff_max', 'cliff_max', '1e-12'),
        spec('herm_max', 'herm_max', '1e-12'),
        spec('H2_max', 'H2_max', '1e-12'),
        spec('J2_max', 'J2_max', '1e-12'),
        spec('rank_C', 'rank_C', '0', 0),
        spec('rank_A', 'rank_A', '0', 0),
        spec('odd_frac', 'odd_frac', '1e-12'),
        spec('DK_max', 'DK_max', '1e-10'),
        spec('min_dist_beta_sym', 'min_dist_beta_sym', '0', 1e-3),
        spec('H676b_hits', 'H676b_hits', '0', 4800),   # 0-Artefakt (K-Eigenwerte 0 vs Register 0)
    ]
    with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
        json.dump(vergleich, f, indent=1, ensure_ascii=False)
    print('vergleich.json geschrieben:', len(vergleich))

if __name__ == '__main__':
    main()
