# Tests, ehrlicher Status, Vorwissen, Seed-Liste

Teil der Regeln aus `AGENTS.md` (Wortlaut unverändert aus dem früheren Block „Für alle Modelle verbindlich“ bzw. „Arbeitsweise des Autors“; Einstieg: `AGENTS.md`).

- **QAM-Akte je Test:** Jeder neue Test HNNN bekommt nach der Ergebnis-Notiz mit `python -m qam.tools.htest_record make <ordner> --test HNNN --compare <vergleich.json>` eine QAM-Akte und eine MMA-Quittung (Hashes aller Dateien, Wertevergleich Python ↔ Wolfram-Gegenprobe, Blindheits-Kopf, Urteil; `notes/anleitungen/hypothese-testen.md` Abschnitt 4a, Entscheidung des Autors vom 21.12.2026). Die Tests vor dem 21.12.2026 sind mit `htest_record backfill` nachgetragen (nur Hashes und Urteil; Quittungen auf `guard`, offen je Test: Blindheits-Kopf, Wertevergleich); einen Wertevergleich für alte Tests nur auf ausdrücklichen Auftrag nachtragen.
- **Vorab-Notizen:** Jeder Test mit Entscheidungskriterium wird vor der Rechnung festgeschrieben und committet.
  Erkundungen ohne Vorab-Notiz heißen „Erkundung“.
- **Append-only:** Bestehende Runden werden nie umgeschrieben. Korrekturen kommen in eine neue Runde.
- **Keine Anhalte-Empfehlung als Standard** (Entscheidung des Autors vom 04.12.2026): Die frühere Regel „Bilanz der Setzungen nach zwei Runden mit ‚trägt teilweise‘ und Empfehlung, den Strang anzuhalten“ ist gestrichen. Ergebnis-Notizen und Antworten empfehlen nicht von sich aus „Strang anhalten“. Umbenennungen und gesetzte Eingaben bleiben ehrlich gekennzeichnet (hergeleitet / gesetzt / nur umbenannt). Vom Autor bereits angehaltene Stränge bleiben angehalten, bis er sie wieder aufnimmt.
- **Seed-Liste als Maßstab** (Entscheidung des Autors vom 02.12.2026, Anlass H347): `notes/research/Seed_Liste.md` führt, was das Modell
  zusammen als gesetzt braucht (Zahlen, Bits, strukturelle Setzungen). Jede Vorab-Notiz nennt, welchen Eintrag der Test senken könnte, und
  jede Ergebnis-Notiz, ob die Zahl der Einträge gesunken, gleich geblieben oder gestiegen ist. Ein Eintrag fällt nur weg, wenn er aus den
  übrigen hergeleitet ist (Urteil „trägt“); Umbenennen zählt nicht. Die Liste im selben PR fortschreiben. Rückwärts aus Messwerten
  bestimmte Größen heißen „rückwärts bestimmt“ und zählen nicht als Herleitung.
- **Runde bei gefallenem Seed-Eintrag selbstständig** (Auftrag des Autors vom 05.12.2026): Sobald nachgewiesen ist, dass ein Bit oder ein Input der Seed-Liste nicht mehr gebraucht wird, weil er aus dem Modell selbst folgt, und keine weiteren Prüfungen dazu offen sind, baut der ausführende Thread die zugehörige Companion-Runde ohne Rückfrage ein (samt Wiki und Übergabe; Merge wie üblich bei grüner CI). Die Streichung des Eintrags selbst bleibt Entscheidung des Autors.
- **Ehrlicher Status:** offene Probleme (OP1–OP5, C5, C6/T2) nicht als geschlossen darstellen. Die Guards stehen im
  jeweiligen Ledger der Runde.
- **Gesamtbild zuerst:** vor inhaltlicher Arbeit `wiki/Gesamtbild.md` lesen (Mindmap, Thesen T1–T15, Dokumentkarte) und jede Einzelfrage dort einordnen.
- **Vorwissen-Pflicht:** vor jeder neuen Hypothese das Repo nach Vorbefunden durchsuchen: `notes/research/predictions/`, die Notizen und Skripte unter `notes/research/v4_10_0_*/`, `analysis/OP5_*`. Die Fundstellen kommen in einen Abschnitt „Vorwissen geprüft“ der Vorab-Notiz. Für OP5 gilt der Abschnitt „Bereits beantwortet“ in `notes/anleitungen/op5-vergleichsmodell-rechnen.md`.
- **Suchrichtung prüfen:** Bei Wiederaufnahme, vor einem größeren Rechenlauf und nach zwei Varianten mit derselben offenen Voraussetzung prüfen, ob eine Rückwärtssuche günstiger ist. Ziel und notwendige Bedingungen festhalten, daraus Kandidaten erzeugen oder ausschließen und vorhandene QAM-Regeln, Prämissen und Belege abgleichen. Erst danach weitere Kandidaten simulieren. Fehlt einer Modellroute eine native Operation, diese Lücke direkt untersuchen und Modelloptimierung nur bei einer konkreten offenen Modellfrage fortsetzen.
- **Nicht blind = offen sagen:** Steht das Ergebnis vor der Rechnung analytisch fest, wird es als Erkundung oder ausdrücklich „nicht blind“ geführt, nicht als blinder Test. Nachträglich Gefundenes wird als nachträglich markiert. Jede neue Ergebnis-Notiz beginnt mit dem Blindheits-Kopf (`test:`, `blind: yes|partial|no`, `not_blind: [...]`, Vorlage in `notes/anleitungen/hypothese-testen.md` Abschnitt 4; Entscheidung des Autors vom 21.12.2026); bestehende Notizen bleiben unverändert.
- **Zurückgestellte Ideen:** `notes/research/v4_10_0_w1/Zurueckgestellte_Ideen.md` führt Ideen des Autors mit Auslösern (I1–I6). Beim Start und immer, wenn ein Ansatz scheitert, die Auslöser prüfen; trifft einer zu, die Idee dem Autor als möglichen Ausweg vorschlagen.
- **Hergeleitet vs. angepasst:** In jeder Ergebnis-Notiz offen trennen, was hergeleitet, was gesetzt/angepasst und was nachträglich
  gefunden ist. Urteile: trägt / trägt teilweise / widerlegt.
- **Wenn eine Vermutung nicht trägt:** zuerst die Eingaben einzeln mit Stichproben durchgehen, dann variieren (stochastische Suche);
  für jeden Sektor einzeln die nötige Konfiguration suchen und vergleichen, was gesetzt sein muss (HS-Stufe beachten).
- **Vor „von Daten disfavorisiert“:** prüfen, ob die Vorhersage in den Materie-Frame übertragen ist (für Mischung Maske mit
  ε = artanh β_sym, H45).
- **Offene Vorzeichen** sollen aus der finalen Feldgleichung folgen, nicht gesetzt werden.
