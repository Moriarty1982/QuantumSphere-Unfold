# Vorab H435 · Warum liest die Lage Z01 den Re-Zustand beim halben Winkel? (Lesart C1 begründen)

Datum 04.12.2026, vor der Rechnung. Auftrag: Marc, Karte „Lesart C1 begründen (H435)“ nach H434.
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H435, k665 (gegen `origin/main` und
alle offenen Zweige geprüft; mit dem parallelen Thread zum Energie-Leck abgestimmt).

## Vorwissen geprüft
- H432 (`re_sektor_woerterbuch_h432/`): Der Fluss von G gibt im Re-Sektor die Kettenphase dc = +δ_ν (κ = 2, mit dem Halbwinkel δ_ν = θ/2 aus H247
  schon eingerechnet). Die Kantenstrom-Phase ist 2·dc. Z01 (a = −30° − x/2, H263/H264) braucht dc = δ_ν/2 (κ = 1), also Strom-Phase δ_ν.
- H433 (`re_liest_im_baum_h433/`): Lesart C1 (Re-Zustand bei θ = π/6 − x) trifft Z01 exakt (da/dx = −½); relative Basis U_e† U_ν trifft nicht.
- H434 (`chirale_kopplung_h434/`): Mit C1, +G und S6 ist der exakte B2-Partner ausgeschlossen; offen sind C1 und die Klasse j.
- H293 (`lage_generationen_h293/`): Kantenströme als Kommutatoren der Generationsfelder (H264); nachträglich: Felder bei π/12 ↔ Ströme bei π/6,
  also Strom-Phase = 2 × Feld-Phase.
- H264 (`woerterbuch_g2_h264/`), H263 (`kopie_kante_h263/`): Wörterbuch Kopie ↔ Kante; Z01 aus diesem Wörterbuch.
- H247 (`spin_lift_kreis_h247/`): Brannen δ = θ/2 (Spin-Lift). H261 (`staerke_anteil_h261/`): Stärke κ_P = 2√(2/3)x (gesetzt).
- H325 (`delta_cp_vorzeichen_h325/`) Teil A: Im-Baum θ = ±π/6, Re-Baum θ = ±π/3. H426: δ_I = sign(c)·δ_R.
- v5-r09 (`notes/research/v5_r09_faire_haelfte_viertelphase/`): Viertelphase W.

## Hypothese
Der Faktor ½ in Z01 ist kein neuer Winkel, sondern der Unterschied zwischen Feld- und Stromebene (H293): Der Fluss von G liefert im Re-Sektor
eine Größe auf der Stromebene, Z01 ist auf der Feldebene formuliert. Mit derselben Regel, die im Im-Sektor gilt (Felder π/12 ↔ Ströme π/6), folgt
κ = 1 ohne neue Wahl, und C1 ist hergeleitet.

## Feste Liste der Kandidaten (vor der Rechnung, nicht erweitern)
- **L1 Feld/Strom (H293/H264):** Ist das Objekt aus dem Re-Fluss (H432) ein Strom (Kommutator zweier Felder) oder ein Feld? Feld-Phase = halbe
  Strom-Phase. Gilt in Z01 die Feld- oder die Stromebene (H263/H264 nachlesen und nachrechnen)?
- **L2 zweiter Spin-Lift (H247):** Halbwinkel ein zweites Mal. Zählt nur, wenn der Bestand für den Re-Sektor eine Stufe mehr vorsieht als für den
  Im-Sektor; sonst Doppelzählung.
- **L3 Viertelphase W (v5-r09):** Ergibt W den Faktor ½ zwischen Re-Fluss und Z01?
- **L4 Abbildung δ_I ↔ δ_R (H426/H325):** Liefert der Übergang zwischen Re- und Im-Baum (π/3 ↔ π/6) genau den Faktor ½ samt −x/2?

## Tests
- **T1:** Für L1–L4 die Phase dc(x) und die Lage a(x) bauen; gegen Z01 exakt in Wert und Ableitung (da/dx = −½) prüfen.
- **T2 Gleiche Regel in beiden Sektoren:** Dieselbe Regel auf den Im-Sektor anwenden. Bleiben Im-Baum π/12, Kettenbaum (H425/H427) und die Klasse
  aus H430 unverändert? Eine Regel, die nur im Re-Sektor gilt, zählt als neue Zuordnung.
- **T3:** Für jeden Treffer: Basis und B2-Partner wie in H434 (+G, S6, Reihenfolge g); bleibt der exakte Partner ausgeschlossen?
- Wolfram-Gegenprobe der Phasen und Lagen.

## Kriterium
- **trägt:** Ein Kandidat aus dem Bestand (L1, L3 oder L4; L2 nur mit Bestandsgrund) gibt κ = 1 exakt (Wert und da/dx), mit derselben Regel in
  beiden Sektoren ohne Änderung der Im-Befunde (T2). Dann ist C1 hergeleitet. Die Seed-Liste bleibt gleich (C1 ist kein eigener Eintrag); B2 ist
  dann allein die Klasse j im Re-Sektor.
- **trägt teilweise:** Ein Kandidat trifft κ = 1 exakt, braucht aber eine Zuordnung, die nur im Re-Sektor gilt (etwa „Re auf Stromebene, Im auf
  Feldebene“), oder ändert einen Im-Befund. C1 ist dann auf diese Zuordnung verschoben.
- **widerlegt:** Kein Kandidat trifft κ = 1 exakt (Wert oder Ableitung falsch). C1 bleibt Lesart.

## Welcher Eintrag könnte sinken
Keiner direkt. Bei „trägt“ schrumpft B2 auf die Klasse j; fällt diese in einem späteren Test, fällt B2 (Bits 2 → 1).

## Werkzeuge
Python `k665_lesart_c1_h435.py` → `k665_out.txt`; Wolfram `k665b_gegenprobe.wl` → `k665b_out.txt`. Qiskit nicht einschlägig.
