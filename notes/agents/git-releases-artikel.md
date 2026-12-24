# Git, PRs, Nummern, Zenodo, Artikel, Wiki, Vorhersagen

Teil der Regeln aus `AGENTS.md` (Wortlaut unverändert aus dem früheren Block „Für alle Modelle verbindlich“ bzw. „Arbeitsweise des Autors“; Einstieg: `AGENTS.md`).

- **Merges** auf `main`: PRs ohne Rückfrage mergen, sobald die CI grün ist, und danach kurz melden (Dauerauftrag des Autors vom
  26./27.11.2026). Ist keine CI gelaufen oder ist sie rot, nur mit ausdrücklicher Freigabe.
- **Gemergte Zweige löschen:** Zweige, die vollständig in `main` enthalten sind und keinen offenen PR haben, nach
  jedem Merge ohne Rückfrage löschen, lokal und auf GitHub (Dauerauftrag des Autors vom 14.11.2026). Prüfen mit
  `git merge-base --is-ancestor <zweig> <remote>/main`. Nicht gemergte Zweige bleiben stehen, auch fremde. Den Zweig
  eines ausgecheckten Worktrees nicht löschen; ungetrackte Dateien in Worktrees vor dem Entfernen sichern.
- **Versionsverwaltung** (Dauerauftrag des Autors vom 15.11.2026):
  - **Interne Nummern ohne Rückfrage vergeben:** H-, k-, Runden- (v5-rNN; bis r86 v4.10.0-rNN) und CT-Nummern. Vorher gegen das Repo
    prüfen, damit keine Nummer doppelt vergeben wird, und die vergebene Nummer in der Übergabe nennen.
  - **Buchführungs-Commits ohne Rückfrage auf `main` pushen:** `llm/Uebergabe.md` sowie Stand-Zeilen und
    Änderungsnachweise ohne neuen Inhalt.
  - **Weiterhin nur mit Freigabe:**
    - inhaltliche Änderungen (nur über Zweig und PR) und Merges;
    - jeder Zenodo-Schritt (Reservierung, Upload, Veröffentlichung);
    - die Entscheidung, dass eine neue öffentliche Version entsteht.
- **Zenodo-Vorschau prüfen** (Auftrag des Autors vom 24.11.2026): Nach jedem Hochladen auf Zenodo, auch nach dem Veröffentlichen,
  die Vorschau kontrollieren und bei Bedarf korrigieren (`zenodo-fix-preview.yml`; Einzelheiten in `notes/anleitungen/zenodo-release.md`).
- **Zenodo-Vorbereitung:** Vor jeder neuen Veröffentlichung die
  [Anleitung zur Vorbereitung der Aussagen-Datenbank und des LLM-Kontexts](../../notes/anleitungen/zenodo-datenbank-vorbereiten.md) anwenden.
  Danach die Pflichtliste in [zenodo-release.md, Abschnitt 0.2](../../notes/anleitungen/zenodo-release.md) abarbeiten; `python tools/release_check.py`
  (Workflow `docs-check.yml`, läuft bei jedem PR) muss ohne Fehler sein. Releases mindestens mit Opus vorbereiten (Entscheidung des Autors vom 05.12.2026).
- **Issues nachziehen** (Dauerauftrag des Autors vom 15.11.2026): Nach jeder inhaltlichen Änderung (Runde, Erkundung mit
  OP-Bezug, Merge, Release) das OP-Register #17 und die berührten OP-Issues ohne Rückfrage aktualisieren, im selben Schritt
  wie das Wiki. Fehlt einem offenen Problem ein Issue, eines anlegen und in #17 verlinken. Ehrlicher Status: kein OP als
  geschlossen darstellen.
- **Artikel vor jeder Übergabe nachziehen** (Dauerauftrag des Autors vom 22.11.2026): Vor jeder Übergabe alle Artikel auf den
  Forschungsstand bringen, soweit seit dem letzten Abgleich neue Befunde dazugekommen sind: das Physik-Paper
  „One Object, Three Frames“ (`paper/physics-standalone/`; bis v5.6.0 auch die Physik-Ausgabe `qam/editions/v5_physics_article.tex`), die Wiki-Seiten Gesamtbild und Forschungsstand sowie den deutschen
  Preprint (`paper/preprint-de/`, Zenodo-Concept-DOI 10.5281/zenodo.24405552). Inhaltliche Änderungen über Zweig und PR; eine neue
  Zenodo-Version des Preprints nur mit Freigabe. In der Übergabe vermerken, welcher Artikel auf welchem Stand ist.
- **Hauptpaper bleibt Quelle** (Dauerauftrag des Autors vom 22.11.2026): Wird in einem Artikel (Physik-Paper, deutscher Preprint)
  ein Nachweis, eine Herleitung oder ein neuer Befund ergänzt, kommt er im selben Arbeitsgang als Runde in den Companion
  (ab v5-r01 `sources/research/parts/v5-research-layers.tex`, davor `v4100-post-release-layers.tex`), mit Beweis und Prüfung. Die Artikel verweisen auf diese Runde und geben
  sie verkürzt wieder; der Companion ist die maßgebliche Fassung.
- **Wiki:** Jede inhaltliche Änderung zieht `wiki/` im selben PR mit. Das Wiki gibt den Inhalt wieder, nicht nur Links.
- **Artikel mitziehen und DOIs verlinken** (Dauerauftrag des Autors vom 28.11.2026): Bei jeder neuen Companion-Version den deutschen Preprint
  (`paper/preprint-de/`) und das englische Physik-Paper „One Object, Three Frames“ (`paper/physics-standalone/`) mit einer neuen Fassung nachziehen.
  Die DOIs verlinken sich gegenseitig: in den Zenodo-Metadaten Companion `isSupplementedBy` Preprint und Paper, Preprint und Paper je `isSupplementTo`
  Companion und `references` das jeweils andere; im Text nennt jeder Artikel den Companion und den anderen Artikel mit DOI.
- **Physik-Ausgabe im Companion-Paket** (Entscheidung des Autors vom 28.11.2026): v5.6.0 erscheint noch mit beiden Ausgaben (Companion und
  Physik-Ausgabe „Graded carriers and physical readouts“). Ab v5.7.0 wird die Physik-Ausgabe nicht mehr mitgebaut; das englische Physik-Paper ist dann
  allein „One Object, Three Frames“ (`paper/physics-standalone/`, eigener Record). Umgestellt am 29.11.2026: Regel in `qam/tools/v5_document_set.py` (Physik-Ausgabe nur bis Version 5.6.0 laut
  `qam/editions/v5_release.json`; Prüfbau-Override `--physics-edition include|omit`), Quellen der Physik-Ausgabe bleiben für v5.0.0–v5.6.0.
- **Artikel zeigen den aktuellen Stand** (Dauerauftrag des Autors vom 29.11.2026, ab Preprint 0.6.0 und „One Object, Three Frames“ 1.3.0): Der Haupttext der
  Artikel gibt immer den aktuellen Stand wieder; neue Befunde werden in die passenden Kapitel eingearbeitet, nicht als Nachtrag angehängt. Zurückgezogene oder
  korrigierte Aussagen stehen nicht mehr mitten im Text. Hinten steht ein Anhang „Änderungen je Version“ (neu; korrigiert mit Begründung; frühere
  Vorhersage-Register und Verweis auf die frühere DOI). Der Companion bleibt append-only.
- **Vorhersagen je Version** (Dauerauftrag des Autors vom 28.11.2026): Jede öffentliche Version (Companion, Physik-Paper, deutscher Preprint)
  enthält einen datierten Abschnitt mit dem Modellstand und seinen Vorhersagen (Datum, DOI; ältere Versionen bleiben sichtbar). Für jede Vorhersage
  offen kennzeichnen, was hergeleitet, was gesetzt (Postulat, Setzung), was gemessene Eingabe und was nachträglich gefunden ist. Korrekturen nur in
  einer neuen Version mit Begründung (Modellfortschritt oder Fehler), nie Nachjustieren nach einer neuen Messung. Als Test zählt die Version, die vor
  der Messung festgeschrieben war. Maßgeblich ist das Register im Companion (zuerst Runde v4.10.0-r75 für v5.6.0).
- **Nummern:** Nächste freie H- und k-Nummer vor der Vergabe gegen `origin/main` prüfen (`git grep -n "H2[0-9][0-9]"`, Ordnernamen unter
  `notes/research/`); parallele Sitzungen vergeben ebenfalls Nummern. Stand 27.11.2026: nächste freie H212, k425.
- **Laufend pushen:** Änderungen während der Arbeit regelmäßig committen und pushen, nicht erst am Ende; Zwischenergebnisse laufender
  Rechnungen sofort melden.
- **Zenodo:** Nur `deposition_id` verwenden, nie `new_version_of`; jeder Zenodo-Schritt und jede neue öffentliche Version nur mit
  Freigabe des Autors; nach jedem Upload/Publish die Vorschau prüfen.
- **Wiki:** Absätze in `wiki/Offene-Probleme.md` sind mehrzeilig; nie „nach der ersten Zeile“ einfügen, sondern nach dem ganzen Absatz.
- **Ordner für neue Runden:** `notes/research/v4_10_0_rNN/` gehört zur alten v4.9.0-Serie. Die v4.10.0-Runden r01–r86 haben eigene
  Ordner `notes/research/v4_10_0_rNN_<thema>/` und stehen in `v4100-post-release-layers.tex`. Neue Runden (ab v5-r01, Entscheidung des Autors
  vom 30.11.2026) bekommen `notes/research/v5_rNN_<thema>/`; der Text kommt nach `sources/research/parts/v5-research-layers.tex`.
