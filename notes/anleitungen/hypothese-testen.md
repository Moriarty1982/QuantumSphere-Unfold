# Anleitung: eine Hypothese HNN testen

Werkzeugunabhängig. Gilt für jeden Test mit Entscheidungskriterium, auch außerhalb von OP5. Maßgeblich bleiben die Regeln
in `AGENTS.md`; bei OP5 zusätzlich `op5-vergleichsmodell-rechnen.md`.

## 1. Nummer und Vorwissen
1. **Freie H-Nummer:** in `llm/Uebergabe.md` steht „Zuletzt vergebene Hypothese“. Gegenprüfen:
   `ls llm notes/research/predictions 2>/dev/null | grep -oE 'H[0-9]+' | sort -V | tail -3`
   (auch Erkundungsnotizen durchsuchen). Seit etwa H221 liegen die Notizen im Ordner des Tests unter `notes/research/`;
   deshalb auf GitHub `git fetch origin` und dann `git ls-tree -r --name-only origin/main | grep -oE 'H[0-9]{3}' | sort -V | tail -1` (entsprechend `k[0-9]{3}`), dasselbe für offene Zweige (`git diff --name-only origin/main...origin/<zweig>`); parallele Sitzungen vergeben gleichzeitig Nummern. Nie eine Nummer doppelt vergeben.
2. **Vorwissen-Pflicht** – vor dem Schreiben suchen, mit Schlüsselbegriffen der Frage:
   - `grep -ril '<begriff>' llm/Ergebnis_* llm/Erkundung_* llm/Vorab_Notiz_* llm/k*.py analysis/OP5_* notes/research/predictions/`
   - bei OP5 den Abschnitt „Bereits beantwortet“ der OP5-Anleitung;
   - `wiki/Gesamtbild.md` (GitHub): welche These T1–T15 wird berührt?
   - externe Literatur nur, wenn ein Literatur-Werkzeug verbunden ist; sonst als „aus Vorwissen, ungeprüft“ kennzeichnen.
3. Ist die Frage schon beantwortet: dem Autor die Fundstelle nennen und **nicht** neu vorschlagen.
4. `llm/Zurueckgestellte_Ideen.md` (GitHub: `notes/research/v4_10_0_w1/`): trifft ein Auslöser zu, dem Autor die Idee als
   möglichen Ausweg nennen, nicht still umsetzen.

## 2. Vorab-Notiz `llm/Vorab_Notiz_HNN_<Thema>.md`
Aufbau (wie H86):
```
# Vorab-Notiz HNN: <Titel>
**Stand:** <Datum>, vor der Rechnung festgelegt. <blind | nicht blind | teilweise nicht blind | nachträglich motiviert – mit Grund>. <Autorzitat mit Uhrzeit, falls Anlass>
## Vorwissen geprüft
<Fundstellen mit Kurzbefund>
## Aufbau
<Gleichungen, Parameter, Einstellungen, Skriptname kNNN>
## Frame und Versatz
<Werkzeug und Zeile der Frame-Werkzeug-Matrix; Rechen-Frame; invariante und übersetzte Teile mit Faktor; offene Wahl; Vergleich erst in M>
## Hypothesen und Kriterien
- **HNNa (...):** <messbares Kriterium mit Schranke>
- **Kontrolle:** <Kontrollgröße und Schranke>
## Folge, vorab festgelegt
<was aus Bestätigung/Widerlegung folgt und was nicht>
```
Regeln:
- Steht das Ergebnis analytisch schon fest oder stammen die Hypothesen aus bereits gesehenen Daten: **„nicht blind“**
  offen sagen und an neuen Einstellungen prüfen.
- **Frame und Versatz (Pflicht, seit 07.12.2026):** Für jedes benutzte Werkzeug (Formel, Lehrbuchgesetz, Ablesung) die Zeile der
  [Frame-Werkzeug-Matrix](frame-werkzeug-matrix.md) nennen: in welchem Frame die Lehrbuchform gilt, was invariant bleibt, was mit
  welchem Faktor oder welcher Abbildung nach M übersetzt wird (cosh η, γ_L nur unter Z1, Maske exp(εW), J_B für M ↔ T) und welche offene
  Wahl gilt. Baustein: `cd tools/framematrix && python -m framematrix werkzeug <id> --nach M`. Fehlt das Werkzeug, eine Zeile ergänzen
  (Status „offen“). In der Ergebnis-Notiz unter „Kontrollen“ ein Satz, ob die Übersetzung das Urteil ändert.
- Kontrollschranken nicht unter den numerischen Boden legen (~1e-11), nie nachträglich lockern.
- Commit **vor** der Rechnung: `git add llm/Vorab_Notiz_HNN_* && git commit -m "HNN vorab festgelegt (...)"`.
  Commit-Hash notieren. Kann das Modell nicht committen, hält der Autor den Commit vor der Rechnung fest; ohne Commit
  heißt die Rechnung „Erkundung“.

## 3. Rechnen
- Skript `llm/kNNN_<thema>.py` (nächste freie k-Nummer), Ausgabe `llm/kNNN_out.json`. Keine festen absoluten Pfade. Nur
  kurze Zusammenfassung ausgeben.
- Schwere Läufe im Hintergrund oder auf GitHub-Runnern (`rechnen/**`-Branch, `ci/…/auftrag.txt`); Details in der
  OP5-Anleitung. Rechenwerkzeuge des jeweiligen Modells (z. B. Wolfram, Code-Interpreter) sind erlaubt; Skript und
  Ausgabe kommen trotzdem als Datei ins Repo.
- Wird ein Kriterium nach einem Vorlauf geändert: datierter Nachtrag in der Vorab-Notiz **vor** dem nächsten Lauf, Lauf
  als „nicht blind“ markieren. Unbrauchbare Läufe offenlegen, nicht verschweigen.
- **Optional: Krypto-/Zufallscheck** (rein diagnostisch). Erzeugt der Test eine Folge (Residuen, Vorzeichen, Zweigwahl je
  Schritt) oder einen Zahlentreffer nach einer Suche, nebenbei `python3 tools/krypto/krypto_scan.py report …` bzw. `… chance …`
  laufen lassen (Methoden `skills/crypto-pattern-scan/`, `skills/chance-look-elsewhere/`). Einstellungen nach Möglichkeit
  in der Vorab-Notiz nennen; Ausgabe als `kNNNk_krypto_out.txt` ablegen. Der Befund geht nicht in das Urteil
  trägt/widerlegt ein, er bestimmt höchstens die nächste Prüfung; in der Ergebnis-Notiz unter „Kontrollen“ einen Satz.
  Fehlt dabei eine Methode oder bestätigt sich ein Befund, Werkzeug nach `tools/krypto/METHODEN.md` erweitern (eigener PR).

## 4. Ergebnis-Notiz `llm/Ergebnis_HNN_<Thema>.md`
Pflicht für jede neue Ergebnis-Notiz (Entscheidung des Autors vom 21.12.2026): die Notiz beginnt mit einem maschinenlesbaren
Blindheits-Kopf. `blind:` ist `yes`, `partial` oder `no`; `not_blind:` nennt die Gründe (leer `[]` bei `yes`). MML 2 liest den Kopf
über `source "HNN"` (`qam/lang/README.md`). Bestehende Notizen bleiben unverändert.
```
---
test: HNN
blind: yes | partial | no
not_blind: [<Grund>, <Grund>]
---
# Ergebnis HNN: <Ergebnis in einem Satz>
**<Datum>. Vorab-Notiz `...` (Commit <hash>). Skript `kNNN_...py`, Ausgabe `kNNN_out.json`. Status: HNNa bestätigt/widerlegt/ungültig nach Kriterium, ...**
## Kontrollen
## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)
## Warum es scheitert / trägt
## Lesart
<nur was das Kriterium hergibt; Nachträgliches als „nachträglich“ markieren; nächste Frage nur mit neuer Vorab-Notiz>
```
Commit: `HNN bestaetigt|widerlegt: <Kurzinhalt>`.

## 4a. QAM-Akte und MMA-Quittung (Pflicht ab 21.12.2026)
Nach Ergebnis-Notiz, Rechnung und Wolfram-Gegenprobe im Ordner des Tests:
```
python -m qam.tools.htest_record make notes/research/<thema>_hNNN --test HNNN --compare vergleich.json
```
`vergleich.json` nennt die Zahlen, in denen Python-Ausgabe und Wolfram-Ausgabe übereinstimmen müssen (Format und Beispiel in
`qam/recipes/README_htest.md`). Das Werkzeug hasht alle Dateien des Tests, lässt das MMA-Rezept `htest.check` laufen und legt unter
`qam/` die MML-Anfrage, die Quittung und die QAM-Akte `HNNN.qam` ab (prüfbar mit `qamcheck`). Status `continue` heißt: Dateien wie
deklariert, Werte gleich, Blindheits-Kopf und Urteil vorhanden, Gegenprobe da. `guard` nennt, was fehlt; nicht wegdrücken, sondern
nachholen oder offen in der Ergebnis-Notiz vermerken. Ohne Gegenprobe nur mit `--no-cross-check "<Grund>"`. Den Ordner `qam/` im selben
Commit wie die Ergebnis-Notiz mitnehmen; die CI prüft ihn (`htest_record verify`, `qamcheck`). Die Quittung ist Buchführung, keine
Herleitung, und schließt kein offenes Problem.

Die Tests vor dem 21.12.2026 (H1 bis H619) sind mit `python -m qam.tools.htest_record backfill` nachgetragen (Entscheidung des Autors
vom 21.12.2026: nur Hashes und Urteil). Ihre Quittungen stehen auf `guard` und nennen die offenen Punkte: kein Blindheits-Kopf, kein
Wertevergleich Python ↔ Wolfram, zum Teil keine Gegenprobe oder kein maschinenlesbares Urteil. Wer einen dieser Punkte für einen alten
Test schließt, erzeugt dessen Akte mit `make ... --compare vergleich.json` neu; die alte Ergebnis-Notiz bleibt unverändert.

## 5. Nachtragen
- Seed-Liste (`notes/research/Seed_Liste.md`, Maßstab seit H347): In der Vorab-Notiz steht, welchen Eintrag der Test senken könnte; in der
  Ergebnis-Notiz, ob die Zahl der Einträge gesunken, gleich geblieben oder gestiegen ist. Bei einer Änderung die Liste im selben PR fortschreiben.
- `llm/Uebergabe.md`: HNN-Zeile (Vorab-Hash, blind/nicht blind, kNNN, Befund, „Noch nicht auf GitHub: … → Runde rNN“);
  zuletzt vergebene Nummer.
- Auf GitHub liegen Vorab- und Ergebnis-Notiz, Skript und Ausgabe im Ordner des Tests unter `notes/research/<thema>_hNNN/`
  (bis H220 unter `notes/research/predictions/` mit Status in deren `README.md`); Wiki `Vorhersagen-und-Tests.md`
  (`wiki-nachziehen.md`). Beim nächsten Rundeneinbau (`qsc-runde-einbauen.md`) kommt der Befund in die Runde.
- Dem Autor drei Zeilen: Befund je Teil, was offen bleibt, mögliche nächste Frage (ohne sie schon zu rechnen).
