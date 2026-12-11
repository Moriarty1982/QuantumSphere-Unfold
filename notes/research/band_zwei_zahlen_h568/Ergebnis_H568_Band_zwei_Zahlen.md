# Ergebnis H568 (k837): Eine zweite freie Zahl am Band ist nur ein Fitparameter

**11.12.2026. Vorab-Notiz `Vorab_H568_Band_zwei_Zahlen.md` (Commit e26e80de, vor der Rechnung, unverändert). Skript `k837_test_h568.py`, Ausgabe `k837_out.txt` (13 PASS, 0 FAIL, Laufzeit 60 s, 15 GB RAM frei). Gegenprobe `k837b_gegenprobe.wl`, Ausgabe `k837b_out.txt` (Wolfram, nur Teile M1 für V1 und M2).**

**Urteil: widerlegt** nach der Urteilsregel der Vorab-Notiz (a, b und c nicht erfüllt): die zweite Zahl ist nur ein Fitparameter. Rückwärtssuche, alles Gefundene ist **rückwärts bestimmt** und keine Herleitung. Nicht blind in V1 (die Hand-Abschätzung der Vorab-Notiz ist eingetroffen: genau die erwartete Lösung), V2 und die Zufallskontrolle waren blind.

## Aufbau (nach der Vorab-Notiz)
Ablesungen A (OP1, x im Fenster [3,6378188; 3,6425228], β = 2/x), B (OP2, Versatz ½ nach m ∈ {1, 2, 4} Umläufen), C′ (OP3, Zellenwinkel · Versatz = θ ∈ {π/4, π/6, π/12}), D (OP4, Zellenwinkel · Versatz nach m′ ∈ {1, …, 4} Umläufen = q·φ, q ∈ {1, 3}, φ = 0,0395773), Toleranz 0. V1: x und der Zellenwinkel α frei. V2: x und der Startversatz h frei, α ∈ {π, 2π}, Vorzeichen σ. Fensterbreite 0,0047040.

## Befunde
**H568a nicht erfüllt.** Kein Paar erfüllt alle vier Ablesungen (Schwelle F₄ < 10⁻⁶).

| Variante | F₄ (Zellen) | bei | begrenzt durch |
|---|---|---|---|
| V1 (x, α) | 0,0512752 | x = 3,6378188 (Fensterrand), β = 0,549779995, α = 2,168522727 | B mit m = 4 (d_B = 0,0512752, d_D = 0,0317912) |
| V2 (x, h) | 0,0544855 | θ = π/12, α = π, σ = −1, x = 3,6378188, h = 0,278847867 | B mit m = 2 (d_B = 0,0544855, d_D = 0,0455398) |

In V1 schließen sich A und B aus: kein x = (n + ½)/m (m = 1, 2, 4) liegt im Fenster (S6). F₄ ist gitterunabhängig (N = 4001, 20001, 200001; Abweichung < 10⁻⁹, S7, S8).

**H568b nicht erfüllt.** Kontrolle mit 2000 Sätzen zufälliger Zielwerte (Saat 568, dieselben diskreten Wahlen):

| Variante | F₄ echt | p₄ (Anteil F₄′ ≤ F₄) | Median F₄′ | 1-%-Quantil F₄′ | Schwelle |
|---|---|---|---|---|---|
| V1 | 0,0512752 | 0,3290 | 0,081501 | 0,0013120 | 0,005 |
| V2 | 0,0544855 | 0,8505 | 0,020249 | 0,00033780 | 0,005 |

In V2 ist der echte Satz schlechter als der Median der Zufallssätze. In V1 sind 213 Sätze ohne endliches F₄′. Kontrollroutine auf den echten Zielwerten reproduziert M1 und M2 (S12), Gitter N = 4001 gegen N = 400001 an 40 Sätzen: Abweichung 0 (S13).

**H568c nicht erfüllt.** Mit OP1 und je zwei Gleichungen gibt es je Variante genau eine Lösung, beide vom Typ (C′, D), keine mit B:

| Variante | Lösung | x | β = 2/x | zweite Zahl |
|---|---|---|---|---|
| V1 | θ = π/6, q = 3, m′ = 3 | 3,6394107824 | 0,549539505 | α = 1,452064427 (83,2°, kein Bestandswinkel) |
| V2 | α = 2π, σ = +1, θ = π/6, q = 1, m′ = 4 | 3,6409885299 | 0,549301373 | h = 0,442344803 |

Je Paar (C′D, B C′, B D): V1 {1, 0, 0}, V2 {1, 0, 0}. Einsetzen: Rest < 10⁻¹² und α zulässig (S9), brentq-Gegenrechnung gleich der exakten Zählung (S10, S11). Zufall liefert mindestens so viele Lösungen in 29,1 % (V1, p₃ = 0,2910; n₃′ Mittel 1,1605, Maximum 14) bzw. 82,8 % (V2, p₃ = 0,8275; n₃′ Mittel 2,9795, Maximum 32) der Sätze; Schwelle 0,005. Die Erwartung der Vorab-Notiz für V1 (m′ = 3, q = 3, θ = π/6, x ≈ 3,6394, α ≈ 1,45) ist eingetroffen.

**Kettenpunkt (kein Kriterium).** Beide x sind nicht der Kettenpunkt x = 4 + c = 3,640218899 (β = 0,549417509, im Fenster, S5). Dort: B-Rest min_m ||r_m| − ½| = 0,06087560; für α = θ/|r₁| bei θ = π/6 α = 1,455326 und kleinster D-Rest 0,003261532 (π/4: 0,05447365; π/12: 0,01815788); in V2 bei h = 0: B 0,06087560, C′ 0,3448875 (α = π) bzw. 1,475173 (α = 2π), D 0,1305324 bzw. 0,3797968.

## Einordnung
Mit zwei freien Zahlen sind zwei Gleichungen immer erfüllbar. Das Fenster A ist ein Intervall, daher ist „OP1 plus zwei Gleichungen“ hier kein Überschuss. OP2 (Ablesung B) geht mit OP1 in keiner Variante zusammen. Damit ist die Rückwärtssuche am Band mit den Ablesungen aus H565 ausgeschöpft: eine Zahl (H565) bündelt OP2 und OP3 ohne OP1, zwei Zahlen fügen nur einen Fit hinzu. Die Ablesungen selbst bleiben gesetzte Lesarten (H567: B liest die Monodromie, nicht den Versatz aus H270).

**Lehre zur Methode:** das Kontrollverfahren mit Toleranz 0, zufälligen Zielwerten und denselben diskreten Wahlen trennt sauber; es ersetzt das schwache Kriterium aus H565 (Anteil der Treffermenge).

## Lesart: hergeleitet, gesetzt, rückwärts bestimmt
- **Hergeleitet (exakt bzw. numerisch geprüft):** die Lösungsmengen je Variante und diskreter Wahl, F₄ als Minimum über das Fenster.
- **Gesetzt:** die vier Ablesungen A bis D und ihre diskreten Wahlen (aus H565), die zwei Varianten V1 und V2.
- **Rückwärts bestimmt:** x, α bzw. x, h der zwei Lösungen; keine ist eine Herleitung.

## Kontrollen und Grenzen
Frame und Versatz: Zahlensuche in Zellen, Fenster A = 2σ-Fenster von m_W in β (k358), keine weitere Frame-Abbildung. Wolfram-Gegenprobe: bestätigt die zwei Lösungen, das Fehlen von Lösungen mit B und F₄(V1); F₄(V2) und die Zufallskontrolle sind nur in Python gerechnet. Der erste Wolfram-Versuch (exaktes Gitter, 20001 Punkte, 30 Stellen) lief in die Zeitgrenze von 60 s (in `k837b_out.txt` vermerkt), danach numerisch mit 4001 Punkten. Die dritte denkbare Variante (zwei unabhängige Windungszahlen) wurde nach Vorab-Notiz nicht gerechnet. Ein HDL-Vergleich entfällt.

## Bilanz
- **Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen), kein Eintrag gesenkt; `Seed_Liste.md` nicht geändert. Restannahmen der Wandkette unverändert. Register v5.13.0 unverändert. OP1 bis OP5 offen.
- **Rollen:** Hypothese, Kriterium, Vorwissen, Gegenprobe und Urteil: Claude Fable 5.2; die Python-Rechnung schrieb ein Sonnet-Subagent, der durch ein Nutzungslimit abbrach, nachdem Skript und Ausgabe fertig waren; Buchführung: Claude Sonnet.
- H568 ist in keiner Runde (v5-r82 enthält H561 bis H566; eine spätere Runde wäre v5-r84, v5-r83 baut ein paralleler Thread).
- Nächste freie Nummern voraussichtlich H571, k844 (vor Vergabe gegen main und offene PRs prüfen).
