# Rechnen, Werkzeuge, QAM/MMA, Delegation

Teil der Regeln aus `AGENTS.md` (Wortlaut unverändert aus dem früheren Block „Für alle Modelle verbindlich“ bzw. „Arbeitsweise des Autors“; Einstieg: `AGENTS.md`).

- **Ressourcen vor Rechenläufen prüfen:** Vor jedem Rechenlauf (Python/sympy/qiskit/Wolfram) den freien Arbeitsspeicher prüfen (PowerShell: `Get-CimInstance Win32_OperatingSystem`, Eigenschaft `FreePhysicalMemory`). Liegt er unter ~2 GB, zuerst automatisch räumen (`pip cache purge`, `__pycache__`-Verzeichnisse im Projekt löschen) und erst dann starten. Große Ausgaben grundsätzlich in `run/*.txt` schreiben und nur Zusammenfassungen/Tails in den Kontext nehmen.
- **Rechenwerkzeuge wählen:** Bei jeder neuen oder wiederaufgenommenen Rechen- und Beweisaufgabe vor dem Ansatz prüfen, ob Wolfram Language und/oder Qiskit für Herleitung, Rechnung oder unabhängige Kontrolle besser geeignet sind. Das jeweils besser geeignete Werkzeug tatsächlich einsetzen, bei verschiedenen geeigneten Teilaufgaben beide. Wolfram insbesondere für symbolische und exakte Rechnungen, Qiskit für explizit definierte Quantenschaltungen, Zustands- und Messsimulationen. Die Werkzeugwahl, die durchgeführten Prüfungen und die Grenzen des Ergebnisses bei relevanten Befunden festhalten. Die vorgesehenen QAM/MML/MMA-Abläufe gelten weiterhin.
- **Unbekannte Werte mit Wolfram suchen:** Bei festgelegten Gleichungen oder Zielfunktionen Wolfram Language bei Eignung auch zur aktiven Suche nach Wurzeln, Fixpunkten, Parameterwerten und zulässigen Bereichen einsetzen. Gefundene Lösungen durch Einsetzen und bei Bedarf durch Schranken oder weitere Startwerte prüfen. Nachträgliche Anpassung und unabhängige Vorhersage unterscheiden.
- **Rechenausgaben festhalten:** Bei Skripten für Forschungsbefunde die relevanten tatsächlich erzeugten Ausgaben (insbesondere `Print[...]` in Wolfram Language) zusammen mit dem Skript oder der Ergebnisnotiz im Projekt ablegen. Symbolische Nullreste, Rückgabewerte und Warnungen unterscheiden.
- **QAM-Belege abrufen:** Bei Fragen zu gespeicherten MMA-Belegen, QAM-Aussagen oder Prämissenspuren im Projekt
  zuerst den schreibgeschützten MCP-Server `qsc-qam` verwenden, falls verfügbar. Belege per Hash prüfen und
  offene Guards in der Antwort angeben. Falls MCP nicht verfügbar ist, die lokalen Lesebefehle aus
  `mcp/README.md` verwenden, soweit verfügbar. Neue MML-Rechnungen laufen über den dafür vorgesehenen MMA-Ablauf.
  Stapelberichte ohne bekannten Hash über `list_qam_batch_reports` suchen und anschließend per Hash abrufen.
- **Subagenten projektweit einsetzen:** Gibt es mehrere substanzielle unabhängige Teilaufgaben, verteilt der
  Hauptagent sie standardmäßig parallel auf Subagenten, sofern das Werkzeug sie unterstützt. Das gilt im
  gesamten Repository, etwa für getrennte Forschungsfragen, Rechnungen und unabhängige Gegenprüfungen,
  Codeänderungen, Tests und Dokumentation. Jeder Subagent erhält eine konkrete Aufgabe und bei Änderungen
  einen klar abgegrenzten Dateibereich. Der Hauptagent koordiniert gemeinsame Prämissen und Abhängigkeiten,
  prüft die Ergebnisse und führt sie zusammen. Kleine Einzelaufgaben und unmittelbar voneinander abhängige
  Schritte bearbeitet der Hauptagent direkt. Die Vorgaben zur QAM-Belegprüfung gelten zusätzlich.
- **QAM-Belegprüfung parallelisieren:** Bei einem Auftrag zur Prüfung mehrerer unabhängiger MMA-Belege oder
  Prämissenzweige bei verfügbarer Delegation je Prüfgruppe einen Agenten mit der [QAM-Belegprüfung](../../skills/qsc-qam-evidence/SKILL.md)
  betrauen (Codex-Profil `qam_evidence_reviewer`). Gemeinsame Prämissen nur einmal prüfen,
  Abhängigkeiten in ihrer Reihenfolge auswerten und die Befunde nach Beleg-
  und Prämissenhash zusammenführen. Einzelne Abrufe direkt erledigen.
- **MML-Stapel ausführen:** Für ausdrücklich beauftragte gespeicherte Paarstapel in Codex `qsc-qam-batch`
  verwenden, falls verfügbar. Den Sammelbericht in Eingabereihenfolge auswerten und blockierte Anfragen mit
  ihrem Vorgänger benennen. Bei fehlendem Stapelserver den lokalen `mma-batch`-Aufruf aus `qam/README.md` nutzen.
  Für ausdrücklich beauftragte Paarstapel aus dem Chat `run_qam_pair_batch` auf demselben Server nutzen.
- **HDL-Vergleich automatisch einsetzen:** Bei Änderungen an `RUN_TAPE`, der zugehörigen SystemVerilog-Steuerung
  oder Aussagen über deren Übergangsregeln die Vergleichssuite mit MMA ausführen. In Codex
  `run_qam_hdl_check` auf `qsc-qam-batch` verwenden, wenn verfügbar. Sonst den lokalen Aufruf in
  `qam/examples/zuse_machine/hdl/README.md` nutzen. Bei offenen Problemen den Vergleich als unabhängige
  Kontrolle einsetzen, wenn die Schlussfolgerung von einem konkret definierten endlichen Such-, Auswahl-
  oder Guard-Ablauf abhängt. Ist dieser Ablauf in der festen Suite nicht abgedeckt, dafür eigene Testfälle
  formulieren und mit den MMA-Referenzspuren vergleichen. Den geprüften Bereich, gegebenenfalls die
  erste Abweichung und offene Voraussetzungen festhalten. Die Wahl der Rechenwerkzeuge für die fachliche Herleitung
  richtet sich weiterhin nach der jeweiligen Aufgabe.
- **Krypto-Werkzeuge wachsen mit** (Wunsch des Autors vom 04.12.2026): Beim optionalen Krypto-/Zufallscheck (`tools/krypto/`, Skills `crypto-pattern-scan`, `chance-look-elsewhere`) erweitert der ausführende Thread Werkzeug und Skill ohne Rückfrage per PR, wenn eine Methode fehlt oder ein bestätigter Befund gesichert werden soll; Regel, Vertrag und Änderungslog in `tools/krypto/METHODEN.md`. Nur diagnostisch, jede neue Methode mit Nullmodell-Test in der CI, Schwellen nie an Wunschergebnisse anpassen.
- **Parallel rechnen:** große Rangrechnungen über `.github/workflows/op5-parallel.yml`, ein Job je Parameter (Einzelheiten in der OP5-Anleitung).
- **Rechnung und Gegenprobe:** Hauptrechnung in Python (Skript `kNNN_*.py`, Ausgabe `kNNN_out.txt`), unabhängige Gegenprobe in
  Wolfram Language (`kNNNb_gegenprobe.wl`, Ausgabe `kNNNb_out.txt`); Nachträge als `kNNNc_*`. Wolfram-Fallstrick: `N` vor `Sort`.
- **Container:** Grundsätzlich kleine Basis-Images (z. B. Alpine) wählen; schwergewichtige Images nur, wenn es keine kleine
  Variante gibt. (Vorgabe des Autors, 09.12.2026.)
