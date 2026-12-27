#!/usr/bin/env python3
# k954: H679 — Kaskaden-Attraktor b_inf(theta,alpha) in gamma_L-/eta_M-Lesart:
# erreicht er gamma_L = 1.86469976460937 bzw eta_M an ausgezeichnetem (theta, alpha)?
# Vorab: Vorab_H679_Gamma_Fixpunkt.md (Commit 4bc80d62, vor der Rechnung).
# Hauptlauf (float). Gegenprobe: k954b_gegenprobe.py.
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = 0.5494056410
GAMMA_L  = 1.86469976460937
ETA_M    = math.atanh(BETA_SYM)
TOL      = 5e-8
CH_TOL   = 1e-6

def b_inf(theta, alpha):
    s = math.sin(theta) ** 2
    c = math.cos(theta) ** 2
    return s / (1.0 - c * math.cos(2.0 * alpha))

def R1(b): return b
def R2(b): return math.sqrt((1.0 - b) / (1.0 + b)) if b <= 1 else float('nan')
def R3(b):
    g = 1.0 / math.sqrt(max(1.0 - b * b, 1e-300))
    return math.sqrt((g - 1.0) / (g + 1.0))
def R4(b): return math.atanh(b) if b < 1 else float('nan')
def R5(b): return (1.0 + b * b) / (1.0 - b * b) if b < 1 else float('inf')
def R6(b): return math.atanh(b) if b < 1 else float('nan')

READOUTS = {'R1': (R1, 'beta_sym'), 'R2': (R2, 'beta_sym'), 'R3': (R3, 'beta_sym'),
            'R4': (R4, 'eta'), 'R5': (R5, 'gamma_L'), 'R6': (R6, 'beta_sym')}
TARGETS = {'beta_sym': BETA_SYM, 'gamma_L': GAMMA_L, 'eta': ETA_M}

THETA_HOPF = math.asin(1.0 / math.sqrt(3.0))
DIST_THETA = {'1deg': math.radians(1.0), '30deg': math.radians(30.0), '60deg': math.radians(60.0),
              '89.9deg': math.radians(89.9), 'hopf': THETA_HOPF, 'pi/6': math.pi / 6, 'pi/12': math.pi / 12}
DIST_ALPHA = {'pi/12': math.pi / 12, 'pi/6': math.pi / 6, 'pi/4': math.pi / 4, 'pi/3': math.pi / 3}

def solve_theta(b_target, alpha):
    lo, hi = 1e-12, math.pi / 2 - 1e-12
    flo = b_inf(lo, alpha) - b_target
    fhi = b_inf(hi, alpha) - b_target
    if flo * fhi > 0:
        return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        fm = b_inf(mid, alpha) - b_target
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return 0.5 * (lo + hi)

def inv_readout(name, T):
    if name == 'R1': return T
    if name == 'R2': return (1.0 - T * T) / (1.0 + T * T)
    if name == 'R3':
        g = (1.0 + T * T) / (1.0 - T * T)
        return math.sqrt(max(0.0, 1.0 - 1.0 / (g * g)))
    if name in ('R4', 'R6'): return math.tanh(T)
    if name == 'R5': return math.sqrt((T - 1.0) / (T + 1.0))
    return None

def main():
    out = []
    def say(s):
        out.append(s); print(s, flush=True)

    say('== K0: r23.4(a) Reproduktion (alpha=pi/6) ==')
    k0 = {}
    for deg, expect in ((1.0, 0.0006), (30.0, 0.40), (60.0, 0.86), (89.9, 1.0000)):
        v = b_inf(math.radians(deg), math.pi / 6)
        k0[f'theta_{deg}'] = v
        say(f'  theta={deg:>5}  b_inf={v:.6f}  (erwartet ~{expect})')
    bh = b_inf(THETA_HOPF, math.pi / 6)
    say(f'  Hopf: b_inf = {bh:.15f} (erwartet 0.5)')
    # H671-Repro: min ueber AUSGEZEICHNETEN theta bei alpha=pi/6 (wie H671)
    min_h671 = (1e9, None)
    for dn, dv in DIST_THETA.items():
        b = b_inf(dv, math.pi / 6)
        if b < 1:
            d = abs(math.atanh(b) - BETA_SYM)
            if d < min_h671[0]: min_h671 = (d, dn)
    say(f'  H671-Repro: min|artanh(b_inf)-beta_sym| an ausgezeichnetem theta, alpha=pi/6 = {min_h671[0]:.6e} bei {min_h671[1]} (H671: 9,946e-5 am Hopf-Punkt)')
    k0_ok = (abs(bh - 0.5) < 1e-12 and abs(min_h671[0] - 9.946e-5) < 1e-6
             and abs(k0['theta_1.0'] - 0.0006) < 5e-5 and abs(k0['theta_30.0'] - 0.40) < 5e-3
             and abs(k0['theta_60.0'] - 0.86) < 5e-3 and abs(k0['theta_89.9'] - 1.0000) < 5e-5)
    say(f'K0 PASS={k0_ok}')

    say('== H679a: direkt, ausgezeichnete (theta, alpha) x R1-R6 x Ziele ==')
    hits_a = []
    for tn, tv in DIST_THETA.items():
        for an, av in DIST_ALPHA.items():
            b = b_inf(tv, av)
            for rn, (rf, tk) in READOUTS.items():
                v = rf(b)
                if not (v == v) or abs(v) == float('inf'): continue
                d = abs(v - TARGETS[tk])
                if d <= TOL: hits_a.append((tn, an, rn, tk, d))
    say(f'H679a hits = {len(hits_a)}')
    for h in hits_a[:10]: say(f'  TREFFER: {h}')

    say('== H679b: invers 2D + 2D-Gitter min|d| ==')
    NA = 2000
    best2d = {rn + '_' + tk: (1e18, None, None) for rn, (rf, tk) in READOUTS.items()}
    hits_b = 0
    for i in range(NA):
        alpha = math.pi / 2 * (i + 0.5) / NA
        for rn, (rf, tk) in READOUTS.items():
            T = TARGETS[tk]
            b_t = inv_readout(rn, T)
            if b_t is None or not (b_t == b_t): continue
            th = solve_theta(b_t, alpha)
            if th is not None:
                for dn, dv in DIST_THETA.items():
                    if abs(th - dv) <= 1e-6:
                        hits_b += 1
                        say(f'  H679b TREFFER: readout={rn} ziel={tk} alpha={alpha:.6f} theta*={th:.8f} ~ {dn}')
    NT2 = 2000
    for i in range(NT2):
        theta = math.pi / 2 * (i + 0.5) / NT2
        for j in range(NA):
            alpha = math.pi / 2 * (j + 0.5) / NA
            b = b_inf(theta, alpha)
            for rn, (rf, tk) in READOUTS.items():
                v = rf(b)
                if not (v == v) or abs(v) == float('inf'): continue
                d = abs(v - TARGETS[tk])
                if d < best2d[rn + '_' + tk][0]:
                    best2d[rn + '_' + tk] = (d, theta, alpha)
    say(f'H679b theta*-Treffer an ausgezeichnetem Winkel = {hits_b}')
    for k, (d, th, al) in sorted(best2d.items()):
        say(f'  2D-min {k}: |d| = {d:.6e} bei theta={th:.6f} alpha={al:.6f}')

    say('== H679c: gamma_Attractor vs gamma_L, eta_Attractor vs eta_M ==')
    best_g = (1e18, None, None); best_e = (1e18, None, None)
    for i in range(NT2):
        theta = math.pi / 2 * (i + 0.5) / NT2
        for j in range(NA):
            alpha = math.pi / 2 * (j + 0.5) / NA
            b = b_inf(theta, alpha)
            if b < 1:
                dg = abs(R5(b) - GAMMA_L)
                if dg < best_g[0]: best_g = (dg, theta, alpha)
                de = abs(math.atanh(b) - ETA_M)
                if de < best_e[0]: best_e = (de, theta, alpha)
    say(f'  min|gamma_A - gamma_L| = {best_g[0]:.6e} bei theta={best_g[1]:.6f} alpha={best_g[2]:.6f}')
    say(f'  min|eta_A - eta_M|     = {best_e[0]:.6e} bei theta={best_e[1]:.6f} alpha={best_e[2]:.6f}')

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
    import random
    rng = random.Random(679)
    k1hits = 0; nsamp = 0
    for _ in range(20000):
        theta = rng.random() * math.pi / 2
        alpha = rng.random() * math.pi / 2
        b = b_inf(theta, alpha)
        vals = [rf(b) for rf, tk in READOUTS.values()]
        vals = [v for v in vals if v == v and abs(v) != float('inf')]
        nsamp += len(vals)
        for v in vals:
            for x in rv_nz:
                if abs(v - x) <= CH_TOL: k1hits += 1
    exp_k1 = nsamp * len(rv_nz) * 2 * CH_TOL / 1.0
    say(f'== K1: {k1hits} Treffer auf {len(rv_nz)} nonzero Register-Werte (Sample {nsamp} Readouts), erwartet ~{exp_k1:.2e} ==')

    say('== key values ==')
    say(f'H679a_hits = {len(hits_a)}')
    say(f'H679b_theta_hits = {hits_b}')
    for k, (d, th, al) in sorted(best2d.items()):
        say(f'min2d_{k} = {d!r}')
    say(f'min_gamma = {best_g[0]!r}')
    say(f'min_eta = {best_e[0]!r}')
    say(f'K1_hits = {k1hits}')
    say(f'K0_pass = {k0_ok}')

    with open(os.path.join(HERE, 'k954_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    daten = {'K0': {'pass': k0_ok, 'hopf_b': bh, 'h671_min': min_h671[0]},
             'H679a': {'hits': len(hits_a), 'hits_list': [list(h) for h in hits_a[:10]]},
             'H679b': {'theta_hits': hits_b, 'min2d': {k: v[0] for k, v in best2d.items()}},
             'H679c': {'min_gamma': best_g[0], 'min_eta': best_e[0]},
             'K1': {'hits': k1hits, 'expected': exp_k1, 'sample': nsamp, 'n_register_nonzero': len(rv_nz)}}
    with open(os.path.join(HERE, 'k954_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=2, ensure_ascii=False)

main()
