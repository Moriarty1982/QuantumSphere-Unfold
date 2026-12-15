# Ergebnis H607 (k880): Ist „T-Zweig ruht“ der Lichtpunkt P? Mit beiden Werten für β

Vorab-Notiz: Vorab_H607_T_Zweig_Lichtpunkt.md (Commit 6f81e2d1, vor der Rechnung). Rechnung: k880_test_h607.py → k880_out.txt (5 PASS, 4 FAIL); Gegenprobe k880b_gegenprobe.wl → k880b_out.txt (Wolfram-MCP, W1–W5 gleich).

## Urteil
**Trägt teilweise nach Wortlaut der Vorab-Regel (über b2), in der Sache nur umbenannt.** Das Wörterbuch t = μ/|k| = 2λ ↔ |B|/|E| (H296, Höhenlinie r70/H285) ist mit der Strafe verträglich und macht „T-Zweig ruht“ genau zum Lichtpunkt P (a). Es legt aber weder λ noch β fest und trennt die β-Werte nicht.

## Befunde
- **a (nicht blind, exakt, zwei Werkzeuge):**
  - a1: Die T-Zweig-Energie ist |k|(t − 1), null genau bei t = 1, also bei P.
  - a2: E₊/|E₋| = (1 + t)/(1 − t) = e^{2 artanh t}, die Doppler-Form.
  - a3: t = ½ (λ = ¼) ist der Punkt, ab dem nach H605 jede Richtung bis π/2 stabil ist (sin θ* = 1). Seine Rapidität ist artanh ½ = ½ ln 3.
- **b1 nicht erfüllt.** Die Ränder an M (t = β) und T (t = 1/β) sind exakt arcsin(1/(2β)) bzw. arcsin(β/2):

  | Wert | θ*_M | θ*_T |
  |---|---|---|
  | β_sym | 65,5156° | 15,9443° |
  | ½ ln 3 | 65,5384° | 15,9413° |
  | β_S | 65,5129° | 15,9447° |

  Keiner ist ein Bestandswinkel. Die nächsten sind 60° (5,5° daneben) und 15° (0,94° daneben).
- **b2 nach Wortlaut erfüllt, in der Sache nicht.**
  - Jordan-Blöcke bei θ ≠ 0 gibt es nur auf der Achse k ∥ e₈. Das ist der Befund von H603 und gilt für jedes λ (Kontrolle bei λ = 0,137 / 0,37 / 0,5 / 1,3).
  - Bei θ = 0 liegt der Deckel für jedes λ (H600).
  - Außerhalb der Achse e₈ gibt es bei θ ≠ 0 keinen Jordan-Block.
  - Mangel der Vorab-Notiz: Die Liste der Bestandswinkel enthielt θ = 0, und die Achse e₈ war nicht ausgenommen. Damit war b2 für jedes λ erfüllbar.
  - Berichtigung im Lauf: Der erste Lauf meldete falsche Jordan-Treffer mit dim Kern = 0, weil das Clusterzentrum gerundet wurde. Das ist im Skript behoben und kommentiert.
- **b3 nicht erfüllt.** Die Dualität t ↦ 1/t (J_B, M ↔ T) verknüpft weder die Ränder noch die Spektren. Nur bei t = 1 sind beide Seiten gleich.
  - θ*(1/t) = 90° − θ*(t) gilt nur an zwei Punkten, t = √(2 ∓ √3) = 0,5176 und 1,9319 (Wolfram).
  - Nachträglich, kein Befund: 0,5176 ist der Wert „c1 Δ/2 = 1 ⇒ β 0,5176“ aus H559.
- **b4 nicht erfüllt.** Nichts verstärkt den Abstand der β-Werte (1,8·10⁻⁴ relativ). Der Rand an M trennt sie 1,9-fach, der an T 1,0-fach.
- **c nicht erfüllt.** Keine Bestandsstelle liest Verstimmung oder Frequenz als |B|/|E| oder als Geschwindigkeit.

## Der andere Wert für β (½ ln 3)
- In der Strafe erscheint ½ ln 3 exakt, aber nur als Rapidität des Vollstabilitätspunkts λ = ¼ (t = ½; a3, nicht blind). Das ist dieselbe Zahl artanh ½ wie in H271.
- Als β gelesen braucht der Wert die Setzung „Tiefe (Rapidität) = Geschwindigkeit“ (H276). Das ist genau die Umbenennung, die der Autor nicht setzen wollte.
- Der Grund für λ = ¼ fehlt ebenso wie der für λ = ½ (H606).
- Unter dem Wörterbuch t = β sitzt M bei λ = β/2 = 0,2747 > ¼, also knapp oberhalb dieses Punkts. Die Strafe unterscheidet β_sym, ½ ln 3 und β_S nur in der Rundung.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** a1–a3, die Ränder an M und T, b3 (zwei Punkte).
- **Gesetzt:** das Wörterbuch t = μ/|k| ↔ |B|/|E|, die Strafe, ihre Stärke λ und der Winkel der Stelle.
- **Nachträglich:** der Abstand zur Zahl 0,5176 aus H559.
- **Rückwärts bestimmt:** nichts.

## Seed-Liste
Gleich (6 Zahlen, 1 Bit, 8 Setzungen). β_sym bleibt Zählpostulat, ½ ln 3 bleibt Alternativlesart. „Kompensator als Strafe auf das Feld“, Stärke λ, u² = 0 und T-Vorzeichen bleiben gesetzt. Register v5.14.0 unverändert, OP1–OP5 offen.

## Möglicher Folgetest
Gibt der Bestand einen Grund für den Vollstabilitätspunkt λ = ¼ (t = ½, Rapidität ½ ln 3)? Zum Beispiel könnte das Gewicht ½ von G (H288) dort als t = ½ stehen statt als λ = ½.
