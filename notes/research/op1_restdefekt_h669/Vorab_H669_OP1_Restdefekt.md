# Vorab-Notiz H669: OP1-Restdefekt-Inventur — lokale Schließung im erklärten Rahmen?

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** (partial): Register v5.16.0, Seed-Liste, H667/H668-Befunde und die r59-OP5-Formulierung liegen vor (nicht blind); blind ist die maschinelle Inventur selbst (Abhängigkeitsketten, Setzungs-Klassifikation, β-Konsistenz) und die Frage, ob Restdefekte gefunden werden. Autorzitat: „bekommen wir es hin, OP1 lokal zu schließen?“ → „ja“ (27.12.2026).

## Vorwissen geprüft

- **Issue #10 Abschlusskriterien:** Definition/Satz belegen; Restdefekt/Zusatzannahmen explizit; Herleitung oder begrenzter Ersatzsatz mit Abhängigkeitskette; Gegenbeispiele/negative Kontrollen.
- **r59-Template (Forschungsstand:4638):** „Unter den Null-Register-Annahmen … bleibt keine offene Klasse — OP5 ist im erklärten Rahmen lokal geschlossen und nur an der Grenze zur vollen Integration offen."
- **Register** `qam/recipes/data/register_v5_16_0.json`: 27 entries mit `depends_on`, 15 dependency blocks (frame/derived/set/measured/post_hoc), 21 model_state inputs (1 Zählpostulat S2, 1 daraus computed β_sym/γ_L, set/measured/derived).
- **H668 / v5-r183:** β_pair (DL/M–ABCK) = 0.54940564097452899867; Register-computed β_sym = 0.5494056410; Z1 = 0.5494056 (7 Stellen).
- **H667 / v5-r182 + H666 / v5-r181:** Ring-Zählfamilie generisch unter der H666-Bedingung; Abschlussbedingung „kein exaktes Nullwerden fast überall“ für OP1/C6.

## Aufbau

Skript `k944_op1_restdefekt.py` (k944), Ausgabe `k944_out.txt` + `k944_daten.json`; Gegenprobe `k944b_gegenprobe.py` (unabhängig, math/json), `k944b_out.txt`; `vergleich.json`. Rein json-basiert (kein mpmath nötig außer β-Vergleich).

## Frame und Versatz

Rechen-Frame: keiner — Register-/Buchführungsinventur (kein Frame, keine Übersetzung). Die Frame-Angabe der dependency blocks (M/T/…) wird nur auf Vollständigkeit geprüft. Offene Wahl: keine.

## Hypothesen und Kriterien

- **H669a (Kettenvollständigkeit):** Alle 27 entries haben `depends_on` ∈ dependency keys (15 blocks); alle 15 blocks haben frame + derived/set/measured/post_hoc; alle 21 model_state entries haben kind+class+source. Kriterium: 0 dangling references.
- **H669b (Restdefekt-Inventur):** Klassifikation der model_state-Einträge: wie viele sind aus dem Zählpostulat derived (β_sym-Kette), wie viele standalone set (Restannahmen: K=2/3, Brannen-Form, N-hat real, Mixing-Settings, Wörterbuch, copy=generation, share 2/3, sign bit, Achsenkonvention, Platzhalter CT-*/S1/V1, Seed-Liste), wie viele measured. Kriterium: jeder set-Eintrag hat ein `source`-Feld (rückverfolgbar); Bericht: Anzahl + Liste der Restannahmen.
- **H669c (β-Konsistenz):** |β_computed(register) − β_pair(H668)| < 1e-9 (dieselbe Zählkette); |β_Z1(7 Stellen) − β_pair| ≤ 5e-8 (Register-Rundungsgrenze). Kontrollwert: β_pair = 0.54940564097452899867 aus k943_daten.json.
- **H669d (Urteil, vorab festgelegt):** Bei a+b+c erfüllt: OP1 ist **im erklärten Rahmen (Frame M, Zählregel S2 mit C1, Readout γ_L=γ_M/γ_T) lokal geschlossen** im r59-Sinne — alle 27 Registerzeilen folgen aus der Abhängigkeitskette, Wurzel = model_state; Restdefekte = die explizit gelisteten Setzungen (H669b). Global offen bleibt die Herleitung aus der Kaskadendynamik; H666-Abschlussbedingung wird mitgeführt. Urteil „trägt teilweise“. Seed-Liste und Register unverändert. Kein OP wird global geschlossen dargestellt.

**Nachtrag vom 27.12.2026 (vor dem zweiten Lauf, nach dem ersten Lauf):** Der erste Lauf fand in den dependency blocks zwei Frames: M (14 blocks) und Horizon (1 block, H105, mit setting V1 „each horizon crossing a T quantum“). Kriterium d.1 wird präzisiert: deklarierte Frames sind {M, Horizon}; Horizon ist über V1 dokumentiert. Dieser Punkt des Laufs gilt als nicht blind (nachträglich gesehen).

## Folge, vorab festgelegt

Falls a–c nicht erfüllt (dangling refs, nicht rückverfolgbare Setzungen, β-Inkonsistenz > Toleranz): OP1 bleibt auch lokal offen, Befunde als Restdefekte benennen. Keine Aussage über OP2–OP5.
