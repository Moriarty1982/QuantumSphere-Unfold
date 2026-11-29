#!/usr/bin/env python3
"""k514 / H297: Frames auf der Achse b_S (elektrisch/magnetisch). Rolle des Kompensators.

Vorab-Notiz: Vorab_H297_Achse_Konvention.md (vor der Rechnung committet). Nicht blind.
Aufruf:  python3 k514_test_h297.py > k514_out.txt
Benötigt numpy, sympy; Qiskit (qiskit.quantum_info) für die Zwei-Qubit-Schaltungen aus r28.1,
sonst wird derselbe Teil mit numpy gerechnet und das vermerkt.

Konventionen (v4.9.0-r04.1): F = [E | B] (3x2), G = F^T F, rho = G / tr G
  = 1/2 (1 + b_S sigma_z + b_C sigma_x),  b_S = (E^2 - B^2)/2u,  b_C = E.B/u,  b_3 = |E x B|/u.
J_B: F -> F sigma_x (E <-> B),  T: F -> F sigma_z (B -> -B),  Dualitätsdrehung F -> F R(alpha),
D = Drehung um 90 Grad (z -> iz), auf Zuständen rho -> sigma_y rho sigma_y.
"""
import math
import numpy as np
import sympy as sp

TOL = 1e-12
ok_all = {}


def chk(key, name, cond, extra=""):
    ok_all.setdefault(key, []).append(bool(cond))
    print(f"  [{'ok' if cond else 'FEHLER'}] {name}{(' : ' + extra) if extra else ''}")


# ---------------------------------------------------------------- Grundobjekte
s0 = np.eye(2)
sx = np.array([[0, 1], [1, 0]], float)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.array([[1, 0], [0, -1]], float)
C_HC = (s0 + sx) / 2
A_HC = (s0 - sx) / 2
C_T = (s0 + sz) / 2
A_T = (s0 - sz) / 2

BETA = 0.5494056            # Zählpostulat (Register v5.7.0)
X = BETA ** 2
GAMMA = (1 + X) / (1 - X)   # gamma_L
EPS = math.atanh(BETA)


def rot(a):
    """Dualitätsdrehung auf dem Dublett: E' = E cos a - B sin a, B' = E sin a + B cos a."""
    return np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])


def state(E, B):
    F = np.column_stack([E, B]).astype(float)
    G = F.T @ F
    return G / np.trace(G)


def bloch(rho):
    rho = np.asarray(rho)
    return float(np.real(np.trace(rho @ sz))), float(np.real(np.trace(rho @ sx)))


def b3(E, B):
    u = (np.dot(E, E) + np.dot(B, B)) / 2
    return float(np.linalg.norm(np.cross(E, B)) / u)


def rho_of(bS, bC):
    return (s0 + bS * sz + bC * sx) / 2


ex, ey = np.array([1.0, 0, 0]), np.array([0, 1.0, 0])
# Frames auf b_S (H296 A3): E senkrecht B
FR_S = {
    "R": (ex, 0 * ey),
    "M": (ex, BETA * ey),
    "P": (ex, ey),
    "T": (BETA * ex, ey),
}
# Frames auf b_C (r70.1(c)): |E| = |B|, Winkel theta zwischen E und B, cos theta = b_C
def eb_angle(bc):
    th = math.acos(bc)
    return ex, np.array([math.cos(th), math.sin(th), 0.0])

FR_C = {"R": eb_angle(1.0), "M": eb_angle(1 / GAMMA), "P": eb_angle(0.0), "T": eb_angle(-1 / GAMMA)}

print("k514 / H297: Frames auf der Achse b_S, Rolle des Kompensators")
print(f"beta_sym = {BETA}, x = {X:.10f}, gamma_L = {GAMMA:.7f}, 1/gamma_L = {1/GAMMA:.7f}, eps = {EPS:.7f}")
print(f"Konvention F: p_+ = 1/(1+x) = {1/(1+X):.7f}, p_- = x/(1+x) = {X/(1+X):.7f}")

# ================================================================= Teil A
print("\n=== Teil A (erzwungen): Gewichte und Abbildungen an den Frames ===")
print("A1 Gewichte der Frames auf den Ports von 1/2(1 +- sigma_z) [C_T] und 1/2(1 +- sigma_x) [C_HC]")
target = {"R": 1.0, "M": 1 / (1 + X), "P": 0.5, "T": X / (1 + X)}
for label, FR in (("Frames auf b_S (Konvention des Autors)", FR_S), ("Frames auf b_C (r70)", FR_C)):
    print(f"  {label}")
    for n, (E, B) in FR.items():
        r = state(E, B)
        bS, bC = bloch(r)
        pT, pH = np.trace(r @ C_T), np.trace(r @ C_HC)
        print(f"    {n}: b = (b_S {bS:+.6f}, b_C {bC:+.6f}, b_3 {b3(E,B):.6f})   "
              f"p_+(C_T) = {pT:.6f}   p_+(C_HC) = {pH:.6f}   Soll Konv. F {target[n]:.6f}")
for n, (E, B) in FR_S.items():
    r = state(E, B)
    chk("A", f"b_S-Frames, {n}: Gewicht 1:x auf C_T", abs(np.trace(r @ C_T) - target[n]) < TOL)
    chk("A", f"b_S-Frames, {n}: C_HC zeigt 1/2 : 1/2", abs(np.trace(r @ C_HC) - 0.5) < TOL)
for n, (E, B) in FR_C.items():
    r = state(E, B)
    chk("A", f"b_C-Frames, {n}: Gewicht 1:x auf C_HC", abs(np.trace(r @ C_HC) - target[n]) < TOL)
    chk("A", f"b_C-Frames, {n}: C_T zeigt 1/2 : 1/2", abs(np.trace(r @ C_T) - 0.5) < TOL)

print("A2 Wirkung von J_B, T, D auf (b_S, b_C) und auf die Frames")
maps = {"J_B": sx, "T": sz, "D": rot(math.pi / 2)}
rng = np.random.default_rng(514)
for mname, Mx in maps.items():
    worst = 0.0
    sign = {"J_B": (-1, 1), "T": (1, -1), "D": (-1, -1)}[mname]
    for _ in range(2000):
        E, B = rng.normal(size=3), rng.normal(size=3)
        F = np.column_stack([E, B]) @ Mx
        bS0, bC0 = bloch(state(E, B))
        bS1, bC1 = bloch(state(F[:, 0], F[:, 1]))
        worst = max(worst, abs(bS1 - sign[0] * bS0), abs(bC1 - sign[1] * bC0))
    chk("A", f"{mname}: (b_S, b_C) -> ({sign[0]:+d} b_S, {sign[1]:+d} b_C), 2000 Zufallsfelder", worst < TOL, f"max. Rest {worst:.1e}")


def which(rho, FR):
    out = [n for n, (E, B) in FR.items() if np.allclose(rho, state(E, B), atol=1e-12)]
    return out[0] if out else "(kein Frame: Gegenpol von R)"


for label, FR in (("b_S", FR_S), ("b_C", FR_C)):
    for mname, Mx in maps.items():
        img = {}
        for n, (E, B) in FR.items():
            F = np.column_stack([E, B]) @ Mx
            img[n] = which(state(F[:, 0], F[:, 1]), FR)
        print(f"    Frames auf {label}, {mname}: " + ", ".join(f"{k} -> {v}" for k, v in img.items()))
        if label == "b_S":
            if mname in ("J_B", "D"):
                chk("A", f"b_S-Frames: {mname} tauscht M und T, lässt P fest", img["M"] == "T" and img["T"] == "M" and img["P"] == "P")
            else:
                chk("A", "b_S-Frames: T lässt alle vier fest", all(img[k] == k for k in img))
        else:
            if mname in ("T", "D"):
                chk("A", f"b_C-Frames: {mname} tauscht M und T", img["M"] == "T" and img["T"] == "M")
            else:
                chk("A", "b_C-Frames: J_B lässt alle vier fest (r70.1(d))", all(img[k] == k for k in img))

print("A3 Richtung des Energieflusses E x B und Parität an den b_S-Frames")
for mname, Mx in maps.items():
    E, B = FR_S["M"]
    F = np.column_stack([E, B]) @ Mx
    s_old, s_new = np.cross(E, B)[2], np.cross(F[:, 0], F[:, 1])[2]
    print(f"    {mname} auf M: (E x B)_z {s_old:+.6f} -> {s_new:+.6f}")
    want = {"J_B": -1, "T": -1, "D": +1}[mname]
    chk("A", f"{mname}: Vorzeichen des Flusses {'bleibt' if want > 0 else 'kehrt um'}", np.sign(s_new) == want * np.sign(s_old))
# Parität: E -> -E, B -> B, also b_C -> -b_C (E.B ist Pseudoskalar), b_S bleibt
for label, FR in (("b_S", FR_S), ("b_C", FR_C)):
    img = {n: which(state(-E, B), FR) for n, (E, B) in FR.items()}
    print(f"    Parität, Frames auf {label}: " + ", ".join(f"{k} -> {v}" for k, v in img.items()))
    if label == "b_S":
        chk("A", "b_S-Frames sind einzeln paritätsinvariant", all(img[k] == k for k in img))
    else:
        chk("A", "b_C-Frames: Parität tauscht M und T", img["M"] == "T" and img["T"] == "M")

print("A4 C_T ist das Bild von C_HC unter der Dualitätsdrehung um 45 Grad (r07.2)")
for a in (math.pi / 4, -math.pi / 4):
    R = rot(a)
    print(f"    alpha = {math.degrees(a):+.0f} Grad: R^T C_HC R = C_T ? {np.allclose(R.T @ C_HC @ R, C_T)};  = A_T ? {np.allclose(R.T @ C_HC @ R, A_T)}")
Rq = rot(math.pi / 4)
aq = math.pi / 4 if np.allclose(Rq.T @ C_HC @ Rq, C_T) else -math.pi / 4
Rq = rot(aq)
chk("A", f"R^T C_HC R = C_T bei alpha = {math.degrees(aq):+.0f} Grad", np.allclose(Rq.T @ C_HC @ Rq, C_T))
chk("A", "dieselbe Drehung führt J_B = sigma_x in T = sigma_z über", np.allclose(Rq.T @ sx @ Rq, sz))
chk("A", "und T = sigma_z in -J_B", np.allclose(Rq.T @ sz @ Rq, -sx))
chk("A", "sigma_y (D) bleibt fest", np.allclose(Rq.T @ sy @ Rq, sy))

# symbolisch: Gewichte
e1, e2, e3, m1, m2, m3, ph = sp.symbols("e1 e2 e3 m1 m2 m3 varphi", real=True)
Es, Bs = sp.Matrix([e1, e2, e3]), sp.Matrix([m1, m2, m3])
Fs = Es.row_join(Bs)
Gs = Fs.T * Fs
us = (Es.dot(Es) + Bs.dot(Bs)) / 2
CTs, CHs = sp.Matrix([[1, 0], [0, 0]]), sp.Matrix([[1, 1], [1, 1]]) / 2
chk("A", "symbolisch: tr(G C_T) = E^2 = u(1 + b_S)", sp.simplify((Gs * CTs).trace() - Es.dot(Es)) == 0)
chk("A", "symbolisch: tr(G C_HC) = u + E.B (r04.3)", sp.simplify((Gs * CHs).trace() - us - Es.dot(Bs)) == 0)

# ================================================================= Teil B
print("\n=== Teil B (V1): die Sätze des Bestands mit C_T statt C_HC ===")
print("B1 r04.3: Portdifferenz D(phi) = Im(e^{i phi} s) = 2u b.(sin phi, cos phi), b = (b_S, b_C)")
ssym = (Es.dot(Es) - Bs.dot(Bs)) + 2 * sp.I * Es.dot(Bs)
Dphi = sp.im(sp.expand(sp.exp(sp.I * ph) * ssym, complex=True))
rhs = (Es.dot(Es) - Bs.dot(Bs)) * sp.sin(ph) + 2 * Es.dot(Bs) * sp.cos(ph)
chk("B", "D(phi) = (E^2 - B^2) sin phi + 2 E.B cos phi", sp.simplify(Dphi - rhs) == 0)
chk("B", "phi = 0: D = 2 E.B (Kompensator, sigma_x)", sp.simplify(Dphi.subs(ph, 0) - 2 * Es.dot(Bs)) == 0)
chk("B", "phi = pi/2: D = E^2 - B^2 = tr(G C_T) - tr(G A_T) (Port von V1, sigma_z)",
    sp.simplify(Dphi.subs(ph, sp.pi / 2) - (Es.dot(Es) - Bs.dot(Bs))) == 0)

print("B2 r27.1(a): selektive Schritte")
al = sp.symbols("alpha", real=True)
Rs = sp.Matrix([[sp.cos(al), sp.sin(al)], [-sp.sin(al), sp.cos(al)]])
chk("B", "C_T R_alpha C_T = cos(alpha) C_T (symbolisch)", sp.simplify(CTs * Rs * CTs - sp.cos(al) * CTs) == sp.zeros(2))
chk("B", "C_HC R_alpha C_HC = cos(alpha) C_HC (Bestand, r10.1)", sp.simplify(CHs * Rs * CHs - sp.cos(al) * CHs) == sp.zeros(2))
n20 = next(n for n in range(1, 100) if sp.Rational(3, 4) ** n < sp.Rational(1, 256))
chk("B", "(3/4)^n < 1/256 zuerst bei n = 20", n20 == 20, f"n = {n20}")


def nonsel(rho, C, A):
    return C @ rho @ C + A @ rho @ A


def step(rho, a, C, A):
    R = rot(a)
    return nonsel(R.T @ rho @ R, C, A)


print("B3 r27.1(b): ein nicht selektiver Schritt von R (jetzt b_S = 1, reines E-Feld)")
rR = state(*FR_S["R"])
r1 = step(rR, math.pi / 6, C_T, A_T)
bS, bC = bloch(r1)
ev = np.sort(np.linalg.eigvalsh(r1))[::-1]
ent = -sum(p * math.log2(p) for p in ev)
print(f"    alpha = pi/6: b = ({bS:.6f}, {bC:.6f}), Eigenwerte {ev[0]:.6f}, {ev[1]:.6f}, Entropie {ent:.6f} bit")
chk("B", "Hopf-Zustand: |b| = 1/2, Eigenwerte 3/4 und 1/4, Entropie 0,811 bit",
    abs(bS - 0.5) < TOL and abs(bC) < TOL and abs(ev[0] - 0.75) < TOL and abs(ent - 0.8112781245) < 1e-9)
ak = math.atan(BETA)
r1k = step(rR, ak, C_T, A_T)
bSk, bCk = bloch(r1k)
surv = float(np.trace(C_T @ rot(ak).T @ rR @ rot(ak) @ C_T))
print(f"    Kickwinkel arctan(beta_sym) = {math.degrees(ak):.4f} Grad: b_S = {bSk:.7f}, Überleben cos^2 = {surv:.7f}")
chk("B", "b_S = 1/gamma_L und Überleben = 1/(1+x) = p_+ von M", abs(bSk - 1 / GAMMA) < TOL and abs(surv - 1 / (1 + X)) < TOL and abs(bCk) < TOL)

print("B4 r27.1(c): nicht selektive Schritte ziehen b zusammen")
worst, mono = 0.0, True
for _ in range(500):
    v = rng.normal(size=2)
    v = v / np.linalg.norm(v) * rng.uniform(0, 1)
    rho = rho_of(*v)
    a = rng.uniform(0.05, math.pi / 2 - 0.05)
    rho = step(rho, a, C_T, A_T)
    prev = bloch(rho)
    worst = max(worst, abs(prev[1]))
    for _ in range(40):
        rho = step(rho, a, C_T, A_T)
        cur = bloch(rho)
        worst = max(worst, abs(cur[1]), abs(abs(cur[0]) - abs(math.cos(2 * a)) * abs(prev[0])))
        prev = cur
chk("B", "nach dem ersten Schritt auf der Achse b_S, danach Faktor |cos 2 alpha| je Schritt (500 Zustände, 40 Schritte)", worst < 1e-12, f"max. Rest {worst:.1e}")

print("B5 r28.1(a),(b): das Tachyon als Messgerät (gesteuertes W, Zwei-Qubit-Schaltung)")
try:
    from qiskit.quantum_info import DensityMatrix, Operator, partial_trace
    HAVE_QISKIT = True
    import qiskit
    print(f"    Qiskit {qiskit.__version__} (quantum_info, Dichtematrizen)")
except Exception as exc:  # pragma: no cover
    HAVE_QISKIT = False
    print(f"    Qiskit nicht verfügbar ({exc}); Rechnung mit numpy")


def measure_with_device(rho_sys, rho_dev, W, P_plus, P_minus):
    """System-Port steuert W auf dem Gerät. Gibt den reduzierten Systemzustand zurück.
    Qubit-Reihenfolge: System (x) Gerät (numpy kron); in Qiskit Gerät = Qubit 0, System = Qubit 1."""
    U = np.kron(P_plus, np.eye(2)) + np.kron(P_minus, W)
    tot = np.kron(rho_sys, rho_dev)
    if HAVE_QISKIT:
        dm = DensityMatrix(tot).evolve(Operator(U))
        red = partial_trace(dm, [0]).data
    else:
        out = (U @ tot @ U.conj().T).reshape(2, 2, 2, 2)
        red = np.einsum("ikjk->ij", out)
    return red


def coherence_factor(rho_sys, red, P_plus, P_minus):
    c0 = P_plus @ rho_sys @ P_minus
    c1 = P_plus @ red @ P_minus
    return float(np.linalg.norm(c1) / np.linalg.norm(c0))


for label, (Pp, Pm, axis_op, axis_name, other_op, other_name, r_ref, t_ref) in {
    "Bestand (Achse b_C, Ports von C_HC)": (C_HC, A_HC, sx, "J_B", sz, "T", rho_of(0, 1), rho_of(0, -1)),
    "V1 (Achse b_S, Ports von C_T)": (C_T, A_T, sz, "T", sx, "J_B", rho_of(1, 0), rho_of(-1, 0)),
}.items():
    print(f"  {label}")
    Rr = rot(math.pi / 6)
    sys_state = Rr.T @ r_ref @ Rr            # R nach einer Drehung um pi/6 (rein, b um 60 Grad gedreht)
    res = {}
    for wname, W in ((axis_name, axis_op), (other_name, other_op), ("C=-1", -np.eye(2))):
        red = measure_with_device(sys_state, t_ref, W, Pp, Pm)
        Dval = coherence_factor(sys_state, red, Pp, Pm)
        Dtr = abs(np.trace(t_ref @ W))
        pw = sorted([float(np.real(np.trace(red @ Pp))), float(np.real(np.trace(red @ Pm)))], reverse=True)
        res[wname] = (Dval, Dtr, pw)
        print(f"    Tachyon im Bezugszustand, Kopplung {wname:5s}: D (Schaltung) = {Dval:.6f}, |tr(rho_dev W)| = {Dtr:.6f}, Portgewichte {pw[0]:.4f}, {pw[1]:.4f}")
    key = "B" if label.startswith("V1") else "A"
    chk(key, f"ideal (D = 0) über {other_name}, keine Messung (D = 1) über {axis_name} und C = -1, Gewichte 3/4 und 1/4",
        res[other_name][0] < TOL and abs(res[axis_name][0] - 1) < TOL and abs(res["C=-1"][0] - 1) < TOL
        and abs(res[other_name][2][0] - 0.75) < TOL and all(abs(v[0] - v[1]) < TOL for v in res.values()))
    # (b) Tachyon als Bild des Systems selbst
    dev = (sy @ sys_state @ sy).real
    resb = {}
    for wname, W in ((axis_name, axis_op), (other_name, other_op)):
        red = measure_with_device(sys_state, dev, W, Pp, Pm)
        resb[wname] = coherence_factor(sys_state, red, Pp, Pm)
    print(f"    Tachyon als Bild des Systems: D über {axis_name} = {resb[axis_name]:.4f}, über {other_name} = {resb[other_name]:.4f}")
    chk(key, f"D = 0,50 über {axis_name} und 0,87 über {other_name}",
        abs(resb[axis_name] - 0.5) < TOL and abs(resb[other_name] - math.sqrt(3) / 2) < TOL)

print("B6 r28.1(c): Teiltausch mit dem eigenen Tachyon-Bild")
SWAP = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], complex)
worst = 0.0
for _ in range(200):
    v = rng.normal(size=2)
    v = v / np.linalg.norm(v) * rng.uniform(0, 1)
    rho = rho_of(*v).astype(complex)
    th = rng.uniform(0, math.pi / 2)
    U = math.cos(th) * np.eye(4) - 1j * math.sin(th) * SWAP
    tot = np.kron(rho, sy @ rho @ sy)
    if HAVE_QISKIT:
        red = partial_trace(DensityMatrix(tot).evolve(Operator(U)), [0]).data
    else:
        red = np.einsum("ikjk->ij", (U @ tot @ U.conj().T).reshape(2, 2, 2, 2))
    b0, b1 = np.array(bloch(rho)), np.array(bloch(red))
    worst = max(worst, float(np.linalg.norm(b1 - math.cos(2 * th) * b0)))
chk("B", "b -> cos(2 theta) b, unabhängig von der Achse (200 Zustände)", worst < 1e-12, f"max. Rest {worst:.1e}")

print("B7 r70.1(b)-(d) und r70.2(a)-(d) mit C_T")
eta, bt = sp.symbols("eta beta", positive=True)
# Schub quer zum reinen E-Feld: E = (1,0,0), B = 0, v = tanh(eta) e_z
g, v = sp.cosh(eta), sp.tanh(eta)
E0, B0, vv = sp.Matrix([1, 0, 0]), sp.Matrix([0, 0, 0]), sp.Matrix([0, 0, v])
E1 = g * (E0 + vv.cross(B0))
B1 = g * (B0 - vv.cross(E0))
u1 = (E1.dot(E1) + B1.dot(B1)) / 2
bS1 = sp.simplify(((E1.dot(E1) - B1.dot(B1)) / (2 * u1)).rewrite(sp.exp))
bC1 = sp.simplify(E1.dot(B1) / u1)
b31 = sp.simplify((E1.cross(B1).norm() / u1).rewrite(sp.exp))
chk("B", "r70.1(b): Schub eta quer zum reinen E-Feld: b_S = sech 2eta",
    sp.simplify((bS1 - sp.sech(2 * eta)).rewrite(sp.exp)) == 0)
chk("B", "                                              b_C = 0", bC1 == 0)
chk("B", "                                              b_3 = tanh 2eta",
    all(abs(float((b31 - sp.tanh(2 * eta)).subs(eta, t))) < 1e-14 for t in (0.1, 0.6176, 1.3, 2.7)))
chk("B", "                                              |B|/|E| = tanh eta", sp.simplify(B1.norm() / E1.norm() - sp.tanh(eta)) == 0)
chk("B", "r70.1(c): p_+ = 1/(1+x) gibt b_S = (1-x)/(1+x) = sech(2 artanh beta)",
    sp.simplify(sp.expand_trig(sp.cosh(2 * sp.atanh(bt))) - (1 + bt**2) / (1 - bt**2)) == 0)
# Lauf 1 (k514_out_lauf1_fehlerhaft.txt) meldete hier FEHLER: sympy vereinfachte sech(2 artanh beta) in der Form
# .rewrite(exp) nicht bis 0. Kein Rechenfehler; die Prüfung nutzt jetzt cosh(2 artanh beta) = (1+beta^2)/(1-beta^2).
print(f"    Lage: R b_S = 1 (|B|/|E| = 0), M b_S = {1/GAMMA:.6f} (|B|/|E| = {BETA}), P b_3 = 1 (|B| = |E|), T b_S = {-1/GAMMA:.6f} (|E|/|B| = {BETA})")
print(f"    Winkel vom Pol: 0, {math.degrees(math.acos(1/GAMMA)):.2f}, 90, {math.degrees(math.acos(-1/GAMMA)):.2f} Grad; b_3(M) = tanh 2eps = {math.tanh(2*EPS):.6f}")
chk("B", "r70.1(d) neu: D und J_B tauschen M und T, T lässt alle vier fest (siehe A2)", all(ok_all["A"]))
chk("B", "r70.2(a): p_+ = (1 + b_S)/2 = E^2/(2u)", sp.simplify((Gs * CTs).trace() / (2 * us) - Es.dot(Es) / (2 * us)) == 0)
Fk = Fs * CTs
chk("B", "r70.2(b): behaltener Teil F C_T = [E | 0], Pol b_S = 1 (Frame R); entfernter Teil [0 | B], Pol b_S = -1",
    Fk == Es.row_join(sp.zeros(3, 1)) and Fs * (sp.eye(2) - CTs) == sp.zeros(3, 1).row_join(Bs))
bSs, bCs = sp.symbols("b_S b_C", real=True)
rs = (sp.eye(2) + bSs * sp.Matrix([[1, 0], [0, -1]]) + bCs * sp.Matrix([[0, 1], [1, 0]])) / 2
ATs = sp.eye(2) - CTs
chk("B", "r70.2(c): nicht selektiver Schritt = Projektion (b_S, b_C) -> (b_S, 0)",
    sp.simplify(CTs * rs * CTs + ATs * rs * ATs - rs.subs(bCs, 0)) == sp.zeros(2))
chk("B", "r70.2(d): Weg 2 (Drehung um arctan beta, dann nicht selektiv) gibt b_S = cos 2alpha = 1/gamma_L, p_+ = cos^2 alpha",
    sp.simplify(sp.cos(2 * sp.atan(bt)) - (1 - bt**2) / (1 + bt**2)) == 0 and abs(bSk - 1 / GAMMA) < TOL)
print(f"    Weg 1 (Schub eps): b_3 = {math.tanh(2*EPS):.6f}; Weg 2: kein einzelner Feldzustand (gemischt, |b| = {abs(bSk):.6f})")

# ================================================================= Teil C
print("\n=== Teil C (V2): C_HC bleibt Port, Frames auf b_S ===")
for n, (E, B) in FR_S.items():
    print(f"    {n}: p_+(C_HC) = {np.trace(state(E,B) @ C_HC):.6f}")
chk("C", "alle vier Frames haben auf C_HC die Gewichte 1/2 : 1/2 (keine Unterscheidung)",
    all(abs(np.trace(state(E, B) @ C_HC) - 0.5) < TOL for E, B in FR_S.values()))
for a, nm in ((math.pi / 6, "pi/6"), (ak, "arctan beta")):
    R = rot(a)
    rr = R.T @ rR @ R
    sv = float(np.trace(C_HC @ rr))
    r2 = nonsel(rr, C_HC, A_HC)
    bS2, bC2 = bloch(r2)
    print(f"    von R, alpha = {nm}: Überleben am Port C_HC = {sv:.6f} (cos^2 alpha = {math.cos(a)**2:.6f}; 1/2(1 + sin 2alpha) = {(1+abs(math.sin(2*a)))/2:.6f}), "
          f"danach b = ({bS2:.6f}, {bC2:.6f})")
R6 = rot(math.pi / 6)
r2 = nonsel(R6.T @ rR @ R6, C_HC, A_HC)
chk("C", "r27.1(b) gilt unter V2 nicht: ein Schritt bei pi/6 von R gibt |b| = sin 60 Grad = 0,866, nicht 1/2",
    abs(abs(bloch(r2)[1]) - math.sqrt(3) / 2) < TOL and abs(bloch(r2)[0]) < TOL)
Rk = rot(ak)
r2k = nonsel(Rk.T @ rR @ Rk, C_HC, A_HC)
chk("C", "r70.2(d) gilt unter V2 nicht: Weg 2 endet bei |b_C| = sin 2alpha = b_3(M), auf der anderen Achse, nicht bei 1/gamma_L",
    abs(abs(bloch(r2k)[1]) - math.tanh(2 * EPS)) < 1e-12 and abs(bloch(r2k)[0]) < TOL)
sv0 = float(np.trace(C_HC @ rR))
chk("C", "Überleben des ersten selektiven Schritts von R ist 1/2(1 +- sin 2alpha), bei alpha -> 0 also 1/2 statt 1", abs(sv0 - 0.5) < TOL)
first = nonsel(rR, C_HC, A_HC)
chk("C", "der nicht selektive Schritt ohne Drehung führt R sofort nach b = 0 (Lichtpunkt)", np.allclose(first, s0 / 2))

# ================================================================= Teil D
print("\n=== Teil D: Liste der Umdeutungen unter V1 ===")
rows = [
    ("r04.2(a), r07, K2.1 (Materie b_S > 0, Tachyon b_S < 0, Licht Mitte)", "unverändert; jetzt dieselbe Achse wie die Frames"),
    ("r04.3 (Interferometer misst b längs der Referenzphase)", "unverändert; Port der Frames ist phi = pi/2 statt phi = 0"),
    ("r22 Konvention F, Gewichte 1 : x, x -> 1/x, P bei b = 0", "Zahlen unverändert; 'compensator port holding p_+' wird 'Port von C_T = 1/2(1 + T), elektrischer Anteil'"),
    ("r22/r21/r27 'T ist das J_B-Bild'", "gilt an den Frames wieder wörtlich; J_B und D stimmen dort überein bis auf die Flussrichtung"),
    ("r28 Korrektur (Tachyon-Abbildung ist D, J_B lässt Ports fest)", "Satz über C_HC bleibt wahr; für die Ports von C_T tauschen J_B und D beide"),
    ("r27.1(a) C5-Faktor 3/4 als selektiver Schritt", "Algebra gleich; der C5-Kompensator C_HC (r03, r10) ist aber nicht mehr der Port der Frames (45 Grad Dualitätsdrehung dazwischen)"),
    ("r27.1(b),(c) Hopf-Zustand, Kickwinkel, Fluss zum Lichtpunkt", "Zahlen unverändert, mit C_T; R ist das reine E-Feld"),
    ("r28.1(a) Tachyon misst ideal über T", "dreht sich um: ideal über J_B (E <-> B), nicht über T und nicht über C = -1"),
    ("r28.1(b) D = 0,50 über J_B, 0,87 über T", "vertauscht: 0,50 über T, 0,87 über J_B"),
    ("r28.1(c) Teiltausch", "unverändert (achsenunabhängig)"),
    ("r70.1(a)", "unverändert"),
    ("r70.1(b),(c) Lage der Frames", "Meridian b_S statt b_C; R reines E-Feld statt E = B; Winkel 0, 57,57, 90, 122,43 Grad bleiben als Winkel vom Pol, nicht mehr als Winkel zwischen E und B (E steht senkrecht auf B, |B|/|E| = 0, beta, 1, 1/beta)"),
    ("r70.1(d)", "neu: D und J_B tauschen M und T, T lässt alle vier fest"),
    ("r70.2", "bleibt als Satz über C_HC; für die Frames gilt derselbe Satz mit C_T und b_S"),
    ("r70.3, r66, r24 (Höhen, gamma_L, |b|)", "unverändert"),
    ("Parität", "neu: b_S-Frames sind paritätsinvariant; auf b_C waren M und T Paritätsbilder"),
    ("H296", "wird zur Lesart der Konvention; kein Wert ändert sich"),
]
for a, b in rows:
    print(f"  - {a}\n      -> {b}")

# ================================================================= Urteil
print("\n=== Kriterien ===")
K1 = all(ok_all["A"])
K2 = all(ok_all["B"])
Cok = all(ok_all["C"])
print(f"K1 (Teil A exakt): {'erfüllt' if K1 else 'NICHT erfüllt'} ({sum(ok_all['A'])}/{len(ok_all['A'])} Prüfungen)")
print(f"K2 (V1: Sätze aus Teil B mit denselben Zahlen): {'erfüllt' if K2 else 'NICHT erfüllt'} ({sum(ok_all['B'])}/{len(ok_all['B'])} Prüfungen)")
print(f"Teil C (V2 verliert r27.1(b) und r70.2(d)): {'bestätigt' if Cok else 'NICHT bestätigt'} ({sum(ok_all['C'])}/{len(ok_all['C'])} Prüfungen)")
print("K3 (kein hergeleitetes Ergebnis widerspricht V1): Bewertung in der Ergebnis-Notiz anhand von Teil D;")
print("    das Skript findet keinen Widerspruch, aber eine Umdeutung mit Preis: Der C5-Kompensator C_HC und der Port der Frames")
print("    sind unter V1 zwei verschiedene Projektoren (45 Grad Dualitätsdrehung).")
