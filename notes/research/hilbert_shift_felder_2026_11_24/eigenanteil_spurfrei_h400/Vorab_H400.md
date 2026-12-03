# H400 · Zieht eine Regel des Bestands den Eigenanteil der Vier-Moden-Kopplung ab (b = −a)? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „Abzug des Eigenanteils“ (nach H399). Hypothese, Kriterium und Urteil schreibt das
starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **W-Punkt:** Ω = g(J₄ − 1) auf vier Moden, Spektrum {3g, −g, −g, −g} (H394–H396). Gesetzt sind D4 → S₄ (H399 widerlegt eine Bestandsoperation), der
  Abzug des Eigenanteils, Z2 und Ψ_⊥ = Kern.
- **Bestand ohne Abzug:**
  - H147 gibt den Skalaraustausch λJ₄ mit Diagonale +λ (H396 B2: B2 − B1 = g·1).
  - Die Lepton-Gram der Kopien ist G = ½ J₄ + ½ V (H399, nachträglich), also a = ½, b = ½.
  - H344(b): Bei der Spurkopplung bleibt α² stehen.
- **H381:** Die Koframe legt die Diagonalenergie der dritten Sonde nicht fest.
- **Erkundung W-Vermittler (`../kern_hc_halb_h380/Erkundung_W_Vermittler.md`):** Diagonalen sind „relativ zur gemeinsamen Energie der sichtbaren Sonden“
  gemessen. Das Ziel ist der signierte Quotient (3g, −g).

## Vorab-Analyse (nicht blind)
1. **Spur:** Für jedes N ist der spurfreie Teil von aJ_N genau a(J_N − 1), denn tr J_N = N. „Eigenanteil abgezogen“ ist also gleichwertig mit „Kopplung
   spurfrei“. Der W-Punkt ist spurfrei: 3 − 1 − 1 − 1 = 0.
2. **Nullpunkt:** Eine Verschiebung um s·1 ändert die Eigenvektoren nicht, wohl aber den signierten Quotienten 3 : −1. Der Abzug ist damit genau die Frage,
   wo der Nullpunkt der Energie liegt. Er ist nur deshalb keine reine Konvention, weil W einen Quotienten von Eigenwerten verlangt.
3. **Spektrum statt Basis:** Jeder Operator mit dem Spektrum {3, −1, −1, −1} ist in einer passenden Basis g(J₄ − 1). Gleich gekoppelt (S₄) heißt dann nur,
   dass der 3-Eigenvektor in der Modenbasis der Gleichvektor ist.

## Hypothese
Die Spurfreiheit, und damit der Abzug des Eigenanteils, kommt im Bestand daher, dass die Kopplung ein **Erzeuger** ist, wie G aus H247/H267/H288. Der
Kandidat ist folgender:
- G wirkt auf ℂ ⊕ ℂ⁷ mit −3i/2 auf dem Kern und −i/2 auf den Richtungen (H247, H290).
- Die drei Generationen liegen auf 3 der 4 Komplement-Richtungen (H295).
- Auf dem Raum „ein Kernmode + drei Generationsrichtungen“ hat eine hermitesche Form von G dann bei entgegengesetzter Orientierung der Richtungen das Spektrum
  ½(3, −1, −1, −1). Das ist spurfrei und gleich W/(2g).
- Bei gleicher Orientierung ergibt sich ½(3, 1, 1, 1) mit Diagonale +.
- Gibt es im Bestand einen Grund für die entgegengesetzte Orientierung, so fällt der Abzug des Eigenanteils als Setzung weg. Zugleich wäre das 3 : 1 von G
  (H267, ½ ln 3 = artanh ½) dieselbe Zahl wie der W-Quotient.

## Vorwissen geprüft
- H381 (Diagonalenergie, widerlegt), H383 (Ω + g = 4g|v⟩⟨v|), H394–H399 (W-Vierheit, Bilanzen).
- H396 B2/B3 (Interferenzform: b/a = 0 mit, −1 ohne Selbstterm).
- H344(b) (`v5-research-layers.tex` Z. 589 ff.: α² bleibt).
- H247 (G = −i/2 auf ℂ⁷, −3i/2 auf dem Kern), H267 (G = −3 : 1 links), H288 (−G² = 2C + ¼, Gewichte ½ : 1), H290/H291 (ℂ ⊕ ℂ⁷), H293/H295 (Kantenströme,
  Generationen auf 3 der 4 Komplement-Richtungen, σ = ℓ, Lage ⇔ SÂ).
- H369 (Abzug 5/4), H238 (quadratische Selbstwechselwirkung gesetzt).
- Suche nach „spurfrei / traceless / Normalordnung / Selbstenergie / Diagonalenergie“ in `sources/`, `notes/research/` und `analysis/`. Treffer vor allem in
  OP5- und HC-Analysen, `analysis/OP5_QAM_Residual_Lift.tex` und `analysis/Coupling_Physical_Origin_Diagnosis.md`. Diese gehen in den Katalog von Teil A.

## Test
- **A (Katalog):** Regeln im Bestand, die einen spektralen Nullpunkt festlegen oder einen Eigenanteil abziehen, je mit Fundstelle. Erfasst wird, ob die Regel auf
  eine Kopplung von Moden wirkt und welche Konstante sie abzieht. Gesucht wird nach:
  - spurfreien Erzeugern (antisymmetrisch, su(N), Kommutatoren),
  - Normalordnung bzw. Austausch gegen direkten Term,
  - Konstantenabzügen (¼, 5/4, Casimir gegen (j + ½)²),
  - Abzug des Realteils |y₀|² der Kopien,
  - der Spur-/Selbstenergie-Behandlung in OP5 bzw. HC.
- **B (blind):** Jede Regel aus A anwenden auf
  1. λJ₄ (H147),
  2. die Lepton-Gram ½ J₄ + ½ V einer H142-Auswahl (Referenz (0, 1, 5, 8)),
  3. den Drei-Sonden-Block {{0, g, √2g}, {g, 0, √2g}, {√2g, √2g, ε}} der Erkundung.

  Je Fall ausgeben: a, b, b/a, Spektrum, und ob {3, −1, −1, −1}·g (bzw. das W-Spektrum des Blocks) ohne freie Wahl folgt.
- **C (blind):** G-Route.
  - G aus den Sedenion-Matrizen wie in H247/H293/H295.
  - Den Raum aus einem Kernmode und den drei Generationsrichtungen (Lage „keine Gerade“ und „Gerade“) bestimmen.
  - Darauf die hermitesche Form iG (bzw. die im Bestand definierte Form) für beide Orientierungen ℓ = ±1 bzw. für das ℂ-lineare und das antilineare Wörterbuch
    (H295) einschränken.
  - Fragen:
    - Ist das Spektrum ∝ (3, −1, −1, −1) bzw. (3, 1, 1, 1)?
    - Ist der 3-Eigenvektor in der Generationsbasis gleich verteilt?
    - Ist der Raum unter G invariant?
    - Welche Wahl legt die Orientierung fest, und ist es dieselbe wie SÂ oder Z2?
- **D (nicht blind):** Für W, das 3 : 1 von G und die Rapidität ½ ln 3 jeweils angeben, ob sie unter einer Verschiebung b ↦ b + s invariant sind. Damit wird
  klar, welche Bestandsgröße den Nullpunkt braucht.
- **E:** Tabelle Regel × (im Bestand? | wirkt auf Moden-Kopplung? | b/a | W-Punkt ohne Wahl?).

## Kriterium
- **trägt:** Eine Regel des Bestands, die unabhängig von W besteht und eine Fundstelle hat, legt auf einer Vier-Moden-Form des Bestands (B oder C) exakt b = −a
  fest, bzw. das Spektrum ∝ (3, −1, −1, −1), ohne freie Wahl. Dann fällt der Abzug des Eigenanteils als Setzung weg.
- **trägt teilweise:** Die Regel existiert im Bestand und gibt b = −a, ihre Anwendung auf W braucht aber eine benannte Zusatzwahl. Beispiele: die Orientierung in
  C, die sich als SÂ oder Z2 herausstellt; Spurfreiheit nur als Konvention des Nullpunkts; Austausch nur bei einer bestimmten Statistik.
- **widerlegt:** Keine Regel des Bestands legt b auf −a fest, oder die Regeln geben ein anderes b. Auch C trifft nicht: Das Spektrum ist nicht ∝ (3, −1, −1, −1),
  oder der Raum ist nicht invariant.

## Seed-Liste
Direkt senken könnte der Test keinen gezählten Eintrag; die W-Setzungen stehen außerhalb der Zählung. Zeigt C, dass die Orientierung dieselbe Wahl wie SÂ ist,
dann hängt der Abzug an einem schon gezählten Eintrag, und die Zahl bleibt gleich. Sie sinkt nur bei „trägt“ mit einer Herleitung aus den übrigen Einträgen.

## Werkzeuge
- Python/SymPy `k628_test_h400.py` → `k628_out.txt`. Die Sedenion-Matrizen und G kommen aus den Skripten zu H293/H295 bzw. k623.
- Katalog `k628_katalog.md`.
- Wolfram-Gegenprobe `k628b_gegenprobe.wl` → `k628b_out.txt`. Sie prüft exakt die Teile B und C.
- Kein Qiskit.
