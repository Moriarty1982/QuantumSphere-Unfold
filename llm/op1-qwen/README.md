# OP1 mit Qwen3-Coder 30B

Lokale Erkundung vom 03.12.2026. Maßgeblich ist die [fachliche Prüfung](20261203-182036/Pruefung.md). Die Modellantworten enthalten Fehler. Der Versuch ändert weder das Zählpostulat noch den OP1-Status.

## Sieben Kontrollläufe

Im [Diagnoseordner](20261203-182036/diagnose-182357/) stehen Prompts und Antworten. Mit dem alten Fehlbeweis verneinte Qwen beide Fälle, ohne ihn bejahte es beide. Auch die beiden strukturierten Varianten scheiterten. Bei M allein stimmte das Urteil, die Begründung war fehlerhaft. Erst die zwei getrennten Aufgaben mit vorberechneten Summen für M und expliziten Gleichungen für T wurden korrekt beantwortet. Je Variante gab es einen Lauf. Der Vergleich isoliert keine allgemeine Ursache und misst keine Erfolgsquote. Die Modellantworten sind ohne Ollamas Kontext-Tokenlisten archiviert.

## Wiederholung

Mit laufendem Ollama und installiertem qwen3-coder:30b in einer frischen Kopie aus der Projektwurzel in PowerShell ausführen. Das Archiv bleibt unverändert. Die Diagnoseskripte verwenden bewusst die ursprünglichen Antworten.

```powershell
if (Test-Path build/op1-qwen) { throw 'Vorhandenen Versuch zuerst sichern oder frische Arbeitskopie verwenden' }
New-Item -ItemType Directory -Force build | Out-Null
Copy-Item llm/op1-qwen build/op1-qwen -Recurse
python -m qam.tools.readout_db --db build/op1-qwen/pilot.sqlite3 index
python -X utf8 build/op1-qwen/pilot.py
python -X utf8 build/op1-qwen/diagnose.py
python -X utf8 build/op1-qwen/isoliert.py
```

Der Pilot erlaubt nur READOUT für die Spin-Zählung mit vorgegebener Prämisse. Der Host prüft die Belege durch Hash und Replay. Die mathematische Schlussfolgerung erfordert eine eigene Prüfung.
