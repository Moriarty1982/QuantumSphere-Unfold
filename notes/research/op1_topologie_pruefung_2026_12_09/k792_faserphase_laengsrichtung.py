# -*- coding: utf-8 -*-
# k792 — Das Hintergrundphasen-Audit der Wand, Teil 2: Längsrichtung (Ring)
#        und Halbquantisierung (Spinor), in beiden Überlagerungsstrukturen
#        (S³ dokumentiert nach k776; L(2,1) = RP³ als k780-P3-Variante).
#
# Stand: Runde v5-r56, Punkt 110. Fortsetzung von k791 (Meridian-Richtung tot).
#        Frage: Kann die Phase der Wand-Schließungen (Blattwechsel Θ ≡ π am
#        Meridian, Kräusel-Schließung K·L ≡ τ₀ längs des Rings) aus der
#        Hintergrund-Faserphase der Hopf-Verbindung stammen — längs des RINGS
#        (der anderen Grundrichtung der Wand) und/oder in halbzhahlig quantisierter
#        Kopplung (die Wand trägt Spin-½: H280 e^{−θi/2}je^{θi/2}, k781
#        Halbverschiebung)?
#
# Vorab-Kriterien (vor der Rechnung festgelegt):
#   P0  Kontrollen: Konstanten (τ₀, c, d, Fenster rational), β⁺ = 2/(4+c)
#       30 Stellen …4768 (Regression k791/k784), k781-P4-Trennung
#       dist(π, τ₀ mod 2π) = 0.881 als Anker; unkoppelte f=0-Kontrolle
#       reproduziert die beiden Ausgänge (1,4,1)/(2,4,2) mit β …4768.
#   P1  (exakt, neu): Der Ringkern ist die Faser über ∞ (k780 P1: Kern +
#       Lichtlinie = Hopf-Link, z₂ = 0). Die globale Hopf-Verbindung
#       α = Im(z̄₁dz₁ + z̄₂dz₂) (glatt auf ganz S³, F = ½ sin θ dθ∧dφ,
#       ∫_{S²}F = 2π, Euler +1) hat Faser-Holonomie ∮α = 2π ≡ 0 (mod 2π) —
#       und n·α ebenso (2πn ≡ 0): der Ring ist für ALLE Chern-Normierungen
#       automatisch trivial — KEIN Fenster-Input nötig.
#       Zweite Route für die Meridianphase (Kontrolle zu k791 P1): direkt
#       ∮_C α = 2π cos²χ ≡ ∓2π sin²χ (mod 2π) — deckungsgleich mit k791;
#       Annulus-Stokes-Konsistenz: ∮_C α − ∮_Faser α = −2π sin²χ exakt.
#   P2  (exakt, Struktur): L(2,1)-Variante (k780 P3: doppelt verzweigte
#       Überlagerung des Hopf-Links = L(2,1) = RP³ = SO(3); Grenze: die
#       dokumentierte Struktur ist S³ nach k776, L(2,1) ist die offene
#       Variante). Als freier Quotient S³/{±1} = Chern-2-Bündel:
#       Quotientenfaser hat halbe Länge → Ring-Phase π (nichttrivial!),
#       Meridian liftet doppelt (k781 P1, Bestand!) → Meridian-Phase
#       verdoppelt: 2·(∓2π sin²χ) = ∓4π sin²χ (nichttrivial).
#   P3  (exakt, Fenster): Ring-Kopplungs-Checks für die drei nichttrivialen
#       Ring-Phasen (π: L(2,1)-Skalar UND S³-Spinor; π/2: L(2,1)-Spinor):
#       additive Schließung K·L + φ_ring ≡ τ₀ (mod 2π) → β = 2/(k + c −
#       φ_ring/2π) → k-Intervalle [4.4972, 4.5023] bzw. [4.2472, 4.2523] —
#       kein ganzzahliges k (Margins ≥ 0.24) → LEER.
#   P4  (exakt, Scan): Meridian-Kopplungs-Scans für die halbzhahligen und
#       verdoppelten Shifts f ∈ {½, 2} (f = 1 = k791, Referenz-Kontrolle):
#       gekoppelte Schließung K_perp·r ± f·sin²χ = z (z ∈ ℤ ≥ 1),
#       K_perp ∈ {1,2}, k = 2…60, z = 1…80, beide Quadratzweige (symbolisch
#       via sympy verifiziert), Filter unverändert k790: Fenster [w1,w2];
#       Tiefe r = β(k+c)/2 ≥ d; z-Minimalität r − 1/K_perp < d; k-Minimalität
#       r > (k−1+c)/(2√2); Grundbereich β ≤ 1/√2.
#       ERWARTUNG: alle 6 Scan-Varianten LEER nach Filtern; f=1/σ=+1 muss
#       exakt das k791-P4b-Bild reproduzieren (genau 1 Rohmitglied (2,18,10))
#       — Regression-assert.
#   P5  Bilanz-Urteil: das 8er-Audit (Struktur × Kopplung × Loop) ist
#       komplett tot → die Wandkette ist in beiden Überlagerungsstrukturen
#       und beiden Kopplungsstufen hintergrundfrei; die Schließungen
#       (Θ ≡ π, K·L ≡ τ₀) sind rein wand-intern. Korollar: die (1,1)-Kurve
#       (Lichtlinie, h352) kombiniert beide Grundphasen, ihre Hintergrund-
#       anteile sind durch dieselben Ausschlüsse gedeckt.
#       Rest-Struktur unverändert (k791-Stand).
# Grenzen: L(2,1) ist die offene k780-Variante, nicht die dokumentierte
#       Struktur; die Spinor-Halbphasen sind unter der natürlichen ½-Kopplung
#       gerechnet; Wolfram-Gegenprobe steht aus.

import mpmath as mp
import sympy as sp
from fractions import Fraction

mp.mp.dps = 80

OUT = []
def p(s=""):
    OUT.append(str(s))

# ---------------------------------------------------------------- P0
p("=" * 74)
p("P0  Kontrollen")
p("=" * 74)

PI = mp.pi
tau0 = -2 * mp.atan(mp.mpf(3) / mp.sqrt(2))          # τ₀ = −2·arctan(3/√2)
c = tau0 / (2 * PI)
d = mp.log(3) / 2                                     # d = ½ ln 3
w1 = mp.mpf("0.54907"); w2 = mp.mpf("0.54978")        # Fenster k358 (rational)
w1q = Fraction(54907, 100000); w2q = Fraction(54978, 100000)
beta_plus = 2 / (4 + c)

p(f"tau0 = {mp.nstr(tau0, 30)}")
p(f"c    = {mp.nstr(c, 30)}   (= tau0/2pi)")
p(f"d    = {mp.nstr(d, 30)}   (= 0.5*ln 3)")
p(f"Fenster [w1, w2] = [{w1}, {w2}]  rational: {w1q}, {w2q}")
p(f"beta_plus = 2/(4+c) = {mp.nstr(beta_plus, 30)}")
# Regression k791/k784: Beta⁺ trägt …4768 in den 30 Stellen
bs = mp.nstr(beta_plus, 30)
assert bs.replace(".", "").startswith("0549417509080936"[:17]), bs
p("P0.a  beta_plus = 0.549417509080936…4768  (Regression k784/k791: OK)")

# k781-P4-Trennung als Anker: π ≢ τ₀ (mod 2π)
dist_pi_tau0 = abs((PI % (2 * PI)) - (tau0 % (2 * PI)))
p(f"dist(pi, tau0 mod 2pi) = {mp.nstr(dist_pi_tau0, 10)}  (Anker k781 P4: pi ≠ tau0)")
assert abs(dist_pi_tau0 - mp.mpf("0.881")) < 0.01

# Beziehung β = 2π/L mit L = π(k+c) (r=1): Konsistenz
k_out = 4
L_out = PI * (k_out + c)
assert abs(2 * PI / L_out - beta_plus) < 1e-30
p(f"beta = 2pi/L mit L = pi(k+c), k=4:  2pi/L = {mp.nstr(2*PI/L_out, 30)} = beta_plus  OK")
p()

# ---------------------------------------------------------------- P1
p("=" * 74)
p("P1  S³: Ring = Faser → Holonomie automatisch trivial; Meridian zweite Route")
p("=" * 74)

psi, chi, phi = sp.symbols("psi chi phi", real=True, positive=True)

# (a) Faser-Holonomie: Faserloop (e^{iψ}z₁⁰, e^{iψ}z₂⁰), α = Im(z̄dz) = dψ
alpha_faser = sp.integrate(1, (psi, 0, 2 * sp.pi))          # ∮ dψ
p(f"P1.a  ∮_Faser α = {alpha_faser}  ≡ 0 (mod 2π)  — exakt")
assert sp.simplify(alpha_faser - 2 * sp.pi) == 0
# n·α für beliebige Chern-Normierung n ∈ ℤ:
n = sp.symbols("n", integer=True, positive=True)
p(f"      n·α:  ∮ n·α = 2πn ≡ 0 (mod 2π) für ALLE n ∈ ℤ  — der Ring")
p(f"      ist automatisch trivial, KEIN Fenster-Input nötig.")
p()

# (b) Meridian zweite Route (direkt, ohne Kappen-Argument):
#     C(φ) = (cos χ e^{iφ}, sin χ e^{iψ₀}), ψ = ψ₀ konstant entlang C,
#     α|_C = Im(z̄₁ dz₁) = cos²χ dφ  →  ∮_C α = 2π cos²χ
meri_phase = sp.integrate(sp.cos(chi) ** 2, (phi, 0, 2 * sp.pi))
p(f"P1.b  ∮_Meridian α = 2π cos²χ = {meri_phase}")
# mod 2π: 2π cos²χ + 2π sin²χ = 2π → Phase ≡ ∓2π sin²χ (mod 2π)
ident = sp.simplify(meri_phase + 2 * sp.pi * sp.sin(chi) ** 2)
p(f"      2π cos²χ + 2π sin²χ = {sp.simplify(ident)}  exakt → Phase ≡ ∓2π sin²χ (mod 2π)")
assert sp.simplify(ident - 2 * sp.pi) == 0
p("      = k791-P1-Wert (Kappenfluss-Route): deckungsgleich mod 2π. Zweite")
p("      unabhängige Ableitung → stärkt die Wolfram-Gegenprobe.")
p()

# (c) Annulus-Stokes-Konsistenz: ∮_C α − ∮_Faser α = ∫_Annulus dα = −2π sin²χ
lhs = 2 * sp.pi * sp.cos(chi) ** 2 - 2 * sp.pi
# direkt: dα über den punctured cap: ∫ −2ρ dρ dφ, ρ: 0 → sin χ
annulus_integral = sp.integrate(sp.integrate(-2 * sp.Symbol("rho", real=True), (sp.Symbol("rho", real=True), 0, sp.sin(chi))), (phi, 0, 2 * sp.pi))
p(f"P1.c  ∮_C α − ∮_Faser α = 2π cos²χ − 2π = {sp.simplify(lhs)}")
p(f"      ∫_Annulus dα = {annulus_integral}   → Differenz exakt 0")
assert sp.simplify(lhs - annulus_integral) == 0
p("      (Stokes auf dem Schlauch-Annulus konsistent; die k791-Kappenroute")
p("       und die direkte Route sind dieselbe Geometrie.)")
p()

# ---------------------------------------------------------------- P2
p("=" * 74)
p("P2  L(2,1)-Variante (k780 P3): Quotientenfaser halbe Länge, Meridian doppelt")
p("=" * 74)

sin2chi_num = mp.sin(mp.mpf("0.5") * mp.asin(mp.mpf("0.5494175090809364768"))) ** 2
# sin²χ mit β = sin χ (Schichtanker h354 (i-a)): χ = arcsin(β)
chi_layer = mp.asin(beta_plus)
sin2chi = mp.sin(chi_layer) ** 2
p(f"β = sin χ (h354 (i-a)) → sin²χ = β² = {mp.nstr(sin2chi, 12)}")
p(f"      (Kontrolle: β² = {mp.nstr(beta_plus**2, 12)})")
assert abs(sin2chi - beta_plus**2) < 1e-40

p("P2.a  L(2,1) = S³/{±1} = Chern-2-Bündel (k780 P3): die Quotientenfaser")
p("      hat HALBE Länge (ψ ~ ψ+π) → Ring-Phase = π (nichttrivial!)")
p("P2.b  Meridian liftet doppelt (k781 P1, Bestand: Halbverschiebung) →")
p(f"      Meridian-Phase = 2·(∓2π sin²χ) = ∓4π sin²χ ≈ ∓{mp.nstr(4*PI*sin2chi, 12)} rad")
p("      (nichttrivial: weder ≡ 0 noch ≡ π)")
p("      Grenze: L(2,1) ist die offene k780-Variante; dokumentiert ist S³.")
p()

# ---------------------------------------------------------------- P3
p("=" * 74)
p("P3  Ring-Kopplung: additive Schließung K·L + φ_ring ≡ τ₀ (mod 2π)")
p("=" * 74)
# K·L + φ = 2πk + τ₀ → L = π(k + c − φ/2π) → β = 2π/L = 2/(k + c − φ/2π)
# Fenster: k + c − φ/2π ∈ [2/w2, 2/w1]
lo = 2 / w2; hi = 2 / w1
for name, phi_r in [("φ_ring = π   (L(2,1)-Skalar UND S³-Spinor)", mp.pi),
                    ("φ_ring = π/2 (L(2,1)-Spinor)", mp.pi / 2)]:
    klo = lo + phi_r / (2 * PI) - c
    khi = hi + phi_r / (2 * PI) - c
    p(f"P3   {name}")
    p(f"     → k ∈ [{mp.nstr(klo, 10)}, {mp.nstr(khi, 10)}]")
    k_lo_i = mp.floor(klo); k_hi_i = mp.ceil(khi)
    ints = [int(k) for k in range(int(k_lo_i), int(k_hi_i) + 1) if klo <= k <= khi]
    m_lo = klo - mp.floor(klo); m_hi = mp.ceil(khi) - khi
    p(f"     ganzzahlige k im Intervall: {ints if ints else 'KEINE'}"
      f"   (Margins {mp.nstr(m_lo, 6)} / {mp.nstr(m_hi, 6)})")
    assert not ints
p("P3   → beide Ring-Kopplungen LEER (kein ganzzahliges k, Margins ≥ 0.24)")
p("     → auch die halbzhahlige Ring-Phase stirbt am Fenster.")
p()

# ---------------------------------------------------------------- P4
p("=" * 74)
p("P4  Meridian-Kopplungs-Scans: K_perp·r ± f·sin²χ = z, f ∈ {½, 1, 2}")
p("=" * 74)
# Quadratzweige (symbolisch): closure K_perp·r + σ·f·β² = z, β = 2r/(k+c)
#   r = (z − σ f β²)/K_perp  →  σ f β² + (K_perp(k+c)/2)·β − z = 0
A_sym, f_sym, z_sym, s_sym = sp.symbols("A f z sigma")
beta_branch = sp.solve(sp.Eq(s_sym * f_sym * sp.Symbol("b")**2 + A_sym * sp.Symbol("b") - z_sym, 0), sp.Symbol("b"))
p("Symbolische Zweige (sympy solve):")
for b in beta_branch:
    p(f"   β = {sp.simplify(b)}")
p("   σ=+1:  β = [−A+√(A²+4fz)]/(2f)   (kleiner Ast, stetig gegen f→0)")
p("   σ=−1:  β = [A−√(A²−4fz)]/(2f)    (kleiner Ast; großer Ast β≈A/f ≫ Fenster)")
p()

def scan(f_mp, sigma):
    """Scan; Rückgabe: (rohe Treffer = im Fenster+Grundbereich, gefilterte)."""
    raw = []
    kept = []
    for K in (1, 2):
        for k in range(2, 61):
            Am = K * (k + c) / 2
            for z in range(1, 81):
                disc = Am**2 + 4 * f_mp * z * (1 if sigma > 0 else -1)
                if disc < 0:
                    continue
                if sigma > 0:
                    b = (-Am + mp.sqrt(disc)) / (2 * f_mp)
                else:
                    b = (Am - mp.sqrt(disc)) / (2 * f_mp)
                if b <= 0:
                    continue
                r = b * (k + c) / 2
                if not (w1 <= b <= w2) or b > 1 / mp.sqrt(2):
                    continue
                raw.append((K, k, z, b, r))
                if r < d:
                    continue
                if r - 1 / K >= d:
                    continue
                if r <= (k - 1 + c) / (2 * mp.sqrt(2)):
                    continue
                kept.append((K, k, z, b, r))
    return raw, kept

variants = [("f=1/2 (S³-Spinor-Meridian)", mp.mpf(1) / 2, +1),
            ("f=1/2 (σ=−1)",               mp.mpf(1) / 2, -1),
            ("f=1   (k791-Referenz)",      mp.mpf(1),     +1),
            ("f=1   (σ=−1)",               mp.mpf(1),     -1),
            ("f=2   (L(2,1)-Skalar-Meridian)", 2 * mp.mpf(1), +1),
            ("f=2   (σ=−1)",               2 * mp.mpf(1), -1)]
raw_f1 = None
for name, f_mp, sigma in variants:
    raw, kept = scan(f_mp, sigma)
    p(f"P4   {name}:  roh {len(raw)}, gefiltert {len(kept)}")
    if name.startswith("f=1   (k791-Referenz)"):
        raw_f1 = raw
        # Regression k791 P4b: genau 1 Rohmitglied (K=2, k=18, z=10)
        assert len(raw) == 1, raw
        K0, k0, z0, b0, r0 = raw[0]
        assert (K0, k0, z0) == (2, 18, 10), raw[0]
        p(f"      Regression k791 P4b: Rohmitglied {((K0, k0, z0))} β={mp.nstr(b0, 10)} OK")
        assert not kept
        p("      nach Filtern LEER (k791-Stand reproduziert)")
    elif kept:
        for kk in kept:
            p(f"      GEFILTERT-TREFFER: {kk}")
        assert not kept, name
    else:
        # Roh-Treffer (im Fenster) einzeln an Minimalität tot machen
        for (K, k, z, b, r) in raw[:6]:
            if r < d:
                reason = "Tiefe"
            elif r - 1 / K >= d:
                reason = "z-Minimalität"
            elif r <= (k - 1 + c) / (2 * mp.sqrt(2)):
                reason = "k-Minimalität"
            else:
                reason = "Grundbereich"
            p(f"      Roh-Treffer (K={K}, k={k}, z={z}) β={mp.nstr(b, 10)} r={mp.nstr(r, 8)} → tot: {reason}")
p()

# ---------------------------------------------------------------- P5
p("=" * 74)
p("P5  Bilanz: das 8er-Audit (Struktur × Kopplung × Loop) ist komplett tot")
p("=" * 74)
p("  Struktur        Kopplung   Ring (L-Loop)              Meridian")
p("  S³ (k776, dok.) Skalar     2π ≡ 0 — trivial (P1)      ∓2π sin²χ — k791 tot (P1.b)")
p("  S³              Spinor ½   π → k-Intervall leer (P3)  Shift ½·sin²χ — Scan leer (P4)")
p("  L(2,1) (k780 P3) Skalar    π → k-Intervall leer (P3)  Shift 2·sin²χ — Scan leer (P4)")
p("  L(2,1)          Spinor ½   π/2 → k-Intervall leer (P3) Shift 1·sin²χ — Scan leer (P4=f=1 Ref.)")
p()
p("Urteil: Die Wandkette ist in beiden Überlagerungsstrukturen (S³")
p("dokumentiert, L(2,1) = RP³ als k780-Variante) und beiden Kopplungs-")
p("stufen (Skalar, Spinor) HINTERGRUNDFREI. Die Schließungen (Θ ≡ π am")
p("Meridian, K·L ≡ τ₀ längs des Rings) sind rein wand-intern; die Abkopplung")
p("der Hintergrundphase (k791, Meridian) gilt jetzt in allen 8 Kombinationen.")
p("Korollar: die (1,1)-Kurve (Lichtlinie, h352) kombiniert beide Grund-")
p("phasen — ihre Hintergrundanteile sind durch dieselben Ausschlüsse gedeckt.")
p()
p("Rest-Struktur (unverändert k791-Stand): Monodromie-Struktur + minimale")
p("Varianz (K_perp ≠ 0) + Rate {1,2} (ausgangsinvariant) + Abkopplung (jetzt")
p("vollständig) + Träger-Lesart (SA, getragen) + Bit H540 (offen).")
p()
p("Grenzen: L(2,1) ist die offene k780-Variante; Spinor-Halbphasen unter der")
p("natürlichen ½-Kopplung; Wolfram-Gegenprobe k771–k792 steht aus.")
p()
p("k792 fertig — alle Vorab-Kriterien erfüllt (P0–P5).")

text = "\n".join(OUT) + "\n"
import os
os.makedirs("run", exist_ok=True)
with open("run/k792_out.txt", "w", encoding="utf-8") as fh:
    fh.write(text)
print(text)
