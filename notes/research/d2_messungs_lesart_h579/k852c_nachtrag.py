"""H579 (k852c): Nachtrag, nachtraeglich und ohne Vorab-Notiz (Erkundung). Kern als Dublett (e0, e8), J_B = sigma_x.
Frage: Braucht Z2 den reinen Eigenzustand (D2), oder genuegt b_S = 0 (gleiche Gewichte)?  Aufruf: python3 k852c_nachtrag.py > k852c_out.txt"""
import numpy as np
rng = np.random.default_rng(8523); nrm = np.linalg.norm
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1]).astype(complex); I2 = np.eye(2)
def Phi(r): C = (I2 + sx) / 2; A = (I2 - sx) / 2; return C @ r @ C + A @ r @ A
def bl(r): return np.real([np.trace(r @ sz), np.trace(r @ sx), np.trace(r @ sy)])  # (b_S, b_C, b_3)
print("N1 Koide-K eines zirkulanten Kerns a*1 + b e^{i d} S + konj.: sqrt m_k = a + 2 b cos(d + 2 pi k/3); K = (a^2 + 2 b^2)/(3 a^2), unabhaengig von d")
m = 0
for _ in range(2000):
    a, b, d = rng.random() + 0.1, rng.random(), rng.random() * 2 * np.pi; s = a + 2 * b * np.cos(d + 2 * np.pi * np.arange(3) / 3)
    m = max(m, abs(np.sum(s ** 2) / np.sum(s) ** 2 - (a * a + 2 * b * b) / (3 * a * a)))
print("   2000 Stichproben, max Rest %.1e. Mit Gewichten w0 = a^2/(a^2 + 2 b^2), w8 = 1 - w0: K = 1/(3 w0); K = 2/3 <=> w0 = w8 <=> b_S = 0" % m)
print("N2 Ausgang des nicht selektiven Schritts fuer beliebige Eingaenge (reell rein, komplex rein, gemischt), je 1000:")
for nm in ("reell rein", "komplex rein", "gemischt"):
    r1 = r2 = 0
    for _ in range(1000):
        if nm == "reell rein": v = rng.normal(size=2).astype(complex); r = np.outer(v, v.conj()) / (v.conj() @ v)
        elif nm == "komplex rein": v = rng.normal(size=2) + 1j * rng.normal(size=2); r = np.outer(v, v.conj()) / (v.conj() @ v)
        else: M = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); r = M @ M.conj().T; r /= np.trace(r)
        b = bl(Phi(r)); r1 = max(r1, abs(b[0]), abs(b[2])); r2 = max(r2, abs(1 / (3 * np.real(Phi(r)[0, 0])) - 2 / 3))
    print("   %-13s max(|b_S|, |b_3|) nach dem Schritt = %.1e; max|K(Gewichte) - 2/3| = %.1e" % (nm, r1, r2))
print("N3 Frames auf der Kugel (r70.1): b_S = 0 fuer alle; Kern-Zustand (1, e^{i chi})/sqrt2 mit cos chi = b_C")
bs = 0.5494056; eps = np.arctanh(bs); gL = np.cosh(2 * eps)
for nm, bc in (("R", 1.0), ("M", 1 / gL), ("P", 0.0), ("T", -1 / gL)):
    chi = np.arccos(bc); v = np.array([1, np.exp(1j * chi)]) / np.sqrt(2); r = np.outer(v, v.conj()); b = bl(r); o = bl(Phi(r))
    print("   %s: chi = %8.4f Grad, (b_S, b_C, b_3) = (%.4f, %.4f, %.4f), Gewichte (%.4f, %.4f), K = %.6f; nach dem Schritt (%.4f, %.4f, %.4f), Stoerung^2 = %.6f" % (
        nm, np.degrees(chi), b[0], b[1], b[2], np.real(r[0, 0]), np.real(r[1, 1]), 1 / (3 * np.real(r[0, 0])), o[0], o[1], o[2], nrm(r - Phi(r)) ** 2))
print("   P: (1, +-i)/sqrt2 = 1 +- i e8 (Nullzustaende, Eigenzustaende von G auf dem Kern, H489); R: 45-Strahl; chi(M) = 2 alpha = %.4f Grad (r70.3: 57,57)" % np.degrees(2 * np.arctan(bs)))
print("N4 Gegenlesart (Frames auf der Achse b_S, H296/H297): reeller reiner Kern-Zustand mit b_S = 1/gamma_L: Gewichte (%.4f, %.4f), K = %.6f bzw. %.6f" % (
    (1 + 1 / gL) / 2, (1 - 1 / gL) / 2, 1 / (3 * (1 + 1 / gL) / 2), 1 / (3 * (1 - 1 / gL) / 2)))
print("   Vergleich Hoehe b_C = 1/gamma_L als reeller reiner Zustand (k852 Teil b): K = 0,361525 bzw. 4,274614; gemessen K = 2/3 (0,43 sigma).")
print("N5 Gemischte Fixpunkte p P45 + (1-p) P-45: beide Zweige haben K = 2/3; p = 1/2 ist der halbe Kern-Projektor (in H570 der leere Fall).")
