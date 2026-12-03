# H411 · Folgt „geladenes Lepton im Kern“ (Rest von CT-003) aus der Massenwand oder der Koide-Lage? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H411.md` (a85a9a7) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k639_katalog.md`.
- Rechnung: `k639_test_h411.py` → `k639_out.txt`.
- Wolfram-Gegenprobe: `k639b_gegenprobe.wl` → `k639b_out.txt`. Exakt für A, K1 (Ladungen, Jackiw–Rebbi-Ladungen) und K3(b), beide sign(c). Rückgabewert Null; Warnungen `Symbol::undefined2` und `General::messages` ohne Folgen.

Python und Wolfram stimmen in allen verglichenen Größen überein. K2 und K3(a) rechnet nur Python. Qiskit kam nicht zum Einsatz.

## Urteil: widerlegt

Kein Kandidat wählt „geladenes Lepton im Kern“ aus einem hergeleiteten Ergebnis. Der einzige Kandidat, der diese Wahl trifft, ist die Massen-Lesart von |G| unter den Leptonen allein. Sie scheitert, sobald die Quarks mitzählen, und zwar für beide Wahlen. CT-003 bleibt wie nach H410: „Das geladene Lepton liegt im Kern“, gestützt nur durch die Lesart in H247.

**Was die Rechnung zeigt:**
- **A (nicht blind, exakt):**
  - Auf E₊ hat der Kernzustand die Ruhe-Rate |G| = 3/2, alle sieben übrigen Zustände ½. Es gilt G = −sign(c)·|G|·I.
  - Der Tausch S der zwei neutralen Linien bildet Q^L_{+e₈} auf Q^L_{−e₈} ab (exakt), vertauscht aber nicht mit G (‖[S, G]‖ = √2). Das Bit ist gegenüber G physikalisch, wie in H410.
- **K1, Massenwand (blind):**
  - Der Antikink bindet auf E₊ nur die Kernlinie, der Kink die sieben übrigen Zustände. Die Wand sieht nur |G|.
  - Jackiw–Rebbi-Ladungen ±½·Σq: Bei „e⁺ im Kern“ sind es ½ (Antikink) und 3/2 (Kink), bei „ν im Kern“ 0 und 2. Das Wandpaar trägt in beiden Wahlen Σq = 4 (Spur von Q auf E₊).
  - Ganzzahlige Wandladungen gibt es nur bei „ν im Kern“. Der Katalog findet aber keine Bestandsbedingung, die Ganzzahligkeit oder Neutralität einer Wand verlangt. Halbzahlige Solitonladungen sind gerade der Inhalt von Jackiw–Rebbi und kein Widerspruch. Gemessen an der Ladung relativ zur Mitte (q − ½) sind beide Wahlen gleich (±¼).
  - K1 wählt also nicht. Die arithmetische Auffälligkeit zeigt zur Gegenwahl der H247-Lesart; sie ist nachträglich und ohne Grundlage.
- **K2, Ruhe-Rate als Masse (blind):**
  - Leptonen allein: „e⁺ im Kern“ gibt in allen drei Generationen die richtige Ordnung (e schwerer als ν), „ν im Kern“ in keiner.
  - Mit Quarks: In keiner Generation und in keiner Wahl ist der Kernzustand der schwerste. Am schwersten ist d (Generation 1), c bzw. t (Generationen 2 und 3).
  - Das Verhältnis 3 : 1 der Raten liegt zudem 10⁹ bis 10¹⁰ unter den gemessenen e/ν-Verhältnissen.
  - |G| ist im Bestand eine Abklingrate bzw. Frequenz (H375), nie eine Ruhemasse eines Ein-Teilchen-Zustands. Als Massen-Lesart widerspricht es den Daten für beide Wahlen.
- **K3, Koide- und Sektorablesung (blind):**
  - (a) Das H247-Feld F (Kern bei 45° plus Kopienrichtungen) ist auf E₊ in keiner von 18 Stichproben je Wahl ein reiner Ladungszustand. Die Gewichte hängen nicht von δ ab; der Kernanteil liegt jeweils bei der Ladung, die die Wahl dem Kern gibt.
  - (b) 1 und e₈ liegen auf E₊ in derselben Kernlinie, e₇ und e₁₅ in derselben Richtungslinie. Real- und Imaginärteil bezüglich I liegen stets im selben q-Eigenraum. Die Lesart „neutral = Realteil, geladen = Imaginärteil“ (H99, H168–H170) betrifft Massenwurzeln und quadratische Formen, keine Ladungszustände auf E₊.
  - K3 wählt nicht.

**Katalog (blind):** Im Bestand steht keine Ladungsbedingung an Wandzustände (H375, H376, v5-r07 nennen keine Ladung). Die einzigen Ladungsbedingungen sind die Anomaliebedingungen der ganzen Generation (v5-r01.1, r43) und die Neutralität des Qubits N (r13); beide sind für beide Wahlen gleich erfüllt. Eine Massenordnung „geladen schwerer als neutral“ wird nirgends als Eingabe benutzt. Die Kopplung Sektor ↔ Re/Im ist Lesart unter H99.

Nach dem Vorab-Kriterium ist das „widerlegt“: Kein Kandidat wählt aus einem hergeleiteten Ergebnis, und der einzige wählende Kandidat (K2 unter Leptonen) widerspricht den Daten, sobald die Quarks mitzählen.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Die G-Wand bindet Kernlinie und übrige Zustände unabhängig von der Wahl; Wandpaar Σq = 4 in beiden Wahlen.
  - Re-/Im-Teil bezüglich I trennen keine Ladung auf E₊.
  - Das H247-Feld ist in keiner Wahl ein Ladungszustand.
- **Gesetzt (bleibt, CT-003 unverändert seit H410):** „Das geladene Lepton (e⁺, q = 1) liegt im Kern span{1, e₈} (|G| = 3/2).“
- **Nachträglich:**
  - Ganzzahlige Jackiw–Rebbi-Ladungen je Wand nur bei „ν im Kern“. Ohne Bestandsbedingung, keine Auswahl.
  - Die Massen-Lesart von |G| scheitert mit Quarks für beide Wahlen.

## Berichtigung
- **H410, Abschnitt „Nachträglich“:** Dort steht, „e⁺ im Kern“ passe qualitativ zu „geladene Leptonen schwer, Neutrinos leicht“. Das gilt nur unter den Leptonen. Mit den Quarks läge der Kernzustand als schwerster Zustand der Generation über u und d̄; das widerspricht den Daten in jeder Generation. Die Bemerkung ist keine Stütze für die Wahl.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.** CT-003 ist ein Gegenterm, kein Seed-Eintrag, und bleibt wie nach H410.

## Grenzen
- Wand nur mit Querimpuls null und Profil tanh (wie H375). Andere Wandbilder (Wandpaar mit Abstand, H376) nur über Σq.
- Massen in K2: PDG-Mittelwerte, Neutrinos nach H227. Nur Ordnungen verglichen, keine Laufmassen.
- K3(a) mit Stichproben (6 Werte δ, 3 Richtungen p).
- Katalog gezielt, nicht vollständig (siehe `k639_katalog.md`, Abschnitt „Nicht gelesen“).

## Bilanz der Setzungen (H409–H411, CT-003)
- **H408:** Kopientreue Ladung mit G unverträglich (Erkundung).
- **H409 (trägt teilweise):** Achse e₈ aus der Ladungserhaltung hergeleitet; übrig Typ L/R und ein Vorzeichenbit.
- **H410 (trägt teilweise):** Typ L aus S6 hergeleitet; das Bit wird physikalisch: Welche Teilchenart liegt im Kern?
- **H411 (widerlegt):** Weder Massenwand noch Koide-/Sektorablesung noch die Ruhe-Rate wählen.
- **Wohin die offene Wahl gewandert ist:** von „Achse e₈ statt e₇“ über „Vorzeichen der Achse gegen die Uhr“ zu „geladenes Lepton im Kern“. Jeder Schritt hat einen Teil hergeleitet; die letzte Wahl ist ein einzelnes Bit mit physikalischem Inhalt.
- **Ist das Ziel selbst gesetzt?** Nein. „Geladenes Lepton im Kern“ ist nicht gemessen, sondern eine Zuordnung, die nur die Lesart in H247 vorschlägt.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Teilweise. Sie entsteht, weil E₊ in Kern (|G| = 3/2) und sieben Zustände (½) zerfällt; diese Zerlegung kommt aus G und ist nicht gewählt. Gewählt ist nur, welche Teilchenart man dem einen Kernzustand zuordnet.
- **Empfehlung:** Strang CT-003 anhalten. Der Gegenterm ist von einer Achsenwahl auf ein physikalisches Bit verkleinert; der Bestand hat keinen weiteren Kandidaten.

## Weggabel (für den Autor)
(a) **Anhalten und Runde v5-r13 bauen (Empfehlung):** H407 bis H411, die Berichtigungen (H406-Vorzeichen, Typ L aus S6, H410-Nachbemerkung zur Massenordnung), CT-003 im Register neu gefasst, Bilanz H409–H411.
(b) Nächster Seed-Eintrag nach dem Muster von H404 bis H406.
