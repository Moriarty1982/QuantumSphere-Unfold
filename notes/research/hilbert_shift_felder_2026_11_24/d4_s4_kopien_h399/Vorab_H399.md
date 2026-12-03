# H399 · Gibt es im Bestand eine Operation auf den 9 HS(5)-Kopien, die die Kopienpaare über Kreuz mischt (D4 → S₄)? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „D4 → S4 aus HS(5)-Kopien“ (nach H398). Hypothese, Kriterium und Urteil schreibt das
starke Modell. Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **H396/H397:** W ist der Austauschteil des Summenfelds von vier gleich gekoppelten Moden, g(J₄ − 1).
- **Kopien:** Die vier Kopien einer H142-Lepton-Auswahl teilen sich durch die Restlinie c 2 + 2. Ihre Gram hat nur die Symmetrie D4 (Ordnung 8), nicht S₄.
- **Gesetzt bleiben:** D4 → S₄, der Abzug des Eigenanteils und Z2. Dazu kommt „Ψ_⊥ = Kern“; H398 hat gezeigt, dass das H147-Dublett im Kern von Φ liegt.
- **Bestand (k321/k325):** Es gibt genau 9 oktonionische Kopien v = a ⊗ b mit a, b ∈ {f₀, f₁₂₀, f₂₄₀} ⊂ ℝ². Ihre Orientierung wird durch die Automorphismen
  transportiert. Die Gram der Kopien ist v_k · v_l = (a·a′)(b·b′) mit den Werten 1, −½ (gleiches a oder gleiches b) und ¼ (beides verschieden).

## Vorab-Analyse (nicht blind, offen gesagt)
1. **Isometrien:** Jede Operation, die die Kopien als Isometrie permutiert, erhält ihre Gram. Auf einer Lepton-Auswahl ist das höchstens D4. Ein Kreuztausch
   der Paare ist damit als Isometrie ausgeschlossen (Beträge ½ gegen ¼).
2. **Keine gleich gekoppelte Vierergruppe:** Vier Kopien mit lauter gleichen Kopplungen bräuchten vier verschiedene a-Werte. Es gibt nur drei. Höchstens drei
   Kopien sind gleich gekoppelt (Transversale mit ¼ oder Gerade mit −½).
3. **Gruppe der 9 Kopien:** Die nächstliegende Bestandsgruppe ist S₃ ≀ ℤ₂ = (S₃ × S₃) ⋊ ℤ₂ (Ordnung 72). Sie enthält S₄ nicht: Ihr Normalteiler ℤ₃ × ℤ₃
   müsste S₄ trivial schneiden, und S₄ passt nicht in den Quotienten der Ordnung 8.

Die Teile A und B unten prüfen diese Analyse nur nach. Offen sind die nicht isometrischen Turmoperatoren (HS(5) ist ab den Sedenionen keine
Kompositionsalgebra, L_x ist nicht normtreu) und die Frage, ob S₄ auf einem abgeleiteten Raum statt auf den Kopien selbst entsteht (Teil C).

## Hypothese
Der Bestand enthält eine Operation, die zwei Kopien verschiedener c-Paare vertauscht oder mischt und dabei die Kopplung der vier Kopien S₄-gleich macht.
Kandidaten sind:
- die Symmetrien der 9 Kopien,
- Turmoperatoren, die die Kopienräume permutieren,
- die Mittelung über eine Bestandsgruppe,
- vier natürliche Moden im Bildraum der 9 Kopien.

Dann wäre W = a(J₄ − 1) + b·1 auf vier Moden aus dem Bestand, und D4 → S₄ fiele als Setzung weg.

## Vorwissen geprüft
- H138–H148 (`../generationszahl_h138/`, k321–k331), besonders H142 (9 Lepton-Auswahlen, Relation v₁ − v₂ + v₃ − v₄ = 0) und H143 (fünf Kopien).
- H142 nennt als offene Frage, ob die 9 Lepton-Auswahlen unter S₃ × S₃ eine Bahn bilden.
- H394–H398 (W-Vierheit, D4, Einbettung).
- H398 (Operatorbibliothek mit 3673 Turmoperatoren L, R, C₃₂, LL, LR, RR; Φ: V → HS(5)).
- r62.5–r62.9 (`v4100-post-release-layers.tex`).

## Test
- **A (nicht blind) · Gruppe der 9 Kopien:**
  - Alle vorzeichenbehafteten Permutationen der 9 Kopien bestimmen, die die 9 × 9-Gram erhalten (Ordnung, Struktur).
  - Je Element prüfen, ob es durch eine Turmabbildung realisiert ist, also durch einen orthogonalen 32 × 32-Operator aus Automorphismen, C₃₂ oder dem
    Tausch a ↔ b, der die Kopienräume B_k aufeinander abbildet.
  - Bahnen der 9 Lepton-Auswahlen unter dieser Gruppe.
  - Je Auswahl der Stabilisator und die induzierte Gruppe auf den vier Kopien: Enthält sie einen Kreuztausch?
  - Enthält die Gruppe S₄ als Untergruppe?
- **B (nicht blind) · Gleich gekoppelte Vierergruppen:** Über alle 126 Viererauswahlen die Kopplungsmuster der Gram (mit und ohne Vorzeichen); gibt es eine
  S₄-gleiche Auswahl?
- **C (blind) · Nicht isometrische Operatoren und abgeleitete Räume:**
  - **(i)** Welche Operatoren der H398-Bibliothek bilden die Menge der vier Kopienräume einer Lepton-Auswahl auf sich ab (Hauptwinkel 0, bis auf Vorzeichen),
    und welche Permutation induzieren sie? Gibt es einen Kreuztausch, auch ohne Normtreue? Wie sieht die Gram danach aus?
  - **(ii)** Bildraum der 9 Kopien (Rang der Gram, Zerlegung unter der Gruppe aus A): Gibt es dort vier natürliche Moden, etwa Bahnen oder Eigenbasen, mit
    S₄-gleicher Kopplung, und hängen sie mit einer Lepton-Auswahl zusammen?
  - **(iii)** Summe der Lepton-Grams über die Bahn aus A, in einer gemeinsamen Indizierung, falls die Bahn eine gibt: Wird der D4-Rest dabei null?
- **D:** Tabelle Kandidat × (im Bestand? | Kreuztausch? | S₄-gleiche Kopplung? | W-Form a(J₄ − 1) + b·1?).

## Kriterium
- **trägt:** Eine Operation aus dem Bestand (A oder C(i)) induziert auf einer Lepton-Auswahl einen Kreuztausch. Oder eine Bestandskonstruktion (C(ii)/(iii))
  gibt ohne freie Gewichte eine exakt S₄-gleiche Kopplung von vier Moden mit a ≠ 0, die mit den Lepton-Kopien zusammenhängt. Dann fällt D4 → S₄ als Setzung weg.
- **trägt teilweise:** S₄ entsteht nur auf einem abgeleiteten Raum ohne Bezug zur Lepton-Auswahl, nur mit einem frei gewählten Gewicht oder nur bis auf einen
  Rest, der sich mit einer benannten Zusatzwahl beseitigen lässt.
- **widerlegt:** Kein Kreuztausch in A und C(i), keine S₄-gleiche Kopplung in B und C(ii)/(iii). Die Mittelung gibt die D4-Gram zurück.

Erwartung des starken Modells: A und B werden widerlegt (siehe Vorab-Analyse). Das Urteil hängt an C.

## Seed-Liste
Senken könnte der Test keinen gezählten Eintrag; die W-Setzungen stehen außerhalb der Zählung. Die Zahl bleibt in jedem Fall gleich.

## Werkzeuge
- Python `k627_test_h399.py` → `k627_out.txt`. Die Kopien kommen aus `../generationszahl_h138/k325_vier_kopien.py` und `k326`, wie in k625/k626; die
  Operatorbibliothek wie in k626.
- Wolfram-Gegenprobe `k627b_gegenprobe.wl` → `k627b_out.txt` mit exakter 9 × 9-Gram, Gruppe und Bahnen, Kreuztausch-Test für eine Auswahl.
- Kein Qiskit.
