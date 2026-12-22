"""k899c: Nachtrag zu H624 -- Frame-Uebertragung (F1 Zielwert, F2 gemischter Vergleich).
Vorab-Notiz: Vorab_H624_Nachtrag_Frames.md (Commit 4e36c15). Einheiten wie k899.
Aufruf: python k899c_frames.py > k899c_out.txt
"""
import random
import mpmath as mp

mp.mp.dps = 25
BETA = mp.mpf("0.549405640974529")
B2 = BETA**2
TOL = mp.mpf("5e-4")
ETA = mp.atanh(BETA)
CH, GL, EE = mp.cosh(ETA), mp.cosh(2 * ETA), mp.exp(ETA)
print(f"eta = {mp.nstr(ETA, 12)}, cosh eta = {mp.nstr(CH, 12)}, gamma_L = {mp.nstr(GL, 12)}, e^eta = {mp.nstr(EE, 12)}, beta^2 = {mp.nstr(B2, 12)}")

Hu = lambda u: mp.sqrt(1 + u**-3)
xu = lambda u: 1 / (1 + u**3)
tt = lambda u: mp.mpf(2) / 3 * mp.asinh(u**1.5)
RE = lambda u: u * mp.quad(lambda v: 1 / mp.sqrt(v**4 + v), [u, 2 * u, 10 * u, mp.inf])
RP = lambda u: u * mp.quad(lambda v: 1 / mp.sqrt(v**4 + v), [0, u / 10, u])

Q = {
    "B3 H t": lambda u: Hu(u) * tt(u),
    "B4 R_P/R_E": lambda u: RP(u) / RE(u),
    "B7 sqrt(x) H R_E": lambda u: mp.sqrt(xu(u)) * Hu(u) * RE(u),
    "B8 sqrt(x) H R_P": lambda u: mp.sqrt(xu(u)) * Hu(u) * RP(u),
    "B9 t/R_E": lambda u: tt(u) / RE(u),
    "B10 sqrt2 R_E": lambda u: mp.sqrt(2) * RE(u),
}
GRID = [mp.mpf(10) ** (mp.mpf(k) / 40) for k in range(-120, 81)]  # u von 1e-3 bis 1e2
TAB = {n: [f(u) for u in GRID] for n, f in Q.items()}


def roots(name, c):
    f, vals, out = Q[name], TAB[name], []
    for i in range(len(GRID) - 1):
        a, b = vals[i] - c, vals[i + 1] - c
        if a == 0 or a * b < 0:
            r = mp.findroot(lambda u: f(u) - c, (GRID[i], GRID[i + 1]), solver="anderson")
            out.append(xu(r))
    return out


CAT = {"B1": mp.mpf(2) / 3, "B2": mp.mpf(1) / 2}
print("\n=== Kontrolle: k899-Werte (c = 1) und Wertebereiche der Verhaeltnisse ===")
for n in Q:
    r = roots(n, 1)
    CAT[n.split()[0]] = r[0] if r else None
    print(f"{n:18s} c=1: x* = {[mp.nstr(x, 15) for x in r]};  q von {mp.nstr(min(TAB[n]), 6)} bis {mp.nstr(max(TAB[n]), 6)};  q(beta^2) = {mp.nstr(Q[n](((1-B2)/B2)**(mp.mpf(1)/3)), 12)}")
CAT["B5"] = mp.mpf("0.997467988238")  # aus k899_out.txt (Lage eines Maximums, faktorunabhaengig)
CAT = {k: v for k, v in CAT.items() if v is not None}

print("\n=== N-a: gemeinsamer Faktor auf alle Zeiten und Laengen ===")
print("Jedes q ist ein Verhaeltnis gleicher Dimension (B3: Rate*Zeit; B4, B9, B10: Laenge/Laenge bzw. Zeit/Laenge mit c=1;")
print("B7, B8: x H^2 R^2). Ein gemeinsamer Faktor s auf alle Zeiten und Laengen (Raten 1/s) laesst q exakt fest: x* unveraendert.")
s = mp.mpf("1.1968082")
u0 = mp.mpf("0.9")
chk = max(abs((Hu(u0) / s) * (tt(u0) * s) - Q["B3 H t"](u0)), abs((RP(u0) * s) / (RE(u0) * s) - Q["B4 R_P/R_E"](u0)))
print(f"[{'PASS' if chk < mp.mpf(10)**-20 else 'FAIL'}] N-a Zahlenprobe bei u = 0,9, s = cosh eta: Abweichung {mp.nstr(chk, 3)}")

print("\n=== F1: uebertragene Zielwerte z(f) = beta^2/(beta^2 + f (1-beta^2)) gegen den Katalog ===")
FS = {"cosh^2 eta": CH**2, "1/cosh^2 eta": 1 / CH**2, "gamma_L": GL, "1/gamma_L": 1 / GL}
zf = lambda f: B2 / (B2 + f * (1 - B2))
hits1, best1 = 0, None
for fn, f in FS.items():
    z = zf(f)
    d = {k: abs(v - z) for k, v in CAT.items()}
    kmin = min(d, key=d.get)
    hits1 += sum(1 for v in d.values() if v <= TOL)
    if best1 is None or d[kmin] < best1[0]:
        best1 = (d[kmin], fn, kmin)
    print(f"f = {fn:13s} ({mp.nstr(f, 10)}): Ziel z = {mp.nstr(z, 12)};  naechster Katalogwert {kmin} = {mp.nstr(CAT[kmin], 12)}, Abstand {mp.nstr(d[kmin], 6)}")
print(f"F1 Treffer: {hits1} von {len(FS) * len(CAT)};  kleinster Abstand {mp.nstr(best1[0], 6)} ({best1[2]}, f = {best1[1]})")

print("\n=== F2: gemischter Vergleich q = c, Loesungen gegen beta^2 ===")
CS = {"cosh eta": CH, "1/cosh eta": 1 / CH, "gamma_L": GL, "1/gamma_L": 1 / GL, "e^eta": EE, "e^-eta": 1 / EE}
hits2, best2, n2, allx2 = 0, None, 0, []
for n in Q:
    for cn, c in CS.items():
        n2 += 1
        r = roots(n, c)
        if not r:
            print(f"{n:18s} c = {cn:11s}: keine Loesung")
            continue
        for x in r:
            allx2.append((x, n, cn))
            dd = abs(x - B2)
            hits2 += dd <= TOL
            if best2 is None or dd < best2[0]:
                best2 = (dd, n, cn, x)
        print(f"{n:18s} c = {cn:11s}: x* = {', '.join(mp.nstr(x, 12) for x in r)};  x* - beta^2 = {', '.join(mp.nstr(x - B2, 6) for x in r)}")
print(f"F2 Treffer: {hits2} von {n2} Vergleichen;  kleinster Abstand {mp.nstr(best2[0], 6)} ({best2[1]}, c = {best2[2]}, x* = {mp.nstr(best2[3], 12)})")
print("Noetiger Faktor c_req = q(beta^2) je Bedingung (Rueckwaertsrichtung) und naechster zulaessiger Faktor:")
ub = ((1 - B2) / B2) ** (mp.mpf(1) / 3)
for n in Q:
    q = Q[n](ub)
    cn = min(CS, key=lambda k: abs(CS[k] / q - 1))
    print(f"  {n:18s} c_req = {mp.nstr(q, 12)};  naechster: {cn} = {mp.nstr(CS[cn], 10)}, relativ {mp.nstr(CS[cn] / q - 1, 5)}")

tot = hits1 + hits2
print(f"\n[{'PASS' if tot > 0 else 'FAIL'}] N-b mindestens ein Treffer |dx| <= 5e-4 in F1 oder F2: Treffer {tot} von {len(FS) * len(CAT) + n2}")

print("\n=== Zufallskontrollen ===")
random.seed(6241)
xs2 = [float(x) for x, _, _ in allx2]
cnt = sum(1 for _ in range(5000) if any(abs(x - z) <= 5e-4 for x in xs2 for z in [random.uniform(0.2, 0.4)]))
print(f"F2: zufaelliges Ziel in [0,2; 0,4] trifft einen der {len(xs2)} verschobenen Werte in {cnt} von 5000 Zuegen (Anteil {cnt / 5000:.4f})")
cat = [float(v) for v in CAT.values()]
b2 = float(B2)
cnt1 = 0
for _ in range(5000):
    zs = [b2 / (b2 + random.uniform(0.5, 2.0) * (1 - b2)) for _ in range(4)]
    cnt1 += any(abs(v - z) <= 5e-4 for v in cat for z in zs)
print(f"F1: vier zufaellige Faktoren f in [0,5; 2] geben einen Treffer in {cnt1} von 5000 Saetzen (Anteil {cnt1 / 5000:.4f})")

print("\n=== Zur Kenntnis (nicht im Kriterium, nachtraeglich): F1 und F2 zugleich ===")
bestk = min(((abs(x - zf(f)), n, cn, fn) for x, n, cn in allx2 for fn, f in FS.items()), key=lambda t: t[0])
nk = sum(1 for x, n, cn in allx2 for f in FS.values() if abs(x - zf(f)) <= TOL)
print(f"Kombinationen: {len(allx2) * len(FS)}, Treffer {nk}, kleinster Abstand {mp.nstr(bestk[0], 6)} ({bestk[1]}, c = {bestk[2]}, f = {bestk[3]})")
