# Ergebnis H257 (k474): Warum Vorzeichen, Stärke und 2/3 der θ₁₂-Störung nicht schließen

**Datum:** 2026-11-29. **Vorab:** `Vorab_H257_Diagnose_Schliessen.md` (Commit cdda22b, vor der Rechnung). **Rechnung:** `k474_test_h257.py` → `k474_out.txt`;
**Gegenprobe:** `k474b_gegenprobe.wl` → `k474b_out.txt` (Wolfram, eigener Aufbau, exakt/symbolisch; über den Wolfram-Kernel des MCP-Evaluators, da
`wolframscript` im Container fehlt). **Nachtrag (nachträglich, Erkundung):** `k474c_nachtrag.py` → `k474c_out.txt`.

**Urteil nach Vorab: trägt teilweise.** D1 erfüllt; D2 gibt einen eindimensionalen Schur-Unterraum, aber auf der Geraden ±90° statt −30°/150°, und x ist
unter der Restsymmetrie **gerade**, nicht ungerade (Hypothese, Punkt 1, falsch); D3 nicht erfüllt (Exponent ½ statt 1). Gerade diese zwei Abweichungen
zeigen den Grund: **Die Massenmatrix N̂ enthält die Knotenkopie nur unter einer Wurzel.**
- Eingefrorene Vorhersagen (Register v5.6.0) sind nicht berührt. OP4 bleibt offen, φ bleibt Messzahl.

## Der Grund in drei Sätzen
1. **Spektrum-Blindheit (exakt):** G_anti liegt im Tangentialraum der unitären Bahn von C (Rang 6 mit und ohne e₁, e₂). Bei festen Massen ist jede
   Störung in G_anti eine reine Drehung, jede Wirkung aus Invarianten **eines** Sektors ist dort konstant (relativ ≤ 8·10⁻¹⁵). Deshalb wählt in H256 die
   Energie nach dem Nachfit nichts, und deshalb kam in H254 eine Lage nur über die Differenz Vakuum minus Baum zustande.
2. **Wurzel-Verhalten:** Am Baum ist b² = −o₀o₂ = cos(π/6 − x)·sin x = (√3/2)x + x²/2 (exakt), also b = s_b·√((√3/2)x) + …. Jede analytische Kopplung
   der beiden Massenmatrizen gibt nach Abzug des Baumwerts in e₁ einen Anteil ∝ x, in e₂ aber ∝ s_b·√x (i[A,B]: e₁ = 1,932·x, e₂ = 1,612·s_b·√x, exakt).
   Ihre Lage liegt daher bei x = φ zwischen ±76° und ±93°, nie bei −30°. Der Datenpunkt braucht e₂ : e₁ = −1 : √3, **beide** von der Ordnung x.
3. **Folge:** Linear in x steht die Knotenkopie nur auf der Ebene der Kopien-Amplituden (o₂ = −sin x). N̂ kennt nur das Produkt o₀o₂ und verliert,
   welche Kopie die Null trägt und mit welchem Vorzeichen. Genau diese verlorene Information mussten H254 (Gegenüber-Regel, Bit c₂), H255 (Knotenkopie F3,
   Orientierung O−) und H256 (Gegenumlauf, nur bei festem Vakuum) jedes Mal von außen setzen. Das Vorzeichenbit ist das Vorzeichen, das in
   b = ±√(b²) verloren geht; die Stärke (Faktor 2/3 bzw. √(2/3)) ist die Normierung des Wörterbuchs Kopie ↔ Kante.

## Befunde
**D1 (nicht blind, erfüllt):** 9 Punkte (a = −30°, 60°, 150°; κ = 0,02, 0,0646, 0,15): mit Massen-Nachfit max. relative Änderung von ‖·‖², Tr(·)³, det,
‖(·)²‖², log|det| = 7,6·10⁻¹⁵; ohne Nachfit mindestens 5,3·10⁻³. Wolfram: Tangentialraum der Bahn von C hat Rang 6, mit e₁, e₂ weiterhin 6.

**D2 (blind, nicht erfüllt):**
- Restsymmetrie am Baum: σ = (Orte 0 ↔ 2) ∘ K (komplexe Konjugation), einzige nichttriviale (bis auf globales Vorzeichen) unter 48 vorzeichenbehafteten
  Permutationen × {1, K}. Exakt (Wolfram): σ C(ρ, δ) = C(ρ, δ) für **alle** ρ, δ; σ N̂(δ, s_b) = N̂(δ, −s_b).
- σ ist also nicht x → −x, sondern der Tausch s_b → −s_b bei festem x (eine CP-Konjugation des neutralen Sektors). Die Quellen dA/dx und der c-Teil von N̂
  sind σ-gerade, nur der b-Teil (∝ s_b√x) ist σ-ungerade.
- Auf G_anti wirkt σ als Spiegelung: e₁ → −e₁, e₂ → e₂, U → U. F3 bei −30° geht nach −150° (exakt −5π/6).
- Schur-Unterraum zum Charakter der x-Quellen (+1): eindimensional, Gerade **±90°** (e₂). Stärke innerhalb Σ frei (Rest 2·10⁻¹⁷).
- Korrektur am Skript während der Rechnung (offen benannt): Im ersten Lauf war Σ trivial, weil `Nhat` am Baum b = √(Rundungsrest) ≈ 1·10⁻⁸ statt exakt 0
  liefert; außerdem existiert dB/dx am Baum nicht (b ∝ √x). B₀ wurde auf das exakte b = 0 gesetzt und dB/dx in c-Teil (∝ x) und b-Teil getrennt.
  Toleranz und Kriterien blieben unverändert. Erster Lauf: Stabilisator 2 Elemente (nur ±1), Schur-Dimension 2, Rang 4/4, Urteil damals „widerlegt“.

**D3 (blind, nicht erfüllt):**
- Rang der Gradienten der gemeinsamen Invarianten (I₁…I₆) in den 6 Orientierungsrichtungen: **4** am Datenpunkt (Singulärwerte 38,7 / 5,2 / 1,8 / 0,92 /
  10⁻¹⁰), auch nur mit I₁…I₄. Eine am Datenpunkt stationäre Kombination braucht 5 Invarianten, also 4 abgestimmte Verhältnisse: so viele Kopplungen
  wie Mischungsparameter.
- Am Baum (Rang ebenfalls 4) verschwindet der Gradient der reellen Invarianten in den 3 σ-ungeraden Richtungen (2,5·10⁻¹⁰), in den geraden nicht (31,6).
  Symmetrische Punkte sind von selbst stationär in den brechenden Richtungen.
- Der σ-ungerade Gradient wächst mit Exponent **0,498** (x gegen x/2), nicht 1: das Wurzel-Verhalten von b. (Lesart des Kriteriums: „Norm der Gradienten“
  als Norm des σ-ungeraden Anteils, wie im selben Satz der Vorab-Notiz; die volle Norm ist schon am Baum endlich.)

**Nachtrag k474c (nachträglich, Erkundung):** i[A,B], i[A,B²], i[A²,B], i[A,BAB], {A, i[A,B]}: Wert am Baum rein e₁ (−0,95 … −2,45, also Ordnung 1),
Änderung in e₁ mit Exponent 0,86–1,05, in e₂ mit 0,46–0,51 und Vorzeichen s_b. Lagen bei x = φ: ±76,1°, ±92,3°, ±84,7°, ±92,5°. F3 (Kopien-Ebene) dagegen
e₁ = +0,0560, e₂ = −0,0323, beide linear in x (Verhältnis −1/√3).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zweifach):** Spektrum-Blindheit (G_anti in der Bahn von C); σ = (0↔2)∘K hält C für alle ρ, δ fest und tauscht s_b; σ spiegelt G_anti
  an der e₂-Achse; b² = cos(π/6 − x) sin x; Skalierung e₁ ∝ x, e₂ ∝ s_b√x für i[A,B] (Wolfram-Reihe).
- **Widerlegt (Vorab-Hypothese, Punkt 1):** x ist unter der Restsymmetrie nicht ungerade; die Lage −30° ist keine Schur-Folge. Punkt 2 nur in
  abgewandelter Form: ein freier Koeffizient je σ-Kanal, also zwei (e₁ und e₂), nicht einer.
- **Bestätigt:** Punkt 4 (symmetrische Punkte stationär, Datenpunkt braucht 4 abgestimmte Verhältnisse).
- **Nachträglich:** die Diagnose „Wurzel“ als Grund (aus den Abweichungen in D2/D3 gelesen, mit k474c und der Wolfram-Reihe gestützt).
- **Unmittelbare Folge, nicht eigens gerechnet:** Da σ eine Basistransformation mit komplexer Konjugation ist, haben (C + P, N̂(s_b)) und
  (C + σP, N̂(−s_b)) dieselben Winkel und entgegengesetztes δ_CP. s_b wählt also das Vorzeichen von sin δ_CP; das ist ein anderes Bit als das der Störung.

## Einordnung (Bilanz-Fortschreibung zu H255/H256)
| Runde | was gesetzt werden musste | was H257 dazu sagt |
|---|---|---|
| H254 | Gegenüber-Regel, Bit c₂, Faktor 2/3 | Wörterbuch Kopie ↔ Kante ersetzt die in N̂ verlorene Kopien-Information |
| H255 | Knotenkopie F3, Orientierung O− | F3 ist genau der lineare Anteil, den N̂ nur als √ kennt |
| H256 | Gegenumlauf (nur bei festem Vakuum) | jede Ein-Sektor-Wirkung ist nach dem Nachfit blind (D1) |
- Das Ziel −30° ist teilweise gesetzt (Punktlage nicht messbar, H255); offen aber eindeutig ist: Die Störung braucht e₂ von der Ordnung x.
- Die Frage entsteht nicht nur in einer gewählten Zerlegung: Die Wurzel steckt in N̂ selbst (Setzung H173: N̂ reell mit b² = −o₀o₂).

## Weggabel für den Autor
1. **Strang ruhen lassen** und als Befund festhalten: In der Ein-Feld-Form mit N̂ als Massenmatrix kann keine Wirkung Vorzeichen und Stärke festlegen;
   F3 als eine Setzung führen (empfohlen, wie nach H255).
2. **Fehlender Freiheitsgrad ernst nehmen:** die Kopien-Amplituden o_k (bzw. ihre Phasen) als eigene dynamische Größe mit eigener Wirkung, sodass o₂ linear
   statt als √ in die Kopplung eingeht. Das ist eine neue Modellstufe (offene Herleitung, Fable empfohlen, sobald wieder frei).
3. Nur das Vorzeichen von sin δ_CP über s_b verfolgen (Nebenbefund, Datenvorzeichen ist durch T2K/NOvA schwach bestimmt).

## Werkzeuge
Python (numpy/scipy, Maschinerie k471/k466/k370) für Symmetriesuche, Nachfit, Gradienten und Skalierung; Wolfram exakt für σ, b², Bahn-Tangentialraum und
die Reihe in √x. Qiskit und HDL-Vergleich nicht einschlägig.

Vergeben: H257, k474. Nächste frei: H258, k475.
