<!-- Deutsches Projekt — PR-Texte bitte auf Deutsch. -->

## Was ändert dieser PR?

<!-- Kurz beschreiben: Befunde, neue Runde, Wiki-Pflege, Werkzeug, Release-Schritt … -->

## Verknüpftes Issue

<!-- z. B. Closes #17 oder „OP5 (#12)"; bei reinen Werkzeug-/Doku-Änderungen: — -->

- [ ] Issue-Verknüpfung gesetzt (OPs zusätzlich in der Übersicht #17 vermerkt)

## Prüf-Checkliste (vor dem Öffnen ausfüllen)

- [ ] CI ist grün (oder die rote CI ist im PR-Text begründet)
- [ ] Wiki nachgezogen, falls inhaltlich: `wiki/Gesamtbild.md`, Forschungsstand, Inhalt, Content-overview (`notes/anleitungen/wiki-nachziehen.md`)
- [ ] `tools/qs.py` Guards/Ledger geprüft (0 Kandidaten), falls Quelltexte betroffen
- [ ] Rechnungen liegen in `run/*.txt` (Python plus unabhängige Gegenprobe), falls zutreffend
- [ ] Bestehende Runden nicht umgeschrieben (append-only; Korrekturen in neuer Runde)
- [ ] OP-Status ehrlich: OP1–OP5, C5, C6/T2 nicht als geschlossen dargestellt; hergeleitet / gesetzt / nachträglich / nur umbenannt getrennt
- [ ] Keine privaten Daten, keine API-Schlüssel, keine festen absoluten Pfade in Dateien oder Commit-Messages
- [ ] Zenodo-/Release-Schritte nur mit ausdrücklicher Freigabe des Autors (sonst eigener PR ohne Release-Schritt)

## Prüfzahlen / Evidenz

<!-- Commit-Stand, Abschnitte, Guard-Ergebnis, Test-IDs — nur belegen, was tatsächlich geprüft wurde. -->

## Offene Punkte nach diesem PR

<!-- Was bleibt offen, welcher nächste überprüfbare Schritt? -->
