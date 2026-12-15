# Ergebnis H617 (k890): Zähl-Leiter für beide Nähen

15.12.2026. Vorab-Notiz: Commit c22b680c (vor der Rechnung). Python `k890_test_h617.py` → `k890_out.txt` (1 PASS, 1 FAIL);
Wolfram `k890b_gegenprobe.wl` → `k890b_out.txt` (alle γ_s auf 15 Stellen gleich, γ_M, γ_P, β_sym auf 20 Stellen).

## Urteil
**Trägt teilweise nach Wortlaut der Vorab-Regel (ein Treffer in b), in der Sache widerlegt.** Der einzige Treffer (s = ½) liegt zwischen den
beiden Ankern und ist von deren Nähen fast erzwungen; beide Vorhersagen außerhalb der Anker (s = 2, s = −1) verfehlen das Fenster.
Eine gemeinsame geometrische Leiter erklärt die zwei Nähen nicht. Mangel der Vorab-Notiz: s = ½ hätte als Interpolation ausgenommen werden müssen.

## Befunde
- **a erfüllt:** die Familie g_s(j) = 2^{1−s}(2j + 1)^s gibt bei s = 0 γ_M = 0,237532957965921 und bei s = 1 γ_P = 0,274066858232830
  (wie H614, relativ < 10⁻¹²).
- **b (blind), 1 von 3 Treffern (Fenster 3·10⁻³):**

  | s | g(j) | γ_s | Leiter E | δ_s | |
  |---|---|---|---|---|---|
  | 2 | ½(2j+1)² | 0,315573143042 | 0,317199494711 | 5,13·10⁻³ | kein Treffer |
  | ½ | √2·√(2j+1) | 0,255109196782 | 0,255639779555 | 2,08·10⁻³ | Treffer |
  | −1 | 4/(2j+1) | 0,206981795002 | 0,206027115365 | 4,63·10⁻³ | kein Treffer |
  | Anker 0 | 2 | 0,237532957966 | 0,237899621033 | 1,54·10⁻³ | |
  | Anker 1 | 2j+1 | 0,274066858233 | 0,274702820487 | 2,32·10⁻³ | |

  Der Quotient je halber Stufe γ_s/γ_{s−½} läuft von 1,0612 (s = −1,5) über ein Maximum 1,07431 (s = 1) auf 1,0684 (s = 3); die Leiter
  verlangt konstant 1/(√3/2)^{½} = 1,07457. Die Zählpunkte sind keine geometrische Folge; das Leitermaß stimmt nur in der Nähe von s = 1.
  Die Abweichung vom Leitermaß wechselt bei den Ankern das Vorzeichen nicht (beide E zu groß), außen wächst sie nach beiden Seiten.
- **c nicht erfüllt:** keine Bestandsstelle führt eine Gewichtsfamilie zwischen M und P oder einen Quotienten √3/2 der Zählpunkte
  (Suche nach `(2j+1)^s`, „Gewichtsfamilie“, `g_s(j)` ohne Fund).
- **d (Kontrolle, nicht blind):** mit glatter Fläche j + ½ (H288) gilt γ_M = ln 2/π exakt, β = 1/√3, 2γ_P/β = 0,8927 und
  γ_M/γ_P = 0,8562: beide Nähen verschwinden (Abstände 11 % und 1,1 %). Sie hängen an der Casimir-Fläche, nicht an der Bauart der Zählung.

## Hergeleitet / gesetzt / nachträglich
- Hergeleitet (zwei Werkzeuge): die γ_s der Familie, die Abstände, der Verlauf des Quotienten.
- Gesetzt: die Gewichtsfamilie (Interpolation, nicht im Bestand), die Leiterform E, das Fenster 3·10⁻³.
- Nachträglich: die Lesart „Treffer bei s = ½ ist Interpolation“; der Verlauf des Quotienten (Maximum bei s ≈ 1).

## Seed-Liste
Gleich (6 Zahlen, 1 Bit, 8 Setzungen). Zählpostulat (Gewicht 2, Casimir-Fläche) und „P zählt alles“ bleiben gesetzt; β_sym bleibt
Zählpostulat, ½ ln 3 Alternativlesart; Register v5.14.0 unverändert; OP1–OP5 offen.

## Lehre
Bei Leiter- oder Interpolationstests nur Vorhersagen außerhalb der Anker als blind werten.
