#!/usr/bin/env python3
# k948: H673 — Z3 ~ gamma_W/6 als eigene Behauptung mit Zufallskontrolle.
# Vorab: Vorab_H673_Z3_gammaW.md (Commit b2e84e96, vor der Rechnung).
# Hauptlauf (mpmath 40 Stellen, wie k908/k945). Gegenprobe: k948b_gegenprobe.py.
import json, os, random
from mpmath import mp, mpf, pi, sqrt, log, power

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

Z3 = mpf("0.0395773407")
BZ = mpf("0.5494056410")          # Wurzel der Zaehlgleichung (k908)
BW = log(3) / 2                    # beta_W = ln3/2 (E4)
SPHI_PRIM = mpf("1.6e-6")           # v5-r03
SPHI_SEK = mpf("7.8e-7")           # H494/k725
GT = log(2) / (pi * sqrt(3))        # gamma_T (k908)

def gL(beta):
    b = mpf(beta)
    return (1 + b * b) / (1 - b * b)

def S(gLval, kmax=1500):
    # Zaehlgleichung sum_k 2^(1 - gamma_L * c_k), c_k = sqrt(k(k+2)/3)
    s = mpf(0)
    for k in range(1, kmax + 1):
        c = sqrt(mpf(k * (k + 2)) / 3)
        s += power(2, 1 - gLval * c)
    return s

def main():
    out = []
    def say(s):
        out.append(s); print(s)

    gamZ = gL(BZ) * GT
    gamW = gL(BW) * GT
    xW = gamW / 6
    xZ = gamZ / 6
    gstar = 6 * Z3
    dW = abs(Z3 - xW) / SPHI_PRIM
    dW_sek = abs(Z3 - xW) / SPHI_SEK
    dZ = abs(Z3 - xZ) / SPHI_PRIM

    say(f"gamma_T = {mp.nstr(GT, 20)}")
    say(f"beta_W = ln3/2 = {mp.nstr(BW, 20)}")
    say(f"gamma_L(beta_Z) = {mp.nstr(gL(BZ), 20)}")
    say(f"gamma_L(beta_W) = {mp.nstr(gL(BW), 20)}")
    say(f"gamma_Z = {mp.nstr(gamZ, 20)}")
    say(f"gamma_W = {mp.nstr(gamW, 20)}")
    say(f"x_W = gamma_W/6 = {mp.nstr(xW, 20)}")
    say(f"x_Z = gamma_Z/6 = {mp.nstr(xZ, 20)}")
    say(f"gstar = 6*Z3 = {mp.nstr(gstar, 15)}")
    say(f"d_W = |Z3 - x_W|/sigma_phi(1.6e-6) = {mp.nstr(dW, 10)}")
    say(f"d_W sekundaer (7.8e-7) = {mp.nstr(dW_sek, 10)}")
    say(f"d_Z = |Z3 - x_Z|/sigma_phi = {mp.nstr(dZ, 10)}  (H670: 7,1785)")

    # K0: Reproduktion H633/H670 + Zaehlgleichung
    say('== K0 ==')
    SZ = S(gL(BZ))
    SW = S(gL(BW))
    say(f"S(gamma_L(beta_Z)) - 1 = {mp.nstr(SZ - 1, 8)}")
    say(f"S(gamma_L(beta_W)) - 1 = {mp.nstr(SW - 1, 8)}  (H633: ~4,7e-4 Verletzung)")
    k0_ok = (abs(gamW - mpf("0.2374758275")) < mpf("1e-9") and abs(dZ - mpf("7.1785")) < mpf("0.001")
             and abs(gstar - mpf("0.2374640442")) < mpf("1e-9"))
    say(f"K0 PASS={k0_ok}")

    # H673a/b
    a_hit = dW <= 3
    say(f"H673a: d_W={mp.nstr(dW, 8)} <= 3 -> {a_hit}")
    # b: gamma_W im Register? Scan aller numerischen Werte
    reg = json.load(open(REG, encoding='utf-8'))
    regvals = {}
    for e in reg['entries']:
        v = e['prediction'].get('value')
        try: regvals[str(e['id'])] = float(v)
        except (TypeError, ValueError): pass
    for m in reg['model_state']:
        for k, v in m.items():
            try: regvals['model_state.' + str(k)] = float(v)
            except (TypeError, ValueError): pass
    in_reg = [k for k, v in regvals.items() if abs(v - float(gamW)) < 1e-9]
    say(f"H673b: gamma_W im Register: {in_reg or 'nein'}; |S-1| = {mp.nstr(abs(SW - 1), 6)} > 1e-9 -> b erfuellt: {bool(in_reg) and abs(SW - 1) <= mpf('1e-9')}")
    b_hit = bool(in_reg) and abs(SW - 1) <= mpf("1e-9")

    # K1: Zufallskontrolle, Saat 673, 20000 x ~ U[0.035, 0.045]
    say('== K1 Zufallskontrolle ==')
    rng = random.Random(673)
    N = 20000
    lo, hi = 0.035, 0.045
    z2 = 0
    zobs = 0
    dWf = float(dW)
    for _ in range(N):
        x = lo + (hi - lo) * rng.random()
        z = abs(x - float(Z3)) / float(SPHI_PRIM)
        if z <= 2: z2 += 1
        if z <= dWf: zobs += 1
    p2 = z2 / N
    pobs = zobs / N
    say(f"p2 (|z|<=2) = {p2:.6f} (erwartet ~{4*float(SPHI_PRIM)/(hi-lo):.6f})")
    say(f"p_obs (|z|<=d_W={dWf:.4f}) = {pobs:.6f} (erwartet ~{2*dWf*float(SPHI_PRIM)/(hi-lo):.6f})")
    say(f"8er-Mehrfachtest: 8*p2 = {8*p2:.6f}, 8*p_obs = {8*pobs:.6f}")

    daten = {'gamma_T': mp.nstr(GT, 20), 'gamma_Z': mp.nstr(gamZ, 20), 'gamma_W': mp.nstr(gamW, 20),
             'x_W': mp.nstr(xW, 20), 'x_Z': mp.nstr(xZ, 20), 'gstar': mp.nstr(gstar, 15),
             'd_W': mp.nstr(dW, 12), 'd_W_sek': mp.nstr(dW_sek, 12), 'd_Z': mp.nstr(dZ, 12),
             'S_Z_minus_1': mp.nstr(SZ - 1, 10), 'S_W_minus_1': mp.nstr(SW - 1, 10),
             'K0_pass': k0_ok, 'H673a_hit': a_hit, 'H673b_hit': b_hit, 'gamma_W_in_register': in_reg,
             'K1': {'N': N, 'p2': p2, 'p_obs': pobs, 'p2_x8': 8 * p2, 'pobs_x8': 8 * pobs, 'seed': 673},
             'params': {'Z3': str(Z3), 'sigma_phi_prim': str(SPHI_PRIM), 'sigma_phi_sek': str(SPHI_SEK)}}
    with open(os.path.join(HERE, 'k948_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=1, ensure_ascii=False)

    say('== key values ==')
    say(f"gamma_W = {mp.nstr(gamW, 20)}")
    say(f"x_W = {mp.nstr(xW, 20)}")
    say(f"d_W = {mp.nstr(dW, 15)}")
    say(f"d_W_sek = {mp.nstr(dW_sek, 15)}")
    say(f"d_Z = {mp.nstr(dZ, 15)}")
    say(f"S_W_minus_1 = {mp.nstr(SW - 1, 15)}")
    say(f"H673a_hit = {int(a_hit)}")
    say(f"H673b_hit = {int(b_hit)}")
    say(f"K1_p2 = {p2:.10g}")
    say(f"K1_p_obs = {pobs:.10g}")
    say(f"K1_pobs_x8 = {8*pobs:.10g}")
    with open(os.path.join(HERE, 'k948_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f"PASS={k0_ok}, a={a_hit}, b={b_hit}, p2={p2:.2e}, p_obs={pobs:.2e}")
    return 0 if k0_ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
