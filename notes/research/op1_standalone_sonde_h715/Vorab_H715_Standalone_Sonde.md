# Vorab H715 (k990, v5-r229): OP1-Standalone-Sonde — Status-Audit der 13 standalone set-Zeilen (v5-r184) gegen den Bestand

**Zeitpunkt:** vor der Rechnung, 30.12.2026 (Commit dieses Vorabs). **Autor:** „weiter“ (nach H714: Komplettierung der Issue-#10-Restdefekt-Inventur; H692 auditierte die 7 β-LB, H714 die 4 Massen-LB — die 13 standalone set-Zeilen aus v5-r184 wurden nie je Zeile auf Entlastung/Herkunft/Widerlegung geprüft).
**Blindheit:** teilweise blind — v5-r184 (13-stellige Liste im Tex), H689 (14 set = 13 standalone + 1 β-Kette), H692/H693 (eliminations-negativ), H708 (K = 2/3 extern), H711 (d3/P8 isoliert), H714 (Restdefekt v2 = 11 kanaltragend) lagen vor; blind ist allein der je-Zeilen-Status gegen den Bestand.

## Auslöser-Check (vorab, 30.12.2026)

- **H96-Auslöser (DESI DR3 BAO allein / Euclid): nicht gefeuert.** Websuche: DR3-BAO-alone-Ergebnisse sind nicht erschienen; aktuell ist DR2 (H96-Interim existiert: DESI DR2 Ω_m = 0,2970 ± 0,0075, H112 +0,41σ); das DR1-BAO-alone (Ω_m = 0,295 ± 0,015) ist älter als der Interim. Euclid DR1-Kosmologie ~Juni 2027.
- Ausweg-Liste: kein Auslöser getroffen.

## Vorwissen geprüft

- `sources/research/parts/v5-research-layers.tex` v5-r184.2b: „Residual defects (the 13 set assumptions): K=2/3 (postulate J), Brannen form + H99 sector assignment, N̂ real (Re sector), one-field mixing + circulant/tree level, θ₁₂ correction from G_anti only, dictionary copy↔edge, copy=generation, share 2/3 (masses o_k, currents c_k=(2/3)o_k), sign bit S-Â, axis convention F, placeholders CT-001/002/004 + S1 + V1, Seed list (6/1/8) as bookkeeping“ — 12 namentlich, plus die β-Werte-Zeile (class set, „computed from the postulate“) als 13. Zeile der Registrierung: `qam/recipes/data/register_v5_16_0.json`, model_state, 14 set-Zeilen (Zeile 1 = Zählregel = β-Ketten-Wurzel, Zeilen 2–14 = die 13 standalone).
- H692 (k967): 7 load-bearing set-Items der β-Kette; H693: 13 standalone „nicht aus dem Bestand herleitbar“ (eliminations-negativ, Stand v5-r207); H714 (k989): Restdefekt v2 = 7 + 4 = 11 kanaltragend, 2 Entlastungen (J/K = 2/3 extern, H708; Skalar-Prämisse als Selektor, H710).
- Nummern: H715/k990 frei (github/main max H714/k989, keine offenen PRs).

## Aufbau (k990, Audit — kein Modelllauf)

- **K0 (Register-Reproduktion):** 27 entries, 15 blocks, 21 model_state; Klassen 14 set / 3 measured / 3 derived / 1 derived (S6/S8/B4); 44 set-Items in Blöcken; β-LB 7 (H692-Methode); β_sym-Token vorhanden. Schranke: exakt (Integer-Gleichheit).
- **H715a (Zeilen-Identifikation):** Die 13 standalone = model_state set-Zeilen 2–14, jede mit ihrem Registertext identifiziert (r2 β-Werte, r3 J→K=2/3, r4 Brannen+H99, r5 N̂ real, r6 Einfeld/zirkulant, r7 θ₁₂ aus G_anti, r8 Wörterbuch-Kopie↔Kante, r9 Kopie=Generation, r10 Anteil 2/3, r11 Vorzeichenbit S-Â, r12 Konvention-F-Achse, r13 Platzhalter CT-001/CT-002/CT-004 + S1 + V1, r14 Seed-Liste als Bookkeeping). Kriterium: 13/13 identifiziert.
- **H715b (Status-Scan):** Quellen: alle `Ergebnis_*.md` unter `notes/research/` (701 Dateien) plus `notes/research/abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md` plus `wiki/Offene-Probleme.md`. Je Zeile feste Schlüssel-Muster (r2: β-Kette/Zählkette/beta chain; r3: postulate J / K = 2/3 / K=2/3 / Gleichberechtigung J; r4: Brannen; r5: N-dach/N-hat/N̂/Re-Sektor; r6: zirkulant/circulant/Einfeld/one-field; r7: G_anti/G-anti; r8: Wörterbuch/dictionary; r9: Kopie = Generation / copy = generation; r10: Anteil 2/3 / share 2/3 / c_k=(2/3)o_k; r11: Vorzeichenbit/sign bit/S-Â/S-A-hat; r12: Konvention F / Convention F; r13: CT-001/CT-002/CT-004; r14: Seed-Liste/seed list). Fenster ±250 Zeichen um den Treffer; Status-Token im Fenster: **entlastet** („extern bestätigt“, „extern best“, „entlastet“, „daten-erzwungen“), **hergeleitet** („hergeleitet“, „erzwungen“, „erzwingt“, „belegt“, „folgt“), **widerlegt** („widerlegt“), **bleibt gesetzt** („gesetzt“, „Setzungsstück“, „Postulat“, „setting“). Zeilen-Status = jüngster statusbehafteter Treffer (Rang: H-Nummer aus Ordner-/Dateiname, sonst 0, dann Pfad); jeder statusbehaftete Treffer mit Fundstelle und Zitat. Kein statusbehafteter Treffer → **unverändert** (mit Unterunterscheidung: Schlüssel erwähnt ohne Status / nicht erwähnt).
- **H715c (Konsolidierung):** Standalone-Restdefekt v2 = Zahl der Zeilen ohne Entlastung/Herkunft/Widerlegung (Status „unverändert“ oder „bleibt gesetzt“); Entlastungs-/Herkunftsliste mit Zitaten; Gesamt-Inventar OP1 nach H714: 7 β-LB (davon 2 extern entlastet, H708) + 13 standalone (je Zeile Status) + 4 Massen-LB (d3/P8, Koide-Ansatz, Doppel-Anker-Konvention, Skalar-Prämisse[als Selektor entlastet]). Kriterium: Restdefekt als Zahl + Liste, keine Lücke.
- **H715d (negative Kontrolle):** (i) Bookkeeping-Zeile r14 wird nach Register-kind als Bookkeeping klassifiziert (kein physikalischer Status), nicht via Scan. (ii) 0 Zeilen ohne Klassifikation, 0 statusbehaftete Treffer ohne Zitat. (iii) H96-Anteil in r13 wird als datenblockiert markiert (H96-Auslöser nicht gefeuert, DR3 nicht erschienen — Websuche 30.12.2026). (iv) Spezifität: Fenster-Status-Token muss zum Zeilen-Thema passen — Treffer, deren Status-Token eindeutig zu einem anderen Gegenstand gehört, werden als Nebenfund berichtet, nicht klassifiziert (transparent in der Ausgabe).

## Frame und Versatz

Audit, kein Rechenlauf, keine Zahlenabbildung — Werkzeug ist Textparsing, die Frame-Werkzeug-Matrix ist nicht am Werk. Die auditierten Runden rechnen im M-Frame (T6, thm:symmetric-frame); Ruhemassen invariant; keine Übersetzung nötig, das Audit ändert kein Urteil der auditierten Runden.

## Hypothesen und Kriterien

- **H715a:** 13/13 Zeilen identifiziert (jede mit Registertext aus model_state).
- **H715b:** 13/13 mit Status klassifiziert (entlastet / hergeleitet / widerlegt / bleibt gesetzt / unverändert / bookkeeping), jede nicht-unveränderte Zeile mit Fundstelle + Zitat.
- **H715c:** Standalone-Restdefekt v2 als Zahl + Liste; Gesamt-Inventar komplett.
- **H715d:** 0 Zeilen ohne Klassifikation, 0 Status ohne Zitat, Bookkeeping-Zeile korrekt, H96-Datenblockade markiert.
- **Kontrolle K0:** Register-Reproduktion exakt. Schranken nicht lockern.
- **Urteil:** **trägt**, wenn K0 exakt, H715a 13/13, H715b 13/13, H715c lückenlos, H715d erfüllt. **Trägt nicht**, wenn irgendeine Lücke (Zeile ohne Identifikation oder Status, Status ohne Zitat, K0-Reproduktion scheitert — dann Unterschied benennen).
- **Erwartung vorab (nicht bindend):** r3 entlastet (H708, extern bestätigt); r13-Anteil CT-002/H102 bleibt gesetzt (H711/H714: d3/P8 isoliert); die meisten übrigen Zeilen unverändert — der Wortlaut entscheidet.

## Folge, vorab festgelegt

- Trägt: Die Issue-#10-Restdefekt-Inventur ist je Zeile komplett: 7 β-LB (H692) + 13 standalone mit je-Zeilen-Status (diese Runde) + 4 Massen-LB (H714). OP1 bleibt offen — dokumentiert, nicht getilgt; kein OP wird als geschlossen dargestellt. Nächster Sinn: die verbliebenen unveränderten standalone-Zeilen benennen, wo eine Herleitung oder ein externer Anker sinnvoll angreifen könnte; H96 bleibt datenblockiert bis DR3/Euclid.
- Trägt nicht: Lücken offen benennen; die Inventur bleibt bei H714-Stand (β-LB + Massen-LB klassifiziert, standalone nur gezählt).

## Guard

Seed-Liste 6/1/8 unverändert (r14 bleibt Register-Bookkeeping-Zeile, unverändert); Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre). Audit-Familie, keine Modell-Änderung. Gegenprobe k990b (andere Fenstergröße, andere Token-Reihenfolge, umgekehrte Scans), `vergleich990.json`.
