"""k480 (Test H263): Kopie-Kante-Woerterbuch 'Kopie k <-> Kante gegenueber Ort k' (aus N-hat und Knotenkopie) gegen die 12 Zuordnungen aus H258.
Vorab: Vorab_H263_Kopie_Kante.md (Commit 721773c). Maschinerie k475 (ganzes Skript, Ausgabe unterdrueckt).
Aufruf aus diesem Ordner: python3 k480_test_h263.py > k480_out.txt
"""
import os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K475 = os.path.join(HERE, "..", "kopien_freiheitsgrad_h258", "k475_test_h258.py")
ns = {"__name__": "k475_import", "__file__": K475}
cwd = os.getcwd(); os.chdir(os.path.dirname(K475))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K475).read(), ns)
os.chdir(cwd)
rows, X, ganti, kstar, model, do_exact, D, UML, ip, JB = (ns[k] for k in ("rows", "X", "ganti", "kstar", "model", "do_exact", "D", "UML", "ip", "JB"))
ok_rows = [r for r in rows if r]
print("=" * 100); print("H263 (k480)  Woerterbuch Kopie k <-> Kante gegenueber Ort k: (1,2)<-o0, (0,2)<-o1, (0,1)<-o2"); print("=" * 100)
# Basis der Stroeme (j01, j12, j02); Woerterbuch: j01 <- o2, j12 <- o0, j02 <- o1
def Wmat(s01, s12, s02):
    W = np.zeros((3, 3)); W[0, 2] = s01; W[1, 0] = s12; W[2, 1] = s02; return W
def toP(W, o): c = W @ o; return sum(ci * Jb for ci, Jb in zip(c, JB))
def Lrow_unit(r):   # Zeilen-L (3x2), auf Frobenius 1
    return r["L"] / np.linalg.norm(r["L"])
print("\nD1/D3 (blind): Vorzeichenklassen (s01, s12, s02); Einschraenkung auf das Dublett, Vergleich mit den 12 Zuordnungen")
res = {}
for s in itertools.product((1, -1), repeat=3):
    W = Wmat(*s); LW = W @ D                                   # 3x2 in Basis (j01, j12, j02) x Dublett
    Upart = max(abs(ip(UML, toP(W, D[:, i]))) for i in range(2))
    match = []
    for r in ok_rows:
        A, B = LW / np.linalg.norm(LW), Lrow_unit(r)
        for sg in (1, -1):
            if np.abs(A - sg * B).max() < 1e-10: match.append(f"{'+' if sg > 0 else '-'}Z{r['n']:02d}")
    P = toP(W, do_exact); a, kap = ganti(P)[:2]; a = np.degrees(a)
    inwin = -40 <= a <= -18
    res[s] = (match, a, Upart, inwin, W)
    tag = " <- N-hat-Vorzeichen" if s == (1, -1, 1) else ""
    print(f"  s = {s}: Umlauf-Anteil {Upart:.2e}, gleich Zuordnung {match if match else 'keine'}, Lage von P(Delta o) {a:+9.4f} Grad, Fenster {inwin}{tag}")
# Vertraeglichkeit allgemein: ist L_W eine aequivariante Kopplung (U-frei)?
print("\nD2 (blind): N-hat-Vorzeichen (s01, s12, s02) = (+, -, +)")
match, a, Upart, inwin, W = res[(1, -1, 1)]
print(f"  Lage {a:+.4f} Grad, Fenster {inwin}, Zuordnung {match if match else 'keine'}")
hits = {s: v for s, v in res.items() if any(m[1:] in ("Z01", "Z11") for m in v[0])}
print(f"\nVorzeichenklassen, die Z01 oder Z11 treffen: {[(s, v[0]) for s, v in hits.items()]}")
win_hits = {s: v for s, v in hits.items() if v[3]}
print(f"  davon mit Lage im Fenster (ohne globales Vorzeichen zu waehlen): {[(s, v[0], round(v[1], 4)) for s, v in win_hits.items()]}")
d2_hit = [m for m in match if m[1:] in ("Z01", "Z11")]
if inwin and len(set(m[1:] for m in d2_hit)) == 1: verdict = "trägt"
elif hits: verdict = "trägt teilweise"
else: verdict = "widerlegt"
print(f"\nUrteil nach Vorab: {verdict}")
# Volles Modell fuer die Treffer mit Anteils-Staerke (H261)
print("\nVolles Modell (Anteils-Staerke 2/3, H258-Normierung), Treffer im Fenster:")
for s, (mt, a, U, iw, W) in win_hits.items():
    for m in mt:
        if m[1:] not in ("Z01", "Z11"): continue
        r = rows[int(m[2:])]; sg = 1 if m[0] == "+" else -1
        # Vorzeichen von L_W gegen Zeile bestimmen: P_W = (2/3) * (Normierung der Zeile) in Richtung von L_W
        P = (2 / 3) * sg * np.sign(1) * r["toP"](do_exact)
        aa, kk = ganti(P)[:2]
        if not (-40 <= np.degrees(aa) <= -18): P = -P; aa, kk = ganti(P)[:2]
        print(f"  s = {s} ({m}): Lage {np.degrees(aa):+.4f} Grad, kappa {kk:.6f}, kappa/kappa* {kk/kstar(aa):.4f}")
        model(f"s = {s}", P)
print("Ende k480.")
