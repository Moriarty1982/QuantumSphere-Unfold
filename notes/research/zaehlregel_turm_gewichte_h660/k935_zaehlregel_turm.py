"""k935 (Test H660): Legen die Zahlen der Kopien im Turm die Zaehlregel fuer beta_sym fest?
Vorab: Vorab_H660_Zaehlregel_Turm_Gewichte.md (Commit 9134a09). Aufruf aus diesem Ordner:
    python3 k935_zaehlregel_turm.py > k935_out.txt
Kein Urteil, nur Zahlen. Die Sortenzahl T_n kommt aus der Zaehlformel von H640 (k915, Funktion `formel`, relativ eingebunden).
Daten fuer die Wolfram-Gegenprobe: k935_daten.json."""
import os, sys, json, time, subprocess, importlib.util
import numpy as np
import mpmath as mp

HIER = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
mp.mp.dps = 40
LN2 = mp.log(2)

print("=" * 100)
print("H660 (k935): Zaehlregel aus Turm-Gewichten (OP1)")
print("=" * 100)
try:
    print("Freier Arbeitsspeicher vor dem Lauf (free -m):")
    print(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout.strip())
except OSError as ex:
    print("free nicht verfuegbar:", ex)

# ---------------------------------------------------------------- Sortenformel aus H640
spec = importlib.util.spec_from_file_location(
    "k915", os.path.join(HIER, "..", "kopien_turm_sorten_h640", "k915_kopien_turm_sorten.py"))
k915 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k915)


def sorten_skalar(k):
    """Skalarteil von k915.formel(k) (ohne das Polynom je r, das fuer grosse k zu teuer ist). k = n - 3."""
    from math import comb
    d = k - 1
    R = 2 ** d
    N_nu = k915.N_nu

    def U(dd, x):
        return sum(comb(dd, nu) * 2 ** nu * sum(x ** (2 ** (dd - nu) * N_nu(nu, v)) for v in range(3))
                   for nu in range(dd + 1))

    def E(b_kappa):
        z = 2 ** (d - b_kappa) * N_nu(b_kappa, 0)
        return z // 2

    T1 = U(d, 4)
    T2 = 3 ** k * 2 ** R
    Sp = sum(comb(d, b) * 3 ** b * U(d - b, 4 ** (2 ** (b - 1))) for b in range(1, d + 1))
    Sm = sum(comb(d, b) * 3 ** (d + 1 - b) * sum(comb(b, kap) * 2 ** kap * 4 ** E(kap) for kap in range(b + 1))
             for b in range(1, d + 1))
    summe = T1 + T2 + Sp + Sm
    assert summe % 6 ** k == 0
    return summe // 6 ** k - 1


# Kontrolle gegen k915.formel fuer kleine Stufen
for k in range(1, 6):
    assert sorten_skalar(k) == k915.formel(k)[5], k
SORTEN_EXAKT = {n: sorten_skalar(n - 3) for n in range(4, 17)}
print("Sorten T_n (H640) n = 4..8:", [SORTEN_EXAKT[n] for n in range(4, 9)])
print("Sorten T_n exakt bis n = 16; log2 T_16 =", mp.nstr(mp.log(SORTEN_EXAKT[16], 2), 25))
# Pruefung der Naeherung fuer n >= 17 an n = 12..16
for n in range(12, 17):
    R = 2 ** (n - 4)
    approx = mp.log(mp.mpf(4) ** R - 1, 2) - (n - 3) * mp.log(6, 2)
    exakt = mp.log(SORTEN_EXAKT[n], 2)
    print(f"  Naeherung log2 T_n, n = {n}: Abweichung {mp.nstr(abs(approx - exakt), 5)}")

# ---------------------------------------------------------------- Folgen (log2 N_n), None = nicht definiert
def log2_folge(name, n):
    n = int(n)
    if name == "A":
        if n < 4: return None
        R = mp.mpf(2) ** (n - 4)
        return 2 * R + mp.log(1 - mp.mpf(4) ** (-R), 2) if R < 200 else 2 * R
    if name == "B":
        if n < 4: return None
        return mp.mpf(2) ** (n - 4) * mp.log(3, 2)
    if name == "C":
        if n < 4: return None
        if n <= 16:
            return mp.log(SORTEN_EXAKT[n], 2)
        R = mp.mpf(2) ** (n - 4)
        return 2 * R - (n - 3) * mp.log(6, 2)
    if name == "D":
        if n < 1: return None
        return mp.mpf(n)
    if name == "E":
        if n < 3: return None
        return (n - 3) * mp.log(6, 2)
    if name == "F":
        if n < 4: return None
        return mp.mpf(n - 4)
    raise ValueError(name)


FOLGEN = ["A", "B", "C", "D", "E", "F"]
FOLGEN_TEXT = {"A": "Kopien 4^R-1", "B": "okt. Kopien 3^R", "C": "Sorten (H640)", "D": "Dimension 2^n",
               "E": "|Sigma_n| = 6^(n-3)", "F": "Komponenten R = 2^(n-4)"}
ZUORDNUNGEN = {"M1": 3, "M2": 0}   # n = k + versatz
FORMEN = ["F1", "F2", "F3", "F4", "F5"]
IDENTITAETEN = {("F4", "D", "M1"): "I1", ("F4", "D", "M2"): "I1", ("F4", "F", "M1"): "I2", ("F5", "B", "M1"): "I3"}


def c_area(k):
    return mp.sqrt(mp.mpf(k) * (k + 2) / 3)


def glieder(form, folge, zuord, kmax, L=None):
    """Liste (k, ln Gewicht, Flaeche in Einheiten von ln 2 * gamma). L: Funktion n -> log2 N_n (Standard: exakt).
    Rueckgabe None, wenn die Form fuer diese Folge doppelt exponentiell waechst (Divergenz)."""
    if L is None:
        L = lambda n: log2_folge(folge, n)
    v = ZUORDNUNGEN[zuord]
    out = []
    if form == "F3":
        kstern = None
        for k in range(1, kmax + 1):
            l = L(k + v)
            if l is None or l <= 0:
                continue
            if kstern is None:
                kstern = l
            out.append((k, mp.log(2), l / kstern))
        return out
    for k in range(1, kmax + 1):
        n = k + v
        l = L(n)
        if l is None:
            continue
        if form == "F1":
            out.append((k, l * LN2, c_area(k)))
        elif form == "F2":
            if l <= 0:
                continue
            out.append((k, mp.log(l), c_area(k)))
        elif form == "F4":
            l1 = L(n + 1)
            if l1 is None:
                continue
            out.append((k, (l1 - l) * LN2, c_area(k)))
        elif form == "F5":
            l1 = L(n + 1)
            if l1 is None or l <= 0:
                continue
            out.append((k, mp.log(l1 / l), c_area(k)))
    return out


DOPPELT_EXPONENTIELL = {("F1", f) for f in "ABC"} | {("F4", f) for f in "ABC"}


EM_FAELLE = []


def L_reell(folge, x):
    """log2 N als analytische Funktion von reellem n (fuer den Rest; A, B, C nur fuer n >= 17)."""
    if folge == "A": return 2 * mp.mpf(2) ** (x - 4)
    if folge == "B": return mp.mpf(2) ** (x - 4) * mp.log(3, 2)
    if folge == "C": return 2 * mp.mpf(2) ** (x - 4) - (x - 3) * mp.log(6, 2)
    if folge == "D": return x
    if folge == "E": return (x - 3) * mp.log(6, 2)
    if folge == "F": return x - 4


def glied_reell(form, folge, zuord, x, gamma):
    n = x + ZUORDNUNGEN[zuord]
    l = L_reell(folge, n)
    c = mp.sqrt(x * (x + 2) / 3)
    if form == "F1": lw = l * LN2
    elif form == "F2": lw = mp.log(l)
    elif form == "F4": lw = (L_reell(folge, n + 1) - l) * LN2
    elif form == "F5": lw = mp.log(L_reell(folge, n + 1) / l)
    else: raise ValueError(form)
    return mp.exp(lw - gamma * c * LN2)


def rest_em(form, folge, zuord, K, gamma):
    return mp.nsum(lambda x: glied_reell(form, folge, zuord, x, gamma), [K + 1, mp.inf], method="euler-maclaurin")


def summe(gl, gamma):
    s = mp.mpf(0)
    for (_, lw, a) in gl:
        s += mp.exp(lw - gamma * a * LN2)
    return s


def loese(form, folge, zuord):
    """gamma mit Summe = 1. Gibt (gamma, K, rest) oder (None, grund)."""
    if (form, folge) in DOPPELT_EXPONENTIELL:
        # Nachweis der Divergenz: fuer gamma = 1000 wachsen die Glieder ab einer Stelle
        gl = glieder(form, folge, zuord, 30)
        g = 1000
        t = [lw - g * a * LN2 for (_, lw, a) in gl]
        return None, f"divergent (Glied k={gl[-1][0]}: ln = {mp.nstr(t[-1], 6)} bei gamma = 1000, steigt)"
    # Wachstumsrate fuer Konvergenzgrenze: Gewicht ~ b^k, Flaeche ~ k/sqrt3 (F1, F2, F4, F5) bzw. a_k (F3)
    K = 4000
    gl = glieder(form, folge, zuord, K)
    if not gl:
        return None, "keine Glieder"
    lw = np.array([float(x[1]) for x in gl]); ar = np.array([float(x[2]) for x in gl])

    def s_float(g):
        with np.errstate(over="ignore", invalid="ignore"):
            e = lw - g * ar * np.log(2)
        return float(np.sum(np.exp(np.clip(e, -745, 700))))
    # Konvergenzgrenze grob: kleinstes gamma, ab dem die letzten Glieder fallen
    lo, hi = 1e-6, 200.0
    if s_float(hi) > 1:
        return None, "Summe > 1 auch bei gamma = 200"
    # finde lo mit s > 1 (oder Divergenz) per Halbierung von oben
    g = hi
    while g > 1e-3 and s_float(g) < 1:
        g /= 1.5
    if s_float(g) < 1:
        return None, "Summe < 1 fuer alle gamma > 0"
    lo = g
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if s_float(mid) > 1: lo = mid
        else: hi = mid
    g0 = 0.5 * (lo + hi)
    # Abschneiden: Glieder bis zum Rest < 1e-30 bei gamma = g0 (Pruefung: letzte 50 Glieder fallen geometrisch)
    with np.errstate(over="ignore", invalid="ignore"):
        e = lw - g0 * ar * np.log(2)
    if len(e) > 60 and np.isfinite(e[-1]) and e[-1] > e[-50]:
        return None, f"divergent am Wurzelort (gamma ~ {g0:.6f})"
    Kcut = None
    for i in range(len(e)):
        if i > 5 and e[i] == -np.inf and np.all(e[i:] == -np.inf):
            Kcut = i
            break
        if e[i] < np.log(1e-32) and np.all(np.diff(e[i:i + 40]) < 0) and i > 5:
            q = np.exp(np.max(np.diff(e[i:i + 40])))
            if np.exp(e[i]) * q / (1 - q) < 1e-32:
                Kcut = i
                break
    if Kcut is None:
        # kein Abschnitt mit Rest < 1e-32 innerhalb K = 4000: Rest analytisch (Euler-Maclaurin) ab k = 4001
        Kcut = len(gl)
        kletzt = gl[-1][0]
        f = lambda gg: summe(gl, gg) + rest_em(form, folge, zuord, kletzt, gg) - 1
        EM_FAELLE.append(f"{form}-{folge}-{zuord}")
    else:
        gl = gl[:Kcut]
        f = lambda gg: summe(gl, gg) - 1
    gm = mp.findroot(f, (mp.mpf(g0) * (1 - mp.mpf("1e-12")), mp.mpf(g0) * (1 + mp.mpf("1e-12"))),
                     solver="secant", tol=mp.mpf("1e-60"))
    return (gm, Kcut, f(gm)), None


def beta_aus(g):
    if g is None or g <= 1:
        return None
    return mp.sqrt((g - 1) / (g + 1))


BETA_SYM = None
HALB_LN3 = mp.log(3) / 2

# ---------------------------------------------------------------- Kontrollen
k0 = [(k, mp.log(2), c_area(k)) for k in range(1, 400)]
lo, hi = mp.mpf(1.5), mp.mpf(2.5)
for _ in range(140):
    mid = (lo + hi) / 2
    if summe(k0, mid) > 1: lo = mid
    else: hi = mid
GAMMA_L = (lo + hi) / 2
BETA_SYM = beta_aus(GAMMA_L)
eta = mp.findroot(lambda x: 2 * mp.e ** (-2 * x) / (1 - mp.e ** (-2 * x)) - 1, 0.5)
print()
print("Kontrollen (zaehlen nicht):")
print("gamma_L =", mp.nstr(GAMMA_L, 25))
print("beta_sym =", mp.nstr(BETA_SYM, 25))
print("K1 eta (Sum 2 e^(-2 eta k) = 1) =", mp.nstr(eta, 25), " 1/2 ln 3 =", mp.nstr(HALB_LN3, 25),
      " Abweichung", mp.nstr(abs(eta - HALB_LN3), 3))
print("halfln3 =", mp.nstr(HALB_LN3, 25))
STRENG = mp.mpf("2e-5")
FENSTER_A = (mp.mpf("0.549074"), mp.mpf("0.549784"))

# ---------------------------------------------------------------- Katalog
print()
print("Katalog: 6 Folgen x 2 Zuordnungen x 5 Formen = 60 Kombinationen")
print(f"{'Kombination':<14}{'Folge':<26}{'gamma':>24}{'beta':>24}  {'d(beta_sym)':>12} {'d(ln3/2)':>12}  Notiz")
ergebnisse = []
for form in FORMEN:
    for folge in FOLGEN:
        for zuord in ZUORDNUNGEN:
            key = (form, folge, zuord)
            res, grund = loese(form, folge, zuord)
            ident = IDENTITAETEN.get(key)
            eintrag = {"form": form, "folge": folge, "zuord": zuord, "identitaet": ident}
            if res is None:
                eintrag.update({"gamma": None, "beta": None, "grund": grund})
                print(f"{form}-{folge}-{zuord:<6}{FOLGEN_TEXT[folge]:<26}{'-':>24}{'-':>24}  {'':>12} {'':>12}  {grund}")
            else:
                g, K, rest = res
                b = beta_aus(g)
                eintrag.update({"gamma": g, "beta": b, "K": K, "rest": rest})
                if b is None:
                    eintrag["grund"] = "gamma <= 1, keine Loesung in (0, 1)"
                    print(f"{form}-{folge}-{zuord:<6}{FOLGEN_TEXT[folge]:<26}{mp.nstr(g, 18):>24}{'-':>24}  "
                          f"{'':>12} {'':>12}  gamma <= 1")
                else:
                    d1 = b - BETA_SYM; d2 = b - HALB_LN3
                    notiz = (ident or "")
                    if abs(d1) <= STRENG or abs(d2) <= STRENG: notiz += " STRENG"
                    elif FENSTER_A[0] <= b <= FENSTER_A[1]: notiz += " Fenster A"
                    eintrag.update({"d_sym": d1, "d_ln3": d2, "notiz": notiz.strip()})
                    print(f"{form}-{folge}-{zuord:<6}{FOLGEN_TEXT[folge]:<26}{mp.nstr(g, 18):>24}{mp.nstr(b, 18):>24}  "
                          f"{mp.nstr(d1, 3):>12} {mp.nstr(d2, 3):>12}  {notiz.strip()} (K={K})")
            ergebnisse.append(eintrag)

# ---------------------------------------------------------------- a: Identitaeten
print()
print("Teil a (nicht blind): Identitaeten I1 bis I3")
a_ok = True
for e in ergebnisse:
    if e["identitaet"]:
        d = abs(e["beta"] - BETA_SYM) if e["beta"] is not None else None
        ok = d is not None and d <= mp.mpf("1e-20")
        a_ok &= ok
        print(f"  {e['identitaet']} {e['form']}-{e['folge']}-{e['zuord']}: |beta - beta_sym| = {mp.nstr(d, 3)}  "
              f"{'PASS' if ok else 'FAIL'}")
# Zusatzfrage: gibt A, B oder C ohne Logarithmus auf jeder Stufe genau 2?
print("  Zusatzfrage: N_n bzw. N_{n+1}/N_n fuer A, B, C, n = 4..8:")
for f in "ABC":
    vals = [mp.mpf(2) ** log2_folge(f, n) for n in range(4, 9)]
    rat = [vals[i + 1] / vals[i] for i in range(4)]
    print(f"    {f}: N = {[mp.nstr(v, 8) for v in vals]}, Verhaeltnis = {[mp.nstr(r, 8) for r in rat]}")
print("a_identitaeten =", "PASS" if a_ok else "FAIL")
print("Rest per Euler-Maclaurin (kein Abschnitt < 1e-32 bis k = 4000):", EM_FAELLE)
for e in ergebnisse:
    if e.get("rest") is not None and abs(e["rest"]) > mp.mpf("1e-25"):
        print("  WARNUNG Rest der Wurzel:", e["form"], e["folge"], e["zuord"], mp.nstr(e["rest"], 3))

# ---------------------------------------------------------------- b: Treffer und Zufallsraten
endlich = [e for e in ergebnisse if e.get("beta") is not None and not e["identitaet"]]
treffer = [e for e in endlich if abs(e["d_sym"]) <= STRENG or abs(e["d_ln3"]) <= STRENG]
fenster = [e for e in endlich if FENSTER_A[0] <= e["beta"] <= FENSTER_A[1]]
werte = sorted({mp.nstr(e["beta"], 20) for e in endlich})
n_loc = sum(1 for w in werte if mp.mpf("0.45") <= mp.mpf(w) <= mp.mpf("0.65"))
lam = n_loc * mp.mpf("8e-5") / mp.mpf("0.20")
nt = len(treffer)
p1 = 1 - sum(mp.e ** (-lam) * lam ** j / mp.factorial(j) for j in range(nt)) if nt > 0 else mp.mpf(1)
print()
print("Teil b:")
print("kombinationen_endlich (ohne I1-I3) =", len(endlich))
print("verschiedene_werte =", len(werte))
print("n_loc =", n_loc)
print("lambda =", mp.nstr(lam, 6))
print("strenge_treffer =", nt, [f"{e['form']}-{e['folge']}-{e['zuord']}" for e in treffer])
print("fenster_A_treffer =", len(fenster), [f"{e['form']}-{e['folge']}-{e['zuord']}" for e in fenster])
print("p1 =", mp.nstr(p1, 6))
naechste = sorted(endlich, key=lambda e: min(abs(e["d_sym"]), abs(e["d_ln3"])))[:5]
print("naechste Werte (ohne I1-I3):")
for e in naechste:
    print(f"  {e['form']}-{e['folge']}-{e['zuord']}: beta = {mp.nstr(e['beta'], 15)}, "
          f"min Abstand = {mp.nstr(min(abs(e['d_sym']), abs(e['d_ln3'])), 4)}")

# ---------------------------------------------------------------- Z2 Nullmodell (float64)
print()
print("Z2 Nullmodell: 2000 Ziehungen, Saat 660, Stoerung e^u, u ~ U(-ln 2, ln 2) je Folge und Stufe")
NMAX = 4100
L_exakt = {f: np.array([np.nan if log2_folge(f, n) is None else float(min(log2_folge(f, n), mp.mpf(1e300)))
                        for n in range(NMAX + 2)]) for f in FOLGEN}
rng = np.random.default_rng(660)
kombis = [(form, folge, zuord) for form in FORMEN for folge in FOLGEN for zuord in ZUORDNUNGEN
          if (form, folge, zuord) not in IDENTITAETEN]
assert len(kombis) == 56
K_AR = np.arange(1, 4001)
C_AR = np.sqrt(K_AR * (K_AR + 2) / 3.0)
bs_f = float(BETA_SYM); hl_f = float(HALB_LN3)


def loese_float(lw, ar):
    if lw.size == 0:
        return None
    def s(g):
        with np.errstate(over="ignore", invalid="ignore"):
            return float(np.sum(np.exp(np.clip(lw - g * ar * np.log(2), -745, 700))))
    hi = 200.0
    if s(hi) > 1: return None
    g = hi
    while g > 1e-3 and s(g) < 1: g /= 1.5
    if s(g) < 1: return None
    lo = g
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if s(mid) > 1: lo = mid
        else: hi = mid
    gg = 0.5 * (lo + hi)
    with np.errstate(over="ignore", invalid="ignore"):
        e = lw - gg * ar * np.log(2)
    if len(e) > 60 and np.isfinite(e[-1]) and e[-1] > e[-50]:
        return None
    return gg


LAENGE = {}   # Zahl der Spins je Kombination im Nullmodell: letzter Spin des Abschnitts aus dem mp-Lauf + 100 (mind. 200)
for _e in ergebnisse:
    _key = (_e["form"], _e["folge"], _e["zuord"])
    if _e.get("K") is not None and _e["K"] < 3990:
        LAENGE[_key] = min(4000, max(200, _e["K"] + 103))
    else:
        LAENGE[_key] = 4000


def kombi_float(form, folge, zuord, L):
    if (form, folge) in DOPPELT_EXPONENTIELL:
        return None
    v = ZUORDNUNGEN[zuord]
    m = LAENGE[(form, folge, zuord)]
    k_ar = K_AR[:m]; c_ar = C_AR[:m]
    n = k_ar + v
    l = L[n]; l1 = L[n + 1]
    ok = ~np.isnan(l)
    if form == "F1":
        lw = l * np.log(2); ar = c_ar
    elif form == "F2":
        ok &= l > 0
        lw = np.log(np.where(l > 0, l, 1.0)); ar = c_ar
    elif form == "F3":
        ok &= l > 0
        idx = np.where(ok)[0]
        if idx.size == 0: return None
        ks = l[idx[0]]
        lw = np.full(l.shape, np.log(2)); ar = l / ks
    elif form == "F4":
        ok &= ~np.isnan(l1)
        lw = (l1 - l) * np.log(2); ar = c_ar
    elif form == "F5":
        ok &= ~np.isnan(l1) & (l > 0)
        with np.errstate(all="ignore"):
            lw = np.log(np.where(ok, l1 / np.where(l > 0, l, 1.0), 1.0)); ar = c_ar
    ok &= np.isfinite(lw)
    g = loese_float(lw[ok], ar[ok])
    if g is None or g <= 1: return None
    return np.sqrt((g - 1) / (g + 1))


# Pruefung: float64 ohne Stoerung reproduziert die mp-Werte
abw = 0.0
for (form, folge, zuord) in kombis:
    b = kombi_float(form, folge, zuord, L_exakt[folge])
    e = next(x for x in ergebnisse if (x["form"], x["folge"], x["zuord"]) == (form, folge, zuord))
    if (b is None) != (e.get("beta") is None):
        print("  Abweichung Loesbarkeit:", form, folge, zuord, b, e.get("beta"))
    elif b is not None:
        abw = max(abw, abs(b - float(e["beta"])))
print("  float64 gegen mp ohne Stoerung: max |Delta beta| =", f"{abw:.3e}")

N_Z = 2000
mit_treffer = 0
treffer_gesamt = 0
STR = 2e-5
for z in range(N_Z):
    Lz = {}
    for f in FOLGEN:
        u = rng.uniform(-np.log(2), np.log(2), size=NMAX + 2)
        Lz[f] = L_exakt[f] + u / np.log(2)
        # N = 1 (log2 = 0) bleibt nach Vorab-Regel weggelassen: Stoerung dort nicht anwenden
        Lz[f] = np.where(L_exakt[f] == 0, 0.0, Lz[f])
    t = 0
    for (form, folge, zuord) in kombis:
        b = kombi_float(form, folge, zuord, Lz[folge])
        if b is not None and (abs(b - bs_f) <= STR or abs(b - hl_f) <= STR):
            t += 1
    treffer_gesamt += t
    mit_treffer += (t > 0)
    if (z + 1) % 250 == 0:
        print(f"  ... {z + 1} Ziehungen, mit Treffer {mit_treffer}, {time.time() - T0:.0f} s", flush=True)
p2 = mit_treffer / N_Z
print("p2 =", f"{p2:.4f}", f"(Ziehungen mit >= 1 strengem Treffer: {mit_treffer} von {N_Z}; "
      f"Treffer gesamt {treffer_gesamt}, je Ziehung {treffer_gesamt / N_Z:.4f})")

# ---------------------------------------------------------------- Daten fuer Wolfram
daten = []
for e in ergebnisse:
    if e.get("beta") is None:
        continue
    gl_k = e["K"]
    daten.append({"name": f"{e['form']}_{e['folge']}_{e['zuord']}", "gamma": mp.nstr(e["gamma"], 30),
                  "beta": mp.nstr(e["beta"], 30), "K": gl_k})
with open(os.path.join(HIER, "k935_daten.json"), "w") as fh:
    json.dump({"beta_sym": mp.nstr(BETA_SYM, 30), "gamma_L": mp.nstr(GAMMA_L, 30), "werte": daten}, fh, indent=1)
print()
print("Werte fuer den Vergleich mit Wolfram (30 Stellen):")
for d in daten:
    print(f"beta_{d['name']} = {mp.nstr(mp.mpf(d['beta']), 20)}")
print()
print(f"Laufzeit {time.time() - T0:.1f} s")
