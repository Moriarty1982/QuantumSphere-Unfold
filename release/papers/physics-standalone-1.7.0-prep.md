# Physik-Artikel „One Object, Three Frames“, Fassung 1.7.0

**Status (05.12.2026): reserviert (Version-DOI 10.5281/zenodo.24867378, Deposition 24867378), gestempelt, nicht veröffentlicht.** Ob und wann
die Fassung erscheint, entscheidet der Autor; jeder Zenodo-Schritt nur mit seiner ausdrücklichen Freigabe. Vorfassung: 1.6.0, Record
24830839, Version-DOI 10.5281/zenodo.24830839 (veröffentlicht 04.12.2026); Concept-DOI des Records 10.5281/zenodo.24539643.
Ablauf: `notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“.

Grundlage: Companion v5.11.0 (in Veröffentlichung, Version-DOI 10.5281/zenodo.24867351 reserviert; Vorgänger v5.10.0, 10.5281/zenodo.24830837) mit den
Schichten v5-r19 bis v5-r27 (H421–H477) und v5-r28 (datiertes Register v5.11.0, Stand 05.12.2026) in
`sources/research/parts/v5-research-layers.tex`; Register maschinenlesbar in `qam/recipes/data/register_v5_11_0.json`, kompakte Tabelle in
`notes/research/v5_r28_vorhersage_register_v5_11_0/register_v5_11_0.md`.
Zusammen vorgesehen: deutscher Artikel 0.10.0 (Vorgänger 0.9.0, 10.5281/zenodo.24830838) und QAM-Paper 1.4.0 (Vorgänger 1.3.0,
10.5281/zenodo.24830842; Concept 10.5281/zenodo.24655029); beide DOIs noch nicht reserviert, im Artikel „to be reserved“.

## Was geändert ist (gegenüber 1.6.0)

Der Haupttext (Abschnitte 3–9, Anhang A) stand schon auf den Schichten v5-r19 bis v5-r27 (Arbeitsrevision nach 1.6.0, PR #752 u. a.); diese Vorbereitung
macht daraus die Fassung 1.7.0.

| Datei | Änderung |
|---|---|
| `article.tex` | Entwurfszeile „Version 1.7.0 (draft) · 5 December 2026“ |
| `release-info.tex` | entfernt (Titelseite zeigt die Entwurfszeile); `stamp` schreibt die Datei nach der Reservierung neu |
| `sections/09-open` | Abschnitt „Predictions of this version (as of 5 December 2026)“ nach v5-r28: Fassung 1.7.0, Companion v5.11.0, Artikel 0.10.0; 26 von 27 Zeilen unverändert, **eine Zeile korrigiert** (H125: gedruckter Quadrant „≈ 282°“ war ein Fehler, 360° − 77,7°, Arcussinus-Quadrant; Modellwert der Ein-Feld-Form 257,71°; Grund „error“, gefunden in v5-r26/H469; sin δ < 0, Kriterium und Datum unverändert); alle Abhängigkeitszeilen unverändert; Beschreibungen (Modellfortschritt): Vorzeichen δ_CP aus S6, S8, B4 (−0,97989; 258,49°; rückwärts geprüft, nicht blind), Seed-Liste 6 Zahlen, 1 Bit (B4), 8 Setzungen (vorher 7/2/9), Zählregel S2 als Gewicht w (H471–H476), K = ⅔ lichtartig (H471, H472), N̂ reell vs. B4 (H470), Zeit erzwingt d = 4 nicht (H473), Generationen vs. Zeitstufen (H477); Zeile δ_CP in der Tabelle neu; „Recorded, not registered“ um v5-r28 ergänzt; „Earlier registers“ mit 1.6.0 (24830839) |
| `sections/C-changes` | „Next version (in preparation)“ → „Version 1.7.0 against 1.6.0“ (`sec:changes-170`): (a) neue Ergebnisse je Schicht inkl. v5-r28, (a′) korrigiert (Quadrant H125 als Fehler mit Grund; weitere Korrekturen aus dem Arbeitsstand), (b) umbeschrieben (Register v5-r28, je Zeile mit Grund Modellfortschritt), (c) nicht geändert, (d) Darstellung. Neuer Unterabschnitt „The prediction register of version 1.6.0“ (`sec:changes-register160`, Tabelle `tab:changes-pred160`, wörtlich aus 1.6.0 mit dem gedruckten „282°“); Absatz 1.6.0 unter „Earlier versions“; Verweise in den Registerabschnitten 1.5.0/1.4.0/1.3.0 ergänzt |
| `sections/00-abstract`, `01-introduction`, `10-conclusion`, `05-koide` | Companion v5.11.0, Artikel 0.10.0, Stand 5. Dezember 2026, Register v5-r28, Vorversion 1.6.0 im Anhang |
| `sections/A-ledger` | Zeile „dated register of v5.11.0“ (v5-r28) |
| `sections/B-reproduction` | Quellstand v5.11.0 (DOI zu reservieren; Vorgänger v5.10.0), Schichten v5-r01 bis v5-r28; v5-r19 bis v5-r27 gehören nun zum Companion v5.11.0; „Nothing after v5-r28 is used“ |
| `refs/references.tex` | QSC v5.11.0 (DOI zu reservieren; Vorgänger v5.10.0, …); QS-preprint-de 0.10.0 (DOI zu reservieren; Vorgänger 0.9.0); QAM-paper 1.4.0 (DOI zu reservieren; Concept 24655029; Vorgänger 1.3.0) |
| `release/papers/physics-standalone.json` | 1.7.0: `pdf_name`, `source_archive`, `payload_dir` `release/physics-standalone-v1.7.0`, `tag` `physics-paper-v1.7.0`, `metadata` neue Datei, `new_version_of` 24830839; `deposition_id`, `version_doi` leer; `release_date` 2026-12-05 (vorläufig) |
| `release/zenodo/metadata_physics_standalone_1_7_0.json` | neu: erster Absatz wie 1.6.0, „New in 1.7.0“ (1)–(6), „Scope“; `isNewVersionOf` 24830839, `isVersionOf` 24539643, `isSupplementTo`/`references` Companion v5.11.0 (Platzhalter), `references` v5.10.0 (24830837), Concept-DOI, Artikel 0.10.0 (Platzhalter) und 0.9.0 (24830838), QAM-Paper 1.4.0 (Platzhalter) und 1.3.0 (24830842); „Version DOI: to be reserved“; `publication_date` 2026-12-05 vorläufig |

Keine neue Zahl; kein offenes Problem ist geschlossen, kein Guard verbraucht (OP1–OP5, C5, C6/T2 offen). Offen gekennzeichnet: das Vorzeichen von δ_CP im
Vollmodell ist unter S6, S8, B4 hergeleitet, aber rückwärts geprüft und nicht blind; B4 und t = 0 sind gesetzt bzw. rückwärts bestimmt.

## Platzhalter (vor der Reservierung bzw. nach ihr ersetzen)

- Metadaten: `10.5281/zenodo.RESERVE-COMPANION-V5.11.0` (isSupplementTo, references), `10.5281/zenodo.RESERVE-PREPRINT-DE-0.10.0` und
  `10.5281/zenodo.RESERVE-QAM-PAPER-1.4.0` (references). Zenodo nimmt sie nicht an: vor dem Reservierungsaufruf durch die reservierten DOIs
  ersetzen oder bis dahin entfernen. Namen mit den Metadaten von Artikel 0.10.0 und QAM-Paper 1.4.0 abgleichen.
- Text: `refs/references.tex` (QSC, QS-preprint-de, QAM-paper), `sections/09-open.tex`, `sections/B-reproduction.tex` und
  `sections/C-changes.tex` („Version DOI to be reserved“).
- `publication_date`/`release_date` 2026-12-05 vorläufig; `stamp` setzt das Datum.

## Geprüft (05.12.2026)

- Probebau (pdflatex, 3 Läufe, nach /tmp): 99 Seiten, 0 Overfull-Boxen, keine undefinierten Verweise. `tools/qs.py guards` und
  `python tools/paper_release.py check --paper physics-standalone` stehen noch aus (CI).
- Das getrackte `article.pdf` ist nicht neu gebaut (wie bei 1.6.0).
- Abgleich mit `qam/recipes/data/register_v5_11_0.json` (Felder `changes`, `not_registered`, `model_state`) erfolgt. Der Rundentext `v5-r28` im Companion und
  der Ordner `notes/research/v5_r28_vorhersage_register_v5_11_0/` lagen beim Schreiben noch nicht im Repo; die Verweise darauf (B-reproduction) sind nach deren Anlage zu prüfen.

## Nächste Schritte (jeder Zenodo-Schritt nur mit ausdrücklicher Freigabe des Autors)

1. Probe-Build in der CI.
2. Platzhalter ersetzen oder entfernen; **Reservieren** (`stage=reserve`, `execute=true`, neue Version von 24830839), dann
   `stamp --deposition-id <id>`; DOIs von Companion v5.11.0, Artikel 0.10.0 und QAM-Paper 1.4.0 in `refs/references.tex`, `09-open`,
   `B-reproduction`, `C-changes` und Metadaten eintragen.
3. `build --final`, Payload committen, `check --final`.
4. **Upload**, Vorschau prüfen; **Veröffentlichen** zusammen mit oder nach Companion v5.11.0.
5. Release-Notiz, Tag `physics-paper-v1.7.0`, Wiki „Versionen und Quellen“, `AGENTS.md`, Übergabe, Register #17.

**Veröffentlicht am 5.12.2026** (Freigabe des Autors, Vorschau des veröffentlichten Records geprüft): Version-DOI 10.5281/zenodo.24867378.
