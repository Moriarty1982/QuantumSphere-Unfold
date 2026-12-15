# Vorab H607 (k880): Ist „T-Zweig ruht“ der Lichtpunkt P? Mit beiden Werten für β

Datum: 15.12.2026 · Folgetest aus H606 (OP1) · Auftrag Marc 15.12.2026 16:45: „probiere es durch und schau dir auch den anderen Wert für β_sym dabei an, den ich nicht setzen wollte, weil es nur eine Umbenennung gewesen wäre“.

**Lesart des Auftrags:** „der andere Wert“ = ½ ln 3 = artanh ½ = 0,5493061 (H271, Alternativlesart, im Register nicht gesetzt, weil „Tiefe = Geschwindigkeit“ nur Umbenennung von u² = 0 ist, H276/H277). Zum Vergleich läuft der Schließwert der Wandkette β_S = 0,5494175 (H584) mit. Registerwert β_sym = 0,5494056 (Zählpostulat).

## Hypothese
Unter dem Wörterbuch t = μ/|k| = 2λ ↔ |B|/|E| der Frames auf der Höhenlinie (H296, r70/H285: R 0, M β, P 1, T 1/β) ist „T-Zweig ruht“ (λ = ½, H606) genau der Lichtpunkt P. Prüffrage: legt das Wörterbuch in der Strafe (H600–H606) etwas fest, und trennt es die β-Werte?

## Seed-Eintrag, den der Test senken könnte
OP1 / β_sym (Zählpostulat) bzw. die Setzungen „Stärke λ“ und „Kompensator als Strafe auf das Feld“. Erwartung: keiner fällt.

## Vorwissen geprüft
H285 (Höhenlinie, Möbius-Wirkung von Schub und Dualitätsdrehung), H296 (|B|/|E| der Frames), H271/H276/H277/H491 (½ ln 3, nur m_W trennt), H584/H590 (β_S), H599 d (μ gesetzt), H600 c2, H605 (Rand sin θ* = 1/(4λ), für λ ≤ ¼ alles stabil), H606 (Eigenwerte ±|k| + 2λ, Jordan-Punkt am Rand).

## Kriterien (vor der Rechnung)
**a (nicht blind, Handrechnung):**
- a1: Mit t = 2λ ist die Energie des T-Zweigs E₋ = |k|(t − 1), null genau bei t = 1 (P).
- a2: E₊/|E₋| = (1 + t)/(1 − t) = e^{2 artanh t} (Doppler-Form).
- a3: t = ½ (λ = ¼) ist der Punkt, ab dem nach H605 alles bis π/2 stabil ist (sin θ* = 1), und artanh ½ = ½ ln 3. Der andere β-Wert erscheint also als Rapidität des Vollstabilitätspunkts. Als β gelesen braucht er wieder „Tiefe = Geschwindigkeit“ (H276), das ist die Umbenennung.

**b (blind, 64-dim Strafe, Feldzeit Z2, J_B-Strafe, |k| = 1):**
- b1: An M (t = β, λ = β/2) und T (t = 1/β, λ = 1/(2β)) für die drei β-Werte: Rand θ* (Minimum über 28 Richtungen wie H605) und Streuung. Treffer, wenn θ*_M oder θ*_T für genau einen β-Wert auf 10⁻⁶ ein Bestandswinkel ist (π/12, π/6, π/4, π/3, 5π/12, 2α = 57,569280°, 90° − 2α, Baumwerte ± 2φ).
- b2: Hat A(λ_M, θ) oder A(λ_T, θ) bei einem Bestandswinkel θ ∈ {0, π/6, π/3, π/6 − 2φ, π/3 − 2φ} einen Jordan-Block (dim Kern (A − w)² > dim Kern (A − w) für einen Eigenwert w)?
- b3: Dualität J_B (M ↔ T, t ↦ 1/t): Ist der Rand bei t und 1/t verknüpft (θ*(1/t) = π/2 − θ*(t) oder gleiches Spektrum bis auf Skala)?
- b4: Unterscheidet irgendeine Größe aus b1–b3 die drei β-Werte über die Rundung hinaus (relative Änderung ≥ Abstand der β-Werte, also keine Verstärkung)?

**c:** Bestandsstelle, die Verstimmung/Frequenz als |B|/|E| oder Geschwindigkeit liest (git grep).

**Urteil:** trägt = c erfüllt und b1 oder b2 trifft für genau einen β-Wert; trägt teilweise = b1 oder b2 oder b3 erfüllt; nur umbenannt = nur a; widerlegt = a falsch.

Erwartung: nur umbenannt; die drei β-Werte liegen 10⁻⁴ auseinander, nichts in der Strafe verstärkt den Abstand.

Werkzeuge: Python (numpy/scipy, k880_test_h607.py), Wolfram-Gegenprobe (k880b_gegenprobe.wl) für a und die exakten Ränder.
