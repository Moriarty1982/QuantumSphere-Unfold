---
test: H623
blind: partial
not_blind: [Verhältnis nahe 4 nachträglich in H622 gesehen und deshalb ausgewählt, Teil a mit vorab genannten Erwartungen, Größenordnung von p₁(N2) vorab von Hand überschlagen]
---
# Ergebnis H623: (β_sym − ½)/Rest = 3,992 ist kein exaktes Vierfaches und mit Zufall verträglich

**22.12.2026. Vorab-Notiz `Vorab_H623_Beta_Rest_Vier.md` (Commit 94e72e5).**
- Skript `k897_beta_rest_vier.py`, Ausgabe `k897_out.txt`.
- Gegenprobe `k897b_gegenprobe.wl`, Ausgabe `k897b_out.txt` (Wolfram-MCP-Kernel; alle Werte auf mindestens 6 Stellen gleich, Wertevergleich in `vergleich.json`).
- Status: H623a1 nicht erfüllt, H623a2 erfüllt, H623b nicht erfüllt, H623c nicht erfüllt.

**Urteil: widerlegt** (nach Wortlaut der Vorab-Regel: b und c nicht erfüllt). Seed-Liste gleich: 6 Zahlen, 1 Bit, 8 Setzungen.

## Zahlen
- φ₁ = 3 arccos(1 − 1/√2) − π = 0,679042242831276 (Bargmann-Phase des Spin-1-Dreiecks).
- Rest = 3φ − (π/4 − φ₁) = 0,0123761015 ± 2,3·10⁻⁶ (nur aus σ(φ) = 7,8·10⁻⁷, k525). Bis auf 5·10⁻⁷ ist das die reine Zahl R₀ = φ₁ − ⅔ = 0,0123755762, weil δ_e fast genau 2/9 ist (H495).
- R = (β_sym − ½)/Rest = **3,99202 ± 0,00075**; relativer Abstand zu 4: ε = 1,995·10⁻³.

## Teil a: Genauigkeit (nicht blind)
- **a1 nicht erfüllt.** Mit β_sym als exaktem Postulat ist (β_sym − ½) − 4·Rest = −9,88·10⁻⁵. Die Unsicherheit 4σ(Rest) = 9,4·10⁻⁶ ist zehnmal kleiner: Abstand **10,6σ**. Die Abweichung von genau 4 liegt also nicht in der Genauigkeit der beiden Größen. β_sym = ½ + 4·Rest ist keine Identität, und φ folgt nicht aus β_sym (umgekehrt gerechnet läge φ 1,7·10⁻⁵ neben dem Messwert, das sind 21σ).
- **a2 erfüllt.** Liest man β als Messgröße (m_W, Fenster A), liegt β₄ = ½ + 4·Rest = 0,5495044 im Fenster, 0,55σ_β über β_sym. Das unterscheidet β₄ nicht von anderen Kandidaten: ½ ln 3 liegt 0,56σ_β unter β_sym, β_S 0,07σ_β darüber (H491, H584).
- a3 (Zusatz): mit R₀ statt Rest ist β₄ = 0,5495023, Abstand zu β_sym +0,55σ_β, zu ½ ln 3 +1,11σ_β, zu β_S +0,48σ_β. Nur eine künftige m_W-Messung mit σ ≲ 1 MeV (FCC-ee) trennt diese Werte.

## Teil b: Nullmodell (blind in der Zahl)
Zufallsverhältnis r mit ln r gleichverteilt auf [0, ln 12], Treffer wenn r so nah wie ε an einer einfachen Zahl liegt.
| Menge S | \|S\| | p₁ (exakt) | p₁ (MC, 10⁶, Saat 623) | p_global (L = 5 Paare) |
|---|---|---|---|---|
| N1: Brüche p/q, q ≤ 4 | 67 | 0,10598 | 0,10560 | **0,429** |
| N2: ganze Zahlen 1…12 | 12 | 0,01766 | 0,01758 | 0,085 |

Schwelle 0,01: **b nicht erfüllt.** Schon ein einzelnes Verhältnis landet in 1,8 % der Fälle so nah an einer ganzen Zahl; mit den fünf Paaren aus H622 und Brüchen mit kleinem Nenner in 43 %. Die Auswahl „nahe an 4“ nach dem Hinsehen ist hier nicht einmal eingerechnet; die vielen Vieren im Bestand (λ = ¼, k = 4, N = 4, 2 · 2) erhöhen die Erwartung weiter.

## Teil c: Bestand (blind)
Gesucht wurde nach „Bargmann“, „Spin-1-Dreieck“, „0,679042“ und „0,012376“ (188 Dateien) und darin nach β_sym, Wandtiefe, Zählpostulat, ½ ln 3 und artanh. Gemeinsame Fundstellen nennen beide Größen nur nebeneinander (Kandidatenlisten in `op3_time_cycle_2026_11_15`, Frame-Versatz in `op3_horizon_shadow_2026_11_15`, Maske in H166, H622). Keine Stelle verbindet die Bargmann-Phase oder δ_e mit β, der Wand oder dem Zählpostulat, und keine gibt einen Faktor 4. Auch eine Abbildung zwischen dem Frame von β (Rapidität R → M) und der Phase im Im-Sektor fehlt. **c nicht erfüllt.**

## Was hergeleitet, gesetzt, nachträglich ist
- Hergeleitet: nichts Neues. R₀ = φ₁ − ⅔ als reine Zahl folgt aus Bestand (φ₁) und H495 (δ_e ≈ 2/9).
- Gesetzt: das Nullmodell (Bereich [1, 12], log-gleichverteilt, Menge S, L = 5).
- Nachträglich: die Beobachtung 3,99 selbst (H622). Nachträglich bemerkt, kein Befund: β₄(R₀) liegt fast so nah an β_S wie an β_sym; ohne Grund für die 4 ist das nur ein weiterer Kandidat im Fenster A.

## Folgen
- β_sym bleibt Zählpostulat, φ bleibt Messzahl (Z3), ½ ln 3 bleibt Alternativlesart. OP1–OP5, C5, C6/T2 bleiben offen.
- Die Abfluss-Idee bekommt aus dieser Zahl keinen Halt. Offen bleibt ein Abfluss über einen kosmologischen Horizont (Ort C der Bestandsaufnahme), dort gibt es im Bestand keine Zählung (H519).
