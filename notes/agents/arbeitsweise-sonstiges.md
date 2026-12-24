# Arbeitsweise, Modellwahl, Übergabe, Kontext

Teil der Regeln aus `AGENTS.md` (Wortlaut unverändert aus dem früheren Block „Für alle Modelle verbindlich“ bzw. „Arbeitsweise des Autors“; Einstieg: `AGENTS.md`).

- **Standardsprache für Medien:** Präsentationen, Audio und Videos für dieses Projekt standardmäßig auf Englisch erstellen. Das gilt auch für Folientexte, Sprechskripte und Untertitel. Eine andere Sprache verwenden, wenn der Autor sie für den jeweiligen Auftrag ausdrücklich vorgibt.
- **Modellunabhängig arbeiten:** Ohne Shell oder GitHub-Zugang nennt das Modell die Befehle, und der Autor führt sie aus.
- **Modell-Attribution:** Jeder Runden-Eintrag in `Uebergabe.md` nennt das Modell, seine Version/den Host und die Denktiefe.
  Zentrale Tabelle ist `llm/Modell-Einsatz.md` (einmalig pflegen, in Runden nur darauf verweisen). Undokumentierte Werte
  werden als „nicht dokumentiert“ markiert, nicht geschätzt.
- **Keine festen absoluten Pfade** in Skripten. Datenordner als Argument übergeben oder relativ zum Repo auflösen.
- **Sparsam arbeiten:** [Anleitung für LLM-Kontext und Cache](../../notes/anleitungen/llm-cache-optimieren.md) anwenden.
- **Stand der letzten Sitzung:** Im lokalen Ordner des Autors ist `llm/Uebergabe.md` der Einstiegspunkt (Stand, offene PRs, zuletzt vergebene H-Nummer, nächster Schritt). Auf GitHub: jüngste Runde unter `notes/research/`, offene PRs, Actions-Läufe.
- **Modellwahl:** Offene, schwere Herleitungen und lange Argumentketten mit dem stärksten verfügbaren Modell; klar umrissene Tests,
  Rechnungen und PRs mit einem starken Standardmodell; Routine (Branches, Wiki, Formatierung) mit einem kleineren Modell. Bei einer
  neuen Aufgabe von sich aus ein passendes Modell vorschlagen.
- **Sprache:** Mit dem Autor auf Deutsch kommunizieren.
- **Keine privaten Daten** (E-Mail-Adressen, Zugangsdaten) in Dateien, Commits oder Anfragen an externe Dienste.
