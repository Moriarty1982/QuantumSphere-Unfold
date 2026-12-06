# Vorab-Notiz H515: Trägt die direkte Kern-Kern-Kopplung e₀–e₈ den Vorteil von e₈ im OP5-Lauf?

**06.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „H515: Kern-Kern-Kopplung testen“ (22:42 UTC). Skript `k746_kern_kopplung_h515.py`,
Gegenprobe `k746b_gegenprobe.wl`. Vorgeschichte: H512 (k743), H513 (k744), H514 (k745), Erkundung Punkt 45 (`k_e8_zerlegung_out.txt`).

## Frage
In H514 bleibt J im Median bis t₀ = 2,40 positiv, wenn die Zeit-Einheit e₈ den Anteil einer τ = −1-Sonde übernimmt (e₀: 1,91). Punkt 45 (Erkundung, nicht blind)
legte nahe: ohne den einen Eintrag T[e₀, e₈] verhalten sich beide Kern-Sonden fast gleich (2,08 / 2,12). Trägt die **Richtung** dieser einen antisymmetrischen
Kopplung (T[e₀, e₈] = −1 = −T[e₈, e₀]) den Vorteil, oder hängt er an den Mustern der Kern-Zeilen?

## Aufbau (wie H514)
Sonden-Raum, Zuordnung Punkt 35, C = diag(τ)/4, M = i·S/√15 mit S = √15·T (Einträge ±1), Klasse B (u₁ = e_A, u₂ = cos θ e_B + e^{iφ} sin θ e_K, A τ = +1, B τ = −1,
K ∈ {e₀, e₈}), Saat 514, 19600 Ziehungen, dieselben Ziehungen für e₀ und e₈. Treffer: J, H, ä > 0 bei t = ½. t₀ = erste Nullstelle von J (DOP853, bis t = 8).
D = Median t₀(e₈) − Median t₀(e₀) über die Treffer.

Varianten (nur der Eintrag e₀–e₈ bzw. die Kern-Zeilen werden geändert, Antisymmetrie bleibt):
- S(λ): Eintrag S[e₀, e₈] = −λ (S[e₈, e₀] = +λ), λ ∈ {−1, −½, 0, ½, 1, 3/2, 2}; λ = 1 ist das Original, λ = −1 dreht nur die Richtung dieser Kopplung.
- Gleiche Muster: beide Kern-Zeilen im τ-Muster (S[e₀, j] := S[e₈, j] auf den 14 Sonden) bzw. beide gleichförmig (S[e₈, j] := S[e₀, j]), je mit λ = 1 und λ = −1.
  Mit gleichen Mustern unterscheidet nur noch die Richtung des Eintrags e₀–e₈ die beiden Kern-Sonden.

## Kriterien
- **K1 (Richtung tauscht die Rollen):** S(−1): Median t₀(e₀) > Median t₀(e₈) (D(−1) < 0), mit mindestens 30 Treffern je Kern-Sonde.
- **K2 (Stärke ordnet):** D(λ) steigt über die sieben λ monoton, eine Verletzung um höchstens 0,05 erlaubt.
- **K3 (Kopplung allein trennt):** bei gleichen Mustern (beide τ-Muster und beide gleichförmig) gilt |D(±1)| ≥ 0,2 und D(+1) > 0.

## Urteil (Regel)
trägt: K1, K2, K3 erfüllt. trägt teilweise: genau zwei erfüllt. widerlegt: höchstens eines.

## Nicht blind / Kontrollen
- Bei gleichen Mustern tauscht die Vertauschung e₀ ↔ e₈ das Vorzeichen von λ (C, Ziehungen und Muster bleiben gleich), daher exakt D(−λ) = −D(λ) und D(0) = 0.
  Das steht vorab analytisch fest (Kontrolle, nicht blind); blind ist der Betrag und das Vorzeichen von D(+1).
- λ = 0 und λ = 1 im Originalmuster sind aus Punkt 45 bzw. H514 bekannt (2,08/2,12; 1,91/2,40), nicht blind.
- Varianten mit λ ≠ ±1 und mit geänderten Mustern sind keine Vierteldrehung mehr (S² ≠ −15), also keine Kopplung aus linken Kanten; das wird je Variante ausgegeben.

## Vorwissen geprüft
H512–H514 (Ordner `kern_dritte_mode_h512/`, `kern_anteil_sonde_h513/`, `kern_e8_h514/`), Punkt 45 (`Aufbau_Erkundung.md`), OP5-Original
`analysis/OP5_Triadic_Sonde_Field_Equation.md`, `notes/anleitungen/op5-vergleichsmodell-rechnen.md` (Abschnitt „Bereits beantwortet“: Zwei-Sonden-Ausschluss,
J beschränkt). Kein Vorbefund zur Richtung der Kern-Kern-Kopplung.

## Seed-Liste
Kein Eintrag kann fallen (OP5-Vergleichsmodell, Λ bleibt Eingabe); erwartet: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.11.0 unberührt.
