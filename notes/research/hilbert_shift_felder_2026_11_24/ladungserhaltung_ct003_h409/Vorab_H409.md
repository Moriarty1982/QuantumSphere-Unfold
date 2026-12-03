# H409 · Folgt die Ladungsachse e₈ (CT-003) aus der Zeitentwicklung (S6) und der Erhaltung der Ladung? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „CT-003 prüfen (Ladungserhaltung)“ (nach H408).
Hypothese, Kriterium und Urteil schreibt das starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **CT-003** (Gegenterm-Register, `notes/research/counterterms/register_ct003_2026_11_14.py`; r13.1): „Ladungsachse der farbneutralen Leptonen auf ℂ⊗𝕊: e₈ statt e₇ (Q|_𝕆 = Q₈ aufgegeben)“, Status placeholder, mit drei Guards:
  - GUARD-CT003-Q8-AUFGEGEBEN: Q_* stimmt auf 𝕆 nicht mit Q₈ überein.
  - GUARD-CT003-ZWEI-GENERATIONEN: Weg A trägt nur zwei Generationen; ψ ist kein Generationsschritt.
  - GUARD-CT003-EPSILON-C: ε wirkt auf den Leptonen als Ladungskonjugation; S₃ bricht zu ℤ₃.
  - Annahmen: „Ladung auf 𝕊 im Companion nicht definiert; Fortsetzung ist eine Wahl“; Rückwärtssuche ohne Q|_𝕆 = Q₈.
- **r13.1:** Rückwärtssuche mit [Q, ψ] = 0, [Q, su(3)_c] = 0, Q̄ = 1 − Q und Spektrum {0, ⅓, ⅔, 1} ergibt „bis auf zwei Vorzeichen“ Q_* = Q^L_{e₈}. r65.4 ergänzt den zweiten Typ Q^R_{e₈}; kein Kriterium trennt die Typen.
- **H391 / r77.2 (A):** Der Fluss von G enthält ψ: U_{2π/3} = exp((2π/3)G) = −ψ.
- **H407:** Von den Bestandsladungen vertauschen nur Q^L_{e₈} und Q^R_{e₈} mit G.
- **H408 (Erkundung):** Keine Ladung auf 𝕊 ist zugleich einer Kopie treu und vertauscht mit G (für jeden Operator, jede Kopie, beide Hände; Rest 2/√13).
- **S6 (Seed-Liste):** c ≠ 0, die Zeitentwicklung ist der Fluss von c·G.

## Vorab-Analyse (nicht blind)
- Aus [Q, G] = 0 folgt [Q, U_t] = 0 für alle t, also [Q, ψ] = 0 wegen ψ = −U_{2π/3}.
- Die Voraussetzung von r13.1 ([Q, ψ] = 0) folgt also aus der Erhaltung der Ladung unter dem Fluss von c·G. Die Bedingung [Q, G] = 0 ist stärker als [Q, ψ] = 0.
- Nach H408 schließt dieselbe Bedingung die Kopientreue aus. Das Aufgeben von Q|_𝕆 = Q₈ (erster Guard) wäre dann keine Wahl, sondern erzwungen.
- Offen und nicht analytisch klar ist, (a) ob die volle Rückwärtssuche mit [Q, G] = 0 (ohne Ansatz in der Familie Q^{L/R}_u) genau die Achse ±e₈ liefert oder eine größere Lösungsmenge, und (b) ob der Bestand die Erhaltung der Ladung unter der Zeit schon benutzt oder voraussetzt.

## Abgrenzung (vor der Rechnung festgelegt)
Wie bei H404 (Spektralbedingung) gilt: **Die Erhaltung der elektrischen Ladung unter der Zeitentwicklung des Modells ist ein physikalischer Grundsatz (U(1)-Eichinvarianz, Noether) und kein Eintrag.** Eine Wahl zählt nur dann als Eintrag, wenn ein Ergebnis an ihr hängt (H406). Konventionen wie die absolute Hand (H405) zählen nicht.

Wer die Ladungserhaltung als Modellsetzung zählt, bekommt höchstens „trägt teilweise“: CT-003 hieße dann um in „Ladung ist unter dem Fluss von c·G erhalten“.

## Hypothese
CT-003 ist kein eigener Gegenterm. Die Achse e₈ folgt aus S6 und der Ladungserhaltung. Dafür müssen vier Dinge gelten:
- (i) ψ liegt im Fluss von G (exakt), also folgt [Q, ψ] = 0 aus [Q, G] = 0.
- (ii) **Volle Rückwärtssuche:** Alle hermiteschen Q auf ℂ⊗𝕊 mit [Q, G] = 0, [Q, su(3)_c] = 0, Q̄ = 1 − Q und dem Bestandsspektrum 0 (2), ⅓ (6), ⅔ (6), 1 (2) bilden eine endliche Menge. Jedes ihrer Elemente hat die Achse ±e₈ (Typ L oder R, Vorzeichen).
- (iii) Die verbleibenden Wahlen (Typ L oder R, Vorzeichen der Achse, Zuordnung ⅔/⅓ zu 3/3̄) sind Konventionen oder unbenutzt (H405, H406).
- (iv) Die drei Guards von CT-003 werden damit geklärt oder bleiben als eigene Aussagen stehen, ohne an der Achsenwahl zu hängen.

## Vorwissen geprüft
- r13.1 (V4100:1652–1665), r14.4 (V4100:1845–1853), r65.1–r65.4 (V4100:8672–8735).
- CT-003 (`counterterms/register_ct003_2026_11_14.py`, `Bilanz_2026_11_14.md`, `Bilanz_2026_11_15.md`), `op3_sedenion_charge_2026_11_13.md` (Rückwärtssuche N1–N3).
- H391 (`*h391*/`, U_{2π/3} = −ψ), r77.2 (A) (V4100:10934–10942), H247.
- H404 (S6, Abgrenzung Spektralbedingung), H405, H406, H407 (`bruecke_ladung_zeit_h407/`), H408 (`ladung_kopie_uhr_h408/`).
- H140, H162 (Kopienladungen), H341 (CT-003-Verweis).

## Test
- **A (nicht blind, exakt):** U_{2π/3} = exp((2π/3)G) = −ψ bestätigen; daraus [Q, G] = 0 ⇒ [Q, ψ] = 0.
- **B (blind, Katalog):**
  - Wo setzt der Bestand die Erhaltung der Ladung unter der Zeit oder unter ψ voraus oder benutzt sie (r13.1, H140, H343, H345, D_θ-Kette, Anomalie-Auswahl)?
  - Wo hängt ein Ergebnis am Typ L oder R der Ladung auf 𝕊, am Vorzeichen der Achse oder an der Zuordnung ⅔/⅓?
  - Welche Aussagen hängen an CT-003 (S-N, S-2T, S-GEN, H102 u. a.), und an welchem Guard?
- **C (blind, rechnend):**
  - Volle Rückwärtssuche: der Kommutant von {G, su(3)_c} auf ℂ⊗𝕊 (Dimension, Blockstruktur); darin alle hermiteschen Q mit Q̄ = 1 − Q und dem Bestandsspektrum. Lösungsmenge bestimmen (endlich oder Familie; Anzahl; Achsen). Ebenso mit KGK statt G.
  - Zum Vergleich dieselbe Suche nur mit [Q, ψ] statt [Q, G] (r13.1/r65.4: erwartet ist eine größere Menge).
  - Für jede Lösung: Spektrum auf dem Kern, Typ (L/R), Achse; neutrales Qubit N = ker Q und ψ darauf (S-N, r13.1).
- **D:** Tabelle Bedingung × (Lösungsmenge | Achse | übrige Wahl | benutzt von).

## Kriterium
- **trägt:** (i) bis (iv) gelten.
  - CT-003 ist dann aus S6 und der Ladungserhaltung hergeleitet und verliert den Status placeholder.
  - Der Guard Q8-AUFGEGEBEN ist durch H408 erklärt.
  - Die Seed-Liste ist nicht betroffen, weil CT-003 dort kein Eintrag ist; sie bleibt bei 9. Das Gegenterm-Register verliert einen Platzhalter.
- **trägt teilweise:** Eines der folgenden tritt ein:
  - Die Lösungsmenge aus (ii) enthält mehr als die Achse ±e₈, und ein Ergebnis hängt an der zusätzlichen Wahl.
  - Eine der übrigen Wahlen aus (iii) wird von einem Ergebnis benutzt und ist keine Konvention.
  - Dann ist CT-003 auf diese Wahl verkleinert oder umbenannt.
- **widerlegt:** ψ liegt nicht im Fluss von G, oder die Rückwärtssuche mit [Q, G] = 0 hat keine Lösung mit dem Bestandsspektrum. Dann bleibt CT-003 wie bisher.

## Seed-Liste
Kein Seed-Eintrag betroffen (CT-003 ist ein Gegenterm, kein Eintrag der Liste). Erwartet: **gleich, 7 Zahlen, 2 Bits, 9 Setzungen.** Senken könnte der Test die Zahl der Platzhalter im Gegenterm-Register.

## Werkzeuge
- Katalog `k637_katalog.md`.
- Python `k637_test_h409.py` → `k637_out.txt`. Bausteine aus `../ladung_kopie_uhr_h408/k636_test_h408.py` und `../bruecke_ladung_zeit_h407/k635_test_h407.py`.
- Wolfram-Gegenprobe `k637b_gegenprobe.wl` → `k637b_out.txt`.
- Kein Qiskit.
