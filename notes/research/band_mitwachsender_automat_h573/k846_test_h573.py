# k846 - Test H573: Mitwachsender Automat (Regel 110, Windung = Zeitschritt, einfuegende Naht) auf der Spirale der Wandkette
# Vorab-Notiz: Vorab_H573_Band_mitwachsender_Automat.md (vor der Rechnung festgeschrieben, Kriterien unveraendert).
# Aufruf: python3 k846_test_h573.py > k846_out.txt   (keine Dateizugriffe, nur stdout)
# Werkzeuge: numpy (Automat), mpmath/sympy (Teil a exakt), multiprocessing.
import subprocess
import sys
import time
from multiprocessing import Pool

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 50
PASS = FAIL = 0
NS = 200            # Unterraster je Zelleneinheit
T = 600             # Windungen
EPS = 1e-9
K0 = 8
STARTS = {"S1": [1], "S2": [1, 1, 0, 1, 0, 0]}
THRS = (0.4, 0.5, 0.6)

TAU0 = -2 * mp.atan(3 / mp.sqrt(2))
C_MP = TAU0 / (2 * mp.pi)
C = float(C_MP)


def check(name, ok, info=""):
    global PASS, FAIL
    PASS += bool(ok)
    FAIL += (not ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


KRIT = []


def krit(name, status, info=""):
    KRIT.append((name, status))
    print(f"[KRITERIUM {name}] {status} {info}")


# ------------------------------------------------------------------ Automat
def edges(ell, n):
    """Zellkanten der neuen Windung der Laenge ell mit n Sektoren (L4): je Sektor ganze Zellen, am Sektorende Teilzelle."""
    Ls = ell / n
    nw = int(np.floor(Ls + EPS))
    delta = Ls - nw
    if delta < EPS:
        delta = 0.0
    pts = []
    for j in range(n):
        sj = j * Ls
        pts.append(sj + np.arange(nw))
        if delta > 0:
            pts.append(np.array([sj + nw]))
    pts.append(np.array([ell]))
    E = np.concatenate(pts)
    # Zellen der Breite < 1e-9 weglassen (Kanten zusammenlegen)
    keep = np.concatenate([[True], np.diff(E) > EPS])
    keep[-1] = True
    E = E[keep]
    if len(E) > 1 and E[-1] - E[-2] <= EPS:
        E = np.delete(E, -2)
    return E


def step(old, ell_new, n, thr):
    No = len(old)
    P = np.concatenate([[0], np.cumsum(old, dtype=np.int64)])
    tot = int(P[-1])

    def F(m):
        return (m // No) * tot + P[m % No]

    def frac(i0, i1):
        return (F(i1) - F(i0)) / (i1 - i0)

    E = edges(ell_new, n)
    a, b = E[:-1], E[1:]
    w = b - a
    ya = np.maximum(a - 1.0, 0.0)
    yb = b - 1.0
    Ia = np.rint(ya * NS).astype(np.int64)
    Ib = np.maximum(np.rint(yb * NS).astype(np.int64), Ia + 1)
    W = np.maximum(np.rint(w * NS).astype(np.int64), 1)
    lb = (frac(Ia - W, Ia) >= thr - EPS).astype(np.int64)
    cb = (frac(Ia, Ib) >= thr - EPS).astype(np.int64)
    rb = (frac(Ib, Ib + W) >= thr - EPS).astype(np.int64)
    val = ((110 >> (4 * lb + 2 * cb + rb)) & 1).astype(np.uint8)
    val[b <= 1.0 + EPS] = 0
    Na = np.rint(a * NS).astype(np.int64)
    Nb = np.rint(b * NS).astype(np.int64)
    Nb[-1] = int(np.rint(ell_new * NS))
    Na[0] = 0
    new = np.repeat(val, Nb - Na)
    assert len(new) == int(np.rint(ell_new * NS)), (len(new), ell_new)
    return new


def make_start(ell, pattern):
    N = int(np.rint(ell * NS))
    arr = np.zeros(N, dtype=np.uint8)
    m = len(pattern)
    x0 = int(np.floor((ell - m) / 2))
    for i, bit in enumerate(pattern):
        arr[(x0 + i) * NS:(x0 + i + 1) * NS] = bit
    return arr


def run(args):
    """args = (c, s, n, thr, startname, k0, steps, keep_cells). liefert dict."""
    c, s, n, thr, sname, k0, steps = args[:7]
    keep = args[7] if len(args) > 7 else False
    ell = k0 + s * c
    cur = make_start(ell, STARTS[sname])
    tots = np.zeros(steps, dtype=np.int64)
    Ns = np.zeros(steps, dtype=np.int64)
    snaps = []
    for t in range(1, steps + 1):
        ell = k0 + t + s * c
        cur = step(cur, ell, n, thr)
        tots[t - 1] = int(cur.sum())
        Ns[t - 1] = len(cur)
        if keep:
            snaps.append(cur.copy())
    return summarize(tots, Ns, snaps)


def summarize(tots, Ns, snaps):
    steps = len(tots)
    q0 = steps - steps // 4
    Q = float(np.mean(tots[q0:] / Ns[q0:]))
    a8 = steps - steps // 4
    mid = steps - steps // 8
    cells = tots / NS
    m_vor = float(np.mean(cells[a8:mid]))
    m_letzt = float(np.mean(cells[mid:]))
    dead = tots[-1] == 0
    first_dead = int(np.argmax(tots == 0)) + 1 if np.any(tots == 0) else 0
    return dict(Q=Q, m_vor=m_vor, m_letzt=m_letzt, wachst=m_letzt > m_vor, dead=bool(dead), first_dead=first_dead,
                tots=tots, Ns=Ns, snaps=snaps)


# unabhaengige direkte Bit-Implementierung (wie k534 Ln): Ring aus Zellbits, je Schritt Regel 110, dann leere Zelle vorn einfuegen
def r110(c):
    l, r_ = np.roll(c, 1), np.roll(c, -1)
    return ((110 >> (4 * l + 2 * c + r_)) & 1).astype(np.uint8)


def direct_ln(k0, pattern, steps):
    ring = np.zeros(k0, dtype=np.uint8)
    m = len(pattern)
    x0 = (k0 - m) // 2
    ring[x0:x0 + m] = pattern
    out = []
    for _ in range(steps):
        ring = np.concatenate([[0], r110(ring)]).astype(np.uint8)
        out.append(ring.copy())
    return out


if __name__ == "__main__":
    t_start = time.time()
    try:
        mem = subprocess.run(["free", "-g"], capture_output=True, text=True).stdout.splitlines()[1].split()
        print(f"# RAM vor dem Lauf (free -g): gesamt {mem[1]} GB, frei {mem[3]} GB, verfuegbar {mem[6]} GB")
    except Exception as e:
        print("# RAM-Pruefung nicht moeglich:", e)
    print(f"# Python {sys.version.split()[0]}, numpy {np.__version__}, mpmath {mp.__version__}, sympy {sp.__version__}")

    print("""
=== Gesetzte Details (nicht in der Vorab-Notiz; vor dem Lauf festgelegt, nicht nach Blick auf Ergebnisse geaendert) ===
 G1  Windung k als Array der Laenge round(l_k*200) (l_k = k0 + t + s*c fuer Schritt t); Index m <-> Stelle x = m/200 (nicht mit N/l skaliert).
 G2  Raster der neuen Windung: n Sektoren der Laenge L = l/n ab j*L; je Sektor floor(L + 1e-9) ganze Zellen, dann Teilzelle der Breite
     delta = L - floor (weggelassen, falls < 1e-9); die Kanten tiling [0, l) lueckenlos, das letzte Ende ist exakt l.
 G3  Zelle [a,b), w = b-a: gilt b <= 1 + 1e-9, so ist der Wert 0. Sonst y_a = max(a-1, 0) (unten bei 0 abgeschnitten), y_b = b-1;
     Fenster links [y_a-w, y_a), Mitte [y_a, y_b), rechts [y_b, y_b+w) (alle drei mit der Breite w, ausser der Mitte bei einer die Grenze x = 1
     ueberlappenden Zelle: dort Breite y_b - 0); umlaufend modulo l_k (Index modulo N_k).
 G4  Indexrundung: i_a = rint(y_a*200), i_b = max(rint(y_b*200), i_a+1), W = max(rint(w*200), 1); Fenster [i_a-W, i_a), [i_a, i_b), [i_b, i_b+W);
     rint = Runden zur geraden Zahl (numpy). Fensteranteil = Zahl der Einsen / Fensterlaenge (kumulative Summe), Bit = Anteil >= Schwelle - 1e-9.
 G5  Neuer Wert der Zelle = Regel 110 (links, mitte, rechts), Index 4l+2c+r, 110 >> Index & 1; die Zelle wird auf ihre ganze Stuetzstellenstrecke
     [rint(a*200), rint(b*200)) geschrieben (auch der Teil innerhalb [0,1) einer die Grenze x = 1 ueberlappenden Zelle). Eine Zelle, die ganz in
     [0,1) liegt, bekommt 0, mehr wird in [0,1) nicht erzwungen ("soweit von keiner Zelle anders belegt").
 G6  Start: Muster (S1 = 1; S2 = 1,1,0,1,0,0) auf ganzen Einheitszellen der Startwindung k0, beginnend bei x0 = floor((l_k0 - m)/2) (m = Musterlaenge),
     also etwa gegenueber der Naht (Mitte der Windung). Rest 0.
 G7  Windungsindex t = 1..600 sind die 600 berechneten Windungen (Startwindung zaehlt nicht mit). Letztes Viertel = t = 451..600; vorletztes Achtel
     t = 451..525, letztes Achtel t = 526..600. Q = Mittel (Zahl der Einsen-Stuetzstellen / Windungsstuetzstellen) ueber das letzte Viertel.
     Einsen-Zahl in Zelleneinheiten = Zahl der Einsen-Stuetzstellen / 200.
 G8  Lauf zaehlt fuer H573b, wenn (Q >= 0,5*Q_Ref) UND (Mittel letztes Achtel > Mittel vorletztes Achtel) beide gelten; H573b erfuellt, wenn >= 32 der 48 Laeufe
     zaehlen. Zusaetzlich (nur berichtet, nicht entscheidend) die Zahl der Laeufe mit der Q-Bedingung allein und mit dem Wachstum allein.
     Ist Q_Ref = 0 (Referenz zu diesem Start und dieser Schwelle ausgestorben, Einsen = 0 am Ende), ist dieser Lauf nicht auswertbar und zaehlt nicht;
     stirbt die Referenz in allen sechs Faellen aus, heisst Teil b 'nicht auswertbar'.
 G9  Bevorzugung (c-s): Q(s=+1) - Q(s=-1) > 0,01: +1; < -0,01: -1; sonst gleich. Ein Vorzeichen ist 'einheitlich bevorzugt', wenn es in >= 22 von 24
     Konfigurationen bevorzugt ist. Erfuellt, wenn die Kette einheitlich bevorzugt UND in der Kontrolle hoechstens 1 der 20 Zufallswerte (5 %)
     dasselbe Vorzeichen in >= 22 von 24 bevorzugt. Gibt die Kette keine einheitliche Bevorzugung, ist H573c-s nicht erfuellt.
 G10 Kontrolle: |c'| = default_rng(573).uniform(0, 0.5, 20), c' = -|c'| (Vorzeichen wie das wahre c); Laeufe mit l_k = k + s*c', s = +-1, gleiche Konfigurationen.
     Die Kontrolle nutzt dieselbe Laufzeit T wie die Kette (siehe Abweichungen unten, falls es welche gibt).
 G11 c-k: Klasse = k0 mod n; Klassenmittel = Mittel von Q ueber die k0 der Klasse (Start S1, s = +1). 'Klasse von 4 mod n' = 4 mod n (n=2: 0, n=3: 1, n=4: 0).
     Erfuellt, wenn fuer alle 9 Paare (n, Schwelle) die Klasse 4 mod n das groesste Klassenmittel hat mit Abstand > 0,05 zum zweitgroessten, UND in der Kontrolle
     das fuer hoechstens 1 der 20 Zufallswerte gilt (dann ebenfalls alle 9 Paare).
 G12 Aussterben: Einsen-Zahl am Ende = 0. Q_Ref je (Start, Schwelle) aus Laeufen mit c = 0, n = 1, Windungslaenge k (ganzzahliger Ring), ebenfalls T = 600, k0 = 8.
 G13 Kontrolle der Implementierung: c = 0, n = 1 gegen direkte Bit-Implementierung (Ring aus Zellbits, Regel 110 periodisch, dann leere Zelle vorn eingefuegt;
     Startmuster bei x0 = floor((k0 - m)/2)), je Schritt Zellbits (Mittel der 200 Stuetzstellen >= 0,5) verglichen.
 G14 Zufallssaat: default_rng(573) fuer die Kontrollwerte |c'|. Sonst ist der Automat deterministisch.
""")

    print(f"tau0 = {mp.nstr(TAU0, 25)}, c = tau0/(2 pi) = {mp.nstr(C_MP, 25)}")

    # ============================================================ Teil a
    print("\n=== Teil a (exakt): Teilzellen-Breiten delta_n(k,s) = frac((k + s c)/n) ===")
    ct = sp.cos(-2 * sp.atan(3 / sp.sqrt(2)))
    check("a1 cos(tau0) = -7/11 exakt (sympy)", sp.simplify(ct + sp.Rational(7, 11)) == 0, f"cos = {sp.simplify(ct)}")
    check("a1b cos(tau0) = -7/11 numerisch (mpmath, 50 Stellen)", abs(mp.cos(TAU0) + mp.mpf(7) / 11) < mp.mpf(10)**-45)
    check("a2 l_{k+1} - l_k = 1 exakt (mpmath, k = 1..60, s = +-1, Differenz < 1e-45)",
          all(abs(((k + 1 + s * C_MP) - (k + s * C_MP)) - 1) < mp.mpf(10)**-45 for k in range(1, 61) for s in (1, -1)))

    def delta(n, k, s):
        return ((k + s * C_MP) / n) % 1

    per = True
    for n in range(1, 5):
        for s in (1, -1):
            for k in range(1, 13):
                if abs(delta(n, k + n, s) - delta(n, k, s)) > mp.mpf(10)**-40:
                    per = False
    check("a3 Periode n in k: delta_n(k+n,s) = delta_n(k,s) (n=1..4, k=1..12, s=+-1)", per)
    fp = C_MP % 1
    fm = (-C_MP) % 1
    print(f"   f+ = (c mod 1) = {mp.nstr(fp, 15)}, f- = ((-c) mod 1) = {mp.nstr(fm, 15)}")
    check("a4 f+ + f- = 1 und f+ = 0,640219..., f- = 0,359781...",
          abs(fp + fm - 1) < mp.mpf(10)**-45 and abs(fp - mp.mpf("0.640219")) < 1e-6 and abs(fm - mp.mpf("0.359781")) < 1e-6)
    check("a4b n = 1: delta_1(k,s) = f_s fuer alle k = 1..12", all(abs(delta(1, k, 1) - fp) < mp.mpf(10)**-40 and abs(delta(1, k, -1) - fm) < mp.mpf(10)**-40
                                                                  for k in range(1, 13)))
    sym = True
    for n in range(1, 5):
        for k in range(1, 13):
            for s in (1, -1):
                d = delta(n, k, s)
                if d > mp.mpf(10)**-40:
                    if abs(d - (1 - delta(n, n - k, -s))) > mp.mpf(10)**-40:
                        sym = False
    check("a5 Symmetrie delta_n(k,s) = 1 - delta_n(n-k,-s) (delta != 0; n=1..4, k=1..12)", sym)
    print("   Tabelle delta_n(k,s) (k = 1..12; s=+1 | s=-1):")
    for n in range(1, 5):
        print(f"     n={n}: s=+1: " + " ".join(mp.nstr(delta(n, k, 1), 6) for k in range(1, 13)))
        print(f"          s=-1: " + " ".join(mp.nstr(delta(n, k, -1), 6) for k in range(1, 13)))
    # Der Automat benutzt dieselben Breiten: Teilzelle des Rasters aus edges() gegen delta_n(k,s)
    raster_ok = True
    for n in range(1, 5):
        for s in (1, -1):
            for k in range(5, 20):
                E = edges(k + s * C, n)
                Ls = (k + s * C) / n
                # Teilzelle des Sektors 0: letzte Zelle vor dem Start des Sektors 1 (bzw. Ende)
                end0 = Ls
                cellw = np.diff(E)
                idx = np.where(np.abs(E - end0) < 1e-9)[0]
                wlast = cellw[idx[0] - 1] if len(idx) else None
                dn = float(delta(n, k, s))
                if wlast is None or (abs(wlast - dn) > 1e-9 and not (dn < 1e-9 and abs(wlast - 1) < 1e-9)):
                    raster_ok = False
    check("a6 Raster des Automaten (edges) hat die Teilzellen-Breite delta_n(k,s) (n=1..4, k=5..19, s=+-1)", raster_ok)
    krit("H573a", "erfuellt" if (per and sym and raster_ok) else "nicht erfuellt",
         "(Breiten, Periode n, f+ + f- = 1, Symmetrie; zweites Werkzeug: k846b)")

    # ============================================================ Kontrolle der Implementierung
    print("\n=== Kontrolle der Implementierung: c = 0, n = 1 gegen direkte Bit-Implementierung (Ln) ===")
    NCHK = 300
    for sname in ("S1", "S2"):
        for thr in (0.4, 0.5, 0.6):
            res = run((0.0, 1, 1, thr, sname, K0, NCHK, True))
            dire = direct_ln(K0, STARTS[sname], NCHK)
            ok = True
            first_bad = None
            for t in range(NCHK):
                snap = res["snaps"][t]
                cells = snap.reshape(-1, NS).mean(axis=1) >= 0.5
                if len(cells) != len(dire[t]) or not np.array_equal(cells.astype(np.uint8), dire[t]) or \
                        not np.all((snap.reshape(-1, NS).sum(axis=1) % NS) == 0):
                    ok = False
                    first_bad = t + 1
                    break
            check(f"I1 Referenz c=0,n=1 = direkte Ln-Implementierung: Start {sname}, Schwelle {thr}, {NCHK} Schritte", ok,
                  f"(Einsen am Ende {int(dire[-1].sum())}, erste Abweichung {first_bad})")

    # ============================================================ Laufzeit messen
    t0 = time.time()
    _ = run((C, 1, 2, 0.5, "S1", K0, T))
    dt1 = time.time() - t0
    print(f"\n# Laufzeit eines Laufs (T = {T}): {dt1:.1f} s; nproc-Pool = 4")
    TC = T   # Kontrolle: gleiche Laufzeit wie Kette (siehe Abweichungen)
    pool = Pool(4)

    # ============================================================ Teil b
    print("\n=== Teil b: Lebt die Rechnung? 48 Laeufe + Referenzen ===")
    refargs = [(0.0, 1, 1, thr, sn, K0, T) for sn in STARTS for thr in THRS]
    refres = pool.map(run, refargs)
    QREF = {}
    for a, r in zip(refargs, refres):
        QREF[(a[4], a[3])] = r
        print(f"Referenz (c=0, n=1) Start {a[4]}, Schwelle {a[3]}: Q_Ref = {r['Q']:.6f}, Einsen (Zellen) vorl./letztes Achtel = "
              f"{r['m_vor']:.3f}/{r['m_letzt']:.3f}, Einsen am Ende {r['tots'][-1] / NS:.2f}, ausgestorben: {r['dead']}"
              f"{' (ab t=' + str(r['first_dead']) + ')' if r['dead'] else ''}")

    bargs = []
    for sn in STARTS:
        for thr in THRS:
            for n in (1, 2, 3, 4):
                for s in (1, -1):
                    bargs.append((C, s, n, thr, sn, K0, T))
    bres = pool.map(run, bargs)
    BR = {}
    print("\n s |n | thr | Start |  Q       | Q_Ref    | Q>=Q_Ref/2 | Einsen vorl.Achtel | letztes Achtel | waechst | Einsen am Ende | ausgest.")
    nQ = nW = nBoth = nEval = 0
    qrange = {1: [1e9, -1e9], -1: [1e9, -1e9]}
    dead_runs = 0
    for a, r in zip(bargs, bres):
        c_, s, n, thr, sn = a[:5]
        BR[(s, n, thr, sn)] = r
        ref = QREF[(sn, thr)]
        evaluable = ref["tots"][-1] > 0 and ref["Q"] > 0
        qok = r["Q"] >= 0.5 * ref["Q"] - 1e-12
        wok = r["wachst"]
        if evaluable:
            nEval += 1
            nQ += qok
            nW += wok
            nBoth += (qok and wok)
        dead_runs += r["dead"]
        qrange[s][0] = min(qrange[s][0], r["Q"])
        qrange[s][1] = max(qrange[s][1], r["Q"])
        print(f"{s:+d} |{n} | {thr:.1f} | {sn}    | {r['Q']:.6f} | {ref['Q']:.6f} | {'ja ' if qok else 'nein'}       | "
              f"{r['m_vor']:18.3f} | {r['m_letzt']:14.3f} | {'ja ' if wok else 'nein'}     | {r['tots'][-1] / NS:14.2f} | "
              f"{'ja (t=' + str(r['first_dead']) + ')' if r['dead'] else 'nein'}")
    print(f"\nTeil b Zusammenfassung: auswertbare Laeufe {nEval} von 48; Q-Bedingung erfuellt in {nQ}; Wachstumsbedingung in {nW}; beide in {nBoth}; "
          f"ausgestorbene Laeufe {dead_runs} von 48")
    print(f"Q-Spanne s=+1: {qrange[1][0]:.6f} .. {qrange[1][1]:.6f}; s=-1: {qrange[-1][0]:.6f} .. {qrange[-1][1]:.6f}")
    ref_alive = [k for k, v in QREF.items() if v["tots"][-1] > 0 and v["Q"] > 0]
    if not ref_alive or nEval < 32:
        krit("H573b", "nicht auswertbar", f"(auswertbare Laeufe {nEval} < 32 bzw. alle Referenzen ausgestorben; lebende Referenzen: {len(ref_alive)} von 6)")
    else:
        krit("H573b", "erfuellt" if nBoth >= 32 else "nicht erfuellt",
             f"(Laeufe mit Q-Bedingung und Wachstum: {nBoth} von 48, Schwelle 32; nur Q-Bedingung {nQ}, nur Wachstum {nW})")

    # ============================================================ Teil c-s
    print("\n=== Teil c-s: Drehsinn-Bevorzugung je Konfiguration (n, Schwelle, Start) ===")
    prefs = {}
    print(" n | thr | Start | Q(s=+1)  | Q(s=-1)  | Bevorzugung")
    for sn in STARTS:
        for thr in THRS:
            for n in (1, 2, 3, 4):
                qp, qm = BR[(1, n, thr, sn)]["Q"], BR[(-1, n, thr, sn)]["Q"]
                d = qp - qm
                pr = 1 if d > 0.01 else (-1 if d < -0.01 else 0)
                prefs[(n, thr, sn)] = pr
                print(f" {n} | {thr:.1f} | {sn}    | {qp:.6f} | {qm:.6f} | {'+1' if pr == 1 else ('-1' if pr == -1 else 'gleich')}")
    Np = sum(1 for v in prefs.values() if v == 1)
    Nm = sum(1 for v in prefs.values() if v == -1)
    Ng = sum(1 for v in prefs.values() if v == 0)
    print(f"Kette: +1 bevorzugt in {Np}, -1 in {Nm}, gleich in {Ng} von 24")

    rng = np.random.default_rng(573)
    cprime = rng.uniform(0.0, 0.5, 20)
    cs_args = []
    for cp in cprime:
        for sn in STARTS:
            for thr in THRS:
                for n in (1, 2, 3, 4):
                    for s in (1, -1):
                        cs_args.append((-cp, s, n, thr, sn, K0, TC))
    t0 = time.time()
    cs_res = pool.map(run, cs_args, chunksize=4)
    print(f"# Kontrolle c-s: {len(cs_args)} Laeufe in {time.time() - t0:.0f} s (T = {TC})")
    CQ = {}
    for a, r in zip(cs_args, cs_res):
        CQ[(round(-a[0], 12), a[1], a[2], a[3], a[4])] = r["Q"]
    print("\nKontrolle (|c'|, Zahl +1 bevorzugt, -1 bevorzugt, gleich):")
    ctrl_p = ctrl_m = 0
    ctrl_rows = []
    for cp in cprime:
        key = round(cp, 12)
        np_ = nm_ = ng_ = 0
        for sn in STARTS:
            for thr in THRS:
                for n in (1, 2, 3, 4):
                    d = CQ[(key, 1, n, thr, sn)] - CQ[(key, -1, n, thr, sn)]
                    if d > 0.01:
                        np_ += 1
                    elif d < -0.01:
                        nm_ += 1
                    else:
                        ng_ += 1
        ctrl_rows.append((cp, np_, nm_, ng_))
        ctrl_p += np_ >= 22
        ctrl_m += nm_ >= 22
    for cp, a1, a2, a3 in sorted(ctrl_rows):
        print(f"   |c'| = {cp:.4f} | +1: {a1:2d} | -1: {a2:2d} | gleich: {a3:2d}")
    print(f"Kontrolle: Zahl der Werte mit +1 in >= 22 von 24 bevorzugt: {ctrl_p} von 20; mit -1 in >= 22 von 24: {ctrl_m} von 20")
    uni = 1 if Np >= 22 else (-1 if Nm >= 22 else 0)
    if uni == 0:
        krit("H573c-s", "nicht erfuellt", f"(keine einheitliche Bevorzugung: +1 in {Np}, -1 in {Nm}, gleich {Ng} von 24; Kontrolle: +1 {ctrl_p}/20, -1 {ctrl_m}/20)")
    else:
        cc = ctrl_p if uni == 1 else ctrl_m
        krit("H573c-s", "erfuellt" if cc <= 1 else "nicht erfuellt",
             f"(einheitlich {uni:+d} in {max(Np, Nm)} von 24; Kontrolle: gleiches Vorzeichen bei {cc} von 20 = {cc / 20:.0%}, erlaubt hoechstens 5 %)")

    # ============================================================ Teil c-k
    print("\n=== Teil c-k: Windung 4 (Start S1, s=+1, n=2,3,4, k0 = 3..8) ===")
    ck_args = [(C, 1, n, thr, "S1", k0, T) for n in (2, 3, 4) for thr in THRS for k0 in range(3, 9)]
    ck_res = pool.map(run, ck_args)
    CK = {(a[2], a[3], a[5]): r for a, r in zip(ck_args, ck_res)}
    print(" n | thr | Q fuer k0 = 3, 4, 5, 6, 7, 8                      | Klassenmittel (Klasse: Mittel)             | Klasse 4 mod n: Mittel, naechste, Abstand, groesste?")

    def ck_eval(Qf):
        """Qf(n, thr, k0) -> Q. liefert (alle_erfuellt, Zeilen)"""
        allok = True
        rows = []
        for n in (2, 3, 4):
            for thr in THRS:
                cls = {}
                for k0 in range(3, 9):
                    cls.setdefault(k0 % n, []).append(Qf(n, thr, k0))
                means = {k: float(np.mean(v)) for k, v in cls.items()}
                tgt = 4 % n
                best = max(means, key=means.get)
                others = sorted((v for k, v in means.items() if k != tgt), reverse=True)
                gap = means[tgt] - others[0]
                ok = (best == tgt) and gap > 0.05
                allok &= ok
                rows.append((n, thr, means, tgt, gap, best == tgt, ok))
        return allok, rows

    allok, rows = ck_eval(lambda n, thr, k0: CK[(n, thr, k0)]["Q"])
    for n, thr, means, tgt, gap, isbest, ok in rows:
        qs = " ".join(f"{CK[(n, thr, k0)]['Q']:.4f}" for k0 in range(3, 9))
        ms = ", ".join(f"{k}: {v:.4f}" for k, v in sorted(means.items()))
        print(f" {n} | {thr:.1f} | {qs} | {ms} | Klasse {tgt}: {means[tgt]:.4f}, Abstand {gap:+.4f}, groesste {'ja' if isbest else 'nein'}, Bedingung {'ja' if ok else 'nein'}")
    nk_ok = sum(1 for r in rows if r[6])
    print(f"Kette: Bedingung fuer {nk_ok} von 9 Paaren (n, Schwelle) erfuellt")

    ckc_args = [(-cp, 1, n, thr, "S1", k0, TC) for cp in cprime for n in (2, 3, 4) for thr in THRS for k0 in range(3, 9)]
    t0 = time.time()
    ckc_res = pool.map(run, ckc_args, chunksize=4)
    print(f"# Kontrolle c-k: {len(ckc_args)} Laeufe in {time.time() - t0:.0f} s (T = {TC})")
    CKQ = {(round(-a[0], 12), a[2], a[3], a[5]): r["Q"] for a, r in zip(ckc_args, ckc_res)}
    cnt_all = 0
    print("Kontrolle c-k: |c'| | Zahl erfuellter Paare (n, Schwelle) von 9 | alle 9?")
    for cp in sorted(cprime):
        key = round(cp, 12)
        ok_all, rr = ck_eval(lambda n, thr, k0: CKQ[(key, n, thr, k0)])
        nn = sum(1 for r in rr if r[6])
        cnt_all += ok_all
        print(f"   {cp:.4f} | {nn} | {'ja' if ok_all else 'nein'}")
    print(f"Kontrolle: alle 9 Paare erfuellt bei {cnt_all} von 20 Werten")
    krit("H573c-k", "erfuellt" if (allok and cnt_all <= 1) else "nicht erfuellt",
         f"(Kette alle 9 Paare: {allok}, {nk_ok} von 9; Kontrolle alle 9 bei {cnt_all} von 20 = {cnt_all / 20:.0%}, erlaubt hoechstens 5 %)")

    pool.close()
    pool.join()

    # ============================================================ kleiner Lauf fuer die Wolfram-Gegenprobe
    print("\n=== Kleiner Lauf fuer die Wolfram-Gegenprobe (n = 1, s = +1, Schwelle 0,5, Start S1, k0 = 8, 40 Windungen, nsub 200) ===")
    rs = run((C, 1, 1, 0.5, "S1", K0, 40))
    print("Einsen-Stuetzstellen (ganze Zahl) je Windung t = 1..40:")
    print(list(map(int, rs["tots"])))
    print("Windungslaenge in Stuetzstellen je Windung:")
    print(list(map(int, rs["Ns"])))
    print("Einsen-Anteil je Windung (Einsen / Stuetzstellen), t = 1..40:")
    print(" ".join(f"{x:.6f}" for x in rs["tots"] / rs["Ns"]))

    print("\n=== Zusammenfassung ===")
    print(f"Kontrollen der Implementierung und Teil a: {PASS} PASS, {FAIL} FAIL")
    for nm_, st_ in KRIT:
        print(f"  {nm_}: {st_}")
    print(f"Gesamtlaufzeit {time.time() - t_start:.0f} s")
