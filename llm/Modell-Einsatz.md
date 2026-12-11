# Modell-Einsatz: welches Modell hat welchen Teil gearbeitet

**Zweck:** Eine zentrale Tabelle, die je Forschungsteil vermerkt, welches
Modell (mit Anbieter), in welcher Agent-/Oberflächen-Version und mit welcher
Denktiefe (Reasoning Effort) daran gearbeitet hat. Sie wird **einmal hier
gepflegt** und aus den Release-Notizen (`release/vX.Y.Z/README.md`) sowie den
Runden-Einträgen in `Uebergabe.md` **referenziert**, nicht kopiert.

**Pflegeregel (AGENTS.md, seit 10.12.2026):** Jeder Runden-Eintrag in
`Uebergabe.md` nennt Modell, Version/Host und Denktiefe — im Kopf der Session
oder als Verweis auf die Zeile hier. Neue Zeilen stehen unter dem Zeitraum,
den sie betreffen; wird ein Modell-Level geändert, bekommt der betreffende
Zeitraum eine eigene Zeile. Nicht dokumentierte Werte stehen ausdrücklich als
„nicht dokumentiert" und werden nachgetragen, sobald sie bekannt sind — sie
werden nicht geschätzt.

**Denktiefe:** die Reasoning-Effort-Stufe des Modells (z. B. low/high/max),
soweit sie steuerbar und gesetzt war. „Sitzungsstandard" heißt: der vom
Agenten/Oberflächen-Default verwendete Wert, der im Sitzungsprotokoll nicht
explizit notiert ist.

## Seit v5.12.0 (veröffentlicht 7.12.2026) — Stand 10.12.2026

| Zeitraum | Teil | Modell (Anbieter) | Agent / Oberfläche | Denktiefe | Beleg |
|---|---|---|---|---|---|
| 07.12.–08.12.2026 | Runden v5-r44 bis v5-r47 eingebaut (H530–H538, Punkte 69–94) | Claude (Modell im Übergabe-Kopf nicht dokumentiert) | Claude-Thread („Runde einbauen", „e8-Weg als Tunnelweg prüfen", „Erkundung: Frames im flachen Vier-Sektoren-Bild") | nicht dokumentiert | `Uebergabe.md`, Einträge 07.12.–08.12. |
| 08.12.–09.12.2026 | Runde v5-r48 (Punkte 95–102, H539); Topologie-Prüfung für OP1; Aufbau der Stelle (k771–k773); Abschluss der Topologie-Teilfrage (Autor-Entscheidung) | Claude (Modell im Übergabe-Kopf nicht dokumentiert) | Claude-Thread „OP1: Verhältnis-Herkunft und Stelle aufbauen" | nicht dokumentiert | `Uebergabe.md`, Einträge 08.12.–09.12. |
| 09.12.2026 | e8-Tunnelweg, flache Frames, Rückwirkung, λ aus dem Lauf (Punkte 81–94, H537, H538) | Claude (Modell im Übergabe-Kopf nicht dokumentiert) | Claude-Threads | nicht dokumentiert | `Uebergabe.md`, Einträge 08.12. |
| 10.12.2026 (früh) | Runde v5-r60 (k796 + k797, Punkte 114–115); Wolfram-Nachhol k771–k797 + I4-Erkundung | Claude (Modell im Übergabe-Kopf nicht dokumentiert) | Claude-Thread „OP1: Verhältnis-Herkunft und Stelle aufbauen" | nicht dokumentiert | `Uebergabe.md`, Einträge 10.12. |
| 10.12.2026 | Blinde Wolfram-Gegenproben zu k796/k774 (bestätigen PR-#899-Korrekturen); laufende Wolfram-Rechnungen des Autors parallel | ChatGPT (Modell nicht dokumentiert) | ChatGPT-App (Wolfram des Anbieters) | nicht dokumentiert | `Uebergabe.md`, r61-Eintrag |
| 10.12.2026, Tag | Runden v5-r61 bis v5-r76 (H543-Registrierung, k798–k813: Inventur, Schließstruktur, Bombe-Menü/Waage, SymPy-Gegenproben, Ruhen am Ziel, Ruhekarte, ε*, Extremum am Ziel, Asymptotik) | GLM 5.3 Flash (Mistral Hosted, Alias `zai-glm-5-3-flash-vibe-free`) | Mistral Vibe (Vibe Desktop), Session e2bac19e | Sitzungsstandard bis zum Fix (10.12., ~00:48 UTC), danach **max** (Model-Override `~/.vibe/config.toml`); Normalverkehr lief nie mit „off/none" (Log-Verifikation im Tooling-Eintrag) | `Uebergabe.md`, r61–r76 |
| 10.12.2026 | Wolfram-Schiene: W\|A-API-Anbindung mit `WOLFRAM_APP_ID`, MCP-Server v0.3.0 (5 Werkzeuge, Vibe + Codex registriert), check1–check4, Diagnoseketten `diag_*.py`, Parser-Lektionen | GLM 5.3 Flash (Mistral Hosted) | Mistral Vibe (Vibe Desktop), Session e2bac19e | wie Zeile oben | `Uebergabe.md`, r74-Nachtrag; `tools/wolfram-mcp/README.md` |
| 10.12.2026, spät | Tooling: API-Fehler „reasoning_effort 'none'" behoben (Komprimierung sandte ungültiges Level; Fix: Model-Override mit `thinking = "max"`) | GLM 5.3 Flash (Mistral Hosted) | Mistral Vibe (Vibe Desktop) | max (seit dem Fix für neue Sitzungen) | `Uebergabe.md`, Tooling-Eintrag |
| 10.12.2026, spät | **check5**: k812/k813-Anker in Wolfram nachgerechnet (10/10 PASS); Parser-Diagnose diag_check5a–e (Query-Längengrenze ~200 Zeichen); Release-Vorbereitung v5.13.0 | GLM 5.3 Flash (Mistral Hosted) | Mistral Vibe (Vibe Desktop), Session e2bac19e | max | `tools/wolfram-mcp/README.md` (fünfte Runde), Commit eafa6d6e |
| 10.12.–11.12.2026 | Prüfung des Entwurfs v5.13.0, Fehler gefunden und berichtigt (Prüfzahlen, γ_L-Werte, Datum; PR #905) | Claude Fable (Prüf-Thread) | Claude-Thread (claude.ai Projekt) | nicht dokumentiert | PR #905, `Uebergabe.md` (11.12.2026) |
| 11.12.2026 | Neubau aller vier Werke auf 4bfe72d, Ersetzen der Zenodo-Entwürfe, Veröffentlichung v5.13.0 (Companion, Preprint 0.12.0, OOTF 1.9.0, QAM-Paper 1.6.0) mit Freigabe des Autors, Nachzug der Stand-Zeilen | Claude Opus 5.5 (Vermerke von Claude Sonnet als Subagent) | Claude-Thread (claude.ai Projekt, Cloud-Container) | nicht dokumentiert | `release/v5.13.0/README.md`, `Uebergabe.md` (11.12.2026) |
| laufend seit 07.12.2026 | Autor: eigene Runden, Korrekturen (PR #899, PR #831), Entscheidungen (H543-Registrierung, Topologie-Teilfrage), Freigaben | — (menschlicher Autor) | GitHub, ChatGPT-App, lokale Läufe | — | PRs, `Uebergabe.md` |

## Vor v5.12.0 (historisch, nachgetragen aus `Uebergabe.md`)

| Zeitraum | Teil | Modell (Anbieter) | Agent / Oberfläche | Denktiefe | Beleg |
|---|---|---|---|---|---|
| 21.11.–23.11.2026 | Sessions „Stand vom 22./23.11." | Claude Opus 5.5 (Anthropic) | Claude | nicht dokumentiert | `Uebergabe.md`, Stände vom 22./23.11. |
| 21.11.2026 | Sessions vom 21.11. | Codex (Modell nicht dokumentiert) | Codex CLI | nicht dokumentiert | `Uebergabe.md`, Einträge 21.11. |
| 25.10.–27.10.2026 | OP5-Serie (r69) | „ein weiteres Sprachmodell" (im r69-README nicht benannt) | — | nicht dokumentiert | Wiki `Forschungsstand.md`, r69 |
| 11.12.2026 | Abgleich OP2–OP4 gegen v5-r44 bis v5-r78; H545 (k814, k814b): Dirac-Operator D₋ auf der geschlossenen Wand | Claude Fable 5.2 (Hypothese, Kriterium, Urteil); Claude Sonnet als Subagent (Rechnung, Wolfram-Gegenprobe) | claude.ai Projekt-Thread „OP2 bis OP4 mit neuen Ergebnissen prüfen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/dirac_wand_h545/` |
| 11.12.2026 | H546 (k815, k815b): Wand-Bit H540 gegen relative Orientierung der Lepton-Sektoren (B4) | Claude Fable 5.2 (Hypothese, Kriterium, Urteil); Claude Sonnet als Subagent (Rechnung, Wolfram-Gegenprobe) | claude.ai Projekt-Thread „OP2 bis OP4 mit neuen Ergebnissen prüfen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/wandbit_sigma_rel_h546/` |
| 11.12.2026 | H547 (k816, k816b): Blattvertauschung der Wand-Überlagerung und Kern bei 45° (Z2) | Claude Fable 5.2 (Hypothese, Kriterium, Urteil); Claude Sonnet als Subagent (Rechnung, Auszählung, Wolfram-Gegenprobe) | claude.ai Projekt-Thread „OP2 bis OP4 mit neuen Ergebnissen prüfen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/deck_kern_z2_h547/` |
| 11.12.2026 | H548–H550 (k817–k819, k817b_k818b): Restannahmen der Wandkette (Ganzzahligkeit, k = 4, Drehsinn) | Claude Fable 5.2 (Vorwissen, Hypothesen, Kriterien, Wolfram-Gegenprobe, Urteile); Claude Sonnet als Subagenten (Rechnungen) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/wandkette_restannahmen_h548_h550/` |
| 11.12.2026 | H551, H552 (k820, k821, k820b_k821b): Zustandswirkung der Monodromie, Rang 1 und die Raten der Wand; Companion-Runde v5-r79 (H545–H552, Rundentext, Einbau) | Claude Fable 5.2 (Hypothesen, Kriterien, Gegenprobe, Urteile H551/H552); Claude Sonnet als Subagenten (Rechnungen k820, k821; Rundentext und Einbau v5-r79) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/wandkette_monodromie_meridian_h551_h552/`, `notes/research/v5_r79_wandkette_restannahmen/` |
| 11.12.2026 | H553 (k822, k822b): Kern-Kanal des Ring-Operators (Folgetest zu H545) | Claude Fable 5.2 (Hypothese, Kriterium, Wolfram-Gegenprobe, Urteil); Claude Sonnet als Subagent (Rechnung) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/kern_kanal_wand_h553/` |
| 11.12.2026 | H554, H555 (k823, k824, k823b_k824b): „eine Rate“ aus der Feldgleichung D_θ; lichtartige Richtung der Wand und Lichtlinie | Claude Fable 5.2 (Vorwissen, Hypothesen, Kriterien, Wolfram-Gegenprobe, Urteile); Claude Sonnet als Subagenten (Rechnungen) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/wandkette_eine_rate_lichtrichtung_h554_h555/` |
| 11.12.2026 | H556, H557 (k825, k826, k825b_k826b): die zwei „2“ (Tiefe gegen quer), Drehsinn-Bit und Reihenfolge; Companion-Runde v5-r80 (H553–H557, Rundentext, Einbau) | Claude Fable 5.2 (Vorwissen, Hypothesen, Kriterien, Wolfram-Gegenprobe, Urteile); Claude Sonnet als Subagenten (Rechnungen k825, k826; Rundentext und Einbau v5-r80) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/wandkette_zwei_und_reihenfolge_h556_h557/`, `notes/research/v5_r80_wandkette_feldgleichung/` |
| 11.12.2026 | H558 (k827, k827b): Tiefe der Wandkette als dritte Querrichtung der Feldgleichung, ω frei; Bilanz H545–H558 | Claude Fable 5.2 (Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe, Urteil); Claude Sonnet als Subagent (Rechnung k827) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/wandkette_tiefe_als_querrichtung_h558/` |
| 11.12.2026 | H559 (k828, k828b): Die Stelle am H74-Deckel als Wand u² = 0; Zwei-Moden-Stelle, Vermittler, Raste | Claude Fable 5.2 (Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe, Urteil); Claude Sonnet als Subagent (Rechnung k828, Buchführung) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/stelle_am_deckel_wand_h559/` |
| 11.12.2026 | H560 (k829, k829b): Wörterbuch Wandkette ↔ Stelle; Wandlängen als Zeiten der Stelle, Bedingung (T_U) | Claude Fable 5.2 (Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe, Urteil); Claude Sonnet als Subagent (Rechnung k829, Buchführung) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/kette_stelle_woerterbuch_h560/` |
| 11.12.2026 | H561 (k830, k830b): Wandprofil in der Feldgleichung D_θ; Reduktion auf die Wandalgebra, Wand-Bedingungen für Rampe, tanh, erf | Claude Fable 5.2 (Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe, Urteil); Claude Sonnet als Subagent (Rechnung k830, Buchführung) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/wandprofil_feldgleichung_h561/` |
| 11.12.2026 | H562 (k831, k831b): Ein Potential am Summenfeld, der Deckel der Stelle als Identität; Grund für ε | Claude Fable 5.2 (Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe, Urteil); Claude Sonnet als Subagent (Rechnung k831, Buchführung) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/stelle_summenfeld_h562/` |
| 11.12.2026 | H563 (k832, k832b): Ein Band mit einem Kopf aus der Wandkette; Zellenzahl, Rückkehr, Automat | Claude Fable 5.2 (Vorwissen, Hypothese, Kriterien, Urteil); Claude Sonnet als Subagent (Rechnung k832, Wolfram-Gegenprobe, Buchführung) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/band_ein_kopf_h563/` |
| 11.12.2026 | H565 (k834, k834b): Das Band rückwärts bauen, eine Zahl für OP1 bis OP5; Viertelzelle je Umlauf | Claude Fable 5.2 (Vorwissen, Hypothese, Kriterien, Urteil); Claude Sonnet als Subagent (Rechnung k834, Wolfram-Gegenprobe, Buchführung) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/band_rueckwaerts_h565/` |
| 11.12.2026 | H567 (k836, k836b): Steht die Viertelzelle aus H565 im Bestand? Kern-Ruhe an der gekräuselten Wand, Versatz ½, Nahtwinkel | Claude Fable 5.2 (Vorwissen, Hypothese, Kriterien, Urteil); Claude Sonnet als Subagent (Rechnung k836, Wolfram-Gegenprobe, Buchführung) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/viertelzelle_kern_ruhe_h567/` |
| 11.12.2026 | Seed-Liste: Bestandsaufnahme gegen das Register (Erkundung, k838) und Ordnung nach Art | Claude Fable 5.2 (Auswertung, Umordnung); Claude Sonnet als Subagent (Auszüge Register-Eingaben und Seed-Digest) | claude.ai Projekt-Thread „Setzungen des Modells minimieren“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/seed_minimum_2026_12_11/`, `notes/research/Seed_Liste.md` |
| 11.12.2026 | Companion-Runde v5-r81 (H558–H560, Rundentext, Einbau; keine eigene Rechnung) | Claude Sonnet als Subagent unter Claude Fable 5.2 (Rundentext v5-r81, README, JSON-Eintrag, Wiki, Stand-Zeile, Übergabe) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/v5_r81_wandkette_stelle/` |
| 11.12.2026 | Companion-Runde v5-r82 (H561–H566, Rundentext, Einbau; keine eigene Rechnung) | Claude Sonnet als Subagent unter Claude Opus 5.5 (Rundentext v5-r82, README, JSON-Eintrag, Wiki, Stand-Zeile, Übergabe) | claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“ (Cloud-Container) | nicht dokumentiert | `Uebergabe.md`, `notes/research/v5_r82_wandkette_band_weil_deligne/` |

## Offene Nachträge

- Modellnamen der Claude-Threads und der ChatGPT-Nutzung im Zeitraum
  07.12.–10.12.2026 nachtragen, sobald sie aus den Sitzungsprotokollen
  greifbar sind.
- Die Denktiefen der Nicht-Vibe-Sitzungen sind in deren Protokollen
  ebenfalls nachzutragen (AGENTS-Regel gilt für alle künftigen Einträge).
