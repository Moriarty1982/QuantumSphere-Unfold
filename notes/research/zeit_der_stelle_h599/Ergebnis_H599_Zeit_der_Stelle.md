# Ergebnis H599 (k872): Welche Zeit nimmt die Stelle?

Stand 14.12.2026. Vorab-Notiz `Vorab_H599_Zeit_der_Stelle.md`, Commit 9d70a46f, vor der Rechnung. Modell: Claude Opus 5.5
(Claude-Code-Cloud-Thread, Denktiefe nicht dokumentiert). Auftrag des Autors (Karte nach H598): „Welche Zeit nimmt die Stelle“.

## Urteil: trägt teilweise (nach Wortlaut der Vorab-Regel; Teil a nicht blind, Teile b und d blind)

Die Stelle (Krein-Zusammenstoß, Deckel u² = 0, H74/H559) kann **nur in der Feldzeit Z2** stehen (D_θ mit äußerem ℂ, Minkowski-
Lesart H318), nicht in der Bestandszeit Z1 (Fluss von G, S6). In Z2 stehen an jeder Frequenz |k| Moden beider Energievorzeichen in
gleicher Zahl, und eine antilineare Paarkopplung g·(F₋ₖᵀ M Fₖ + c.c.) mit einem Bestandsoperator M erzeugt den Zusammenstoß (b1 und
b3 erfüllt). Ohne Verstimmung ist die Stelle aber bei jeder Stärke g > 0 instabil (H74 Fall a), einen Deckel bei endlicher Stärke
gibt es nur mit Verstimmung. Die Bestandszeit Z1 liefert diese Verstimmung als Drift von θ, aber nur für Impulse mit Tiefenanteil
k₈ ≠ 0 und mit gesetzter Rate (d nur teilweise). Keine Bestandsstelle rechnet die Stelle als negativen Zweig von D_θ mit
antilinearer Kopplung (c nur teilweise). Die Paarform der Kopplung ist gesetzt, nur M stammt aus dem Bestand.

## Befunde

**Teil a (Z1, exakt, nicht blind).** G hat die Eigenwerte ±i/2 (7-fach je Vorzeichen) und ±3i/2, alle Krein-Signaturen sind positiv,
weil H_S = I·G positiv definit ist (Eigenwerte ½ und 3/2). 2000 zufällige symmetrische Kopplungen mit ‖V‖ < ½: Spektrum immer rein
imaginär und diagonalisierbar. Rang 1 (V = −g·vvᵀ, 200 Richtungen): Instabilität genau dann, wenn H_S − gvvᵀ die Definitheit
verliert, g* = 1/(vᵀH_S⁻¹v) ∈ [0,5005; 0,8058], Abweichung 2·10⁻¹⁴. Als Kopplung über ihren symmetrischen Anteil: J_B, X, C16 genau
bei g* = ½ (der Energieskala), J_L und 1 bis g = 10 nie; L8, R8, G haben keinen symmetrischen Anteil. In Z1 gibt es also keinen
Zusammenstoß unterhalb der Energieskala. Die Stelle passt nicht in die Bestandszeit (im Einklang mit H598).

**Teil b (Z2, realifiziert, Impulse k und −k, ℝ⁶⁴).** Energieform S = [[Re H, −Im H], [Im H, Re H]] je Block, H(±k) = ±iK_k.
- b1 (blind, erfüllt): Der Eigenraum zu +i (|k| = 1) hat Dimension 32, die Energieform hat dort die Trägheit 16 positiv und 16 negativ
  (Python und Wolfram W3). Das ist die Lage von H74: gleiche Frequenz, entgegengesetzte Energie. (Ein erster Lauf zählte die Signatur
  über einzelne Eigenvektoren eines entarteten Eigenraums und fand 0/0. Methodenfehler, ersetzt durch die Gram-Matrix auf dem
  ganzen Eigenraum.)
- b2 (erfüllt, wie H597): 500 zufällige ℂ-lineare hermitesche Kopplungen (g bis 3) und alle Bestandsoperatoren als ℂ-lineare Kopplung
  k ↔ −k: nie instabil (Q bleibt erhalten und ist positiv).
- b3 (blind, erfüllt nach Wortlaut): Die antilineare Paarkopplung mit M ∈ {J_B, X, J_L, C16, L8, R8, G} macht die Stelle bei g = 0,05
  in allen 40 Richtungen und bei allen drei θ instabil. Für J_B bei θ = 0 ist die Rate genau g (Wolfram W4: 0,2 bei g = 1/5), das
  säkulare Kopplungselement |P₊ᵀ J_B P₊| ist 1. M = 1 koppelt nie (säkulares Element 0, P₊ᵀP₊ = 0). Ohne Verstimmung ist die Schwelle
  g* = 0: jede Kopplung macht die Stelle instabil, wie H74 Fall a.

**Teil d (Verstimmung).**
- μ·1 (chemisches Potential, gleich der freien Rate des mitdrehenden Rahmens E − μQ aus H594, gesetzt): Deckel bei g* = μ für J_B und
  X (Python μ = ¼ und ½; Wolfram W5: stabil bis g = ½, instabil bei 3/5, bei g = ½ Eigenwerte ±i mit algebraischer Vielfachheit 32 und
  geometrischer 16, also Jordan-Blöcke). Die Verstimmung der Paarfrequenzen ist 2μ, der Deckel ε = Δ/2 ist genau die Form aus H559.
- **Z1 in Z2 (blind, nachträglich als Teil d2 ausgeführt):** e^{sG} L_j(θ) e^{−sG} = L_j(θ + s) für alle acht Einheiten (Python
  Abweichung 7·10⁻¹⁴, Wolfram W1 symbolisch). Der Fluss von G ist also die Drift von θ in der Familie D_θ (H318/H345). Mit μ·iG als
  Zusatz in H gilt: Ist k₈ = 0, verstimmt die Drift das Paar nicht, J_B macht die Stelle bei jeder Stärke instabil (6 Richtungen,
  Schwelle < 10⁻⁶; Wolfram W7 Rate 0,0097 bei g = 1/100). In Tiefenrichtung k = e₈ gibt es einen Deckel bei g* = μ/2 (J_B, X, C16)
  bzw. 2μ (J_L, R8, 1); Wolfram W6: stabil bis g = ¼, instabil bei 3/10, bei g = ¼ Eigenwerte ±i mit Vielfachheit 28 und
  geometrisch 14 (Jordan). Allgemeine Richtungen liegen dazwischen (J_B: g*/μ von 0,015 bis 0,50 über 60 Richtungen, Korrelation mit
  |k₈| 0,72), eine geschlossene Formel wurde nicht gefunden.

**Teil c (Bestand, Bericht).** H74 und H77 rechnen die Stelle je Mode als Oszillator mit Dispersion in k (ω_T² = k² − m², H77 Lesart B),
also in einer Feldzeit vom Typ Z2, nie im Fluss von G. Sie führen T aber als eigenen Oszillator mit gesetztem Vorzeichen (Lesart B),
nicht als negativen Zweig eines Felds. H559, H560 und H562 rechnen in Einheiten ω_T = 1 ohne Angabe der Zeit. H597 fand keine
Fundstelle für „T = negativer Zweig“ (13 Fundstellen), H594 nur die freie Rate. Keine Fundstelle schreibt eine antilineare
Paarkopplung. Teil c ist damit nur teilweise erfüllt.

## Antwort auf die Frage

Die Stelle nimmt die Feldzeit Z2. Dort ist T der negative Zweig derselben Frequenz (H597), und der Deckel ist ein echter
Krein-Zusammenstoß. Die Bestandszeit Z1 kommt nur als Drift von θ hinein und verstimmt dann nur Impulse mit Tiefenanteil. Die
Spannung aus H598 (H77 Lesart B gegen S6) löst sich damit als Wahl der Zeit auf: Lesart B gehört zu Z2, S6 zu Z1, und der Bestand
verbindet beide über e^{sG}. Gesetzt bleiben die antilineare Paarkopplung (Form), ihre Stärke und die Rate der Verstimmung.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (exakt): Krein-Definitheit in Z1; Trägheit 16/16 in Z2; Erhaltung von Q unter ℂ-linearen Kopplungen; e^{sG} = Drift von θ;
  Jordan-Punkte bei g* = μ (μ·1) und g* = μ/2 (G-Drift, k = e₈).
- Gesetzt: antilineare Paarform F₋ₖᵀ M Fₖ, Stärke g, Rate μ (für G gleich der Rate c aus S6, H345: c ≠ 0 bleibt Setzung), Wahl M.
- Nachträglich: Teil d2 als eigene Prüfung, die Richtungsabhängigkeit über k₈ und die Lesart „Spannung H598 = Wahl der Zeit“.
- Nichts rückwärts bestimmt.

## Seed-Liste

Gleich (6 Zahlen, 1 Bit, 8 Setzungen). T-Vorzeichen (H77 Lesart B) und u² = 0 bleiben gesetzt, jetzt eingeordnet als negativer Zweig
in Z2 und Krein-Zusammenstoß mit gesetzter antilinearer Kopplung. Register v5.13.0 unverändert, OP1–OP5 offen.

## Rechnung und Grenzen

- Python `k872_test_h599.py` → `k872_out.txt`: 16 PASS, 0 FAIL (Saat 872; nach dem Methodenwechsel in b1 und der Neufassung von d2).
- Wolfram `k872b_gegenprobe.wl` → `k872b_out.txt`: W0–W7, alles gleich wie Python, exakt bis auf die 30-stelligen Raten.
- Grenzen: nur |k| = 1 (Skala), zufällige Richtungen, Paarkopplung nur k ↔ −k (keine Kopplung innerhalb eines Impulses), Bestandsliste
  der M endlich; die Schwelle für allgemeine Richtungen unter G-Drift nur numerisch.
- Frame: Rechen-Frame der Feldgleichung (Z2) und der Bestandszeit (Z1), Krein-Signaturen invariant unter symplektischem Basiswechsel,
  keine Abbildung zwischen Frames.

## Möglicher Folgetest

Steht die antilineare Paarkopplung im Bestand, etwa als HC-Schritt quer zur Wand (H345: Π = ∓ε·I·F₀, C-ungerade) oder als J_B-Kanal
des Kompensators? Dann wäre die Kopplungsform hergeleitet, und mit der G-Drift in Tiefenrichtung hätte die Stelle zwei Bestandsteile.
