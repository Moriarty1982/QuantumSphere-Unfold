"""k907 (Test H632): Mehrere beta_sym -- sieht m_W den Zaehlwert und m_tau (H102) den Wandwert?  Vorab_H632_Mehrere_Beta.md.

Aufruf (beliebiger Ort): python3 -B k907_test_h632.py   (schreibt k907_out.txt neben dieses Skript und auf stdout)

Modellfunktionen aus k525_modell (relativ importiert). k527_beta_gesucht.py wird NICHT importiert (braucht torch, rechnet und
schreibt beim Import); seine Messwerte DATA und S13_DATA werden per ast aus dem Quelltext gelesen, die Umrechnung
Omega_m -> sin^2 theta_12 = Omega_m/(1 - S13_DATA) ist wie dort.  Nur Zahlen und PASS/FAIL nach Wortlaut, kein Urteil.
"""
import ast
import itertools
import math
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
RES = HERE.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(RES / "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M  # noqa: E402
from scipy.optimize import brentq, minimize_scalar  # noqa: E402

OUT = []


def P(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s)


def head(t):
    P("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


# ---------------------------------------------------------------------------------------------- Messwerte aus k527
tree = ast.parse((RES / "abhaengigkeitsnetz_k526" / "k527_beta_gesucht.py").read_text(encoding="utf-8"))
env = {"math": math}
for node in tree.body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ("S13_DATA", "DATA"):
        exec(compile(ast.Module([node], []), "k527", "exec"), env)
S13_DATA = env["S13_DATA"]
# (Label, Registerzeile, Messwert, sigma); sin^2 th12 laeuft in k527 ueber H96 mit Umrechnung = Zeile H9
DATA = {}
for lab, row, val, sig, conv in env["DATA"]:
    r = "H9 sin²θ₁₂" if conv is not None else row
    DATA.setdefault(r, []).append((lab, val, sig))
H15, H102, OM, S12 = "H15 m_W [GeV]", "H102 m_τ [MeV]", "H96 Ω_m", "H9 sin²θ₁₂"

BZ, BW, BS = 0.5494056410, 0.5 * math.log(3), 0.5494175091
VAL = {"Z": BZ, "W": BW, "S": BS}


def h102_wide(beta):
    """H102 wie k525.h102, aber mit breiterem Suchintervall (nur fuer die uebertragenen Varianten)."""
    th = (math.pi / 4 - M.gamma_M(beta) / 2) / 3
    f = lambda r: M.ratios_k224(r, th)[0] - M.P0["me"] / M.P0["mmu"]
    grid = [0.05 + i * 0.001 for i in range(1500)]
    roots = [brentq(f, a, b, xtol=1e-16) for a, b in zip(grid, grid[1:]) if f(a) * f(b) < 0]
    if not roots:
        return None, None
    r = min(roots, key=lambda x: abs(x - 0.5))
    return M.ratios_k224(r, th)[2] * M.P0["mmu"], r


def model(row, beta):
    if row == H15:
        g = M.gamma_L(beta)
        return M.P0["mZ"] * g / math.sqrt(1 + g * g)
    if row == H102:
        p = dict(M.P0); p["beta"] = beta
        return M.h102(p)
    if row == OM:
        return beta ** 2
    if row == S12:
        return beta ** 2 / (1 - S13_DATA)
    raise KeyError(row)


def z(row, beta, k=0):
    _, val, sig = DATA[row][k]
    return (model(row, beta) - val) / sig


import subprocess  # noqa: E402
P("k907  Test H632: mehrere beta_sym")
P("Speicher vor dem Lauf (free -m):")
P(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout.rstrip())
P(f"beta_Z = {BZ:.10f}\nbeta_W = {BW:.10f}\nbeta_S = {BS:.10f}\nS13_DATA (k527) = {S13_DATA}")
for r, l in DATA.items():
    for lab, val, sig in l:
        P(f"Messwert: {r:18s} {lab:34s} {val} +- {sig:.7f}")
# Kontrolle: model() gegen k525.rows am Registerpunkt
rows0 = M.rows(M.P0)
P("Kontrolle model() gegen k525.rows am Registerpunkt:",
  ", ".join(f"{r}: {model(r, BZ) - rows0[r]:.1e}" for r in (H15, H102, OM)),
  f"; H9 (k525 nutzt S13_H9 = {M.S13_H9}): {model(S12, BZ) - rows0[S12]:.2e}")

# ---------------------------------------------------------------------------------------------- Teil a
head("Teil a: m_W und m_tau(H102)")
P("Kontrolle gegen k527_out.txt: verlangte beta")
for r in (H15, H102):
    lab, val, sig = DATA[r][0]
    b = brentq(lambda x: model(r, x) - val, 0.50, 0.60, xtol=1e-15)
    h = 1e-6
    sb = sig / abs((model(r, b + h) - model(r, b - h)) / (2 * h))
    tag = "mW" if r == H15 else "mtau"
    P(f"beta_req_{tag} = {b:.12f}")
    P(f"sbeta_{tag} = {sb:.12f}")
    P(f"  ({lab}: k527 gibt {'0.549429 +- 0.000182' if r == H15 else '0.549257 +- 0.000065'})")
for n, b in VAL.items():
    P(f"mW_{n} = {model(H15, b):.12f}")
    P(f"mtau_{n} = {model(H102, b):.12f}")
    P(f"z_mW_{n} = {z(H15, b):.12f}")
    P(f"z_mtau_{n} = {z(H102, b):.12f}")
SETA = {"E_Z": (BZ, BZ), "E_W": (BW, BW), "S": (BZ, BW), "Sbar": (BW, BZ), "E_S(beta_S, Zusatz)": (BS, BS)}
chiA = {}
P(f"\n{'Stellung':22s} {'m_W [GeV]':>15s} {'m_tau [MeV]':>15s} {'z_W':>9s} {'z_tau':>9s} {'chi2':>9s}")
for n, (bw, bt) in SETA.items():
    chiA[n] = z(H15, bw) ** 2 + z(H102, bt) ** 2
    P(f"{n:22s} {model(H15, bw):15.8f} {model(H102, bt):15.8f} {z(H15, bw):+9.4f} {z(H102, bt):+9.4f} {chiA[n]:9.4f}")
for n in ("E_Z", "E_W", "S", "Sbar"):
    P(f"chi2a_{n} = {chiA[n]:.12f}")
diffa = min(chiA["E_Z"], chiA["E_W"]) - chiA["S"]
P(f"diff_a = {diffa:.12f}   (chi2(bester Einzelwert aus E_Z, E_W) - chi2(S); Schwelle >= 4)")
free = minimize_scalar(lambda b: z(H15, b) ** 2 + z(H102, b) ** 2, bounds=(0.545, 0.554), method="bounded", options={"xatol": 1e-12})
P(f"Zusatz (kein Kriterium): bester freier Einzelwert beta = {free.x:.8f}, chi2 = {free.fun:.4f}; gegen E_S: diff = {chiA['E_S(beta_S, Zusatz)'] - chiA['S']:.4f}")

# ---------------------------------------------------------------------------------------------- Teil b
head("Teil b: welche Register-Zeilen haengen an beta (maschinell, alle Zeilen aus k525.rows)")
pz = dict(M.P0); pz["beta"] = BZ
pw = dict(M.P0); pw["beta"] = BW
rz, rw = M.rows(pz), M.rows(pw)
h = 1e-5
pp = dict(M.P0); pp["beta"] = BZ + h
pm = dict(M.P0); pm["beta"] = BZ - h
rp, rm = M.rows(pp), M.rows(pm)
dep = []
for k in rz:
    d = (rp[k] - rm[k]) / (2 * h)
    rel = abs(rw[k] - rz[k]) / abs(rz[k])
    flag = rel >= 1e-9
    if flag:
        dep.append(k)
    P(f"  {k:30s} d/dbeta = {d:+.6e}  rel. Aenderung Z->W = {rel:.3e}  -> {'beta-abhaengig' if flag else 'unabhaengig'}")
P("Registerzeilen ohne k525-Zahlenzeile: H227-ordering, H42-s23, H46-s23, H125-sign-delta, H112-equality, H105-area-steps.")
P("  H227-ordering, H125: keine beta-Abhaengigkeit (Register-Abhaengigkeiten H227, H125). H105: 4 ln2 l_P^2, kein beta.")
P("  H112-equality: sin^2th12 cos^2th13 - Omega_m = beta(H9)^2 - beta(H96)^2: identisch 0 bei EINEM Wert; bei getrennter Zuordnung != 0.")
P("  H42-s23, H46-s23: Maske mit eps = artanh(beta) (Register: H42/H46 'set'); Registerwert ist eine Schranke <= 0,54 bzw. ein Fenster")
P("  [0,49; 0,50], kein Punktwert. Rasterrechnung k722c (Bestand): sin^2th23 in [0,4913; 0,4975] (beta_W) und [0,4908; 0,4975] (beta_Z),")
P("  Trefferzahl gitterabhaengig. -> eps-abhaengig, ohne Punktwert/Messfehler-Zug: aufgelistet, NICHT im chi2.")
ROWS = [H15, H102, OM, S12]
assert set(dep) == set(ROWS), dep

head("Teil b: Merkmale (aus dem Code von k525_modell abgelesen)")
FEAT = {
    H15: ("gamma_L", "EW/Kosmo", False, "rows(): p['mZ']*gl/sqrt(1+gl^2), gl = gamma_L(beta) = (1+b^2)/(1-b^2); elektroschwach; kein artanh im Code"),
    H102: ("gamma_M", "Lepton", False, "h102(): th = (pi/4 - gamma_M(beta)/2)/3, beta nur ueber gamma_M; tau-Masse; kein artanh"),
    OM: ("beta", "EW/Kosmo", False, "rows(): beta**2; kosmologisch; kein artanh"),
    S12: ("beta", "Lepton", False, "rows(): beta**2/(1 - S13_H9*f13); Lepton-Mischungswinkel; kein artanh"),
    "H42/H46 (ohne chi2)": ("beta", "Lepton", True, "Maske: eps = artanh(beta) (k105/k722c)"),
    "H112 (ohne chi2)": ("beta", "gemischt (H9 Lepton, H96 Kosmo): nicht eindeutig", False, "Differenz zweier Stellen; kein eigener Messwert (waere Doppelzaehlung H9/H96)"),
}
for k, (k1, k2, k3, why) in FEAT.items():
    P(f"  {k:22s} K1 = {k1:8s} K2 = {k2:10s} K3 = {'ja' if k3 else 'nein'} | {why}")
P("Nicht eindeutig: K3 fuer H15 und H102, denn mathematisch ist gamma_L = cosh(2 artanh beta) (Register: gamma_L = cosh(2 eta_M)).")
P("  Der Code rechnet ohne artanh -> Lesart K3 (Code) = nein; Zweitlesart K3' = ja fuer H15 und H102. Beide werden gerechnet.")

RULES = {
    "R1 (nur-gamma_M -> Wand)": {H102},
    "R2 (Lepton -> Wand)": {H102, S12},
    "R3 (Rapiditaet -> Wand, Code)": set(),
    "R3' (Rapiditaet, gamma_L = cosh 2eta mitgezaehlt)": {H15, H102},
}


def chi(assign, sel):
    """assign: Menge der Zeilen mit Wandwert; sel: Liste (Zeile, Index der Messung)."""
    return sum(z(r, BW if r in assign else BZ, k) ** 2 for r, k in sel)


def idx(r, key):
    return next(i for i, (lab, *_) in enumerate(DATA[r]) if key in lab)


SELS = {
    "P (eine Messung je Zeile: DESI, JUNO; wie k525/k526)": [(H15, 0), (H102, 0), (OM, idx(OM, "DESI")), (S12, idx(S12, "JUNO"))],
    "V1 (DESI, NuFIT)": [(H15, 0), (H102, 0), (OM, idx(OM, "DESI")), (S12, idx(S12, "NuFIT"))],
    "V2 (Planck, JUNO)": [(H15, 0), (H102, 0), (OM, idx(OM, "Planck")), (S12, idx(S12, "JUNO"))],
    "V3 (Planck, NuFIT)": [(H15, 0), (H102, 0), (OM, idx(OM, "Planck")), (S12, idx(S12, "NuFIT"))],
    "V4 (alle sechs Messungen aus k527)": [(r, k) for r in ROWS for k in range(len(DATA[r]))],
}

head("Teil b: z je Zeile und Messung unter beta_Z / beta_W")
for r in ROWS:
    for k, (lab, val, sig) in enumerate(DATA[r]):
        P(f"  {r:18s} {lab:34s} z(Z) = {z(r, BZ, k):+9.4f}  z(W) = {z(r, BW, k):+9.4f}  d|z| (W-Z) = {abs(z(r, BW, k)) - abs(z(r, BZ, k)):+.4f}")
tags = {H15: "mW", H102: "mtau", OM: "Om", S12: "s12"}
for r in (OM, S12):
    for n in ("Z", "W"):
        P(f"val_{tags[r]}_{n} = {model(r, VAL[n]):.12f}")
        key = "DESI" if r == OM else "JUNO"
        P(f"z_{tags[r]}_{n} = {z(r, VAL[n], idx(r, key)):.12f}")

head("Teil b: chi2 je Regel; (i) m_W Zaehlwert und m_tau Wandwert, (ii) Differenz >= 4, (iii) keine Zeile um mehr als 1 in |z| schlechter")
RES_B = {}
rtag = dict(zip(RULES, ["R1", "R2", "R3", "R3s"]))
for sn, sel in SELS.items():
    ez, ew = chi(set(), sel), chi(set(ROWS), sel)
    st = sn.split()[0]
    P(f"\nDatensatz {sn}")
    P(f"chi2b_{st}_E_Z = {ez:.12f}")
    P(f"chi2b_{st}_E_W = {ew:.12f}")
    for rn, a in RULES.items():
        c = chi(a, sel)
        d = min(ez, ew) - c
        i = (H15 not in a) and (H102 in a)
        worst = max(abs(z(r, BW if r in a else BZ, k)) - abs(z(r, BZ, k)) for r, k in sel)
        ii, iii = d >= 4, worst <= 1
        RES_B[(st, rn)] = (c, d, i, ii, iii, worst)
        P(f"chi2b_{st}_{rtag[rn]} = {c:.12f}")
        P(f"  {rn:50s} Differenz = {d:+.4f}; (i) {'PASS' if i else 'FAIL'}  (ii) {'PASS' if ii else 'FAIL'}  (iii) {'PASS' if iii else 'FAIL'} (groesste Verschlechterung {worst:+.4f})")
    P(f"  H112-Wert je Regel (b_H9^2 - b_H96^2): " + ", ".join(
        f"{rtag[rn]}: {(BW if S12 in a else BZ) ** 2 - (BW if OM in a else BZ) ** 2:+.3e}" for rn, a in RULES.items()))

# ---------------------------------------------------------------------------------------------- Teil c
head("Teil c: alle 2^n Zuordnungen")
P(f"n = {len(ROWS)} Zeilen im chi2 (2^4 = 16 <= 2^16, alle gerechnet). Die Zeilen ohne chi2 (H112, H42, H46) aendern chi2 nicht und damit den Anteil nicht.")
ALL = [set(c) for m in range(len(ROWS) + 1) for c in itertools.combinations(ROWS, m)]
RES_C = {}
for sn, sel in SELS.items():
    st = sn.split()[0]
    vals = sorted((chi(a, sel), "+".join(tags[r] for r in ROWS if r in a) or "-") for a in ALL)
    for label, rns in (("beste Regel R1-R3", list(RULES)[:3]), ("beste Regel inkl. R3'", list(RULES))):
        best = min(RES_B[(st, rn)][0] for rn in rns)
        frac = sum(v <= best * (1 + 1e-12) for v, _ in vals) / len(vals)
        RES_C[(st, label)] = (frac, best)
        P(f"  {st}: {label}: chi2 = {best:.4f}; Anteil Zuordnungen mit chi2 <= diesem = {frac:.4f}")
    P(f"anteil_c_{st} = {RES_C[(st, 'beste Regel R1-R3')][0]:.6f}")
    if st == "P":
        P("  alle 16 (chi2, Zeilen mit Wandwert): " + "; ".join(f"{v:.3f} [{a}]" for v, a in vals))
P("Hinweis: bei n = 4 ist der kleinstmoegliche Anteil 1/16 = 0,0625 > 0,05 (die Regel zaehlt sich selbst mit).")

# ---------------------------------------------------------------------------------------------- uebertragene Varianten
head("Uebertragene Varianten (berichtet, kein Kriterium)")
eta = math.atanh(BZ)
for name, b in (("V_half: beta = tanh(1/2 ln 3) = 1/2", math.tanh(BW)), ("V_eta: eta = artanh(beta_Z) als beta eingesetzt", eta)):
    mt, r2 = h102_wide(b)
    P(f"{name}: beta = {b:.10f}")
    P(f"  m_W = {model(H15, b):.6f} GeV (z = {z(H15, b):+.1f}); m_tau = {mt:.4f} MeV (z = {(mt - DATA[H102][0][1]) / DATA[H102][0][2]:+.1f}, rho^2 = {r2:.6f})")
    P(f"  Omega_m = {b * b:.6f} (z DESI = {(b * b - DATA[OM][idx(OM, 'DESI')][1]) / DATA[OM][idx(OM, 'DESI')][2]:+.1f}); sin^2 th12 = {b * b / (1 - S13_DATA):.6f} (z JUNO = {(b * b / (1 - S13_DATA) - 0.3036) / 0.0064:+.1f})")
    tg = "half" if "half" in name else "eta"
    P(f"mW_{tg} = {model(H15, b):.12f}")
    P(f"mtau_{tg} = {mt:.12f}")

# ---------------------------------------------------------------------------------------------- Teil e
head("Teil e: Ausblick. ANNAHME (keine Messung): sigma(m_W) = 0,5 MeV, sigma(m_tau) = 0,05 MeV")
SW, ST = 0.0005, 0.05
SMOD = model(H15, BZ) * 0.0020 / M.P0["mZ"]
mw = {"Z": model(H15, BZ), "W": model(H15, BW)}
mt = {"Z": model(H102, BZ), "W": model(H102, BW)}
pred = {"E_Z": ("Z", "Z"), "E_W": ("W", "W"), "S": ("Z", "W")}
P(f"Abstaende Zaehl-/Wandwert: m_W {1000 * (mw['Z'] - mw['W']):.4f} MeV, m_tau {mt['Z'] - mt['W']:.5f} MeV")
P(f"dmW_MeV = {1000 * (mw['Z'] - mw['W']):.12f}")
P(f"dmtau_MeV = {mt['Z'] - mt['W']:.12f}")
for title, sw, tag in (("e1 (Wortlaut: nur 0,5 MeV)", SW, "e1"), (f"e2 (Zusatz: zusaetzlich Modellfehler aus sigma(m_Z) = 2 MeV, {1000 * SMOD:.3f} MeV quadratisch)", math.hypot(SW, SMOD), "e2")):
    P(f"\n{title}: sigma_W = {1000 * sw:.4f} MeV, sigma_tau = {ST} MeV")
    P(f"  {'Fall (m_W, m_tau bei)':24s} {'chi2 E_Z':>9s} {'(sig)':>7s} {'chi2 E_W':>9s} {'(sig)':>7s} {'chi2 S':>9s} {'(sig)':>7s}  andere mit >=3 sigma ausgeschlossen")
    for cw, ct in itertools.product("ZW", "ZW"):
        cc = {n: ((mw[a] - mw[cw]) / sw) ** 2 + ((mt[b] - mt[ct]) / ST) ** 2 for n, (a, b) in pred.items()}
        fit = [n for n, v in cc.items() if v < 1e-12]
        excl = [n for n, v in cc.items() if math.sqrt(v) >= 3]
        rest = [n for n in pred if n not in fit and n not in excl]
        name = f"m_W {'Zaehl' if cw == 'Z' else 'Wand'}, m_tau {'Zaehl' if ct == 'Z' else 'Wand'}"
        P(f"  {name:24s} " + " ".join(f"{cc[n]:9.3f} {math.sqrt(cc[n]):7.2f}" for n in pred) + f"  passt: {fit or '-'}; >=3: {excl or '-'}; nicht trennbar: {rest or '-'}")

# ---------------------------------------------------------------------------------------------- PASS/FAIL
head("PASS/FAIL nach Wortlaut (Datensatz P; Varianten darunter)")
pf = lambda x: "PASS" if x else "FAIL"
P(f"a      : {pf(diffa >= 4)}  (Differenz {diffa:.4f}, Schwelle >= 4)")
three = list(RULES)[:3]
for j, name in enumerate(("b(i)  ", "b(ii) ", "b(iii)")):
    P(f"{name} : " + ", ".join(f"{rtag[rn]} {pf(RES_B[('P', rn)][2 + j])}" for rn in RULES))
both = any(all(RES_B[("P", rn)][2:5]) for rn in three)
P(f"b      : {pf(both)}  (mindestens eine Regel R1-R3 erfuellt (i), (ii) und (iii)); mit R3': {pf(any(all(RES_B[('P', rn)][2:5]) for rn in RULES))}")
frac = RES_C[("P", "beste Regel R1-R3")][0]
ii_any = any(RES_B[("P", rn)][3] for rn in three)
P(f"c      : {pf(frac <= 0.05 and ii_any)}  (Anteil {frac:.4f} <= 0,05: {pf(frac <= 0.05)}; b(ii): {pf(ii_any)})")
for sn in list(SELS)[1:]:
    st = sn.split()[0]
    P(f"Variante {st}: b {pf(any(all(RES_B[(st, rn)][2:5]) for rn in RULES))}, c {pf(RES_C[(st, 'beste Regel R1-R3')][0] <= 0.05 and any(RES_B[(st, rn)][3] for rn in three))}")
P("Teil d: siehe k907_bestand.txt (hier nicht gerechnet). Kein Urteil.")

(HERE / "k907_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
