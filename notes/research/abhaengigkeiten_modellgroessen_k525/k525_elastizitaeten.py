"""k525 (Erkundung, kein Test): Abhängigkeiten und Empfindlichkeiten der Registerzeilen v5.7.0.

1. Kontrolle: Modell (k525_modell.py) gegen die gedruckten Registerwerte.
2. Elastizitäten E = ∂ ln y / ∂ ln p (zentrale Differenz in ln p), partiell bei festen übrigen Eingaben.
3. Kette φ ← (m_e, m_μ, K) und totale Elastizitäten, wenn φ aus den Massen mitläuft.
4. Wirkung einer 1σ-Änderung jeder gemessenen Eingabe auf jede Zeile.
5. Diskrete Setzungen: was ändert ein Umklappen.
Ausgaben: k525_out.txt (stdout), k525_elastizitaeten.json (für Grafik und Wolfram-Gegenprobe).
Aufruf aus diesem Ordner: python3 k525_elastizitaeten.py > k525_out.txt
"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import k525_modell as M

P0, INPUTS = M.P0, M.INPUTS
y0 = M.rows(P0)
NAMES = list(y0); PAR = list(P0)

print("=" * 110); print("k525  Abhängigkeiten der Registerzeilen v5.7.0 (Erkundung)"); print("=" * 110)
print("\n1. Kontrolle gegen das Register (gedruckte Rundung)")
for k in NAMES:
    print(f"  {k:28s} Modell {y0[k]:14.6f}   Register {M.REGISTER[k]:12.6f}   rel. {y0[k] / M.REGISTER[k] - 1:+.1e}")
print("  Hinweis: H9 ist im Register mit β aus gerundeten Eingaben gedruckt (k358); m_ββ min 1,285 rundet auf 1,29.")


def perturbed(name, factor):
    p = dict(P0); p[name] = P0[name] * factor; return M.rows(p)


H = 1e-5
EL = np.zeros((len(NAMES), len(PAR)))
for j, n in enumerate(PAR):
    up, dn = perturbed(n, math.exp(H)), perturbed(n, math.exp(-H))
    for i, k in enumerate(NAMES):
        EL[i, j] = (math.log(abs(up[k])) - math.log(abs(dn[k]))) / (2 * H)
EL[abs(EL) < 1e-6] = 0.0
# Stabilität: zweite Schrittweite
EL2 = np.zeros_like(EL)
for j, n in enumerate(PAR):
    up, dn = perturbed(n, math.exp(10 * H)), perturbed(n, math.exp(-10 * H))
    for i, k in enumerate(NAMES):
        EL2[i, j] = (math.log(abs(up[k])) - math.log(abs(dn[k]))) / (20 * H)
EL2[abs(EL2) < 1e-6] = 0.0
print(f"\n2. Elastizitäten ∂ln y/∂ln p (h = {H}); größte Abweichung zu h = {10*H}: {np.max(abs(EL - EL2)):.1e}")
print("  " + " " * 28 + "".join(f"{n:>9s}" for n in PAR))
for i, k in enumerate(NAMES):
    print(f"  {k:28s}" + "".join(f"{v:9.3f}" if v else f"{'·':>9s}" for v in EL[i]))

print("\n3. Kette φ ← (m_e, m_μ, K) unter J (φ = π/12 − θ_e, θ_e aus m_e/m_μ)")
ephi = {}
for n in ("me", "mmu", "K"):
    f = lambda fac: M.phi_from_masses(*(P0[q] * (fac if q == n else 1) for q in ("me", "mmu", "K")))
    ephi[n] = (math.log(f(math.exp(H))) - math.log(f(math.exp(-H)))) / (2 * H)
    print(f"  ∂ln φ/∂ln {n:4s} = {ephi[n]:+.4f}")
print("  (m_τ geht in φ nicht ein; φ trägt also die Information aus m_e/m_μ, m_τ wirkt nur über die Mischungsfits und H100.)")
ip = PAR.index("phi"); TOT = EL.copy()
for n in ("me", "mmu", "K"):
    TOT[:, PAR.index(n)] += EL[:, ip] * ephi[n]
print("  Totale Elastizitäten (φ läuft mit), nur Spalten m_e, m_μ, K:")
for i, k in enumerate(NAMES):
    print(f"  {k:28s}" + "".join(f"{TOT[i, PAR.index(n)]:10.3f}" for n in ("me", "mmu", "K")))

print("\n4. Wirkung von 1σ jeder gemessenen bzw. angepassten Eingabe (Δy, relativ in ppm)")
meas = [n for n in PAR if INPUTS[n][2] is not None]
IMP = np.zeros((len(NAMES), len(meas)))
for j, n in enumerate(meas):
    rel = INPUTS[n][2] / P0[n] if n not in ("f12", "f13") else INPUTS[n][2]
    IMP[:, j] = EL[:, PAR.index(n)] * rel * 1e6
print("  " + " " * 28 + "".join(f"{n:>10s}" for n in meas))
for i, k in enumerate(NAMES):
    print(f"  {k:28s}" + "".join(f"{v:10.1f}" if abs(v) >= 0.05 else f"{'·':>10s}" for v in IMP[i]))

print("\n5. Diskrete Setzungen: Umklappen")
flips = {}
def show(label, rowsd):
    flips[label] = rowsd
    print(f"  {label}")
    for k, v in rowsd.items():
        print(f"      {k:32s} {v}")
base = M.full_model(P0)
fmt = lambda o: {"sin²θ₁₂": float(round(o["s12"], 5)), "sin²θ₁₃": float(round(o["s13"], 5)), "sin²θ₂₃": float(round(o["s23"], 5)),
                 "δ_CP [Grad]": float(round(o["dcp"], 2)), "|U_e1|²": float(round(o["Ue1"], 5))}
show("Basis volles Modell (SÂ: Â = +1, N̂ s_b = +1, Z01, Ebene G_anti)", fmt(base))
show("SÂ umgeklappt (Â = −1, Störung P → −P)", fmt(M.full_model(P0, s=-1)))
show("N̂-Platzierung umgeklappt (s_b = −1)", fmt(M.full_model(P0, sb=-1)))
show("Beide umgeklappt (Â = −1, s_b = −1)", fmt(M.full_model(P0, s=-1, sb=-1)))
show("Wörterbuch Z01 → Z11 (a = −30° + x/2)", fmt(M.full_model(P0, edge=+1)))
show("Ebene G_anti → K₂ allein (a = 0, gleiche Stärke)", fmt(M.full_model(P0, plane=False)))
show("Ohne Störung (κ = 0)", fmt(M.full_model(dict(P0, lam=0.0))))
pS1 = M.full_model(P0)
show("Setzung S1 (H125, sin δ < 0) gegen Spiegelwahl", {"mit S1": round(360 - pS1["dcp"], 2), "ohne S1 (Modellzahl)": round(pS1["dcp"], 2)})
h = M.h227(P0); hb = M.h227(P0, branch_sign=+1); hs = M.h227(P0, sector_swap=True)
pick = lambda d: {"Σm_ν [meV]": round(d["sum"], 2), "m₁,m₂,m₃ [meV]": tuple(float(round(d[x], 3)) for x in ("m1", "m2", "m3")),
                  "m_β [meV]": round(d["mbeta"], 3), "R": round(d["R"], 6), "Ordnung": d["ordering"]}
show("H227 Basis (Re-Sektor π/6 − φ)", pick(h))
bad = M.Nhat(math.pi / 6 + P0["phi"], 1, P0["K"])
show("H227 Zweig umgeklappt (Re-Sektor π/6 + φ; verletzt N̂ reell, r76.9)", pick(hb))
show("H227 Sektoren getauscht (Neutrinos auf π/12 − φ, gegen H99)", pick(hs))
b12 = 0.5 * math.log(3)
gl = lambda b: (1 + b * b) / (1 - b * b)
show("Zählpostulat → Rapiditätslesart β = ½ ln 3 (H271, nur Alternativlesart)",
     {"β": round(b12, 6), "m_W [GeV]": round(P0['mZ'] * gl(b12) / math.sqrt(1 + gl(b12) ** 2), 4),
      "Ω_m": round(b12 ** 2, 5), "H9 sin²θ₁₂": round(b12 ** 2 / (1 - M.S13_H9), 5),
      "H102 m_τ [MeV]": round(M.h102(dict(P0, beta=b12)), 3)})
show("Postulat J aus (K frei): K = 0,665 bzw. 0,668 (Beispiele)",
     {f"K = {K}": {"Σm_ν": float(round(M.rows(dict(P0, K=K))["H227 Σm_ν [meV]"], 2)),
                  "Voll sin²θ₁₂": float(round(M.rows(dict(P0, K=K))["Voll sin²θ₁₂"], 5)),
                  "m_τ Koide": float(round(M.rows(dict(P0, K=K))["H227 m_τ Koide [MeV]"], 2))} for K in (0.665, 0.668)})

json.dump({"rows": NAMES, "inputs": PAR, "values": [y0[k] for k in NAMES],
           "input_values": [P0[n] for n in PAR], "input_class": [INPUTS[n][1] for n in PAR],
           "elasticities": EL.round(6).tolist(), "elasticities_total": TOT.round(6).tolist(),
           "phi_chain": ephi, "measured": meas, "impact_ppm": IMP.round(3).tolist(), "flips": flips},
          open(os.path.join(HERE, "k525_elastizitaeten.json"), "w"), ensure_ascii=False, indent=1)
print("\nEnde k525.")
