# Batch-Prüfung der Ergebnis-Notizen

`pruefung.py` schickt jede Ergebnis-Notiz (`notes/research/**/Ergebnis*.md`) samt zugehöriger Vorab-Notiz einzeln über die
Anthropic Message Batches API (50 % Rabatt) an ein günstiges Modell und lässt vier Punkte markieren:

1. **widerspruch** – Vorab-Kriterium (Teile a/b/c) gegen Urteil, interne Widersprüche (Zähler, Teilurteile)
2. **nummern** – falsche oder doppelte H-/k-Nummern (zusätzlich eine lokale, deterministische Vorprüfung über alle Ordner)
3. **statuszeilen** – fehlende Pflichtangaben (Datum, Vorab-Verweis, Urteil, Seed-Liste, hergeleitet/gesetzt/nachträglich, Werkzeug, Grenzen)
4. **seed_register** – Abweichungen zu Seed-Liste und Register, OP als geschlossen dargestellt

Der Systemblock (Regeln + Kopf der Seed-Liste) ist für alle Anfragen gleich und mit `cache_control` markiert (Prompt-Caching).
Die Befunde sind Hinweise eines kleinen Modells und müssen von Hand geprüft werden; es werden keine Dateien im Repo verändert.

## Ablauf (PowerShell oder Bash, im Repo-Wurzelordner; Python ≥ 3.10, `pip install anthropic`)

```
# 1. Trockenlauf, kein API-Aufruf, kein Schlüssel: Anzahl, Tokens, Kosten
python tools/batch_pruefung/pruefung.py plan
python tools/batch_pruefung/pruefung.py plan --limit 5 --zeige 5

# 2. Stichprobe (5 Notizen) abschicken
$env:ANTHROPIC_API_KEY = "..."      # Bash: export ANTHROPIC_API_KEY=...; nie ins Repo schreiben
python tools/batch_pruefung/pruefung.py submit --limit 5 --out run/pruefung_probe

# 3. warten (meist < 1 h), Stand ansehen, abholen
python tools/batch_pruefung/pruefung.py status  --out run/pruefung_probe
python tools/batch_pruefung/pruefung.py collect --out run/pruefung_probe   # -> zusammenfassung.md, berichte/*.json

# 4. Volllauf
python tools/batch_pruefung/pruefung.py submit --out run/pruefung_voll
```

Statt eines Schlüssels geht auch `ant auth login`. Optionen: `--model claude-sonnet-5-5` (genauer, ca. 20× teurer),
`--filter 'h57[0-9]'` (Regex auf den Pfad), `--limit N --seed S` (reproduzierbare Stichprobe), `--max-usd` (Abbruchgrenze, Standard 5), `--ja` (ohne Rückfrage).

## Kosten (Schätzung, `plan`, Stand 12.12.2026, 566 Notizen)

| Modell | erwartet | Obergrenze |
|---|---|---|
| `claude-haiku-5-5` (Standard) | ≈ 0,42 USD | ≈ 0,78 USD |
| `claude-sonnet-5-5` | ≈ 8,45 USD | ≈ 15,5 USD |

Notizen werden auf 24 000 Zeichen (Ergebnis) bzw. 10 000 (Vorab) gekürzt; die Schätzung rechnet 3 Zeichen je Token und keinen Cache-Rabatt.
Die tatsächlichen Tokens stehen nach `collect` in `zusammenfassung.md`. `run/` liegt im Repo nicht unter Versionsverwaltung-Pflicht; Ausgaben nur committen, wenn gewünscht.
Nicht getestet gegen die echte API (kein Schlüssel in der Cloud-Sitzung): erst die Stichprobe laufen lassen.
