# H417 · Ist unser Seed einer von vielen? Ergebnis

04.12.2026. Vorab-Notiz `Vorab_H417.md` (Commit 8c8bb3ef, vor der Rechnung). Rechnung `k647_landschaft_h417.py` → `k647_out.txt`
(Python, Modell k525 unverändert importiert); Gegenprobe `k647b_gegenprobe.wl` → `k647b_out.txt` (Wolfram, 40 Stellen, Massen aller
16 Kombinationen (D1–D4), größte relative Abweichung zu Python 3,6·10⁻¹³). Quellen: `Quellen_Multiversum.md`.

**Urteil: trägt teilweise** (nach Vorab-Regel). Die Landschaft hat N_phys = 85 physikalisch verschiedene Klassen aus 256 Konfigurationen;
unsere Klasse erfüllt das datenfreie Kriterium F0, aber 71 andere Klassen auch. Unser Seed ist **einer von vielen**; ausgezeichnet wird er
erst durch die anthropische Schwelle (äußere Zahl) und durch Daten. **Seed-Liste: Zahl gleich** (7 Zahlen, 2 Bits, 9 Setzungen).

## Zählungen
| Stufe | Klassen | Konfigurationen |
|---|---|---|
| alle | 85 | 256 |
| F0 materiefähig (datenfrei) | 72 | 96 |
| F0 ∧ F1 (m_ℓ < m_n − m_p = 1,2933 MeV, Hogan) | 24 | 32 |
| F2 Daten (χ² < 11,07, 5 FG) | 4 | 6 (alle auch F0 ∧ F1) |

Unsere Klasse hat genau ein Mitglied, χ² = 3,99. Kontrolle: Sie gibt am Registerpunkt sin²θ₁₂ 0,30405, sin²θ₁₃ 0,02180, sin²θ₂₃ 0,49449,
δ_CP 101,5° (Rohdifferenz ≤ 4,5·10⁻⁵, weil die Brannen-Massen mit φ auf 2·10⁻⁵ neben den gemessenen liegen; mit gemessenen Massen exakt 0)
und die Neutrinomassen 0,379 / 8,81 / 50,11 meV wie H227.

## Was welche Stufe festlegt (Achse für Achse)
| Achse | festgelegt durch | Befund |
|---|---|---|
| D1 Kernwinkel (K = ⅓ / ⅔) | F0 | K = ⅓ gibt drei gleiche Massen, alle 128 Konfigurationen eine Klasse (nicht blind, analytisch klar) |
| D4 Versatz Re-Sektor (π/6 ∓ φ) | F0 | π/6 + φ gibt b² = −0,0335 < 0, N̂ nicht reell. Das ist H245 (S11 legt mit S3 den Zweig fest), nicht neu |
| D2 Baumzuordnung (Im bei π/12 oder π/6) | **F1** | vertauscht: leichtestes geladenes Lepton 13,4 MeV bzw. 23,4 MeV > 1,29 MeV ⇒ Wasserstoff fängt sein Elektron ein. Materiefähig im Modell, aber ohne Atome (anthropisch, äußere Zahl) |
| D3 Versatz Im-Sektor (π/12 ∓ φ) | F2 | π/12 + φ: m_e 0,484, m_μ 152 MeV; besteht F1, scheitert an den Daten (χ² ≈ 2·10⁵) |
| D5 Ebene, D6 Zweig, D7 Lage, D8 Kante | F2 | vier Klassen im Datenfenster: unsere (3,99), Kante +1 (3,49), Ebene aus mit (D6, D7) = (+, +) oder (−, −) (je 8,99; δ_CP 91,1° bzw. 268,9°). D8 ist nur bei Ebene aus reine Schreibweise; bei festem λ, a₀ ändern D7 und D8 die Winkel (bei freiem λ, a₀ nach H347 Schreibweisen) |

## Was hergeleitet, gesetzt, nachträglich ist
- **Hergeleitet** (aus F0, im Bestand): nichts Neues. D1 ist analytisch, D4 ist H245.
- **Beobachtung, nicht als Herleitung gezählt:** Unter der Annahme „Kernpotential D4-invariant und stationär“ (H392) ließe F0 nur 45°
  übrig, also K = ⅔. Dann wäre Z2 zu „Kernpotential stationär unter D4“ umbenannt; diese Annahme steht nicht erzwungen im Bestand
  (H387, H390: Kanal und Vorzeichen offen). Umbenennung, kein Wegfall.
- **Anthropisch ausgewählt (äußere Zahl m_n − m_p):** die Zuordnung der Bäume in S3 (geladene Leptonen am Im-Baum π/12). Neu ist: Mit
  vertauschten Bäumen gäbe es im Modell eine Welt mit schwerem Elektron (13–23 MeV) und ohne Wasserstoff. Nach der Zählregel der
  Seed-Liste senkt das nichts, weil die Bedingung von außen kommt; es ist aber genau die Form, die Weinberg/Hogan als Auswahl beschreiben.
- **Durch Daten ausgewählt:** Vorzeichen des Im-Versatzes (Teil von S3), B1, B2, S4 und die Kante. Im Datenfenster bleiben vier Klassen;
  zwei davon (Ebene aus) unterscheiden sich in δ_CP (91° gegen 269°), das künftige Messungen trennen.
- **Gesetzt geblieben:** alles Übrige; die stetigen Messzahlen φ, m_τ, Δm²₃₁ waren nicht Teil der Landschaft.
- **Nicht blind:** D1 (vorab genannt); die Werte von D4 folgten aus H245. Blind waren F1 für die vertauschten Bäume und die Zählungen.

## Antwort auf Marcs Frage
Ja: Der Bestand selbst lässt eine kleine, endliche Landschaft zu (85 verschiedene Welten aus 8 offenen diskreten Wahlen), und 72 davon
sind im Modell materiefähig. Unser Seed ist darin nicht durch ein inneres Prinzip ausgezeichnet. Im Sinn der Literatur passt das Bild
„Anfangsbedingung plus Auswahl“: Eine Wahl (Baumzuordnung) fällt anthropisch, die übrigen nur durch Messung. Für ein echtes
Multiversen-Argument fehlt dem Bestand ein Maß über die Landschaft (welche Wahl wie wahrscheinlich ist); ohne Maß gibt es keine
Vorhersage im Sinn von Weinberg. Prüfbar bleibt: δ_CP trennt die vier Klassen im Datenfenster teilweise.

## Grenzen
- Landschaft nur diskret und nur über die acht vorab genannten Achsen; stetige Werte (φ, Skalen, β_sym) und strukturelle Setzungen wie
  S1, S2, S6, S8, S10 sind nicht variiert.
- F2 hängt an den gewählten Modellfehlern (0,1 % auf m_e, m_μ; symmetrisch 0,0155 auf sin²θ₂₃); δ_CP geht nicht ein.
- F1 ist nur eine Schwelle; Quarks und m_n − m_p kommen nicht aus dem Modell.

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg.

## Weggabel für Marc
1. **Maß über die Landschaft suchen** (Empfehlung): Gibt der Bestand eine Gewichtung der 8 Wahlen (z. B. Zählregel S2 oder HC-Gewichte
   S10 auf den Bits)? Nur mit Maß wird aus dem Ensemble eine Vorhersage.
2. Landschaft auf Quarks ausdehnen (Jaffe–Jenkins–Kimchi als Vorbild), dann wäre m_n − m_p modellintern.
3. Strang ruhen lassen; Ergebnis nur in den Artikeln als Einordnung erwähnen.
