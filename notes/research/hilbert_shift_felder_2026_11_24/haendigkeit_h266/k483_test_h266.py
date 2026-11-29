"""k483 (Test H266): Haendigkeitsregel. L(e8), R(e8) auf Kern und Kopien-Richtungen; Vorzeichenkette; Konsistenz der Matrix-Konvention.
Vorab: Vorab_H266_Haendigkeit.md (Commit 4dfe13f). Sedenionen per Cayley-Dickson (eigenstaendig).
Aufruf aus diesem Ordner: python3 k483_test_h266.py > k483_out.txt
"""
import numpy as np
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
def u(th, q): return np.concatenate([np.cos(th) * q, np.sin(th) * q])
def cross(p, q): r = mul(p, q); r[0] = 0; return r
E = np.eye(16); E8 = E[8]; ONE = E[0]
L = lambda x: mul(E8, x); R = lambda x: mul(x, E8)
rng = np.random.default_rng(483)
def rim():
    q = rng.normal(size=8); q[0] = 0; return q
print("=" * 100); print("H266 (k483)  Haendigkeitsregel: L(e8) und R(e8) auf Kern und Kopien-Richtungen"); print("=" * 100)
print("\nT1 (blind)")
print(f"  Kern: L(e8) 1 = {np.round(L(ONE), 12)[[0, 8]]}, R(e8) 1 = {np.round(R(ONE), 12)[[0, 8]]};  L(e8) e8 = {np.round(L(E8), 12)[[0, 8]]}, R(e8) e8 = {np.round(R(E8), 12)[[0, 8]]}  (Komponenten e0, e8)")
kern_eq = np.allclose(L(ONE), R(ONE)) and np.allclose(L(E8), R(E8))
res = {"L=-R": 0, "L->u(th+90)(+p)": 0, "L->u(th-90)(+p)": 0, "L->u(th+90)(-p)": 0}
for _ in range(300):
    th = rng.uniform(0, 2 * np.pi); p = rim(); x = u(th, p)
    res["L=-R"] = max(res["L=-R"], np.abs(L(x) + R(x)).max())
    res["L->u(th+90)(+p)"] = max(res["L->u(th+90)(+p)"], np.abs(L(x) - u(th + np.pi / 2, p)).max())
    res["L->u(th-90)(+p)"] = max(res["L->u(th-90)(+p)"], np.abs(L(x) - u(th - np.pi / 2, p)).max())
    res["L->u(th+90)(-p)"] = max(res["L->u(th+90)(-p)"], np.abs(L(x) - u(th + np.pi / 2, -p)).max())
print(f"  Kern: L(e8) = R(e8): {kern_eq}")
for k, v in res.items(): print(f"  Richtungen u_th(p): max Rest {k}: {v:.1e}")
dirs_opp = res["L=-R"] < 1e-12
Lrot = "+90" if res["L->u(th+90)(+p)"] < 1e-12 else ("-90" if res["L->u(th-90)(+p)"] < 1e-12 else "?")
print(f"  => auf den Richtungen L(e8) = -R(e8): {dirs_opp}; L(e8) dreht u_th um {Lrot} Grad im Kopien-Kreis, R(e8) in die Gegenrichtung")
print("\nT2: Vorzeichenkette")
print("  Gleiche Hand (Flavor-i als L(e8), wie die Masse nach H265 T4): P <-> sum Delta o_c L(e8) u_c, per Konstruktion s = +1 der Matrix-Konvention (Fenster, H263).")
sR = -1 if dirs_opp else (+1 if np.allclose(L(u(0.3, rim())), R(u(0.3, rim()))) else 0)
print(f"  Haendigkeitsregel (Flavor-i als R(e8) auf den Richtungen): R = -L dort, also s = {sR:+d} -> {'verworfener Zweig (+148,87 Grad, th13 -22s)' if sR < 0 else 'Fenster'}")
print("\nT3 (blind): Matrix-Konvention E_ab E_bc = E_ac ueber das Woerterbuch (Kante (a,b) <-> Kopie c = dritte)")
# Kanten (0,1)<->Kopie 2, (1,2)<->Kopie 0, (0,2)<->Kopie 1 (H263/H264); E_01 E_12 = +E_02, E_12 E_01 = 0 als Matrizen
TH = [0, 2 * np.pi / 3, 4 * np.pi / 3]
p, q = rim(), rim()
a01 = u(TH[2], p); a12 = u(TH[0], q)
fw = mul(a01, a12); bw = mul(a12, a01)
c_fw = fw @ u(TH[1], cross(p, q)) / np.linalg.norm(u(TH[1], cross(p, q))) ** 2
c_bw = bw @ u(TH[1], cross(p, q)) / np.linalg.norm(u(TH[1], cross(p, q))) ** 2
print(f"  (Kante 01)(Kante 12): Anteil auf Kopie 1 (= Kante 02) = {c_fw:+.6f} * u_1(p x q);  umgekehrt (Kante 12)(Kante 01): {c_bw:+.6f} * u_1(p x q)")
print("  Matrizen: E_01 E_12 = +E_02, E_12 E_01 = 0. Die Kopien geben beide Reihenfolgen mit Gewicht 1 und entgegengesetztem Vorzeichen (p x q = -q x p);")
print("  das Vorzeichen relativ zu E_02 haengt an der Wahl des Vektors von Kante 02 (p x q oder q x p). T3 entscheidet die Konvention also nicht.")
T3_supports = False
verdict = ("trägt" if (sR > 0 and T3_supports) else ("widerlegt" if (sR < 0 and T3_supports) else "trägt teilweise"))
print(f"\nUrteil nach Vorab: {verdict}  (T1: Kern L=R {kern_eq}, Richtungen L=-R {dirs_opp}; T2: Haendigkeitsregel s = {sR:+d}; T3 stuetzt Konvention: {T3_supports})")
print("Ende k483.")
