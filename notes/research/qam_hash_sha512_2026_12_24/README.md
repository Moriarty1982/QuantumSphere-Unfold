# QAM-Hashes von MD5 auf SHA-512 (24.12.2026)

blind: entfällt (Werkzeugänderung, kein Test HNNN, keine Rechnung mit Vorab-Kriterium)
not_blind: entfällt

**Anlass.** Die kryptologische Einordnung vom selben Tag
([`notes/research/krypto_einordnung_2026_12_24/README.md`](../krypto_einordnung_2026_12_24/README.md)) hat als einzige
Nebenbemerkung festgehalten, dass die Hashkette der QAM-Aussagen MD5 nutzt und MD5 für Kollisionen gebrochen ist. Der Autor
hat daraufhin entschieden: „ja auf sha-256 oder noch besser sha-512 umstellen“. Umgesetzt ist SHA-512.

**Was MD5 hier bedeutete.** Die Kette schützt vor versehentlicher Änderung: ändert sich ein Wort einer Aussage, ändern sich
ihr Hash und alle Hashes darunter. Gegen absichtlich gebaute Kollisionen (zwei verschiedene Wortlaute mit gleichem Hash)
schützt MD5 nicht. Ein Sicherheitsbefund im Sinne einer Schwachstelle liegt nicht vor: die Release-Manifeste und der
Secure Boot nutzen schon SHA-256, MML 2 SHA-512.

## Regel ab jetzt

- Eine QAM-Akte mit der Kopfzeile `% hash sha512` nutzt SHA-512 (128 Hex-Stellen, Großbuchstaben) für jede Aussage und für
  den Record-Hash. Kanonische Zeile und Verkettung sind unverändert (`kind;key;frame;status;inputs;sources;statement`).
- Eine Akte ohne diese Zeile ist eine MD5-Akte (32 Hex-Stellen) und **bleibt gültig**. Kein bestehender Hash wird
  stillschweigend ungültig.
- Neue Akten werden mit SHA-512 geschrieben:
  - `python -m qam.tools.htest_record make …` (Akte `HNNN.qam` je Test);
  - `python -m qam.recipes.prediction_register qam` für Register nach v5.16.0 (`LEGACY_MD5_RECORDS` nennt die
    veröffentlichten Register v5.6.0–v5.16.0, die bei MD5 bleiben);
  - `qam.lang` (MML-2-Export, `qam/lang/qamexport.py`).
- `qam.sty` bleibt standardmäßig bei MD5, weil pdfTeX kein SHA-512 hat und die Akten der bestehenden Dokumente
  (`qam/examples`, Papers) sonst andere Hashes bekämen. Mit `\usepackage[hash=sha512]{qam}` unter LuaLaTeX rechnet
  `qam/tex/qam-hash.lua` SHA-512 (LuaTeX `sha2.digest512`); unter pdfTeX bricht die Option mit einer Fehlermeldung ab.
  Getestet: `qam/tex/tests/pass_sha512.tex` (gleiche Aussagen wie `pass_notation.tex`, Kette von `qamhash.py`
  unabhängig nachgerechnet) und `fail_sha512_pdftex.tex`.
- Lean (`qamcheck`) rechnet keinen Hash nach, prüft nur die Verkettung und ist damit vom Verfahren unabhängig.
- Readout-Datenbank (`qam/tools/readout_db.py`) und MCP-Server (`mcp/qsc_mcp_server.py`) nehmen Aussagen-Hashes beider
  Längen an (32 oder 128 Stellen).

## Übergang für bestehende Akten

Bestehende Akten (Release-Ordner, Register, die 622 Forschungsakten unter `notes/research/`, `qam/examples`) werden **nicht**
umgeschrieben: das wäre ein Umschreiben alter Stände (append-only), und ihre Hashes sind teils zitiert (z. B. in
`qam/README.md`, `qam/examples/spin_*_mml.json`, `llm/op1-qwen/…`). Wo eine Akte doch auf SHA-512 gehoben werden soll:

    python3 qam/tools/qamhash.py migrate ALT.qam [NEU.qam]

Das Werkzeug verlangt, dass die alte Akte fehlerfrei prüft, rechnet alle Hashes mit SHA-512 neu, setzt `% hash sha512` und
hält jeden alten Hash fest:

    % legacy md5 <schlüssel> <alter Hash>
    % legacy-record md5 <alter Record-Hash>

`qamhash.py verify` rechnet bei einer solchen Akte die MD5-Kette aus denselben Aussagen nach und prüft jede Altzeile. Ein
anderswo zitierter alter MD5-Hash zeigt damit weiter nachprüfbar genau auf diesen Inhalt; eine verfälschte Altzeile oder ein
geänderter Wortlaut wird abgelehnt. Schreibt `htest_record` eine bestehende Akte neu, steht der vorige Record-Hash als
`% replaces <verfahren> record <hash>` (nur Hinweis) in der neuen Akte.

## Was bewusst bei MD5 bleibt

- Veröffentlichte Akten und Register v5.6.0–v5.16.0 (Hashes eingefroren und zitiert).
- Die Herkunftsangaben der von `qam.lang codegen` erzeugten Rezepte und Wolfram-Gegenproben (`(md5 …)` des MML-2-Quelltexts):
  das sind Dateifingerabdrücke, keine Aussagen-Hashes, und die gespeicherten Wolfram-Ausgaben sind per SHA-256 an genau diese
  `.wl`-Dateien gebunden. Eine Umstellung braucht einen neuen Wolfram-Lauf und ist für später vorgemerkt.
- Zenodos eigene MD5-Prüfsummen (Upload-Abgleich).

## Geprüft (24.12.2026, im Container)

- `qamhash.py verify` auf allen `qam/examples/*.qam`: gute Akten stimmen, `bad_*` weiter abgelehnt.
- `python -m unittest qam.tools.test_qamhash` (neu: Altbestand, Migration, verfälschte Altzeile, geänderter Wortlaut).
- `python -m qam.tools.htest_record verify`: 618 gespeicherte Testanfragen ok.
- `python -m qam.recipes.prediction_register verify` und die Rezept-Tests unter `qam/recipes`.
- `python -m qam.boot.secure_boot` (316 Aussagen, 0 Ablehnungen) und `qam.boot.test_secure_boot`.
- `qam/tex/tests/run_tests.py` mit LuaLaTeX: 36 Übersetzungsergebnisse, 11 exportierte Akten, 0 Fehler.
- `qam.lang.test_lang`, `codegen --check` für die drei portierten Rezepte.

OP1–OP5, C5 und C6/T2 bleiben offen; die Änderung betrifft nur die Buchführung.

Modell: Claude Opus 5.5 (claude-opus-5-5), Claude Code im Cloud-Container.
