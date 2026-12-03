"""H411 (k639): Folgt "geladenes Lepton im Kern" aus Massenwand (K1), Ruhe-Rate (K2) oder Koide-/Sektorablesung (K3)?  Vorab: Vorab_H411.md.  OHNE Urteil.
Aufruf aus diesem Ordner: python3 k639_test_h411.py > k639_out.txt   (numpy, scipy; Pfade relativ zum Skript).
Bausteine (Kopie aus ../vorzeichenbit_s6_h410/k638_test_h410.py und ../spin_lift_kreis_h247/k464_test_h247.py): Cayley-Dickson-Produkt, L, R, G, Q^L_u, P0, P3, P3bar, psi.
I = sign(c) R(e8); E+ = {v in C (x) S : I v = i v}, P_E = (1 - iI)/2.  W+ = Q^L_{+e8}, W- = Q^L_{-e8}.
Teile: A (G auf E+, Tausch S), C-K1 (G-Wand, Ladungen, Jackiw-Rebbi), C-K2 (Ruhe-Raten gegen Massen), C-K3 (a: Feld F, b: H170-Vektoren), Tabelle D."""
import importlib.util, io, contextlib, os
import numpy as np
from scipy.linalg import expm
np.set_printoptions(linewidth=200, suppress=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, "..", ".."))

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
N = 16; E = np.eye(N); I16 = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
def Lop(x): return np.array([mul(x, E[i]) for i in range(N)]).T
def Rop(x): return np.array([mul(E[i], x) for i in range(N)]).T
def nrm(M): return float(np.linalg.norm(M))
def comm(A, B): return A @ B - B @ A
L8 = Lop(E[8]); R8 = Rop(E[8]); G = -0.5 * L8 - R8
with contextlib.redirect_stdout(io.StringIO()):
    _spec = importlib.util.spec_from_file_location("fs", os.path.join(RES, "op3_family_su2_right_action_2026_11_14.py"))
    fs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(fs)
    PSI, SU3, P0, Pc, P3, P3b, Qstar_fs = fs.setup()
assert nrm(np.imag(PSI)) < 1e-14; PSI = np.real(PSI)
def QL(u): return P0 @ (0.5 * I16 - 0.5j * Lop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
WAHL = {"W+": QL(E[8]), "W-": QL(-E[8])}      # W+ = Q^L_{+e8}, W- = Q^L_{-e8}
SPEC = [0.0, 1 / 3, 2 / 3, 1.0]
def qproj(Q, q):
    P = I16.astype(complex)
    for q2 in SPEC:
        if abs(q2 - q) > 1e-12: P = P @ (Q - q2 * I16) / (q - q2)
    return P
def qname(q): return {0.0: "0", 1/3: "1/3", 2/3: "2/3", 1.0: "1"}[q]
Pk = np.zeros((N, N)); Pk[0, 0] = Pk[8, 8] = 1
Pd = np.zeros((N, N)); Pd[7, 7] = Pd[15, 15] = 1
Pcol = I16 - P0
M1 = L8 @ G            # Gamma_8 G  (Gamma_8 = L(e8)), H375
J = M1 - 0.5 * I16     # H288: Gamma_8 G = 1/2 + J

print("=" * 112); print("H411 (k639): geladenes Lepton im Kern?  Python (numpy), Sedenionen 16-dim.  OHNE Urteil."); print("=" * 112)
print(f"Bausteine: [G,R8] = {nrm(comm(G,R8)):.1e}; Spektrum Q^L_(+e8) auf C(x)S (Vielfachheiten 2,6,6,2): " +
      str([int(round(np.trace(qproj(WAHL['W+'], q)).real)) for q in SPEC]) + "; Gamma8 G = 1/2 + J mit J^2 = 1: " + f"{nrm(J @ J - I16):.1e}; J = +1 auf Kern: {nrm(J @ Pk - Pk):.1e}, -1 auf Rest: {nrm(J @ (I16 - Pk) + (I16 - Pk)):.1e}")
print(f"G^2 = -9/4 auf Kern: {nrm((G@G)@Pk + 9/4*Pk):.1e}; G^2 = -1/4 auf Rest: {nrm((G@G)@(I16-Pk) + (I16-Pk)/4):.1e}")

KINK = {"Antikink (Kern)": (I16 + J) / 2, "Kink (14 Richtungen)": (I16 - J) / 2}   # Nullmoden: Antikink lam=3/2, Kink lam=-1/2 (H375)
tabD = {}
KERNQ = {}
for sc in (+1, -1):
    I = sc * R8
    PE = (I16 - 1j * I) / 2
    print("\n" + "#" * 112); print(f"##### sign(c) = {sc:+d}:  I = {sc:+d} R(e8);  Spur P_E = {np.trace(PE).real:.3f};  P_E Projektor: {nrm(PE@PE-PE):.1e}")
    # ---------------------------------------------------------------- Teil A
    print("\n--- Teil A: G auf E+ ---")
    print(f"  [G, P_E] = {nrm(comm(G,PE)):.1e};  [Gamma8 G, P_E] = {nrm(comm(M1,PE)):.1e};  [J, P_E] = {nrm(comm(J,PE)):.1e};  [Pk,P_E] = {nrm(comm(Pk,PE)):.1e}; [Pd,P_E] = {nrm(comm(Pd,PE)):.1e}")
    lines = {}
    lines["Kern"] = PE @ Pk; lines["Richtungen e7/e15"] = PE @ Pd; lines["farbig 3"] = PE @ P3; lines["farbig 3bar"] = PE @ P3b
    for nmL, PL in lines.items():
        d = np.trace(PL).real; g2 = -np.trace(PL @ G @ G).real / d
        gi = np.trace(PL @ G).real if False else (np.trace(PL @ G) / d / 1j).real
        print(f"  Zustandslinie {nmL:18s}: Dim {d:.0f}; |G| = {np.sqrt(g2):.4f} (G^2 = -|G|^2 auf Raum: {nrm((G@G+g2*I16)@PL):.1e}); G/i = {gi:+.4f}; I-Wert: I = i auf Raum: {nrm((I-1j*I16)@PL):.1e}")
    # Kontrolle: G = -|G| * I auf E+ (gleich bei c>0; Vorzeichen -sign(c)? ausgeben)
    Gabs = (-G @ G).real
    wH, VH = np.linalg.eigh((lambda M: (M + M.conj().T) / 2)(-(G @ G)))      # H = |G|^2 (positiv)
    Hroot = VH @ np.diag(np.sqrt(np.clip(wH, 0, None))) @ VH.conj().T       # |G| als Operator
    print(f"  Kontrolle G = -|G| I auf E+: ||(G + |G| I) P_E|| = {nrm((G + Hroot @ I) @ PE):.4f};  G = +|G| I auf E+: ||(G - |G| I) P_E|| = {nrm((G - Hroot @ I) @ PE):.4f}  (G = -sign(c)|G| I erwartet)")
    # Tausch S der zwei neutralen Linien
    kv = PE @ E[0]; kv = kv / np.linalg.norm(kv); dv = PE @ E[7]; dv = dv / np.linalg.norm(dv)
    print(f"  Kernlinie, Richtungslinie Einheitsvektoren in E+: <k|d> = {abs(np.vdot(kv,dv)):.1e}; |k> = (1 - i sc e8)/sqrt2-Form: P_E e8 - i*sc*P_E 1 = {nrm(PE@E[8] - 1j*sc*(PE@E[0])):.1e}")
    S = (I16 - PE) + PE - np.outer(kv, kv.conj()) - np.outer(dv, dv.conj()) + np.outer(kv, dv.conj()) + np.outer(dv, kv.conj())
    print(f"  Tausch S: unitaer {nrm(S@S.conj().T - I16):.1e}, S^2 = 1 {nrm(S@S-I16):.1e}, S vertauscht mit P_E {nrm(comm(S,PE)):.1e}, mit P3,P3bar {nrm(comm(S,P3)):.1e},{nrm(comm(S,P3b)):.1e}")
    Qp, Qm = WAHL["W+"], WAHL["W-"]
    print(f"  S Q_W+ S^+ = Q_W- auf E+:  ||(S Q_W+ S^+ - Q_W-) P_E|| = {nrm((S@Qp@S.conj().T - Qm)@PE):.1e};  S Q_W- S^+ = Q_W+: {nrm((S@Qm@S.conj().T - Qp)@PE):.1e};  (zum Vergleich ||(Q_W+ - Q_W-)P_E|| = {nrm((Qp-Qm)@PE):.4f})")
    GE = G @ PE
    print(f"  ||[S, G|E+]|| = {nrm(comm(S@PE, GE)):.4f}  (!= 0: der Tausch vertauscht nicht mit G); ||[S, |G|]|| auf E+ = {nrm(comm(S@PE, Hroot@PE)):.4f}")
    print(f"  G-Wert nach Tausch: S G S^+ - G auf E+: {nrm((S@G@S.conj().T - G)@PE):.4f}")
    # ---------------------------------------------------------------- Teil C-K1
    print("\n--- Teil C-K1: G-Wand (H375), Nullmoden psi = cosh(x)^(mu lam) v mit Gamma8 G v = lam v, auf E+ ---")
    rng = np.random.default_rng(639)
    wM = np.linalg.eigvals(M1); print(f"  Eigenwerte von Gamma8 G (gerundet, Zahl): +3/2: {int(np.sum(abs(wM-1.5)<1e-9))}, -1/2: {int(np.sum(abs(wM+0.5)<1e-9))}; sonst {int(np.sum((abs(wM-1.5)>1e-9)&(abs(wM+0.5)>1e-9)))}")
    # Gleichungs-Residuum numerisch
    mu = 0.8; res = 0
    for lam, Pw in ((1.5, (I16 + J) / 2), (-0.5, (I16 - J) / 2)):
        for _ in range(4):
            v = Pw @ rng.normal(size=N); xx = rng.uniform(-2, 2); h = 1e-6
            psi = lambda x: np.cosh(x) ** (mu * lam) * v
            dpsi = (psi(xx + h) - psi(xx - h)) / (2 * h)
            res = max(res, nrm(L8 @ dpsi + mu * np.tanh(xx) * (G @ psi(xx))))
    print(f"  Residuum Gamma8 psi' + mu tanh(x) G psi (numerisch, 8 Stichproben): {res:.1e}")
    print(f"  Normierbarkeit: cosh^(mu lam) fuer mu>0 fallend nur lam<0: Kink (mu>0): lam = -1/2 (Richtungen); Antikink (mu<0 bzw. -tanh): lam = +3/2 (Kern)")
    print(f"  ||[Gamma8 G, Q_W+]|| = {nrm(comm(M1,Qp)):.1e}, ||[Gamma8 G, Q_W-]|| = {nrm(comm(M1,Qm)):.1e}")
    K1 = {}
    for wname, Q in WAHL.items():
        print(f"\n  Ladungen unter {wname} (= Q^L_{'+' if wname=='W+' else '-'}e8):")
        sums = {}
        for wall, Pw in KINK.items():
            row = {}
            for q in SPEC:
                row[q] = np.trace(PE @ Pw @ qproj(Q, q)).real
            dimw = np.trace(PE @ Pw).real
            sq = sum(q * d for q, d in row.items()); sq2 = sum((q - 0.5) * d for q, d in row.items())
            sums[wall] = (dimw, sq, sq2, row)
            rowtxt = ", ".join(f"q={qname(q)}: {d:.0f}" for q, d in row.items() if abs(d) > 1e-9)
            print(f"    {wall:22s}: E+-Zustaende {dimw:.0f} ({rowtxt}); Sum q = {sq:.4f}; JR-Ladung = +-1/2 Sum q = +-{sq/2:.4f}   [Zusatz: 1/2 Sum (q-1/2) = {sq2/2:+.4f}, Vorzeichen der JR-Ladung je Wand +-]")
        sk = sums["Kink (14 Richtungen)"]; sa = sums["Antikink (Kern)"]
        tot = sk[1] + sa[1]
        print(f"    Wandpaar: Sum q beider Waende = {tot:.4f} (= Spur Q auf E+ = {np.trace(PE@Q).real:.4f}); JR-Ladung gleiche Vorzeichen +-1/2*(Sk + Sa) = +-{tot/2:.4f}; entgegengesetzte (Kink +, Antikink -): 1/2*(Sk - Sa) = {(sk[1]-sa[1])/2:+.4f}")
        print(f"    Kriterien nur zur Kenntnis: JR(Kink) = {sk[1]/2:.4f} ganzzahlig: {abs(sk[1]/2-round(sk[1]/2))<1e-9}; JR(Antikink) = {sa[1]/2:.4f} ganzzahlig: {abs(sa[1]/2-round(sa[1]/2))<1e-9}; Sum q Antikink null: {abs(sa[1])<1e-9}; Sum q Kink null: {abs(sk[1])<1e-9}; Paar JR gleich 0: {abs(tot)<1e-9}; Paar (Kink-Antikink)/2 null: {abs(sk[1]-sa[1])<1e-9}")
        K1[wname] = dict(kink=sk[1]/2, anti=sa[1]/2, pair_same=tot/2, pair_opp=(sk[1]-sa[1])/2)
    tabD[("K1", sc)] = K1
    # ---------------------------------------------------------------- Teil C-K2
    print("\n--- Teil C-K2: Ruhe-Raten |G| der 8 E+-Zustaende gegen Massen ---")
    # Zustandslinien mit q je Wahl
    MASS = {  # MeV; Neutrinos nach H227 in meV -> MeV
        1: {"e": 0.511, "nu": 0.379e-9, "u": 2.16, "d": 4.70},
        2: {"e": 105.66, "nu": 8.81e-9, "u": 1270.0, "d": 93.5},
        3: {"e": 1776.9, "nu": 50.11e-9, "u": 172570.0, "d": 4180.0}}
    K2 = {}
    for wname, Q in WAHL.items():
        st = {}
        for nmL, PL in (("Kern", lines["Kern"]), ("Richt.", lines["Richtungen e7/e15"]), ("3", lines["farbig 3"]), ("3bar", lines["farbig 3bar"])):
            d = np.trace(PL).real; q = (np.trace(PL @ Q) / d).real; r = np.sqrt(-np.trace(PL @ G @ G).real / d)
            teil = {"Kern": ("e" if abs(q-1) < 1e-9 else "nu"), "Richt.": ("e" if abs(q-1) < 1e-9 else "nu"), "3": "u", "3bar": "d"}[nmL]
            st[nmL] = (teil, q, r, int(round(d)))
        print(f"  {wname}: " + "; ".join(f"{k}: {v[0]} (q={v[1]:.3f}, |G|={v[2]:.3f}, x{v[3]})" for k, v in st.items()))
        core = st["Kern"][0]; other = st["Richt."][0]
        print(f"    Raten-Ordnung: Kern ({core}) 3/2 > alle anderen 7 Zustaende (1/2, 7-fach entartet)  -> Verhaeltnis Kern/andere = {st['Kern'][2]/st['Richt.'][2]:.3f}")
        for gen in (1, 2, 3):
            m = MASS[gen]
            i_ok = m[core] > m[other]
            ii_ok = all(m[core] > m[t] for t in m if t != core)
            hv = max(m, key=m.get)
            print(f"    Gen {gen}: Kernzustand = {core} (m = {m[core]:.3e} MeV), anderer neutraler = {other} (m = {m[other]:.3e}); (i) Leptonen allein m(Kern) > m(anderer neutraler): {'JA' if i_ok else 'NEIN'} (Verhaeltnis {m[core]/m[other]:.3e}); (ii) mit Quarks Kernzustand schwerster der Generation: {'JA' if ii_ok else 'NEIN'} (schwerster = {hv}, {m[hv]:.3e} MeV)")
        KERNQ[(sc, wname)] = st['Kern'][1]
        K2[wname] = {gen: (MASS[gen][core] > MASS[gen][other], all(MASS[gen][core] > MASS[gen][t] for t in MASS[gen] if t != core)) for gen in (1, 2, 3)}
    tabD[("K2", sc)] = K2
    # ---------------------------------------------------------------- Teil C-K3
    print("\n--- Teil C-K3 (a): Feld F (H247, k464) auf E+ , Gewichte je Ladungsraum und Block ---")
    def u(t, p7):
        v = np.zeros(N); v[1:8] = np.cos(t) * p7; v[9:16] = np.sin(t) * p7; return v
    X = 0.0395773; th_k = [0.0, 2*np.pi/3, 4*np.pi/3]
    Gv = (L8 - R8) / 2                # Erzeuger der reinen Richtungsdrehung (auf dem Kern null)
    ker2 = np.zeros((N, 2)); ker2[0, 0] = 1; ker2[8, 1] = 1
    def weights(Fv, Q):
        v = PE @ Fv; w0 = np.vdot(v, v).real
        out = {}
        for q in SPEC:
            Pq = qproj(Q, q); out[q] = abs(np.vdot(v, Pq @ v).real / w0)
        blk = {}
        for bn, Pb in (("Kern", Pk), ("Richt.", Pd), ("farbig", Pcol)):
            for q in SPEC:
                x = np.vdot(v, Pb @ qproj(Q, q) @ v).real / w0
                if x > 1e-12: blk[(bn, q)] = x
        return out, blk, w0
    def pdirs():
        pe1 = np.zeros(7); pe1[0] = 1.0; pe7 = np.zeros(7); pe7[6] = 1.0
        pm = np.zeros(7); pm[0] = 0.6; pm[6] = 0.8
        return (("e1 (wie k464)", pe1), ("e7", pe7), ("0,6 e1 + 0,8 e7", pm))
    deltas = [("2/9", 2/9), ("pi/12 - x", np.pi/12 - X), ("pi/6 - x", np.pi/6 - X), ("0", 0.0), ("0,3", 0.3), ("pi/12", np.pi/12)]
    print(f"  Aufbau: F(delta) = (1 + e8)/sqrt2 + exp(delta Gv) u_0(p), Gv = (L8 - R8)/2 (Erzeuger der reinen Richtungsdrehung mit Ladung 1 auf den Ebenen = Drehwinkel delta, auf dem Kern null: {nrm(Gv@ker2):.1e}); Kopienueberlappe mit u_{{th_k}}(p), th_k = 0, 2pi/3, 4pi/3.")
    k3a = {}
    for pname, p7 in pdirs():
        print(f"\n  Richtung p = {pname}:")
        for dn, dl in deltas:
            Fk = (E[0] + E[8]) / np.sqrt(2)
            Fd = expm(dl * Gv) @ u(0.0, p7)
            ov = [Fd @ u(t, p7) for t in th_k]; ovp = [np.cos(dl + t) for t in th_k]; ovm = [np.cos(dl - t) for t in th_k]
            sgn = "cos(d+th_k)" if max(abs(np.array(ov)-ovp)) < 1e-9 else ("cos(d-th_k)" if max(abs(np.array(ov)-ovm)) < 1e-9 else "keine der beiden")
            Fv = Fk + Fd
            line = f"    delta = {dn:10s} ({dl:.6f}): |F|^2 = {Fv@Fv:.4f}, |P_E F|^2/|F|^2 = {nrm(PE@Fv)**2/(Fv@Fv):.4f}; Ueberlappe {np.round(ov,5)} = {sgn}"
            print(line)
            for wname, Q in WAHL.items():
                wq, blk, w0 = weights(Fv, Q)
                pure = max(wq.values()) > 1 - 1e-9
                print(f"       {wname}: Gewicht q=0: {wq[0.0]:.5f}, 1/3: {wq[1/3]:.5f}, 2/3: {wq[2/3]:.5f}, 1: {wq[1.0]:.5f};  reiner Ladungszustand: {pure}; Bloecke: " + ", ".join(f"({b},q={qname(q)}) {x:.5f}" for (b, q), x in blk.items()))
                k3a[(pname, dn, wname)] = pure
    # starre Familie (Kern 3 delta), Zusatz
    print("\n  Zusatz: starre Familie F_s(theta) = exp(theta G)(1 + u_0(e1)), theta = 2 delta (k464 'nachtraeglich'):")
    pe1 = np.zeros(7); pe1[0] = 1.0
    for dn, dl in (("pi/12", np.pi/12), ("2/9", 2/9), ("pi/12 - x", np.pi/12 - X)):
        Fv = expm(2 * dl * G) @ (E[0] + u(0.0, pe1))
        for wname, Q in WAHL.items():
            wq, blk, w0 = weights(Fv, Q)
            print(f"    delta = {dn:10s} {wname}: Gewichte q=0: {wq[0.0]:.5f}, 1/3: {wq[1/3]:.5f}, 2/3: {wq[2/3]:.5f}, 1: {wq[1.0]:.5f}; reiner Ladungszustand: {max(wq.values())>1-1e-9}")
    tabD[("K3a", sc)] = k3a
    print("\n--- Teil C-K3 (b): H170-Vektoren auf E+ ---")
    k3b = {}
    for nmv, v in (("1", E[0]), ("e8", E[8]), ("e7", E[7]), ("e15", E[15]), ("1 + e7", E[0] + E[7]), ("e8 + e15", E[8] + E[15])):
        pv = PE @ v
        txt = f"  {nmv:9s}: |P_E v|^2 = {np.vdot(pv,pv).real:.4f};"
        for wname, Q in WAHL.items():
            wq, blk, w0 = weights(v.astype(complex), Q)
            txt += f"  {wname}: " + ", ".join(f"q={qname(q)}: {x:.4f}" for q, x in wq.items() if x > 1e-12) + ";"
            k3b[(nmv, wname)] = wq
        print(txt)
    # Re/Im bezueglich I: fuer E+-Vektoren w: Im w = -I Re w
    print(f"  Re/Im-Zerlegung bezueglich I (Re = 1-Anteil, Im = I-Bild): P_E e8 = i*sc*P_E 1: Rest {nrm(PE@E[8] - 1j*sc*(PE@E[0])):.1e}; P_E e15 = +-i P_E e7: Rest {min(nrm(PE@E[15] - s*1j*(PE@E[7])) for s in (1,-1)):.1e} (Vorzeichen {[s for s in (1,-1) if nrm(PE@E[15]-s*1j*(PE@E[7]))<1e-9]})")
    for wname, Q in WAHL.items():
        mx = 0; 
        for q in SPEC:
            Pq = qproj(Q, q) @ PE
            if abs(np.trace(Pq)) < 1e-9: continue
            w, V = np.linalg.eigh((Pq + Pq.conj().T) / 2); Vq = V[:, w > 0.5]
            for kk in range(Vq.shape[1]):
                wv = Vq[:, kk]; re = wv.real; im = wv.imag
                mx = max(mx, abs(nrm(re)**2 - nrm(im)**2), nrm(im + I @ re))
        print(f"  {wname}: in jedem q-Eigenraum von E+: ||Re w||^2 = ||Im w||^2 und Im w = -I Re w: groesste Abweichung {mx:.1e}  (Re- und Im-Teil liegen im selben q-Eigenraum)")
    tabD[("K3b", sc)] = k3b

# ---------------------------------------------------------------- Tabelle D (Rohdaten)
print("\n" + "#" * 112); print("##### TABELLE D (Rohdaten; Waehlen nur mechanisch: 'Wahl' = physikalische Lage des Kerns: e+ im Kern (Kern q = 1) bzw. nu im Kern (Kern q = 0); die Wertung gehoert zum Ergebnis)")
phys = {k: ("e+ im Kern" if abs(v - 1) < 1e-9 else "nu im Kern") for k, v in KERNQ.items()}
for sc in (+1, -1):
    K1 = tabD[("K1", sc)]
    print(f"sign(c) = {sc:+d}:  W+ = {phys[(sc,'W+')]},  W- = {phys[(sc,'W-')]}")
    for w in ("W+", "W-"):
        k = K1[w]; print(f"  K1 {phys[(sc,w)]:11s} ({w}): JR(Kink) = {k['kink']:.3f}, JR(Antikink) = {k['anti']:.3f}, Paar gleiche Vz. = {k['pair_same']:.3f}, Paar entgegengesetzt = {k['pair_opp']:.3f}")
    for w in ("W+", "W-"):
        k = tabD[("K2", sc)][w]
        print(f"  K2 {phys[(sc,w)]:11s} ({w}): (i) Leptonen allein Gen1/2/3 = {[('JA' if k[g][0] else 'NEIN') for g in (1,2,3)]}; (ii) mit Quarks = {[('JA' if k[g][1] else 'NEIN') for g in (1,2,3)]}")
    for w in ("W+", "W-"):
        pures = [key[:2] for key, v in tabD[("K3a", sc)].items() if key[2] == w and v]
        print(f"  K3a {phys[(sc,w)]:11s} ({w}): reine Ladungszustaende in {len(pures)} von {sum(1 for key in tabD[('K3a',sc)] if key[2]==w)} Stichproben {pures if pures else ''}")
    for w in ("W+", "W-"):
        k = tabD[("K3b", sc)]
        print(f"  K3b {phys[(sc,w)]:11s} ({w}): q-Eigenraum von P_E 1: {[qname(q) for q,x in k[('1',w)].items() if x>0.5]}, von P_E e8: {[qname(q) for q,x in k[('e8',w)].items() if x>0.5]}, von P_E e7: {[qname(q) for q,x in k[('e7',w)].items() if x>0.5]}")
print("Ende k639.")
