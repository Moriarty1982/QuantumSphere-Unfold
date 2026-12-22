---
test: H632
blind: partial
not_blind: ["Teil a (k527: verlangte beta aus m_W und m_tau, 0,9 sigma auseinander; Zuordnung nach Sicht dieser Zahlen gewaehlt)", "Erwartung zu Teil d (Vorwissen, H494: kein Grund im Bestand)", "uebertragene Variante beta = 1/2 (E5, H271)"]
---

# Ergebnis H632 (k907): Für zwei β-Werte gibt es weder einen Grund im Bestand noch einen Bedarf in den Daten

**Stand:** 22.12.2026. Vorab-Notiz: `Vorab_H632_Mehrere_Beta.md` (Commit 5725fc2, vor der Rechnung, unverändert). Rechnung
`k907_test_h632.py` (Ausgabe `k907_out.txt`: a FAIL, b FAIL, c FAIL), Bestandssuche `k907_bestand.txt`, Gegenprobe
`k907b_gegenprobe.wl` (Ausgabe `k907b_out.txt`), Commit 9e58329.
Modell: Hypothese, Kriterien und Urteil Claude Fable 5.2 (Cloud-Thread); Bestandssuche, Rechnung und Gegenprobe Subagenten
(Claude Sonnet 5.6) und Wolfram Language (MCP).

## Urteil

**Widerlegt nach Wortlaut der Vorab-Regel (a, b mit c und d nicht erfüllt).** Die Zuordnung „m_W sieht den Zählwert, m_τ den
Wandwert“ beschreibt die Daten nicht messbar besser als der Wandwert allein, keine Klassenregel trägt sie, und keine
Bestandsstelle führt zwei γ_M oder liest die Phase Φ_e an der Wand. Die Frage bleibt durch künftige Messungen entscheidbar
(Teil e).

## Befunde

**a (m_W und m_τ, nicht blind).**

| Stellung | m_W [GeV] | m_τ [MeV] | z_W | z_τ | χ² |
|---|---|---|---|---|---|
| E_Z: alles Zählwert (Register) | 80,361486 | 1777,134 | −0,13 | +2,27 | 5,16 |
| E_W: alles ½ ln 3 | 80,357167 | 1776,997 | −0,67 | +0,75 | 1,01 |
| S: m_W Zählwert, m_τ Wandwert | 80,361486 | 1776,997 | −0,13 | +0,75 | 0,58 |
| S̄: umgekehrt | 80,357167 | 1777,134 | −0,67 | +2,27 | 5,60 |

χ²(E_W) − χ²(S) = 0,44 < 4. Die Spaltung gewinnt gegen den Wandwert allein fast nichts; was die Daten heute zeigen, ist die
bekannte Spannung von H102 mit dem Zählwert (+2,27σ), nicht ein Bedarf für zwei Werte. Ein frei angepasstes einzelnes β
erreicht 0,79. β_S (Wandkette) allein gibt 6,01.

**b (Klassenregel, blind).** β-abhängig mit Messwert sind nur vier Zeilen: m_W, m_τ (H102), Ω_m, sin²θ₁₂ (H9); die letzten zwei
ändern sich zwischen den Werten um weniger als 0,02σ. χ²: E_Z 6,08, E_W 1,89; R1 (nur-γ_M-Zeilen an der Wand) 1,49; R2
(Lepton-Zeilen an der Wand) 1,46; R3 (Rapiditäts-Zeilen an der Wand) 6,08 bzw. in der zweiten Lesart 1,93. R1 und R2 ordnen wie
im Auftrag zu, verbessern aber nur um 0,40 bzw. 0,43 (Schwelle 4). Die Zeilen H42/H46 (Maske ε) haben nur Schranken und gehen
nicht ins χ².

**c (Zufallskontrolle).** 2 von 16 Zuordnungen sind mindestens so gut wie die beste Regel (Anteil 0,125).

**d (Bestand, nicht erfüllt).** H102-Vorab Z. 14: „Φ_e = 3θ_e = π/4 − γ_M/2 mit γ_M = 0,237533 aus der Zählregel“. H492 Z. 40:
E4 ist „keine Ergänzung der Kette, sondern das Register mit einem anderen β“. H494 Z. 25: der Winkel der Tiefe als γ_M fällt aus
(m_τ = 1635,79 MeV); Z. 47: „Kein Grund im Bestand. Die Bindung an γ_M ist nachträglich“. Keine gesichtete Stelle führt zwei
γ_M. Die Suche war musterbasiert, nicht vollständig.

**Frames.** Als Rapidität übertragen passt nichts: β = tanh(½ ln 3) = ½ gibt m_W 78,19 GeV und m_τ 1718,3 MeV; der Zählwert
als Rapidität eingesetzt gibt 83,22 GeV und 1895,4 MeV.

**e (Ausblick, Annahmen: m_W ± 0,5 MeV, m_τ ± 0,05 MeV).** Die zwei Werte liegen in m_W 4,32 MeV und in m_τ 0,137 MeV
auseinander. Abstand in σ je Fall:

| m_W bei / m_τ bei | E_Z | E_W | S |
|---|---|---|---|
| Zählwert / Zählwert | 0 | 9,1 | 2,7 |
| Zählwert / Wandwert | 2,7 | 8,6 | 0 |
| Wandwert / Zählwert | 8,6 | 2,7 | 9,1 |
| Wandwert / Wandwert | 9,1 | 0 | 8,6 |

Die Spaltung wäre nur im Fall „m_W beim Zählwert, m_τ beim Wandwert“ nötig, und dort trennt sie sich vom Zählwert allein nur
mit 2,7σ (in m_τ). Mit dem Modellfehler aus m_Z (1,76 MeV) sinken 9,1 auf 3,6 und 8,6 auf 2,4.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet: nichts Neues; die Zahlen folgen aus den Registerformeln.
- Gesetzt (blieben es): cot θ_W = γ_L (P7), die Relation H102 (P8, nachträglich gefunden, 154 Versuche), „β = Tiefe“ für ½ ln 3.
- Zwei Werte mit Zuordnung wären eine zusätzliche Setzung; sie wird nicht eingeführt.
- Nachträglich, kein Befund: von den vier β-abhängigen Zeilen mit Messwert trennen nur m_W und m_τ die zwei Werte.

## Mängel der Vorab-Notiz

- Kriterium c war bei n = 4 nicht erfüllbar (kleinster möglicher Anteil 1/16 > 5 %). Künftig die Zahl der Zeilen vorab zählen.
- Der Datensatz für Ω_m und θ₁₂ war nicht festgelegt (gewählt: DESI, JUNO; NuFIT, Planck und alle sechs geben dieselben
  Urteile). K3 war für m_W und m_τ nicht eindeutig (zweite Lesart R3′ mitgerechnet). „Bester Einzelwert“ ist als E_Z oder E_W
  gelesen.

## Grenzen

Messwerte wie in k527 (Stand 30.11.2026), nicht neu am Original geprüft; sin²θ₁₂ mit s₁₃ = 0,02248 wie k527. Wolfram rechnet mit
denselben Eingaben und Regelzuordnungen; Zeilenauswahl, Varianten-Datensätze, Teil e und m_τ der übertragenen Varianten sind
nicht in Wolfram nachgerechnet. Python gegen Wolfram: 38 Werte, größte relative Abweichung 1,7·10⁻¹⁰. Die angehaltenen Stränge
(β läuft, β aus dem Ring, Grund der Tiefe) wurden nicht aufgenommen.

## Seed-Liste

Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.16.0 unverändert (Zählwert; ½ ln 3 bleibt Alternativlesart, nicht
registriert). OP1–OP5 offen.

## Mögliche Folgetests

- H102 selbst: Die Spannung +2,27σ hängt an einer nachträglich gefundenen Relation. Prüfen, ob eine Herleitung von Φ_e die
  Bindung an γ_M trägt oder ersetzt (H494 nennt den Selbstbezug 3δ = K mit +0,41σ).
- Die Vorhersage für m_W bei FCC-ee-Genauigkeit ist schon festgeschrieben (Register gegen ½ ln 3, H491); kein neuer Test nötig.
