# -*- coding: utf-8 -*-
"""k943 - Test H668 (Vorab: Vorab_H668_OP1_Zaehlregeln.md, Commit f09575b4).

Zaehlregeln-Vergleich unter der H666-Bedingung: DL/M (Gewicht 2), ABCK (j=1/2),
Casimir/glatt (Gewicht n+1). Generizitaet unter Flaechenstoerung (Saat 668),
Katalog exakter Werte, beta_pair vs beta_sym.

Aufruf: python3 k943_op1_zaehlregeln.py > k943_out.txt
Liefert Zahlen und PASS/FAIL nach Wortlaut der Kriterien a-d; faellt kein Urteil.
"""
import json
import mpmath as mp
import numpy as np

mp.mp.dps = 40


def P(s=""):
    print(s, flush=True)


CHK = []


def chk(name, ok):
    CHK.append((name, bool(ok)))
    P(f"{'PASS' if ok else 'FAIL'}  {name}")


NJ = 2000
A_area = [mp.sqrt(mp.mpf(n) / 2 * (mp.mpf(n) / 2 + 1)) for n in range(1, NJ + 1)]


def gam_count(weight, area=None):
    ar = area if area is not None else A_area
    f = lambda g: mp.fsum(weight(n) * mp.exp(-2 * mp.pi * g * ar[n - 1]) for n in range(1, NJ + 1)) - 1
    return mp.findroot(f, mp.mpf("0.25"))


# --- H668a: Wurzeln pro Zaehlregel ---
P("== H668a: Zaehlwerte pro Regel ==")
g_M = gam_count(lambda n: 2)                                   # DL/M: Gewicht 2, alle Spins
g_P = gam_count(lambda n: n + 1)                                 # Casimir/glatt: Gewicht n+1
g_T = mp.findroot(lambda g: 2 * mp.exp(-2 * mp.pi * g * A_area[0]) - 1, mp.mpf("0.13"))  # ABCK: j=1/2
kappa_ABCK_exact = mp.log(2) / (4 * mp.pi * mp.sqrt(3))
res = {
    "gamma_M_DL_M": g_M, "gamma_T_ABCK": g_T, "gamma_P_Casimir": g_P,
    "kappa_ABCK_exact": kappa_ABCK_exact,
}
gamL = g_M / g_T
beta_pair = mp.sqrt((gamL - 1) / (gamL + 1))
res["gamma_L"] = gamL
res["beta_pair"] = beta_pair
beta_sym = mp.mpf("0.5494056")
res["beta_sym"] = beta_sym
res["abs_beta_diff"] = abs(beta_pair - beta_sym)
for k in ("gamma_M_DL_M", "gamma_T_ABCK", "gamma_P_Casimir", "kappa_ABCK_exact", "gamma_L", "beta_pair"):
    P(f"{k} = {mp.nstr(res[k], 25)}")
P(f"beta_sym = {mp.nstr(beta_sym, 12)}")
P(f"|beta_pair - beta_sym| = {mp.nstr(res['abs_beta_diff'], 15)}")
chk("a.1 gamma_M wie H629 (15 Stellen)", abs(g_M - mp.mpf("0.237532957965921")) < mp.mpf("1e-14"))
chk("a.2 gamma_T wie H629 (15 Stellen)", abs(g_T - mp.mpf("0.127384023140948")) < mp.mpf("1e-14"))
chk("a.3 gamma_P wie H629 (15 Stellen)", abs(g_P - mp.mpf("0.274066858232830")) < mp.mpf("1e-14"))
chk("a.4 gamma_L = 1.864700 (6 Stellen, tex)", abs(gamL - mp.mpf("1.864700")) < mp.mpf("5e-7"))
chk("a.5 Residuen < 1e-30", all([abs(mp.fsum([mp.mpf(2) * mp.exp(-2 * mp.pi * g_M * A_area[n - 1]) for n in range(1, NJ + 1)]) - 1) < mp.mpf("1e-30"),
                                 abs(2 * mp.exp(-2 * mp.pi * g_T * A_area[0]) - 1) < mp.mpf("1e-30")]))

# --- H668b: Generizitaet unter Flaechenstoerung ---
P()
P("== H668b: Flaechenstoerung A_n -> A_n*(1+delta), Saat 668, 64 Versuche je Regel ==")
rng = np.random.default_rng(668)
# Katalog exakter Werte
catalog = set()
for q in range(1, 101):
    for p in range(0, 4 * q + 1):
        catalog.add(mp.mpf(p) / q)
for v in ("ln2/(4 pi sqrt3)", "pi/sqrt3", "ln2", "sqrt2/pi", "1/pi", "pi/4"):
    catalog.add(mp.e ** 0 + mp.mpf(str(eval(v.replace("ln", "mp.log").replace("pi", "mp.pi").replace("sqrt", "mp.sqrt"))))) if False else None
catalog = {mp.mpf(p) / q for q in range(1, 101) for p in range(0, 4 * q + 1)}
catalog |= {mp.log(2) / (4 * mp.pi * mp.sqrt(3)), mp.pi / mp.sqrt(3), mp.log(2), mp.sqrt(2) / mp.pi, 1 / mp.pi, mp.pi / 4}

def pert_root(weight, delta):
    ar = [a * (1 + delta) for a in A_area]
    f = lambda g: mp.fsum(weight(n) * mp.exp(-2 * mp.pi * g * ar[n - 1]) for n in range(1, NJ + 1)) - 1
    return mp.findroot(f, mp.mpf("0.25"))

rules = {"DL_M": lambda n: 2, "ABCK": None, "Casimir": lambda n: n + 1}
hits = 0
tot = 0
for trial in range(64):
    d = float(rng.uniform(-1e-3, 1e-3))
    r_M = pert_root(lambda n: 2, d)
    ar = [a * (1 + d) for a in A_area]
    r_T = mp.findroot(lambda g: 2 * mp.exp(-2 * mp.pi * g * ar[0]) - 1, mp.mpf("0.13"))
    r_P = pert_root(lambda n: n + 1, d)
    for r in (r_M, r_T, r_P):
        tot += 1
        if any(abs(r - c) < mp.mpf("1e-12") for c in catalog):
            hits += 1
P(f"gestoerte Wurzeln gesamt: {tot}, innerhalb 1e-12 eines Katalogwerts: {hits}")
chk("b.1 Anteil exakter Werte unter Stoerung = 0 (Mass null, H666)", hits == 0 and tot == 192)

# --- H668c: Zaehlwert vs Postulat ---
P()
P("== H668c: beta_pair vs beta_sym ==")
P(f"beta_pair = {mp.nstr(beta_pair, 20)}, |diff| = {mp.nstr(res['abs_beta_diff'], 8)}")
chk("c.1 |beta_pair - beta_sym| > 1e-9 (kein exakter Zaehlwert, nur Fenster)", res["abs_beta_diff"] > mp.mpf("1e-9"))
chk("c.2 beta_pair im m_W-Fenster [0.545, 0.570] (bekannter 0.6-sigma-Treffer)", mp.mpf("0.545") <= beta_pair <= mp.mpf("0.570"))
# Casimir allein: beta aus gamma_P als gamma_L-Ersatz (Kontrolle)
gamL_P = g_P / g_T
beta_P = mp.sqrt((gamL_P - 1) / (gamL_P + 1))
P(f"Kontrolle Casimir/ABCK: gamma_L = {mp.nstr(gamL_P, 15)}, beta = {mp.nstr(beta_P, 15)}, |diff zu beta_sym| = {mp.nstr(abs(beta_P - beta_sym), 6)}")
res["beta_Casimir"] = beta_P
chk("c.3 Casimir/ABCK liefert beta_sym nicht exakt", abs(beta_P - beta_sym) > mp.mpf("1e-9"))

P()
P("== JSON ==")
out = {"test": "H668", "k": "k943", "seed": 668,
       "gamma_M_DL_M": mp.nstr(g_M, 30), "gamma_T_ABCK": mp.nstr(g_T, 30), "gamma_P_Casimir": mp.nstr(g_P, 30),
       "gamma_L": mp.nstr(gamL, 30), "beta_pair": mp.nstr(beta_pair, 25), "beta_sym": "0.5494056",
       "abs_beta_diff": mp.nstr(res["abs_beta_diff"], 12), "beta_Casimir": mp.nstr(beta_P, 20),
       "mc_trials": 64, "mc_total": tot, "mc_catalog_hits": hits,
       "chk": [[n, o] for n, o in CHK]}
with open("k943_daten.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
P("k943_daten.json geschrieben")
P()
P(f"== chk summary: {sum(1 for _, o in CHK if o)} PASS, {sum(1 for _, o in CHK if not o)} FAIL ==")
