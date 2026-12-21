---
test: H622
blind: partial
not_blind: [Teil a analytisch absehbar (Abfluss ohne Schwelle bei m² < 0), Teil b nach Lehrbuch absehbar (Wachstumsrate |m|), 4 der 24 Kandidatenwerte in Teil c von Hand überschlagen (d = 1, μ ∈ {1; 0,74385}), Nachtrag k896c nachträglich ohne Vorab-Kriterium]
---
# Ergebnis H622: Ein Kanal mit imaginärer Masse gibt einen echten Abfluss ohne Schwelle, ist aber selbst nicht stabil und trifft die Größe der Reste nicht

**21.12.2026. Vorab-Notiz `Vorab_H622_Imaginaere_Masse_Abfluss.md` (Commit 4a863b7).**
- Skript `k896_imaginaere_masse.py`, Ausgabe `k896_out.txt`. Der erste Lauf wurde wegen zu langer Laufzeit abgebrochen (`k896_out_lauf1_abgebrochen.txt`, Werte gleich). Laufzeit: `k896_time.txt`.
- Gegenprobe `k896b_gegenprobe.wl`, Ausgabe `k896b_out.txt`.
- Nachtrag `k896c_schnitt_grenze.py`, Ausgabe `k896c_out.txt`.
- Status:
  - H622a ist nach Wortlaut nicht erfüllt: 3 von 4 Punkten erfüllt, die Zeitsimulation bei g̃ = 1 ist instabil.
  - H622b ist nicht erfüllt.
  - H622c ist nicht erfüllt.

**Urteil: widerlegt** (nach Wortlaut der Vorab-Regel). Seed-Liste gleich: 6 Zahlen, 1 Bit, 8 Setzungen.

## Kontrollen
- Python: 9 PASS, 2 FAIL. Der FAIL bei a3 (g̃ = 1, |m| = 1) ist kein Rundungsproblem. Das gekoppelte System hat dort einen negativen Eigenwert (−0,0059) und wächst, statt abzuklingen. Der zweite FAIL ist Kriterium c.
- Wolfram (MCP-Kernel 15.x) stimmt in allen 24 Kandidatenwerten mit Python überein, auf mindestens 10 Stellen (Wertevergleich in `vergleich.json`). Wolfram bestätigt außerdem:
  - Im G_d = {1/(2Q), 1/4, Q/(4π)} symbolisch;
  - die Kontrolle mit reeller Masse (ω = 0,963677400…, rein reell);
  - die logarithmische Divergenz am Schnitt.
- Nullmodell (Saat 622, 20 000 Sätze aus je 24 Zufallswerten): Mindestens ein Treffer kommt in p = 0,0522 der Sätze vor. Selbst ein einzelner Treffer hätte das Kriterium p < 0,01 also nicht bestanden. Die Liste war für diese Schärfe zu lang.
- Frame: Verglichen wird nur Γ/ω₀. Das Verhältnis ist unter dem Zeitfaktor (×0,8355558 bzw. cosh η gegen γ_L) invariant; die Übersetzung ändert das Urteil nicht.
- Krypto- und Zufallscheck: nicht gelaufen. Die Zufallskontrolle steckt im Nullmodell von Teil c.

## Ergebnis

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| a1 Abfluss bei m² < 0 | Im ω < 0 in allen 20 Fällen (d = 1, 3; g̃ = ½, 1; ω₀/\|m\| = 0,1 … 5) | Im ω < 0 überall | erfüllt |
| a2 Kontrolle m² > 0 unter der Schwelle | \|Im ω\| ≤ 7·10⁻³⁷ | = 0 auf 10⁻²⁰ | erfüllt |
| a3 Zeitsimulation (d = 1, Schnitt \|q\| ≥ \|m\|) | g̃ = ½: Abweichung 0,6 % (\|m\| = 1 und ½); **g̃ = 1: instabil, Rate −0,077** | Abweichung ≤ 5 % | nicht erfüllt (1 von 3) |
| a4 Energie | relativ ≤ 7·10⁻⁹ | ≤ 10⁻⁶ | erfüllt |
| b1 Wachstum ohne Schnitt | 1,0019 bzw. 0,5097 bei \|m\| = 1 bzw. ½ | ≈ \|m\| auf 5 % | bestätigt |
| b2 Bestandsstelle für den Schnitt | keine (H79 stabilisiert T als Feld mit reeller Dispersion, nicht als Kanal mit m² < 0) | Fundstelle nötig | nicht erfüllt |
| c Größe | 0 Treffer von 24; nächste Werte siehe unten | ≥ 1 Treffer und p < 0,01 | nicht erfüllt |

Die nächsten Werte in Teil c lagen alle am Kettenpunkt μ = 1/1,344369 aus H562:
- d = 3, g̃ = ½: Γ/ω₀ = 0,0123975 gegen den Rest 0,012376, Abweichung +0,17 %.
- d = 3, g̃ = 1: Γ/ω₀ = 0,0495992 gegen β_sym − ½ = 0,0494056, Abweichung +0,39 %.
- d = 1, g̃ = ½: Γ/ω₀ = 0,0497352 gegen β_sym − ½, Abweichung +0,67 %.

Die Schranke lag bei 10⁻³. Alle anderen Werte liegen mindestens 5 % daneben. Die Beinahe-Treffer zählen nicht. Bei 24 Werten und 4 Zielen sind Abweichungen unter 1 % auch durch Zufall zu erwarten: Für 10⁻³ ergibt das Nullmodell im Mittel 0,05 Treffer, für 1 % also etwa 0,5.

## Warum es scheitert
1. **Der Abfluss ist echt, aber er ist ein Mechanismus, kein Wert.**
   - Bei m² < 0 hat der Kanal für jede Frequenz eine Resonanz bei Q = √(ω² + |m|²). Deshalb gibt es keine Schwelle, und jede Mode verliert Energie (a1).
   - Mit reeller Masse ist eine Mode unter der Schwelle gebunden und verliert nichts (a2).
   - Damit ist Marcs Bild im Kern richtig: Ein Kanal mit imaginärer Masse ist ein Abfluss für alles.
   - Die Größe Γ/ω₀ = g̃² Im G̃_d/2 hängt aber an der Stärke g̃, der Dimension d und μ. Der Bestand legt keine dieser Größen fest.
2. **Der Kanal ist selbst nicht stabil (b).**
   - Seine Moden mit |q| < |m| wachsen mit der Rate bis |m|. Das ist der Vakuumzerfall aus H76 in Kanalform.
   - Schneidet man diese Moden weg, sitzt unten im Kanal eine Mode der Frequenz 0. Die statische Summe Σ c²/(q² − m²) divergiert im Kontinuum logarithmisch (Nachtrag k896c, Wolfram W4).
   - Dadurch wird jede Kopplung g > 0 instabil. In einer endlichen Box liegt die Grenze bei g ≈ 0,46 bis 0,86, je nach Boxgröße.
   - Stabil wird es nur mit einer zusätzlichen Lücke (q ≥ |m| + Δ). Das ist eine weitere Setzung, und eine Bestandsstelle dafür fehlt.
3. **Ein Kanal gibt nur ein Vorzeichen.**
   - Die retardierte Randbedingung (S6) macht Γ > 0 für jede Mode. Ein einzelner Abfluss erzeugt also nur Defizite.
   - Nachgerechnet (k896, Zusatz):
     - Defizite: 3φ − (π/4 − 0,679042) = +0,012376 ist ein Defizit der Bargmann-Phase unter π/4. δ_e liegt um φ unter π/12.
     - Überschüsse: β_sym − ½ = +0,0494056. K_up − ⅔ = +0,182 und K_down − ⅔ = +0,065 (PDG, gemischte Skalen, nur das Vorzeichen ist belastbar). D/B − 1 = +0,0085 ist aus H196/H199 übernommen und nicht neu gerechnet.
     - Lepton-Koide: K − ⅔ = −2,2·10⁻⁶ (Messrauschen, H154).
   - Ein einzelner Abflusskanal erklärt deshalb nicht alle Reste. Die Überschüsse bräuchten einen Zufluss oder eine andere Ablesung.

## Lesart
- Imaginäre Massen geben einen echten, schwellenlosen Abfluss mit festem Vorzeichen, wenn eine auslaufende Randbedingung gesetzt ist.
- Damit das funktioniert, braucht es drei Setzungen ohne Bestandsgrund: die Randbedingung, die Stärke g̃ und einen Schutz gegen den Zerfall des Kanals (Schnitt mit Lücke).
- Die Größe der Reste folgt aus keiner Bestandswahl.
- Eine vierte Generation mit imaginärer Masse bleibt durch den Strukturteil von H339 ausgeschlossen. Der Strukturteil hängt nicht von der Masse ab.
- Nicht ausgeschlossen ist ein Abfluss über einen kosmologischen Horizont (Ort C). Dort würde die Geometrie und nicht eine gesetzte Kopplung die Stärke festlegen. Gerechnet ist das nicht.

## Nachträglich bemerkt (kein Befund)
- **Gemeinsamer μ-Wert:** Alle drei Beinahe-Treffer liegen am selben μ, dem Kettenpunkt aus H562.
- **Faktor 4:** (β_sym − ½)/Rest = 3,9920, also nahe 4. Leicht ist das zu sehen, weil Γ im Fall d = 3 in führender Ordnung ∝ g̃² geht: (1/½)² = 4. Ungeprüft. Wird es verfolgt, braucht es ein eigenes Vorab-Kriterium mit Nullmodell.
- **Instabilität bei g̃ = 1:** Bei g̃ = 1 (λ = ½, „Verstimmung = Frequenz“, H606) ist schon die endliche Box mit Schnitt instabil. Die Stärke λ = ½ verträgt sich mit einem Tachyon-Kanal also nicht.

## Folge
- Die Seed-Liste bleibt gleich.
- Mögliche Folgetests, jeweils mit neuer Vorab-Notiz:
  - Abfluss über einen kosmologischen Horizont, bei dem die Geometrie die Stärke festlegt;
  - der Faktor 4 zwischen β − ½ und dem Rest mit Nullmodell.
