# Ergebnis H529: Das Nullteiler-Wort W_k als Takt verlängert den OP5-Sonden-Lauf, hält J aber nicht bis zum Fensterrand

**07.12.2026. Vorab-Notiz `Vorab_H529.md` (Commit 547c201). Skript `k761_takt_wk_op5_h529.py`, Ausgabe `k761_out.txt`; Gegenprobe `k761b_gegenprobe.wl`,
Ausgabe `k761b_out.txt`; Nachtrag `k761c_nachtrag.py` → `k761c_out.txt`. Status: K1 erfüllt, K2 nicht erfüllt ⇒ trägt teilweise.**

## Kontrollen
- Ohne Takt wird H514 reproduziert: e₈ 122 Treffer, Median t₀ 2,404, kein Lauf bis 8 positiv. Takt-Routine ohne Sprung = t_zero bis 1,3·10⁻⁸.
- W_k orthogonal, W_k e₀ = e_k, W_k² = H_S (−1 auf e₀, e_k) für k = 9–15 (Python); Wolfram für k = 11 exakt, dazu W⁴ = 1.
- Wolfram: Ziehung 30, k = 11, Δ = π/2: t₀ = 2,8933707 (Python 2,893371).

## Ergebnis (e₈ als übernehmende Kern-Sonde, Klasse B, Saat 514, Δ = π/2, Fenster bis 8)
| k | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|
| Median t₀ | 4,15 | 4,10 | 4,07 | 4,26 | 6,76 | 4,08 | 4,21 |
| J > 0 bis 8 | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 (Median ≥ 3,0) | 7 von 7 (4,07–6,76 gegen 2,40) | ≥ 5 von 7 | erfüllt |
| K2 (J > 0 bis 8 in ≥ 25 %) | 0 von 7 (0 %) | ≥ 5 von 7 | nicht erfüllt |

**Urteil: trägt teilweise.** Der Takt W_k verlängert den Lauf deutlich (Median 2,40 → etwa 4,1, bei k = 13 6,8), hält J aber in keinem Treffer bis t = 8 positiv.
Im Unterschied zur stetigen Drehung (H526, verkürzt) und zum Takt L(e₈) (Punkt 41, kehrt J um) wirkt das Wort als Takt in die richtige Richtung.

## Vergleiche (nicht Teil des Urteils)
- Doppeltakt H_S = W_k² (ändert J nicht): Median 3,55; W_k⁻¹: 3,55; L(e₈): 2,07 (J kippt am ersten Takt, wie Punkt 41).
- Taktabstand: Δ = π/4 Median ≈ 3,3; Δ = π und 3π/2 genau 2,40 (der erste Takt bei 3,64 bzw. 5,21 kommt nach allen Nullstellen; Wirkung null).
- e₀ als Kern-Sonde (66 Treffer, Median 1,91): mit Takt unverändert 1,91 (alle Nullstellen vor dem ersten Takt bei 2,07).

## Nachträglich (Nachtrag k761c, nicht Teil des Urteils)
- Die Verlängerung kommt vom Sprung vor der ersten Nullstelle: schon ein einzelner Takt bei ½ + π/2 gibt Median 3,85, und dann bleibt J in 14 % der Treffer bis 8
  positiv (ebenso ein einzelner Takt bei 1,80: 14 %, bei 2,30: 11 %). Die weiteren Takte der Folge drücken diesen Anteil auf 0 % (bei 22 % kippt J direkt an einem Sprung).
- Auch der Doppeltakt H_S (Vorzeichenwechsel auf e₀, e_k, J unverändert) verlängert auf ≈ 3,55, aber nie bis 8. Ein Teil der Wirkung ist also bloß die Störung der Phasen
  vor der Nullstelle; nur W_k selbst (Gewicht von e_k nach e₀) bringt einzelne Läufe bis zum Rand.
- Die Wirkung hängt am gesetzten Δ (π/2 und kleiner wirkt, π nicht), die OP5-Zeit hat keine Skala (Punkt 41). Ein Grund für Δ = π/2 im Bestand fehlt (gesetzt in der Vorab-Notiz).

## Lesart
Marcs Regel „Zeitumkehr erlaubt, wenn per Drehung aufhebbar“ hat mit W_k nicht nur einen algebraischen Träger (H527, Punkt 63), sondern als Takt auch eine Wirkung
in die richtige Richtung: der Zeitpfeil hält länger. Ein dauerhafter Pfeil bis zum Fensterrand entsteht aber nur bei einem einzelnen, früh gesetzten Takt und nur in
einem Siebtel der Fälle; die regelmäßige Folge hebt das wieder auf. Ob ein Takt nach einer Regel (etwa nur bei drohendem J → 0) den Pfeil hält, ist nicht geprüft.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); Δ ist gesetzt und nicht in die Liste aufgenommen (kein getragener Befund). Register v5.11.0 unverändert, OP5 offen
(J beschränkt, Λ Eingabe).
