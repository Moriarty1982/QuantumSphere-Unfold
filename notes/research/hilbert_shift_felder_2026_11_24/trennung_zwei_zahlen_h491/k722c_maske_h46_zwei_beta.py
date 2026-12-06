"""k722c (H491, Nachrechnung, kein Test): Maskenrechnung H45/H46 (Zeilen H42/H46 des Registers) bei beta_R und beta_A.

Fuehrt den unveraenderten Code von notes/research/v4_10_0_r63_r64/llm/k105_h46_exakt.py aus und ersetzt darin nur die Zeile mit den
Kandidaten fuer eps durch artanh(beta_R = 0.5494056410) und artanh(beta_A = 1/2 ln 3 = artanh(1/2) -> beta_A = 0.5493061443).
Wie k358b_maske_h46.py (gleiche Technik).  Aufruf: python3 k722c_maske_h46_zwei_beta.py > k722c_out.txt
Kein Urteil; die Zeilen H42/H46 des Registers geben das Fenster sin^2 theta_23 in [0.49, 0.50] (H46) bzw. <= 0.54 (H42).
"""
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[4]
src = (REPO / "notes/research/v4_10_0_r63_r64/llm/k105_h46_exakt.py").read_text()
old = 'K = {"artanh(beta exakt)": float(np.arctanh(0.549406)), "artanh(0.5493)": float(np.arctanh(0.5493))}'
new = ('K = {"artanh(beta_R=0.5494056410)": float(np.arctanh(0.5494056410)), '
       '"artanh(beta_A=0.5493061443)": float(np.arctanh(0.5493061443))}')
assert src.count(old) == 1, "Kandidatenzeile in k105 nicht gefunden"
exec(compile(src.replace(old, new), "k105_mit_zwei_beta", "exec"))
