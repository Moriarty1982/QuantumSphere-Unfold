"""k894d (nachträglich): exakter Grund, warum Ziel S (60 Grad) für kein Wort erreichbar ist.
(1) Alle 16 Buchstaben sind rationale Matrizen bis auf einen gemeinsamen Faktor je Buchstabe (sympy, exakt).
(2) (f, l) = rationale Matrix / sqrt(2). Also ist jedes Bild W (f, l) = Zahl mal rationale 16x2-Matrix, und jedes
    M mit W2 (f,l) = W1 (f,l) M ist Zahl mal rationale 2x2-Matrix: ist M = c R(theta), dann ist tan(theta) rational.
    tan 60 = sqrt(3) und tan 30 = 1/sqrt(3) sind irrational.
(3) Probe an der Ausgabe k894c (Länge 5): jeder gefundene Winkel hat tan = p/q mit kleinem Nenner."""
import sys, re, math
from fractions import Fraction
from pathlib import Path
import sympy as s
here = Path(__file__).resolve().parent
src = (here / "k894_suchlauf.py").read_text(encoding="utf-8").split("n = lambda m")[0]
sys.argv = [str(here / "k894_suchlauf.py")]
exec(compile(src, "k894", "exec"))
ok = True
for name, m in SYM.items():
    nz = [x for x in m if x != 0]
    c = nz[0]
    rat = all((x / c).is_rational for x in nz)
    ok &= rat
    print("%-4s gemeinsamer Faktor %-12s rational nach Teilen: %s" % (name, s.nsimplify(c), rat))
f = (I[:, 2] + I[:, 9]) / s.sqrt(2); l = L * f
print("(f, l) * sqrt(2) rational:", all((x * s.sqrt(2)).is_rational for x in f.row_join(l)))
print("alle Buchstaben rational bis auf Faktor:", ok)
txt = (here / "k894c_out_len5.txt").read_text(encoding="utf-8").split("Haar statt T")[0]
angs = [float(x) for x in re.findall(r"theta =\s*([0-9.]+) Grad", txt)]
worst = 0; maxden = 0
for a in angs:
    if abs(a - 90) < 1e-6: continue
    t = math.tan(math.radians(a)); fr = Fraction(t).limit_denominator(2000)
    worst = max(worst, abs(t - fr) / max(t, 1e-9)); maxden = max(maxden, fr.denominator)
print("Winkel im Bestandslauf Länge 5: %d, größter Nenner von tan: %d, größte relative Abweichung von p/q: %.2e" % (len(angs), maxden, worst))
near = sorted(angs, key=lambda a: abs(a - 60))[:3]
print("nächste Winkel an 60 Grad:", [(a, str(Fraction(math.tan(math.radians(a))).limit_denominator(2000))) for a in near])
print("zum Vergleich in U: cos 60 = 1/2 = tanh((ln 3)/2), sin 60 = sqrt(3)/2 = sech((ln 3)/2) = sqrt(j(j+1)) bei j = 1/2:",
      s.simplify(s.tanh(s.log(3) / 2) - s.Rational(1, 2)) == 0, s.simplify(s.sech(s.log(3) / 2) - s.sqrt(3) / 2) == 0)
