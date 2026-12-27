#!/usr/bin/env python3
# k950: H675 — beta_sym ueber den m_W-Fehlerkorridor (H271/H319-Folge).
# Vorab: Vorab_H675_mW_Korridor.md (Commit df7444c1, vor der Rechnung).
# Hauptlauf (mpmath 40, wie k908). Gegenprobe: k950b_gegenprobe.py.
import json, os, random
from mpmath import mp, mpf, pi, sqrt, log, power, findroot

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))

# PDG / Bestand
ME = mpf("0.51099895"); MMU = mpf("105.6583755"); MTAU = mpf("1776.93"); SMTAU = mpf("0.09")
MZ = mpf("91.1880")                 # GeV, wie H271/k488
MW_PDG = mpf("80.3625"); SW = mpf("0.0077")   # GeV, PDG 2026 (H271)
GT = log(2) / (pi * sqrt(3))        # gamma_T (k908)
BETA_SYM = mpf("0.5494056410")      # Z1 als Wurzel der Zaehlgleichung, wie H271/k488/k908 (Register 7-st: 0,5494056)
GAM_L_H668 = mpf("1.86469976460937") # gamma_L = gamma_M/gamma_T (H668)

def gL(beta):
    b = mpf(beta)
    return (1 + b * b) / (1 - b * b)

def mW(beta):
    g = gL(beta)
    return MZ * g / sqrt(1 + g * g)

def zW(beta):
    return (mW(beta) - MW_PDG) / SW

def ratios(r2, t):
    s = [1 + 2 * sqrt(r2) * mpf.__class__ and 1 + 2 * sqrt(r2) * __import__('mpmath').cos(t + 2 * pi * i / 3) for i in range(3)]
    m = sorted(x ** 2 for x in s)
    return [x / m[1] for x in m]

from mpmath import cos
def ratios2(r2, t):
    s = [1 + 2 * sqrt(r2) * cos(t + 2 * pi * i / 3) for i in range(3)]
    m = sorted(x ** 2 for x in s)
    return [x / m[1] for x in m]

def mtau_h102(beta):
    gg = gL(beta) * GT
    t = (pi / 4 - gg / 2) / 3
    r2 = findroot(lambda r: ratios2(r, t)[0] - ME / MMU, mpf("0.5"), tol=mpf("1e-35"))
    return ratios2(r2, t)[2] * MMU

def zT(beta):
    return (mtau_h102(beta) - MTAU) / SMTAU

# Kandidaten
fix = findroot(lambda b: b - power(2, 1 - gL(b)), mpf("0.5493"))
CANDS = {
    "beta_sym_Z1": BETA_SYM,
    "beta_pair_H668": sqrt((GAM_L_H668 - 1) / (GAM_L_H668 + 1)),
    "2^(1-gamma_L)": power(2, 1 - gL(BETA_SYM)),
    "Fixpunkt": fix,
    "ln3/2": log(3) / 2,
}

def main():
    out = []
    def say(s):
        out.append(s); print(s, flush=True)

    say("== Kandidaten: z_W und z_tau ==")
    table = {}
    for name, b in CANDS.items():
        zw = zW(b); zt = zT(b)
        table[name] = {'beta': mp.nstr(b, 20), 'mW_GeV': mp.nstr(mW(b), 15), 'z_W': mp.nstr(zw, 10),
                      'mtau_MeV': mp.nstr(mtau_h102(b), 15), 'z_tau': mp.nstr(zt, 10),
                      'survives_both': bool(abs(zw) <= 2 and abs(zt) <= 2)}
        say(f"  {name:<16} beta={mp.nstr(b, 12)}  m_W={mp.nstr(mW(b), 10)} GeV z_W={mp.nstr(zw, 6)}  "
            f"m_tau={mp.nstr(mtau_h102(b), 10)} MeV z_tau={mp.nstr(zt, 6)}  survives={table[name]['survives_both']}")

    # K0: H271 z_W-Werte, H319-Korridore, H670 z_tau
    say('== K0 ==')
    say(f"  H271 z_W: beta_sym {mp.nstr(zW(BETA_SYM), 6)} (erw -0,13), 2^(1-g) {mp.nstr(zW(power(2,1-gL(BETA_SYM))), 6)} (erw -1,47), "
        f"Fixpunkt {mp.nstr(zW(fix), 6)} (erw -0,62), ln3/2 {mp.nstr(zW(log(3)/2), 6)} (erw -0,68)")
    say(f"  H670: z_tau(gamma_Z) = {mp.nstr(zT(BETA_SYM), 6)} (erw 2,2678), z_tau(gamma_W=ln3/2) = {mp.nstr(zT(log(3)/2), 6)} (erw 0,7473)")
    # Korridore in beta (2 sigma), invertiert per Bisektion
    def inv_zW(target):  # beta mit z_W = target
        f = lambda b: zW(b) - target
        return findroot(f, mpf("0.549"))
    def inv_zT(target):
        f = lambda b: zT(b) - target
        return findroot(f, mpf("0.549"))
    w_lo, w_hi = sorted([inv_zW(-2), inv_zW(2)])
    t_lo, t_hi = sorted([inv_zT(2), inv_zT(-2)])   # z_tau faellt mit beta
    say(f"  m_W-2sigma-Korridor: [{mp.nstr(w_lo, 12)}; {mp.nstr(w_hi, 12)}]  (H271/H319: [0,549074; 0,549784])")
    say(f"  m_tau-2sigma-Korridor: [{mp.nstr(t_lo, 12)}; {mp.nstr(t_hi, 12)}]  (H319: [0,549126; 0,549388])")
    lo = max(w_lo, t_lo); hi = min(w_hi, t_hi)
    say(f"  Schnitt: [{mp.nstr(lo, 12)}; {mp.nstr(hi, 12)}]")
    k0_ok = (abs(w_lo - mpf("0.549074")) < mpf("2e-6") and abs(w_hi - mpf("0.549784")) < mpf("2e-6")
             and abs(t_lo - mpf("0.549126")) < mpf("2e-6") and abs(t_hi - mpf("0.549388")) < mpf("2e-6")
             and abs(zW(BETA_SYM) - mpf("-0.13")) < mpf("0.01") and abs(zT(BETA_SYM) - mpf("2.2678")) < mpf("0.001"))
    say(f"  K0 PASS={k0_ok}")

    # H675b: welche Kandidaten im Schnitt
    say('== H675b: Kandidaten im 2sigma-Schnitt m_W ∩ m_tau ==')
    inb = {name: (lo <= b <= hi) for name, b in CANDS.items()}
    for name, v in inb.items(): say(f"  {name:<16} im Schnitt: {v}")

    # K1: Scan im m_W-Korridor, Saat 675
    say('== K1 Scan: 20000 beta im m_W-2sigma-Korridor, Saat 675 ==')
    rng = random.Random(675)
    N = 20000
    n_both = 0
    zt_at_sym = float(zT(BETA_SYM))
    cnt_le = 0
    argmin = (mp.mpf(9), None)
    for _ in range(N):
        b = float(w_lo) + (float(w_hi) - float(w_lo)) * rng.random()
        zw = float(zW(b)); zt = float(zT(b))
        if abs(zw) <= 2 and abs(zt) <= 2: n_both += 1
        if abs(zt) <= abs(zt_at_sym): cnt_le += 1
        if abs(zw) < argmin[0]: argmin = (abs(zw), b)
    p_both = n_both / N
    pct_sym = 100.0 * cnt_le / N
    say(f"  p(|z_W|<=2 und |z_tau|<=2) = {p_both:.4f} (Schnitt-Anteil im m_W-Korridor)")
    say(f"  Perzentil von beta_sym in |z_tau|: {pct_sym:.1f}% der Korridor-beta haben |z_tau| <= |z_tau(beta_sym)|")
    say(f"  argmin |z_W| im Korridor: beta = {argmin[1]:.7f} (|z_W| = {argmin[0]:.4f}); beta_sym = {float(BETA_SYM):.7f}")

    daten = {'table': table, 'K0': {'pass': k0_ok, 'w_corridor': [mp.nstr(w_lo, 15), mp.nstr(w_hi, 15)],
             'tau_corridor': [mp.nstr(t_lo, 15), mp.nstr(t_hi, 15)], 'schnitt': [mp.nstr(lo, 15), mp.nstr(hi, 15)]},
             'H675b_in_schnitt': inb,
             'K1': {'N': N, 'p_both': p_both, 'pct_sym_ztau': pct_sym, 'argmin_zW_beta': argmin[1], 'seed': 675}}
    with open(os.path.join(HERE, 'k950_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=1, ensure_ascii=False)

    say('== key values ==')
    for name, b in CANDS.items():
        say(f"zW_{name} = {mp.nstr(zW(b), 15)}")
        say(f"zT_{name} = {mp.nstr(zT(b), 15)}")
    say(f"w_lo = {mp.nstr(w_lo, 17)}")
    say(f"w_hi = {mp.nstr(w_hi, 17)}")
    say(f"t_lo = {mp.nstr(t_lo, 17)}")
    say(f"t_hi = {mp.nstr(t_hi, 17)}")
    say(f"K1_p_both = {p_both:.10g}")
    say(f"K1_pct_sym = {pct_sym:.10g}")
    say(f"argmin_zW_beta = {argmin[1]:.10g}")
    with open(os.path.join(HERE, 'k950_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f"PASS={k0_ok}")
    return 0 if k0_ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
