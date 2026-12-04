"""k659 (H429): Woher kommt der Versatz j = k + 1? T1-T4 gemaess Vorab_H429.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k659_versatz_h429.py > k659_out.txt
Wiederverwendet: Definitionen aus k658 (bis vor dem ersten print: model, Pmat, charged, Un_of, kopien, amp, ...), Modell k525_modell.py (Cmat, eig_sorted, angles,
START_D), S8-Ablesung wie k658 (Zeilen dort), H247-Formeln aus k464 (Ueberlapp cos(theta/2 -+ theta_k)).
"""
import contextlib, io, math, os, sys, itertools
import numpy as np
np.set_printoptions(linewidth=200, suppress=True, precision=5)
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
p658 = os.path.join(base, "zweig_b2_masse_h428", "k658_zweig_masse_h428.py")
s658 = open(p658).read(); s658 = s658[:s658.index('print("=" * 110); print("H428')]
ns = {"__name__": "k658defs", "__file__": p658}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(s658, "k658_defs", "exec"), ns)
km = ns["km"]; h = ns["h"]; model = ns["model"]; Pmat = ns["Pmat"]; Un_of = ns["Un_of"]; 
fields_from = ns["fields_from"]; uk = ns["uk"]; Iop = ns["Iop"]; NC = ns["NC"]; sigma_of = ns["sigma_of"]; phase_rel = ns["phase_rel"]
def amp(k, dl): return 1 + math.sqrt(2) * math.cos(2 * math.pi * k / 3 - dl)
def kopien(dlR):
    a = [amp(k, np.radians(dlR)) for k in range(3)]; return a, list(np.argsort(-np.abs(a)))
deg = np.degrees; rad = np.radians; D15 = rad(15.0); MASSES = ns["MASSES"]; X = ns["X"]; R2 = math.sqrt(2.0)
from scipy.optimize import least_squares
ETA = np.exp(2j * np.pi / 3)
DM = np.diag([1, ETA, ETA ** 2]); DMb = np.diag([1, ETA ** 2, ETA])
DATA = dict(s12=0.30405, s13=0.02180, s23=0.49449)   # Register v5.9.0 (Voll)

# --- S8 (wie k658)
TT = {+1: NC[0], -1: (NC[0][0], NC[0][2], NC[0][1])}; ST = {+1: fields_from(D15, NC[0]), -1: fields_from(-D15, TT[-1])}
S8 = {}
for sc in (+1, -1):
    U = ST[sc]; sg = int(str(sigma_of(U, Iop)).strip("[]")); dd = deg(phase_rel(Iop, uk(0.0, TT[sc][0]), U[0])); S8[sc] = (sg, int(np.sign(dd)))
print("=" * 110); print("H429 (k659)  Versatz j = k + 1. T1-T4 gemaess Vorab_H429.md (ohne Urteil)"); print("=" * 110)
print(f"S8 (fest I): c>0: (s, sign delta_e) = {S8[+1]};  c<0 (Spiegel): {S8[-1]}   [wie k658]")
tgt = np.sqrt(np.array(MASSES)); tgt = tgt / tgt[2]
def fit(P, d0, rho0=1.0):
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(km.Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [rho0, d0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if np.max(abs(r.fun)) > 1e-9: return None
    rho, d = r.x
    if rho < 0: rho, d = -rho, d + math.pi
    return rho, deg(d) % 360.0
def solutions(P):
    sols = {}
    starts = [rad(a) for a in np.arange(0, 360, 7.5)] + [km.START_D, km.START_D - 2 * math.pi / 3, km.START_D + 2 * math.pi / 3, math.pi / 12 - X, -km.START_D, -(math.pi / 12 - X)]
    for d0 in starts:
        for r0 in (0.5, 1.0, 1.5):
            try: r = fit(P, d0, r0)
            except Exception: r = None
            if r is None: continue
            key = (round(r[0], 5), round(r[1], 3) % 360.0)
            sols[key] = r
    return sorted(sols.values(), key=lambda z: z[1])
def mixing_of(P, rho, dd):
    v, U = km.eig_sorted(km.Cmat(rho, rad(dd)) + P); V = U.conj().T @ Un_of(+1); return v, U, V, km.angles(V)
def dev(a): return max(abs(a["s12"] - DATA["s12"]), abs(a["s13"] - DATA["s13"]), abs(a["s23"] - DATA["s23"]))
def lam0(rho, dd): return [1 + R2 * rho * math.cos(rad(dd) + 2 * math.pi * j / 3) for j in range(3)]

# ===================================================================== T1
print("\n" + "=" * 110 + "\nT1  Massenfit: alle Loesungen (rho > 0, delta_e in [0,360)) fuer P(s = +1) und P(s = -1)\n" + "=" * 110)
print(f"START_D = {deg(km.START_D):.4f} Grad (= pi/12 - phi + 120), START_D - 120 = {deg(km.START_D - 2*math.pi/3):.4f}, START_D + 120 = {deg(km.START_D + 2*math.pi/3):.4f}, pi/12 - phi = {deg(math.pi/12 - X):.4f}")
print("Benannte Startwerte (rho0 = 1), direkt als delta_e der Matrix C(rho, delta_e) + P:")
for s in (+1, -1):
    P, a = Pmat(s)
    print(f"  P(s = {s:+d}), a = {a:+.4f} Grad:")
    for nm, d0 in (("START_D", km.START_D), ("START_D - 2pi/3", km.START_D - 2 * math.pi / 3), ("START_D + 2pi/3", km.START_D + 2 * math.pi / 3), ("pi/12 - phi", math.pi / 12 - X),
                   ("-START_D", -km.START_D), ("-START_D - 2pi/3", -km.START_D - 2 * math.pi / 3), ("-START_D + 2pi/3", -km.START_D + 2 * math.pi / 3), ("-(pi/12 - phi)", -(math.pi / 12 - X))):
        r = fit(P, d0)
        print(f"    Start {nm:18s} = {deg(d0) % 360:8.3f}: " + ("Fit scheitert (Residuum > 1e-9)" if r is None else f"rho = {r[0]:.6f}, delta_e = {r[1]:9.4f} Grad"))
SOL = {}
for s in (+1, -1):
    P, a = Pmat(s); SOL[s] = solutions(P)
    print(f"\n  Alle Loesungen (Raster 7,5 Grad x rho0 in {{0.5,1,1.5}} + benannte Starts), P(s = {s:+d}):")
    for rho, dd in SOL[s]:
        v, U, V, ang = mixing_of(P, rho, dd)
        lo = lam0(rho, dd)
        print(f"    delta_e = {dd:9.4f}, rho = {rho:.6f}, Eigenwerte {np.round(v, 5)}, Brannen-Index (ungestoert) je Platz e,mu,tau: {[int(np.argmin([abs(x - l) for l in lo])) for x in v]}")
print("  Verhalten unter delta -> delta + 120 (gleiches rho, gleiches P, ohne Neufit):")
for s in (+1, -1):
    P, a = Pmat(s)
    for rho, dd in SOL[s]:
        for sh in (120.0, -120.0):
            v = np.sort(abs(np.linalg.eigvalsh(km.Cmat(rho, rad(dd + sh)) + P)))
            print(f"    s={s:+d}, delta_e = {dd:8.3f}{sh:+.0f}: |Eigenwerte|/max = {np.round(v/v[2], 5)} (Ziel {np.round(tgt, 5)})")
        break

# ===================================================================== T2
print("\n" + "=" * 110 + "\nT2  Wirkung: Kommutator und Winkel je Loesung\n" + "=" * 110)
for s in (+1, -1):
    P, a = Pmat(s)
    print(f"  P(s = {s:+d}): |D P D^-1 - P| = {np.abs(DM @ P @ np.linalg.inv(DM) - P).max():.6f},  |Dbar P Dbar^-1 - P| = {np.abs(DMb @ P @ np.linalg.inv(DMb) - P).max():.6f}   (D = diag(1,w,w^2), w = e^(2 pi i/3))")
    for nm, Mx in (("E1", km.E1), ("E2", km.E2)):
        print(f"     {nm}: |D E D^-1 - E| = {np.abs(DM @ Mx @ np.linalg.inv(DM) - Mx).max():.6f}")
    Cc = km.Cmat(0.9993, 0.7); Cs = km.Cmat(0.9993, 0.7 + 2 * math.pi / 3)
    print(f"     C(rho, delta + 120) = D C(rho, delta) D^-1: {np.allclose(Cs, DM @ Cc @ np.linalg.inv(DM))};  = Dbar C Dbar^-1: {np.allclose(Cs, DMb @ Cc @ np.linalg.inv(DMb))}")
print("\n  Winkel je Massenfit-Loesung (V = U^dagger Un, s_b = +1, Basis-Zweig); Abweichung = max Abweichung von (s12, s13, s23) = (0.30405, 0.02180, 0.49449):")
print("    s | delta_e [Grad] |    rho   |   s12    |   s23    |   s13    | |Ue1|^2  | sin dCP  | max.Abw.")
for s in (+1, -1):
    P, a = Pmat(s)
    for rho, dd in SOL[s]:
        v, U, V, ang = mixing_of(P, rho, dd)
        print(f"   {s:+d} | {dd:9.4f}      | {rho:.6f} | {ang['s12']:.5f}  | {ang['s23']:.5f}  | {ang['s13']:.5f}  | {ang['Ue1']:.5f}  | {ang['sd']:+.5f} | {dev(ang):.5f}")

print("\n  Versatz j - k je Massenfit-Loesung mit rho = 0.9993 (Kopien delta_R = +15, Platz->Kopie nach Rang e<->2, mu<->1, tau<->0; j = Brannen-Index des Platzes zu delta_e; 'konst.' = gleicher Versatz fuer alle drei Plaetze):")
for s in (+1, -1):
    P, a = Pmat(s)
    for rho, dd in SOL[s]:
        if abs(rho - 0.9993) > 1e-3: continue
        v, U, V, ang = mixing_of(P, rho, dd); lo = lam0(rho, dd); a_, o_ = kopien(15.0)
        js = [int(np.argmin([abs(x - l) for l in lo])) for x in v]; ks = [int(o_[2 - p]) for p in range(3)]; offs = [(j - k) % 3 for j, k in zip(js, ks)]
        print(f"    s={s:+d}, delta_e = {dd:9.4f}: j(e,mu,tau) = {js}, k = {ks}, j-k = {offs} -> " + (f"konst. {offs[0]}" if len(set(offs)) == 1 else "nicht konstant (Spiegelordnung)") + f";  max.Abw. der Winkel von den Daten {dev(ang):.5f}")
print("\n  Dreh der Setzung a0 (Lage der Stoerung P, H263) um +-120 Grad, s = -1: welche der drei Loesungen delta_e (Z3-Klasse) passt dann?")
kap = 2 / 3 * 6 * math.sqrt(2 / 3) * math.sin(X / 2)
for sh in (0.0, 120.0, 240.0):
    aa = rad(-30.0 - deg(X) / 2 + sh); Px = -1 * kap * (math.cos(aa) * km.E1 + math.sin(aa) * km.E2)
    best = []
    for rho, dd in solutions(Px):
        if abs(rho - 0.9993) > 1e-3: continue
        v, U, V, ang = mixing_of(Px, rho, dd); lo = lam0(rho, dd); a_, o_ = kopien(15.0)
        offs = [(int(np.argmin([abs(x - l) for l in lo])) - int(o_[2 - p])) % 3 for p, x in enumerate(v)]
        best.append((dev(ang), dd, offs))
    best.sort(key=lambda t: t[0]); print(f"    a0 + {sh:5.0f}: bester Treffer delta_e = {best[0][1]:.4f} (Abw. {best[0][0]:.5f}), j-k = {best[0][2]}; zweitbester Abw. {best[1][0]:.5f}")
print("\n  Gleiche Rechnung fuer den B2-Zweig (s_b = -1, a -> 180 - a):")
for s in (+1, -1):
    P2, a2 = Pmat(s, "B2")
    for rho, dd in solutions(P2):
        v, U = km.eig_sorted(km.Cmat(rho, rad(dd)) + P2); ang = km.angles(U.conj().T @ Un_of(-1))
        print(f"   {s:+d} | {dd:9.4f}      | {rho:.6f} | {ang['s12']:.5f}  | {ang['s23']:.5f}  | {ang['s13']:.5f}  | {ang['Ue1']:.5f}  | {ang['sd']:+.5f} | {dev(ang):.5f}")
print("\n  Zusatz (Schluessel des Mechanismus): D-Konjugation. C(delta+120)+P' = D (C(delta) + P) D^-1 mit P' = D^-1... hier: Spektrum von C(delta+120) + D P D^-1 gleich C(delta) + P, Winkel mit Un:")
for s in (+1, -1):
    P, a = Pmat(s); tg_ = deg(km.START_D) if s == +1 else 360 - deg(km.START_D)
    rho, dd = min([z for z in SOL[s] if abs(z[0] - 0.9993) < 1e-3], key=lambda z: abs(z[1] - tg_))
    Pp = DM @ P @ np.linalg.inv(DM)
    v0, U0, V0, g0 = mixing_of(P, rho, dd)
    v1, U1 = km.eig_sorted(km.Cmat(rho, rad(dd + 120)) + Pp); g1 = km.angles(U1.conj().T @ Un_of(+1))
    print(f"    s={s:+d}, delta_e = {dd:.3f}: Spektrum gleich: {np.allclose(v0, v1)}; Winkel Original s12 {g0['s12']:.5f} s23 {g0['s23']:.5f} s13 {g0['s13']:.5f};  mit (delta+120, D P D^-1): s12 {g1['s12']:.5f} s23 {g1['s23']:.5f} s13 {g1['s13']:.5f}")

# ===================================================================== T3
print("\n" + "=" * 110 + "\nT3  Kette H247 -> H422 -> Matrix, Phasen nebeneinander (kanonischer Fall c > 0, delta_R = +15, S8: (s, sign delta_e) = %s)\n" % (S8[+1],) + "=" * 110)
dR = 15.0
print("H247: Ueberlapp des Feldes F(theta) mit Kopie k (k = 1,2,3 in k464 mit theta_k = 0, 120, 240): Code k464 Z.151/191: cos(theta/2 - theta_k); Ergebnis-Text: cos(theta/2 + 2 pi k/3). delta = theta/2.")
print("  Phase der Brannen-Form cos(Phase), Kopie k0 = 0,1,2 (theta_k = 120 k0):")
print(f"    H247 (Code, -theta_k):  delta - 120 k0 = " + ", ".join(f"{(dR - 120*k) % 360:7.2f}" for k in range(3)))
print(f"    H247 (Text, +2 pi k/3): delta + 120 k0 = " + ", ".join(f"{(dR + 120*k) % 360:7.2f}" for k in range(3)))
print(f"    H422: U_k = u(2 pi k/3 - delta, n_k), Masse ~ 1 + sqrt2 cos(2 pi k/3 - delta): Phase 120 k - delta = " + ", ".join(f"{(120*k - dR) % 360:7.2f}" for k in range(3)) + "   (= cos(delta - 120 k): gleiche Phase wie H247-Code bis auf Vorzeichen von cos-Argument, cos gerade)")
print(f"    Vergleich Cosinus-Werte: H247-Code cos(delta-120k): " + ", ".join(f"{math.cos(rad(dR-120*k)):+.5f}" for k in range(3)) + "; H422 cos(120k-delta): " + ", ".join(f"{math.cos(rad(120*k-dR)):+.5f}" for k in range(3)) + "; H247-Text cos(delta+120k): " + ", ".join(f"{math.cos(rad(dR+120*k)):+.5f}" for k in range(3)))

# H247 direkt (nicht nur Text): Ueberlapp von F(theta) = exp(theta G) (1 + u_0(e1)) mit u_{theta_k}(e1), G = -L(e8)/2 - R(e8)
from scipy.linalg import expm
nsk = ns["ns"]; Gm = nsk["Gm"]; e_ = nsk["e"]; u_ = nsk["u"]
th = rad(2 * 15.0); F0 = e_[0] + u_(0.0, e_[1]); Fth = expm(th * Gm) @ F0
ovl = [float(Fth @ u_(2 * math.pi * k / 3, e_[1])) for k in range(3)]
print(f"  H247 direkt (theta = 30, delta = 15, G = -L(e8)/2 - R(e8), F0 = 1 + u_0(e1), theta_k = 120 k, k = 0,1,2): Ueberlapp = {np.round(ovl, 6)}")
print(f"     cos(delta - 120 k) = {np.round([math.cos(rad(15 - 120*k)) for k in range(3)], 6)};  cos(delta + 120 k) = {np.round([math.cos(rad(15 + 120*k)) for k in range(3)], 6)}")
Fth2 = expm(-th * Gm) @ F0; ovl2 = [float(Fth2 @ u_(2 * math.pi * k / 3, e_[1])) for k in range(3)]
print(f"     (zum Vergleich -theta: {np.round(ovl2, 6)})  -> die Ueberlapp-Phase ist cos(delta - theta_k) fuer exp(+theta G), cos(delta + theta_k) fuer exp(-theta G); das Vorzeichen haengt an der Drehrichtung theta -> -theta (H238 B, delta = -theta).")
P, a = Pmat(S8[+1][0]); sd = S8[+1][1]
F = model(sd, S8[+1][0], +1, "base"); de = deg(F["de"]); rho = F["rho"]
print(f"  Matrix (kanonisch, s={S8[+1][0]:+d}, sign delta_e={sd:+d}): delta_e = {de:+.4f} Grad (= {de % 360:.4f}), rho = {rho:.6f}; natuerlich pi/12 - phi = {deg(math.pi/12 - X):.4f}; START_D = {deg(km.START_D):.4f}")
print("  Brannen-Phasen delta_e + 120 j (j = 0,1,2) mod 360: " + ", ".join(f"{(de + 120*j) % 360:7.2f}" for j in range(3)) + "   ungestoerte Werte 1+sqrt2 rho cos(.): " + ", ".join(f"{x:+.5f}" for x in lam0(rho, de)))
print(f"  Eigenwerte C+P je Platz e,mu,tau: {np.round(F['v'], 5)};  Platz -> Brannen-Index j: " + str([int(np.argmin([abs(x - l) for l in lam0(rho, de)])) for x in F['v']]))
aK, ordK = kopien(dR)
print(f"  Kopien-Massen amp_k (H422): {np.round(aK, 5)}, Rang schwer->leicht Kopien {ordK}; Platz->Kopie nach Rang: e <-> {ordK[2]}, mu <-> {ordK[1]}, tau <-> {ordK[0]}")
print("  Halbwinkel-Abbildung: H247-delta = theta/2; hier theta = 2 delta_R = 30 Grad (Kernwinkel 3 delta_R = 45 Grad, K = 2/3). H422-delta_R = H247-delta (= 15), kein weiterer Faktor 2 zwischen H422 und Matrix.")
print("  Phasen nebeneinander (Kopie k | Phase H247-Text | Phase H422 | Matrix-Phase mit j = k + 1 | Matrix j = k | Differenz Matrix(j=k+1) - H422):")
for k in range(3):
    mp1 = (de + 120 * ((k + 1) % 3)) % 360; mp0 = (de + 120 * k) % 360; h422 = (120 * k - dR) % 360
    print(f"    k={k} | {(dR+120*k)%360:7.2f} | {h422:7.2f} | {mp1:7.2f} | {mp0:7.2f} | {((mp1 - h422 + 180) % 360) - 180:+7.2f}")
nat = deg(math.pi / 12 - X)
print(f"  Zerlegung: delta_e = -(pi/12 - phi) - 120 + Stoerungsverschiebung: delta_e + (pi/12 - phi) = {de + nat:+.4f} Grad (-120 = Z3-Anteil, Rest {de + nat + 120:+.4f} Grad durch P).")
print(f"  Wenn nur delta_e = -(pi/12 - phi) (ohne -120) gewaehlt waere: j = k.  Das Z3-Glied sitzt in der Wahl des Massenfit-Zweigs (delta_e mod 120), siehe T1-Tabelle.")
print("  Platz -> j und Platz -> k (Rang), Differenz j - k (mod 3):")
def jk(Fx, dl):
    a_, o_ = kopien(dl); lo = lam0(Fx["rho"], deg(Fx["de"]))
    out = []
    for p in range(3):
        j = int(np.argmin([abs(Fx["v"][p] - l) for l in lo])); k = o_[2 - p]; out.append((['e', 'mu', 'tau'][p], j, k, (j - k) % 3))
    return out
print("    kanonisch (c>0): " + str(jk(F, 15.0)))

# ===================================================================== T4
print("\n" + "=" * 110 + "\nT4  Spiegel (c, delta) -> (-c, -delta), k -> -k; B2-Zweig\n" + "=" * 110)
sgM, sdM = S8[-1]
FM = model(sdM, sgM, +1, "base"); FM2 = model(sdM, sgM, -1, "B2"); F2 = model(sd, S8[+1][0], -1, "B2")
print(f"  Spiegel c<0, delta_R = -15: S8 (s, sign delta_e) = {S8[-1]}; delta_e = {deg(FM['de']):+.4f}; Kopien-Phasen 120 k - delta_R = " + ", ".join(f"{(120*k + dR) % 360:7.2f}" for k in range(3)) + ";  Matrix-Phasen delta_e + 120 j: " + ", ".join(f"{(deg(FM['de']) + 120*j) % 360:7.2f}" for j in range(3)))
print("    Zuordnung (Platz, j, k nach Rang, (j-k) mod 3): " + str(jk(FM, -15.0)))
print(f"  B2 kanonisch (c>0, s_b=-1): delta_e = {deg(F2['de']):+.4f}; (Platz, j, k, j-k): " + str(jk(F2, 15.0)))
print(f"  B2 Spiegel   (c<0, s_b=-1): delta_e = {deg(FM2['de']):+.4f}; (Platz, j, k, j-k): " + str(jk(FM2, -15.0)))
print("  Mit k -> -k und j -> -j: aus j = k + 1 wird j' = k' - 1; Versatz im Spiegel (mod 3): " + str({t[3] for t in jk(FM, -15.0)}) + " (kanonisch " + str({t[3] for t in jk(F, 15.0)}) + ")")
print("  Datenwahl-Kontrolle (s = sign delta_e = +1, c>0 Kopien +15): " + str(jk(model(+1, +1, +1, 'base'), 15.0)) + "; (s = sign delta_e = -1): " + str(jk(model(-1, -1, +1, 'base'), 15.0)))
print("\nEnde k659.")
