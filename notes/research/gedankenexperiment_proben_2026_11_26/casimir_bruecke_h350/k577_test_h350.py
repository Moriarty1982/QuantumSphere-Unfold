"""k577 (Test H350): Casimir-Bruecke an der Naht; Planck-Spalt (H304) und Masse aus M (H301) zugleich.
Vorab: Vorab_H350_Casimir_Bruecke.md (Commit 0b1d454).
Aufruf: python k577_test_h350.py > k577_out.txt"""
import numpy as np
import sympy as sp

B = 0.5494056
gL = (1 + B**2) / (1 - B**2)
print("== K-1: Ist J (w -> -1/w) eine Isometrie der Sphaere? ==")
Jm = sp.Matrix([[0, -1], [1, 0]])
print(f"  J als Matrix: unitaer {sp.simplify(Jm * Jm.H) == sp.eye(2)}, det {Jm.det()} -> in SU(2), also Drehung der Sphaere")
rng = np.random.default_rng(350)
def xyz(w):
    th = 2 * np.arctan(np.abs(w)); ph = np.angle(w)
    return np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
dev = 0.0
for _ in range(2000):
    w1, w2 = rng.normal(size=2) + 1j * rng.normal(size=2)
    d0 = np.linalg.norm(xyz(w1) - xyz(w2)); d1 = np.linalg.norm(xyz(-1 / w1) - xyz(-1 / w2))
    dev = max(dev, abs(d1 - d0))
print(f"  2000 Zufallspaare: groesste Abstandsaenderung = {dev:.2e}  -> Isometrie; Spalt von beiden Seiten gleich lang")
print(f"  H304: L1 l_T/l_M = sqrt(gamma_L) = {np.sqrt(gL):.6f}; L2 l_T/l_M = 1/sqrt(gamma_L) = {1/np.sqrt(gL):.6f}")
eta = 0.25 * np.log(gL)
print(f"  noetiger Zusatzschub, damit beide Seiten je eine Planck-Laenge sehen: e^(2 eta) = sqrt(gamma_L) -> eta = 1/4 ln gamma_L = {eta:.6f}"
      f" = 1/2 artanh(beta^2) = {0.5*np.arctanh(B**2):.6f}; J enthaelt keinen Schub")

print("\n== K-2: Austauschstaerke g^2 = exp(-2 m eps) mit omega = 1/l (Planck), eps = l ==")
m0 = np.sqrt(2 - gL); eta_s = np.arctanh(B); mg = 2 * np.cosh(eta_s)
masses = {"m0 = sqrt(2 - gamma_L) omega": m0, "m_gap = 2 omega cosh(artanh beta)": mg}
cas, r50 = 3.4e-5, 8.6e-27
alle_drueber = True
for mn, mv in masses.items():
    for les, ratio in (("L1", np.sqrt(gL)), ("L2", 1 / np.sqrt(gL))):
        for seite, fac in (("M-Seite (eps = l_M)", 1.0), ("T-Seite (eps = l_T)", ratio)):
            g2 = np.exp(-2 * mv * fac)  # omega = 1/l_M; eps in Einheiten l_M
            alle_drueber &= g2 > cas
            print(f"  {mn:34s} {les} {seite:22s}: g^2 = {g2:.4e}  ({'ueber' if g2 > cas else 'unter'} Cassini 3,4e-5)")
print(f"  alle acht Faelle ueber der Cassini-Schranke: {alle_drueber}")
need = {}
for mn, mv in masses.items():
    for sn, s in (("Cassini", cas), ("r50", r50)):
        x = np.log(1 / s) / (2 * mv)
        need[(mn, sn)] = x
        print(f"  noetiges omega*eps fuer {sn:7s} mit {mn:34s}: {x:.4f}")

print("\n== K-3 (blind): Vergleich der noetigen omega*eps mit fester Liste ==")
MPl = 1.220890e19
liste = {"ln(M_Pl/v)": np.log(MPl / 246.21965), "ln(M_Pl/m_e)": np.log(MPl / 0.51099895e-3), "ln(M_Pl/m_W)": np.log(MPl / 80.3692),
         "1/2 ln(l_Lambda/l_P) (Lambda^(-1/2) = 1,0e26 m / 1,616e-35 m)": 0.5 * np.log(1.0e26 / 1.616e-35),
         "2 pi": 2 * np.pi, "4 pi": 4 * np.pi, "gamma_L": gL, "1/beta_sym": 1 / B}
treffer = []
for key, x in need.items():
    for ln, lv in liste.items():
        if abs(x / lv - 1) < 0.01:
            treffer.append((key, ln, x, lv))
for k, v in liste.items():
    print(f"  {k:62s} = {v:.4f}")
print(f"  Treffer (< 1 %): {treffer if treffer else 'keine'}")
lo, hi = min(need.values()), max(need.values())
p1 = 0.02 / np.log(max(liste.values()) / min(liste.values()))
print(f"  Look-elsewhere grob: 4 Schwellen x 8 Listenwerte, Fenster +-1 % in ln, Listenwerte ueber ln-Spanne {np.log(max(liste.values())/min(liste.values())):.2f} verteilt"
      f" -> erwartete Zufallstreffer ~ {32*p1:.2f}")
print("  Hinweis: r50 ist eine obere Schranke, keine Messung; ein Treffer heisst nur 'bei omega*eps = Listenwert laege der Term genau an der Schranke'.")
