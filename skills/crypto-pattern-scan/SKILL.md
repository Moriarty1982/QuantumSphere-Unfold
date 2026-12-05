---
name: crypto-pattern-scan
description: Prüfe einen Symbolstrom oder eine Residuenfolge mit den Krypto-Werkzeugen des Companion (Frequenz, Kasiski, Friedman, Markov, Vernam) gegen ein Nullmodell, rein diagnostisch.
---

# Krypto-Musterscan

- Wann: Ein Test erzeugt eine Folge (Residuen, Vorzeichen, Treffer je Gitterpunkt, Zweigwahl je Schritt, Statuswörter) und es soll geprüft werden, ob darin Wiederholung, Periode oder Übergangsstruktur steckt. Auch als optionaler Nebenlauf jedes Hypothesentests.
- Vorher festlegen, am besten in der Vorab-Notiz: welche Folge, welche Symbolisierung (`sign`, `diff`, `bin` mit Klassenzahl), welche Fensterlänge, welches lmax, wie viele Permutationen und welcher Seed. Nachträglich gewählte Einstellungen als „nachträglich“ führen.
- Zahlen in Symbole: `python3 tools/krypto/krypto_scan.py symbolize <datei> --column N --mode sign > strom.txt`. Dann `python3 tools/krypto/krypto_scan.py report strom.txt --json <ordner>/kNNNk_krypto.json`; Textausgabe als `kNNNk_krypto_out.txt` neben das Skript legen.
- Lesen: Häufigkeit (χ², IC gegen 1/c, Entropie), Kasiski-Teiler und Friedman-Kamm sind Hinweise. Für „Periode vorhanden“ zählt nur `p_global`, das die Suche über alle L ≤ lmax schon einrechnet. Für „Übergänge tragen Information“ zählt der Permutations-p des Markov-Gewinns. Die Vernam-Rekonstruktion (Muster je Spalte, Deckung) ist bei der aus den Daten gewählten Periode nachträglich.
- Reelle Folgen (z. B. Feldsignale) direkt spektral prüfen: `python3 tools/krypto/krypto_scan.py spektrum <datei> --column N` gibt Fisher-g mit exaktem p unter unabhängigem Gauß-Rauschen. Grenzen (Aliasing über N/2, Leckage, Oberschwingungen durch Symbolisieren, Stationarität) in `tools/krypto/METHODEN.md`, Abschnitt `spektrum`.
- Periode gefunden und soll benannt und genau bestimmt werden (auch nicht ganzzahlig, gedämpfte Schwingung): weiter mit der [Persistenz-Analyse](../persistence-analysis/SKILL.md) (`pipeline`). Friedman weist Perioden in Symbolströmen öfter nach als Kasiski; bei Signalen mit kurzer Korrelation braucht das Spektrum das Markov-Nullmodell (Vergleich `tools/krypto/vergleich/README.md`).
- Mehrere Folgen, Fenster oder Symbolisierungen ausprobiert: alle Versuche zählen und mit der Methode [Zufall und Look-elsewhere](../chance-look-elsewhere/SKILL.md) korrigieren.
- Ein Befund bestimmt höchstens, welche Prüfung als nächste kommt (Companion `prop:conservative-monte-carlo-qam-probe-rule`). Er ist kein Urteil „trägt“, senkt keinen Eintrag der Seed-Liste und gibt keinen Guard frei. Eine gefundene Periode braucht eine eigene Vorab-Notiz und eine strukturelle Erklärung.
- **Selbstadaptiv:** Trifft ein Fall aus [`tools/krypto/METHODEN.md`](../../tools/krypto/METHODEN.md) zu (Lücke: Struktur sichtbar, keine Methode schlägt an; neue Methode nötig; bestätigter Befund mit p ≤ 0,01 und Wolfram-Gegenprobe), das Werkzeug im selben Arbeitsgang erweitern: neue Datei `tools/krypto/methoden/<name>.py` nach dem Vertrag dort (mit `selbsttest`, den die CI gegen das Nullmodell prüft), Gegenprobe, Eintrag in Katalog und Änderungslog, bei neuer Lesart eine Zeile hier. Per PR, Merge bei grüner CI. Schwellen nie an ein Wunschergebnis anpassen; eine nach dem Sehen gebaute Methode ist für diese Daten nachträglich.
- Gegenprobe: für die gemeldeten Kennzahlen Wolfram nach dem Muster `tools/krypto/krypto_gegenprobe.wl`.

Projektbeispiel: [Friedman-Koinzidenz r71](../../notes/research/v4_10_0_r71_friedman_koinzidenz/README.md); Werkzeug [`tools/krypto/`](../../tools/krypto/README.md).
