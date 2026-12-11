"""k838 (Erkundung, 11.12.2026, ohne Vorab-Notiz): m_beta und m_betabeta des Registers (H227) mit den Mischungswinkeln
des vollen Modells statt der gemessenen Winkel (sin^2 theta12 = 0,307, sin^2 theta13 = 0,0220).
Frage: Sind die gemessenen Winkel als Eingabe dieser zwei Zeilen noetig?
Benutzt k525_modell.py (Registerformeln, Stand v5.7.0; Zeilen bis v5.13.0 unveraendert). Keine neuen Annahmen ausser den genannten Lesarten.
Aufruf: python k838_mbeta_eigene_winkel.py > k838_out.txt"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as m

p = dict(m.P0)
h = m.h227(p)
print("A  Register-Rechnung (gemessene Winkel 0,307 / 0,0220):")
print(f"   m_beta = {h['mbeta']:.4f} meV; m_bb min/max = {h['mbb_min']:.4f} / {h['mbb_max']:.4f} meV; Vorzeichen-Lesart = {h['mbb_sign']:.4f} meV")

# volles Modell: U = Ue^dagger Un wie in m.mixing/m.full_model
x = p["phi"]
kap = p["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
a = math.radians(-p["a0"]) - x / 2
P = kap * (math.cos(a) * m.E1 + math.sin(a) * m.E2)
_, Ue = m.solve_charged(P, (p["me"], p["mmu"], p["mtau"]), m.START_D)
Nh = m.Nhat(math.pi / 6 - x, 1, p["K"])
wN, Un = m.eig_sorted(Nh)
U = Ue.conj().T @ Un
ang = m.angles(U)
print("B  Winkel des vollen Modells:", {k: (round(float(v), 6) if not isinstance(v, str) else v) for k, v in ang.items()})
print("   Unitaritaet ||U^dagger U - 1|| =", f"{np.linalg.norm(U.conj().T @ U - np.eye(3)):.1e}", "; N-hat reell-symmetrisch:", bool(np.allclose(Nh, Nh.T.conj()) and np.allclose(np.imag(Nh), 0)))

r = sorted(m.brannen(math.pi / 6 - x, p["K"]), key=lambda v: v * v)
q = np.array([v * v for v in r]); M = math.sqrt(p["dm31"] / (q[2] ** 2 - q[0] ** 2)); mass = M * q * 1e3
u2 = np.abs(U[0, :]) ** 2
# Zuordnung der Spalten von U zu den Massen: eig_sorted-Reihenfolge pruefen
print("   Eigenwerte von N-hat (Reihenfolge eig_sorted):", np.round(np.real(wN), 6), "; Brannen-Wurzeln nach |r|:", np.round(r, 6))
order = np.argsort(np.abs(np.real(wN)))
u2 = u2[order]; Ue_row = U[0, order]; signs = np.sign(np.real(wN))[order]
print("   |U_ei|^2 (nach Masse geordnet):", np.round(u2, 6), " Summe", round(float(u2.sum()), 12))
mb = math.sqrt((u2 * mass ** 2).sum())
t = u2 * mass
print("C  mit den Betraegen |U_ei|^2 des vollen Modells (keine gemessenen Winkel):")
print(f"   m_beta = {mb:.4f} meV (Register 8,87 +- 0,04); Differenz {mb - h['mbeta']:+.4f} meV")
print(f"   m_bb min/max (Majorana-Phasen frei) = {max(0.0, 2 * t.max() - t.sum()):.4f} / {t.sum():.4f} meV (Register 1,29 ... 4,00)")
print("D  mit der vollen Matrix U (Phasen aus dem Modell), zwei Lesarten der Neutrino-Massenmatrix:")
mbb_pos = abs((Ue_row ** 2 * mass).sum())
mbb_sig = abs((Ue_row ** 2 * mass * signs).sum())
print(f"   D1 Massenmatrix ~ N-hat^2 (alle Massen positiv):        m_bb = |sum U_ei^2 m_i|        = {mbb_pos:.4f} meV")
print(f"   D2 Massenmatrix ~ N-hat mit Vorzeichen der Wurzeln:     m_bb = |sum U_ei^2 s_i m_i|    = {mbb_sig:.4f} meV   (Vorzeichen s = {signs})")
print(f"   Vergleich: Vorzeichen-Lesart des Registers (reelle Betraege) = {h['mbb_sign']:.4f} meV")
print("   Hinweis: U_e trägt Phasen der geladenen Seite; unphysikalische Zeilenphase von U_e faellt in |.| heraus, Spaltenphasen von U_n sind durch N-hat reell festgelegt (Vorzeichen +-1 je Spalte faellt in U_ei^2 heraus).")
