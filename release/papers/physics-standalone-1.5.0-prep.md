# Physik-Artikel „One Object, Three Frames“, Fassung 1.5.0

**Veröffentlicht am 2.12.2026 mit Freigabe des Autors** (Entscheidungskarte 12:38 UTC). Record https://zenodo.org/records/24749857, Version-DOI 10.5281/zenodo.24749857 (Workflow „Paper release“, Upload Lauf 46888912854, Veröffentlichung Lauf 46890736911, Paketquellstand `741d12c2731d41d08b8d69cb83d7d6bf16350785`). Dateien: PDF (75 Seiten), Quellarchiv des Papers, `SHA256SUMS.txt`. Vorschau im Veröffentlichungslauf geprüft: `Quantum_Sphaera_One_Object_Three_Frames_v1.5.0.pdf`, nichts zu korrigieren. Der Text unten ist der Stand der Vorbereitung.

**Status (02.12.2026): vorbereitet, nicht reserviert, nicht veröffentlicht.** Kein Zenodo-Schritt ist erfolgt, keine DOI. Ob und wann
die Fassung erscheint, entscheidet der Autor; jeder Zenodo-Schritt nur mit seiner ausdrücklichen Freigabe. Vorfassung: 1.4.0, Record
24685199, Version-DOI 10.5281/zenodo.24685199 (veröffentlicht 30.11.2026); Concept-DOI des Records 10.5281/zenodo.24539643.
Ablauf: `notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“.

Grundlage: Companion v5.9.0 (in Vorbereitung, Version-DOI noch nicht reserviert; Vorgänger v5.8.0, 10.5281/zenodo.24685167) mit den
Schichten v5-r01 (AIPR-Revision; `sec:v5-r01-aipr-revision`), v5-r02 (H335–H338), v5-r03 (H341–H346, H348–H354), v5-r04 (H311–H334,
H339, H340) und v5-r05 (datiertes Register v5.9.0, Stand 02.12.2026; `sec:v5-r05-register`) in `sources/research/parts/v5-research-layers.tex`.
Zusammen vorgesehen: deutscher Artikel 0.8.0 (Vorgänger 0.7.0, 10.5281/zenodo.24685192) und QAM-Paper 1.2.0 (Vorgänger 1.1.0,
10.5281/zenodo.24685175; Concept 10.5281/zenodo.24655029); beide DOIs noch nicht reserviert, im Artikel „to be reserved“.

## Was geändert ist (gegenüber 1.4.0)

### Stand v5-r01 bis v5-r04 (PR #541/#542 und #588, 1./2.12.2026)

Arbeitsrevision nach 1.4.0: Korrekturen nach der Rückmeldung zu 1.4.0 (v5-r01: Beweis und Rang der Chiralitätsauswahl, Tr Y³ = 8 Tr y³,
γ_L als gegenseitiger Lorentz-Faktor von M und M̄, Robertson-Schranke, ϑ statt „Zeitumkehr/Ladungskonjugation“, Einheiten, Koordinatenabbildung,
Entscheidungskriterien in Abschnitt 9) und Einarbeitung von v5-r02 bis v5-r04 in die Abschnitte 3–10 und Anhang A (Tabelle `tab:ledger-v5`).
Lückenprüfung am 02.12.2026: jede Nummer H311–H354 außer H347 kommt im Haupttext (Abschnitte 0–10) vor; nichts nachzutragen.

### Stand v5-r05 (02.12.2026, diese Vorbereitung)

| Datei | Änderung |
|---|---|
| `article.tex` | Titelzeile ohne „Working revision“-Weiche; Entwurfszeile „Version 1.5.0 (draft) · 2 December 2026“ |
| `release-info.tex` | entfernt (Titelseite zeigt die Entwurfszeile); `stamp` schreibt die Datei nach der Reservierung neu |
| `sections/09-open` | Abschnitt „Predictions of this version (as of 2 December 2026)“ nach v5-r05: Fassung 1.5.0, Companion v5.9.0, Artikel 0.8.0; alle 27 Zeilen und Werte unverändert, keine Messung nach dem 30.11.2026; fünf geänderte Beschreibungen in Text und Tabelle `tab:open-predictions` (m_W: γ_L von M und M̄; δ_CP: H324, H325, Wörterbücher H341/H342; Ω_m: nur heute, H323; m_τ/K: Lesart unter dem Tausch X, H317/H322; Massenordnung: H339, H340); „Recorded, not registered“ um v5-r05 (½ ln 3 braucht s = 0 und (T1)/(T2), H312/H322; Nähe nachträglich, H316; H333 außerhalb des Registers); „Earlier registers“ mit 1.4.0, 1.3.0, 1.2.0; Ledger-Satz bis v5-r05 |
| `sections/C-changes` | „Working revision after version 1.4.0“ → „Version 1.5.0 against 1.4.0“ (`sec:changes-150`): (a) neu v5-r01 bis v5-r05; (b) korrigiert (i)–(vi) mit Grund (Fehler bzw. Modellfortschritt), (vii) umbeschrieben (Register v5-r05), (viii) nicht geändert; (c) nichts zurückgezogen; (d) Darstellung. Neuer Unterabschnitt „The prediction register of version 1.4.0“ (`sec:changes-register140`, Tabelle `tab:changes-pred140`, wörtlich aus dem veröffentlichten 1.4.0, geprüft gegen `501ea11`); Absatz 1.4.0 unter „Earlier versions“ |
| `sections/00-abstract`, `01-introduction`, `10-conclusion` | Companion v5.9.0, Artikel 0.8.0, Stand 2. Dezember 2026, Register 1.4.0/1.3.0/1.2.0 im Anhang, Register v5-r05 |
| `sections/A-ledger` | Zeile „dated register of v5.9.0“ (v5-r05); Bildunterschrift „v5-r02 to v5-r05“ |
| `sections/B-reproduction` | Quellstand v5.9.0 (DOI zu reservieren; Vorgänger v5.8.0), Schichten v5-r01 bis v5-r05; „Nothing after v5-r05 is used“ |
| `sections/05-koide` | H333 „not in the register of this version (v5.9.0)“ |
| `sections/03-frames` | Tabelle `tab:A-summary`: Spalten mit fester Breite (vorher „Float too large … 318 pt“ durch die langen Zeilen aus #588) |
| `refs/references.tex` | QSC v5.9.0 (DOI zu reservieren; Vorgänger v5.8.0, v5.7.0, v5.6.0); QS-preprint-de 0.8.0 (DOI zu reservieren; Vorgänger 0.7.0); QAM-paper 1.2.0 (DOI zu reservieren; Concept 24655029; Vorgänger 1.1.0) |
| `release/papers/physics-standalone.json` | 1.5.0: `pdf_name`, `source_archive`, `payload_dir` `release/physics-standalone-v1.5.0`, `tag` `physics-paper-v1.5.0`, `metadata` neue Datei, `new_version_of` 24685199; `deposition_id`, `version_doi` leer; `release_date` 2026-12-02 (vorläufig) |
| `release/zenodo/metadata_physics_standalone_1_5_0.json` | neu: erster Absatz wie 1.4.0, „New in 1.5.0“ (1)–(6), „Scope“; `isNewVersionOf` 24685199, `isVersionOf` 24539643, `isSupplementTo`/`references` Companion v5.9.0 (Platzhalter), `references` v5.8.0 (24685167), Concept-DOI, Artikel 0.8.0 (Platzhalter), QAM-Paper 1.2.0 (Platzhalter) und 1.1.0 (24685175); „Version DOI: to be reserved“; `publication_date` 2026-12-02 vorläufig |

Keine neue Zahl; kein offenes Problem ist geschlossen, kein Guard verbraucht. Annahme: v5-r05 führt wie die früheren Runden
R_glob = (0,1,1,1,1) und Γ_guard = (1,1,1,1,1) (Absatz „C6/T2 and the guards“ in Abschnitt 9); mit der Runde abgleichen.

## Platzhalter (vor der Reservierung bzw. nach ihr ersetzen)

- Metadaten: `10.5281/zenodo.RESERVE-COMPANION-V5.9.0` (isSupplementTo, references), `10.5281/zenodo.RESERVE-PREPRINT-DE-0.8.0` und
  `10.5281/zenodo.RESERVE-QAM-PAPER-1.2.0` (references). Zenodo nimmt sie nicht an: vor dem Reservierungsaufruf durch die reservierten DOIs
  ersetzen oder bis dahin entfernen. Namen mit den Metadaten von Artikel 0.8.0 und QAM-Paper 1.2.0 abgleichen.
- Text: `refs/references.tex` (QSC, QS-preprint-de, QAM-paper), `sections/09-open.tex`, `sections/B-reproduction.tex` und
  `sections/C-changes.tex` („Version DOI to be reserved“).
- `publication_date`/`release_date` 2026-12-02 vorläufig; `stamp` setzt das Datum.

## Geprüft (02.12.2026, Cloud-Container, tatsächliche Ausgaben)

- Probebau (3× `pdflatex` in einer Kopie unter `/tmp`): **75 Seiten**, 0 overfull, 0 undefinierte Verweise, keine doppelten Labels,
  keine Float-Warnung, 5 underfull. Entwurfs-PDF: `/mnt/project-files/release-v5-9-0-entwuerfe/One_Object_Three_Frames_1.5.0_Entwurf.pdf`.
- `tools/qs.py guards` auf allen Abschnitten und `refs/references.tex`: je „0 Kandidat(en)“.
- `python tools/paper_release.py check --paper physics-standalone`: „Result: ok“ (v1.5.0, Payload „not built yet“, „Deposition: not reserved“).
- Das getrackte `article.pdf` ist nicht neu gebaut (wie bei 1.4.0).

## Nächste Schritte (jeder Zenodo-Schritt nur mit ausdrücklicher Freigabe des Autors)

1. Probe-Build in der CI.
2. Platzhalter ersetzen oder entfernen; **Reservieren** (`stage=reserve`, `execute=true`, neue Version von 24685199), dann
   `stamp --deposition-id <id>`; DOIs von Companion v5.9.0, Artikel 0.8.0 und QAM-Paper 1.2.0 in `refs/references.tex`, `09-open`,
   `B-reproduction`, `C-changes` und Metadaten eintragen.
3. `build --final`, Payload committen, `check --final`.
4. **Upload**, Vorschau prüfen; **Veröffentlichen** zusammen mit oder nach Companion v5.9.0.
5. Release-Notiz, Tag `physics-paper-v1.5.0`, Wiki „Versionen und Quellen“, `AGENTS.md`, Übergabe, Register #17.
