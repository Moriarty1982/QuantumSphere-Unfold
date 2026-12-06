# Ergebnis H492 · Die Lesart ½ ln 3 lässt sich nicht ohne neue Setzung zu einem vollständigen Modellstand ergänzen

Datum 06.12.2026. Vorab `Vorab_H492.md` (Commit cc430d3, vor der Rechnung, unverändert). Rechnung `k723_lesart_vollstaendig_h492.py` mit Ausgabe
`k723_out.txt` (Python, mpmath, 40 Stellen, Summen bis k = 1500), Gegenprobe `k723b_gegenprobe.wl` mit Ausgabe `k723b_out.txt` (Wolfram Language 15.0.1,
50 Stellen Arbeitsgenauigkeit, über den Wolfram-Evaluator, zwei Läufe; alle gemeinsamen Zahlen gleich, keine Abweichung). Hypothese, Kriterien,
Vorwissen und Urteil: Fable. Rechnung, Gegenprobe und Notizen: Sonnet-Subagent.

## Urteil: trägt teilweise
Nach dem Wortlaut der Vorab-Regel: Keine der fünf Ergänzungen ist stimmig nach K2, also gilt „trägt“ nicht. E1 und E2 erfüllen B1 bis B3 und
verletzen nur B4; damit greift die Klausel „trägt teilweise“. Die Klausel „widerlegt“ greift nicht, weil nicht jede Ergänzung zwei Beziehungen
verletzt und es mehr als eine Ergänzung mit nur einer Verletzung gibt (E1, E2 und E4). Offen gesagt: Die Vorab-Regel hat den Fall „mehrere
Ergänzungen mit je einer Verletzung, aber verschiedenen Beziehungen“ nicht eigens vorgesehen; das Urteil folgt dem Wortlaut.

## Befunde
Kontrolle K0 bestanden: γ_L = 1,8646997646, γ_T = 0,1273840231, γ_M = 0,2375330, β_R = 0,5494056410, m_τ = 1777,134155 MeV, 2·Σ 3^(−k) = 1
(Rest 5,7·10⁻⁴¹, die Summe ist exakt ½).

| Teil | Befund | Status |
|---|---|---|
| K1, K2 | E1 (lineare Fläche a = j in M und T): γ_T = 0,2206356, γ_M = 0,3496992, γ_L = log₂ 3 = 1,5849625. Mit dem Spektrum der Ergänzung gelten B1 bis B3 (Reste unter 10⁻⁴⁰), B4 gibt β = 0,4757041 statt 0,5493061 (Abstand −0,0736021, außerhalb des Fensters). Verletzt: B4 (eine). Mit Casimir für B1 und B2 verletzt E1 B1 (Rest −0,570), B2 (Rest −0,398) und B4 (drei). | nicht stimmig |
| K1, K2 | E2 (nur Raten, η_T = ½ ln 2): B1 und B2 als Ratensummen erfüllt (Rest 0), γ_L = η/η_T = log₂ 3 per Definition, B4 gibt β = 0,4757041. γ_M und γ_T absolut sind nicht definiert, B3 ist nur per Definition erfüllt. Verletzt: B4 (eine). | nicht stimmig |
| K1, K2 | E3 (Casimir wie im Register, γ_M aus der ersten Stufe): γ_M = 0,2018989, B1 verletzt (Rest 0,359), B4 verletzt (β = 0,4757041). Verletzt: B1, B4 (zwei). | nicht stimmig |
| K1, K2 | E4 (B4 und γ_T behalten, γ_M = γ_L γ_T): γ_L = 1,8642513, γ_M = 0,2374758, β nach B4 = 0,5493061 (im Fenster). B2 bis B4 gelten, B1 verletzt (Rest 4,72·10⁻⁴; mit dem linearen Spektrum 0,804). Verletzt: B1 (eine). | nicht stimmig |
| K1, K2 | E5 (B4 mit der Geschwindigkeit ½): γ_L = 5/3, γ_M = 0,2123067, B1 verletzt (Rest 0,239), B4 liefert β = 0,5 (außerhalb des Fensters). Verletzt: B1, B4 (zwei). | nicht stimmig |
| K1, B5 | m_τ nach H102 (Vergleich 1776,93 ± 0,09 MeV): E1 2082,288 MeV (z = 3393), E3 1694,903 MeV (z = −911), E4 1776,997 MeV (z = +0,75), E5 1718,283 MeV (z = −652), E2 nicht auswertbar. Register R: 1777,134 MeV (z = +2,27). | nur E4 nahe |
| K3 | Das Verhältnis der Zählungen in (A) ist log₂ 3 = 1,5849625. B4 verlangt für β_A = ½ ln 3 den Wert cosh(2 artanh β_A) = 1,8642513 (Abstand 0,2792888) und für die Geschwindigkeit tanh η = ½ den Wert 5/3 (Abstand 0,0817042). Umgekehrt gibt B4 zu log₂ 3 den Wert β = 0,4757041 (Abstand −0,0736021). Keine der zwei Lesungen von B4 passt. | keine Lesung passt |
| K4 | Rückwärts, keine Herleitung: m_τ = 1776,93 MeV bräuchte γ_M = 0,2374478 (Register 0,2375330, Differenz −8,5·10⁻⁵). Intervall für 2σ (nur Messfehler 0,09 MeV): [0,2373726; 0,2375229]. Darin liegt unter den fünf Ergänzungen nur E4 (0,2374758); das Register liegt knapp außerhalb. Ein Treffer unter fünf zählt nicht als Beleg. | nur E4 im Intervall |
| K5 | ΔA_T = 8π γ_T a(½) = 4 ln 2 = 2,7725887 in E1, E3, E4, E5 (wie im Register); in E2 nicht definiert. Kleinstes M-Quant: E1 und E3 4 ln 3 = 4,3944492 (Dreyers Quasinormal-Quant, schon im Bestand, `op1_readout_frequency`), E4 5,1688021, E5 4,6209812, Register 5,1700455; in E2 nicht definiert, nur bei einer zusätzlichen Setzung „Rate ↔ Fläche = 8 pro Rate“. | Folgen je Ergänzung |

## Was das heißt
1. **(A) lässt sich nicht in den Rahmen des Registers einsetzen.** Das Verhältnis der Zählungen ist in (A) log₂ 3 = 1,585. Die Beziehung B4
   verlangt für β_A den Wert 1,864 und für die Geschwindigkeit ½ den Wert 5/3. Keine Lesung von B4 passt zum Verhältnis der Zählungen (K3). In
   (A) ersetzt „β = Tiefe“ also die Beziehung B4, es ergänzt sie nicht.
2. **Zwei Wege, (A) zu vervollständigen, und sie schließen sich aus.**
   - **Weg E1** (Zählung behalten, lineare Fläche a = j in M und T): B1 bis B3 gelten, γ_M = ln 3/π, das kleinste M-Quant ist 4 ln 3, T bleibt
     bei 4 ln 2. Aber die Beziehung H102 gibt dann m_τ = 2082 MeV und fällt. E1 tauscht außerdem C2 (Casimir) gegen die lineare Fläche; das ist
     eine ersetzte, keine eingesparte Setzung.
   - **Weg E4** (B4 und γ_T behalten): γ_M = 0,237476 und m_τ = 1776,997 MeV (z = +0,75 gegen 1776,93 ± 0,09; Register +2,27). Aber γ_M ist dann
     nicht mehr gezählt: die Zählung in M (B1) ist um 4,7·10⁻⁴ verletzt, und der Faktor 1/3 der Kette kommt in E4 nicht mehr vor. E4 ist damit
     keine Ergänzung der Kette, sondern das Register mit einem anderen β.
3. **E2 ist in sich stimmig, legt aber nichts fest.** Es gibt keine Fläche und kein γ_M; jede Fläche wäre eine neue Setzung „Rate ↔ Fläche“.
   E3 und E5 verletzen zwei Beziehungen.
4. **Der m_τ-Wert in E4 ist ein Treffer unter fünf vorab festgelegten Ergänzungen und kein Beleg.** H102 selbst ist nachträglich gefunden. Rückwärts
   (K4) bräuchte m_τ = 1776,93 MeV den Wert γ_M = 0,2374478.
5. **Folge.** (A) bleibt eine Lesart für β allein. Ein vollständiger Modellstand zu (A) verlangt entweder den Verzicht auf H102 samt Wechsel des
   Flächenspektrums (E1) oder den Verzicht auf die Zählung als Quelle von γ_M (E4). Das Register bleibt unverändert (Zählpostulat), OP1 bleibt
   offen.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (Rechnung): alle Zahlen der Tabelle; die Unvereinbarkeit von log₂ 3 mit beiden Lesungen von B4.
- Gesetzt: beide Lesarten selbst; in E1 die lineare Fläche; in (A) die Übersetzung β = Tiefe.
- Nur umbenannt: E4 ist das Register mit anderem β, keine neue Herleitung von γ_M.
- Nachträglich: die Beobachtung, dass E4 bei m_τ näher am Messwert liegt als das Register.
- Nicht blind (vorab bekannt): γ_L = log₂ 3 und β = 0,4757 (H491) sowie m_τ in E4 (H491). Blind waren die übrigen Zahlen.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt. E1 würde C2 durch die lineare Fläche ersetzen und E2 eine
Setzung „Rate ↔ Fläche“ hinzufügen; beides ist keine Einsparung. Das Register bleibt bei S2 mit Casimir-Fläche.

## Grenzen
Der m_τ-Vergleich nutzt den Wert im Bestand (PDG 2024, 1776,93 ± 0,09 MeV), kein neuer Abruf. Im Wolfram-Erstlauf sprang K4 mit FindRoot auf eine
periodische Nebenlösung (γ_M = 25,37, also 0,2375 + 8π); sie ist verworfen und durch Bisektion ersetzt, beide Läufe stehen in `k723b_out.txt`.
Die Zahl der Wurzeln für ρ² ist nicht ausgegeben. Die Summen laufen bis k = 1500. Das Urteil „trägt teilweise“ folgt dem Wortlaut der Vorab-Regel,
die den Fall mehrerer einfach verletzender Ergänzungen mit verschiedenen Beziehungen nicht vorsah.

## Mögliche nächste Frage (nicht gerechnet)
Trägt H102 eine Lesart, in der γ_M nicht aus der Zählung kommt (zum Beispiel als Winkel aus der Tiefe)? Oder ist die lineare Fläche von E1 dieselbe
wie die einseitige Rate aus H486? Dann wäre 4 ln 3 eine Folge von (A) für die Flächenstufe in M.
