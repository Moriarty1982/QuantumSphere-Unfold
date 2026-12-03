# H410 · Legt S6 das Vorzeichenbit der Ladungsachse (Rest von CT-003) fest? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „Vorzeichenbit unter S6 prüfen“ (nach H409).
Hypothese, Kriterium und Urteil schreibt das starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **H409 (trägt teilweise):** Unter S6 und der Ladungserhaltung bleiben mit der Zuordnung N3 genau vier Ladungen: Q^L_{±e₈} und Q^R_{±e₈}.
  - Der Typ L/R wurde dort als Konvention gelesen (H405, H406).
  - Offen blieb das Vorzeichen der Achse relativ zur Uhr. Es legt fest, ob ψ auf N als diag(1, ω) oder diag(1, ω̄) wirkt.
  - CT-003 ist auf dieses Bit verkleinert.
- **H404 / S6:** Die Zeitentwicklung ist der Fluss von c·G. Positive Frequenz legt auf dem Ein-Teilchen-Raum i = I := sign(c)·R(e₈) fest. Der Ein-Teilchen-Raum ist E₊ := {v ∈ ℂ⊗𝕊 : I v = i v} mit 8 komplexen Dimensionen.
- H409 hat die Ladungen auf ganz ℂ⊗𝕊 mit dem abstrakten äußeren i gesucht. E₊ und die Bindung i = I wurden dort nicht benutzt.

## Vorab-Analyse (nicht blind, auf Papier)
- Auf H_n = span(1, e₇, e₈, e₁₅) gilt L(e₈) = R(e₈) auf dem Kern span{1, e₈} und L(e₈) = −R(e₈) auf span{e₇, e₁₅}.
- E₊ ∩ (ℂ⊗H_n) ist 2-dimensional, mit einem Vektor im Kern und einem in span{e₇, e₁₅}.
- Setzt man dort i = I = R(e₈) (bei c > 0), dann gilt:
  - **Q^L_{+e₈}** = ½ − (i/2)L(e₈) wird zu ½ − ½R(e₈)L(e₈). Das ergibt q = 1 auf dem Kern und q = 0 auf span{e₇, e₁₅}.
  - **Q^L_{−e₈}** gibt q = 0 auf dem Kern und q = 1 auf span{e₇, e₁₅}.
  - **Q^R_{±e₈}** = ½ ∓ (i/2)R(e₈) wird zu ½ ∓ ½R(e₈)². Das ist auf beiden Vektoren dasselbe q (1 bzw. 0).
- **Erwartung:**
  - (1) Unter S6 ist der Typ R auf dem Ein-Teilchen-Raum ausgeschlossen, wenn dieser den Inhalt einer Generation tragen soll (ν und e⁺ je einmal, wie ℂ⊗𝕆 bei Furey). Der Typ ist also nicht mehr nur Konvention, sondern über S6 festgelegt.
  - (2) Das Vorzeichenbit wird zu einer physikalischen Aussage: Liegt ν (q = 0) im Kern (|G| = 3/2) oder auf den Richtungen e₇, e₁₅ (|G| = ½)?
  - (3) Bei c < 0 kehrt sich I um, und mit ihm die Lesart. Das Paar (sign(c), Achsenvorzeichen) bleibt die Größe.

## Hypothese
Unter S6 legt der Ein-Teilchen-Raum das Restbit von CT-003 fest. Dafür müssen zwei Dinge gelten:
- (i) **Inhalt:** Auf E₊ hat genau eine der vier Ladungen (bei festem sign(c)) den Inhalt einer Generation: ν, e⁺, 3 × u, 3 × d̄, je mit der richtigen Ladung.
- (ii) Falls zwei Ladungen den Inhalt tragen (erwartet: Q^L_{±e₈}, ν im Kern oder auf den Richtungen), legt ein **hergeleitetes** Ergebnis des Bestands fest, auf welcher Seite die geladenen Leptonen bzw. ν liegen.
  - Mögliche Kandidaten sind Kern und Koide (H334, H379, H380, H392), die Ruhemasse/Rate des Kerns (H375, Jackiw–Rebbi) und die Massenwand von G (v5-r07).
  - Die Zuordnung darf selbst keine Setzung sein.

## Vorwissen geprüft
- H409 (`ladungserhaltung_ct003_h409/`, k637), H408, H407, H404 (S6, I = sign(c)R(e₈), Ein-Teilchen-Raum), H343 (zwei i).
- r13.1–r13.4 (V4100:1651–1695; N, ψ-Sektoren), r14.4 (V4100:1845–1854, Inhalt und Intertwiner zu Q_em), r65.1–r65.4.
- H334 (`mechanismus_koide_reihe_h334/`, Kern und Koide), H379/H380 (`kern_hc_halb_h380/`, Kern 45°), H392 (`kernblock_z2_h392/`), H375 (`massenwand_nullmode_h375/`, Kern Rate 3/2, Richtungen ½).
- Furey (Inhalt einer Generation auf ℂ⊗𝕆), r34/r35.

## Test
- **A (nicht blind, exakt):**
  - E₊ für c > 0 und für c < 0 konstruieren.
  - Prüfen, ob die vier Ladungen mit I vertauschen. Dann die Einschränkung auf E₊ bilden, mit i durch I ersetzt.
  - Daraus das Spektrum je Ladung auf E₊ bestimmen, getrennt nach Kern, Richtungen und farbigem Block, und die G-Eigenwerte je Zustand angeben.
  - Die Vorab-Analyse bestätigen oder berichtigen.
- **B (blind, Katalog):**
  - Wo ordnet der Bestand die geladenen Leptonen oder ν dem Kern span{1, e₈} oder den Richtungen zu?
  - Ist jede dieser Zuordnungen hergeleitet oder gesetzt bzw. eine Lesart? Belegt wird mit Fundstelle und Status (hergeleitet, gesetzt, Lesart, Erkundung).
  - Wo hängt ein Ergebnis an „ν im Kern“ gegen „ν auf den Richtungen“?
- **C (blind, rechnend):**
  - Für jede der vier Ladungen und jedes sign(c) wird der Teilcheninhalt auf E₊ bestimmt: Zahl der Zustände je (Farbe, q) und Vergleich mit einer Generation.
  - Dazu kommt das neutrale Qubit N ∩ E₊ mit der Wirkung von ψ (ω oder ω̄).
  - Für die Ladungen, die den Inhalt tragen, wird ausgewertet, welche G-Eigenwerte ν und e⁺ haben.
- **D:** Tabelle (Typ, Achsenvorzeichen, sign(c)) × (Inhalt auf E₊ | ν bei |G| = | ψ auf N | ausgeschlossen durch | gesetzt oder hergeleitet).

## Kriterium
- **trägt:** Eine von zwei Bedingungen ist erfüllt, und CT-003 entfällt ganz:
  - (i) gilt, also trägt genau eine Ladung (bis auf das gemeinsame Umdrehen von sign(c) und Achse) den Inhalt.
  - Oder zwei tragen ihn, und ein hergeleitetes Bestandsergebnis wählt eine davon (ii).
- **trägt teilweise:** Zwei Ladungen tragen den Inhalt, und nur eine Lesart oder Setzung des Bestands wählt zwischen ihnen. Dann wird das Bit umbenannt, etwa in „geladene Leptonen liegen im Kern“, und CT-003 bleibt mit diesem Inhalt.
  - Ebenso, wenn sich der Typ als festgelegt erweist, das Bit aber offen bleibt.
- **widerlegt:** Eine der folgenden Lagen tritt ein:
  - Keine der vier Ladungen vertauscht mit I.
  - Keine trägt auf E₊ den Inhalt einer Generation.
  - Alle vier sind auf E₊ gleichwertig, sodass S6 das Bit nicht berührt.
  - CT-003 bleibt dann wie nach H409.
  - Liegt der Fall „gleichwertig“ vor, wird zusätzlich geprüft, ob das Bit eine reine Konvention ist. Das wäre ein eigener Befund und kein „trägt“ dieses Tests.

## Seed-Liste
Kein Seed-Eintrag betroffen (CT-003 ist ein Gegenterm). Erwartet: **gleich, 7 Zahlen, 2 Bits, 9 Setzungen.** Falls der Typ L/R über S6 festgelegt wird, ist die Lesart aus H406 („Typ offen, unbenutzt“) zu berichtigen. Kein Eintrag steigt dadurch, denn der Typ würde aus S6 folgen.

## Werkzeuge
- Katalog `k638_katalog.md`.
- Python `k638_test_h410.py` → `k638_out.txt`. Die Bausteine stammen aus `../ladungserhaltung_ct003_h409/k637_test_h409.py`.
- Wolfram-Gegenprobe `k638b_gegenprobe.wl` → `k638b_out.txt`.
- Kein Qiskit.
