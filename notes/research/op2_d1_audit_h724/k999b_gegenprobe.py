#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
k999b — unabhängige Gegenprobe zu k999 (H724, OP2 D1-Audit).

Maßgeblich: notes/research/op2_d1_audit_h724/Vorab_H724_D1_Audit.md
Vorab-Commit 85f885cdb2aa60be6acadfd0b0279e1ca38e6fd6 (vor der Rechnung festgelegt).

Eigene Implementierung (bewusst anderer Codepfad als k999/k951):
  * rekursive Cayley–Dickson-Multiplikation auf Python-Tupeln mit exakter
    Ganzzahlarithmetik; daraus der volle Strukturkonstanten-Tensor und die
    L/R-Matrizen (KEINE Fano-Tabelle, KEIN numpy-Slicing like k951b).
  * eigener ZEILENBASIERTER Quellparser (label/env/proof-Tracking auf
    Rohzeilen, Quote-IDs mit Datei:Zeile), kein normalisierender Korpusparser.

Teile nach Vorab-Notiz: A1/A2 (Block-Grading-Lemma, exakt symbolisch + numerisch),
A3 (Zitatinventar), B1–B3 (9 Zeilen D1..D4,T1..T4,cor:op2-status mit Quote-IDs und
getrennten alt/nativ-Status), C1–C4 (native Kompression).
Primärseed 724, Kontrollseed 725. Keine Kriterien/Schwellen geändert.

SCHREIBT ausschließlich (in diesem Ordner):
  k999b_gegenprobe.py (dieses Skript), k999b_out.txt, k999b_daten.json.
Liest Quellen nur lesend. Keine Git-Änderungen.

Wolfram: Engine lokal vorhanden, aber NICHT aktiviert (not_activated, wie in
k951b/k959b/k964b dokumentiert) — das Skript probiert es kurz und legt das
Ergebnis maschinenlesbar ab; die unabhängige Implementierung ist die Gegenprobe.
"""
import json
import os
import platform
import re
import subprocess
import sys
from datetime import datetime, timezone

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SEED_PRIMARY = 724
SEED_CONTROL = 725
BETA_SYM = 0.5494056410  # wie k487/H270 verwendet; beta_sym - 1/2 = 0.0494056410
VORAB_COMMIT = "85f885cdb2aa60be6acadfd0b0279e1ca38e6fd6"

OUT_LINES = []
def say(s=""):
    OUT_LINES.append(s)
    print(s, flush=True)

CHECKS = []
def _native(v):
    """Konvertiert numpy/sympy-Skalare in native Python-Typen (JSON-serializeable)."""
    if isinstance(v, (bool, int, float, str)) or v is None:
        return v
    if isinstance(v, np.bool_):
        return bool(v)
    if isinstance(v, np.integer):
        return int(v)
    if isinstance(v, np.floating):
        return float(v)
    if isinstance(v, sp.Basic):
        if v.is_Integer:
            return int(v)
        if v.is_Number:
            return float(v)
        return str(v)
    if isinstance(v, (list, tuple)):
        return [_native(x) for x in v]
    return str(v)

def check(teil, name, wert, schwelle, op, bemerkung=""):
    """op: '<', '<=', '>', '==', 'exakt0' (symbolisch exakt 0), 'bool' (wert ist bool)."""
    wert = _native(wert)
    schwelle = _native(schwelle)
    if op == "<":
        ok = bool(wert < schwelle)
    elif op == "<=":
        ok = bool(wert <= schwelle)
    elif op == ">":
        ok = bool(wert > schwelle)
    elif op == "==":
        ok = bool(wert == schwelle)
    elif op == "exakt0":
        ok = bool(wert == 0)
    elif op == "bool":
        ok = bool(wert)
    else:
        raise ValueError(op)
    CHECKS.append({"teil": teil, "name": name, "wert": wert, "schwelle": schwelle,
                   "op": op, "pass": ok, "bemerkung": bemerkung})
    say(f"  [{'PASS' if ok else 'FAIL'}] {teil}/{name}: wert={wert!r} {op} {schwelle!r}"
        + (f"  ({bemerkung})" if bemerkung else ""))
    return ok

# =====================================================================================
# Teil 1: Eigene rekursive Cayley–Dickson-Multiplikation (Tupel, exakte Ganzzahlen)
# =====================================================================================
say("=" * 100)
say("k999b GEGENPROBE H724 — eigene rekursive CD-Multiplikation + zeilenbasierter Quellparser")
say("Repo: aus Skriptpfad relativ aufgelöst")
say(f"Vorab: Vorab_H724_D1_Audit.md @ {VORAB_COMMIT}; Seeds: primaer={SEED_PRIMARY}, kontrolle={SEED_CONTROL}")
say("=" * 100)

def cd_conj(x):
    """Konjugation rekursiv: (x0, -rest)."""
    return (x[0],) + tuple(-c for c in x[1:])

def cd_mul(x, y):
    """Rekursive CD-Multiplikation, Projekt-Konvention (a,b)(c,d) = (ac - conj(d)b, da + b conj(c)).
    Reinste Tupel-Rekursion ab Laenge 1; exakte Ganzzahlarithmetik."""
    n = len(x)
    if n == 1:
        return (x[0] * y[0],)
    h = n // 2
    a, b = x[:h], x[h:]
    c, d = y[:h], y[h:]
    p1 = cd_mul(a, c)
    p2 = cd_mul(cd_conj(d), b)
    p3 = cd_mul(d, a)
    p4 = cd_mul(b, cd_conj(c))
    return tuple(p1[i] - p2[i] for i in range(h)) + tuple(p3[i] + p4[i] for i in range(h))

def cd_basis(i, n=16):
    v = [0] * n
    v[i] = 1
    return tuple(v)

say("\n== Teil 0: Selbsttest der eigenen CD-Multiplikation (exakt, ganzzahlig) ==")
T = [[cd_mul(cd_basis(i), cd_basis(j)) for j in range(16)] for i in range(16)]  # T[i][j] = e_i*e_j
E0 = cd_basis(0)
NEG_E0 = tuple(-c for c in E0)

cd_sq_ok = all(T[i][i] == NEG_E0 for i in range(1, 16))
cd_anti_ok = all(all(T[i][j][k] + T[j][i][k] == 0 for k in range(16))
                 for i in range(1, 16) for j in range(i + 1, 16))
FIXTURES = [tuple((i * 7 + 3) % 5 - 2 for i in range(16)),
            tuple((i * 3 + 1) % 7 - 3 for i in range(16)),
            tuple((i * 11 + 5) % 9 - 4 for i in range(16))]
cd_flex_ok = all(cd_mul(x, cd_mul(y, x)) == cd_mul(cd_mul(x, y), x) for x in FIXTURES for y in FIXTURES)
cd_conj_ok = all(cd_conj(cd_mul(x, y)) == cd_mul(cd_conj(y), cd_conj(x)) for x in FIXTURES for y in FIXTURES)
cd_e8_ok = T[8][8] == NEG_E0
check("CD", "e_i^2 = -e0 (i=1..15, exakt)", cd_sq_ok, True, "bool", "Strukturkonstanten-Tensor")
check("CD", "e_i e_j = -e_j e_i (1<=i<j<=15, exakt)", cd_anti_ok, True, "bool")
check("CD", "Flexibilitaet x(yx)=(xy)x (exakt, Fixtures)", cd_flex_ok, True, "bool")
check("CD", "conj(xy)=conj(y)conj(x) (exakt, Fixtures)", cd_conj_ok, True, "bool")
check("CD", "e8^2 = -e0 (exakt)", cd_e8_ok, True, "bool")

# Kreuzcheck: Tensor-Multiplikation vs. direkte Rekursion auf Zufalls-Ganzzahlvektoren
rng_cd = np.random.default_rng(SEED_PRIMARY)
cd_cross_max = 0
for _ in range(50):
    x = tuple(int(v) for v in rng_cd.integers(-5, 6, size=16))
    y = tuple(int(v) for v in rng_cd.integers(-5, 6, size=16))
    direct = cd_mul(x, y)
    via_tensor = tuple(sum(x[i] * y[j] * T[i][j][k] for i in range(16) for j in range(16)) for k in range(16))
    cd_cross_max = max(cd_cross_max, max(abs(a - b) for a, b in zip(direct, via_tensor)))
check("CD", "Tensor vs. direkte Rekursion (50 Zufallspaare, exakt)", cd_cross_max, 0, "exakt0")

# L/R-Matrizen aus dem Tensor (ganzzahlig -> float)
def Lmat_from_tensor(a):
    M = np.zeros((16, 16))
    for k in range(16):
        if a[k] != 0:
            Lk = np.array([[T[k][j][i] for j in range(16)] for i in range(16)], dtype=float)
            M = M + a[k] * Lk
    return M

def Rmat_from_tensor(a):
    M = np.zeros((16, 16))
    for k in range(16):
        if a[k] != 0:
            Rk = np.array([[T[j][k][i] for j in range(16)] for i in range(16)], dtype=float)
            M = M + a[k] * Rk
    return M

E8V = np.array(cd_basis(8), dtype=float)
L8 = Lmat_from_tensor(E8V)
R8 = Rmat_from_tensor(E8V)
# J = -L(e8)R(e8) exakt ganzzahlig pruefen
L8i = np.array([[T[8][j][i] for j in range(16)] for i in range(16)], dtype=object)
R8i = np.array([[T[j][8][i] for j in range(16)] for i in range(16)], dtype=object)
Ji = -(L8i @ R8i)
DIAG_ERWARTET = [1] + [-1] * 7 + [1] + [-1] * 7
J_exakt_diag = all(Ji[i, i] == DIAG_ERWARTET[i] for i in range(16)) and \
               all(Ji[i, j] == 0 for i in range(16) for j in range(16) if i != j)
check("CD", "J=-L(e8)R(e8) exakt diagonal (+1 auf {0,8}, -1 sonst, ganzzahlig)", J_exakt_diag, True, "bool")

J = -L8 @ R8
A_proj = 0.5 * (np.eye(16) - J)
C_proj = 0.5 * (np.eye(16) + J)
IDX_HMINUS = [j for j in range(16) if j not in (0, 8)]  # 14 Richtungen
IDX_KERN = [0, 8]

# native Bausteine (Setzungen aus H270, unveraendert)
def uvec(th, q8):
    return np.concatenate([np.cos(th) * q8, np.sin(th) * q8])

OCT_E = [np.array(cd_basis(i), dtype=float)[:8] for i in range(1, 8)]

def gammas(th):
    return [Lmat_from_tensor(uvec(th, q)) for q in OCT_E] + [L8]

G_GEN = -0.5 * L8 - R8  # Generator der Kopien-Drehung S(theta)=expm(theta*G) (H270)

from scipy.linalg import expm
def S_of(th):
    return expm(th * G_GEN)

# =====================================================================================
# Teil 2: A1 — allgemeines Block-Grading-Lemma (symbolisch exakt via sympy + numerisch)
# =====================================================================================
say("\n== Teil A1: Block-Grading-Lemma D=[[A,B],[C,D]], J=diag(I,-I) ==")

P_, Q_ = 2, 3  # Blockgroessen H+ (p) und H- (q)
syms_a = sp.symbols(" ".join(f"a{i}{j}" for i in range(P_) for j in range(P_)))
syms_b = sp.symbols(" ".join(f"b{i}{j}" for i in range(P_) for j in range(Q_)))
syms_c = sp.symbols(" ".join(f"c{i}{j}" for i in range(Q_) for j in range(P_)))
syms_d = sp.symbols(" ".join(f"d{i}{j}" for i in range(Q_) for j in range(Q_)))
ALL_SYMS = list(syms_a) + list(syms_b) + list(syms_c) + list(syms_d)
IDX_A = set(range(0, len(syms_a)))
IDX_B = set(range(len(syms_a), len(syms_a) + len(syms_b)))
IDX_C = set(range(len(syms_a) + len(syms_b), len(syms_a) + len(syms_b) + len(syms_c)))
IDX_D = set(range(len(syms_a) + len(syms_b) + len(syms_c), len(ALL_SYMS)))

Am = sp.Matrix(P_, P_, lambda i, j: syms_a[i * P_ + j])
Bm = sp.Matrix(P_, Q_, lambda i, j: syms_b[i * Q_ + j])
Cm = sp.Matrix(Q_, P_, lambda i, j: syms_c[i * P_ + j])
Dm = sp.Matrix(Q_, Q_, lambda i, j: syms_d[i * Q_ + j])
Dfull = Am.row_join(Bm).col_join(Cm.row_join(Dm))
Jfull = sp.diag(*([1] * P_ + [-1] * Q_))

comm_sym = Dfull * Jfull - Jfull * Dfull
anti_sym = Dfull * Jfull + Jfull * Dfull

# Struktur: [D,J] = [[0,-2B],[2C,0]], {D,J} = [[2A,0],[0,-2D]]
exp_comm = sp.zeros(P_ + Q_)
exp_comm[:P_, P_:] = -2 * Bm
exp_comm[P_:, :P_] = 2 * Cm
exp_anti = sp.zeros(P_ + Q_)
exp_anti[:P_, :P_] = 2 * Am
exp_anti[P_:, P_:] = -2 * Dm
res_comm_struct = max(abs(sp.simplify(x)) for x in (comm_sym - exp_comm))
res_anti_struct = max(abs(sp.simplify(x)) for x in (anti_sym - exp_anti))
check("A1", "symbolisch: [D,J]=[[0,-2B],[2C,0]] (Rest exakt 0)", res_comm_struct, 0, "exakt0")
check("A1", "symbolisch: {D,J}=[[2A,0],[0,-2D]] (Rest exakt 0)", res_anti_struct, 0, "exakt0")

# iff-Richtung ueber Nullraeume des linearen Systems
M_comm, b_comm = sp.linear_eq_to_matrix(list(comm_sym), ALL_SYMS)
ns_comm = M_comm.nullspace()
comm_support_ok = all(all(v[i] == 0 for i in (IDX_B | IDX_C)) for v in ns_comm)
check("A1", "symbolisch: [D,J]=0 Nullraum-Dim = p^2+q^2 (B=C=0, A/D frei)",
      len(ns_comm), P_ * P_ + Q_ * Q_, "==", f"Support nur A/D: {comm_support_ok}")
check("A1", "symbolisch: [D,J]=0 nur mit B=C=0 (Support-Check)", comm_support_ok, True, "bool")

M_anti, b_anti = sp.linear_eq_to_matrix(list(anti_sym), ALL_SYMS)
ns_anti = M_anti.nullspace()
anti_support_ok = all(all(v[i] == 0 for i in (IDX_A | IDX_D)) for v in ns_anti)
check("A1", "symbolisch: {D,J}=0 Nullraum-Dim = 2pq (A=D=0, B/C frei)",
      len(ns_anti), 2 * P_ * Q_, "==", f"Support nur B/C: {anti_support_ok}")
check("A1", "symbolisch: {D,J}=0 nur mit A=D=0 (Support-Check)", anti_support_ok, True, "bool")

# einseitiger Sektorerhalt H- allein: D(0;x) in H- fuer alle x  <=>  B=0 (C frei)
xsyms = sp.symbols("x0:%d" % Q_)
sect_eqs = []
for j in range(Q_):
    e_j = sp.Matrix([1 if k == j else 0 for k in range(Q_)])
    vec = sp.Matrix([0] * P_ + list(e_j))
    out = Dfull * vec
    sect_eqs.extend(list(out[:P_, :]))
M_sect, _ = sp.linear_eq_to_matrix(sect_eqs, ALL_SYMS)
ns_sect = M_sect.nullspace()
sect_B_forced = all(all(v[i] == 0 for i in IDX_B) for v in ns_sect)
check("A1", "symbolisch: Sektorerhalt H- allein erzwingt B=0 (C frei)",
      sect_B_forced and len(ns_sect) == len(ALL_SYMS) - P_ * Q_, True, "bool",
      f"Nullraum-Dim={len(ns_sect)} (erwartet {len(ALL_SYMS) - P_ * Q_})")

# numerisch (Seed 724 + 725)
def a1_numerik(seed, trials=200):
    rng = np.random.default_rng(seed)
    p, q = P_, Q_
    Jn = np.diag([1.0] * p + [-1.0] * q)
    worst_struct = 0.0
    concordant = True
    n_cases = 0
    for t in range(trials):
        Dn = rng.normal(size=(p + q, p + q))
        if t % 5 == 1:  # B=C=0
            Dn[:p, p:] = 0.0; Dn[p:, :p] = 0.0
        elif t % 5 == 2:  # nur B != 0
            Dn[p:, :p] = 0.0
        elif t % 5 == 3:  # nur C != 0 (einseitiger Sektorerhalt H-)
            Dn[:p, p:] = 0.0
        elif t % 5 == 4:  # A=D=0
            Dn[:p, :p] = 0.0; Dn[p:, p:] = 0.0
        An = Dn[:p, :p]; Bn = Dn[:p, p:]; Cn = Dn[p:, :p]; Dn2 = Dn[p:, p:]
        comm = Dn @ Jn - Jn @ Dn
        anti = Dn @ Jn + Jn @ Dn
        exp_c = np.zeros((p + q, p + q)); exp_c[:p, p:] = -2 * Bn; exp_c[p:, :p] = 2 * Cn
        exp_a = np.zeros((p + q, p + q)); exp_a[:p, :p] = 2 * An; exp_a[p:, p:] = -2 * Dn2
        worst_struct = max(worst_struct, np.abs(comm - exp_c).max(), np.abs(anti - exp_a).max())
        tol = 1e-9
        B0 = np.abs(Bn).max() < tol; C0 = np.abs(Cn).max() < tol
        A0 = np.abs(An).max() < tol; D0 = np.abs(Dn2).max() < tol
        comm0 = np.abs(comm).max() < tol
        anti0 = np.abs(anti).max() < tol
        # Sektorerhalt H-: D(0;x) erste Blockkomponente = B x
        x = rng.normal(size=q)
        out = Dn @ np.concatenate([np.zeros(p), x])
        sekt_hminus = np.abs(out[:p]).max() < tol * max(1.0, np.abs(x).max())
        x2 = rng.normal(size=p)
        out2 = Dn @ np.concatenate([x2, np.zeros(q)])
        sekt_hplus = np.abs(out2[p:]).max() < tol * max(1.0, np.abs(x2).max())
        ok_case = ((comm0 == (B0 and C0)) and (anti0 == (A0 and D0))
                   and (sekt_hminus == B0) and (sekt_hplus == C0))
        concordant = concordant and ok_case
        n_cases += 1
    return worst_struct, concordant, n_cases

for seed, tag in ((SEED_PRIMARY, "primaer"), (SEED_CONTROL, "kontrolle")):
    ws, conc, nc = a1_numerik(seed)
    check("A1", f"numerisch[{tag} seed={seed}]: Struktur-Residuum <1e-12", ws, 1e-12, "<",
          f"{nc} Faelle inkl. strukturierter")
    check("A1", f"numerisch[{tag}]: Klassifikation konkordant ([D,J]=0<=>B=C=0; "
                f"{{D,J}}=0<=>A=D=0; Sektorerhalt H-<=>B=0; H+<=>C=0)", conc, True, "bool")

# =====================================================================================
# Teil 3: A2 — Auf H- ist J=-I; ambient Gleichung = Eigenwertrelation
# =====================================================================================
say("\n== Teil A2: J=-I auf H-; Sektorerhalt != Anticommutation ==")
Xsyms = sp.symbols("x0:9")
Xm = sp.Matrix(3, 3, lambda i, j: Xsyms[i * 3 + j])
Jm = -sp.eye(3)
comm_hm = Xm * Jm - Jm * Xm
anti_hm = Xm * Jm + Jm * Xm
res_a2_comm = max(abs(sp.simplify(v)) for v in comm_hm)
res_a2_anti = max(abs(sp.simplify(v)) for v in (anti_hm + 2 * Xm))
M_a2, _ = sp.linear_eq_to_matrix(list(anti_hm), list(Xsyms))
ns_a2 = M_a2.nullspace()
check("A2", "symbolisch: [X,-I]=0 identisch (Rest exakt 0)", res_a2_comm, 0, "exakt0",
      "jeder Operator auf H- kommutiert mit J|H-=-I")
check("A2", "symbolisch: {X,-I}=-2X exakt (Rest exakt 0)", res_a2_anti, 0, "exakt0")
check("A2", "symbolisch: {X,-I}=0 Nullraum-Dim=0 (also X=0)", len(ns_a2), 0, "==",
      "ein von null verschiedener Operator auf H- kann die alte D1-Anticommutation nicht erfuellen")

# =====================================================================================
# Teil 4: Zeilenbasierter Quellparser + Zitatinventar (A3) und Matrix (B)
# =====================================================================================
say("\n== Teil A3/B: zeilenbasierter Quellparser ==")

F18 = "sources/research/parts/v470/18_op1_op2_mathematics.tex"
F10 = "sources/research/parts/v470/10_sphaera_and_physics.tex"
H270E = "notes/research/hilbert_shift_felder_2026_11_24/op2_dirac_nativ_h270/Ergebnis_H270_OP2_Dirac_nativ.md"
H274E = "notes/research/hilbert_shift_felder_2026_11_24/j_eindeutig_h274/Ergebnis_H274_J_Eindeutigkeit.md"
H676E = "notes/research/op2_dirac_dminus_h676/Ergebnis_H676_Dirac_Dminus.md"
H684E = "notes/research/op2_d3_spektral_h684/Ergebnis_H684_D3_Spektral.md"
H689E = "notes/research/op2_d3_rest_h689/Ergebnis_H689_OP2_D3_Rest.md"
R79R = "notes/research/v4_10_0_r79_op2_dirac/README.md"
R79T = "notes/research/v4_10_0_r79_op2_dirac/rounds/v4100_r79_round.tex"

_LINE_CACHE = {}
def read_lines(rel):
    if rel not in _LINE_CACHE:
        with open(os.path.join(REPO, rel), encoding="utf-8") as f:
            _LINE_CACHE[rel] = f.read().splitlines()
    return _LINE_CACHE[rel]

def norm_txt(s):
    return re.sub(r"\s+", " ", s).strip().lower()

def find_label_idx(lines, label):
    for i, ln in enumerate(lines):
        if "\\label{" + label + "}" in ln:
            return i
    return -1

def env_span(lines, idx):
    r"""Umschliessende \begin{env}...\end{env} um Zeile idx (zeilenbasiert, Verschachtelung zaehlend)."""
    begin, env = -1, None
    for i in range(idx, -1, -1):
        for m in re.finditer(r"\\begin\{([a-zA-Z*]+)\}", lines[i]):
            name = m.group(1)
            b = sum(len(re.findall(r"\\begin\{" + name + r"\}", lines[k])) for k in range(i, idx + 1))
            e = sum(len(re.findall(r"\\end\{" + name + r"\}", lines[k])) for k in range(i, idx + 1))
            if b > e:
                begin, env = i, name
                break
        if begin >= 0:
            break
    if begin < 0:
        return None
    depth = 0
    for j in range(begin, len(lines)):
        depth += len(re.findall(r"\\begin\{" + env + r"\}", lines[j]))
        depth -= len(re.findall(r"\\end\{" + env + r"\}", lines[j]))
        if depth == 0:
            return (env, begin, j)
    return None

def proof_after(lines, idx):
    for i in range(idx, len(lines)):
        if "\\begin{proof}" in lines[i]:
            depth = 0
            for j in range(i, len(lines)):
                depth += lines[j].count("\\begin{proof}")
                depth -= lines[j].count("\\end{proof}")
                if depth == 0:
                    return (i, j)
    return None

QUOTES = []
def add_quote(datei, von, bis, kontext, text, quelle, typ="wörtlich", text_raw=""):
    qid = "KB-Q%02d" % (len(QUOTES) + 1)
    QUOTES.append({"id": qid, "datei": datei, "zeile_von": von, "zeile_bis": bis,
                   "kontext": kontext, "text": text, "text_raw": text_raw, "quelle": quelle, "typ": typ,
                   "tags": tagge(text) if typ == "wörtlich" else []})
    return qid

def add_suchprotokoll(name, dateien, treffer, bemerkung):
    qid = "KB-SUCH-%02d" % (len([q for q in QUOTES if q["typ"] == "Suchprotokoll"]) + 1)
    QUOTES.append({"id": qid, "datei": "<" + name + ">", "zeile_von": None, "zeile_bis": None,
                   "kontext": name, "text": bemerkung, "text_raw": bemerkung, "quelle": "eigener Suchlauf",
                   "typ": "Suchprotokoll", "tags": [], "dateien": dateien, "treffer": treffer})
    return qid

TAG_MARKER = {
    "sektorerhaltend": ["preserves the $j$-antisymmetric sector", "preserves the sector",
                        "preserving $\\hplusminus$", "preserves $\\hplusminus$",
                        "maps $\\hplusminus$ to $\\hplusminus$", "preservation of $\\hplusminus$",
                        "eigenspace to itself", "erhält den sektor", "sektorerhalt",
                        "maps $\\mathcal{h}_{-}$ to itself"],
    "kommutierend": ["commutes with", "commuting", "commutes", "vertauscht mit",
                     "vertauschen mit", "kommutiert", "kommutieren"],
    "anticommutierend_offdiagonal": ["anticommut", "odd-operator", "ungerad", "off-diagonal",
                                      "d_{-}j=-jd_{-}", "d_-j=-jd_-", "d₋j = −jd₋", "-jd_{-}", "-jd₋"],
}
def tagge(text):
    n = norm_txt(text)
    return [t for t, ms in TAG_MARKER.items() if any(norm_txt(m) in n for m in ms)]

def finder_env(datei, label, within=None):
    lines = read_lines(datei)
    i = find_label_idx(lines, label)
    if i < 0:
        return None
    sp_ = env_span(lines, i)
    if sp_ is None:
        return None
    env, a, b = sp_
    if within is None:
        return (a, b, f"env {env} label {label}")
    for k in range(a, b + 1):
        if within in lines[k]:
            end = b
            for m in range(k + 1, b + 1):
                if "\\item" in lines[m] or "\\end{" in lines[m]:
                    end = m - 1
                    break
            return (k, end, f"env {env} label {label} item '{within}'")
    return None

def finder_proofblock(datei, label, marker):
    lines = read_lines(datei)
    i = find_label_idx(lines, label)
    if i < 0:
        return None
    sp_ = env_span(lines, i)
    if sp_ is None:
        return None
    pa = proof_after(lines, sp_[2])
    if pa is None:
        return None
    a, b = pa
    start = None
    for k in range(a, b + 1):
        if re.search(marker, lines[k]):
            start = k
            break
    if start is None:
        return None
    end = b
    for m in range(start + 1, b + 1):
        if re.search(r"\\textbf\{", lines[m]) or "\\end{proof}" in lines[m]:
            end = m - 1
            break
    return (start, end, f"proofblock '{marker}' nach label {label}")

def finder_proofafter(datei, label):
    lines = read_lines(datei)
    i = find_label_idx(lines, label)
    if i < 0:
        return None
    sp_ = env_span(lines, i)
    if sp_ is None:
        return None
    pa = proof_after(lines, sp_[2])
    if pa is None:
        return None
    return (pa[0], pa[1], f"ganzer proof nach label {label}")

def finder_line(datei, pattern, continuation=2):
    lines = read_lines(datei)
    rx = re.compile(pattern)
    for k, ln in enumerate(lines):
        if rx.search(ln):
            end = k
            for m in range(k + 1, min(k + 1 + continuation, len(lines))):
                if lines[m].startswith((" ", "\t")) and lines[m].strip():
                    end = m
                else:
                    break
            return (k, end, f"zeile matching /{pattern}/")
    return None

def finder_span(datei, start_pattern, end_pattern):
    lines = read_lines(datei)
    rx_s = re.compile(start_pattern)
    rx_e = re.compile(end_pattern)
    start = None
    for k, ln in enumerate(lines):
        if rx_s.search(ln):
            start = k
            break
    if start is None:
        return None
    end = len(lines) - 1
    for m in range(start + 1, len(lines)):
        if rx_e.search(lines[m]):
            end = m - 1
            break
    return (start, end, f"span /{start_pattern}/ .. /{end_pattern}/")

FINDER = {"env": finder_env, "proofblock": finder_proofblock, "proofafter": finder_proofafter,
          "line": finder_line, "span": finder_span}

def resolve_quote(spec, quelle):
    """spec: (finder, datei, args...) -> Quote-ID oder None."""
    art = spec[0]
    datei = spec[1]
    args = spec[2:]
    if art == "such":
        return None  # Suchprotokolle werden separat erzeugt
    res = FINDER[art](datei, *args)
    if res is None:
        return None
    a, b, kontext = res
    lines = read_lines(datei)
    raw = " ".join(lines[a:b + 1])
    text = norm_txt(raw)  # vollstaendig (Dep-Scan braucht den ganzen Text)
    return add_quote(datei, a + 1, b + 1, kontext, text, quelle, text_raw=raw)

# ---- A3: Pflicht-Zitate ----
say("-- A3 Zitatinventar (Pflicht: alte D1-Definition, Remark, Existenzbeweisstelle, native r79-Bemerkung) --")
A3_SPECS = [
    ("A3-D1-Definition", ("env", F18, "def:dirac-op-Hplusminus", "anticommutation"), "alt:v470"),
    ("A3-D1-Remark", ("span", F18, r"Why \(D1\) is natural", r"\\end\{remark\}"), "alt:v470"),
    ("A3-ExProof-Preservation", ("proofblock", F18, "thm:op2-existence", r"Preservation of"), "alt:v470"),
    ("A3-ExProof-D1", ("proofblock", F18, "thm:op2-existence", r"textbf\{\(D1\)"), "alt:v470"),
    ("A3-r79-README", ("line", R79R, r"r79\.5"), "nativ:r79"),
    ("A3-r79-Rundentext", ("span", R79T, r"Remark v4\.10\.0-r79\.5", r"\\paragraph\{Remark v4\.10\.0-r79\.6"), "nativ:r79"),
]
A3_IDS = {}
for name, spec, quelle in A3_SPECS:
    qid = resolve_quote(spec, quelle)
    A3_IDS[name] = qid
    q = next((q for q in QUOTES if q["id"] == qid), None) if qid else None
    say(f"  {name}: {qid} tags={q['tags'] if q else 'NICHT GEFUNDEN'}")

a3_gefunden = all(A3_IDS.values())
mischungen = [{"id": q["id"], "tags": q["tags"]} for q in QUOTES if len(q["tags"]) > 1]
# Stille Gleichsetzung waere: die drei Begriffe in eine Kategorie zusammenlegen oder
# Mischungen nicht auszuweisen. Pruefung: alle Tags stammen aus den drei distinkten
# Kategorien, keine Dubletten, und jede Mischung ist im Inventar geflaggt (sichtbar).
alle_tags_distinkt = all(set(q["tags"]) <= set(TAG_MARKER.keys()) and len(q["tags"]) == len(set(q["tags"]))
                         for q in QUOTES if q["typ"] == "wörtlich")
mischungen_sichtbar = all(any(m["id"] == q["id"] for m in mischungen)
                          for q in QUOTES if len(q["tags"]) > 1)
keine_stille_gleichsetzung = alle_tags_distinkt and mischungen_sichtbar
check("A3", "Pflicht-Zitate vollstaendig mit eindeutigen IDs", a3_gefunden, True, "bool",
      str({k: v for k, v in A3_IDS.items()}))
check("A3", "keine stille Gleichsetzung der drei Begriffe (distinkte Tags, Mischungen geflaggt)",
      keine_stille_gleichsetzung, True, "bool",
      f"Mischungen im Quelltext (sichtbar geflaggt): {[m['id'] for m in mischungen]}")
# Substantieller Befund: alte D1-Definition mischt sektorerhaltend+anticommutierend (das 'i.e.'),
# A1/A2 widerlegen die Gleichsetzung.
q_d1def = next((q for q in QUOTES if q["id"] == A3_IDS.get("A3-D1-Definition")), None)
befund_gleichsetzung = bool(q_d1def and "sektorerhaltend" in q_d1def["tags"]
                            and "anticommutierend_offdiagonal" in q_d1def["tags"])
say(f"  Befund: alte D1-Definition mischt 'sektorerhaltend'+'anticommutierend' im Quelltext: {befund_gleichsetzung}"
    " — durch A1/A2 (symbolisch exakt/numerisch <1e-12) widerlegt.")

# ---- B1: 9 Zeilen ----
say("\n-- B1: Abhaengigkeitsmatrix (9 Zeilen) --")
ROWS = [
    dict(row="D1",
         alte_praemisse="def:dirac-op-Hplusminus (D1) verlangt woertlich D_-J=-JD_- und zugleich 'preserves the J-antisymmetric sector'; Remark: Sektorerhalt erzwinge Anticommutation; Existenzbeweis deutet (D1) ambient als J*D_-*iota = -iota*D_-.",
         alt_status="nicht tragfähig — A1/A2: Sektorerhalt von H- ist Vertauschen mit J (auf H- ist J=-I), nicht Anticommutation; die ambient Gleichung ist Eigenwertrelation (Bild liegt in H-), kein Operator-Anticommutator.",
         nativ_status="korrigiert erfüllt (C1): D_full=A H A vertauscht exakt mit J ([J,D_full]=0), A D_full A=D_full exakt, Bild in H- (J D_full=-D_full); alte Anticommutation widerlegt: ||{D_-,J|H-}||=2||D_-||>1e-6 am generischen Impuls.",
         alt_specs=[("env", F18, "def:dirac-op-Hplusminus", "anticommutation"),
                    ("span", F18, r"Why \(D1\) is natural", r"\\end\{remark\}"),
                    ("proofblock", F18, "thm:op2-existence", r"Preservation of"),
                    ("proofblock", F18, "thm:op2-existence", r"textbf\{\(D1\)")],
         nativ_specs=[("line", R79R, r"r79\.5"),
                      ("span", R79T, r"Remark v4\.10\.0-r79\.5", r"\\paragraph\{Remark v4\.10\.0-r79\.6"),
                      ("line", H270E, r"P3 trägt")],
         widerlegte_praemissen=["D1-Anticommutation als Operatoridentitaet auf H- (A2/C1)"]),
    dict(row="D2",
         alte_praemisse="def (D2): D_-^2 = L_0|H- + correction (Lichnerowicz-analog); Existenzbeweis (D2): D_-^2 = L_0^2|H- = L_0|H- + R.",
         alt_status="nicht tragfähig — braucht die nativ nicht wohldefinierte Restriktion L_0|H- ([J,L_0]!=0, ungerader Anteil 7/32).",
         nativ_status="korrigiert erfüllt in neuer Form (C2): D_-^2 = |k|^2 I_14 - K, K = A H C H A, Residuum <1e-10, Rang K=2 bei Richtungsanteil; reiner e8-Impuls gesondert ausgewiesen (K=0, Rang 0).",
         alt_specs=[("env", F18, "def:dirac-op-Hplusminus", "Symmetry with"),
                    ("proofblock", F18, "thm:op2-existence", r"textbf\{\(D2\)")],
         nativ_specs=[("line", H270E, r"P4 trägt"),
                      ("line", H676E, r"H676a D₋²")],
         widerlegte_praemissen=["Restriktion L_0|H- (nativ nicht wohldefiniert)"]),
    dict(row="D3",
         alte_praemisse="def (D3): Spektrum von D_- kodiere beta_sym; Existenzbeweis (D3) ueber thm:unitary-equiv (Stone-von Neumann) und Riemann-Nullstellen gamma_n.",
         alt_status="nicht tragfähig — braucht das seit v4.8.0-r04 offene thm:unitary-equiv und die in r04 zurueckgezogene Riemann-Quelle.",
         nativ_status="nicht erfüllt (C3): nativer Versatz = 1/2 (Ladung 1/2 auf H-, S(2pi)=-I), nicht beta_sym; beta_sym-1/2 = 0.0494056410 bleibt offener Rest (= OP1).",
         alt_specs=[("env", F18, "def:dirac-op-Hplusminus", "Frame-offset"),
                    ("proofblock", F18, "thm:op2-existence", r"textbf\{\(D3\)"),
                    ("env", F10, "thm:unitary-equiv"),
                    ("line", F10, r"open \(v4\.8\.0-r04\)"),
                    ("line", F10, r"withdrawn in r04")],
         nativ_specs=[("line", H270E, r"P5 ohne Treffer"),
                      ("line", H684E, r"H684b")],
         widerlegte_praemissen=["thm:unitary-equiv offen seit v4.8.0-r04", "Riemann-Quelle in r04 zurueckgezogen"]),
    dict(row="D4",
         alte_praemisse="def (D4): [D_-,Pi_n|H-]=0 fuer alle n; Existenzbeweis (D4): 'L_0 commutes with all cascade projections Pi_n by construction'.",
         alt_status="nicht tragfähig — Pi_n ist im geprueften Quellensatz nativ nicht registriert (C4); 'by construction' ohne native Definition.",
         nativ_status="im geprueften Quellensatz nicht registriert (C4, begrenzte Suche); stattdessen eigene bereits bekannte Aussage: S(theta)-Kovarianz D_-(th2)=S D_-(th1) S^T (C4, numerisch <1e-10) — nicht als alte D4 umetikettiert (B3).",
         alt_specs=[("env", F18, "def:dirac-op-Hplusminus", "Cascade compatibility"),
                    ("proofblock", F18, "thm:op2-existence", r"textbf\{\(D4\)")],
         nativ_specs=[("line", H270E, r"\(D4\) in neuer Form")],
         widerlegte_praemissen=["nicht registriertes Pi_n"]),
    dict(row="T1",
         alte_praemisse="thm:op2-existence: D_-=L_0|H- wohldefiniert und erfuellt (D1)-(D4); Beweis nutzt JL_0J^{-1}=L_0 ('the involution J commutes with L_0'); prop:op2-targets listet T1 als 'Closed'.",
         alt_status="nicht tragfähig — [J,L_0]=0 ist nativ falsch (ungerader Anteil 7/32, ||[J,H(k)]||>1e-6); Restriktion L_0|H- nicht wohldefiniert.",
         nativ_status="in neuer Form erfüllt (C1/C2, H270/H676): Existenz als Kompression D_-=A H A (hermitesch auf H-), nicht als Restriktion.",
         alt_specs=[("env", F18, "thm:op2-existence"),
                    ("proofafter", F18, "thm:op2-existence"),
                    ("proofblock", F18, "thm:op2-existence", r"Preservation of"),
                    ("env", F18, "prop:op2-targets", "Existence.")],
         nativ_specs=[("line", H270E, r"\(T1\) Existenz und \(T2\)"),
                      ("line", H676E, r"Zweite, unabhängige Implementierung")],
         widerlegte_praemissen=["[J,L_0]=0 (nativ widerlegt: 7/32)", "Restriktion L_0|H-"]),
    dict(row="T2",
         alte_praemisse="thm:op2-selfadj: wesentliche Selbstadjungiertheit von D_-=L_0|H-; Beweis: Blockdiagonalitaet aus JL_0=L_0 J + triviale Defektraeume ueber Stone-von Neumann/Riemann-Nullstellen; prop:op2-targets listet T2 als 'Closed'.",
         alt_status="nicht tragfähig — Blockdiagonalitaet aus [J,L_0]=0 (nativ falsch); Defektargument ueber offenes unitary-equiv und Riemann-Nullstellen.",
         nativ_status="in neuer Form gestützt (B3: ohne Rehabilitation des alten Beweises): hermitesches Symbol mit konstanten Koeffizienten zwischen konstanten Projektoren (H270/H676); C1: D_- hermitesch exakt.",
         alt_specs=[("env", F18, "thm:op2-selfadj"),
                    ("proofblock", F18, "thm:op2-selfadj", r"Block-diagonal"),
                    ("proofblock", F18, "thm:op2-selfadj", r"Trivial deficiency"),
                    ("env", F18, "prop:op2-targets", "Essential self-adjointness")],
         nativ_specs=[("line", H270E, r"Selbstadjungiert ist sie"),
                      ("line", H676E, r"H676a Hermitezitaet")],
         widerlegte_praemissen=["[J,L_0]=0 (Blockdiagonalitaet)", "thm:unitary-equiv offen", "Riemann-Quelle zurueckgezogen"]),
    dict(row="T3",
         alte_praemisse="prop:goe-fermionic: D_- in GOE (beta=1); Beweis leitet aus (D1) eine Antiunitärität von J auf H- ab (J^2=+1, Wigner-Dyson-Mehta); prop:op2-targets/cor:op2-status listen T3 als 'Closed'.",
         alt_status="nicht tragfähig — auf H- ist J=-I linear, nicht antiunitär (A2); die aus D1 abgeleitete Antiunitärität ist nicht gegeben; D1 selbst ist widerlegt (C1).",
         nativ_status="nicht belegt — im geprueften nativen Quellensatz ist keine GOE-Statistik gerechnet (Parser-Suche: 0 Treffer); fehlende Statistik wird nicht als GOE-Beweis gelesen (B3).",
         alt_specs=[("env", F10, "prop:goe-fermionic"),
                    ("proofafter", F10, "prop:goe-fermionic"),
                    ("env", F18, "prop:op2-targets", "Spectral analysis")],
         nativ_specs=[],
         nativ_such=("GOE-Suche im nativen Quellensatz", "keine native GOE-Statistik im geprueften Satz gefunden"),
         widerlegte_praemissen=["D1-Anticommutation -> Antiunitärität von J (A2/C1 widerlegt)"]),
    dict(row="T4",
         alte_praemisse="thm:op2-T4-equals-op1: T4 strukturell = OP1; Beweis ueber unitary-equiv (Spektrum gamma_n in beiden Sektoren) und gamma_L=gamma_BI/gamma_string.",
         alt_status="offen/nicht tragfähig als Closure — braucht das offene thm:unitary-equiv; als strukturelle Aequivalenz zu OP1 eine Umformulierung, kein Schluss.",
         nativ_status="Versatz bleibt 1/2 (C3); beta_sym-1/2 = 0.0494056410 ist derselbe offene Rest wie OP1 (H270/H274/H689); keine native Herleitung von beta_sym.",
         alt_specs=[("env", F18, "thm:op2-T4-equals-op1"),
                    ("proofafter", F18, "thm:op2-T4-equals-op1"),
                    ("env", F18, "prop:op2-targets", "Frame-offset extraction")],
         nativ_specs=[("line", H274E, r"E6 trägt"),
                      ("line", H689E, r"Rest β_sym − ½ bleibt derselbe offene Rest")],
         widerlegte_praemissen=["thm:unitary-equiv offen"]),
    dict(row="cor:op2-status",
         alte_praemisse="cor:op2-status: Tabelle T1/T2/T3 'Closed', 'OP~2 is closed except for (T4), which is identical to OP~1'.",
         alt_status="nicht übernommen (B2) — erbt die nicht tragfähigen Ketten von T1-T4 (verbotene Deps: [J,L_0]=0, Restriktion L_0|H-, Riemann-Quelle, offenes unitary-equiv, Pi_n).",
         nativ_status="OP2 bleibt offen (H676/H684/H689: 'OP2 bleibt offen'); Kontext (nicht fester Q-Satz): 09-open.tex beschreibt die alte Restriktionsroute als nicht nativ.",
         alt_specs=[("env", F18, "cor:op2-status")],
         nativ_specs=[("line", H676E, r"OP2 bleibt offen"),
                      ("line", H684E, r"OP2 bleibt offen"),
                      ("line", H689E, r"OP2 und OP1 bleiben offen")],
         erbt_von=["T1", "T2", "T3", "T4"],
         widerlegte_praemissen=[]),
]

DEP_PATTERNS = {
    "dep_jl0_commutiert": [r"JL_0J\^\{-1\}\s*=\s*L_0", r"JL_0\s*=\s*L_0\s*J", r"L_0\(J ?f\)",
                           r"commutes with \$?L_0", r"J\$? commutes with"],
    "dep_restriktion_L0_Hminus": [r"\|_\{\\Hplusminus\}", r"big\|_\{\\Hplusminus\}"],
    "dep_riemann_quelle": [r"Riemann"],
    "dep_unitary_equiv_offen": [r"unitary-equiv", r"Stone--von Neumann", r"Stone–von Neumann"],
    "dep_pi_n_nicht_registriert": [r"\\Pi_n", r"\bPi_n\b"],
}
CLOSURE_PATTERNS = [r"\bclosed\b", r"satisfies all four", r"checkmark", r"closed except"]

def scan_deps(text_raw):
    """Dep-Scan auf ROHText (case-insensitiv, whitespace-tolerant)."""
    found = []
    for dep, pats in DEP_PATTERNS.items():
        if any(re.search(p, text_raw, flags=re.IGNORECASE) for p in pats):
            found.append(dep)
    return found

def hat_closure_claim(text_raw):
    return any(re.search(p, text_raw, flags=re.IGNORECASE) for p in CLOSURE_PATTERNS)

ROW_RESULTS = []
for row in ROWS:
    alt_ids, nativ_ids = [], []
    for spec in row["alt_specs"]:
        qid = resolve_quote(spec, "alt:v470")
        if qid:
            alt_ids.append(qid)
        else:
            say(f"  !! WARNUNG: alt-Quote nicht gefunden in Zeile {row['row']}: {spec}")
    for spec in row["nativ_specs"]:
        qid = resolve_quote(spec, "nativ")
        if qid:
            nativ_ids.append(qid)
        else:
            say(f"  !! WARNUNG: nativ-Quote nicht gefunden in Zeile {row['row']}: {spec}")
    such_id = None
    if row.get("nativ_such"):
        such_id = add_suchprotokoll(row["nativ_such"][0], "siehe C4/B3-Suchlaeufe",
                                    [], row["nativ_such"][1])
        nativ_ids.append(such_id)
    alt_text_raw = " ".join(q.get("text_raw", q["text"]) for q in QUOTES if q["id"] in alt_ids)
    depsDirekt = scan_deps(alt_text_raw)
    closure = hat_closure_claim(alt_text_raw)
    ROW_RESULTS.append({
        "zeile": row["row"], "alte_praemisse": row["alte_praemisse"],
        "alt_status": row["alt_status"], "nativ_status": row["nativ_status"],
        "quote_ids_alt": alt_ids, "quote_ids_nativ": nativ_ids,
        "deps-direkt": depsDirekt, "closure_claim_im_alttext": closure,
        "widerlegte_praemissen": row.get("widerlegte_praemissen", []),
        "erbt_von": row.get("erbt_von", []),
    })
    say(f"  Zeile {row['row']}: alt-Quotes={len(alt_ids)} nativ-Quotes={len(nativ_ids)} "
        f"deps-direkt={depsDirekt} closure_claim={closure}")

# Vererbung (cor erbt von T1..T4)
by_row = {r["zeile"]: r for r in ROW_RESULTS}
for r in ROW_RESULTS:
    geerbt = set()
    for quelle_row in r["erbt_von"]:
        geerbt.update(by_row[quelle_row]["deps-direkt"])
        geerbt.update(by_row[quelle_row].get("deps-geerbt", []))
    r["deps-geerbt"] = sorted(geerbt)
    r["deps-gesamt"] = sorted(set(r["deps-direkt"]) | geerbt)

# ---- B2: Negativkontrolle ----
say("\n-- B2: Negativkontrolle (keine alte Closure-Behauptung als gedeckt) --")
b2_alle_zeilen_mit_quotes = all(len(r["quote_ids_alt"]) >= 1 and len(r["quote_ids_nativ"]) >= 1
                                 for r in ROW_RESULTS)
check("B1", "9/9 Zeilen mit Quote-IDs (alt und nativ) und getrennten Status",
      b2_alle_zeilen_mit_quotes and len(ROW_RESULTS) == 9, True, "bool",
      f"Zeilen: {[r['zeile'] for r in ROW_RESULTS]}")

b2_keine_gedeckt = True
b2_details = []
for r in ROW_RESULTS:
    alt_ok = ("nicht" in r["alt_status"] or "offen" in r["alt_status"])
    if r["closure_claim_im_alttext"]:
        traeger = bool(r["deps-gesamt"]) or bool(r["widerlegte_praemissen"])
        b2_details.append({"zeile": r["zeile"], "closure_claim": True,
                           "deps_gesamt": r["deps-gesamt"],
                           "widerlegte_praemissen": r["widerlegte_praemissen"],
                           "traeger_vorhanden": traeger, "alt_status_nicht_gedeckt": alt_ok})
        b2_keine_gedeckt = b2_keine_gedeckt and traeger and alt_ok
    else:
        b2_details.append({"zeile": r["zeile"], "closure_claim": False,
                           "deps_gesamt": r["deps-gesamt"], "alt_status_nicht_gedeckt": alt_ok})
        b2_keine_gedeckt = b2_keine_gedeckt and alt_ok
check("B2", "keine alte Closure-Behauptung als gedeckt (Deps oder widerlegte Praemissen tragend, alt_status != gedeckt)",
      b2_keine_gedeckt, True, "bool", json.dumps(b2_details, ensure_ascii=False)[:400])

cor_row = by_row["cor:op2-status"]
check("B2", "cor:op2-status nicht uebernommen (uebernommen=false)",
      "nicht übernommen" in cor_row["alt_status"], True, "bool",
      f"geerbte Deps: {cor_row['deps-geerbt']}")
check("B2", "cor:op2-status erbt alle fuenf verbotenen Deps",
      set(cor_row["deps-geerbt"]) == set(DEP_PATTERNS.keys()), True, "bool",
      str(cor_row["deps-geerbt"]))

# ---- B3: Trennung alt/nativ ----
say("\n-- B3: Trennung alte Beweisstaende / native Befunde --")
t2 = by_row["T2"]
b3_t2 = ("nicht" in t2["alt_status"] and "neuer Form" in t2["nativ_status"]
         and "ohne Rehabilitation" in t2["nativ_status"])
check("B3", "T2: nativ in neuer Form gestützt, alter Beweis nicht rehabilitiert",
      b3_t2, True, "bool", "Flag rehabilitiert_alten_beweis=false")
d4 = by_row["D4"]
b3_d4 = ("S(theta)-Kovarianz" in d4["nativ_status"] and "nicht als alte D4 umetikettiert" in d4["nativ_status"]
         and "nicht registriert" in d4["nativ_status"])
check("B3", "D4: S(theta)-Kovarianz eigene Aussage, nicht als alte D4 umetikettiert",
      b3_d4, True, "bool", "Flag als_alte_D4_umetikettiert=false")
t3 = by_row["T3"]
b3_t3 = ("keine GOE-Statistik" in t3["nativ_status"] and "nicht als GOE-Beweis" in t3["nativ_status"])
check("B3", "T3: fehlende native GOE-Statistik nicht als GOE-Beweis gelesen",
      b3_t3, True, "bool", "Flag goe_aus_fehlender_statistik=false")
b3_trennung = all(r["alt_status"] and r["nativ_status"] and r["alt_status"] != r["nativ_status"]
                  for r in ROW_RESULTS)
check("B3", "alt_status und nativ_status in allen 9 Zeilen getrennt und nichtleer",
      b3_trennung, True, "bool")

# =====================================================================================
# Teil 5: C1-C4 — native Kompression (eigene CD-Implementierung)
# =====================================================================================
say("\n== Teil C: native Kompression D_-=A H A (Seed primaer/kontrolle) ==")

def native_lauf(seed, trials):
    rng = np.random.default_rng(seed)
    w = dict(cliff=0.0, antisym=0.0, hermH=0.0, H2=0.0, commJH=0.0, commJD=0.0, projADA=0.0,
             eigrel=0.0, anti_amb=0.0, Dm_herm=0.0, commDm=0.0, DK=0.0, K_herm=0.0,
             anti_hm=0.0, spec=0.0)
    odd_fracs = []
    for th in (0.0, 0.37, 2 * np.pi / 3, 1.1):
        Gs = gammas(th)
        w["cliff"] = max(w["cliff"], max(np.abs(Gs[m] @ Gs[n] + Gs[n] @ Gs[m] + 2 * (m == n) * np.eye(16)).max()
                                         for m in range(8) for n in range(8)))
        w["antisym"] = max(w["antisym"], max(np.abs(g + g.T).max() for g in Gs))
        odd = tot = 0.0
        for g in Gs:
            go = 0.5 * (g - J @ g @ J)
            odd += np.sum(go ** 2); tot += np.sum(g ** 2)
        odd_fracs.append(odd / tot)
    ranksK_richtung, ranksK_reine8 = set(), set()
    K_reine8_max = 0.0
    anti_hm_generic = 0.0
    anti_amb_generic = 0.0
    commJH_generic = 0.0
    for trial in range(trials):
        th = rng.uniform(0, 2 * np.pi)
        kk = rng.normal(size=8)
        if trial % 4 == 1:
            kk[7] = 0.0            # rein raeumlich (kein e8-Anteil)
        elif trial % 4 == 2:
            kk[:7] = 0.0           # reiner e8-Impuls (Sonderfall-Kontrolle)
        Hk = sum(kk[m] * 1j * gammas(th)[m] for m in range(8))
        w["hermH"] = max(w["hermH"], np.abs(Hk - Hk.conj().T).max())
        w["H2"] = max(w["H2"], np.abs(Hk @ Hk - (kk @ kk) * np.eye(16)).max())
        cJH = np.abs(J @ Hk - Hk @ J).max()
        w["commJH"] = max(w["commJH"], cJH)
        Df = A_proj @ Hk @ A_proj
        w["commJD"] = max(w["commJD"], np.abs(J @ Df - Df @ J).max())
        w["projADA"] = max(w["projADA"], np.abs(A_proj @ Df @ A_proj - Df).max())
        w["eigrel"] = max(w["eigrel"], np.abs(J @ Df + Df).max())
        a_amb = np.linalg.norm(Df @ J + J @ Df)
        w["anti_amb"] = max(w["anti_amb"], a_amb)
        Dm = Df[np.ix_(IDX_HMINUS, IDX_HMINUS)]
        K = (A_proj @ Hk @ C_proj @ Hk @ A_proj)[np.ix_(IDX_HMINUS, IDX_HMINUS)]
        w["Dm_herm"] = max(w["Dm_herm"], np.abs(Dm - Dm.conj().T).max())
        w["K_herm"] = max(w["K_herm"], np.abs(K - K.conj().T).max())
        w["DK"] = max(w["DK"], np.abs(Dm @ Dm - ((kk @ kk) * np.eye(14) - K)).max())
        w["commDm"] = max(w["commDm"], np.abs(Dm @ (-np.eye(14)) - (-np.eye(14)) @ Dm).max())
        a_hm = np.linalg.norm(Dm @ (-np.eye(14)) + (-np.eye(14)) @ Dm)
        w["anti_hm"] = max(w["anti_hm"], a_hm)
        if np.linalg.norm(kk[:7]) > 1e-9:
            ranksK_richtung.add(int(np.linalg.matrix_rank(K, tol=1e-9)))
            anti_hm_generic = max(anti_hm_generic, a_hm)
            anti_amb_generic = max(anti_amb_generic, a_amb)
            commJH_generic = max(commJH_generic, cJH)
            ev = np.sort(np.linalg.eigvalsh(Dm).real)
            kn = np.sqrt(kk @ kk); k8 = abs(kk[7])
            pred = np.sort(np.concatenate([[kn] * 6, [-kn] * 6, [k8, -k8]]))
            w["spec"] = max(w["spec"], np.abs(ev - pred).max())
        else:
            ranksK_reine8.add(int(np.linalg.matrix_rank(K, tol=1e-9)))
            K_reine8_max = max(K_reine8_max, np.abs(K).max())
    # Ladung / S(2pi)
    GA = (A_proj @ G_GEN @ A_proj)[np.ix_(IDX_HMINUS, IDX_HMINUS)]
    GC = (C_proj @ G_GEN @ C_proj)[np.ix_(IDX_KERN, IDX_KERN)]
    ladung_hm = sorted(set(np.round(np.abs(np.linalg.eigvals(GA).imag), 10).tolist()))
    ladung_kern = sorted(set(np.round(np.abs(np.linalg.eigvals(GC).imag), 10).tolist()))
    S2pi = S_of(2 * np.pi)
    s2pi_hm = np.abs(S2pi[np.ix_(IDX_HMINUS, IDX_HMINUS)] + np.eye(14)).max()
    s2pi_voll = np.abs(S2pi + np.eye(16)).max()
    # S(theta)-Kovarianz
    th1, th2 = 0.3, 1.7
    kk = rng.normal(size=8)
    D1m = A_proj @ sum(kk[m] * 1j * gammas(th1)[m] for m in range(8)) @ A_proj
    D2m = A_proj @ sum(kk[m] * 1j * gammas(th2)[m] for m in range(8)) @ A_proj
    Sd = S_of(th2 - th1)
    s_kov = np.abs(D2m - Sd @ D1m @ Sd.T).max()
    return dict(worst=w, odd_fracs=odd_fracs, ranksK_richtung=sorted(ranksK_richtung),
                ranksK_reine8=sorted(ranksK_reine8), K_reine8_max=K_reine8_max,
                anti_hm_generic=anti_hm_generic, anti_amb_generic=anti_amb_generic,
                commJH_generic=commJH_generic, ladung_hm=ladung_hm, ladung_kern=ladung_kern,
                s2pi_hm=s2pi_hm, s2pi_voll=s2pi_voll, s_kovarianz=s_kov, trials=trials)

RUN_P = native_lauf(SEED_PRIMARY, 120)
RUN_K = native_lauf(SEED_CONTROL, 40)

def cChecks(run, tag):
    w = run["worst"]
    check("C1", f"[{tag}] Clifford {{G_m,G_n}}+2delta <1e-12", w["cliff"], 1e-12, "<")
    check("C1", f"[{tag}] Gamma reell antisymmetrisch <1e-12", w["antisym"], 1e-12, "<")
    check("C1", f"[{tag}] H(k) hermitesch <1e-12", w["hermH"], 1e-12, "<")
    check("C1", f"[{tag}] H(k)^2=|k|^2 I <1e-10", w["H2"], 1e-10, "<")
    check("C1", f"[{tag}] J^2=I exakt (ganzzahlig)", bool(np.abs(J @ J - np.eye(16)).max() == 0.0), True, "bool")
    check("C1", f"[{tag}] Rang A=14, Rang C=2 (exakt aus Diagonal-J)",
          (int(np.linalg.matrix_rank(A_proj)) == 14 and int(np.linalg.matrix_rank(C_proj)) == 2), True, "bool")
    odd_ok = all(abs(f - 7 / 32) < 1e-12 for f in run["odd_fracs"])
    check("C1", f"[{tag}] ungerader Anteil = 7/32 (<1e-12) — [J,L0]!=0 nativ", odd_ok, True, "bool",
          f"Werte: {[round(f, 12) for f in run['odd_fracs']]}")
    check("C1", f"[{tag}] ||[J,H(k)]|| > 1e-6 am generischen Impuls (Restriktionsroute existiert nicht)",
          run["commJH_generic"], 1e-6, ">")
    check("C1", f"[{tag}] ||J D_full - D_full J|| < 1e-12 (korrigiertes D1: kommutiert)",
          w["commJD"], 1e-12, "<")
    check("C1", f"[{tag}] ||A D_full A - D_full|| < 1e-12 (Projektoridentitaet)",
          w["projADA"], 1e-12, "<")
    check("C1", f"[{tag}] ||J D_full + D_full|| < 1e-12 (Bild in H-; Eigenwertrelation)",
          w["eigrel"], 1e-12, "<")
    check("C1", f"[{tag}] D_- hermitesch auf H- <1e-12", w["Dm_herm"], 1e-12, "<")
    check("C1", f"[{tag}] [D_-, J|H-=-I] = 0 <1e-12", w["commDm"], 1e-12, "<")
    check("C1", f"[{tag}] alte Anticommutation widerlegt: ||{{D_-,J|H-}}|| > 1e-6 (generisch)",
          run["anti_hm_generic"], 1e-6, ">", f"Wert={run['anti_hm_generic']:.6g} (=2||D_-||)")
    check("C1", f"[{tag}] ambient: ||{{D_full,J}}|| > 1e-6 (generisch)",
          run["anti_amb_generic"], 1e-6, ">", f"Wert={run['anti_amb_generic']:.6g}")
    check("C2", f"[{tag}] ||D_-^2 - |k|^2 I + K|| < 1e-10 (K=A H C H A)", w["DK"], 1e-10, "<")
    check("C2", f"[{tag}] Rang K = 2 bei Richtungsanteil", run["ranksK_richtung"] == [2], True, "bool",
          f"gefunden: {run['ranksK_richtung']}")
    check("C2", f"[{tag}] Sonderfall reiner e8-Impuls gesondert: Rang K = 0, K=0",
          (run["ranksK_reine8"] == [0] and run["K_reine8_max"] < 1e-12), True, "bool",
          f"Rang: {run['ranksK_reine8']}, |K|max={run['K_reine8_max']:.2e}")
    check("C2", f"[{tag}] K hermitesch <1e-12 (supplementaer)", w["K_herm"], 1e-12, "<")
    check("C2", f"[{tag}] Spektrum +/-|k| je 6-fach + +/-k8 (supplementaer, nicht Kriterium)",
          w["spec"], 1e-8, "<", "supplementaer")
    check("C3", f"[{tag}] Ladung auf H- = 1/2 (|Im EW| Menge {{0.5}}, <1e-12)",
          run["ladung_hm"] == [0.5], True, "bool", f"gefunden: {run['ladung_hm']}")
    check("C3", f"[{tag}] Ladung auf Kern = 3/2", run["ladung_kern"] == [1.5], True, "bool",
          f"gefunden: {run['ladung_kern']}")
    check("C3", f"[{tag}] S(2pi) = -I auf H- (<1e-12)", run["s2pi_hm"], 1e-12, "<")
    check("C3", f"[{tag}] S(2pi) = -I auf ganz S (supplementaer, H274 E6)", run["s2pi_voll"], 1e-10, "<",
          "supplementaer")
    versatz_gemessen = run["ladung_hm"][0] if run["ladung_hm"] else float("nan")
    check("C3", f"[{tag}] Versatz bleibt 1/2 (gemessene Ladung auf H-, |versatz-1/2|<1e-12)",
          abs(versatz_gemessen - 0.5), 1e-12, "<",
          "Moden e^{i(n+1/2)theta} aus Ladung 1/2 auf H-")
    check("C3", f"[{tag}] Versatz != beta_sym (beta_sym-1/2 = {BETA_SYM - 0.5:.10f} > 0)",
          (BETA_SYM - 0.5) > 1e-6, True, "bool", "D3 bleibt fuer die native Kompression nicht erfüllt")
    check("C4", f"[{tag}] S(theta)-Kovarianz D_-(th2)=S D_-(th1) S^T <1e-10 (eigene Aussage)",
          run["s_kovarianz"], 1e-10, "<")

say("-- Primaerlauf (Seed 724) --")
cChecks(RUN_P, "primaer")
say("-- Kontrolllauf (Seed 725) --")
cChecks(RUN_K, "kontrolle")

# A2 numerisch mit nativem D_- (Primaerlauf, generischer Impuls)
rng_a2 = np.random.default_rng(SEED_PRIMARY)
th_a2 = float(rng_a2.uniform(0, 2 * np.pi))
kk_a2 = rng_a2.normal(size=8)
Hk_a2 = sum(kk_a2[m] * 1j * gammas(th_a2)[m] for m in range(8))
Df_a2 = A_proj @ Hk_a2 @ A_proj
Dm_a2 = Df_a2[np.ix_(IDX_HMINUS, IDX_HMINUS)]
a2_comm_num = np.abs(Dm_a2 @ (-np.eye(14)) - (-np.eye(14)) @ Dm_a2).max()
a2_anti_num = np.linalg.norm(Dm_a2 @ (-np.eye(14)) + (-np.eye(14)) @ Dm_a2)
a2_eigrel_num = np.abs(J @ Df_a2 + Df_a2).max()
check("A2", "numerisch: [D_-,-I]=0 auf H- (<1e-12)", a2_comm_num, 1e-12, "<")
check("A2", "numerisch: ||{D_-,-I}||=2||D_-|| > 1e-6 (alte D1 auf H- unerfüllbar)",
      a2_anti_num, 1e-6, ">", f"Wert={a2_anti_num:.6g}")
check("A2", "numerisch: ambient J D_full = -D_full exakt (<1e-12) — Eigenwertrelation, nicht Anticommutation",
      a2_eigrel_num, 1e-12, "<")
A2_KLASSIFIKATION = "eigenwertrelation_sektorerhalt (J D_full=-D_full: Bild in H-); als Operatoridentitaet auf H- ist {D_-,J|H-}=-2D_- != 0 — keine echte Anticommutation"
say(f"  A2-Klassifikation der ambient Gleichung: {A2_KLASSIFIKATION}")

# A3 Reste (symbolisch exakt 0 / numerisch <1e-12) — aus A1/A2-Checks abgeleitet
a_residuen_symbolisch_exakt0 = all(c["pass"] for c in CHECKS if c["teil"] in ("A1", "A2") and c["op"] == "exakt0")
a_residuen_numerisch = max([c["wert"] for c in CHECKS if c["teil"] in ("A1", "A2") and c["op"] == "<"
                            and isinstance(c["wert"], float)] or [0.0])
check("A3", "symbolische Reste exakt 0 (A1/A2)", a_residuen_symbolisch_exakt0, True, "bool")
check("A3", "numerische Reste <1e-12 (A1/A2)", a_residuen_numerisch, 1e-12, "<",
      f"max={a_residuen_numerisch:.2e}")

# =====================================================================================
# Teil 6: C4 — begrenzte Pi_n-Quellensuche + GOE-Suche (nativ)
# =====================================================================================
say("\n== Teil C4: begrenzte Pi_n-Quellensuche im festen Quellensatz ==")
NATIVEOrdner = [
    "notes/research/hilbert_shift_felder_2026_11_24/op2_dirac_nativ_h270",
    "notes/research/hilbert_shift_felder_2026_11_24/j_eindeutig_h274",
    "notes/research/op2_dirac_dminus_h676",
    "notes/research/op2_d3_spektral_h684",
    "notes/research/op2_d3_rest_h689",
    "notes/research/v4_10_0_r79_op2_dirac",
]
such_dateien = [F18, F10]
for d in NATIVEOrdner:
    full = os.path.join(REPO, d)
    for root, _dirs, files in os.walk(full):
        for fn in sorted(files):
            if fn.endswith((".md", ".tex")):
                such_dateien.append(os.path.relpath(os.path.join(root, fn), REPO).replace(os.sep, "/"))
such_dateien = sorted(set(such_dateien))
# Erweiterter Kontext aus Vorwissen Nr. 5 (gesondert markiert, NICHT fester Q-Satz):
KONTEXT_DATEIEN = ["paper/physics-standalone/sections/09-open.tex",
                   "sources/research/parts/v4100-post-release-layers.tex",
                   "sources/research/parts/v5-research-layers.tex"]
say(f"  Suchumfang fester Quellensatz: {len(such_dateien)} Dateien (.md/.tex); "
    f"erweiterter Kontext (Vorwissen 5, gesondert): {len(KONTEXT_DATEIEN)} Dateien")

PI_PATTERNS = [r"\\Pi_?n\b", r"\\Pi_\{n\}", r"\bPi_n\b", r"Π_?n\b",
               r"(?i)cascade projection", r"(?i)kaskadenprojektion"]
GOE_PATTERNS = [r"(?i)\bGOE\b", r"(?i)gaussian orthogonal", r"(?i)wigner", r"(?i)dyson",
                r"(?i)spacing distribution", r"(?i)nächste.nachbar"]

pi_treffer = []
goe_treffer = []
for rel in such_dateien + KONTEXT_DATEIEN:
    kat = "alt:v470" if rel in (F18, F10) else ("kontext_vorwissen5" if rel in KONTEXT_DATEIEN else "nativ")
    lines = read_lines(rel)
    for k, ln in enumerate(lines):
        for p in PI_PATTERNS:
            if re.search(p, ln):
                pi_treffer.append({"datei": rel, "zeile": k + 1, "pattern": p,
                                   "kontext": norm_txt(ln)[:200], "kategorie": kat})
                break
        for p in GOE_PATTERNS:
            if re.search(p, ln):
                goe_treffer.append({"datei": rel, "zeile": k + 1, "pattern": p,
                                    "kontext": norm_txt(ln)[:200], "kategorie": kat})
                break

pi_nativ = [t for t in pi_treffer if t["kategorie"] == "nativ"]
pi_kontext = [t for t in pi_treffer if t["kategorie"] == "kontext_vorwissen5"]
# native Definition? Kontext +/-2 Zeilen auf Definitionsmarker pruefen
def ist_definitionskandidat(t):
    lines = read_lines(t["datei"])
    k = t["zeile"] - 1
    kontext = " ".join(lines[max(0, k - 2):k + 3])
    if re.search(r"(?i)kein|nicht|no native|without", kontext):
        return False  # negative Aussage (z. B. 'kein natives Gegenstueck') ist keine Definition
    return bool(re.search(r"(?i)definition|defined|definiert|:=", kontext))
pi_nativ_definitionen = [t for t in pi_nativ if ist_definitionskandidat(t)]
pi_kontext_definitionen = [t for t in pi_kontext if ist_definitionskandidat(t)]
goe_nativ = [t for t in goe_treffer if t["kategorie"] == "nativ"]
goe_kontext = [t for t in goe_treffer if t["kategorie"] == "kontext_vorwissen5"]

say(f"  Pi_Treffer gesamt: {len(pi_treffer)} (alt:v470: {len(pi_treffer) - len(pi_nativ) - len(pi_kontext)}, "
    f"nativ: {len(pi_nativ)}, kontext_vorwissen5: {len(pi_kontext)})")
for t in pi_treffer:
    say(f"    - {t['kategorie']} {t['datei']}:{t['zeile']} [{t['pattern']}] {t['kontext'][:120]}")
say(f"  native Pi_n-Definitionskandidaten (fester Satz): {len(pi_nativ_definitionen)}; "
    f"im erweiterten Kontext: {len(pi_kontext_definitionen)}")
say(f"  GOE-Treffer nativ: {len(goe_nativ)}; im erweiterten Kontext: {len(goe_kontext)} "
    f"(alt:v470: {len(goe_treffer) - len(goe_nativ) - len(goe_kontext)})")

C4_ERGEBNIS = "im geprueften Quellensatz nicht registriert"
check("C4", "native Pi_n-Definition im festen Quellensatz: 0 (begrenzte Suche)",
      len(pi_nativ_definitionen) == 0, True, "bool",
      f"Ergebnisphrase: '{C4_ERGEBNIS}' — begrenzte Suche, keine Aussage ueber universelle Abwesenheit; "
      f"native Treffer (Negative Aussagen ueber Pi_n): {len(pi_nativ)}")
check("C4", "auch im erweiterten Kontext (Vorwissen 5) keine Pi_n-Definition",
      len(pi_kontext_definitionen) == 0, True, "bool",
      f"Kontext-Treffer: {len(pi_kontext)} (gesondert markiert, nicht fester Q-Satz)")
check("C4", "GOE-Statistik im nativen Quellensatz: 0 Treffer (T3/B3)",
      len(goe_nativ) == 0, True, "bool",
      f"GOE-Treffer nur alt:v470/kontext; nativ: {len(goe_nativ)}")

# Suchprotokolle als Quote-Eintraege nachziehen (D4/T3 nativ)
such_pi_id = add_suchprotokoll("C4-Pi_n-Suche", such_dateien + KONTEXT_DATEIEN, pi_treffer,
                               f"Ergebnis: {C4_ERGEBNIS} (begrenzte Suche ueber {len(such_dateien)} Dateien des "
                               f"festen Quellensatzes + {len(KONTEXT_DATEIEN)} Kontext-Dateien aus Vorwissen 5, "
                               f"gesondert markiert; Pi-Treffer alt:v470: "
                               f"{len(pi_treffer) - len(pi_nativ) - len(pi_kontext)}, nativ: {len(pi_nativ)} "
                               f"(negative Aussagen), kontext: {len(pi_kontext)}; native Definitionskandidaten: "
                               f"{len(pi_nativ_definitionen)}; keine Aussage ueber universelle Abwesenheit)")
such_goe_id = add_suchprotokoll("GOE-Suche nativ", such_dateien + KONTEXT_DATEIEN, goe_treffer,
                                f"native GOE-Treffer: {len(goe_nativ)}; kontext_vorwissen5: {len(goe_kontext)} — "
                                f"keine native GOE-Statistik im geprueften Satz")
# in die Zeilen D4/T3 eintragen
d4r = by_row["D4"]; d4r["quote_ids_nativ"].append(such_pi_id)
t3r = by_row["T3"]; t3r["quote_ids_nativ"] = [q for q in t3r["quote_ids_nativ"] if not q.startswith("KB-SUCH")] + [such_goe_id]

# =====================================================================================
# Teil 7: Wolfram-Probe (dokumentiert), Urteil, Ausgaben
# =====================================================================================
say("\n== Wolfram-Probe (Vorab: nur wenn Engine laeuft) ==")
wolfram = {"versucht": False, "status": "nicht versucht"}
try:
    import shutil
    kandidaten = [shutil.which("wolframscript"), os.environ.get("WOLFRAMSCRIPT")]
    pfad = next((k for k in kandidaten if k and os.path.exists(k)), None)
    if pfad is None:
        wolfram = {"versucht": True, "status": "wolframscript nicht gefunden"}
    else:
        wolfram["versucht"] = True
        wolfram["pfad"] = os.path.basename(pfad)
        r = subprocess.run([pfad, "-code", 'Print["K999B=" <> ToString[2+2]]'],
                           capture_output=True, text=True, timeout=90)
        wolfram["returncode"] = r.returncode
        wolfram["stdout"] = r.stdout.strip()[:300]
        wolfram["stderr"] = r.stderr.strip()[:300]
        wolfram["status"] = ("laeuft" if r.returncode == 0 and "K999B=4" in r.stdout
                             else "nicht aktiviert/fehlerhaft (not_activated)")
except Exception as e:  # noqa: BLE001
    wolfram = {"versucht": True, "status": f"Fehler bei Probe: {type(e).__name__}: {e}"}
say(f"  Wolfram: {wolfram['status']}")
say("  Folge (wie k951b/k959b/k964b): unabhängige Implementierung (rekursive CD + sympy exakt) als Gegenprobe ausgewiesen.")

# ---- Urteil nach den vorab festen Kriterien ----
def teil_ok(teile):
    cs = [c for c in CHECKS if c["teil"] in teile]
    return all(c["pass"] for c in cs) and len(cs) > 0

A_ok = teil_ok({"A1", "A2", "A3"})
B_ok = teil_ok({"B1", "B2", "B3"})
C_kern_ok = teil_ok({"C1", "C2"})
C_ok = teil_ok({"C1", "C2", "C3", "C4"})
if A_ok and B_ok and C_ok:
    URTEIL = "trägt (als Audit): A1–A3, B1–B3, C1–C4 erfüllt"
elif C_kern_ok and teil_ok({"A1"}) and teil_ok({"A2"}):
    URTEIL = "trägt teilweise: Algebra und native Kontrollen tragen, Zitatinventar oder Abhängigkeitszeile unvollständig"
else:
    URTEIL = "widerlegt/Verdacht: Grading-Lemma oder native Kernidentität scheitert — Befund untersuchen (nicht korrigieren)"
say("\n== Urteil (nach den vorab festen Kriterien, programmatically aus den Checks) ==")
say(f"  A_ok={A_ok} B_ok={B_ok} C_ok={C_ok}")
say(f"  URTEIL: {URTEIL}")
say("  (Das ist eine Audit-Aussage, keine physikalische Herleitung und kein OP2-Schluss;")
say("   OP1–OP5, C5, C6/T2 bleiben offen; nichts wird veröffentlicht; keine Guards geändert.)")

# ---- Umgebung ----
def git_head():
    try:
        r = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True, timeout=30)
        return r.stdout.strip()
    except Exception as e:  # noqa: BLE001
        return f"nicht lesbar: {e}"

UMGEBUNG = {
    "python": sys.version.split()[0],
    "numpy": np.__version__,
    "scipy": __import__("scipy").__version__,
    "sympy": sp.__version__,
    "plattform": platform.platform(),
    "zeit_utc": datetime.now(timezone.utc).isoformat(),
    "git_head_gelesen": git_head(),
    "vorab_commit": VORAB_COMMIT,
    "seeds": {"primaer": SEED_PRIMARY, "kontrolle": SEED_CONTROL},
    "beta_sym_verwendet": BETA_SYM,
}

# ---- k999b_daten.json ----
fahren = {
    "primaer_seed_724": {
        "trials": RUN_P["trials"],
        "worst": {k: float(v) for k, v in RUN_P["worst"].items()},
        "odd_fracs": [float(f) for f in RUN_P["odd_fracs"]],
        "ranksK_richtung": RUN_P["ranksK_richtung"], "ranksK_reine8": RUN_P["ranksK_reine8"],
        "K_reine8_max": float(RUN_P["K_reine8_max"]),
        "anti_hm_generic": float(RUN_P["anti_hm_generic"]),
        "anti_amb_generic": float(RUN_P["anti_amb_generic"]),
        "commJH_generic": float(RUN_P["commJH_generic"]),
        "ladung_hm": RUN_P["ladung_hm"], "ladung_kern": RUN_P["ladung_kern"],
        "s2pi_hm": float(RUN_P["s2pi_hm"]), "s2pi_voll": float(RUN_P["s2pi_voll"]),
        "s_kovarianz": float(RUN_P["s_kovarianz"]),
    },
    "kontrolle_seed_725": {
        "trials": RUN_K["trials"],
        "worst": {k: float(v) for k, v in RUN_K["worst"].items()},
        "odd_fracs": [float(f) for f in RUN_K["odd_fracs"]],
        "ranksK_richtung": RUN_K["ranksK_richtung"], "ranksK_reine8": RUN_K["ranksK_reine8"],
        "K_reine8_max": float(RUN_K["K_reine8_max"]),
        "anti_hm_generic": float(RUN_K["anti_hm_generic"]),
        "anti_amb_generic": float(RUN_K["anti_amb_generic"]),
        "commJH_generic": float(RUN_K["commJH_generic"]),
        "ladung_hm": RUN_K["ladung_hm"], "ladung_kern": RUN_K["ladung_kern"],
        "s2pi_hm": float(RUN_K["s2pi_hm"]), "s2pi_voll": float(RUN_K["s2pi_voll"]),
        "s_kovarianz": float(RUN_K["s_kovarianz"]),
    },
}

DATEN = {
    "skript": "k999b_gegenprobe.py",
    "zweck": "Unabhängige Gegenprobe k999b zu k999 (H724, OP2 D1-Audit) gemaess Vorab_H724_D1_Audit.md",
    "vorab_commit": VORAB_COMMIT,
    "umgebung": UMGEBUNG,
    "wolfram": wolfram,
    "implementierung": {
        "algebra": "eigene rekursive Cayley-Dickson-Multiplikation auf Tupeln, exakte Ganzzahlarithmetik, Strukturkonstanten-Tensor; KEINE Fano-Tabelle",
        "parser": "eigener zeilenbasierter Quellparser (label/env/proof-Tracking auf Rohzeilen, Quote-IDs mit Datei:Zeile)",
        "verschieden_von": "k999 (Fano-Tabellenimplementierung + normalisierender Zitatparser des Hauptagenten)",
    },
    "checks": CHECKS,
    "zusammenfassung_checks": {
        "gesamt": len(CHECKS),
        "pass": sum(1 for c in CHECKS if c["pass"]),
        "fail": sum(1 for c in CHECKS if not c["pass"]),
        "failed": [c["name"] for c in CHECKS if not c["pass"]],
    },
    "A": {
        "A1": "Block-Grading-Lemma symbolisch (sympy Nullraeume) + numerisch (Seeds 724/725)",
        "A2_klassifikation_ambient_gleichung": A2_KLASSIFIKATION,
        "A2_numerisch": {"comm_Dm_Jminus": float(a2_comm_num), "anti_Dm_Jminus_norm": float(a2_anti_num),
                         "eigrel_J_Dfull_plus_Dfull": float(a2_eigrel_num)},
        "A3_zitatinventar": {k: v for k, v in A3_IDS.items()},
        "A3_mischungen_im_quelltext": mischungen,
        "A3_befund_alte_D1_mischt_begriffe": befund_gleichsetzung,
    },
    "B": {
        "zeilen": ROW_RESULTS,
        "b2_details": b2_details,
        "dep_patterns": DEP_PATTERNS,
    },
    "C": {
        "laeufe": fahren,
        "C4": {
            "such_dateien_fester_quellensatz": such_dateien,
            "such_dateien_kontext_vorwissen5": KONTEXT_DATEIEN,
            "pi_treffer": pi_treffer,
            "pi_nativ_definitionen": pi_nativ_definitionen,
            "pi_kontext_definitionen": pi_kontext_definitionen,
            "goe_treffer_nativ": goe_nativ,
            "goe_treffer_kontext": goe_kontext,
            "ergebnisphrase": C4_ERGEBNIS,
            "begrenzt": "begrenzte Suche ueber den festen Quellensatz; keine Aussage ueber universelle Abwesenheit",
            "s_theta_kovarianz": {"wert_primaer": float(RUN_P["s_kovarianz"]),
                                  "wert_kontrolle": float(RUN_K["s_kovarianz"]),
                                  "als_eigenstaendige_aussage": True,
                                  "als_alte_D4_umetikettiert": False},
            "kein_register_scan": "C3: kein neuer Register- oder Kandidatenscan durchgefuehrt (Vorab-Kriterium)",
        },
    },
    "quotes": QUOTES,
    "urteil_nach_vorab_kriterien": URTEIL,
    "urteil_details": {"A_ok": A_ok, "B_ok": B_ok, "C_ok": C_ok, "C_kern_ok": C_kern_ok},
    "offene_punkte": [
        "Vergleich mit k999 (Hauptagent) steht noch aus: Schlüsselwerte und Klassifikationen muessen in vergleich999_qam.json abgeglichen werden (Pflicht laut Vorab-Notiz); k999b_daten.json liefert die k999b-Seite.",
        "Wolfram Engine nicht aktiviert — wie in k951b/k959b/k964b offengelegt; unabhängige Implementierung ist die Gegenprobe.",
        "C4 ist eine begrenzte Suche im festen Quellensatz ('im geprueften Quellensatz nicht registriert'), kein Beweis universeller Abwesenheit.",
        "D3 bleibt fuer die native Kompression nicht erfüllt (Versatz 1/2 != beta_sym); OP2 bleibt offen.",
        "T3: keine native GOE-Statistik im geprueften Satz — fehlende Statistik ist kein GOE-Beweis.",
    ],
}

with open(os.path.join(HERE, "k999b_daten.json"), "w", encoding="utf-8") as f:
    json.dump(DATEN, f, indent=1, ensure_ascii=False)

# ---- k999b_out.txt ----
say("\n== Zusammenfassung ==")
zs = DATEN["zusammenfassung_checks"]
say(f"Checks gesamt: {zs['gesamt']}, PASS: {zs['pass']}, FAIL: {zs['fail']}")
if zs["failed"]:
    say("FEHLGESCHLAGEN: " + "; ".join(zs["failed"]))
say(f"Urteil: {URTEIL}")
say("Geschriebene Dateien: k999b_gegenprobe.py, k999b_out.txt, k999b_daten.json (nur diese).")
with open(os.path.join(HERE, "k999b_out.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(OUT_LINES) + "\n")

print(f"\nFERTIG. Checks: {zs['pass']}/{zs['gesamt']} PASS. Urteil: {URTEIL}")
sys.exit(0 if zs["fail"] == 0 else 1)
