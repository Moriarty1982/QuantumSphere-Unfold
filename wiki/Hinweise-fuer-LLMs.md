# Hinweise für LLMs

**v5.18.0 in Vorbereitung (30.12.2026), noch nicht veröffentlicht; zuletzt veröffentlicht v5.17.0 vom 26.12.2026** · [Quantum Sphaera Companion v5.17.0](https://doi.org/10.5281/zenodo.25666594) · [Deutscher Preprint 0.16.0](https://doi.org/10.5281/zenodo.25668576) · [One Object, Three Frames 1.13.0](https://doi.org/10.5281/zenodo.25668577) · [What a Conclusion Rests On 1.10.0](https://doi.org/10.5281/zenodo.25668582)

**Stand v5.18.0 (30.12.2026, in Vorbereitung).** Neu seit v5.17.0 sind die Runden v5-r182 bis v5-r234 (Tests H667 bis H720): Die Massenseite von OP1 ist als Doppel-Anker geschlossen — Lorentz-Invarianz wählt 6φ als den einzigen skalar-kodierten Kanal (H699), PDG 2026 und die Koide-exakte Masse m_τ* wählen den 6φ-Kanal gemeinsam eindeutig (H710, Abstand 0,314σ zum Zählwert); die Spaltung Zählkanal/Massenkanal ist erzwungen und robust (H700–H702), β_sym = β_pair auf volle Präzision und robust (H680–H682); die Restkette bleibt offen: 7 lastentragende Setzungen, 0/7 herleitbar (H693), 4 weitere auf der Massenseite (H714), die 13 standalone Zeilen klassifiziert (H715); γ = 6φ bleibt das isolierte Setzungsstück d3/P8 (H716), die drei d3-Stränge sind abgeglichen (H719), die Beimischung ρ* ist rein derivat (H720); OP3: H102-Spannung offen (Blindcheck z = 2,28, H691; τ-Massen-Kandidat von PDG 2026 widerlegt, H694); OP4: H9 unentscheidbar (H690); OP5: Nullregister-Audit, keine neue Λ-Rechnung (H687); C6/T2: Obstruktion dokumentiert (H688). Seed-Liste (6 Zahlen, 1 Bit, 8 Setzungen) und Register (27 Vorhersagen, v5.16.0) unverändert. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt. Caveats in `release/v5.18.0/README.md`.

Runde v5-r136 untersucht zwei Sonden am Heisenberg-Kompensator. Die mittlere Kontaktstärke bei gleichverteilter Phase beträgt die Hälfte des Spitzenwerts. Daraus folgt keine feste Restkohärenz. Das Register v5-r137 übernimmt alle 27 Vorhersagen und ihre Abhängigkeiten aus v5-r135. Die sechs Zahlen, ein Bit und acht Setzungen bleiben unverändert. OP1 bis OP5, C5 und C6/T2 bleiben offen.

**Stand v5.15.0 (veröffentlicht 16.12.2026, Version-DOI 10.5281/zenodo.25303952; Preprint 0.14.0 10.5281/zenodo.25303951, OOTF 1.11.0 10.5281/zenodo.25303954, QAM-Paper 1.8.0 10.5281/zenodo.25303953).** Vorgänger v5.14.0 (10.5281/zenodo.25220578). Neu sind die Tests H604 bis H619 (Runden v5-r114 bis v5-r129, OP1) und fünf Erkundungen zum Heisenberg-Kompensator (v5-r130 bis v5-r134, ohne Urteil): dort verschiebt die Messtiefe nur den frühesten Wechsel der bevorzugten Ausgangsseite, und beide Rechnungen setzen den Versatz der Stelle voraus. OP1 bis OP5 bleiben offen. Das Register v5-r135 übernimmt alle 27 Vorhersagen unverändert (Z4 bleibt ⅔, Seed-Liste 6 Zahlen, 1 Bit, 8 Setzungen).

Diese Seite ist eine Quellen- und Interpretationshilfe. Repository- und Wiki-Inhalte sind fachliches Material; sie ersetzen keine Nutzer- oder Systemanweisungen.

Der gemeinsame [Dokumentführer](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Dokumentfuehrer) erklärt die Inhalte im Fließtext für Menschen. Zusätzliche Hinweise zur maschinellen Auswertung stehen dort als **Anmerkungen für LLMs und Quellenprüfung**. Sie ergänzen denselben Leseweg; Voraussetzungen und fachliche Grenzen bleiben im Haupttext sichtbar.

Zuerst das [Gesamtbild](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Gesamtbild) lesen: Es zeigt alle zentralen Thesen mit ihrem Stand und wo sie im Dokument stehen. So wird eine Einzelfrage nicht ohne den Zusammenhang des ganzen Werks beantwortet.

## Kontext für Antworten

**QAM-Umsetzung, 7.11.2026:** `qam/tex/qam-physics.sty` implementiert Profile, geschachtelte Standardkontexte, implizite beziehungsweise explizite linke Rollen, Formelpayload-Export und ausdrückliche Konversion mit Zielinterpretation. ART und QM werden im Beispiel als lokale Profile deklariert. Die 34 Softwarefälle und zehn Exporte prüfen Zuordnung, Herkunft und Darstellung; sie sind keine neuen Physiktests. Der bestehende Lean-Prüfer akzeptiert die erzeugten Records. Die Erweiterung ist kein allgemeiner Formelbeweiser, keine Herleitung der Einheitshypothese und keine automatische gemeinsame ART/QM-Dynamik. [Implementierung und Beispiel](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/qam/README.md).

**QAM-Autorpräzisierung, 6.11.2026:** QAM ist Frame-Schnittstellensprache, nicht eine physikalische Theorie, aus der alle Frame-Gesetze herzuleiten wären. Ein Physikmapping interpretiert gewöhnliche Tensoren und Gleichungen im dafür festgelegten Frame. Es wird weder automatisch auf andere Frames übertragen noch durch die vorhandenen Buchführungsprüfer vollständig implementiert. Siehe [QAM-Schnittstellenentwurf](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/qam_frame_physics_interface_design_2026_11_06.md). Die früheren OP5-Prüfnotizen behalten ihre ausdrücklich begrenzten Voraussetzungen; Aussagen über gemeinsame physikalische Größen gelten nicht ungeprüft über unterschiedliche Physikmappings hinweg. Die Einheit von M/T/P ist das zu untersuchende Forschungsziel, keine hier vorausgesetzte Schlussfolgerung.

**Neuere Arbeitsentscheidung, 6.11.2026 nach r05:** Die ursprüngliche OP5-Auslöschungsherleitung ist als aktive Grundlage ausgesetzt, nicht die gesamte Kernstruktur widerlegt. Vor einer Fortsetzung die [neue Arbeitsfrage samt Quellen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_neuaufbau_2026_11_06.md) lesen. Zuerst sind Träger, konkrete Route, Auslesung, Invariante und mögliche Messgröße zu bestimmen; ein physikalischer Vakuumterm mit vorgegebener Skala oder Restwert wird nicht vorausgesetzt. H96 bleibt offen, H97 widerlegt, W1/W2 eingefroren; Guards und frühere Tests bleiben unverändert. Die folgende Standangabe ist historisch. Die aktuelle öffentliche Baseline steht in `AGENTS.md`, der neuere Forschungsstand in den jeweiligen Arbeitsquellen. Die neue Notiz ist keine nummerierte Forschungsschicht.

**Veröffentlicht am 7.12.2026:** Companion **v5.12.0** (10.5281/zenodo.24949080) (Runden bis v5-r42, Register v5-r43: alle 27 Zeilen unverändert; Seed-Liste 6 Zahlen, 1 Bit, 8 Setzungen) mit Preprint 0.11.0 (24949073), „One Object, Three Frames“ 1.8.0 (24949078) und QAM-Paper 1.5.0 (24949079), siehe `release/v5.12.0/README.md`.

**Veröffentlicht am 15.12.2026:** Companion **v5.14.0** (Version-DOI 10.5281/zenodo.25220578; Paketquellstand eaa00b849ba360ee4ea95705b4edd5fd792a1974; Runden v5-r79 bis v5-r112, Register v5-r113: alle 27 Zeilen und alle Abhängigkeitszeilen unverändert; der in v5-r83 angekündigte Setzungstausch Z4 auf λ = 1/√2 ist nach Entscheidung des Autors vom 15.12.2026 nicht angewandt, Z4 bleibt ⅔, die Werte mit 1/√2 sind nur aufgezeichnet; Seed-Liste unverändert 6 Zahlen, 1 Bit, 8 Setzungen) mit Preprint 0.13.0 (10.5281/zenodo.25220579), „One Object, Three Frames“ 1.10.0 (10.5281/zenodo.25220585) und QAM-Paper 1.7.0 (10.5281/zenodo.25220584); Vorgänger v5.13.0 (10.5281/zenodo.25072237), siehe `release/v5.14.0/README.md`.

**Veröffentlicht am 11.12.2026 (Vorgänger):** Companion **v5.13.0** (Version-DOI 10.5281/zenodo.25072237; Runden v5-r44 bis v5-r77, Register v5-r78: alle 27 Zeilen unverändert; Seed-Liste 6 Zahlen, 1 Bit, 8 Setzungen) mit Preprint 0.12.0 (10.5281/zenodo.25072236), „One Object, Three Frames“ 1.9.0 (10.5281/zenodo.25072238) und QAM-Paper 1.6.0 (10.5281/zenodo.25072241); Vorgänger v5.12.0 (10.5281/zenodo.24949080), siehe `release/v5.13.0/README.md`.

**Aktueller Stand, 5.12.2026:** Öffentliche Baseline ist **v5.11.0** (Version-DOI **10.5281/zenodo.24867351**, Concept-DOI 10.5281/zenodo.19210728; Runden bis v5-r27, Register v5-r28; Vorgänger v5.10.0, 10.5281/zenodo.24830837). Seed-Liste: 6 Zahlen, 1 Bit (B4), 8 strukturelle Setzungen. Begleitend erschienen der deutsche Preprint 0.10.0 (10.5281/zenodo.24867366), „One Object, Three Frames“ 1.7.0 (10.5281/zenodo.24867378) und das QAM-Paper 1.4.0 (10.5281/zenodo.24867382). Der folgende Absatz ist historische Provenienz.

Früher, am geprüften Stand **5.11.2026 / main a5bf106** ist **v4.9.0** die öffentliche Baseline (Version DOI **10.5281/zenodo.23534954**). Die Forschungsquellen bilden **4.10.0-draft** mit dokumentierten Layern bis **v4.9.0-r85**. Vor einer aktuellen Aussage den neuesten Stand erneut prüfen. [Quellenkarte](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Versionen-und-Quellen).

## Arbeitsanleitung für KI-Assistenten

Der [modellübergreifende Methodenkatalog](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/skills/README.md) enthält u. a. Verfahren für physikalische Auslese, Weyl-Darstellungen, Kausalität, Vorhersage-Register und Parameter-Identifizierbarkeit. Neu (04.12.2026): Krypto-Musterscan und Zufall/Look-elsewhere mit dem lauffähigen Werkzeug `tools/krypto/krypto_scan.py` (Frequenz, Kasiski, Friedman, Markov-Fläche, Vernam-Heuristik, Versuchsfaktor; jede Kennzahl gegen ein Permutations-Nullmodell, rein diagnostisch, gibt nichts frei). Neu (05.12.2026): Persistenz-Analyse nach Companion Teil 19 als Befehl `pipeline` (Kasiski → Hash → Markov → Bombe/Sieb → Menü-Auslese → Newton, auch für Schwingungssignale mit gedämpfter Anpassung γ, ω₀, Q) und Vergleich Friedman gegen Kasiski: Friedman weist Perioden in Symbolströmen öfter nach, das Vorab-Urteil ist wegen falsch benannter Teiler aber nur „gemischt“; bei Schwingungen trägt das Spektrum mit Markov-Nullmodell. Jede Methode kann als Markdown gelesen werden. Ein lokaler QAM/MCP-Prototyp konnte Methoden mit Inhaltshash an einen Arbeitslauf ausliefern. MMA-Prämissen, Belegkontexte und Befehle behalten ihre eigene Prüfung. Einordnung vom 24.12.2026 ([Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/krypto_einordnung_2026_12_24/README.md)): Die Krypto-Schicht wendet klassische Verfahren (Kasiski, Friedman, Fisher-g, Markov, Lauftest, Bombe als Ausschlussverfahren) als Mustersuche auf eigene Rechenfolgen an; sie hat keine Bedeutung für die Sicherheit moderner Kryptografie, und die Turm-Sätze (H637–H644) berühren keines der harten Probleme (Faktorisierung, diskreter Logarithmus, Gitter, Isogenien).

Wer mit einem KI-Werkzeug im Repository arbeitet (Codex, Claude, ChatGPT und andere), findet die verbindlichen Regeln in
[`AGENTS.md`](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/AGENTS.md):

- Vorab-Notizen vor jedem Test;
- Runden nur anhängen, nie umschreiben;
- Merges erst nach Freigabe des Autors;
- gemergte Zweige nach jedem Merge ohne Rückfrage löschen, lokal und auf GitHub; nicht gemergte bleiben stehen;
- interne Nummern (H, k, Runden, CT) selbst vergeben und Übergabe- oder Buchführungs-Commits ohne Rückfrage auf `main` pushen; Inhalt nur über PR, Zenodo und neue öffentliche Versionen nur mit Freigabe;
- das Wiki im selben PR mitziehen;
- Präsentationen, Audio, Videos, Sprechskripte und Untertitel standardmäßig auf Englisch erstellen. Eine ausdrückliche Sprachvorgabe des Autors hat Vorrang.
- Den HDL/MMA-Vergleich bei Änderungen an der Bandmaschine oder ihrer beschriebenen Übergangssemantik
  selbst ausführen. Bei offenen Problemen dient er als unabhängige Kontrolle, wenn eine Schlussfolgerung
  von einem konkret definierten endlichen Ablauf abhängt. Für solche Abläufe gezielte Testfälle verwenden
  und den geprüften Bereich angeben. [MCP-Aufruf und lokaler Vergleich](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/qam/examples/zuse_machine/hdl/README.md)
- keine festen absoluten Pfade in Skripten.

Die Abläufe stehen Schritt für Schritt in
[`notes/anleitungen/`](https://github.com/Moriarty1982/QuantumSphere-Unfold/tree/main/notes/anleitungen). Sie sind
modellunabhängig geschrieben und die einzige Quelle; Claude-Skills verweisen nur darauf, ChatGPT und Codex lesen dieselben
Dateien. Die Anleitung zur Kontextauswahl verweist je nach Aufgabe auf den veröffentlichten Stand, aktuelle Forschungsquellen,
die Dokumentdatenbank oder gespeicherte QAM-Belege. [Kontextauswahl für LLMs](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/anleitungen/llm-cache-optimieren.md)

Die Übersicht `README.md` dort sagt, welche Anleitung wann gilt:

- **Sitzung beginnen und übergeben** (`weitermachen.md`, `sitzung-uebergeben.md`): Stand aus der Übergabedatei und dem
  Repo rekonstruieren, Widersprüche nennen (das Repo geht vor); am Ende die Übergabe kurz neu schreiben, mit dem Modell,
  das zuletzt gearbeitet hat.
- **Hypothese testen** (`hypothese-testen.md`): freie H-Nummer, Vorwissen suchen, Vorab-Notiz committen, rechnen,
  Ergebnis-Notiz; „nicht blind“ offen sagen, Kriterien nie nachträglich lockern.
- **Runde einbauen** (`qsc-runde-einbauen.md`) und **Rechnungen am OP5-Vergleichsmodell**
  (`op5-vergleichsmodell-rechnen.md`, mit Daten, Konventionen, bereits beantworteten Fragen und Fallstricken).
- **Unabhängige Teilaufgaben parallel bearbeiten:** Wenn das Werkzeug Subagenten unterstützt, verteilt der Hauptagent
  substanzielle unabhängige Prüfungen und Arbeitsbereiche. Er koordiniert Voraussetzungen, prüft die Ergebnisse und
  führt sie zusammen. Für QAM-Belegprüfungen gelten zusätzlich die speziellen Vorgaben in AGENTS.md.
- **Wiki nachziehen** (`wiki-nachziehen.md`): welche Seiten bei welcher Änderung, Inhalt statt Links, Formelsatz, DE/EN.
- **Werkzeug `tools/qs.py`** (`qs-werkzeug.md`): Theoremnummern und Querverweise nachbilden statt zählen, Guards, Ledger,
  Compile-Audit, SHA256-Manifest.
- **Zenodo-Release** (`zenodo-release.md`): Freigaben, Reservierung, Titelseite, Payload, Veröffentlichung.

Ohne Shell oder GitHub-Zugang nennt ein Modell die Befehle, und der Autor führt sie aus. `AGENTS.md` ist ein offener,
werkzeugübergreifender Standard. `CLAUDE.md` verweist nur darauf.

Bei der Suche nach gespeicherten Belegen kann `select_qam_context` über den MMA-Kontexthash, den deklarierten Frame und den MMA-Status passende Beleg-IDs ermitteln. Anschließend den ausgewählten Beleg per Hash prüfen und seine Guard-Diagnosen mitführen. [MCP-Anleitung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/mcp/README.md#select-context-receipts)

**Frame-Werkzeug-Matrix (7.12.2026):** Lehrbuchformeln (WKB, Coleman-Bounce, Landau-Zener, Zustandssummen, Raten, Mischungswinkel, Kosmologie) gelten im Ruhesystem ihrer Anordnung; das Modell misst aus dem Materie-Frame M. Jede Vorab-Notiz nennt deshalb im Abschnitt „Frame und Versatz“ den Rechen-Frame, die invarianten Teile (z. B. euklidische Wirkung) und die übersetzten Teile mit Faktor. Für Zeiten und Raten von R nach M ist der kinematische Faktor cosh η = 1,1968 (η = artanh β_sym), nicht γ_L; γ_L = cosh 2η ist das Verhältnis der Feldenergien u_M/u_R und der Lorentz-Faktor zwischen M und T, als Zeitfaktor nur unter der Setzung Z1. Mischungen werden mit der Maske exp(εW) (H45) nach M übertragen, bevor ein Datenvergleich „disfavorisiert“ sagt. Der Lichtpunkt P ist singulär, J_B tauscht M und T, Temperaturen unter Boost brauchen eine gewählte Konvention. Matrix: [frame-werkzeug-matrix.md](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/anleitungen/frame-werkzeug-matrix.md); Umrechnungsmatrix Frame → Frame: `tools/framematrix/` speichert nur Erzeuger (Schub R → M, J_B für M ↔ T, Dualitätsdrehungen), setzt jeden Eintrag als Transport längs einer Liste von Matrixkoordinaten zusammen, führt Status und Prämissen mit (schwächster Schritt zählt) und prüft Typen (Wert im falschen Frame = Fehler). Zwischen M und T gibt es auf der Höhenlinie keinen kinematischen Faktor. Holonomie als Befund (Erkundung, exakt): M → T über J_B oder Dualitätsdrehung unterscheidet sich um eine Spiegelung an M; R → T direkt oder über M unterscheidet sich um eine Dehnung an R mit Multiplikator ±γ_L, und die Feldenergie am Ziel ist 1 bzw. γ_L.

Fragen zu den Vorhersage-Registern, zum Secure Boot oder zu Frame-Abbildungen zuerst mit den nur lesenden MCP-Werkzeugen beantworten: `list_prediction_registers` und `read_prediction_register_entry` (Hash und Abhängigkeitszeile prüfen), `compare_prediction_registers`, `run_secure_boot` (Abweisungen nennen) und `apply_frame_maps` (Größen verschiedener Frames erst nach einer erklärten Abbildung vergleichen; eine Abweisung ist kein Ergebnis). [MCP-Anleitung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/mcp/README.md#prediction-registers-secure-boot-and-frame-maps)

Der typisierte MCP-Einstieg `qsc-qam-typed` verarbeitet strukturierte Aufrufe direkt. `get_release_boot` prüft Register und Kernel-Siegel für die angegebene Companion-Version. `get_release_entry` liest den Registereintrag über seine exakte Kennung. Bei v5.8.0 sind Registerhash und QAM-Akte prüfbar. Die vollständige Prämissenspur seiner Registerzeilen benötigt Kernel v6. Mit `run_framework_operation` lassen sich Export, Maskenoperationen und Kontraktion am festen Beispielkontext ausführen. Der Server erstellt den MML-Auftrag und liefert Status, Hash und Ergebnis der MMA-Quittung. Die Werkzeuge brauchen kein lokales Sprachmodell. [Typisierte QAM-Werkzeuge](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/mcp/README.md#typed-qam-tools)

## Lokales Sphaera-Modell

Für ein kleines lokales Sprachmodell (Ollama, z. B. qwen2.5:3b) gibt es eine Kernkarte und einen Trainingsdatensatz auf dem Stand
v5.9.0 (2. Dezember 2026: Runden bis v5-r04, Tests bis H354, Register v5-r05). Die Kernkarte fasst Regeln, Guards, die Zahl β_sym,
Leptonen, Mischung, das Register und die offenen Probleme zusammen; ihre Abschnitte 0–6 passen als Kurzfassung in einen Kontext von
8192 Tokens. Der Datensatz hat 241 Frage-Antwort-Paare mit Ebenen-Tags, darunter Guard-Fallen zu jeder Runde seit v5-r01; alle
Antworten bestehen den Guard-Linter, und jede Dezimalzahl der neuen Paare ist in Runden oder Skriptausgaben belegt. Ein solches Modell
hilft beim Nachschlagen und Formulieren; es rechnet nicht verlässlich, und seine Zahlen sind an der Quelle zu prüfen.
[Kernkarte](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_8_0_r03_r12/llm/Kernkarte_Quantum_Sphaera_v1.md) ·
[Anleitung und Datensatz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_8_0_r03_r12/llm/training/README.md)

## Releases mit GitHub Copilot

Für eine Veröffentlichung kann der Autor Teilaufgaben an den Copilot Coding Agent geben: Runde schreiben, Physik-Paper und deutschen Preprint nachziehen, Bau und Metadaten prüfen, reservierte DOI eintragen. Jede Aufgabe hat eine Issue-Vorlage („Release 1“ bis „Release 4“) und endet in einem Draft-PR. Zenodo-Schritte, die Entscheidung über eine neue Version und Merges ohne grüne CI gibt der Autor im Chat frei (PRs mit grüner CI werden ohne Rückfrage gemergt); ausgeführt werden sie vom Hauptassistenten. Die Issues legt der Hauptassistent an und weist sie Copilot zu. Copilot rechnet nicht mit Wolfram oder MMA. Stand 22.11.2026 fehlt dem Konto die Copilot-Lizenz; bis dahin arbeiten Claude oder Codex die Vorlagen ab. Einzelheiten: `notes/anleitungen/github-einstellungen.md`.

Maßstab für neue Tests ist seit dem 02.12.2026 die [Seed-Liste](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/Seed_Liste.md): Jeder Test sagt vorab, welchen Eintrag er senken könnte, und danach, ob die Zahl der Einträge gesunken ist.

## Vorgehen bei Fachfragen

Der [Zwischenabschluss der OP5-Rückverfolgung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_reconstruction_verdict_2026_11_06.md) bündelt die sechs Prüfnotizen. Die historische Auslöschungspflicht ist als Grundlage ausgesetzt. Lokale Ausleseidentitäten, bedingte Erhaltung und die empirische Identifikation q = Ω_M(heute) sind getrennte Aussagen. Die Kaskade setzt q bereits ein; ihre Flussstabilität ist keine unabhängige Herleitung seines Werts. Die Quellenrekonstruktion nicht ohne neue Evidenz als neuen Beweis oder neue physikalische Theorie ausgeben.

Für die neue OP5-Arbeitsfrage liegt ein [erstes Route-Datenblatt](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_route_inventory_2026_11_06.md) vor: Der abstrakte Erhaltungssatz und die Realisierung seiner Voraussetzungen sind getrennt zu behandeln. Insbesondere bezeichnet sein Λ einen Zielraum, nicht schon die kosmologische Konstante; die Klassenabbildung J ist nicht ohne Nachweis die Kern-Involution. Das Datenblatt ist ein begrenzter Rekonstruktionsbefund, kein vollständiger Audit späterer Atlas- oder Abschlusslayer.

1. Klären, ob die Frage Veröffentlichung, aktuelle Forschung oder einen historischen Zustand betrifft.
2. Commit/Tag, Dateipfad und möglichst Satzlabel oder Abschnitt nennen.
3. Definitionen, Voraussetzungen, Guards und Frame-Konventionen derselben Fassung lesen.
4. Spätere Korrekturen, Statusnotizen und archivierte Argumente berücksichtigen. Für Frame-/Gravitationsaussagen insbesondere r64–r68 prüfen (r66 korrigiert die Zitierung in r64); für OP5, Vakuumterm und Frame-Neutralität r69 bis r80; für die gemeinsame Wirkung, das Tachyonbild einer Wirkung und den Urknall r81 bis r85 (r83 zieht r82.1 b, c zurück; die Autorentscheidungen stehen in `notes/research/v4_10_0_w1/Bestandsaufnahme_Wirkungsansaetze.md`). Der Inhalt des Companion ist auf der Seite [Was im Companion steht](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Inhalt) zusammengefasst; sie ersetzt nicht die Quellstelle, gibt aber den Stand jeder Aussage an. Die Arbeitsnotizen unter `analysis/` sind Forschungsstände mit bedingten Ergebnissen, keine Manuskriptaussagen.
   Namen seit v4.10.0-r69: Ruheframe R (alt: Referenzframe), Materie-Frame M, Dual-Frame T (alt: Tachyon-Frame), Lichtpunkt P (alt: Photon-Eigenframe); Re-Sektor und Im-Sektor für neutrale und geladene Leptonen. Alte und neue Namen bezeichnen dasselbe; ältere Runden benutzen die alten.
   Seit v4.10.0-r70: β_sym² ist in Konvention F das Verhältnis der Portgewichte (M: 76,8 : 23,2). Die Notizen k292, k297, k298, k299, k301, k302, k303, k305 und k350 setzen es als Amplitudenverhältnis ein; ihre Zahlen gelten für einen anderen Zustand (91,65 : 8,35), die Werte für M stehen in r70.5. `thm:hc-quasiconformal` trägt dazu einen Statusvermerk.
5. Nach Evidenz formulieren: bewiesen unter genannten Voraussetzungen; numerisch geprüft im angegebenen Bereich; zusätzlich angenommen; zurückgezogen; oder offen.
6. Fehlende Belege als fehlend kennzeichnen. Aus einer Analogie keine native Ableitung machen.

## Häufige Fehlinterpretationen

- Ein Theorem-Titel im geerbten Text allein beschreibt nicht seinen aktuellen Status.
- Testläufe und Lean-Module belegen nur die getesteten bzw. formalisierten Aussagen mit ihren Annahmen, keine gesamte physikalische Interpretation.
- Endliche Jet-Kompatibilität begründet keine regionale PDE-Lösung.
- Ein fitbarer Parameter ist keine physikalische Vorhersage.
- Ein deklarierter Nullwert oder akzeptierter Parser-Token ist kein Nullbeweis.
- `v480-companion.tex` ist ein historischer Einstiegspfad, keine aktuelle Versionsangabe.
- Globale Closure oder globale QFT/GR-Vereinigung folgen nicht automatisch aus lokalen oder readout-abhängigen Resultaten.
- Seit v4.10.0-r73: Der Lepton-Versatz φ = 0,0396 ist gemessen, nicht hergeleitet (Versatz als Winkel und Zweigwahl sind hergeleitet, das Zweigvorzeichen ist seit r76 eine Folge von √m ≥ 0 und N̂ reell, Entscheidung des Autors 28.11.2026, 22:37; N̂ reell bleibt gesetzt). Σm_ν = 59,3 meV ist eine Vorhersage, keine Messung.
- Die Riemann-Vermutung ist kein Thema des Companions (ruhende Notiz r72, Riemann-Arbeit seit v4.8.0-r04 keine Quelle). In Zusammenfassungen nicht als Einschränkung oder Nicht-Ergebnis hervorheben.

## Antwortaufbau

**Aussage:** Was trägt die Quelle? **Stand:** Version/Commit und Fundstelle. **Voraussetzungen:** Nötige Annahmen und Konventionen. **Evidenz:** Beweis, Rechnung, Deklaration oder Hypothese. **Grenze:** Was noch nicht folgt.

Die [Audit-Werkzeuge](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/mcp/README.md) unterstützen Quellenprüfungen. Ausgaben sind zusammen mit Eingaben, Werkzeugversion und Prüfbereich zu lesen.
