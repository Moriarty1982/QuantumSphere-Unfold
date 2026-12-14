# Vorab-Notiz H592 (k865): Trägt das HC-Potential des Bestands den Rang 1 der Stelle, also u² = 0?

**14.12.2026, vor der Rechnung festgeschrieben.** Auftrag des Autors (Kartenwahl „A: HC-Potential trägt u² = 0? (OP1)“). Hypothese, Kriterien und Urteil:
Claude Fable 5.2; Rechnung, Notizen und Einbau: kleineres Modell (siehe `llm/Modell-Einsatz.md`). Nummern H592 und k865 gegen `origin/main` (8655c04)
und alle Remote-Zweige geprüft, frei. Folgetest zum nachträglichen Vermerk in `stelle_summenfeld_h562/Ergebnis_H562_Stelle_Summenfeld.md`
(„Offene Kandidaten: das HC-Potential als Träger von Rang 1“).

## Frage
H562 hat gezeigt: Wirkt der Massenterm des M–T-Paars der Stelle als **ein** Potential ½m²(a q_M + b q_T)² mit |a| = |b| und trägt die T-Mode negative
Energie (H74, H77 Lesart B), dann liegt die Stelle für jedes k und m auf dem Deckel: u² = 0, Rang 1, Jordan-Block. Gesetzt blieb dabei „Rang 1“ (ein gemeinsames
Feld). Das einzige Potential des Bestands, das aus der Frame-Gleichberechtigung (S1) folgt, ist das HC-Potential V = η(B − μ₀²A)² mit μ₀ = 1 (k297, H159),
A = |a|², B = |b|² die Kreisanteile von ψ = e^{iωt}(a + b·j). **Liefert dieses Potential den Rang 1 mit gleichen Gewichten und zusammen mit der Kinematik des
Bestands den Jordan-Block u² = 0, ohne neue Wahl?**

## Vorwissen geprüft
- H562 (k831): Satz u² = m⁴(a² − b²)²/4; gleiche Gewichte im Bestand (H77, S1), Rang 1 nicht; Teil d: bei **beiden** kinetischen Vorzeichen positiv
  (k771-Fall) ist D symmetrisch, u² > 0, kein Deckel. Belege `k831_belege_teil_b.md`, Nr. 14 ist das HC-Potential.
- H74 (k188): M–T-Paar mit T-Mode negativer Energie, Resonanz, stabil für ε < |Δω²|/2. H559/H560: Bewegungsmatrix der Stelle als Element der Wandalgebra,
  Deckel ⇔ u² = 0; es fehlt genau eine Zahl ε. H543 offen.
- k297 (Erkundung): V = η(B − μ²A)², auf der flachen Richtung drei masselose Moden und eine Formmode m_H² = 8ημ²f²; die quadratische Strafe ist dort als
  Setzung geführt. H159: mit S1 folgt μ₀ = 1, Vakuum bei P (a = b), „am Vakuum A = B eine Formmode mit 8ηf² und drei masselose Moden“; der M-Zustand ist dann
  kein Vakuum (offen). H132/k299: Potential nicht SU(2)-verträglich (bleibt unberührt).
- Tausch: J (antilinear, z ↦ i·z̄, bzw. Rechtsmultiplikation mit j) vertauscht a und b, μ ↦ 1/μ; M und T sind die Zustände μ = β_sym² und 1/μ, nicht die
  Anteile a und b selbst (k297 Punkt 1, H159 Punkt 1).
- Umbenennungen von u² = 0 im Bestand (nicht wiederholen): kleinste Verdrehung (H284), gleiche Gewichte (H285), Haftung (H286), Leck (H287), Lichtpunkt-Feld
  (H296), HC-Projektor (H311: die Zwei in K = 2, u² = 0 selbst nicht), lichtartige Mode (H318), Summenfeld (H562). Neu hier ist allein, dass ein Potential des
  Bestands den Rang 1 liefern soll, nicht eine Lesart.
- Kein Vorbefund zur Fluktuationsmatrix des HC-Potentials am Lichtpunkt in der Sprache der Wandalgebra (`git grep` nach „HC-Potential“ in `notes/research`,
  19 Dateien, keine mit u² oder Jordan-Block).

## Nicht blind (offen gesagt)
Teil a steht vor der Rechnung fest: Mit a = f/√2 + δa, b = f/√2 + δb ist B − A = √2·f·(δb − δa) + …, also V₂ = 2ηf²(δb − δa)², Rang 1, Gewichte (1, −1).
Das ist die bekannte eine Formmode aus H159. Ebenso steht aus H562 Teil d fest: sind beide kinetischen Vorzeichen positiv, gibt ein Rang-1-Potential keinen
Jordan-Block. Blind sind Teil b (was die volle Kinematik mit der Drehung e^{iωt} und den Phasenmoden tatsächlich gibt) und die Zahlen von Teil d.
Erwartung der Vorab-Notiz (zur späteren Kontrolle): a erfüllt, b nicht oder nur auf einer Teilmenge, c nicht erfüllt.

## Festlegungen
- Lagrangedichte wie k297/H159: L = |∂_tψ|² − |∂_xψ|² − η(B − A)², ψ ∈ ℍ, ψ = e^{iωt}(a + b·j) mit komplexen a, b; A = |a|², B = |b|².
  Hintergrund: Lichtpunkt P, a = b = f/√2 reell, Wellenzahl k der Fluktuation frei, Hintergrund-Frequenz ω frei (auch ω = 0 und die masselose Welle ω = k₀).
- Fluktuationen: alle vier reellen Freiheitsgrade (Re δa, Im δa, Re δb, Im δb), Ansatz e^{i(Ωt − kx)}. Bewegungsmatrix zweiter Ordnung im mitdrehenden
  Rahmen samt der in Ω linearen (gyroskopischen) Terme, falls sie auftreten.
- „Jordan-Block“ heißt: ein doppelter Eigenwert Ω² der linearisierten Bewegung mit nur einem Eigenvektor (lineares Wachstum t·e^{iΩt}), geprüft exakt
  (Jordan-Form bzw. Rang von D − λ) und an der Zeitentwicklung. Für einen 2×2-Block D wird u² wie in H559/H562 als Quadrat des spurfreien Teils gelesen.
- Krein-Vorzeichen: Für jede Mode das Vorzeichen der Energie im mitdrehenden Rahmen (E − ωQ) und im Laborrahmen angeben.

## Kriterien
- **H592a (exakt, nicht blind):** V₂ am Lichtpunkt hat in (δ|a|, δ|b|) Rang 1 mit betragsgleichen Gewichten; die Phasenmoden sind in V₂ frei. Erfüllt, wenn
  exakt so und m² der Formmode gleich 8ηf² (Normierung wie H159) reproduziert ist.
- **H592b (blind, exakt):** Es gibt im Fluktuationsspektrum am Lichtpunkt ein Modenpaar entgegengesetzten Energie-Vorzeichens, das durch V₂ gekoppelt ist und
  dessen Bewegungsmatrix einen Jordan-Block (u² = 0, nilpotenter Teil ≠ 0) hat.
  - erfüllt: für alle (k, ω, ηf²) mit ηf² > 0, als Identität;
  - teilweise: nur auf einer Teilmenge kleinerer Dimension (dann bleibt wie in H562 eine Zahl offen; die Bedingung wird angegeben);
  - nicht erfüllt: nirgends (alle Energien gleichen Vorzeichens oder D diagonalisierbar mit u² > 0).
  Kontrolle: derselbe Rechenweg mit der Stelle aus H562 (ein Vorzeichen von Hand umgedreht) muss den Jordan-Block von H562 für jedes k, m reproduzieren.
- **H592c (Wortlaut des Bestands):** Legt der Bestand das Wörterbuch (Fluktuation der Vorstufe a, Fluktuation des Anhangs b) ↔ (q_M, q_T) der Stelle fest,
  einschließlich des negativen Energie-Vorzeichens der T-Mode? Geprüft an k292, k293, k297, H159, H74, H77, H296/H297, H559, H560 und Konvention F.
  Erfüllt nur, wenn eine Stelle die Zuordnung ohne Wahl trägt; nicht erfüllt, wenn M und T dort nur als Zustände (μ, 1/μ) und nicht als die zwei Anteile
  vorkommen oder das Vorzeichen fehlt. Belege als Tabelle (Datei:Zeile, Zitat).
- **H592d (Bericht, blind in den Zahlen, kein Kriterium):** Hesse-Matrix von V am M-Zustand (μ = β_sym², μ₀ = 1): Rang, Gewichte, Gradient; ob dort ein
  Jordan-Block möglich ist. Nur Bericht, weil der M-Zustand mit μ₀ = 1 kein Vakuum ist (H159, offen).

## Urteil nach Regel
- **trägt:** a, b (als Identität) und c erfüllt. Dann wäre u² = 0 an der Stelle aus S1 und der HC-Form hergeleitet.
- **trägt teilweise:** a erfüllt und b mindestens teilweise, aber c nicht erfüllt oder b nur auf einer Teilmenge.
- **widerlegt:** b nicht erfüllt. Dann liefert das HC-Potential zwar Rang 1, aber keinen Deckel; „Rang 1“ aus H562 bliebe gesetzt.
- **nur umbenannt** wird dazugeschrieben, wenn das Ergebnis u² = 0 nur gegen eine andere gesetzte Aussage (etwa „Anhang = T-Mode negativer Energie“) tauscht.

## Seed-Liste
Kein nummerierter Eintrag kann durch diesen Test fallen. Betroffen sind die Restannahme „u² = 0“ der Wandkette bzw. der Alternativlesart ½ ln 3 (unter Z1/S2
geführt, OP1) und der fehlende Posten der Stelle (H543). Die Form des HC-Potentials (quadratische Strafe) ist selbst gesetzt (k297) und steht nicht in der
Seed-Liste; das wird in der Ergebnis-Notiz ausgewiesen. Erwartete Bilanz: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Frames und Werkzeuge (Frame-Werkzeug-Matrix)
- Rechen-Frame: der HC-Formalismus aus k297/H159 (ein Feld ψ, Kreisanteile a, b); Hintergrund ist der Lichtpunkt P (μ = 1). Die Stelle (H74) lebt als Paar
  (M-Bild, T-Bild). Die Abbildung zwischen beiden ist Gegenstand von H592c und wird **nicht** vorausgesetzt; Zahlen der zwei Seiten werden erst nach ihr
  verglichen. Invariant: Rang und Signatur von V₂, Jordan-Struktur. Übersetzt: Energie-Vorzeichen (hängt am Rahmen: Labor gegen mitdrehend).
- Der Tausch J hier ist antilinear (z ↦ i·z̄), nicht die Tachyon-Abbildung z ↦ iz; die negative Energie der T-Mode in H74 stammt aus H77 Lesart B.
- Hauptrechnung Python/sympy exakt (`k865_test_h592.py`, Ausgabe `k865_out.txt`). Gegenprobe unabhängig: Wolfram Language (`k865b_gegenprobe.wl`), falls der
  Zugang läuft; sonst eine zweite, getrennt geschriebene numerische Rechnung (numpy/mpmath, Zeitentwicklung), ausdrücklich als Ersatz vermerkt. Qiskit nicht
  geeignet (klassische Feldfluktuationen, keine Schaltung). Kein HDL/MMA-Vergleich (kein RUN_TAPE-Ablauf). Kein Zahlentreffer-Test, daher kein Zufallscheck.
- Rückwärtssuche: nicht günstiger; Ziel (Jordan-Block) und notwendige Bedingung (entgegengesetzte Krein-Vorzeichen bei gleicher Frequenz) stehen oben und
  werden zuerst geprüft.
