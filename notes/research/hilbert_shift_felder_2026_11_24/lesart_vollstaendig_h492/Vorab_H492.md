# Vorab-Notiz H492 · Lässt sich die Lesart ½ ln 3 zu einem vollständigen Modellstand ergänzen?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (je Kriterium vermerkt). Anlass: Der Autor wählte am 06.12.2026 um
03:31 MEZ auf der Entscheidungskarte „Lesart vervollständigen (H492)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung und
Gegenprobe: kleines Modell (Sonnet-Subagent), Python `k723_lesart_vollstaendig_h492.py` → `k723_out.txt`, Wolfram `k723b_gegenprobe.wl` →
`k723b_out.txt`.

## Frage
Die Kette H485 bis H490 (Lesart A) legt nur β = ½ ln 3 fest (H491). Der Registerstand (R) besteht dagegen aus einem Satz von Beziehungen,
in denen die Zählung mehrfach vorkommt. Frage: Gibt es eine Ergänzung von (A) um eine Regel für T und einen Wert für γ_M, die alle diese
Beziehungen zugleich erfüllt, ohne neue Setzung? Wenn nein: welche Beziehung muss (A) ersetzen, und was sagt (A) dann an den übrigen Stellen?

## Vorwissen geprüft
- r67.P (`sources/research/parts/v4100-post-release-layers.tex`, Postulat C1 bis C3) und r67.1: γ_L Wurzel von Σ 2^(1 − γ_L c_k) = 1,
  γ_L = γ_M/γ_T, γ_T = ln 2/(π√3), β_sym = √((γ_L − 1)/(γ_L + 1)); mit Fläche j + ½ exakt γ_L = 2, β = 1/√3 (k245).
- Register v5.11.0: γ_L = cosh 2η_M als zweite Lesart derselben Zahl (v5-r05.2); γ_M = γ_BI = 0,2375330; γ_M geht nur über H102 ein.
- H102 (`notes/research/predictions/Vorab_Notiz_H102_Tau_Masse_aus_gamma.md`, `k224_test_h102.py`): Φ_e = π/4 − γ_M/2, m_τ = 1777,134 MeV,
  nachträglich gefunden, gegen PDG 2024 (1776,93 ± 0,09 MeV) bei +2,3σ.
- H105: ΔA = 4 ln 2 l_P² hängt nur an der Regel für T (C3), nicht am Spektrum.
- `notes/research/op1_readout_frequency_2026_11_17/README.md`: lineares Spektrum a(j) = j mit Gewicht 2 gibt x = 1/3, γ_M = ln 3/π und das
  kleinste M-Quant 4 ln 3 (Dreyers Quasinormal-Quant); T bleibt bei 4 ln 2.
- H98, H104 (Zählregel und Flächenspektren): nur das Register liegt im Fenster; SU(2)-Paar und andere Spektren außerhalb.
- H486, H487: Zählung mit Abklingraten, Intensität e^(−2kη), Summe 1 ⇔ Gewicht 2, η = ½ ln 3, β = Tiefe (gesetzt). H486: T nur mit s − iπ/2.
- H491 (`../trennung_zwei_zahlen_h491/`): γ_L = log₂ 3 gäbe über die Registerbeziehung β = 0,4757; bedingte Zahl γ_M = 0,237476 und
  m_τ = 1776,997 MeV, wenn γ_T und die Beziehung γ_L(β) unverändert bleiben. Dort als „in (A) nicht festgelegt“ geführt.
Eine Prüfung, welche Ergänzungen von (A) in sich stimmig sind, gibt es im Bestand nicht.

## Aufbau
Beziehungen des Registerstands, an denen die Zählung hängt:
- **B1** Zählung in M: Σ_k N·exp(−2πγ_M a_k) = 1 mit N = 2.
- **B2** Zählung in T: 2·exp(−2πγ_T a(½)) = 1 (C3).
- **B3** γ_L = γ_M/γ_T.
- **B4** β = √((γ_L − 1)/(γ_L + 1)), gleichwertig γ_L = cosh(2 artanh β).
- **B5** H102: Φ_e = π/4 − γ_M/2, daraus m_τ aus m_e und m_μ (Formel aus `k224_test_h102.py`).
- **B6** H105: ΔA_T = 8πγ_T a(½).
- **B7** Größen aus β allein (m_W, Ω_m, sin²θ₁₂, Maske); schon in H491 gerechnet, hier nur übernommen.

Ergänzungen von (A), vorab festgelegt (keine weiteren nach Sicht der Zahlen):
- **E1** Rate als lineare Fläche: 2πγ_M a_k = 2kη mit a(j) = j, also γ_M = ln 3/π; T nach C3 mit demselben Spektrum, γ_T = ln 2/π.
- **E2** T aus der Kette selbst: ein Term, Gewicht 2, Summe 1, also Faktor ½ und Rate η_T = ½ ln 2; γ_L als Verhältnis der Raten η/η_T.
- **E3** T unverändert (Casimir, γ_T = ln 2/(π√3)); γ_M aus der ersten Stufe, 2πγ_M a(½) = 2η mit a(½) = √3/2.
- **E4** B4 und γ_T behalten, γ_L = cosh(2 artanh β_A) mit β_A = ½ ln 3, γ_M = γ_L γ_T (die bedingte Zahl aus H491).
- **E5** B4 mit der Geschwindigkeit der Kette gelesen (tanh η = ½): γ_L = 5/3; γ_M = γ_L γ_T.

## Kriterien
- **K0 (Kontrolle):** (R) wird reproduziert: γ_L = 1,8646997646, β_R = 0,5494056410, γ_M = 0,2375330, m_τ = 1777,134 MeV (± 0,001),
  2·Σ 3^(−k) = 1 exakt. Schlägt eine Kontrolle fehl, ist der Lauf ungültig.
- **K1 (teilweise nicht blind):** Für E1 bis E5 je γ_T, γ_M, γ_L, β nach B4, Rest von B1 (Summe minus 1, mit dem Spektrum der jeweiligen
  Ergänzung und zusätzlich mit Casimir), ΔA_T, kleinstes M-Quant, m_τ nach B5 mit z gegen 1776,93 ± 0,09 MeV. Bekannt: E1 und E2 geben
  γ_L = log₂ 3 und über B4 β = 0,4757; E4 gibt m_τ = 1776,997 MeV. Blind: alle übrigen Zahlen, insbesondere m_τ in E1, E3, E5 und der
  Rest von B1 in E4 und E5.
- **K2 (blind): Stimmigkeit.** Eine Ergänzung heißt stimmig, wenn B1 bis B4 zugleich gelten (Reste unter 10⁻⁹) und B4 den Wert β_A im
  Fenster [0,549074; 0,549784] gibt. Zusätzlich wird für jede Ergänzung gezählt, wie viele der Beziehungen B1 bis B4 sie verletzt.
- **K3 (blind): eine Zahl für zwei Rollen.** In (R) ist β zugleich Geschwindigkeit (B4) und Eingabe von m_W. In (A) ist β_A = η die
  Rapidität zur Geschwindigkeit ½. Geprüft wird, ob eine der zwei Lesungen von B4 (β = η oder β = tanh η) mit dem Verhältnis der Zählungen
  (log₂ 3) übereinstimmt: log₂ 3 gegen cosh(2 artanh β_A) und gegen 5/3, mit Abstand.
- **K4 (rückwärts, keine Herleitung):** Welches γ_M bräuchte B5 für m_τ = 1776,93 MeV genau, und welche Ergänzungen liegen innerhalb 2σ?
  Zahl der verglichenen Ergänzungen wird genannt (fünf); ein Treffer unter fünf zählt nicht als Beleg.
- **K5:** Folge je Ergänzung für die Flächenstufen (T: 4 ln 2 oder nicht; M: 4 ln 3 oder nicht), mit Status.

## Entscheidung, vorab
- **trägt:** eine der fünf Ergänzungen ist stimmig nach K2 und hat |z| ≤ 2 bei m_τ.
- **trägt teilweise:** keine ist stimmig nach K2, aber mindestens eine erfüllt B1 bis B3 und verletzt nur B4; dann ist (A) ein eigener
  Modellstand, in dem „β = Tiefe“ die Beziehung B4 ersetzt, und die Werte für γ_M, m_τ und die Flächenstufen werden als Folgen genannt.
- **widerlegt:** jede Ergänzung verletzt mindestens zwei der Beziehungen B1 bis B4, oder die einzige mit nur einer Verletzung liegt bei
  m_τ außerhalb von 5σ.

## Folge, vorab festgelegt
Das Register bleibt in jedem Fall unverändert (eingefroren, Zählpostulat). Bei „trägt“ wäre (A) eine vollständige zweite Lesart mit
eigenen Zeilen; ob sie registriert wird, entscheidet der Autor. Bei „trägt teilweise“ oder „widerlegt“ bleibt (A) eine Lesart für β
allein. In keinem Fall folgt daraus ein Grund für eine der beiden Zählungen; OP1 bleibt offen.

## Seed-Liste
Der Test kann keinen Eintrag senken (Stand 6 Zahlen, 1 Bit, 8 Setzungen). Er betrifft S2 (Zählregel) nur als Vergleich zweier Lesarten.
Eine neue Übersetzung Rate ↔ Fläche wäre eine zusätzliche Setzung und wird als solche gezählt.
