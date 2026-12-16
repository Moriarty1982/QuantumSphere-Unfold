#!/usr/bin/env python3
# k892 (H619): Quasikristall aus Zeit und Licht – Naht-Kreuzungen der Lichtlinie.
# Vorab-Notiz: Vorab_H619_Quasikristall_Lichtlinie.md (Commit vor der Rechnung).
# Hauptrechnung in Python/mpmath; Gegenprobe in Wolfram (k892b_gegenprobe.wl).
from mpmath import mp, mpf, acos, pi, frac, floor, log

mp.dps = 40

PASS = 0
FAIL = 0
def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS {name} {detail}")
    else:
        FAIL += 1
        print(f"FAIL {name} {detail}")

# --- Setup (aus Vorbefunden) ---
tau0 = acos(mpf(-7)/11)          # cos tau0 = -7/11 (H555)
c = tau0 / (2*pi)                # c = tau0/2pi, |c| ~ 0.359781...
N = 10000
EPS = mpf(10)**(-6)
print(f"c = {mp.nstr(c, 30)}")

# --- H619a: c irrational (Niven), Rotation nie periodisch ---
# Niven: cos(2*pi*r) rational nur fuer r mit cos in {0, +-1/2, +-1}.
# -7/11 ist nicht in dieser Menge => tau0/(2*pi) irrational.
niven_cos = {mpf(0), mpf(1), mpf(-1), mpf(1)/2, mpf(-1)/2}
check("a1_niven_c_irrational", (mpf(-7)/11) not in niven_cos,
      "cos(tau0) = -7/11 nicht in Niven-Menge {0,+-1,+-1/2}")
# numerisch: CF bricht nicht ab (30 Stellen, kein Rest 0)
x = abs(c); cf = []
for i in range(30):
    a = int(floor(x)); cf.append(a)
    r = x - a
    if r < mpf(10)**(-35):
        break
    x = 1/r
check("a2_cf_nicht_abbrechend", len(cf) >= 30, f"CF(c) hat {len(cf)} Glieder: {cf[:12]}...")
# keine Periode in z bis N: x_z = {z*c} kehrt nie exakt auf 0 zurueck
periodic = any(frac(mpf(z)*c) == 0 for z in range(1, N+1))
check("a3_keine_periode_bis_N", not periodic, f"N={N}")

# --- H619b: Dreier-Satz direkt auf der Rotation: Luecken der Punktfolge {z*c} ---
def rotation_gaps(c, N):
    xs = sorted(frac(mpf(z)*c) for z in range(N))
    gaps = [xs[i+1]-xs[i] for i in range(N-1)] + [1 - xs[-1] + xs[0]]
    return xs, gaps

xs, gaps = rotation_gaps(c, N)
from collections import Counter
def qkey(g):
    return mp.nstr(g, 25)   # quantisieren gegen Rundungsrauschen
gap_counter = Counter(qkey(g) for g in gaps)
uniq_gaps = sorted(gap_counter, key=lambda g: gap_counter[g], reverse=True)
print(f"N={N} Punkte: {len(gap_counter)} verschiedene Luecken: "
      + ", ".join(f"{g} (x{gap_counter[g]})" for g in uniq_gaps))
check("b1_dreier_satz", len(gap_counter) <= 3, f"{len(gap_counter)} Luecken <= 3")

# Naht-Rueckkehr (grosse Luecken): eps-Sweep als Kontrolle
def return_distances(c, N, eps):
    xs = [frac(mpf(z)*c) for z in range(0, N+1)]
    ret = [z for z in range(0, N+1) if min(xs[z], 1-xs[z]) < eps]
    dists = [ret[i+1]-ret[i] for i in range(len(ret)-1)]
    return ret, dists

for eps in [mpf(10)**(-2), mpf(10)**(-3), mpf(10)**(-4)]:
    ret, d = return_distances(c, N, eps)
    u = sorted(set(d))
    check(f"b2_eps_{mp.nstr(eps,1)}", len(u) <= 3, f"eps={mp.nstr(eps,1)}: {len(ret)} Rueckkehrten, {len(u)} Werte {u}")

# --- H619c(i): Selbstaehnlichkeit – Abstaende = |q_j c - p_j| der CF-Naeherungsbrueche ---
def cf_convergents(x, k):
    cf = []
    xx = x
    for i in range(k):
        a = int(floor(xx)); cf.append(a)
        r = xx - a
        if r == 0:
            break
        xx = 1/r
    p0, p1 = 0, 1
    q0, q1 = 1, 0
    conv = []
    for a in cf:
        p0, p1 = p1, a*p1 + p0
        q0, q1 = q1, a*q1 + q0
        conv.append((p1, q1))
    return cf, conv

cf, conv = cf_convergents(abs(c), 20)
print(f"CF(|c|) = {cf[:15]}...")
cf_gaps = [abs(mpf(q)*abs(c) - p) for p, q in conv if q <= N]
print(f"CF-Luecken |q_j*c - p_j| (q_j <= N): {[mp.nstr(g, 8) for g in cf_gaps[-4:]]}...")
obs = sorted(mpf(s) for s in gap_counter.keys())
tol = mpf(10)**(-20)
# Dreier-Satz + Selbstaehnlichkeit: genau 3 Luecken, groesste = Summe der beiden
# kleineren, und die kleinste = ||q_k c|| mit q_k groesster CF-Nenner <= N
q_k = max(q for _, q in conv if q <= N)
L_k = abs(mpf(q_k)*abs(c) - [p for p, q in conv if q == q_k][0])
ok = (len(obs) == 3
      and abs(obs[2] - (obs[0] + obs[1])) < tol
      and abs(obs[0] - L_k) < tol)
check("c1_dreier_satz_selbstaehnlichkeit", ok,
      f"Luecken {[mp.nstr(g,12) for g in obs]}; L_k=|q_k c - p_k|, q_k={q_k}: {mp.nstr(L_k,12)}; groesste = Summe der kleineren")

# --- H619c(ii): niedrige Diskrepanz D_N ~ O(log N / N) ---
def discrepancy(c, N, nI=1000):
    xs = sorted(frac(mpf(z)*c) for z in range(N))
    D = mpf(0)
    for i in range(nI):
        a = mpf(i)/nI; b = mpf(i+1)/nI
        cnt = sum(1 for x in xs if a <= x < b)
        D = max(D, abs(mpf(cnt)/N - (b-a)))
    return D

for Nn in [1000, 10000]:
    D = discrepancy(c, Nn)
    bound = 20*log(Nn)/Nn
    print(f"N={Nn}: D_N={mp.nstr(D, 6)}, 20*log(N)/N={mp.nstr(bound, 6)}")
    check(f"c2_diskrepanz_N{Nn}", D <= bound, f"D_N={mp.nstr(D,6)} <= {mp.nstr(bound,6)}")

# --- H619c(iii): Licht + Zeit (Bezug, nicht gerechnet) ---
print("c3_bezug: Lichtlinie = Niveaulinie von theta auf a=0 (H555a, lichtartig); Windung = Zeitschritt (H573a) – nicht neu gerechnet.")

print(f"\n==== {PASS} PASS, {FAIL} FAIL ====")


**Umnummerierung (15.12.2026):** ursprünglich als H578/k851 festgeschrieben (Vorab-Commit dac52812, 11.12.2026; PR #948 gemergt). Nach dem Merge war H578/k851 auf main anderweitig belegt (v5-r90, festgeschrieben als H578/k851), daher umnummeriert auf H619/k892 (nächste freie Nummern laut Uebergabe 15.12.2026); Rechnung k578 → k892. Inhalt unverändert.
