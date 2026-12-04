"""k647 (Test H417): diskrete Landschaft der Seeds (8 Achsen, 256 Konfigurationen), Klassen, F0/F1/F2.
Vorab: Vorab_H417.md (festgeschrieben). Rechenmodell: k525_modell.py (unveraendert importiert).
Aufruf aus diesem Ordner: python k647_landschaft_h417.py > k647_out.txt

Umsetzung (Festlegungen, wo die Vorab-Notiz offen laesst):
- Winkel: delta_Im = (pi/12 | vertauscht pi/6) + sgnIm*phi; delta_Re = (pi/6 | vertauscht pi/12) + sgnRe*phi.
- Geladene Massen: brannen(delta_Im,K)^2, sortiert, auf die groesste = m_tau skaliert.
- Neutrinos: wie h227 mit delta_Re (q = Brannen^2 nach Betrag sortiert, Skala aus dm31), meV.
- Mischung: LOKALE KOPIE von k525.full_model/mixing (unten `full_model_local`, `mixing_local`); Rest identisch, nur
  (i) Nhat(delta_Re, sb, K) statt Nhat(pi/6 - x, sb, K), (ii) Massen (m_e, m_mu, m_tau) der Konfiguration,
  (iii) Startwerte von solve_charged: delta_Im + 2 pi k/3 (k = 1 zuerst, das ist der Registerwert START_D fuer unsere
  Konfiguration, dann k = 2, 0); die erste gelungene Anpassung zaehlt.
  Scheitert solve_charged (RuntimeError) oder sind die geladenen Massen entartet: Mischung "nicht berechenbar" (nan).
- Klassen: gleich, wenn alle Komponenten des Beobachtungsvektors relativ auf 1e-6 uebereinstimmen (nan nur mit nan;
  delta_CP zirkulaer mod 360 Grad; delta und 360-delta sind verschieden).
- F2: chi2 gegen m_e, m_mu (je 0,1 % relativer Modellfehler), sin2 th12 0,3036+-0,0064, th13 0,02248+-0,00056,
  th23 0,470+-0,0155 (symmetrisiert aus +0,017/-0,014); 5 FG, Schwelle 11,07.
"""
import itertools
import math
import os
import sys
import warnings

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km  # noqa: E402

P0 = dict(km.P0)
PHI = P0["phi"]
MTAU = P0["mtau"]
DM31 = P0["dm31"]
MN_MP = 1.2933                       # MeV, m_n - m_p (F1, Hogan 2000)
ME_D, MMU_D = 0.51099895, 105.6583755
S12_D, S13_D, S23_D = (0.3036, 0.0064), (0.02248, 0.00056), (0.470, 0.0155)
REL_MODELL = 1e-3
CHI2_95_5 = 11.07
REL_CLASS = 1e-6

AXES = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8"]
OURS = dict(K=2 / 3, swap=False, sgnIm=-1, sgnRe=-1, plane=True, sb=1, s=1, edge=-1)


# ---------------------------------------------------------------- lokale Kopie von k525.full_model / mixing
def solve_charged_multi(P, masses, delta_im):
    last = None
    for k in (1, 2, 0):
        try:
            return km.solve_charged(P, masses, delta_im + 2 * math.pi * k / 3)
        except RuntimeError as ex:  # noqa: PERF203
            last = ex
    raise last


def mixing_local(P, delta_re, masses, K, sb, delta_im):
    """wie km.mixing, aber delta_re explizit (statt pi/6 - x_nu) und Startwerte aus delta_im."""
    _, Ue = solve_charged_multi(P, masses, delta_im)
    Un = km.eig_sorted(km.Nhat(delta_re, sb, K))[1]
    return km.angles(Ue.conj().T @ Un)


def full_model_local(p, delta_im, delta_re, masses, s=1, sb=1, edge=-1, plane=True):
    """wie km.full_model (P-Matrix identisch), aber mit delta_re und Massen der Konfiguration."""
    x = p["phi"]
    kap = p["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
    a = math.radians(-p["a0"]) + edge * x / 2 if plane else 0.0
    P = s * kap * (math.cos(a) * km.E1 + math.sin(a) * km.E2)
    return mixing_local(P, delta_re, masses, p["K"], sb, delta_im)


# ---------------------------------------------------------------- Konfiguration
def angles_of(c):
    d_im = (math.pi / 6 if c["swap"] else math.pi / 12) + c["sgnIm"] * PHI
    d_re = (math.pi / 12 if c["swap"] else math.pi / 6) + c["sgnRe"] * PHI
    return d_im, d_re


def b2_of(d_re, K):
    l = km.brannen(d_re, K); l = l[np.argsort(abs(l))]
    cc = l[0] - 1
    return float(((l[1] - l[2]) ** 2 - cc ** 2) / 8)


def evaluate(c, masses_override=None):
    K = c["K"]
    d_im, d_re = angles_of(c)
    q_ch = np.sort(km.brannen(d_im, K) ** 2)
    mch = q_ch / q_ch[-1] * MTAU                                        # MeV, aufsteigend
    if masses_override is not None:                                      # nur fuer die Kontrolle
        mch = np.array(masses_override, float)
    r = sorted(km.brannen(d_re, K), key=lambda v: v * v)
    q = np.array([v * v for v in r])
    den = q[2] ** 2 - q[0] ** 2
    if den > 1e-12:
        mnu = math.sqrt(DM31 / den) * q * 1e3                            # meV
    else:
        mnu = np.array([float("nan")] * 3)
    b2 = b2_of(d_re, K)
    mix = dict(s12=float("nan"), s13=float("nan"), s23=float("nan"), dcp=float("nan"))
    ok = False
    note = ""
    ch_ent = any((mch[i + 1] - mch[i]) / mch[i + 1] <= 1e-3 for i in range(2)) or mch[0] <= 0
    if ch_ent:
        note = "geladene Massen entartet"
    else:
        p = dict(P0); p["K"] = K
        try:
            with warnings.catch_warnings(), np.errstate(all="ignore"):
                warnings.simplefilter("ignore")
                o = full_model_local(p, d_im, d_re, tuple(mch), s=c["s"], sb=c["sb"], edge=c["edge"], plane=c["plane"])
            if all(np.isfinite([o["s12"], o["s13"], o["s23"], o["dcp"]])):
                mix = o; ok = True
            else:
                note = "Mischung nicht endlich"
        except Exception as ex:  # noqa: BLE001
            note = f"nicht berechenbar ({type(ex).__name__})"
    # Kriterien
    ch_ok = mch[0] > 0 and all((mch[i + 1] - mch[i]) / mch[i + 1] > 1e-3 for i in range(2))
    nu_ok = all(np.isfinite(mnu)) and all((mnu[i + 1] - mnu[i]) / mnu[i + 1] > 1e-3 for i in range(2))
    mix_ok = ok and min(mix["s12"], mix["s13"], mix["s23"]) > 1e-4
    F0 = bool(ch_ok and b2 >= 0 and nu_ok and mix_ok)
    F1 = bool(mch[0] < MN_MP)
    if ok:
        chi2 = (((mch[0] - ME_D) / (REL_MODELL * ME_D)) ** 2 + ((mch[1] - MMU_D) / (REL_MODELL * MMU_D)) ** 2
                + ((mix["s12"] - S12_D[0]) / S12_D[1]) ** 2 + ((mix["s13"] - S13_D[0]) / S13_D[1]) ** 2
                + ((mix["s23"] - S23_D[0]) / S23_D[1]) ** 2)
    else:
        chi2 = float("nan")
    F2 = bool(ok and chi2 < CHI2_95_5)
    obs = np.array([*mch, *mnu, mix["s12"], mix["s13"], mix["s23"], mix["dcp"]])
    return dict(c=c, mch=mch, mnu=mnu, b2=b2, mix=mix, mix_ok=ok, note=note, F0=F0, F1=F1, chi2=chi2, F2=F2, obs=obs)


def same_class(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        nx, ny = np.isnan(x), np.isnan(y)
        if nx or ny:
            if nx != ny:
                return False
            continue
        if i == 9:
            d = abs(x - y) % 360.0; d = min(d, 360.0 - d)
            if d > REL_CLASS * max(abs(x), 1.0):
                return False
        elif abs(x - y) > REL_CLASS * max(abs(x), abs(y), 1e-300):
            return False
    return True


def key(c):
    return (c["K"], c["swap"], c["sgnIm"], c["sgnRe"], c["plane"], c["sb"], c["s"], c["edge"])


def label(c):
    return (f"D1 K={'2/3' if abs(c['K'] - 2 / 3) < 1e-9 else '1/3'} D2 {'tausch' if c['swap'] else 'unser'} "
            f"D3 {c['sgnIm']:+d} D4 {c['sgnRe']:+d} D5 {'an' if c['plane'] else 'aus'} D6 {c['sb']:+d} D7 {c['s']:+d} D8 {c['edge']:+d}")


# ---------------------------------------------------------------- Kontrolle
print("== Kontrolle: unsere Konfiguration gegen km.full_model(P0) ==")
ref = km.full_model(P0)
ev_ours = evaluate(OURS)
mo = ev_ours["mix"]
print(f"km.full_model(P0):      s12 = {ref['s12']:.5f}, s13 = {ref['s13']:.5f}, s23 = {ref['s23']:.5f}, dCP = {ref['dcp']:.2f} (Register 0,30405; 0,02180; 0,49449; 101,5)")
print(f"Konfiguration (unser):  s12 = {mo['s12']:.5f}, s13 = {mo['s13']:.5f}, s23 = {mo['s23']:.5f}, dCP = {mo['dcp']:.2f}")
dmax = max(abs(ref[k] - mo[k]) for k in ("s12", "s13", "s23", "dcp"))
print(f"max |Differenz| (Winkel: Einheit 1, dCP: Grad) = {dmax:.2e}; Ursache: die Brannen-Massen mit phi (10 Stellen) weichen von den gemessenen (m_e, m_mu) um ~2e-5 rel. ab")
print(f"  gedruckte Rundung (5 Stellen / 0,1 Grad) wie im Register: {'ERFUELLT' if (round(mo['s12'],5)==0.30405 and round(mo['s13'],5)==0.02180 and round(mo['s23'],5)==0.49449 and round(mo['dcp'],1)==101.5) else 'VERFEHLT'}")
ev_ex = evaluate(OURS, masses_override=(P0["me"], P0["mmu"], P0["mtau"]))
dmax2 = max(abs(ref[k] - ev_ex["mix"][k]) for k in ("s12", "s13", "s23", "dcp"))
print(f"Kontrolle der Kopie mit den gemessenen Massen statt der Brannen-Massen: max |Differenz| = {dmax2:.2e} -> {'Kopie identisch' if dmax2 < 1e-9 else 'KOPIE ABWEICHEND'}")
print(f"geladene Massen (unser) [MeV]: {ev_ours['mch'][0]:.8f}, {ev_ours['mch'][1]:.6f}, {ev_ours['mch'][2]:.4f} (Messung 0.51099895, 105.6583755, 1776.93)")
hh = km.h227(P0)
print(f"Neutrinos (unser) [meV]: {ev_ours['mnu'][0]:.6f}, {ev_ours['mnu'][1]:.6f}, {ev_ours['mnu'][2]:.6f}; h227: {hh['m1']:.6f}, {hh['m2']:.6f}, {hh['m3']:.6f}")

# ---------------------------------------------------------------- alle 256 Konfigurationen
configs = []
for K, swap, sgIm, sgRe, plane, sb, s, edge in itertools.product((1 / 3, 2 / 3), (False, True), (-1, 1), (-1, 1), (True, False), (1, -1), (1, -1), (-1, 1)):
    configs.append(dict(K=K, swap=swap, sgnIm=sgIm, sgnRe=sgRe, plane=plane, sb=sb, s=s, edge=edge))
assert len(configs) == 256
evs = [evaluate(c) for c in configs]

# Klassen (greedy)
reps = []          # Indizes der Vertreter
cls = []
for i, e in enumerate(evs):
    for j, r in enumerate(reps):
        if same_class(evs[r]["obs"], e["obs"]):
            cls.append(j); break
    else:
        reps.append(i); cls.append(len(reps) - 1)
N = len(reps)
members = [[i for i, cc in enumerate(cls) if cc == j] for j in range(N)]
idx_of = {key(e["c"]): i for i, e in enumerate(evs)}
our_cls = cls[idx_of[key(OURS)]]

# freie Achsen je Klasse
AXKEYS = {"D1": "K", "D2": "swap", "D3": "sgnIm", "D4": "sgnRe", "D5": "plane", "D6": "sb", "D7": "s", "D8": "edge"}


def flip(c, ax):
    d = dict(c); k = AXKEYS[ax]
    if k == "K":
        d[k] = 2 / 3 if abs(c[k] - 1 / 3) < 1e-9 else 1 / 3
    elif k in ("swap", "plane"):
        d[k] = not c[k]
    else:
        d[k] = -c[k]
    return d


def free_axes(j):
    out = []
    for ax in AXES:
        if all(cls[idx_of[key(flip(evs[i]["c"], ax))]] == j for i in members[j]):
            out.append(ax)
    return out


print("\n== Zaehlungen ==")
print(f"Konfigurationen: {len(configs)}; N_phys (Klassen, 6 rel. Stellen) = {N}")
cls_F0 = [j for j in range(N) if evs[reps[j]]["F0"]]
cls_F01 = [j for j in cls_F0 if evs[reps[j]]["F1"]]
cls_F2 = [j for j in range(N) if evs[reps[j]]["F2"]]
cls_F012 = [j for j in cls_F0 if evs[reps[j]]["F1"] and evs[reps[j]]["F2"]]
print(f"#F0 (Klassen) = {len(cls_F0)}; #F0 und F1 = {len(cls_F01)}; #F2 = {len(cls_F2)}; #F0,F1,F2 = {len(cls_F012)}")
n_cfg = lambda L: sum(len(members[j]) for j in L)
print(f"Konfigurationen: F0 = {n_cfg(cls_F0)}, F0 und F1 = {n_cfg(cls_F01)}, F2 = {n_cfg(cls_F2)}")
print(f"Unsere Klasse: Nr. {our_cls}, {len(members[our_cls])} Konfigurationen; F0 = {evs[reps[our_cls]]['F0']}, F1 = {evs[reps[our_cls]]['F1']}, F2 = {evs[reps[our_cls]]['F2']}, chi2 = {evs[reps[our_cls]]['chi2']:.3f}")
others = [j for j in cls_F0 if j != our_cls]
print(f"Andere Klassen mit F0: {others}")
print(f"  davon F1: {[j for j in others if evs[reps[j]]['F1']]}; davon F2: {[j for j in others if evs[reps[j]]['F2']]}")

print("\n== Klassentabelle ==")
print("Nr | n | Vertreter | m_ch [MeV] | m_nu [meV] | s12 s13 s23 dCP | b2 | F0 F1 | chi2 | F2 | freie Achsen | Hinweis")
for j in range(N):
    e = evs[reps[j]]; m = e["mix"]
    mark = " <== UNSERE" if j == our_cls else ""
    chi = f"{e['chi2']:.2f}" if np.isfinite(e["chi2"]) else "n/a"
    mixs = (f"{m['s12']:.5f} {m['s13']:.5f} {m['s23']:.5f} {m['dcp']:.2f}" if e["mix_ok"] else "nicht berechenbar")
    mnus = ", ".join(f"{v:.4g}" for v in e["mnu"])
    print(f"{j:2d} | {len(members[j]):3d} | {label(e['c'])} | {e['mch'][0]:.5g}, {e['mch'][1]:.5g}, {e['mch'][2]:.5g} | {mnus} | {mixs} | b2={e['b2']:.4g} | "
          f"F0={int(e['F0'])} F1={int(e['F1'])} | chi2={chi} | F2={int(e['F2'])} | frei: {','.join(free_axes(j)) or '-'} | {e['note']}{mark}")

print("\n== Achsen innerhalb unserer Klasse ==")
print(f"frei (jede Umschaltung bleibt in der Klasse): {free_axes(our_cls) or 'keine'}")
for ax in AXES:
    k = AXKEYS[ax]
    vals = sorted({str(evs[i]['c'][k]) for i in members[our_cls]})
    print(f"  {ax}: Werte in der Klasse {vals}")

print("\n== Verteilung der F0-Klassen nach Achsen (Klassen mit F0, je Wert Anzahl Konfigurationen mit F0) ==")
for ax in AXES:
    k = AXKEYS[ax]
    cnt = {}
    for i, e in enumerate(evs):
        if e["F0"]:
            cnt[str(e["c"][k])] = cnt.get(str(e["c"][k]), 0) + 1
    print(f"  {ax}: {cnt}")

print("\n== Konfiguration -> Klasse (Index in Reihenfolge product(K, swap, sgnIm, sgnRe, plane, sb, s, edge)) ==")
for i, e in enumerate(evs):
    print(f"{i:3d} {label(e['c'])} -> Klasse {cls[i]} F0={int(e['F0'])} F1={int(e['F1'])} chi2={e['chi2']:.3f} {e['note']}")

# ---------------------------------------------------------------- Tabelle fuer die Gegenprobe (16 Kombinationen D1-D4)
print("\n== GEGENPROBE-TABELLE (Python): D1 D2 D3 D4 | geladene Massen [MeV] | Neutrinomassen [meV] ==")
for K, swap, sgIm, sgRe in itertools.product((1 / 3, 2 / 3), (False, True), (-1, 1), (-1, 1)):
    c = dict(OURS); c.update(K=K, swap=swap, sgnIm=sgIm, sgnRe=sgRe)
    e = evaluate(c)
    nus = " ".join(f"{v:.12e}" if np.isfinite(v) else "entartet" for v in e["mnu"])
    print(f"GP {1 if K < 0.5 else 2} {int(swap)} {sgIm:+d} {sgRe:+d} | " + " ".join(f"{v:.12e}" for v in e["mch"]) + " | " + nus)
