# Ergebnis H354 (k582): Die Drehregel aus k581 hält auf der echten Lichtlinie nicht

Stand 02.12.2026. Vorab-Notiz: `Vorab_H354_Drehung_um_den_Ring.md` (Commit fcc0992, vor der Rechnung). T1 blind, T2 nicht blind (Überschlag vorab
im Kopf), T3 Kontrolle.

## Urteil
**Widerlegt** (T1 außerhalb des m_W-Fensters). Der Treffer aus k581 hängt daran, dass die Drehung längs der Seele des Rings gezählt wird. Auf dem Weg
der Lichtlinie selbst gibt dieselbe Regel β = 0,6758.

## Befund
**Gründe gesucht (vor der Rechnung, Tabelle in der Vorab-Notiz).**
- Hergeleitet ist nur r/R = β: Die Hopf-Schicht über θ_H hat sin χ = sin(θ_H/2) = β (Companion); stereographisch gilt r/R = sin χ exakt.
- Die vier vollen Drehungen lassen sich als eindeutige Auswahl schreiben: Periode 2π, kleinste Lösung im Grundbereich χ ≤ 45°. Diese Regel wurde nach Sicht der Zahl formuliert.
- Das Vorzeichen −2 arctan(3/√2) ist die glatte Torus-Klebung des Bestands.
- Ohne Grund bleiben drei Annahmen: Sphärenradius = Wandeinheit, K = 2 längs der Ringachse und der gleiche Drehsinn.

**T1 (blind).** Torus r = 1, R = 1/β, Lichtlinie wie H352 (w = 1). Ihre Bogenlänge liegt deutlich über dem Umfang der Seele, weil die Linie sich
einmal um den Schlauch windet und zwischen innen und außen wechselt.

| β | Bogenlänge L | Umfang der Seele 2πR | Überschuss |
|---|---|---|---|
| 0,5 | 14,1023 | 12,5664 | 1,536 |
| 0,5494 | 13,1424 | 11,4363 | 1,706 |
| 0,7 | 11,1956 | 8,9760 | 2,220 |

Lösungen von 2L(β) = τ₀ + 2πk: Für k ≤ 3 gibt es keine Lösung. **k = 4 gibt β = 0,6757632** (Python) bzw. 0,6757642 (Wolfram), k = 5 gibt 0,4791
und k = 6 gibt 0,3786. Die Regel wählt k = 4.
- Der Wert liegt +23,0 % über β_sym, außerhalb des Fensters [0,54907; 0,54978]; dazu gehörte m_W = 85,44 GeV.
- Keine der Lösungen liegt nahe β_sym.

**T2 (nicht blind).** Nimmt man die Seele (k581) und verlangt, dass die Wand mit Tiefe ½ ln 3 bei freier Rate K dasselbe β liest, folgt
K_sc = 1,999493 und β_sc = 0,549278 (m_W = 80,3560 GeV). Beides liegt im jeweiligen Fenster, wie der Überschlag erwartet hatte. Das heißt nur: Die
Seelen-Regel und die Wand mit Tiefe ½ ln 3 widersprechen sich innerhalb der Fenster nicht. Ein Grund ist das nicht.

**T3 (Kontrolle).** Mit zufälligem Einlaufwinkel und gleicher Regel auf der Bogenlänge: 0 von 400 Läufen im Fenster (Lösungen 0,49 … 0,71). Die
Regel auf der Linie trifft also weder hier noch zufällig.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** r/R = β für die Hopf-Schicht; Bogenlänge und Lösungen T1 (beide Werkzeuge, Abweichung 1·10⁻⁶); T2.
- **Gesetzt:** Sphärenradius = Wandeinheit, K = 2 längs des Weges, gleicher Drehsinn; Lichtlinie wie H352 (φ ∝ s, Hals vernachlässigt, w = 1).
- **Nachträglich:** der Kandidat aus k581 (Seele) samt Auswahlregel. Er bleibt eine Zahlennähe ohne Grund. Unter der Regel, die die Drehung dort
  zählt, wo die Linie läuft, verschwindet er.

## Folge (wie vorab festgelegt)
- Register unverändert (Zählpostulat), OP1 offen.
- Kandidat k581 nur als Zahlennähe an der Seele festgehalten. Vorschlag: Strang „Grund für β aus dem Ring“ ruhen lassen.
- Eine Seelen-Lesart wäre nur zu retten, wenn die Kräuselung nicht mit der Lichtlinie, sondern mit der Achse des Rings läuft. Das wäre eine neue
  Setzung, die erst nach diesem Ergebnis formuliert wäre.

## Werkzeuge und Grenzen
Python: Bogenlänge auf 400 000 Punkten, brentq (`k582_test_h354.py`, `k582_out.txt`). Wolfram Language unabhängig: analytische Ableitungen,
NIntegrate, FindRoot (`k582b_gegenprobe.wl`, `k582b_out.txt`). Wolfram meldete nur eine Warnung zu undefinierten Symbolen vor ihrer Definition. Qiskit
und HDL sind nicht einschlägig.

Grenzen: Der Torus ist idealisiert (fester Schlauchradius 1, kein Hals). Auf dem echten gestreckten Ring ist der Schlauch an den Spitzen dünner; das
verkürzt die Bogenlänge, ist aber nicht gerechnet.
