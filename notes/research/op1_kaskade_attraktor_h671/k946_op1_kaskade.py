#!/usr/bin/env python3
# k946: H671 — Kaskaden-Attraktor r28.2(c) -> beta_sym an ausgezeichnetem Winkel?
# Vorab: Vorab_H671_Kaskade_Attraktor.md (Commit f7946ff5, vor der Rechnung).
# Hauptlauf. Gegenprobe unabhaengig in k946b_gegenprobe.py.
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

ALPHA = math.pi / 6.0                      # festgesetzt wie r23.4(a)
COS2A = math.cos(2.0 * ALPHA)              # = 1/2

BETA_SYM = 0.5494056                       # Z1, 7 Stellen, Rundung +-5e-8
GAMMA_L  = 1.8646996                       # Register-7-Stellen (H668 full 1.86469976460937)
ETA_M    = 0.6175295                       # artanh(beta_sym), Matrix Uebersetzung
TOL      = 5e-8                            # Register-Rundung
CH_TOL   = 1e-6                            # Zufallskontrolle

def b_inf(theta):
    s = math.sin(theta) ** 2
    c = math.cos(theta) ** 2
    return s / (1.0 - c * COS2A)

def b_inf_full(theta, alpha):
    s = math.sin(theta) ** 2
    c = math.cos(theta) ** 2
    return s / (1.0 - c * math.cos(2.0 * alpha))

# Readouts (vorab festgelegt)
def R1(b): return b                                   # beta = b
def R2(b): return math.sqrt((1.0 - b) / (1.0 + b))    # beta aus x=(1-b)/(1+b)
def R3(b):                                            # beta_pair-Readout mit kinematischem gamma
    g = 1.0 / math.sqrt(1.0 - b * b)
    return math.sqrt((g - 1.0) / (g + 1.0))
def R4(b): return math.atanh(b)                       # eta = artanh(b)
def R5(b): return (1.0 + b * b) / (1.0 - b * b)       # gamma_L = cosh 2eta
def R6(b): return math.atanh(b)                       # beta = artanh(b) (Naehe artanh(1/2))

READOUTS = {'R1': (R1, 'beta_sym'), 'R2': (R2, 'beta_sym'), 'R3': (R3, 'beta_sym'),
            'R4': (R4, 'eta'), 'R5': (R5, 'gamma_L'), 'R6': (R6, 'beta_sym')}
TARGETS = {'beta_sym': BETA_SYM, 'gamma_L': GAMMA_L, 'eta': ETA_M}

THETA_HOPF = math.asin(1.0 / math.sqrt(3.0))          # sin^2 = 1/3
DIST = {'hopf': THETA_HOPF, 'pi/6': math.pi / 6.0, 'pi/12': math.pi / 12.0}

def solve_theta(b_target):
    # b_inf ist streng monoton in theta auf (0, pi/2); Bisektion
    lo, hi = 1e-12, math.pi / 2 - 1e-12
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if b_inf(mid) < b_target: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)

def invert_readout(name, T):
    # R(b) = T nach b aufloesen (geschlossen je Readout); None wenn nicht im Bild
    if name == 'R1' or name == 'R6':
        return math.tanh(T) if name == 'R6' else T
    if name == 'R2':
        return (1.0 - T * T) / (1.0 + T * T)
    if name == 'R3':
        g = (1.0 + T * T) / (1.0 - T * T)      # T^2=(g-1)/(g+1)
        return math.sqrt(1.0 - 1.0 / (g * g)) if g > 1.0 else None
    if name == 'R4':
        return math.tanh(T)
    if name == 'R5':
        return math.sqrt((T - 1.0) / (T + 1.0)) if T > 1.0 else None
    return None

def main():
    out = []
    def say(s):
        out.append(s); print(s)

    # K0: Kontrolle r23.4(a)
    say('== K0 Kontrolle r23.4(a), alpha=pi/6 ==')
    k0 = {}
    for deg, expect in [(1.0, 0.0006), (30.0, 0.40), (60.0, 0.86), (89.9, 1.0000)]:
        th = math.radians(deg)
        v = b_inf(th)
        k0[f'theta_{deg}'] = v
        say(f'  theta={deg:>5}°  b_inf={v:.6f}  (r23.4(a): {expect})')
    bh = b_inf(THETA_HOPF)
    k0['hopf_b_inf'] = bh
    say(f'  Hopf-Punkt theta={math.degrees(THETA_HOPF):.4f}°  b_inf={bh:.15f}  (erwartet 0.5)')
    k0_ok = (abs(bh - 0.5) < 1e-12 and abs(k0['theta_1.0'] - 0.0006) < 5e-5
             and abs(k0['theta_30.0'] - 0.40) < 5e-3 and abs(k0['theta_60.0'] - 0.86) < 5e-3
             and abs(k0['theta_89.9'] - 1.0000) < 5e-5)
    say(f'  K0 PASS={k0_ok}')

    # K1: direkte Treffer an ausgezeichneten Winkeln
    say('== K1 direkte Readouts an ausgezeichneten Winkeln, Schranke 5e-8 ==')
    k1 = []
    hits = 0
    for tname, th in DIST.items():
        b = b_inf(th)
        for rname, (rf, tkey) in READOUTS.items():
            v = rf(b)
            T = TARGETS[tkey]
            d = abs(v - T)
            hit = d <= TOL
            hits += hit
            k1.append({'theta': tname, 'readout': rname, 'b_inf': b, 'value': v,
                       'target': T, 'absdiff': d, 'hit': hit})
            say(f'  theta={tname:<6} {rname}: b_inf={b:.12f} R={v:.12f} T={T} |d|={d:.3e} hit={hit}')
    say(f'  K1 hits={hits}')

    # K2: invers — benoetigtes theta je Readout/Ziel
    say('== K2 inverse: theta*(R,T), Vergleich mit ausgezeichneten Winkeln (1e-6 rad) ==')
    k2 = []
    hits2 = 0
    for rname, (rf, tkey) in READOUTS.items():
        T = TARGETS[tkey]
        b = invert_readout(rname, T)
        if b is None or not (0.0 < b < 1.0):
            k2.append({'readout': rname, 'target': tkey, 'b_needed': b, 'theta_star': None, 'hit': False})
            say(f'  {rname} -> {tkey}: b={b} nicht im (0,1), kein theta')
            continue
        th = solve_theta(b)
        dmin = min(abs(th - t) for t in DIST.values())
        hit = dmin < 1e-6
        hits2 += hit
        k2.append({'readout': rname, 'target': tkey, 'b_needed': b, 'theta_star': th,
                   'theta_star_deg': math.degrees(th), 'dist_to_distinguished': dmin, 'hit': hit})
        say(f'  {rname} -> {tkey}: b*={b:.12f}, theta*={math.degrees(th):.6f}°, min|dtheta|={dmin:.3e} hit={hit}')
    say(f'  K2 hits={hits2}')

    # K3: Zufallskontrolle gegen alle Register-Werte
    say('== K3 Zufallskontrolle: 20000 theta x 6 Readouts x Register-Werte, |d|<=1e-6 ==')
    reg = json.load(open(REG, encoding='utf-8'))
    regvals = []
    for e in reg['entries']:
        v = e.get('prediction', {}).get('value')
        try: regvals.append(float(v))
        except (TypeError, ValueError): pass
    for m in reg['model_state']:
        for k, v in m.items():
            try: regvals.append(float(v))
            except (TypeError, ValueError): pass
    regvals = sorted(set(regvals))
    say(f'  Register-Werte geladen: {len(regvals)}')
    N = 20000
    hits3 = 0
    hit_examples = []
    for i in range(N):
        th = (i + 0.5) * (math.pi / 2.0) / N
        b = b_inf(th)
        for rname, (rf, _) in READOUTS.items():
            v = rf(b)
            for rv in regvals:
                if abs(v - rv) <= CH_TOL:
                    hits3 += 1
                    if len(hit_examples) < 10:
                        hit_examples.append({'theta_deg': math.degrees(th), 'readout': rname,
                                             'value': v, 'register': rv})
    expected = len(READOUTS) * len(regvals) * N * (2 * CH_TOL) / (math.pi / 2.0)
    say(f'  K3 hits={hits3}, expected~{expected:.2f}')
    for h in hit_examples: say(f'    z.B. {h}')

    daten = {'K0': k0, 'K0_pass': k0_ok, 'K1': k1, 'K1_hits': hits,
             'K2': k2, 'K2_hits': hits2, 'K3': {'hits': hits3, 'expected': expected,
             'n_theta': N, 'n_register': len(regvals), 'tol': CH_TOL, 'examples': hit_examples},
             'params': {'alpha': ALPHA, 'tol': TOL, 'beta_sym': BETA_SYM, 'gamma_L': GAMMA_L, 'eta': ETA_M,
                        'theta_hopf_deg': math.degrees(THETA_HOPF)}}
    with open(os.path.join(HERE, 'k946_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=1, ensure_ascii=False)
    with open(os.path.join(HERE, 'k946_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')

    ok = k0_ok
    print(f'PASS={ok} (K0), K1_hits={hits}, K2_hits={hits2}, K3={hits3}/{expected:.1f}')
    # maschinenlesbare Schluesselwerte fuer die Gegenprobe
    say('== key values ==')
    say(f'b_inf_1 = {k0["theta_1.0"]:.17g}')
    say(f'b_inf_30 = {k0["theta_30.0"]:.17g}')
    say(f'b_inf_60 = {k0["theta_60.0"]:.17g}')
    say(f'b_inf_899 = {k0["theta_89.9"]:.17g}')
    say(f'b_inf_hopf = {bh:.17g}')
    say(f'theta_hopf_deg = {math.degrees(THETA_HOPF):.17g}')
    for r in k1:
        if r['theta'] == 'hopf':
            say(f'{r["readout"]}_hopf = {r["value"]:.17g}')
            say(f'{r["readout"]}_hopf_absdiff = {r["absdiff"]:.17g}')
    for r in k2:
        if r.get('theta_star') is not None:
            say(f'theta_star_{r["readout"]}_deg = {r["theta_star_deg"]:.17g}')
            say(f'theta_star_{r["readout"]}_dist = {r["dist_to_distinguished"]:.17g}')
    say(f'K1_hits = {hits}')
    say(f'K2_hits = {hits2}')
    say(f'K3_hits = {hits3}')
    say(f'K3_expected = {expected:.6f}')
    # Out-Datei neu schreiben (inkl. Schluesselwerte)
    with open(os.path.join(HERE, 'k946_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    return 0 if ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
