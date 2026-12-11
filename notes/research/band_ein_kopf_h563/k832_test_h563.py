# k832 - Test H563: Ein Spinorband mit einem Kopf, gebaut aus der Wandkette (Ring (k,s), L = pi(k+s*c))
# Vorab-Notiz: Vorab_H563_Band_ein_Kopf.md (vor der Rechnung festgeschrieben, Kriterien unveraendert).
# Aufruf: python3 k832_test_h563.py > k832_out.txt   (keine Dateizugriffe)
# Automat (Teil c), gesetzte Details: Band = reeller Ring der Laenge 4*Z Zellen (4 Blaetter), nsub Stuetzpunkte je Zelle,
#   Inhalt in [0,1]; Kopf rueckt je Schritt um eine Zelle vor (Position N mod Laenge), Fenster = eine Zelle;
#   Lesen = Fenstermittel (links, Mitte, rechts) auf Bit gerundet (>= Schwelle); Schreiben: R110 bzw. KOP ueberschreibt das Fenster mit 0/1.
#   Messung: nach jedem vollen Durchlauf (Kette: Schritt round(p*4Z); ganzzahlige Ringe und Spirale: je Umlauf) Abtastung des Bandes
#   auf dem festen Zellenraster j = 0..floor(Laenge)-1 (Fenstermittel [j,j+1) >= Schwelle), Bitfolge speichern.
import subprocess
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
PASS = FAIL = 0


def check(name, ok, info=""):
    global PASS, FAIL
    PASS += bool(ok)
    FAIL += (not ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


def krit(name, ok, info=""):
    print(f"[KRITERIUM {name}] {'erfuellt' if ok else 'nicht erfuellt'} {info}")


try:
    mem = subprocess.run(["free", "-g"], capture_output=True, text=True).stdout.splitlines()[1].split()
    print(f"# RAM vor dem Lauf (free -g): gesamt {mem[1]} GB, frei {mem[3]} GB, verfuegbar {mem[6]} GB")
except Exception as e:
    print("# RAM-Pruefung nicht moeglich:", e)

tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * mp.pi)
Z4 = 4 + c
beta4 = 2 / Z4


def dist_int(x):
    return abs(x - mp.nint(x))


# ================================================================ Teil a
print("\n=== Teil a: Zellen je Ring, Versatz, Rueckkehr ===")
print(f"   tau0 = {mp.nstr(tau0, 20)}, c = tau0/(2 pi) = {mp.nstr(c, 20)}, 4 + c = {mp.nstr(Z4, 20)}")
ct = sp.cos(-2 * sp.atan(3 / sp.sqrt(2)))
check("a1 cos(tau0) = -7/11 exakt (sympy)", sp.simplify(ct + sp.Rational(7, 11)) == 0, f"cos = {sp.simplify(ct)}")
check("a1b numerisch cos(tau0) = -7/11 (mpmath, 50 Stellen)", abs(mp.cos(tau0) + mp.mpf(7) / 11) < mp.mpf(10)**-45)
check("a2 Zellen je Ring bei a = pi: k + s c; (4,+1) = 3,6402189...", abs(Z4 - mp.mpf("3.6402189")) < mp.mpf("1e-7"),
      f"4+c = {mp.nstr(Z4, 12)}")
maxdiff = mp.mpf(0)
for k in range(1, 10):
    for s in (1, -1):
        for m in range(1, 41):
            v1 = dist_int(m * (k + s * c))
            v0 = dist_int(m * c)
            maxdiff = max(maxdiff, abs(v1 - v0))
check("a3 Versatz nach m Umlaeufen = dist(m c, Z), unabhaengig von k und s (k=1..9, s=+-1, m=1..40)", maxdiff < mp.mpf(10)**-40,
      f"max Abweichung {mp.nstr(maxdiff, 3)}")


def kettenbruch(x, n):
    a = []
    for _ in range(n):
        fl = mp.floor(x)
        a.append(int(fl))
        x = x - fl
        if x < mp.mpf(10)**-35:
            break
        x = 1 / x
    return a


cf = kettenbruch(Z4, 10)
print("   Kettenbruch 4 + c =", cf)
conv = []
h0, h1, k0, k1 = 0, 1, 1, 0
for a_ in cf:
    h0, h1 = h1, a_ * h1 + h0
    k0, k1 = k1, a_ * k1 + k0
    conv.append((h1, k1))
print("   Naeherungsbrueche p/q (q = Zahl der Umlaeufe m, p = Schritte N):")
for p, q in conv:
    print(f"      {p}/{q}  Versatz |p - q(4+c)| = {mp.nstr(abs(p - q * Z4), 6)} Zellen")
check("a4a Naeherungsbruch p/q: |p/q - (4+c)| < 1/q^2 (letzter von 10)", abs(mp.mpf(conv[-1][0]) / conv[-1][1] - Z4) < mp.mpf(1) / conv[-1][1]**2)


def rueckkehr(Zr, Nmax, thr=mp.mpf("0.1"), label=""):
    res = []
    for N in range(1, Nmax + 1):
        m = int(mp.nint(mp.mpf(N) / Zr))
        if m < 1:
            continue
        off = abs(N - m * Zr)
        if off < thr:
            res.append((N, m, off))
    print(f"   Rueckkehr {label}: N <= {Nmax}, Versatz < {thr} Zellen: {len(res)} Faelle")
    print("      N    m   m mod 4  m mod 2  Versatz (Zellen)")
    for N, m, off in res:
        print(f"      {N:3d} {m:4d}   {m % 4}        {m % 2}      {mp.nstr(off, 8)}")
    return res


R = rueckkehr(Z4, 400, label="Kette (4,+1)")
f4 = [r for r in R if r[1] % 4 == 0]
f2 = [r for r in R if r[1] % 2 == 0]
print("   erste Rueckkehr mit m = 0 mod 4:", (f4[0][0], f4[0][1], mp.nstr(f4[0][2], 6)) if f4 else "keine bis N = 400")
print("   erste Rueckkehr mit m = 0 mod 2:", (f2[0][0], f2[0][1], mp.nstr(f2[0][2], 6)) if f2 else "keine bis N = 400")
check("a4b Naeherungsbrueche mit Versatz < 0,1 und N <= 400 stehen mit (N, m) = (p, q) in der Rueckkehr-Liste",
      all(any((r[0], r[1]) == (p, q) for r in R) for p, q in conv if p <= 400 and abs(p - q * Z4) < 0.1))

pts = sorted(mp.mpf(N) % Z4 for N in range(100))
gaps = [pts[i + 1] - pts[i] for i in range(len(pts) - 1)] + [Z4 - pts[-1] + pts[0]]
distinct = []
for g in gaps:
    if not any(abs(g - d) < mp.mpf(10)**-30 for d in distinct):
        distinct.append(g)
print("   Lagen N*pi mod L fuer N=0..99: verschiedene Lueckenlaengen (Zellen):", [mp.nstr(d, 10) for d in sorted(distinct)])
check("a5 Drei-Luecken-Struktur: <= 3 verschiedene Lueckenlaengen", len(distinct) <= 3, f"Zahl = {len(distinct)}")
check("a5b Summe der Luecken = Ringlaenge", abs(sum(gaps) - Z4) < mp.mpf(10)**-40)
if len(distinct) == 3:
    d = sorted(distinct)
    check("a5c groesste Luecke = kleinste + mittlere (Drei-Luecken-Satz)", abs(d[2] - d[0] - d[1]) < mp.mpf(10)**-30)
krit("H563a", maxdiff < mp.mpf(10)**-40 and len(distinct) <= 3 and sp.simplify(ct + sp.Rational(7, 11)) == 0,
     "(k-Unabhaengigkeit exakt, Rueckkehr-Tabelle, Drei-Luecken; zweites Werkzeug: k832b)")

# ================================================================ Teil b
print("\n=== Teil b: Zellenlaenge a, Gitter (k,s), Versatz v = |4L/a - N*| in Zellen ===")
A = {"pi": mp.pi, "pi/2": mp.pi / 2, "2pi": 2 * mp.pi, "1": mp.mpf(1), "1/2 ln3": mp.log(3) / 2}
tie = mp.mpf(10)**-30
rand_exp = mp.mpf(0)
b_ok = False
for name, a in A.items():
    tab = {}
    for k in range(1, 10):
        for s in (1, -1):
            L = mp.pi * (k + s * c)
            x = 4 * L / a
            Ns = int(mp.nint(x))
            tab[(k, s)] = (Ns, abs(x - Ns))
    vmin = min(v for _, v in tab.values())
    argm = [key for key, (_, v) in tab.items() if abs(v - vmin) < tie]
    v41 = tab[(4, 1)][1]
    rang = 1 + sum(1 for key, (_, v) in tab.items() if v < v41 - tie)
    alle_gleich = max(v for _, v in tab.values()) - vmin < tie
    print(f"   a = {name} ({mp.nstr(a, 8)}):  Minimum {mp.nstr(vmin, 6)} bei {argm if len(argm) < 18 else 'allen 18 (alle gleich)'};"
          f"  (4,+1): N* = {tab[(4, 1)][0]}, v = {mp.nstr(v41, 6)}, Rang {rang} von 18 (Rang 1 = kein Wert kleiner, bei Gleichstand alle Rang 1); alle 18 gleich: {alle_gleich}")
    print("      " + "; ".join(f"({k},{'+' if s > 0 else '-'}): N*={tab[(k, s)][0]} v={mp.nstr(tab[(k, s)][1], 4)}"
                             for k in range(1, 10) for s in (1, -1)))
    if name in ("pi", "pi/2"):
        check(f"b1 a = {name}: alle 18 Werte gleich (k und s fallen heraus)", alle_gleich)
    unique_min = (argm == [(4, 1)])
    if unique_min and v41 < 0.05:
        b_ok = True
    print(f"      (4,+1) eindeutiges Minimum: {unique_min}; unter 0,05: {v41 < 0.05}")
    rand_exp += mp.mpf(1) / 18 * mp.mpf("0.1")
print(f"   Zufallserwartung (5 Laengen, je 1/18 * P(v<0,05) = 0,1): {mp.nstr(rand_exp, 4)}")
krit("H563b", b_ok, "((4,+1) eindeutiges Minimum UND v < 0,05 fuer mindestens ein a)")

# ================================================================ Teil c
print("\n=== Teil c: Automat, ein Kopf, Regel 110 (R110) und Kopierregel (KOP) ===")
R110 = np.array([(110 >> (4 * l + 2 * c_ + r_)) & 1 for l in (0, 1) for c_ in (0, 1) for r_ in (0, 1)], dtype=np.uint8)
# Index (l,c,r) -> 4l+2c+r, Wert Bit 4l+2c+r von 110


def rule(l, c_, r_, name):
    if name == "R110":
        return (110 >> (4 * l + 2 * c_ + r_)) & 1
    return l  # KOP


def start_band(M, nsub, start):
    b = np.zeros(M)
    pat = {"S1": [1], "S2": [1, 1, 0, 1, 0, 0]}[start]
    for j, v in enumerate(pat):
        b[j * nsub:(j + 1) * nsub] = v
    return b


def sample(b, ncells, nsub, thr):
    return tuple(int(b[j * nsub:(j + 1) * nsub].mean() >= thr) for j in range(ncells))


def win(b, s, nsub, M):
    return b[(s + np.arange(nsub)) % M]


def lauf_ring(Zcells, nsub, rname, thr, steps, start, kette):
    """Ring der Laenge 4Z (kette) bzw. ganzzahlig Zcells; Kopf Schritt = 1 Zelle."""
    Lc = float(Zcells)
    M = int(round(Lc * nsub))
    b = start_band(M, nsub, start)
    seq = []
    next_pass = 1
    for N in range(1, steps + 1):
        x = (N * 1.0) % Lc
        s = int(round(x * nsub)) % M
        l = int(win(b, (s - nsub) % M, nsub, M).mean() >= thr)
        cc = int(win(b, s, nsub, M).mean() >= thr)
        r_ = int(win(b, (s + nsub) % M, nsub, M).mean() >= thr)
        v = rule(l, cc, r_, rname)
        b[(s + np.arange(nsub)) % M] = v
        if N >= round(next_pass * Lc):
            seq.append(sample(b, int(np.floor(Lc)), nsub, thr))
            next_pass += 1
    return seq


def lauf_spirale(Z0, nsub, rname, thr, steps, start):
    b = start_band(Z0 * nsub, nsub, start)
    lc = Z0
    x = 0
    seq = []
    for N in range(1, steps + 1):
        x += 1
        wrapped = False
        if x >= lc:
            x -= lc
            wrapped = True
        M = lc * nsub
        s = int(x * nsub)
        l = int(win(b, (s - nsub) % M, nsub, M).mean() >= thr)
        cc = int(win(b, s, nsub, M).mean() >= thr)
        r_ = int(win(b, (s + nsub) % M, nsub, M).mean() >= thr)
        v = rule(l, cc, r_, rname)
        b[(s + np.arange(nsub)) % M] = v
        if wrapped:
            seq.append(sample(b, lc, nsub, thr))
            b = np.concatenate([np.zeros(nsub), b])  # Naht: leere Zelle am Nahtpunkt (Index 0)
            lc += 1
    return seq


def auswertung(seq):
    seen = {}
    per = None
    for i, t in enumerate(seq):
        if t in seen and per is None:
            per = i - seen[t]
        seen.setdefault(t, i)
    nd = len(set(seq))
    q = len(seq) * 3 // 4
    nd_q = len(set(seq[:q]))
    return nd, per, (nd > nd_q), len(seq)


STEPS = 4000
NS = 200
fa = {}
print(f"   Parameter: nsub = {NS} Stuetzpunkte je Zelle, Schwelle 0,5, {STEPS} Schritte, Kette 4Z = {mp.nstr(4 * Z4, 10)} Zellen")
print("   Fall | Start | Regel | verschiedene Bitfolgen | Durchlaeufe | Periode (Durchlaeufe) | waechst im letzten Viertel")
FAELLE = [("Kette 4(4+c)", "k", 4 * float(Z4)), ("Ring 14", "r", 14), ("Ring 15", "r", 15), ("Spirale 14+n", "s", 14)]
for start in ("S1", "S2"):
    for fname, typ, Lc in FAELLE:
        for rname in ("R110", "KOP"):
            seq = lauf_ring(Lc, NS, rname, 0.5, STEPS, start, True) if typ in "kr" else lauf_spirale(int(Lc), NS, rname, 0.5, STEPS, start)
            nd, per, grows, npass = auswertung(seq)
            fa[(fname, rname, start)] = (nd, per, grows, npass)
            print(f"   {fname:13s} | {start} | {rname:4s} | {nd:5d} | {npass:4d} | {per if per is not None else 'keine':>5} | {'ja' if grows else 'nein'}")
check("c1 Ring 14, R110: periodisch (Periode vorhanden, Zahl <= 2^14)", fa[("Ring 14", "R110", "S1")][1] is not None)
check("c2 Ring 15, R110: periodisch", fa[("Ring 15", "R110", "S1")][1] is not None)
check("c3 Spirale: wachsende Bandlaenge liefert mehr Bitfolgen als Ring 14 (R110, S1)",
      fa[("Spirale 14+n", "R110", "S1")][0] > fa[("Ring 14", "R110", "S1")][0])
check("c4 Spirale waechst am Ende (R110, S1)", fa[("Spirale 14+n", "R110", "S1")][2])

print("\n   Verlaengerter Zusatzlauf (nicht Teil der Vorab-Festlegung): 40000 Schritte, nsub 100, S1")
ZUS = {}
for fname, typ, Lc in FAELLE:
    for rname in ("R110", "KOP"):
        seq = lauf_ring(Lc, 100, rname, 0.5, 40000, "S1", True) if typ in "kr" else lauf_spirale(int(Lc), 100, rname, 0.5, 40000, "S1")
        nd, per, grows, npass = auswertung(seq)
        ZUS[(fname, rname)] = (nd, per, grows, npass)
        print(f"   {fname:13s} | S1 | {rname:4s} | {nd:5d} | {npass:5d} | {per if per is not None else 'keine':>5} | {'ja' if grows else 'nein'}")

print("\n   Empfindlichkeit Kettenfall (S1): nsub in {100, 200, 400} x Schwelle {0.4, 0.5, 0.6}")
print("   nsub | Schwelle | Regel | verschiedene | Periode | waechst am Ende")
emp = {}
for nsub in (100, 200, 400):
    for thr in (0.4, 0.5, 0.6):
        for rname in ("R110", "KOP"):
            seq = lauf_ring(4 * float(Z4), nsub, rname, thr, STEPS, "S1", True)
            nd, per, grows, npass = auswertung(seq)
            emp[(nsub, thr, rname)] = (nd, per, grows)
            print(f"   {nsub:4d} | {thr} | {rname:4s} | {nd:4d} | {per if per is not None else 'keine':>5} | {'ja' if grows else 'nein'}")
check("c5 Kontrolle: Wiederholung desselben Laufs ist deterministisch gleich",
      auswertung(lauf_ring(4 * float(Z4), 100, "R110", 0.5, 1000, "S1", True)) == auswertung(lauf_ring(4 * float(Z4), 100, "R110", 0.5, 1000, "S1", True)))
# Kriterium c: Kette waechst wie (ii)?
kette_waechst = [fa[("Kette 4(4+c)", r, "S1")][2] for r in ("R110", "KOP")]
kette_sat = [not g for g in kette_waechst]
emp_waechst = sorted(set(e[2] for e in emp.values()))
print(f"   Kette waechst am Ende (S1, nsub 200, Schwelle 0,5): R110 {kette_waechst[0]}, KOP {kette_waechst[1]}; "
      f"Empfindlichkeit: Werte des Merkmals 'waechst' ueber alle 18 Faelle: {emp_waechst}")
krit("H563c (Kette waechst wie Spirale)", all(kette_waechst) and emp_waechst == [True],
     "(sonst nicht erfuellt oder gemischt: Tabelle oben ist massgeblich, nicht geglaettet)")

# ================================================================ Teil d
print("\n=== Teil d (Bericht, kein Kriterium): a* = 4L/N = 4 pi (4+c)/N, N = 8..32, neben Bestandslaengen ===")
refs = {"pi": mp.pi, "pi/2": mp.pi / 2, "2pi": 2 * mp.pi, "1": mp.mpf(1), "1/2 ln3": mp.log(3) / 2,
        "2pi/beta4": 2 * mp.pi / beta4, "4pi/beta4": 4 * mp.pi / beta4}
print("   N | a* | relative Abstaende |a*-r|/r zu: " + ", ".join(refs))
nahe = []
for N in range(8, 33):
    ast = 4 * mp.pi * Z4 / N
    rel = {n: abs(ast - r) / r for n, r in refs.items()}
    print(f"   {N:2d} | {mp.nstr(ast, 8)} | " + ", ".join(f"{mp.nstr(v, 3)}" for v in rel.values()))
    for n, v in rel.items():
        if v < mp.mpf("0.01"):
            nahe.append((N, n, v))
print("   Naehen unter 1 % (nur genannt, keine Treffersuche):", [(N, n, mp.nstr(v, 3)) for N, n, v in nahe])
print("   Hinweis: N = 4 gaebe a* = pi(4+c) = 2pi/beta4 exakt (Ring in 4 Schritten) - Identitaet, kein Befund.")
check("d1 N = 16 gibt a* = pi (4+c)/... Selbstkontrolle: a*(N=4) = 2pi/beta4 exakt",
      abs(4 * mp.pi * Z4 / 4 - refs["2pi/beta4"]) < mp.mpf(10)**-40)
Zc = 4 - c
rueckkehr(Zc, 100, label="konjugierter Ring (4 - c) = " + mp.nstr(Zc, 10))

print(f"\n# Zaehler: PASS {PASS}, FAIL {FAIL}")
