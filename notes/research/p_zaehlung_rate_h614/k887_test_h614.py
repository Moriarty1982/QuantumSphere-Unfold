"""H614 (k887): P-Zählung (alle 2j+1, gamma_P) als Rate der Strafe. Lesarten P1 (Wörterbuch cosh 2eps), P2 (HC als Strafe), P3 (Zahl direkt).
Aufruf: python3 k887_test_h614.py > k887_out.txt"""
import mpmath as mp, numpy as np
mp.mp.dps = 30
def p(*a): print(" ".join(str(x) for x in a))
J = [mp.mpf(n)/2 for n in range(1, 4000)]
def gam(w, js=J):
    f = lambda g: mp.fsum(w(j)*mp.e**(-2*mp.pi*g*mp.sqrt(j*(j+1))) for j in js) - 1
    return mp.findroot(f, 0.2)
gT = mp.log(2)/(mp.pi*mp.sqrt(3))
gM = gam(lambda j: 2)
gP = gam(lambda j: 2*j+1)
p("gamma_T =", mp.nstr(gT, 15), " gamma_M =", mp.nstr(gM, 15), " gamma_P =", mp.nstr(gP, 15))
Z = {"t=1 (P)": ("t", 1), "lambda=1/4": ("l", 0.25), "lambda=1/2": ("l", 0.5)}
TOL = 1e-3; hits = []
def dic(r):  # cosh 2eps = r, t = tanh eps, lambda = t/2
    eps = mp.acosh(r)/2; t = mp.tanh(eps); return eps, t, t/2
p("\nP1 Woerterbuch cosh 2eps = Verhaeltnis, t = tanh eps, lambda = t/2")
for nm, r in [("M/T (Kontrolle)", gM/gT), ("P/T", gP/gT), ("P/M", gP/gM)]:
    eps, t, l = dic(r)
    p(f"  {nm:16s} r = {mp.nstr(r,12)}  eps = {mp.nstr(eps,12)}  t = {mp.nstr(t,12)}  lambda = {mp.nstr(l,12)}")
    if nm.startswith("M/T"): continue
    for zn, (k, v) in Z.items():
        d = abs((t if k == "t" else l) - v)
        p(f"     Abstand zu {zn}: {mp.nstr(d, 6)}{'  TREFFER' if d < TOL else ''}")
        if d < TOL: hits.append(("P1", nm, zn))
p("  Lichtpunkt t = 1 verlangt cosh 2eps -> unendlich; P-Zaehlung gibt endliches r.")
p("\nP3 Zahl direkt als lambda bzw. t")
for nm, v in [("gamma_P", gP), ("gamma_P/gamma_M", gP/gM), ("gamma_P/gamma_T", gP/gT), ("gamma_M/gamma_P", gM/gP), ("gamma_T/gamma_P", gT/gP)]:
    for zn, (k, tv) in Z.items():
        for rd, val in [("als t", v), ("als lambda", v)]:
            if (k == "t") != (rd == "als t"): continue
            d = abs(val - tv)
            if d < TOL: hits.append(("P3", nm, zn))
    p(f"  {nm:16s} = {mp.nstr(v,12)}  naechstes Ziel-Abstand (t=1, 1/4, 1/2): {mp.nstr(min(abs(v-1),abs(v-0.25),abs(v-0.5)),6)}")
p("\nP2 HC als Strafe: Annahme je Spin a_X(j), verworfener Anteil 1 - a_X")
for j in [mp.mpf(1)/2, 1, mp.mpf(3)/2, 2, mp.mpf(5)/2]:
    n = int(2*j+1); aP = 1; aM = mp.mpf(2)/n; aT = 1 if j == mp.mpf(1)/2 else 0
    p(f"  j = {mp.nstr(j,2)}: 1-a_P = {1-aP}, 1-a_M = {mp.nstr(1-aM,6)}, 1-a_T = {1-aT}")
# Strafe mit Projektor P_P = 1 auf R^32: Hesse-Anteil 4 lambda (1 - P_P) = 0 fuer jedes lambda
Pp = np.eye(32); H = 4*0.5*(np.eye(32) - Pp)
p("  P_P = Eins: Norm der Strafform bei lambda = 1/2:", float(np.linalg.norm(H)), "(verschwindet fuer jedes lambda; kein Paarteil, kein Jordan-Block)")
b2 = float(np.linalg.norm(H)) > 0
p("\nb (Treffer P1/P3):", hits if hits else "keine"); p("b2 (P2 Strafe != 0 bei lambda = 1/2):", b2)
