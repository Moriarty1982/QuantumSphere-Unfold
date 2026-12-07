# Physik-Artikel „One Object, Three Frames“, Fassung 1.8.0

**Status (07.12.2026): reserviert (Version-DOI 10.5281/zenodo.24949078), Upload/Veröffentlichung laufen mit Freigabe des Autors.** Ob und wann
die Fassung erscheint, entscheidet der Autor; jeder Zenodo-Schritt nur mit seiner ausdrücklichen Freigabe. Vorfassung: 1.7.0, Record
24867378, Version-DOI 10.5281/zenodo.24867378 (veröffentlicht 05.12.2026); Concept-DOI des Records 10.5281/zenodo.24539643.
Ablauf: `notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“.

Grundlage: Companion v5.12.0 (in Vorbereitung, Version-DOI noch nicht reserviert; Vorgänger v5.11.0, 10.5281/zenodo.24867351) mit den
Schichten v5-r29 bis v5-r41 (H478–H529, Erkundungspunkte 21–66), v5-r42 (H528, Auftauen der Leiter, Wortlaut Z1) und v5-r43 (datiertes
Register v5.12.0, Stand 07.12.2026) in `sources/research/parts/v5-research-layers.tex`; Register maschinenlesbar in
`qam/recipes/data/register_v5_12_0.json`, Notizen in `notes/research/v5_r43_vorhersage_register_v5_12_0/`.
Zusammen vorgesehen: deutscher Artikel 0.11.0 (Vorgänger 0.10.0, 10.5281/zenodo.24867366) und QAM-Paper 1.5.0 (Vorgänger 1.4.0,
10.5281/zenodo.24867382; Concept 10.5281/zenodo.24655029); beide DOIs noch nicht reserviert, im Artikel „to be reserved“.

## Was geändert ist (gegenüber 1.7.0)

Der Haupttext (Abschnitte 3–9, Anhang A) stand schon auf den Schichten v5-r29 bis v5-r41 (Arbeitsstand nach 1.7.0); diese Vorbereitung ergänzt H528
(v5-r42) und das Register v5-r43 und macht daraus die Fassung 1.8.0.

| Datei | Änderung |
|---|---|
| `article.tex` | Entwurfszeile „Version 1.8.0 (draft) · 7 December 2026“ |
| `release-info.tex` | entfernt (Titelseite zeigt die Entwurfszeile); `stamp` schreibt die Datei nach der Reservierung neu |
| `sections/06-beta` | neuer Absatz H528 (v5-r42): Auftauen der S2-Leiter, Antrieb = Wachsen des Horizonts, Wortlaut Nenner Z1 „Anfangszustand beim kleinsten Horizont“ (nur umbenannt) |
| `sections/09-open` | Abschnitt „Predictions of this version (as of 7 December 2026)“ nach v5-r43: Fassung 1.8.0, Companion v5.12.0, Artikel 0.11.0; **alle 27 Zeilen und alle Abhängigkeitszeilen unverändert, nichts neu, nichts gestrichen, keine Berichtigung**; Beschreibungen (Modellfortschritt): Wortlaut Z1, Zählregel S2, OP5-Erkundung; „Recorded, not registered“ um v5-r43 ergänzt; „Earlier registers“ mit 1.7.0 (24867378); Register v5.11.0 bleibt Test für Messungen vor Veröffentlichung |
| `sections/C-changes` | „Next version (in preparation)“ → „Version 1.8.0 against 1.7.0“ (`sec:changes-180`) mit H528 und v5-r43; neuer Unterabschnitt „The prediction register of version 1.7.0“ (`sec:changes-register170`, Tabelle `tab:changes-pred170`, wie in 1.7.0 gedruckt); Absatz 1.7.0 unter „Earlier versions“; „Every value stands in …“-Sätze der älteren Registerabschnitte bis 1.8.0 erweitert |
| `sections/00-abstract`, `01-introduction`, `05-koide`, `10-conclusion` | Companion v5.12.0, Artikel 0.11.0, Stand 7. Dezember 2026, Register v5-r43, Vorversion 1.7.0 im Anhang; „source state“-Formulierung der Einleitung entfernt |
| `sections/A-ledger` | Zeile „dated register of v5.12.0“ (v5-r43) |
| `sections/B-reproduction` | Quellstand v5.12.0 (DOI zu reservieren; Vorgänger v5.11.0), Schichten bis v5-r43; Register v5-r43; v5-r29 bis v5-r41 gehören nun zum Companion; Label des v5-r40-Verweises entfernt (Overfull) |
| `refs/references.tex` | QSC v5.12.0 (DOI zu reservieren; Vorgänger v5.11.0, …); QS-preprint-de 0.11.0 (zu reservieren; Vorgänger 0.10.0); QAM-paper 1.5.0 (zu reservieren; Concept 24655029; Vorgänger 1.4.0) |
| `release/papers/physics-standalone.json` | 1.8.0: `pdf_name`, `source_archive`, `payload_dir` `release/physics-standalone-v1.8.0`, `tag` `physics-paper-v1.8.0`, `metadata` neue Datei, `new_version_of` 24867378; `deposition_id`, `version_doi` leer; `release_date` 2026-12-07 (vorläufig) |
| `release/zenodo/metadata_physics_standalone_1_8_0.json` | neu: erster Absatz wie 1.7.0, „New in 1.8.0“ (1)–(4), „Scope“; `isNewVersionOf` 24867378, `isVersionOf` 24539643, `isSupplementTo`/`references` Companion v5.12.0 (Platzhalter), `references` v5.11.0 (24867351), Concept-DOI, Artikel 0.11.0 (Platzhalter) und 0.10.0 (24867366), QAM-Paper 1.5.0 (Platzhalter) und 1.4.0 (24867382); „Version DOI: to be reserved“; `publication_date` 2026-12-07 vorläufig |

Keine neue Zahl; kein offenes Problem ist geschlossen, kein Guard verbraucht (OP1–OP5, C5, C6/T2 offen; OP5 ohne Wert für Λ). Seed-Liste unverändert (6 Zahlen,
1 Bit B4, 8 Setzungen). Zählregel und Gleichstellung der Frames bleiben Postulate; das Vorzeichen von δ_CP ist Folge von Setzungen, nicht blind.

## Platzhalter (vor der Reservierung bzw. nach ihr ersetzen)

- Metadaten: `10.5281/zenodo.RESERVE-COMPANION-V5.12.0` (isSupplementTo, references), `10.5281/zenodo.RESERVE-PREPRINT-DE-0.11.0` und
  `10.5281/zenodo.RESERVE-QAM-PAPER-1.5.0` (references). Zenodo nimmt sie nicht an: vor dem Reservierungsaufruf ersetzen oder entfernen.
- Text: `refs/references.tex`, `sections/B-reproduction.tex`, `sections/09-open.tex`, `sections/C-changes.tex` („Version DOI to be reserved“).
- `publication_date`/`release_date` 2026-12-07 vorläufig; `stamp` setzt das Datum.

## Geprüft (07.12.2026)

- Probebau (pdflatex, 3 Läufe, Kopie nach /tmp): 109 Seiten, 0 Overfull-Boxen, keine undefinierten Verweise, keine doppelten Labels. Bleibende Warnung (schon in 1.7.0 vorhanden):
  „Float too large“ für die Vorhersagetabelle (65 pt) und ihre Kopie im Anhang; die Seiten sind vollständig lesbar.
- Verweise `qam/recipes/data/register_v5_12_0.json`, `notes/research/v5_r43_vorhersage_register_v5_12_0/` und `notes/research/v5_r42_auftauen_leiter_z1/` waren beim Schreiben
  noch nicht im Repo; nach Anlage Namen prüfen (Ordnername v5-r42 ist geraten).
- `tools/qs.py guards` und `python tools/paper_release.py check --paper physics-standalone` stehen noch aus (CI). Das getrackte `article.pdf` ist nicht neu gebaut.

## Nächste Schritte (jeder Zenodo-Schritt nur mit ausdrücklicher Freigabe des Autors)

1. Probe-Build in der CI.
2. Platzhalter ersetzen oder entfernen; **Reservieren** (neue Version von 24867378), dann `stamp --deposition-id <id>`; DOIs von Companion v5.12.0,
   Artikel 0.11.0 und QAM-Paper 1.5.0 in Text und Metadaten eintragen.
3. `build --final`, Payload committen, `check --final`.
4. **Upload**, Vorschau prüfen; **Veröffentlichen** zusammen mit oder nach Companion v5.12.0.
5. Release-Notiz, Tag `physics-paper-v1.8.0`, Wiki „Versionen und Quellen“, `AGENTS.md`, Übergabe, Register #17.

**Veröffentlicht am 7.12.2026** (Freigabe des Autors, Vorschau des veröffentlichten Records geprüft): Version-DOI 10.5281/zenodo.24949078.
