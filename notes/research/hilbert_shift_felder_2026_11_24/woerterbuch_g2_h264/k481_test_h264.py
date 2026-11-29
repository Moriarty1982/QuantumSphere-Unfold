"""k481 (Erkundung H264, nicht blind): Kommutator zweier G2-Kopien landet in der dritten (Kante -> gegenueberliegende Kopie); Orientierung L/R.
Vorab: Vorab_H264_Woerterbuch_G2.md (Commit 879fff5). Sedenionen per Cayley-Dickson (eigenstaendig, wie k457/k464).
Aufruf aus diesem Ordner: python3 k481_test_h264.py > k481_out.txt
"""
import numpy as np
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
def u(th, q): return np.concatenate([np.cos(th) * q, np.sin(th) * q])   # q: imaginaere Oktonion (8, q[0] = 0)
def cross(p, q): r = mul(p, q); r[0] = 0; return r
E8 = np.zeros(16); E8[8] = 1
rng = np.random.default_rng(481)
def rim():
    q = rng.normal(size=8); q[0] = 0; return q
TH = [0, 2 * np.pi / 3, 4 * np.pi / 3]
print("=" * 100); print("H264 (k481)  Erkundung: Kommutator der G2-Kopien, Woerterbuch Kante -> Kopie, Orientierung"); print("=" * 100)
print("\nE1: [u_a(p), u_b(q)] = 2 u_c(p x q) - 2 (p.q) sin(th_b - th_a) e8, c = die dritte Kopie")
worst = 0
for a in range(3):
    for b in range(3):
        if a == b: continue
        c = 3 - a - b
        for _ in range(200):
            p, q = rim(), rim()
            com = mul(u(TH[a], p), u(TH[b], q)) - mul(u(TH[b], q), u(TH[a], p))
            pred = 2 * u(TH[c], cross(p, q)) - 2 * (p @ q) * np.sin(TH[b] - TH[a]) * E8
            worst = max(worst, np.abs(com - pred).max())
print(f"  max Rest ueber alle 6 geordneten Paare x 200 Stichproben: {worst:.1e}")
print("  Kontrolle: c = -(a+b) mod 3 ist fuer a != b immer die dritte Kopie:", all((-(a + b)) % 3 == 3 - a - b for a in range(3) for b in range(3) if a != b))
print("\nE2: Woerterbuch Kante {a,b} (Orte) -> Kopie, zwei Zuordnungen Generation -> Kopie")
for nm, gmap in (("Kopie k = Generation k (Winkel 2 pi k/3)", lambda k: k), ("Halbwinkel H247 (Winkel 4 pi k/3, Kopie -k)", lambda k: (-k) % 3)):
    inv = {gmap(k): k for k in range(3)}
    out = []
    for (a, b) in ((0, 1), (1, 2), (0, 2)):
        c_copy = 3 - gmap(a) - gmap(b); site = inv[c_copy]
        out.append(f"Kante ({a},{b}) -> Kopie von Ort {site}" + (" (gegenueber)" if site == 3 - a - b else " (NICHT gegenueber)"))
    print(f"  {nm}: " + ";  ".join(out))
print("\nE3: Vorzeichen der Kopien-Stroeme (Ordnung a < b, 'kleinerer Index links') und unter L <-> R; e8-Kernteil")
for nm, gmap in (("Kopie k = Generation k", lambda k: k), ("Halbwinkel", lambda k: (-k) % 3)):
    for order in ("links (u_a u_b)", "rechts (u_b u_a)"):
        sg_copy, sg_kern = [], []
        for (a, b) in ((0, 1), (1, 2), (0, 2)):
            ta, tb = TH[gmap(a)], TH[gmap(b)]
            if order.startswith("rechts"): ta, tb = tb, ta
            p, q = rim(), rim(); c = 3 - gmap(a) - gmap(b)
            P_, Q_ = (p, q) if order.startswith("links") else (q, p)
            com = mul(u(ta, P_), u(tb, Q_)) - mul(u(tb, Q_), u(ta, P_))
            uc = u(TH[c], cross(p, q)); sg_copy.append(int(np.sign(com @ uc)))
            sg_kern.append(int(np.sign(np.sin(tb - ta))))
        print(f"  {nm:22}, {order:17}: Kopien-Anteil Vorzeichen (01,12,02) = {tuple(sg_copy)};  Vorzeichen sin(th_b - th_a) im e8-Teil = {tuple(sg_kern)}")
print("\n  Lesart: Der Kopien-Anteil ist fuer a<b gleichfoermig (+,+,+) = umlauffreie Klasse aus H263 (Z01); L <-> R kehrt alle drei um (Vorzeichenbit).")
print("  Welche Multiplikationsrichtung zur Flavor-Konvention j_ab = i(E_ab - E_ba) gehoert, legt die Rechnung nicht fest.")
print("Ende k481.")
