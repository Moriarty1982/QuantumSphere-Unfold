#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""k910c: Nachtrag zu H635 (nach der Rechnung k910, ohne eigenes Kriterium).

Teil 1  Unabhaengige Nachzaehlung von Teil b mit 2x2-Dichtematrizen (statt Bloch-Vektoren) und beta_sym auf
        15 Stellen (k910 rechnet mit 7 Stellen wie k855).  Zielwerte und x_A, x_S werden aus k910_out.txt gelesen.
Teil 2  Stetige Fassung der Spuren unter dem Fluss der Uhr: K(theta) = 2/(3 (1 + b_C sin 3 theta)) fuer Starts mit
        b_S = 0; Schnittpunkte der vier Frame-Spuren; der Lichtpunkt P unter allen Woertern.
Teil 3  Nachtraeglich gesehen (kein Befund): Winkel, bei dem die K-Aenderung nach G(alpha) verschwindet.
Teil 4  Grafik k910c_spuren_fluss.png.

Aufruf: python k910c_nachtrag_h635.py   (schreibt k910c_out.txt und k910c_spuren_fluss.png in diesen Ordner)
"""
import itertools
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = []


def p(s=""):
    print(s)
    OUT.append(s)


# ---------------------------------------------------------------------------------------------------------------
# Eingaben
# ---------------------------------------------------------------------------------------------------------------
BS = 0.549405640974529          # beta_sym auf 15 Stellen (Bestand, H616)
AL = np.arctan(BS)
EPS = np.arctanh(BS)
F = np.cosh(2 * EPS)

k910 = (HERE / "k910_out.txt").read_text(encoding="utf-8")
m = re.search(r"^x_A = ([0-9.]+), x_C = ([0-9.]+), x_S = ([0-9.]+)", k910, re.M)
XA, XC, XS = (float(g) for g in m.groups())
TARGETS = [float(v) for _, v in sorted(re.findall(r"^\s*T([1-6]) = .*\s= ([0-9.]+e[+-][0-9]+)\s+\(", k910, re.M))]
assert len(TARGETS) == 6, TARGETS


def grab(name):
    return float(re.search(r"^%s = ([0-9.eE+-]+)" % re.escape(name), k910, re.M).group(1))


SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]])
SZ = np.diag([1, -1]).astype(complex)


def rho_of(b):
    return 0.5 * (np.eye(2) + b[0] * SX + b[1] * SZ + b[2] * SY)


def bloch(r):
    return np.array([np.trace(r @ SX).real, np.trace(r @ SZ).real, np.trace(r @ SY).real])


def rot(t):
    return np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]], complex)


THETAS = {"alpha": AL, "pi/12": np.pi / 12, "pi/6": np.pi / 6, "pi/4": np.pi / 4, "pi/3": np.pi / 3,
          "pi/2": np.pi / 2, "2pi/3": 2 * np.pi / 3, "x_A": XA, "x_S": XS}
LETTERS = ["J", "C"] + ["G(%s)" % k for k in THETAS] + ["Psi", "H", "B"]


def channel(name, r):
    if name == "J":
        return SX @ r @ SX
    if name == "C":
        return SZ @ r @ SZ
    if name == "Psi":
        u = -rot(1.5 * 2 * np.pi / 3)
        return u @ r @ u.conj().T
    if name == "H":
        return 0.5 * (r + SX @ r @ SX)
    if name == "B":
        b = bloch(r)
        n2 = b @ b
        bc, bs = b[0] / F, b[1] / F
        sgn = -1.0 if b[2] < -1e-12 else 1.0   # bei b_y = 0 (nach H) das Vorzeichen +, wie in k910
        return rho_of(np.array([bc, bs, sgn * np.sqrt(max(0.0, n2 - bc * bc - bs * bs))]))
    u = rot(1.5 * THETAS[name[2:-1]])
    return u @ r @ u.conj().T


def koide(b):
    return np.inf if abs(1 + b[1]) < 1e-9 else 2 / (3 * (1 + b[1]))


CHI = {"R": 0.0, "M": 2 * AL, "P": np.pi / 2, "T": np.pi - 2 * AL}


def start_rho(chi):
    v = np.array([1, np.exp(1j * chi)]) / np.sqrt(2)
    return np.outer(v, v.conj())


def has_x(word):
    return any(("x_A" in l) or ("x_S" in l) for l in word)


p("=" * 100)
p("k910c / H635: Nachtrag (Nachzaehlung, stetige Spuren, Grafik); nach der Rechnung, ohne eigenes Kriterium")
p("=" * 100)
p("beta_sym = %.15f (15 Stellen), alpha = %.15f, cosh 2 eps = %.15f" % (BS, AL, F))
p("x_A = %.14f, x_S = %.14f (aus k910_out.txt); Zielwerte T1..T6 aus k910_out.txt:" % (XA, XS))
p("  " + ", ".join("T%d = %.10e" % (i + 1, t) for i, t in enumerate(TARGETS)))

# ---------------------------------------------------------------------------------------------------------------
# Teil 1: Nachzaehlung von Teil b
# ---------------------------------------------------------------------------------------------------------------
p("")
p("-" * 100)
p("Teil 1: Nachzaehlung von Teil b (2x2-Dichtematrizen, alle Woerter der Laenge 1 bis 3, vier Frame-Starts)")
p("-" * 100)
values = {}       # Schluessel: Wert auf 11 Nachkommastellen der Mantisse -> Liste (Start, Wort, Groesse, Wert)
p_max_dev = 0.0   # Lichtpunkt P: groesste Abweichung von K = 2/3 ueber alle Woerter
ENDS = {st: {} for st in CHI}   # Endpunkt (Bloch-Vektor) je Start und Wort
for st, chi in CHI.items():
    cache = {(): start_rho(chi)}
    for length in (1, 2, 3):
        for w in itertools.product(LETTERS, repeat=length):
            rp = cache[w[:-1]]
            r = channel(w[-1], rp)
            cache[w] = r
            b0, b1 = bloch(rp), bloch(r)
            ENDS[st][w] = b1
            k0, k1 = koide(b0), koide(b1)
            if st == "P":
                p_max_dev = max(p_max_dev, abs(k1 - 2 / 3))
            cand = [("|dI1|", abs(b1 @ b1 - b0 @ b0)), ("|dI2|", abs(abs(b1[2]) - abs(b0[2])))]
            if np.isfinite(k0) and np.isfinite(k1):
                cand.append(("|dI3|", abs(k1 - k0)))
            if np.isfinite(k1):
                cand.append(("|I3-2/3|", abs(k1 - 2 / 3)))
            for kind, v in cand:
                if v > 1e-9:    # groeber als in k910 (1e-12): Rundungsreste nahe K = unendlich bleiben draussen
                    values.setdefault(float("%.9e" % v), []).append((st, w, kind, v))

p("verschiedene Werte (auf 10 Stellen gleich = einmal gezaehlt): %d" % len(values))
n_real = 0
for key in sorted(values):
    lst = values[key]
    v = lst[0][3]
    for i, t in enumerate(TARGETS):
        if abs(v / t - 1) <= 0.01:
            only_x = all(has_x(e[1]) for e in lst)
            builtin = (i == 2 and only_x)
            if not builtin:
                n_real += 1
            p("  innerhalb 1 %% von T%d: v = %.9e (v/T - 1 = %+.5f), Start %s, Wort %s, Groesse %s, Vorkommen %d%s"
              % (i + 1, v, v / t - 1, lst[0][0], ".".join(lst[0][1]), lst[0][2], len(lst),
                 "  -> eingebaut (alle Vorkommen mit x_A/x_S, Ziel T3), zaehlt nicht" if builtin else ""))
p("N_real (Nachzaehlung) = %d   [k910: N_real = 0]" % n_real)

arr_all = np.array(sorted(values))
no_x = np.array(sorted(k for k, lst in values.items() if not all(has_x(e[1]) for e in lst)))
p("kleinster Wert ueberhaupt:            %.6e (%s)" % (arr_all[0], ".".join(values[arr_all[0]][0][1])))
p("kleinster Wert ohne x_A/x_S im Wort:  %.6e (Start %s, Wort %s, Groesse %s)"
  % (no_x[0], values[no_x[0]][0][0], ".".join(values[no_x[0]][0][1]), values[no_x[0]][0][2]))
p("Zahl der Werte unter 1e-2: alle %d, ohne x_A/x_S %d;  unter 1e-3: alle %d, ohne x_A/x_S %d"
  % ((arr_all < 1e-2).sum(), (no_x < 1e-2).sum(), (arr_all < 1e-3).sum(), (no_x < 1e-3).sum()))
for i, t in enumerate(TARGETS):
    j = int(np.argmin(np.abs(np.log(arr_all / t))))
    jn = int(np.argmin(np.abs(np.log(no_x / t))))
    p("  T%d = %.4e: naechster Wert %.6e (v/T - 1 = %+.4f); ohne x_A/x_S %.6e (v/T - 1 = %+.4f)"
      % (i + 1, t, arr_all[j], arr_all[j] / t - 1, no_x[jn], no_x[jn] / t - 1))
p("Hinweis: die kleinsten Werte sind Differenzen fast gleicher Terme; mit 15 statt 7 Stellen von beta_sym aendern")
p("sie sich um einige 1e-5 relativ (k910: 2.238719e-05, hier %.6e).  Fuer die Trefferzahl ohne Belang." % arr_all[0])

# ---------------------------------------------------------------------------------------------------------------
# Teil 2: stetige Spuren unter dem Fluss der Uhr
# ---------------------------------------------------------------------------------------------------------------
p("")
p("-" * 100)
p("Teil 2: stetige Spuren (folgt aus der Erhaltungstabelle von Teil a; kein neuer Befund)")
p("-" * 100)
grid = np.linspace(0, 2 * np.pi / 3, 2401)
dev = 0.0
for st, chi in CHI.items():
    r0 = start_rho(chi)
    bc0 = bloch(r0)[0]
    for th in grid[::40]:
        u = rot(1.5 * th)
        b = bloch(u @ r0 @ u.conj().T)
        d = 1 + bc0 * np.sin(3 * th)
        if abs(d) > 1e-6:
            dev = max(dev, abs(koide(b) - 2 / (3 * d)))
p("K(theta) = 2/(3 (1 + b_C sin 3 theta)) fuer Starts mit b_S = 0: groesste Abweichung von der Matrixrechnung %.1e" % dev)
p("b_C der Starts: R = 1, M = +1/gamma_L = %+.12f, P = 0, T = %+.12f" % (1 / F, -1 / F))
p("K = 2/3 fuer alle vier Starts zugleich genau bei sin 3 theta = 0, also theta = 0, pi/3, 2pi/3 (0, 60, 120 Grad).")
p("Extremwerte: R: 1/3 bei pi/6, unendlich bei pi/2;  M: %.6f bei pi/6, %.6f bei pi/2;  T: %.6f bei pi/6, %.6f bei pi/2"
  % (2 / (3 * (1 + 1 / F)), 2 / (3 * (1 - 1 / F)), 2 / (3 * (1 - 1 / F)), 2 / (3 * (1 + 1 / F))))
p("Lichtpunkt P: groesste Abweichung |K - 2/3| ueber alle %d Woerter der Laenge 1 bis 3: %.1e"
  % (len(LETTERS) + len(LETTERS) ** 2 + len(LETTERS) ** 3, p_max_dev))
for st, chi in CHI.items():
    r0 = start_rho(chi)
    ch = [l for l in LETTERS if abs(koide(bloch(channel(l, r0))) - 2 / 3) > 1e-12]
    p("  Start %s: K wird in einem Schritt geaendert durch: %s" % (st, ", ".join(ch) if ch else "keinen Kanal"))
p("")
p("Lage der vier Spuren zueinander (alle %d Woerter, Endpunkt jedes Praefixes); folgt aus Teil a, nachtraeglich gefasst:" % len(ENDS["M"]))
p("  In der Ebene (b_C, b_S) wirkt jeder Kanal linear und unabhaengig von b_y:")
p("  J = diag(1, -1), C = diag(-1, 1), G(theta) = Drehung um 3 theta, H = diag(1, 0), B = 1/gamma_L mal Eins.")
p("  Die vier Frames starten auf einer Geraden durch den Lichtpunkt: (b_C, b_S) = s_F (1, 0) mit s_R = 1, s_M = 1/gamma_L,")
p("  s_P = 0, s_T = -1/gamma_L (1/gamma_L = %.12f).  Also ist die Spur jedes Frames die R-Spur mal s_F:" % (1 / F))
SF = {"R": 1.0, "M": 1 / F, "P": 0.0, "T": -1 / F}
for st in ["M", "P", "T"]:
    d = max(max(abs(ENDS[st][w][0] - SF[st] * ENDS["R"][w][0]), abs(ENDS[st][w][1] - SF[st] * ENDS["R"][w][1])) for w in ENDS["R"])
    p("    Start %s: groesste Abweichung von (b_C, b_S) = s_F (b_C, b_S)_R ueber alle Woerter: %.1e" % (st, d))
d_mt = max(np.max(np.abs(ENDS["T"][w] - ENDS["M"][w] * np.array([-1, -1, 1]))) for w in ENDS["M"])
p("  T-Spur = M-Spur, um die b_y-Achse halb gedreht (das ist der Kanal G(pi/3), er vertauscht mit allen Kanaelen):")
p("    groesste Abweichung im vollen Bloch-Vektor ueber alle Woerter: %.1e" % d_mt)
dk = 0.0
nk = 0
for w in ENDS["R"]:
    kr = koide(ENDS["R"][w])
    if not np.isfinite(kr):
        continue
    for st in ["M", "P", "T"]:
        kf = koide(ENDS[st][w])
        dk = max(dk, abs((1 / kf - 1.5) - SF[st] * (1 / kr - 1.5)))
    nk += 1
p("  Fuer K heisst das (1/K - 3/2 = (3/2) b_S):  1/K_F - 3/2 = s_F (1/K_R - 3/2) an jedem Schritt;")
p("    groesste Abweichung ueber %d Woerter mit endlichem K_R: %.1e" % (nk, dk))
p("  Folge: alle vier Spuren haben K = 2/3 genau dort, wo die R-Spur b_S = 0 hat; der Unterschied der Spuren ist")
p("  allein der Massstab s_F, und der ist die Lage der Frames auf dem Meridian (H582), also beta_sym.  Der Vergleich")
p("  der Spuren gibt deshalb keine neue Gleichung, er gibt 1/gamma_L zurueck.")
r_h = channel("H", start_rho(CHI["M"]))
for th_name in ("alpha", "pi/6", "x_A"):
    u = rot(1.5 * THETAS[th_name])
    p("  M, erst H, dann G(%s): K = %.9f (K - 2/3 = %+.3e)" % (th_name, koide(bloch(u @ r_h @ u.conj().T)),
                                                              koide(bloch(u @ r_h @ u.conj().T)) - 2 / 3))

# ---------------------------------------------------------------------------------------------------------------
# Teil 3: nachtraeglich gesehen
# ---------------------------------------------------------------------------------------------------------------
p("")
p("-" * 100)
p("Teil 3: nachtraeglich gesehen, kein Befund")
p("-" * 100)
x0 = 2 * (np.pi / 6 - AL)
p("3 alpha = %.6f Grad (ein Viertelkreis waere 90), cos 3 alpha = %.10f" % (np.degrees(3 * AL), np.cos(3 * AL)))
p("Nach G(alpha) liegt ein Frame fast auf der b_S-Achse; ein weiterer Fluss um x laesst K genau dann unveraendert,")
p("wenn x = x0 = 2 (pi/6 - alpha) = %.10f." % x0)
p("  x_S/x0 - 1 = %+.5f, x_C/x0 - 1 = %+.5f, x_A/x0 - 1 = %+.5f  (keine Uebereinstimmung; x_A ist auf 1e-8 relativ bekannt)"
  % (XS / x0 - 1, XC / x0 - 1, XA / x0 - 1))
p("Das erklaert, warum die kleinsten Werte aus Teil b alle Woerter der Form G(alpha)...G(x) sind.")

p("")
p("Mittel ueber einen Umlauf der Uhr (theta von 0 bis 2pi/3, Drehung um 2pi); folgt aus Teil a, nicht geprueft gegen den Bestand:")
ths = np.linspace(0, 2 * np.pi / 3, 6001)[:-1]
for st, chi in list(CHI.items()) + [("Ktr", None)]:
    r0 = start_rho(chi) if chi is not None else rho_of(np.array([0.36, 0.48, 0.80]))
    b0 = bloch(r0)
    w0 = []
    kk = []
    for t_ in ths:
        u = rot(1.5 * t_)
        bb = bloch(u @ r0 @ u.conj().T)
        w0.append((1 + bb[1]) / 2)
        kk.append(2 / (3 * (1 + bb[1])))
    w0m, km = float(np.mean(w0)), float(np.mean(kk))
    rr = np.hypot(b0[0], b0[1])
    kform = 2 / (3 * np.sqrt(1 - rr ** 2)) if rr < 1 - 1e-9 else np.inf
    p("  Start %-3s: Mittel von w0 = %.12f, daraus 1/(3 <w0>) = %.12f;  Mittel von K = %s (Formel 2/(3 sqrt(1 - b_C^2 - b_S^2)) = %s)"
      % (st, w0m, 1 / (3 * w0m), ("%.9f" % km) if rr < 1 - 1e-9 else "divergiert", ("%.9f" % kform) if np.isfinite(kform) else "unendlich"))
p("Das Mittel des Gewichts w0 ueber einen Umlauf ist fuer jeden Start 1/2 (also 1/(3 <w0>) = 2/3); das Mittel von K selbst")
p("ist 2/(3 b3) fuer reine Zustaende und nur am Lichtpunkt 2/3.  Welches Mittel eine Masse liest, sagt der Bestand nicht.")

# ---------------------------------------------------------------------------------------------------------------
# Teil 4: Grafik
# ---------------------------------------------------------------------------------------------------------------
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

plt.rcParams.update({
    "font.size": 11, "axes.titlesize": 11, "axes.labelsize": 11, "legend.fontsize": 10,
    "xtick.labelsize": 9, "ytick.labelsize": 9, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlelocation": "left", "legend.frameon": False, "savefig.dpi": 200,
})
COL = {"R": "#0072B2", "M": "#D55E00", "P": "#009E73", "T": "#CC79A7"}
TXT = {"R": "#005A8C", "M": "#A84A00", "P": "#00705A", "T": "#9A3F74"}       # dunklere Toene fuer Schrift
MRK = {"R": "o", "M": "s", "P": "^", "T": "D"}
LST = {"R": "-", "M": "--", "P": ":", "T": "-."}
BC0 = {"R": 1.0, "M": 1 / F, "P": 0.0, "T": -1 / F}
BY0 = {"R": 0.0, "M": np.sqrt(1 - 1 / F ** 2), "P": 1.0, "T": np.sqrt(1 - 1 / F ** 2)}
GREY = "#6B6B6B"
DE = matplotlib.ticker.FuncFormatter(lambda v, _pos: ("%.1f" % v).replace(".", ",").replace("-", "−"))

fig, axs = plt.subplots(2, 2, figsize=(10.5, 9.6), layout="constrained")
(axa, axb), (axc, axd) = axs

# --- a: Draufsicht, Fluss der Uhr
th = np.linspace(0, np.pi / 3, 400)
axa.axhline(0, color=GREY, lw=1.0, zorder=1)
for st in ("R", "M", "T"):
    x = BC0[st] * np.cos(3 * th)
    y = BC0[st] * np.sin(3 * th)
    axa.plot(x, y, color=COL[st], ls=LST[st], lw=2.0, zorder=2)
    k = 200
    axa.annotate("", xy=(x[k + 6], y[k + 6]), xytext=(x[k], y[k]),
                 arrowprops=dict(arrowstyle="-|>", color=COL[st], lw=2.0), zorder=3)
    axa.plot([x[0]], [y[0]], marker=MRK[st], ms=10, mfc="white", mec=COL[st], mew=2.0, zorder=4)
    axa.plot([x[-1]], [y[-1]], marker=MRK[st], ms=6, color=COL[st], zorder=5)
axa.plot([0], [0], marker=MRK["P"], ms=10, mfc="white", mec=COL["P"], mew=2.0, zorder=4)
for name, lab, dx, dy in (("pi/12", "θ = π/12", 0.06, 0.05), ("pi/4", "π/4", -0.20, 0.05)):
    t = THETAS[name]
    axa.plot([np.cos(3 * t)], [np.sin(3 * t)], marker="o", ms=4.5, color=COL["R"], zorder=5)
    axa.text(np.cos(3 * t) + dx, np.sin(3 * t) + dy, lab, color=TXT["R"], fontsize=10, ha="left", va="center")
axa.plot([0.0], [1.0], marker="o", ms=4.5, color=COL["R"], zorder=5)
axa.annotate("π/6", xy=(0.0, 1.0), xytext=(-0.30, 1.24), color=TXT["R"], fontsize=10, ha="right", va="center",
             arrowprops=dict(arrowstyle="-", color=TXT["R"], lw=0.8, shrinkB=3))
axa.plot([np.cos(3 * AL)], [np.sin(3 * AL)], marker="x", ms=7, mew=2, color=COL["R"], zorder=6)
axa.annotate("α (Drehung 86,4°)", xy=(np.cos(3 * AL), np.sin(3 * AL)), xytext=(0.30, 1.24), color=TXT["R"],
             fontsize=10, ha="left", va="center", arrowprops=dict(arrowstyle="-", color=TXT["R"], lw=0.8, shrinkB=4))
axa.text(1.06, -0.10, "R", color=TXT["R"], fontweight="bold", ha="left", va="top")
axa.text(-1.06, -0.10, "R nach π/3", color=TXT["R"], fontsize=10, ha="left", va="top")
axa.text(1 / F + 0.10, 0.06, "M", color=TXT["M"], fontweight="bold", ha="left", va="bottom")
axa.text(-1 / F - 0.10, 0.06, "T", color=TXT["T"], fontweight="bold", ha="right", va="bottom")
axa.text(0.0, 0.11, "P ruht", color=TXT["P"], fontweight="bold", ha="center", va="bottom")
axa.text(0.0, -0.80, "auf der waagrechten Linie ($b_S$ = 0) ist K = ⅔", color=GREY, fontsize=10, ha="center",
         va="center")
axa.set_aspect("equal")
axa.set_xlim(-1.3, 1.3)
axa.set_ylim(-1.0, 1.42)
axa.set_xlabel("$b_C$")
axa.set_ylabel("$b_S$")
axa.xaxis.set_major_formatter(DE)
axa.yaxis.set_major_formatter(DE)
axa.set_title("a  Fluss der Uhr G(θ) von 0 bis π/3, Draufsicht: eine Spur\n    in vier Maßstäben (R 1, M 1/γ$_L$, P 0, T −1/γ$_L$)")

# --- b: K entlang des Flusses
thd = np.linspace(0, 120, 2401)
for st in ("R", "M", "T", "P"):
    with np.errstate(divide="ignore"):
        kk = 2 / (3 * (1 + BC0[st] * np.sin(np.radians(3 * thd))))
    kk[(kk > 1.75) | (kk < 0)] = np.nan
    axb.plot(thd, kk, color=COL[st], ls=LST[st], lw=2.0, zorder=3)
for xx in (0, 60, 120):
    axb.plot([xx], [2 / 3], marker="o", ms=9, mfc="none", mec="black", mew=1.5, zorder=6, clip_on=False)
axb.axvline(np.degrees(AL), color=GREY, lw=0.8, ls=(0, (2, 2)), zorder=1)
axb.text(np.degrees(AL) - 1.2, 1.56, "α", color=GREY, fontsize=10, ha="right", va="center")
axb.text(32, 0.30, "R", color=TXT["R"], fontweight="bold", ha="left", va="center")
axb.text(15, 0.585, "M", color=TXT["M"], fontweight="bold", ha="center", va="center")
axb.text(11.5, 1.17, "T", color=TXT["T"], fontweight="bold", ha="right", va="center")
axb.text(93, 0.625, "P bleibt bei ⅔", color=TXT["P"], fontweight="bold", ha="center", va="top")
axb.text(90, 1.59, "R → ∞\nbei π/2", color=TXT["R"], fontsize=10, ha="center", va="center")
axb.annotate("alle vier\nSpuren treffen\nsich bei ⅔", xy=(59.4, 2 / 3 + 0.045), xytext=(50, 1.47),
             fontsize=10, ha="center", va="bottom", arrowprops=dict(arrowstyle="-", color="black", lw=0.8))
axb.set_xticks([0, 15, 30, 45, 60, 90, 120])
axb.set_xticklabels(["0", "π/12", "π/6", "π/4", "π/3", "π/2", "2π/3"])
axb.set_yticks([1 / 3, 0.5, 2 / 3, 1.0, 4 / 3, 1.6])
axb.set_yticklabels(["⅓", "0,5", "⅔", "1,0", "1,33", "1,6"])
axb.set_xlim(0, 120)
axb.set_ylim(0.25, 1.72)
axb.grid(axis="y", color="#DDDDDD", lw=0.6, zorder=0)
axb.set_xlabel("Flusswinkel θ")
axb.set_ylabel("K = 2/(3(1 + $b_S$))")
axb.set_title("b  K entlang des Flusses der Uhr:\n    nur der Fluss bewegt K, außer am Lichtpunkt")

# --- c: Seitenansicht, Schub und HC-Schritt
tt = np.linspace(0, np.pi, 300)
axc.plot(np.cos(tt), np.sin(tt), color="#BBBBBB", lw=1.0, zorder=1)
axc.axhline(0, color="#BBBBBB", lw=1.0, zorder=1)
for st in ("R", "M", "T", "P"):
    b0 = np.array([BC0[st], BY0[st]])
    b1 = np.array([b0[0] / F, np.sqrt(1 - (b0[0] / F) ** 2)])
    if st != "P":
        axc.annotate("", xy=b1, xytext=b0, arrowprops=dict(arrowstyle="-|>", color=COL[st], lw=2.0,
                                                           shrinkA=5, shrinkB=2), zorder=3)
    if st != "R":
        axc.annotate("", xy=(b0[0], 0.0), xytext=b0, arrowprops=dict(arrowstyle="-|>", color=COL[st], lw=1.4,
                                                                    ls=(0, (4, 3)), shrinkA=5, shrinkB=2), zorder=2)
        axc.plot([b0[0]], [0], marker=MRK[st], ms=5, color=COL[st], zorder=4)
    axc.plot([b0[0]], [b0[1]], marker=MRK[st], ms=10, mfc="white", mec=COL[st], mew=2.0, zorder=5)
axc.text(1.07, 0.02, "R", color=TXT["R"], fontweight="bold", ha="left", va="bottom")
axc.text(1 / F + 0.09, BY0["M"] + 0.04, "M", color=TXT["M"], fontweight="bold", ha="left", va="center")
axc.text(-1 / F - 0.09, BY0["T"] + 0.04, "T", color=TXT["T"], fontweight="bold", ha="right", va="center")
axc.text(0.0, 1.09, "P", color=TXT["P"], fontweight="bold", ha="center", va="bottom")
axc.plot([], [], color="black", lw=2.0, label="Schub B (Höhe wächst)")
axc.plot([], [], color="black", lw=1.4, ls=(0, (4, 3)), label="HC-Schritt H (Höhe und Reinheit fallen)")
axc.legend(loc="upper center", bbox_to_anchor=(0.5, -0.20), ncols=1)
axc.set_aspect("equal")
axc.set_xlim(-1.3, 1.3)
axc.set_ylim(-0.18, 1.28)
axc.set_xlabel("$b_C$")
axc.set_ylabel("$b_y$ (Höhe $b_3$ = |$b_y$|)")
axc.xaxis.set_major_formatter(DE)
axc.yaxis.set_major_formatter(DE)
axc.set_title("c  Schub und HC-Schritt, Seitenansicht:\n    $b_S$ bleibt 0, also K = ⅔ auf jedem Schritt")

# --- d: Lepton-Spur
ph_tree_im = np.pi / 12
ph_c, k_c = grab("d_phase_C"), grab("d_K_C")
ph_m, k_m = grab("d_phase_M"), grab("d_K_M")
xc, xs = grab("d_x_C"), grab("d_x_S")
im_x = np.array([0.0, ph_c - ph_tree_im, ph_m - ph_tree_im])
im_y = np.array([0.0, k_c - 2 / 3, k_m - 2 / 3]) * 1e4
re_x = np.array([0.0, -XA, -xc, -xs])
re_y = np.zeros(4)
IMC, REC = "#222222", "#8C5A00"
axd.axhline(0, color="#BBBBBB", lw=1.0, zorder=1)
axd.plot(im_x, im_y, color=IMC, lw=1.8, marker="o", ms=7, zorder=4, label="Im-Sektor (geladene Leptonen)")
axd.plot(re_x, re_y, color=REC, lw=1.8, ls="--", marker="s", ms=8, mfc="white", mew=1.8, zorder=3,
         label="Re-Sektor (Neutrinos): K = ⅔ an jeder Station")
axd.annotate("Baum (beide Sektoren)", xy=(0, 0), xytext=(-0.0015, 0.78), fontsize=10, ha="right", va="center",
             arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8, shrinkB=5))
axd.annotate("Kern allein\nK − ⅔ = −4,66·10⁻⁴", xy=(im_x[1], im_y[1]), xytext=(-0.030, -4.3), fontsize=10,
             color=IMC, ha="left", va="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8, shrinkB=5))
axd.annotate("volle Matrix (Kern + Störung)\nK − ⅔ = −2,2·10⁻⁶", xy=(im_x[2], im_y[2]), xytext=(-0.0365, -1.05),
             fontsize=10, color=IMC, ha="left", va="center",
             arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8, shrinkB=5))
axd.annotate("Re-Sektor: Stellung $x_A$,\nlinks daneben $x_C$ und $x_S$", xy=(re_x[1], 0.0), xytext=(-0.0375, 0.78),
             fontsize=10, color=REC, ha="left", va="center",
             arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8, shrinkB=6))
axd.set_xlim(-0.047, 0.004)
axd.set_ylim(-5.4, 1.5)
axd.set_xticks([-0.04, -0.03, -0.02, -0.01, 0.0])
axd.set_xticklabels(["−0,04", "−0,03", "−0,02", "−0,01", "0"])
axd.set_yticks([-5, -4, -3, -2, -1, 0, 1])
axd.set_yticklabels(["−5", "−4", "−3", "−2", "−1", "0", "1"])
axd.set_xlabel("Phase minus Baumwert (rad)")
axd.set_ylabel("(K − ⅔) · 10⁴")
axd.legend(loc="upper center", bbox_to_anchor=(0.5, -0.20), ncols=1)
axd.set_title("d  Lepton-Spur in den zwei Sektoren:\n    im Im-Sektor fällt K mit dem Kern, die Störung holt es zurück")

fig.suptitle("H635 / k910c: Wo bleibt K = ⅔ erhalten? Spuren der vier Frames R, M, P, T und der Lepton-Sektoren",
             fontsize=12, x=0.01, ha="left")
png = HERE / "k910c_spuren_fluss.png"
fig.savefig(png)
p("")
p("Grafik: %s" % png.name)

(HERE / "k910c_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
