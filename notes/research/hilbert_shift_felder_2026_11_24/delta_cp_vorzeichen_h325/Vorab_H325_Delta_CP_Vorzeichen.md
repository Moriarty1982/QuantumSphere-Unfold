# Vorab-Notiz H325 (k552): Legt das Modell fest, welches Vorzeichen von δ_CP zum Zweig unserer Materie gehört?

Stand 01.12.2026, vor der Rechnung. **Nicht blind im Ergebnis** (siehe unten). Anlass: Weggabel 2 aus H324; Autor 01.12.2026, 13:53 MEZ:
„dann prüfe das“. Bezug: OP4 (Vorzeichen von δ_CP; Registerzeile `Full-delta`: |δ_CP| = 101,5°, „sign not fixed by the model; with H125 about
258,5°“). Nummern H325 und k552 gegen `main` und die offenen Zweige geprüft (frei).

## Vorwissen geprüft
- **H125 (k252, r14.4; Stufe A bestätigt, Stufe B offen bis 2035):** Die Struktur legt ein **relatives** CP-Vorzeichen zwischen Leptonen und
  Quarks fest ([R_e7, R_e8] = −2R_e15 auf dem Leptonblock, +2R_e15 auf dem farbigen). Mit der Setzung S1 (CP entsteht in beiden Sektoren gleich
  aus der Familienstruktur) und dem gemessenen J_CKM > 0 folgt sin δ_PMNS < 0. **Damit ist die Frage im Bestand schon einmal beantwortet**,
  über einen Anker bei den Quarks. Das Register führt beide Kandidaten: 101,5° und „mit H125“ 258,5°.
- **H265, H268:** Das Vorzeichen von δ_CP wird von der Konjugation K getragen ((δ_e, s) ↦ (−δ_e, −s), gleiche Winkel) und von der Restwahl
  (s_b, π = (0 2)); π = id folgt aus N̂ und Knotenkopie (H265), s_b = +1 aus den Daten. „δ_e > 0“ ist Modellwahl (H245).
- **H266:** L(e₈) = R(e₈) auf dem Kern, L(e₈) = −R(e₈) auf den Richtungen. Die Daten verlangen „gleiche Hand“ unter Matrix-Konvention (i)
  bzw. die Händigkeitsregel unter (ii); das Modell enthält keinen Chiralitätsprojektor. **H295:** Bei ℂ-linearem Wörterbuch (dasselbe i für
  Brannen-Phase und Flavor-Algebra) ist σ = ℓ·sign(sin 6δ), gleich für I = L(e₈) und I = R(e₈). **H267:** G = −(3/2)L(e₈) auf dem Kern,
  +(1/2)L(e₈) auf den Richtungen. **H290:** G = −3i/2 im Kern, −i/2 auf ℂ⁷ (in einer Schreibweise).
- **H324 (k551):** Der Zeitumkehr-Spiegel C lässt alle Beträge fest und kehrt δ_CP um; das Vorzeichen des Stoßes ist das Vorzeichen von δ_CP.
  Offen blieb, welches Vorzeichen zu „unserer Materie“ gehört.
- **Drehsinn-Reihe (k245 bis k252, Notiz vom 24.11.):** Ein absoluter Drehsinn ist Konvention; messbar ist nur ein Drehsinn relativ zu einer
  zweiten orientierten Größe.
- Suche nach „positive Frequenz“, „Polarzerlegung“, „Vorzeichen von δ_CP“ zusammen mit dem Stoß: kein Vorbefund für den Weg unten.

## Frage, genauer
Der Spiegelzweig ist eine Symmetrie (H324). Bewohner beider Zweige messen deshalb dasselbe Vorzeichen, **wenn** sie δ_CP auf dieselbe Weise an
ihre Welt binden. Physikalisch ist das Vorzeichen von δ_CP nur relativ zu einer zweiten orientierten Größe. Zwei solche Anker:
- (Q) das Vorzeichen von J_CKM (H125; braucht S1);
- (Z) die Zeitrichtung des eigenen Zweigs: Die Phase eines Zustands positiver Energie läuft als e^(−iEt). Das legt fest, welche komplexe
  Einheit „i“ heißt; relativ dazu hat δ_CP ein Vorzeichen.
Geprüft wird der Weg (Z) mit den Objekten des Bestands, und ob er dasselbe Vorzeichen gibt wie (Q).

## Aufbau (k552 Python, k552b Wolfram exakt)
Objekte wie k550/k551: 𝕊, L(e₈), R(e₈), G = −½L(e₈) − R(e₈), C; Felder u(φ, n) = cos φ·n + sin φ·n e₈-Hälfte wie k512.
- **Teil A (Stoß in 𝕊).** C-feste („reelle“) Felder; Fluss S(θ) = exp(θG) aus dem reellen Feld: Kernwinkel und Richtungsphase als Funktion
  von θ; bei welchem θ liegen Im-Baum (Kern 45°, δ = π/12) und Re-Baum (Kern 90°, δ = π/6); sind die Zustände zu +θ und −θ C-Bilder; haben
  beide Sektoren dasselbe Vorzeichen von θ.
- **Teil B (welche Einheit ist i).** Polarzerlegung G = −I·H mit I orthogonal, H symmetrisch positiv (eindeutig, da G invertierbar): Ist
  I² = −1, welcher Operator ist I (unter ±L(e₈), ±R(e₈)), und welches Spektrum hat H auf Kern und Richtungen? Dann ist S(θ) = exp(−θ·I·H): für
  wachsendes θ laufen alle Phasen bezüglich I mit positiver Frequenz. Kontrolle: Bild unter C.
- **Teil C (Phase der Richtungen bezüglich I).** Für den Zustand nach +θ: δ_I mit exp(δ_I·I)·U_k(0) = U_k, für I aus Teil B und für −I.
- **Teil D (Wörterbuch zur Matrix).** Prüfgleichung aus H269/H293 (Ströme = Kommutatoren der Generationsfelder, [σY_e, σY_f] = λ c σ I Y_g,
  λ > 0), eigene Fassung: lösendes σ für den Zustand nach +θ = π/6 in Lage (N), für Flavor-i = I und = −I, über alle 1344 Fälle. Danach
  Modell k525 mit (δ_e, s) = (sign(δ_I)·|δ_e|, σ): J, sin δ_CP und δ_CP in Einheiten des jeweiligen Flavor-i; Umrechnung auf das i aus Teil B
  (Faktor +1 für I, −1 für −I). Beide Wörterbücher müssen dasselbe physikalische Vorzeichen geben.
- **Teil E (Vergleich, kein Kriterium).** Vorzeichen aus (Z) gegen H125 (sin δ < 0). Umgekehrt gelesen: (Z) zusammen mit Stufe A von H125 und
  S1 gäbe das Vorzeichen von J_CKM; Vergleich mit der Messung (J_CKM > 0).

## Entscheidungskriterien (fest)
- **K1 (eine Einheit):** I aus der Polarzerlegung erfüllt I² = −1 (Rest ≤ 10⁻¹²), ist einer der vier Operatoren ±L(e₈), ±R(e₈) auf ganz 𝕊,
  und H ist auf Kern **und** Richtungen positiv. Die Zustände zu +θ und −θ sind C-Bilder, und Im-Baum und Re-Baum liegen bei demselben
  Vorzeichen von θ. Scheitert das (zum Beispiel Kern und Richtungen laufen in keiner Einheit gleichsinnig), gibt es keinen Anker (Z).
- **K2 (ein Vorzeichen):** In allen 1344 Fällen der Lage (N) und für beide ℂ-linearen Wörterbücher (Flavor-i = I und = −I) hat sin δ_CP
  bezüglich I dasselbe Vorzeichen.
- **K3 (Bestand):** Die Glieder der Kette stehen im Bestand: (a) der Stoß ist der Fluss von G aus dem reellen Feld, und die Zeit des Zweigs
  läuft längs dieses Flusses; (b) positive Frequenz legt i fest; (c) ℂ-lineares Wörterbuch; (d) π = id, s_b = +1, Lage (N).
- **Urteil:** *trägt*, wenn K1, K2 und K3 erfüllt sind. *Trägt teilweise*, wenn K1 und K2 erfüllt sind und K3 nicht: Dann gibt der Weg (Z)
  ein Vorzeichen, aber mit benannten Setzungen; die Ergebnis-Notiz zählt sie. *Widerlegt*, wenn K1 oder K2 scheitert.
- Der Vergleich mit H125 (Teil E) ist **kein** Kriterium. Ein einzelnes Vorzeichen hat die Zufallsquote ½.

## Was nicht blind ist
Der Prüfer hat die Kette vor dieser Notiz auf Papier skizziert und erwartet: I = R(e₈), H = 3/2 (Kern) und ½ (Richtungen), δ_I < 0 für den
Zustand nach +θ, also **sin δ_CP < 0 (258,5°)**, in Übereinstimmung mit H125. H125 war dem Prüfer beim Schreiben bekannt. Der heutige
Datenstand (Bestwert der globalen Analysen bei normaler Ordnung mit sin δ < 0, nicht entscheidend; so in H125 vorab genannt) ist bekannt.
**Blind** sind: die Polarzerlegung als Rechnung, die Abzählung in Teil D, die Zahlen. **Erwartung: trägt teilweise** (K1 und K2 ja; K3 nein,
weil (a) eine Lesart des Autors aus H317/H324 ist und kein Stück des Bestands).

## Folge, vorab festgelegt
Das Register bleibt, wie es veröffentlicht ist (beide Kandidaten, Vorzeichen „not fixed by the model“). Keine neue Vorhersage und kein
Nachjustieren: Die Vorhersage von H125 (sin δ < 0, Frist 2035) steht seit dem 24.11.2026. Bei „trägt“ oder „trägt teilweise“ mit sin δ < 0
bekommt H125 einen zweiten, vom Quark-Anker unabhängigen Weg; ob das Register in der nächsten Version eine Begründungszeile dazu bekommt,
entscheidet der Autor. Gibt (Z) das andere Vorzeichen als H125, wird der Widerspruch benannt und nichts geändert. Keine Companion-Runde aus
diesem Test ohne Entscheidung des Autors.
