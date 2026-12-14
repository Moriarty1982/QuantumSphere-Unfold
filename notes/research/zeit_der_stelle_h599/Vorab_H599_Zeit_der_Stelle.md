# Vorab H599 (k872): Welche Zeit nimmt die Stelle?

Stand 14.12.2026, vor der Rechnung festgeschrieben. Auftrag des Autors (Karte nach H598): „Welche Zeit nimmt die Stelle“. Modell: Claude
Opus 5.5 (Claude-Code-Cloud-Thread). Nummern H599, k872 vor dem Commit gegen `origin/main` und offene PRs geprüft (frei).

## Gegenstand

Die Stelle (H74, H559) ist ein Paar aus M-Mode mit positiver und T-Mode mit negativer Energie bei gleicher Frequenz. Ihr Deckel u² = 0
ist ein Jordan-Block. In der Sprache linearer Hamilton-Systeme ist das ein **Krein-Zusammenstoß**: Zwei Eigenwerte ±iω mit
entgegengesetzter Krein-Signatur treffen sich. Die Krein-Signatur ist das Vorzeichen der erhaltenen Energieform auf dem Eigenraum.

H598 hat gezeigt, dass der Bestand zwei verschiedene Zeiten kennt:

- **Zeit Z1 (S6):** Fluss von G auf 𝕊 (16 reell), Einheit I = R(e₈), Energie H_S = I·G, positiv definit.
- **Zeit Z2 (D_θ, Minkowski-Lesart x₀ = it, H318):** ∂₀ mit äußerem ℂ, H(k) = i Σ k_j L_j auf ℂ⊗𝕊, Ladung Q = ⟨F, F⟩ positiv,
  Energie E₁ = ⟨F, H F⟩ indefinit (Zweige ±|k|).

H599 fragt, in welcher der beiden Zeiten die Stelle mit ihrem Jordan-Block überhaupt stehen kann und mit welcher Kopplung.

## Erwartung von Hand (zum Teil nicht blind)

- **Z1:** Der Erzeuger ist A = I·(H_S + V) mit symmetrischem V. Solange H_S + V positiv definit ist, haben alle Eigenwerte dieselbe
  Krein-Signatur: kein Jordan-Block, für jede Kopplung (Satz von Krein). Ein Zusammenstoß braucht eine Kopplung von der Größe der
  Energie selbst (‖V‖ ≥ ½ = kleinster Eigenwert von H_S). Das ist nicht blind.
- **Z2, realifiziert:** Mit der Symplektik aus dem äußeren i ist die erhaltene Energie E₁. Der Zweig +|k| hat die Krein-Signatur +, der
  Zweig −|k| liefert im Reellen dieselbe Frequenz |k| mit Signatur −. Das ist genau die Lage von H74 (gleiche Frequenz, entgegengesetzte
  Energie). ℂ-lineare Kopplungen erhalten zusätzlich Q (positiv) und geben nie einen Jordan-Block (H597). Ein Jordan-Block braucht eine
  ℂ-antilineare Kopplung, also eine, die F mit F̄ mischt und damit die Impulse k und −k verbindet (Majorana-artig). Offen (blind) ist,
  ob die Bestandsoperatoren J_B, X, J_L, C16, L8, R8 mit K (komplexe Konjugation) eine zulässige Kopplung dieser Art geben und wie die
  Stelle dann aussieht (instabil bei jeder Stärke wie H74 Fall a, weil masselos keine Verstimmung da ist?).

## Hypothese H599

Die Stelle (Krein-Zusammenstoß, Deckel u² = 0) steht in einer der beiden Zeiten des Bestands und ihre Kopplung ist ein
Bestandsoperator.

## Teile und Kriterien

- **a (Z1, exakt):** Eigenwerte von A₀ = cG (c = 1), Krein-Signaturen (Vorzeichen von H_S auf den Eigenräumen). Für 2000 zufällige
  symmetrische V mit ‖V‖ < ½: Diagonalisierbarkeit und rein imaginäres Spektrum. Für Rang-1-V = −g·vvᵀ (v Einheitsvektor): kleinste
  Stärke g*, ab der ein Jordan-Block oder Instabilität auftritt (Bericht, Erwartung g* = kleinster Eigenwert von H_S auf v-Richtung,
  mindestens ½).
- **b (Z2, realifiziert):** Phasenraum der Impulse k und −k zusammen (ℂ¹⁶ ⊕ ℂ¹⁶ = ℝ⁶⁴), J = realifiziertes i, Hamiltonform E₁ ⊕ E₁(−k).
  b1: Krein-Signaturen bei Frequenz |k| (Erwartung 16 positiv, 16 negativ). b2: ℂ-lineare symmetrische Kopplungen (zufällig und aus den
  Bestandsoperatoren): nie Jordan, nie instabil. b3: ℂ-antilineare Kopplungen V = g·(M ∘ K) zwischen k und −k für M ∈ {J_B, X, J_L,
  C16, L8, R8, 1}: welche sind zulässig (V symmetrisch und mit J antivertauschend), und erzeugen sie Instabilität oder einen
  Jordan-Block? Bei welcher Stärke?
- **c (Bestand):** Welche Bestandsstelle legt die Zeit der Stelle fest? Durchsicht H74, H77, H559, H560, H562, H592, H594 (Bericht).
- **d (Verstimmung):** Gibt es in Z2 eine Verstimmung Δ (Masse aus dem Bestand, etwa der Kern-Anteil von G oder L8 als Massenterm),
  sodass die Stelle einen Deckel bei endlicher Kopplung hat statt sofortiger Instabilität? Bericht mit Schwelle.

## Urteilsregel

- **trägt:** b3 findet einen zulässigen Bestandsoperator, der den Zusammenstoß erzeugt, d liefert eine Verstimmung aus dem Bestand mit
  Deckel bei endlicher Stärke, und c findet eine Bestandsstelle, die die Stelle in Z2 rechnet.
- **trägt teilweise:** b1 und b3 erfüllt (Stelle steht in Z2 mit Bestandsoperator als Kopplung), aber c oder d nicht.
- **nur umbenannt:** Die Stelle steht nur in Z2 mit einer gesetzten, nicht aus dem Bestand stammenden antilinearen Kopplung.
- **widerlegt:** In keiner der beiden Zeiten ist ein Krein-Zusammenstoß bei Kopplung unterhalb der Energieskala möglich.

## Seed-Liste

Kein eigener Eintrag. Wird die Stelle in Z2 mit einem Bestandsoperator getragen, entfällt die Setzung H77 Lesart B nicht, sondern wird
als „negativer Zweig von D_θ in der Minkowski-Lesart“ gelesen (H597). Die Zahl kann nicht sinken, Ziel ist die Einordnung der Spannung
aus H598.

## Werkzeuge

- Python (numpy, 𝕊 wie k871): `k872_test_h599.py` → `k872_out.txt`.
- Wolfram (exakt, Kern der Teile a und b3): `k872b_gegenprobe.wl` → `k872b_out.txt`.
- Frame: Rechen-Frame der Feldgleichung (Z2) und der Bestandszeit (Z1). Krein-Signaturen sind invariant unter symplektischen
  Basiswechseln. Keine Abbildung zwischen Frames.
