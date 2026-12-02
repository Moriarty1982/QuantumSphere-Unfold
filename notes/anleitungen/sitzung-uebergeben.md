# Anleitung: Sitzung übergeben

Werkzeugunabhängig. Gegenstück zu `weitermachen.md`. Auslöser: „Schluss für heute“, „übergeben“, „Übergabe schreiben“,
nach einem Merge, vor einer absehbaren Kontextverdichtung oder wenn ein Arbeitsblock abgeschlossen ist.
Datei: `llm/Uebergabe.md` im lokalen Ordner des Autors. Sie muss für jedes Modell lesbar sein, also keine modellspezifischen
Befehle als einzigen Weg. Arbeitet das Modell ohne den lokalen Ordner (z. B. in einem Cloud-Thread), kommt derselbe Stand in
den Projektspeicher des Werkzeugs (eine Datei je Thema, „Nächste freie Nummern“ immer nachziehen). Buchführung ohne neuen
Inhalt darf ohne Rückfrage direkt auf `main` (Dauerauftrag vom 15.11.2026).

## 1. Fakten einsammeln, nicht erinnern
- lokal: `git log --oneline -8`, `git status --short`, letzter eingebundener Commit (= nächste Bundle-Basis);
- GitHub: `gh pr list --state all -L 3`, `gh run list -L 3`, offene Branches `rechnen/**`, `research/**`;
- zuletzt vergebene H- und k-Nummer auf GitHub: `git fetch origin` und dann `git ls-tree -r --name-only origin/main | grep -oE 'H[0-9]{3}' | sort -V | tail -1` (entsprechend `k[0-9]{3}`), dasselbe für offene Zweige (`git diff --name-only origin/main...origin/<zweig>`); parallele Sitzungen vergeben gleichzeitig Nummern; lokal zusätzlich:
  `ls llm | grep -oE '^(Vorab_Notiz|Ergebnis)_H[0-9]+' | grep -oE 'H[0-9]+' | sort -V | tail -1` und
  `ls llm | grep -oE '^k[0-9]+' | sort -V | tail -1`;
- Rundenstand (letzte alte Runde v4.10.0-r86, neue Runden `v5-rNN`; die nächste nennt `AGENTS.md`);
- offene Weggabeln (Empfehlung, Antwort des Autors), angehaltene Stränge, ausstehende Freigaben (Zenodo, Merge ohne grüne CI);
- letzter Build: Seiten, Labels, Overfull, harte Werte, Guard-Linter. Das Paketieren bricht bei jedem Overfull ab; vor einem
  Release lokal `python3 -m qam.tools.build_v5_documents --out DIR` prüfen. TeX kommt in der CI aus der Composite-Action
  `.github/actions/install-tex` (apt-Pakete im Actions-Cache) bzw. aus dem Image `docker/latex/Dockerfile`; ein neu
  benötigtes TeX-Paket in beiden nachtragen (Beispiel PR #595);
- offene Autorentscheidungen und Arbeitsannahmen (mit Uhrzeit des Autorzitats).

## 1a. Vorher nachziehen (Daueraufträge vom 15. und 22.11.2026)
Vor dem Schreiben der Übergabe prüfen, ob seit dem letzten Abgleich neue Befunde dazugekommen sind. Wenn ja, im selben Arbeitsblock
nachziehen (Zweig und PR):
- Physik-Paper: „One Object, Three Frames“ in `paper/physics-standalone/` (Bau nach `paper-release.md`). Die Physik-Ausgabe
  `qam/editions/v5_physics_article.tex` mit `v5_expanded_*.tex` gehört nur zu den Companion-Paketen v5.0.0–v5.6.0 und wird ab v5.7.0
  nicht mehr mitgebaut (Entscheidung des Autors vom 28.11.2026); sie nicht mehr nachziehen.
- Wiki: `wiki/Gesamtbild.md` (Stand-Zeile, Werdegang) und `wiki/Forschungsstand.md`.
- Deutscher Preprint: `paper/preprint-de/` (Zenodo 10.5281/zenodo.24405552); Bau nach `paper/preprint-de/README.md`, Seiten mit neuen
  Abschnitten ansehen.
- Bei QAM-Bezug das QAM-Paper `paper/qam-standalone/`.
- Issues: OP-Register #17 und die berührten OP-Issues.
- LLM-Dateien (Kernkarte und Trainingsdatensatz unter `notes/research/v4_8_0_r03_r12/llm/`): bei neuen Tests oder Runden
  vermerken, dass sie vor dem nächsten Release nachgezogen werden. Sie bleiben öffentlich im Repo, kommen aber **nie** auf
  Zenodo (Entscheidung des Autors vom 02.12.2026).
- Wurde eine Methode unter `skills/` benutzt oder geändert, in der Übergabe nennen.

In der Übergabe je Artikel eine Zeile: Stand (Datum, Commit oder PR).
Neue Nachweise aus der Artikelarbeit gehören zuerst als Runde in den Companion (Dauerauftrag vom 22.11.2026, „Hauptpaper bleibt Quelle“); die Artikel verweisen darauf.

## 2. Datei neu schreiben (überschreiben, nicht fortschreiben)
Ziel: **unter ~60 Zeilen**, damit der Einstieg wenig Token kostet. Geschichte gehört in `AGENTS.md`, Runden und
Ergebnis-Notizen, nicht hierher.

```
# Übergabe: Stand der letzten Sitzung
**Diese Datei wird am Ende jedes Arbeitsblocks überschrieben, nicht fortgeschrieben.** …

## Stand vom <Datum>, ca. <Uhrzeit> (<Modell>)
- **GitHub:** zuletzt gemergt PR #NN als <hash> (Runde rNN, Inhalt in einer Zeile); offene PRs; laufende Actions mit Run-ID.
- **Lokal:** letzter Commit, Build-Zahlen, **nächste Bundle-Basis: <hash>**.
- **Noch nicht auf GitHub:** HNN… (je eine Zeile: Vorab-Hash, blind/nicht blind, Befund, Datei) → kommt in Runde rNN+1.
- **Zuletzt vergebene Hypothese:** HNN (nächste frei HNN+1); letztes Skript kNNN.
- **Offene Autorentscheidungen / Arbeitsannahmen:** …
- **Ausgelöste Zurückgestellte Ideen:** I… (nur wenn neu)
- **Nächster Schritt:** <einer, konkret> · zur Wahl: <höchstens 4>
- **Aufräumen:** Branches, die weg können; Sperrdateien.

## Davor (<Uhrzeit>)
<nur der unmittelbar vorige Block, auf ≤ 5 Zeilen gekürzt>

## Inhaltlicher Stand
<≤ 6 Zeilen: was das Projekt gerade trägt, was offen ist>
```

Das Modell trägt sich in der Kopfzeile ein (z. B. „Claude Opus“, „ChatGPT“), damit die nächste Sitzung weiß, wer zuletzt
gearbeitet hat. Ältere „Davor“-Blöcke löschen: ihr Inhalt steht in den Runden und in der Rundentabelle von `AGENTS.md`.
Fehlt dort etwas, zuerst dort nachtragen, dann hier kürzen.

## 3. Abschließen
- Prüfen, dass jede Angabe aus Schritt 1 stammt (Hashes, Nummern, PRs).
- Lokal committen: `git add llm/Uebergabe.md && git commit -m "Uebergabe <Datum> <Uhrzeit>"`.
  Ohne Shell: den fertigen Text ausgeben und den Autor bitten, ihn zu speichern und zu committen.
- Gemergte Zweige löschen (`git merge-base --is-ancestor <zweig> origin/main`), nicht gemergte stehen lassen.
- Dem Autor zwei Zeilen: wo es steht, was der nächste Schritt ist.
