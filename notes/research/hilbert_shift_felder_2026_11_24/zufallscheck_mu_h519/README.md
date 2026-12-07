# Zufallscheck zu μ ≈ ¾ (k754), Ergebnis

Stand 07.12.2026. Erkundung, nicht blind, rein diagnostisch (Skill `chance-look-elsewhere`). Zählung vorab in `Methode_k754.md`
festgelegt und committet. Rechnung `k754_zufall_mu.py` (Ausgabe `k754_out.txt`), Gegenprobe Wolfram `k754b_gegenprobe.wl` (`k754b_out.txt`).
Kein Urteil, keine H-Nummer. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.11.0 unverändert, OP1 offen.

## Ergebnis in zwei Sätzen
1. **Keine Gleichheit.** Bei μ = ¾ ist T_b/T_c = 1,8649754, γ_L = 1,8646998; relative Differenz 1,48·10⁻⁴ (exakte Zahlen, beide Rechnungen).
   μ = ¾ ist also keine Identität des Modells, sondern höchstens eine dritte Näherungs-Lesart.
2. **Zufall: hängt an der Zählung, liegt an der Grenze.** Nur die zwei gedruckten Wurzeln gezählt, ist ein so naher einfacher Bruch selten
   (0,13 % bis 0,6 %); mit allen 178 Zahlen aus k750 gezählt, liegt die erwartete Trefferzahl bei 0,11 bis 0,57, also um den Maßstab 0,3.

## Zahlen
| Zählung | q ≤ 4 | q ≤ 6 | q ≤ 10 |
|---|---|---|---|
| G2 (μ_A, μ_T), erwartete Treffer | 0,0013 | 0,0030 | 0,0064 |
| G8 (je Wurzel μ, μ², r_b/r_c, anderes Verhältnis) | 0,015 | 0,027 | 0,072 |
| Obergrenze über 178 gedruckte Zahlen von k750 | 0,11 | 0,27 | 0,57 |

- Nullmodell: γ_L ersetzt durch g gleichverteilt in [1,5; 2,5], 200 000 Züge, Seed 754; Fenster = beobachteter relativer Abstand
  d = 1,21·10⁻⁴. Gegenprobe (Maß der Fenster exakt statt Züge) für G2, q ≤ 4: 0,00112 gegen 0,00127 ± 0,00008 aus den Zügen.
- Von den acht Größen am echten γ_L trifft nur μ_T; die nächstbeste liegt 1,8·10⁻³ neben einem Bruch (A(μ_T) bei 37/6).
- Nach dem Maßstab (k235, erwartet ≳ 0,3 = mit Zufall verträglich): G2 und G8 liegen darunter, die Obergrenze über alle Zahlen von H519
  liegt je nach Bruchmenge darunter oder darüber. Nicht gezählt sind die Vergleiche der Nachbar-Tests H518, H520–H522; sie heben die Zahl weiter.
  **Lesart: unter Zufall selten in der engen Zählung, mit Zufall verträglich in der weiten; der Check entscheidet nicht.**

## Was μ = ¾ als Lesart hieße (nachträglich, nicht blind)
- β = 0,5494668 statt Register 0,5494056 und ½ ln 3 = 0,5493061. In m_W: +2,65 MeV gegen das Register (½ ln 3: −4,32 MeV, H491).
  Alle drei liegen im heutigen m_W-Fenster; μ = ¾ läge auf der anderen Seite des Registers als ½ ln 3.
- Im Bestand fehlt alles, was die Lesart bräuchte: eine Masse am de-Sitter-Augenblick, ein Grund für ¾ der Nariai-Masse und ein Grund,
  warum das Verhältnis zweier Horizont-Temperaturen der Lorentz-Faktor zwischen R und M sein soll. μ bleibt **rückwärts bestimmt**.

## Berichtigung
Ergebnis_H519 nennt für μ = ¾ einen Abstand „rund 1,8·10⁻⁴“ von T_b/T_c zu γ_L. Richtig ist 1,48·10⁻⁴ (relativ) bzw. 2,76·10⁻⁴ (absolut).
Die Aussage dort („kein Befund ohne Nullmodell“) bleibt.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet (zwei Rechnungen): Ungleichheit bei μ = ¾; die Zufallsquoten unter der vorab festgelegten Zählung.
- Gesetzt: Nullmodell (Bereich von g), Bruchmengen, Liste G8.
- Nachträglich: der Treffer selbst und die Lesart β = 0,5494668.
