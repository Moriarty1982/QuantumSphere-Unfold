#!/usr/bin/env python3
"""k586 / H358: Schiefer erster Stoss bei sonst fairer Kette? Teile A-D wie in der Vorab-Notiz.
Aufruf: python3 k586_test_h358.py > k586_out.txt
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
KMAX = 400
print("k586 / H358: schiefer erster Stoss bei sonst fairer Kette")
print("=" * 70)

def ck(kk):
    return mp.sqrt(mp.mpf(kk) * (kk + 2) / 3)

def summe(g):
    return mp.fsum(2 * mp.power(2, -g * ck(kk)) for kk in range(1, 3000))

gL = mp.findroot(lambda g: summe(g) - 1, mp.mpf('1.86'))
beta = mp.sqrt((gL - 1) / (gL + 1))
p = [2 * mp.power(2, -gL * ck(kk)) for kk in range(1, KMAX + 1)]
p1 = p[0]
print("gamma_L = %s, beta_sym = %s, p_1 = 2^(1-gamma_L) = %s" % (mp.nstr(gL, 13), mp.nstr(beta, 13), mp.nstr(p1, 13)))

print("\nNicht blind (vorab bekannt): Abstaende des ersten Terms")
mitte, sig = (mp.mpf('0.549252') + mp.mpf('0.549606')) / 2, (mp.mpf('0.549606') - mp.mpf('0.549252')) / 2
h = mp.log(3) / 2
for name, v in (("p_1", p1), ("beta_sym", beta), ("(1/2) ln 3", h)):
    print("   %-11s %s   Lage im m_W-Fenster (linear in beta, H271): %s sigma" % (name, mp.nstr(v, 10), mp.nstr((v - mitte) / sig, 3)))
print("   p_1 - beta_sym = %s (relativ %s);  p_1 - (1/2) ln 3 = %s" % (mp.nstr(p1 - beta, 6), mp.nstr((p1 - beta) / beta, 4), mp.nstr(p1 - h, 6)))

print("\nTeil A (nicht blind, exakt)")
k = sp.symbols('k', positive=True)
d = sp.factor(k * (k + 2) / 3 - (k + 1)**2 / 4)
print("c_k^2 - a_k^2 =", d, "  -> 0 bei k = 1, > 0 fuer k >= 2")
print("Werte k = 1..5:", [str(d.subs(k, i)) for i in range(1, 6)])
g2 = mp.mpf(2)
schw_glatt = mp.fsum(2 * mp.power(2, -g2 * mp.mpf(kk + 1) / 2) for kk in range(2, 3000))
schw_cas = mp.fsum(2 * mp.power(2, -g2 * ck(kk)) for kk in range(2, 3000))
print("Bei gamma = 2: erster Term 1/2 in beiden Fassungen; Schwanz glatt = %s, Schwanz Casimir = %s" % (mp.nstr(schw_glatt, 10), mp.nstr(schw_cas, 10)))
print("Summe Casimir bei gamma = 2: %s < 1  -> gamma muss sinken; gamma_L = %s < 2, p_1 = %s > 1/2" % (mp.nstr(mp.mpf(1) / 2 + schw_cas, 10), mp.nstr(gL, 10), mp.nstr(p1, 10)))
print("Nur Spin 1/2 gezaehlt (Schwanz gestrichen): 2^(1-gamma) = 1 -> gamma = 1; nur k = 1 und Schwanz glatt: gamma = 2.")

print("\nTeil B (blind): Modell 'erster Schritt p_1, Rest fair'")
def tv(q):
    return mp.fsum(abs(a - b) for a, b in zip(p, q)) / 2
q = [p1] + [(1 - p1) * mp.power(2, -(kk - 1)) for kk in range(2, KMAX + 1)]
t = tv(q)
print("q_2..q_5:", [mp.nstr(v, 8) for v in q[1:5]], "  p_2..p_5:", [mp.nstr(v, 8) for v in p[1:5]])
print("Totalvariation = %s;  Schwelle 1e-3 -> %s" % (mp.nstr(t, 6), "ERFUELLT" if t <= mp.mpf('1e-3') else "NICHT erfuellt"))
def tvr(r):
    return tv([p1] + [(1 - p1) * (1 - r) * r**(kk - 2) for kk in range(2, KMAX + 1)])
best = min(((tvr(mp.mpf(i) / 10000), mp.mpf(i) / 10000) for i in range(4000, 5200)), key=lambda z: z[0])
print("Massstab (zaehlt nicht): freies Verhaeltnis r = %s, TV = %s" % (mp.nstr(best[1], 5), mp.nstr(best[0], 6)))

print("\nTeil C (blind): Katalog des Bestands fuer einen schiefen ersten Schritt, Ziel p_1")
ms = [("beta", beta), ("2b/(1+b^2)", 2 * beta / (1 + beta**2)), ("1/gamma_L", 1 / gL)]
zs = [("beta", beta), ("1/gamma_L", 1 / gL), ("1", mp.mpf(1))]
kat = [("(1 + %s * %s)/2" % (mn, zn), (1 + mv * zv) / 2) for mn, mv in ms for zn, zv in zs]
kat += [("beta_sym (nicht blind)", beta), ("1/gamma_L", 1 / gL), ("2 beta^2", 2 * beta**2), ("1 - beta^2", 1 - beta**2)]
kat = sorted(((abs(v - p1) / p1, n, v) for n, v in kat), key=lambda z: z[0])
for rel, n, v in kat:
    print("   %-28s %s   relativ %s" % (n, mp.nstr(v, 10), mp.nstr(rel, 4)))
ident = [n for rel, n, v in kat if rel <= mp.mpf('1e-6')]
nah = [n for rel, n, v in kat if rel <= mp.mpf('4.5e-4') and not n.startswith("beta_sym")]
print("Identitaetskandidaten (relativ <= 1e-6):", ident if ident else "keine")
print("Eintraege im Abstand <= 4,5e-4 ohne beta_sym: %d von %d" % (len(nah), len(kat) - 1))

print("\nTeil D (blind): beide Bedingungen zugleich")
gs = mp.findroot(lambda g: mp.power(2, 1 - g) - mp.sqrt((g - 1) / (g + 1)), mp.mpf('1.864'))
S = summe(gs)
print("selbstkonsistent g = %s, Wert 2^(1-g) = beta(g) = %s" % (mp.nstr(gs, 10), mp.nstr(mp.power(2, 1 - gs), 10)))
print("Summe der Casimir-Regel dort = %s, Abweichung von 1: %s;  Schwelle 1e-6 -> %s" % (mp.nstr(S, 10), mp.nstr(S - 1, 4), "vertraeglich" if abs(S - 1) <= mp.mpf('1e-6') else "NICHT vertraeglich"))
print("gamma_L - g = %s" % mp.nstr(gL - gs, 6))

# ---------------- Teil E (Rueckwaertsbestimmung, Vorab-Nachtrag) ----------------
print("\nTeil E (Rueckwaertsbestimmung / Anpassung; Vorab_H358_Nachtrag_Seed.md)")
def bg(g):
    return mp.sqrt((g - 1) / (g + 1))
def schwanz(g):
    return mp.fsum(2 * mp.power(2, -g * ck(kk)) for kk in range(2, 3000))
ziel = mp.atanh(1 / mp.sqrt(3))
def kontrolle(q, c1=mp.mpf(1)):
    cm = q[0] * c1 + mp.fsum(q[i] * ck(i + 1) for i in range(1, len(q)))
    return 1 / cm, (1 / cm - ziel) / ziel
cm0 = mp.fsum(p[i] * ck(i + 1) for i in range(len(p)))
print("Ausgang (Register): 1/<c> = %s gegen artanh(1/sqrt3) = %s, relativ %s" % (mp.nstr(1 / cm0, 10), mp.nstr(ziel, 10), mp.nstr((1 / cm0 - ziel) / ziel, 4)))
# V1
w1 = beta * mp.power(2, gL)
print("V1: w_1 = %s (w_1 - 2 = %s); Summe = %s (Defekt %s)" % (mp.nstr(w1, 10), mp.nstr(w1 - 2, 6), mp.nstr(beta + schwanz(gL), 10), mp.nstr(beta + schwanz(gL) - 1, 6)))
# V2 / V3
g2v = mp.findroot(lambda g: bg(g) + schwanz(g) - 1, gL)
b2 = bg(g2v)
w2 = b2 * mp.power(2, g2v)
c1s = (1 - mp.log(b2, 2)) / g2v
q2 = [b2] + [2 * mp.power(2, -g2v * ck(kk)) for kk in range(2, KMAX + 1)]
print("V2: gamma = %s (gamma - gamma_L = %s), beta = %s, w_1 = %s (w_1 - 2 = %s)" % (mp.nstr(g2v, 12), mp.nstr(g2v - gL, 6), mp.nstr(b2, 12), mp.nstr(w2, 10), mp.nstr(w2 - 2, 6)))
print("    Lage beta im m_W-Fenster: %s sigma; 1-sigma-Fenster: %s" % (mp.nstr((b2 - mitte) / sig, 3), "ja" if mp.mpf('0.549252') <= b2 <= mp.mpf('0.549606') else "nein"))
k2 = kontrolle(q2)
print("    K-b: 1/<c> = %s, relativ %s" % (mp.nstr(k2[0], 10), mp.nstr(k2[1], 4)))
print("V3: gleiche gamma, beta; c_1' = %s (1 - c_1' = %s)" % (mp.nstr(c1s, 12), mp.nstr(1 - c1s, 6)))
k3 = kontrolle(q2, c1s)
print("    K-b: 1/<c> = %s, relativ %s" % (mp.nstr(k3[0], 10), mp.nstr(k3[1], 4)))
# V4
b4 = mp.power(2, 1 - gs)
q4 = [b4] + [(1 - b4) * mp.power(2, -(kk - 1)) for kk in range(2, KMAX + 1)]
k4 = kontrolle(q4)
print("V4 (nicht blind): gamma = %s, beta = %s (Lage %s sigma); beta - (1/2) ln 3 = %s" % (mp.nstr(gs, 10), mp.nstr(b4, 10), mp.nstr((b4 - mitte) / sig, 3), mp.nstr(b4 - h, 4)))
print("    K-b: 1/<c> = %s, relativ %s" % (mp.nstr(k4[0], 10), mp.nstr(k4[1], 4)))
# V5
m1 = 2 * beta - 1
e1 = mp.atanh(m1) / 2
print("V5: m_1 = %s, eps_1 = %s" % (mp.nstr(m1, 10), mp.nstr(e1, 10)))
print("K-b getroffen (|relativ| <= 5e-5):", {"V2": abs(k2[1]) <= mp.mpf('5e-5'), "V3": abs(k3[1]) <= mp.mpf('5e-5'), "V4": abs(k4[1]) <= mp.mpf('5e-5')})
# K-a
basis = [("beta^2", beta**2), ("1/gamma_L", 1 / gL), ("gamma_T", mp.log(2) / (mp.pi * mp.sqrt(3))), ("(1/2)ln3", h),
         ("1/sqrt3", 1 / mp.sqrt(3)), ("1/2", mp.mpf(1) / 2), ("1-beta", 1 - beta), ("2-gamma_L", 2 - gL)]
katalog = basis + [(n + "^2", v**2) for n, v in basis]
par = [("V1 w_1-2", w1 - 2), ("V2 w_1-2", w2 - 2), ("V3 1-c_1'", 1 - c1s), ("V2 gamma-gamma_L", g2v - gL), ("V5 m_1", m1), ("V5 eps_1", e1)]
print("K-a: naechster Katalogeintrag je Parameter (Treffer bei relativ <= 1e-3)")
for pn, pv in par:
    rel, kn, kv = min((abs(pv - kv) / abs(kv), kn, kv) for kn, kv in katalog)
    print("   %-18s %s   naechster: %-12s %s   relativ %s   %s" % (pn, mp.nstr(pv, 8), kn, mp.nstr(kv, 8), mp.nstr(rel, 4), "TREFFER" if rel <= mp.mpf('1e-3') else "-"))
