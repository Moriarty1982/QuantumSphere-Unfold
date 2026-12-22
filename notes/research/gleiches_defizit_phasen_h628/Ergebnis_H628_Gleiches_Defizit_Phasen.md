---
test: H628
blind: partial
not_blind: ["Teil a ganz (x, x_nu, 1,78 sigma aus H213; q = 2 aus H299 T6)", "Lage von q = 1, 2, x_C/x_A, cosh eta, 2/sqrt3 gegen q_obs vor der Rechnung überschlagen", "Erwartung: b mit heutigen Daten nicht erfüllbar"]
---

# Ergebnis H628 (k903): Gleiches Defizit der Phasen von geladenen Leptonen und Neutrinos

**Stand:** 22.12.2026. Vorab-Notiz: `Vorab_H628_Gleiches_Defizit_Phasen.md` (Commit db7bb69, vor der Rechnung). Rechnung `k903_test_h628.py`
(Ausgabe `k903_out.txt`, 7 PASS, 0 FAIL), Gegenprobe `k903b_gegenprobe.wl` (Ausgabe `k903b_out.txt`), Commit e9c7807.
Modell: Hypothese, Kriterien und Urteil Claude Fable 5.2 (Cloud-Thread); Bestandssuche, Rechnung und Gegenprobe Subagenten
(Claude Sonnet 5.6) und Wolfram (MCP).

**Urteil: widerlegt nach Wortlaut der Vorab-Regel** (b und c nicht erfüllt, „dasselbe relative Defizit“ q = 2 mit 16,8σ ausgeschlossen).
Der gemeinsame absolute Versatz (Setzung S3) bleibt verträglich (1,78σ). Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Was gerechnet wurde

Defizite gegen die Baumwerte: δ_e = π/12 − x, δ_ν = π/6 − x_ν, beide in der Brannen-Form mit K = ⅔.

| Größe | Wert | Herkunft |
|---|---|---|
| x_A (K = ⅔, φ aus Z3) | 0,03957734070 ± 3,9·10⁻¹⁰ | gemessene Polmassen, K gesetzt |
| x_B (drei Massen frei) | 0,03957462590 ± 6,26·10⁻⁶ | wie H213 |
| x_C (volles Modell mit Störung P) | 0,04122956199 ± 6,28·10⁻⁶ | δ_e = 132,6377201°, ρ = 0,9993004 |
| x_ν (D1, NuFIT 6.1 mit SK) | 0,043359035 ± 0,002129 | aus R = 0,030015930(457), K = ⅔, normale Ordnung |
| x_ν (D2, ohne SK) | 0,043913740 ± 0,002171 | Δm²₃₁ aus H99b, Δm²₂₁ wie D1 (erschlossen) |
| x_ν (D3, Δm²₂₁ von JUNO) | 0,044045817 ± 0,002509 | |

q_obs = x_ν/x_A = 1,095552 ± 0,053806 (D1).

## Kriterien

- **a (nicht blind): erfüllt.** x_B, x_ν und φ reproduzieren H213/H495. q = 1 liegt bei +1,776σ, q = 2 bei −16,809σ.
- **b: nicht erfüllt.** Abstände der 16 Kandidaten von q_obs (D1, Nenner x_A, in σ): 1: −1,78; x_C/x_A = 1,041747: −1,0000;
  2/√3: +1,10; cosh η: +1,88; 1 + β²: +3,83; 1/cosh η: −4,83; √2: +5,92; cosh²η: +6,26; 3/2: +7,52; 1/γ_L: −10,39; e^(−η): −10,34;
  √3: +11,83; e^η: +14,10; γ_L: +14,30; 2: +16,81; 3: +35,40. q = 1 ist nicht mit 3σ ausgeschlossen, also zeichnen die Daten kein
  anderes Maß aus. Der einzige Kandidat am 1σ-Fenster (x_C/x_A) liegt genau auf der Kante: mit der Monte-Carlo-Streuung der Saat 628
  ist er Treffer (|d| = 0,99999), linear nicht (1,0008); über die Saaten 1 bis 40 nur in 6 Fällen. Zufallsanteil 0,593 (bzw. 1,000 ohne
  Treffer), Schwelle 0,05. Mit D2 und D3 liegt stattdessen 2/√3 im Fenster (Zufallsanteil 0,59 bzw. 0,65).
- **c: nicht erfüllt.** Der Bestand führt den gemeinsamen Versatz als Setzung S3 (H168/H173), keine Stelle leitet einen Faktor zwischen
  den Defiziten der Sektoren her (H166d: keine Übertragung der Phase zwischen Frames, 0 von 24; H299 T6: Faktor 2 ausgeschlossen;
  H235: andere Baummodelle +9,2σ). Einen Abfluss, der beide Sektoren speist, gibt es nicht (H622: der Kanal ist instabil; H436, H416).
- **d (Zusatz):** Mit den JUNO-Zielen (Δm²₂₁ 0,3 %, Δm²₃₁ 0,2 %; Zahlen nicht am Original geprüft) ist σ_R/R = 0,36 % und σ_q = 0,0127.
  Bliebe der heutige Zentralwert, läge q = 1 dann bei 7,5σ. Die Kandidaten wären von q = 1 getrennt: x_C/x_A mit 3,3σ, 2/√3 mit 12,2σ,
  cosh η mit 15,5σ, alle übrigen mit mehr als 23σ. Für 3σ zwischen q = 1 und x_C/x_A reicht σ_R/R = 0,395 %.
  Modellabhängigkeit: dx_ν/dK = −0,52983 bei festem R; x_ν = x_A verlangt K_ν = ⅔ + 0,00724.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (Rechnung):** die Abstände oben; dass „relativ zum Baum“ und „relativ zur Phase selbst“ dieselbe Gleichung q = 2 sind.
- **Gesetzt:** Brannen-Form für Neutrinos (H99, P1), K = ⅔ in beiden Sektoren (Z2), normale Ordnung, Zweigwahl, die Kandidatenliste,
  das 1σ-Fenster. x_ν ist keine unabhängige Messung, gemessen ist nur R.
- **Frame und Versatz:** gerechnet, nicht nur behauptet. Die Frame-Faktoren zwischen R und M als Verhältnis der Defizite liegen bei
  +1,9σ (cosh η), −4,8σ (1/cosh η) und jenseits von 6σ (cosh²η, e^(±η), γ_L, 1/γ_L). Kein Frame-Faktor passt besser als q = 1.
- **Nachträglich, kein Befund:** Nimmt man das Defizit des vollen Modells (x_C statt x_A) als Maß, liegt der gemeinsame Versatz bei
  1,00σ statt 1,78σ (D1), bei 1,24σ (D2) und 1,12σ (D3). Das Register setzt δ_ν = π/6 − φ mit φ = x_A; ob im Re-Sektor x_A oder x_C
  einzusetzen ist, legt keine Bestandsstelle fest (H496: Z2 und Z3 für die volle Matrix sind Lesart). Der Unterschied ist heute
  0,78σ und wird mit den JUNO-Zielen 3,3σ.

## Mängel der Vorab-Notiz

- Der σ-Abstand war nicht genau definiert (Monte Carlo oder linear, in q oder in R); der Subagent hat vor dem Lauf (q_c − q_obs)/σ_q
  mit Monte-Carlo-σ festgelegt. Der Kandidat x_C/x_A steht dadurch auf der Kante; das Urteil hängt nicht daran.
- σ(Δm²₃₁) war gerundet als (21) angegeben, gerechnet wurde mit 0,0205 wie in H213. Zahl der Monte-Carlo-Ziehungen (10⁶) nicht vorgegeben.
- D2: Δm²₂₁ der Spalte ohne SK steht nicht im Repo und ist erschlossen (reproduziert die +2,03σ aus H99b).
- Die JUNO-Ziele sind nicht am Original geprüft.

## Werkzeuge und Prüfungen

Python (mpmath/numpy) als Hauptrechnung, Wolfram Language über MCP als Gegenprobe: 61 Vergleichswerte, größte relative Abweichung
7,9·10⁻¹⁰ (dx_ν/dK), keine Warnungen im maßgeblichen Lauf. Wolfram hat Monte Carlo und Zufallskontrolle nicht nachgerechnet und die
Abstände nur linear für D1/x_A. Die Zeilen von `k903b_out.txt` sind aus der Werkzeugausgabe übertragen. Qiskit nicht geeignet.

## Folgetests (Vorschläge, nichts vergeben)

- Welches Defizit gehört in den Re-Sektor: φ der ungestörten Form oder das des vollen Modells (hat der Re-Sektor eine eigene Störung)?
- Vorhersage für JUNO festschreiben: R für q = 1 mit x_A (0,030839, H99) und mit x_C als zwei getrennte Zeilen, vor der Messung.
