# Vorab-Notiz H300 (k517): Die zwei Bilder der Generationen zusammenführen (H293 und H247)

Datum: 30.11.2026. Auftrag des Autors: „weiter“ (Weggabel 2 aus H299). Festgeschrieben vor der Rechnung.

## Bilanz vorab (Regel nach zwei „trägt teilweise“ in Folge)
Die ausführliche Tabelle H293–H299 steht in `paritaet_massen_h299/Ergebnis_H299_Paritaet_Massen.md`. Kurz:
- Gesetzt und nie hergeleitet: die Lage der Generationen (gleichwertig SÂ). H298 hat sie umbenannt (Paritäten), H299 hat die Umbenennung
  zurückgenommen.
- Das Ziel s = +1 ist eine Datenforderung (H268), keine Setzung.
- Die Frage entsteht in einer gewählten Zerlegung: H293 gibt jeder Generation eine eigene Richtung, H247 liest die Massen an einem Feld
  auf einer Richtung. Beide Bilder wurden nebeneinander benutzt. **Diese Runde prüft genau diese Zerlegung** und sucht keinen weiteren
  Namen für die Lage. Wenn die Zusammenführung die Lage nicht auswählt, ist die Empfehlung, den Strang anzuhalten.

## Frage
Sind die drei Felder auf drei Richtungen (H293) und das eine Feld mit drei Kopien-Phasen (H247) dasselbe Objekt, und wählt die
Zusammenführung eine Lage aus?

## Vorwissen geprüft
- H237/H241 (`sedenion_bereiche_h237`, `xor_kopien_h241`): drei Kopien, ℤ₃-Gesetz. H290 (`komplexe_sprache_h290`): Sprache ℂ ⊕ ℂ⁷,
  Kopien = reelle Formen bei kπ/3, G = −i/2 auf ℂ⁷ und −3i/2 im Kern. H291: diagonale Automorphismen ℤ₃ × (ℤ₂)³.
- H247: Überlapp cos(δ + 2πk/3), Kern cos 3δ. H222: Wurzelmatrix. Modell: Zirkulant C(ρ, d) = 1 + ρ/√2·(e^{id}T + e^{−id}T²) in der
  Ortsbasis (`mischung_h174/k370`), Elektron auf dem T-Eigenwert 1 bei d = δ* + 2π/3 (H173/H174), Kantenströme j_ab und Umlauf
  j₀₁ + j₁₂ + j₀₂ in derselben Ortsbasis (k471).
- H264 (`woerterbuch_g2_h264`): auf einer Richtung hat der Kommutator nur einen Kernteil. H293/H295/H298/H299 wie dort.
- H299 T6: „Re-Felder = Im-Ströme“ gibt x_ν = 2φ und ist widerlegt; wird hier nicht noch einmal getestet.

## Schon auf dem Papier (nicht blind)
- (Z1) ψ: Multiplikation von ℂ⁷ mit ω = e^{2πi/3} bei festem Kern ist ein Automorphismus von 𝕊 (aus der Produktformel H290).
  g: ein Oktonion-Automorphismus der Ordnung 3 mit g n_k = n_{k+1}. Dann ist τ = ψ∘g ein Automorphismus der Ordnung 3 und
  U_k = τ^k U₀. Erwartung: Die drei Felder aus H293 sind die Bahn **eines** Feldes; das Bild aus H247 ist dieselbe Bahn mit g = 1.
- (Z2) Auf dem Spann der drei Richtungen ist g die Verschiebung T der Ortsbasis. Der Zirkulant des Modells ist dann
  C(1, d) = 1 + (1/√2)(e^{Id} g + e^{−Id} g⁻¹) mit I = 2G auf den Richtungen. Er vertauscht mit allen Paritäten.
  Erwartung: Als Spektrum dieses Operators gelesen brauchen die Massen kein Vorzeichen von außen (H299 hatte drei gezählt).
- (Z3) In (N) ist g eindeutig (das Tripel erzeugt 𝕆). In (G) gibt es eine Familie.
- (Z4) Mit Ladung −2 für die Ströme gäbe derselbe Operator auf der Strom-Geraden die Phase 2d, also wieder x_ν = 2φ (widerlegt, H299).

## Tests
- **T1 (nicht blind, exakt):** ψ, g, τ als Automorphismen; U_k = τ^k U₀ in (N) und (G); Anzahl und Eigenwerte der g in beiden Lagen.
- **T2 (nicht blind in der Form, blind in den Zahlen):** Operator C(1, d) aus g und I gegen den Zirkulanten des Modells bei
  d = δ* + 2π/3; Eigenvektoren (welche Richtung trägt das Elektron); Verhalten unter den acht Vorzeichenmustern.
- **T3 (blind):** Erzeugt der Umlauf-Strom die Verschiebung? J = Y₀₁ + Y₁₂ + Y₂₀. Geprüft werden exp(t·L(J)), exp(t·R(J)) und
  exp(t·ad J) auf den Feldern, für t in (0, 4π]: kleinster Abstand zu „U_k ↦ U_{k+1}“ (mit und ohne Phase) in (N) und (G).
- **T4 (blind):** Spektrum von C(1, d) auf ganz ℂ⁷ in (N) und für die Klassen von g in (G): Vielfachheiten, zusätzliche Zustände neben
  dem Generations-Tripel (zweites Tripel auf der Strom-Geraden, vierte Richtung).
- **T5 (blind):** Wählt die Zusammenführung eine Lage? Geprüft wird je Lage: (a) Ist die Bahn-Konfiguration U_k = τ^k U₀ mit der
  Prüfgleichung (H293) verträglich und mit welchem σ; (b) ist J unter τ fest; (c) trifft T3 nur in einer Lage zu.
- **T6 (Kandidat „Im ohne Gerade, Re auf der Geraden“):** Die Ströme der Im-Felder in (N) als Felder eines zweiten Tripels gelesen:
  Lage dieses Tripels, σ aus der Prüfgleichung, Kommutatoren der Ströme (schließt die Strom-Gerade?).

## Entscheidungskriterium
- **trägt:** T1 und T2 gelten (ein Objekt, Massen als Spektrum ohne Vorzeichen von außen) **und** T5 wählt die Lage (N) aus, ohne dass
  die Lage oder ein gleichwertiger Satz hineingesteckt wird.
- **trägt teilweise:** T1 und T2 gelten, aber T5 unterscheidet die Lagen nicht (oder nur über σ, was H293 schon ist).
- **widerlegt:** τ existiert nicht in beiden Lagen oder der Operator aus g und I hat nicht das Spektrum des Zirkulanten; dann sind die
  zwei Bilder nicht dasselbe Objekt.
- T3 für sich: trifft zu, wenn der Rest bei einem t unter 10⁻⁹ liegt.

## Werkzeuge
Python (numpy, scipy) `k517_test_h300.py`; Wolfram Language für die exakten Aussagen (Automorphismen, Bahn, Operator, Eigenwerte)
`k517b_gegenprobe.wl`. Qiskit nicht geeignet (nicht assoziative Algebra, keine Schaltung). Kein RUN_TAPE-Ablauf, kein HDL-Vergleich.
