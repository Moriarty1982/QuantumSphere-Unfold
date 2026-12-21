# Suchlauf k894: eine Schließung „Hälfte an der Wand“ finden lassen (Erkundung)

Stand 21.12.2026, vor dem Lauf festgeschrieben. Erkundung ohne Urteil, keine H-Nummer.
Auftrag des Autors (21.12.2026): ein Suchprogramm soll selbst eine Schließung finden, danach wird rückwärts gelesen,
wie es darauf gekommen ist. Treffer gelten nur als Vermutung, bis ein eigener H-Test mit Vorab-Kriterium sie prüft.

## Frage

H620 (v5-r138): Die Hälfte der Paarüberlappung entsteht durch genau einen Kopienschritt U = exp(2πG/3) (H571),
aber die zwei Wandrichtungen A₊, A₋ unterscheiden sich ohne Kopienschritt. Gesucht sind Wege aus Bausteinen des
Bestands **ohne U**, auf denen zwei Alternativen sich auf dem Paar (f, l) genau um einen Kopienschritt unterscheiden.

## Frame

Rechen-Frame wie H620: der reelle 16-dimensionale Modenraum der I9-Sonden (H512-Basis), keine Übertragung in einen
anderen Frame. Die Suche ist reine Algebra in diesem Raum.

## Bausteine (fest, 16 Buchstaben, alle ohne U und ohne exp(G))

Matrizen aus `notes/research/i9_sonden_hc/hc_halo.py` und `i9_halo_frame.py`, wie in k893.

- orthogonal: B (= J_B), C = diag(1⁸, −1⁸), D̃ = D + Z, T̂ = T/√15;
- Projektoren: P = (1 + B)/2, P̄ = 1 − P, Z = K Kᵀ, Q = 1 − Z, C± = (1 ± C)/2, D± = (1 ± D̃)/2;
- Wand: N₊ = A₊ᵀA₊, N₋ = A₋ᵀA₋, X₊₋ = A₊ᵀA₋, X₋₊ = A₋ᵀA₊ mit A± = Kᵀ L (L₁ ± L₂) G/√2.

Paar: f = (e₂ + e₉)/√2, l = L f, L = B C.

## Suchraum

Alle Wörter W der Länge 0 bis 3 über den 16 Buchstaben (4369 Wörter), als Operatoren auf (f, l). Wörter mit gleichem
Bild (W f, W l) bis auf einen gemeinsamen Faktor zählen einmal (kürzestes Wort bleibt), Wörter mit Paarnorm 0 fallen
weg. Eine „Alternative“ ist ein solches Wort. Geprüft werden alle Paare (W₁, W₂) von Alternativen. Länge 4 nur, wenn
Rechenzeit und Speicher es erlauben, sonst als Stichprobe; das wird in der Ausgabe gesagt.

## Zielbedingungen

- **Ziel S (streng, die Schließung):** (W₂ f, W₂ l) = c · (W₁ f, W₁ l) · R(θ) mit c ≠ 0 und θ ∈ {±60°, ±120°}
  (R = Drehung der Ebene (f, l); das ist der Kopienschritt bzw. sein Quadrat auf dem Paar, U f = f/2 + √3 l/2).
  Die zwei Alternativen unterscheiden sich dann genau um einen Kopienschritt. Toleranz 10⁻⁹.
- **Ziel W (schwach):** normierte Paarüberlappung der zwei Alternativen |r₁₂| = ½,
  r₁₂ = (⟨W₁f, W₂f⟩⟨W₁l, W₂l⟩ + ⟨W₁f, W₂l⟩⟨W₁l, W₂f⟩)/√(n₁ n₂), n_i = ⟨W_if, W_if⟩⟨W_il, W_il⟩ + ⟨W_if, W_il⟩².

Triviale Paare (W₁, W₂ gleiches Bild) zählen nicht.

## Kontrollen (falsche Ziele und Nullmodelle)

1. Falsche Winkel für Ziel S, dieselbe Suche: θ ∈ {±30°, ±150°} (Geschwister: gleicher Zahlkörper, auch |r| = ½),
   {±45°, ±135°}, {±36°, ±144°}, {±72°, ±108°}, {±15°, ±165°}, {±75°, ±105°}, ± arccos(1/3) und Supplement,
   ± arccos(1/4) und Supplement, ±360°/7 und Supplement.
2. Falsche Werte für Ziel W: |r₁₂| ∈ {1/5, 1/4, 1/3, 2/5, 3/5, 2/3, 3/4, 1/√2, √3/2, (√5 − 1)/4}.
3. Nullmodell „T̂ ersetzt“: T̂ durch eine Haar-zufällige orthogonale Matrix ersetzt, 5 Saaten (894 bis 898), dieselbe Zählung.
4. Nullmodell „anderes Paar“: f′ = (e_a + e_b)/√2, l′ = L f′ für alle a ∈ 1…7, b ∈ 9…15 (49 Paare), Zählung für Ziel S.
5. Abbau: dieselbe Zählung ohne T̂, ohne Wand-Buchstaben, ohne Projektoren, nur orthogonale Buchstaben.

## Was als Fund zählt

Kein Urteil. Berichtet werden die Zählungen aller Ziele und Kontrollen nebeneinander. Ein Treffer von Ziel S heißt
„Kandidat“, wenn 60°/120° im Bestandslauf vorkommt. „Auffällig“ heißt er nur, wenn die Zahl der 60°/120°-Treffer größer
ist als bei jedem falschen Winkel außer den Geschwistern 30°/150° und wenn sie in den Nullmodellen 3 im Mittel deutlich
kleiner ist. Danach werden die kürzesten Kandidaten ausgeschrieben, jeder Buchstabe probeweise weggelassen und der
gemeinsame Kern gelesen. Jede Deutung ist nachträglich und nicht blind; sie wird erst mit einem eigenen H-Test geprüft.

## Seed-Liste

Kein Eintrag kann durch diese Erkundung fallen (6 Zahlen, 1 Bit, 8 Setzungen bleiben). Register v5.16.0 unberührt.

## Vorwissen geprüft

H620 (`notes/research/haelfte_kopienschritt_h620/`): kein U-freies orthogonales Wort bis Länge 5 gibt |r| = ½
(nächster Wert 113/225); A₋E₄ = diag(−1, 1)·A₊ D̃ E₄. H571 (Kopienschritt, Kernladung). v5-r136 (zwei Sonden am
Heisenberg-Kompensator, mittlere Kontaktstärke = halber Spitzenwert, keine feste Restkohärenz). Neu gegenüber H620:
Projektoren und Wand-Buchstaben als Bausteine, Paare von Alternativen statt eines Worts, strenge Bedingung S.

## Werkzeuge

Python/numpy für die Suche (endliche Aufzählung, Gram-Matrizen), sympy für die exakte Nachrechnung der kürzesten
Kandidaten. Wolfram-Gegenprobe nur für ausgeschriebene Kandidaten, falls es welche gibt. Qiskit ist ungeeignet
(keine Schaltung). Speicher vor dem Lauf: 15,8 GB frei.
