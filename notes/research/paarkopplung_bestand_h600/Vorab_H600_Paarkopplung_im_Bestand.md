# Vorab-Notiz H600 (k873): Steht die antilineare Paarkopplung der Stelle im Bestand?

Datum: 14.12.2026. Auftrag: Marc wählte auf der Karte nach H599 „Antilineare Kopplung im Bestand“. Strang OP1 (Stelle, Deckel u² = 0).
Modell: Claude Opus 5.5 (Hypothese, Vorab, Urteil). Diese Notiz wird vor jeder Rechnung committet.

## Ausgangslage (H599)
Die Stelle (Krein-Zusammenstoß, Deckel u² = 0) kann nur in der Feldzeit Z2 stehen (D_θ mit äußerem ℂ, Paar F_k, F_{−k}).
ℂ-lineare Kopplungen erhalten die Ladung Q und sind nie instabil. Eine antilineare Paarkopplung V = g(F_{−k}ᵀ M F_k + c.c.) mit
einem Bestandsoperator M macht die Stelle bei jedem g > 0 instabil. Ein Deckel bei endlicher Stärke entsteht nur mit Verstimmung
(μ·1: g* = μ, Jordan). Gesetzt blieben Paarform, Stärke und Rate.

## Vorwissen geprüft
- v4.9.0-r02.3/r02.4 (`v490-post-release-layers.tex` Z. 250–290, 386, 585): auf ℂ³ (z = E + iB) ist J_B z = i z̄ antilinear,
  „antilinearity is time reversal“, Symmetrie der quellfreien Maxwell-Gleichungen; C_HC = ½(id + J_B) nur reell-linear (r03.1).
- `prop:compensator` (v470/10_sphaera_and_physics.tex:413): C(f) = ½(f + Jf), Materie f und Tachyon-Bild Jf.
- H387 (z2_vorzeichen_kondensation_h387): 𝓗_C als Hilfsfeld, Kopplung γ Ψ̄ 𝓗_C Ψ, Strafe U_HC = λ_H ‖𝓗_C − Λ‖² auf 𝓗_C (nicht auf Ψ).
- H388/H389: J_B antilinear (8 gegen 8), J_L linear; v5-r10: J_B, X antilinear bezüglich i := L8.
- H597: K·J_B bildet bei θ = 0 Lösungen (k, ω) auf (−k, −ω) ab; F = J_B F̄ verträglich, dann E₁ ≡ 0.
- H598: J_B I-antilinear (I = R8), D_θ ohne innere komplexe Struktur.
- H345: HC-Schritt Ψ ∝ F₀ ∓ i ε I F₀ (I = R8), Π = ∓ε I F₀; Tiefenverschiebung = HC-Ausgang.
- H562, H592: Deckel als Identität bei gleichen Gewichten (Rang-1-Potential), HC-Potential gibt u² > 0.
- H559/H560: H74-Deckel ε = Δ/2 ⇔ u² = 0.

## Hypothese
Die antilineare Paarkopplung der Stelle steht im Bestand als der antilineare Frame-Tausch J_B (r02.3) im Kompensator. In Z2
(äußeres ℂ = ℂ von r02) ist die Strafe auf den Kompensator-Kanal P_λ(F) = λ ‖F − J_B F̄‖² (Feld gleich seinem Tachyon-Bild)
die Summe aus einer Verstimmung μ = 2λ und einer Paarkopplung mit M = J_B und |g| = 2λ. Nach H599 liegt die Stelle dann für jedes
λ > 0 genau auf dem Deckel (Deckel als Identität). Zweiter Kandidat: der HC-Schritt H345.

Erwartung von Hand (deshalb Teil a nicht blind, Teil b zum Teil nicht blind): |g| = μ folgt aus der Zerlegung der Strafe; das trifft
die H599-Schwelle g* = μ.

## Teile und Kriterien (vor der Rechnung festgelegt)
- **a (nicht blind):** J_B K ist eine antilineare Involution auf 𝕊 ⊗ ℂ (J_B reell, symmetrisch, J_B² = 1); in Impulsen
  (J_B K F)_k = J_B conj(F_{−k}); P_λ = 2λ(‖F_k‖² + ‖F_{−k}‖²) − 4λ Re(F_{−k}ᵀ J_B F_k) je Paar, also μ = 2λ und |g| = 2λ in der
  Normierung von k872. Exakt, zwei Werkzeuge (Python, Wolfram).
- **b (blind in Richtung und θ):** Z2-Paar (k872-Aufbau) plus P_λ, θ = 0: für λ ∈ {0,05; 0,2; 0,5; 1; 3} und 40 zufällige
  Richtungen k (|k| = 1) ist max Re ≤ 10⁻⁷ und es gibt einen Jordan-Block (algebraische Vielfachheit > geometrische, oder
  Eigenvektor-Kondition > 10⁶). Erfüllt, wenn in allen Fällen. Bericht zusätzlich für θ = π/6, π/4 (dort antikommutiert J_B nicht
  mit allen Einheiten, H597): stabil oder instabil, Anteil der Richtungen.
- **c (blind, Fundstellen):** c1: Der Bestand schreibt J_B antilinear bezüglich desselben i, mit dem die Zeit läuft (i∂_t in r02,
  Riemann–Silberstein). c2: Eine Bestandsstelle setzt den Kompensator als quadratischen Term in die Dynamik des Felds (Strafe oder
  Energie auf F, nicht nur auf das Hilfsfeld 𝓗_C). c erfüllt, wenn c1 und c2.
- **d (nicht blind):** HC-Schritt H345 als Abbildung auf dem komplexen Z2-Feld: antilinearer Anteil bezüglich des äußeren i.
  Erwartung null (ℂ-linear); auf reellem Eingang ist er relativ zur Aufteilung nach I = R8 eine Bogoljubow-Abbildung mit
  tanh r = (1 − ε)/(1 + ε). Kriterium d („HC-Schritt liefert die Paarkopplung in Z2“) erfüllt, wenn der antilineare Anteil ≠ 0.

## Urteilsregel
- **trägt:** a, b und c.
- **trägt teilweise:** a und b, c1 ohne c2 (Deckel als Identität aus dem Bestands-J_B, aber die Strafe auf F ist gesetzt).
- **nur umbenannt:** a, aber b nur bei abgestimmtem Verhältnis oder c1 nicht erfüllt.
- **widerlegt:** a nicht erfüllt, oder b nicht erfüllt.

## Seed-Liste
Könnte senken: die gesetzte Paarform der Stelle und den Deckel u² = 0 (Restannahme der Wandkette „Tiefe ½ ln 3 mit u² = 0“) sowie
das T-Vorzeichen (H77 Lesart B), falls T = J_B-Bild in Z2 aus dem Bestand folgt. Senkt nur bei „trägt“.

## Frame-Werkzeug-Matrix
Rechen-Frame: Feldzeit Z2 (D_θ mit äußerem ℂ, Impulspaar k, −k). Invariant: Spektrum, Jordan-Struktur, Krein-Signaturen.
Nichts wird in den Materie-Frame übersetzt; keine Messzahl.

## Werkzeuge
Python (numpy, scipy) `k873_test_h600.py` → `k873_out.txt`; Wolfram `k873b_gegenprobe.wl` → `k873b_out.txt` (exakte Zerlegung a,
Jordan-Struktur an Stichproben b).
