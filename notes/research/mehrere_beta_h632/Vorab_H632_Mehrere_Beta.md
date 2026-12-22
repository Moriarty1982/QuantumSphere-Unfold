# Vorab-Notiz H632: Mehrere β_sym – sieht die W-Masse den Zählwert und die τ-Masse den Wandwert?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Auftrag des Autors vom 22.12.2026 („was wäre wenn es mehrere beta_sym gibt?“,
Bestätigung „ja“ zum Vorschlag, diese Zuordnung zu prüfen).
Nummern: H632, k907 (gegen main 4d45ef1 geprüft), Runde voraussichtlich v5-r149.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur lesend);
Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** überwiegend nicht blind. Nicht blind: Teil a (k527: m_W verlangt β = 0,549429 ± 0,000182, m_τ über
H102 β = 0,549257 ± 0,000065, Abstand 0,9σ; Zählwert −0,13σ / +2,27σ, ½ ln 3 −0,67σ / +0,75σ) und die Zuordnung selbst (nach
Sicht dieser Zahlen gewählt). Die Erwartung zu Teil d (Vorwissen fand keine Stelle) ist bekannt. Blind: Teil b (welche weiteren
Register-Zeilen an β hängen und was eine Klassenregel dort gibt), Teil c (Zufallskontrolle) und die Zahlen von Teil e.

**Abgrenzung zu angehaltenen Strängen:** „β_sym läuft“ (H323), „β aus dem Ring“, „Grund für die Tiefe“ und das ruhende Wandbild
für β_sym bleiben angehalten. Dieser Test leitet keinen der beiden Werte her und lässt β nicht laufen; er fragt nur, ob der
Bestand eine Regel hat, die zwei vorhandene Werte auf Messgrößen verteilt. Der Autor hat diese Frage am 22.12.2026 selbst gestellt.

## Frage

Das Modell führt zwei nahe Werte: β_Z = 0,5494056410 (Zählpostulat, Register) und β_W = ½ ln 3 = 0,5493061443 (Tiefe an der
Wand, Alternativlesart, nicht registriert). Gibt es im Bestand einen Grund, dass m_W den Zählwert und m_τ (Lesart H102) den
Wandwert sieht, und beschreibt eine solche Zuordnung die Daten besser als ein einziger Wert?

## Vorwissen geprüft

- `abhaengigkeiten_modellgroessen_k525/k525_modell.py`: m_W = m_Z·γ_L/√(1 + γ_L²) mit γ_L = (1 + β²)/(1 − β²) (β als Geschwindigkeit,
  cot θ_W = γ_L gesetzt, P7). H102: Φ_e = π/4 − γ_M/2 mit γ_M = γ_L(β)·ln 2/(π√3); m_τ hängt an β **nur über γ_M** (γ_T fest).
  „m_τ sieht ½ ln 3“ ist also γ_M′ = γ_L(½ ln 3)·γ_T = 0,2374758, das ist E4 aus H492 und verletzt die Zählgleichung in M um
  4,72·10⁻⁴.
- `abhaengigkeitsnetz_k526/k527_out.txt`: Zahlen wie oben; gemeinsam alle sechs 0,549277 ± 0,000062, χ²/FG = 5,33/5; „m_W und m_τ
  (H102) liegen 0,9σ auseinander, das χ² ist unauffällig.“ Messwerte: m_W = 80,3625 ± 0,0079 GeV, m_τ = 1776,93 ± 0,09 MeV,
  m_Z = 91,1880 ± 0,0020 GeV.
- H491 (trägt teilweise): nur m_W trennt die zwei Werte (4,318 MeV); „two different translations“. H492: keine Ergänzung E1–E5
  erfüllt B1–B4, E4 ist „the register with another β“. H494: H102 ohne Zählung sitzt besser (E4 +0,75σ, Register +2,27σ,
  Selbstbezug +0,41σ), kein Grund im Bestand. H584/H585 (β_S = 0,5494175091, „kein zweiter Wert“), H589 (β_sym ist nicht tanh
  der Tiefe), H590, H623 (β₄ = 0,5495044, widerlegt), H271, H276, H288, H486 (Tiefe und „β = Tiefe“ gesetzt), H323, H373.
- Register v5.16.0: `H15-mW` 80,3615 GeV (Zählung), `H102-mtau` 1777,134 MeV (heute +2,3σ, Relation nachträglich gefunden, 154
  Versuche); ½ ln 3 unter `not_registered`. Seed-Liste: Z1 hängt an S2; ½ ln 3 ist kein Eintrag.
- Kein früherer Test verteilt zwei β-Werte auf Messgrößen (nächster: H491, global verglichen).

## Aufbau (gesetzt, mit Herkunft)

Werte: β_Z, β_W wie oben; zusätzlich berichtet β_S = 0,5494175091 (Wandkette). Stellungen: **E_Z** (alles mit β_Z, Register),
**E_W** (alles mit β_W), **S** (Spaltung des Auftrags: m_W mit β_Z, m_τ mit γ_M′ aus β_W), **S̄** (umgekehrt). Für Teil b alle
Zeilen des Registers v5.16.0, deren Wert von β, γ_L, γ_M oder ε = artanh β abhängt (Liste aus `register_v5_16_0.json` und
k525/k526 maschinell bestimmt, mit Messwert und Fehler wie in k526/k527).

## Frame und Versatz

In m_W ist β eine Geschwindigkeit (Lorentz-Faktor γ_L zwischen M und M̄, Materie-Frame); der Wandwert ist eine Rapidität/Tiefe
an der Wand zu M (H276/H288), in die Formel als β eingesetzt („β = Tiefe“, gesetzt). Das sind zwei Übersetzungen (H491); der
Test vergleicht genau diese gemischte Verwendung, sie ist sein Gegenstand. Übertragene Varianten werden mitgerechnet: der
Wandwert als Rapidität gelesen, β = tanh(½ ln 3) = ½ (E5, bekannt: weit daneben), und der Zählwert als Rapidität,
η = artanh β_Z, in beiden Formeln (berichtet, kein Kriterium).

## Kriterien

**a (Daten für m_W und m_τ, nicht blind).** χ² aus zwei Zügen für E_Z, E_W, S, S̄ (Handwerte: 5,17; 1,02; 0,58; 5,6).
Erfüllt, wenn χ²(bester Einzelwert) − χ²(S) ≥ 4. (Erwartung: 0,44, nicht erfüllt.)

**b (Klassenregel, blind).** Jede β-abhängige Register-Zeile bekommt drei Merkmale: (K1) β geht nur über γ_M ein / über γ_L bzw.
β selbst; (K2) Lepton-Sektor / elektroschwach-kosmologisch; (K3) Zeile nutzt ε = artanh β (Rapidität) / nicht. Drei Regeln:
R1 „nur-γ_M-Zeilen sehen den Wandwert“, R2 „Lepton-Zeilen sehen den Wandwert“, R3 „Rapiditäts-Zeilen sehen den Wandwert“, jeweils
der Rest den Zählwert. Erfüllt, wenn mindestens eine Regel (i) m_W dem Zählwert und m_τ dem Wandwert zuordnet, (ii) über alle
β-abhängigen Zeilen χ²(bester Einzelwert) − χ²(Regel) ≥ 4 erreicht und (iii) keine einzelne Zeile unter der Regel um mehr als 1
in |z| schlechter wird als unter E_Z.

**c (Zufallskontrolle, blind).** Alle 2ⁿ Zuordnungen der n β-abhängigen Zeilen auf {β_Z, β_W} (bei n > 16: 20 000 zufällige,
Saat 632). Erfüllt, wenn der Anteil der Zuordnungen mit χ² ≤ χ²(beste Regel aus b) höchstens 5 % ist **und** b (ii) gilt.

**d (Bestand).** Erfüllt, wenn eine Bestandsstelle sagt, dass die Phase Φ_e bzw. die Leptonmassen an der Wand (Tiefe, u² = 0)
gelesen werden, während cot θ_W über das Zählverhältnis läuft, oder allgemein zwei γ_M (eines für das Verhältnis γ_L, eines für
Φ_e) führt. Gezielte Suche (Φ_e, „π/4 − γ_M/2“, H102 mit „Wand“/„wall“/„depth“/„Tiefe“, „two counting“, „beide Zählungen“, E4)
in notes/research und den Schichtdateien; Fundstellen wörtlich in `k907_bestand.txt`.

**e (Ausblick, blind in den Zahlen, kein Kriterium).** Für künftige Fehler (m_W ± 0,5 MeV, m_τ ± 0,05 MeV, als Annahmen
gekennzeichnet): bei welchen Zentralwerten wären E_Z, E_W und S je mit ≥ 3σ unterscheidbar; Tabelle der vier Fälle (m_W bei
Zähl- oder Wandwert × m_τ bei Zähl- oder Wandwert).

## Urteil nach Wortlaut

- **trägt:** d erfüllt und (a oder b mit c) erfüllt.
- **trägt teilweise:** genau eines von d und „a oder (b mit c)“ erfüllt.
- **widerlegt:** d nicht erfüllt, a nicht erfüllt und b mit c nicht erfüllt (weder Grund noch Bedarf für zwei Werte).

## Seed-Liste

Zwei Werte mit einer Zuordnungsregel wären eine zusätzliche Setzung (Zahl stiege), außer die Regel folgt aus dem Bestand (d).
Der Test kann keinen Eintrag senken. Erwartung: Zahl bleibt gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register unverändert.

## Werkzeuge

Python (`k907_test_h632.py`, Ausgabe `k907_out.txt`, Funktionen aus k525/k527 importiert), Wolfram Language als Gegenprobe
(`k907b_gegenprobe.wl`, `k907b_out.txt`: m_W, m_τ über H102 und die χ² unabhängig neu, hohe Präzision), `vergleich.json` mit
höchstens 64 Dezimalwerten. Qiskit ist nicht geeignet (keine Schaltung). Messwerte wie in k527 (Stand 30.11.2026), nicht neu am
Original geprüft.
