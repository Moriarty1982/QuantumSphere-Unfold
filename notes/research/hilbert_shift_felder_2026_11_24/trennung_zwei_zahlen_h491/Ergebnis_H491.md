# Ergebnis H491 · Nur m_W trennt ½ ln 3 vom Registerwert, heute mit 0,55σ und absehbar erst an einem Elektron-Positron-Beschleuniger

Datum 06.12.2026. Vorab `Vorab_H491.md` (Commit be46d80, vor der Rechnung, unverändert). Rechnung `k722_trennung_h491.py` → `k722_out.txt`
(Python, mpmath), Zusatz `k722c_maske_h46_zwei_beta.py` → `k722c_out.txt` (Maske H42/H46, 7 min), Gegenprobe `k722b_gegenprobe.wl` →
`k722b_out.txt` (Wolfram, 40 Stellen, über den Wolfram-Evaluator; alle gemeinsamen Zahlen gleich). Fundstellen zu K5 in
`k722_k5_fundstellen.md`, Stand der Messungen mit Quellen in `k722_messstand.md` (Abruf 06.12.2026). Hypothese, Kriterium, Vorwissen und
Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Recherche: Sonnet-Subagent.

## Urteil: trägt teilweise
Nach der Vorab-Regel: Nur m_W trennt absehbar. Ω_m und sin²θ₁₂ liegen um den Faktor 100 bis 200 unter der nötigen Genauigkeit, und K5
liefert keine weitere Größe, weil die Kette H485 bis H490 (Lesart A) außer β nichts festlegt.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K6 | β_R = 0,5494056410 (γ_L = 1,8646998), β_A = ½ ln 3 = 0,5493061443, Δβ = 9,95·10⁻⁵; m_W = 80,36149 und 80,35717 GeV, Abstand 4,318 MeV. | Kontrolle bestanden |
| K1 | Von β hängen ab: m_W (H15), Ω_m = β² (H96: 0,301847 gegen 0,301737, Abstand 1,09·10⁻⁴), sin²θ₁₂ = β²/cos²θ₁₃ (H9: Abstand 1,12·10⁻⁴), die Maske ε = artanh β (H42/H46: Fenster für sin²θ₂₃ [0,4908; 0,4975] gegen [0,4913; 0,4975]), dazu Modellgrößen (sin²θ_W, Besetzungen). H112 ist eine Identität. Nicht von β abhängig: H227, H100, die Zeilen des vollen Mischungsmodells, Koide-m_τ, H125, H105. | erfüllt |
| K1 | Die ± 0,0018 GeV in H15 kommen von m_Z (± 2,0 MeV); in (A) derselbe Fehler (1,76 MeV). | erfüllt |
| K2, K3 | Trennung heute: m_W 0,55σ (PDG 2026: 80362,5 ± 7,7 MeV), Ω_m 0,01 bis 0,03σ, sin²θ₁₂ 0,01σ (JUNO, 59 Tage). Absehbar: sin²θ₁₂ 0,07 bis 0,12σ (JUNO, 6 Jahre), m_W 0,8σ bei 5 MeV, 1,7σ (ILC-250), 9σ (CEPC), 11σ (FCC-ee). | nur m_W, nur an e⁺e⁻-Maschinen |
| K4 | Für 2σ braucht m_W eine Messunsicherheit ≤ 1,25 MeV (mit dem heutigen Fehler aus m_Z), für 3σ ≤ 1,44 MeV und zugleich σ(m_Z) ≤ 1,63 MeV; mit dem heutigen m_Z-Fehler sind 3σ nicht erreichbar. | erfüllt |
| K5 | ln 2 in ΔA = 4 ln 2 l_P² (H105) kommt aus der Zählung von T (nur Spin ½, Gewicht 2: γ_T = ln 2/(π√3)), nicht aus β. Lesart (A) legt γ_L, γ_M, γ_T und die Regel für T nicht fest; H105 bleibt 4 ln 2. Kontrolle: γ_L = −log₂(1/3) gäbe β = 0,4757 und m_W = 77,12 GeV; umgekehrt gehört zu β_A der Faktor 0,2747 statt 1/3. Die Beziehung β = √((γ_L − 1)/(γ_L + 1)) des Registers und „β = Tiefe“ der Kette sind also zwei verschiedene Übersetzungen. | keine weitere trennende Größe; offen |

## Was das heißt
1. **Eine Messgröße.** Zwischen Zählpostulat und ½ ln 3 kann auf absehbare Zeit nur m_W entscheiden. Der Abstand von 4,3 MeV ist gut halb
   so groß wie die heutige Unsicherheit. Die LHC-Messungen reichen dafür nicht; ein Elektron-Positron-Beschleuniger (Ziel etwa 0,4 MeV)
   würde mit 9 bis 11σ trennen und verbessert zugleich m_Z.
2. **Der Modellfehler zählt mit.** Beide Vorhersagen tragen denselben Fehler von 1,76 MeV aus m_Z. Er verschiebt beide gemeinsam, begrenzt
   aber den Vergleich mit einer Messung.
3. **Die Kette legt nur β fest.** In (A) ist der Faktor je Stufe 1/3 und β die Tiefe. Setzt man denselben Faktor in die Definition
   γ_L = −log₂ x des Registers ein, kommt eine Zahl weit außerhalb des Fensters heraus. (A) ist also keine andere Zählregel im selben
   Rahmen, sondern eine andere Übersetzung von der Zählung zu β. Was (A) für γ_M (Barbero-Immirzi), für T und für die Flächenstufen sagt,
   ist nicht festgelegt. Ein Wert 4 ln 3 für die Flächenstufe stünde nur in einer anderen Variante (lineares Spektrum), nicht in (A).
4. **Beobachtung am Register (keine Änderung).** Die Zeile H9 druckt sin²θ₁₂ = 0,30862; mit β_R und sin²θ₁₃ = 0,02215 ergibt die Formel
   0,308684. Der gedruckte Wert gehört zu einem älteren β (0,5493482). Der Unterschied (6·10⁻⁵) liegt innerhalb der dort angegebenen
   Unsicherheit ± 0,00018. Das Register ist eingefroren; eine Berichtigung des Wortlauts wäre Sache einer neuen Fassung und des Autors.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (Rechnung): alle Abstände der Tabelle; nötige Genauigkeiten; Herkunft des Modellfehlers; ln 2 in H105 hängt nicht an β.
- Gesetzt: beide Lesarten selbst; in (A) die Übersetzung β = Tiefe.
- Nachträglich: die zwei Übersetzungen fallen in (A) nicht zusammen; die Beobachtung zur Zeile H9.
- Aus Quellen übernommen, nicht nachgerechnet: Messwerte und Zielgenauigkeiten (siehe Grenzen).

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag betroffen. Das Register bleibt unverändert.

## Grenzen
Messwerte und Zielgenauigkeiten stammen aus einer Websuche vom 06.12.2026 und beruhen auf Zusammenfassungen, nicht auf dem Gegenlesen der
Originaltabellen. Nicht verifiziert: das Ziel der LHC-Experimente für HL-LHC (5 MeV nur aus einer Vortragsfolie), die Zielgenauigkeit für
Ω_m (DESI final, Euclid), die Werte „JUNO 2026“ und der NuFIT-Fehler (nur aus dem Bestand). Die Zielwerte für FCC-ee, CEPC und ILC stammen
aus einer Sekundärzusammenfassung. Die Verschiebungen von γ_M und m_τ (H102) in `k722_out.txt` setzen γ_T aus dem Bestand voraus und sind
keine Folge von (A). Die Schlusszeilen „H45a/b/c“ in `k722c_out.txt` sind Reste umbenannter Etiketten ohne Bedeutung. Im ersten Lauf von
k722 standen ein irreführender Satz und ein Formatierungsrest; berichtigt, die Ausgabe stammt vom berichtigten Skript.

## Mögliche nächste Frage (nicht gerechnet)
Lässt sich (A) zu einem vollständigen Modellstand ergänzen, also mit einer Regel für T und einem Wert für γ_M, ohne neue Setzung? Erst
dann gäbe es neben m_W weitere Stellen (Flächenstufen, m_τ nach H102), an denen sich die Lesarten unterscheiden.
