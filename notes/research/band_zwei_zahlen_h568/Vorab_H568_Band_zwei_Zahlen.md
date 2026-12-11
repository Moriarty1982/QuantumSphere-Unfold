# Vorab H568 (k837): Band rückwärts mit zwei freien Zahlen, Toleranz 0, zufällige Zielwerte als Kontrolle

**Stand:** 11.12.2026, vor jeder Rechnung festgeschrieben. Auftrag des Autors (Karte nach H567): „Zweite Zahl zulassen“.
Hypothese, Kriterium und Vorwissen: Claude Fable 5.2. Rechnung und Gegenprobe folgen (Sonnet-Subagent, Python und Wolfram).
Rückwärtssuche: alles, was hier gefunden wird, ist **rückwärts bestimmt** und keine Herleitung.

## Anlass
H565 (k834) suchte eine Zahl x (Zellen je Umlauf) und fand höchstens drei Ablesungen zugleich, nie mit OP1. Die Lehre dort: das
Zufallskriterium war schwach, künftig Toleranz 0 und zufällige Zielwerte. H568 lässt eine zweite stetige Zahl zu und prüft, ob das
mehr leistet als ein Fitparameter.

## Grundsatz (vorab)
Mit N freien Zahlen lassen sich N Gleichungen immer erfüllen. Ein Befund ist nur ein **Überschuss**: mehr erfüllte Gleichungen als
freie Zahlen, oder eine Lösung, die bei zufälligen Zielwerten selten ist.

## Aufbau
r_m(x) = m·x − round(m·x). Ablesungen wie in H565, jetzt als Gleichungen (Toleranz 0):
- **A (OP1):** x ∈ [3,6378188; 3,6425228] (β = 2/x im m_W-Fenster; Intervall, keine Gleichung).
- **B (OP2):** |Versatz nach m Umläufen| = ½, m ∈ {1, 2, 4}.
- **C′ (OP3):** Zellenwinkel · |Versatz nach 1 Umlauf| = θ, θ ∈ {π/4, π/6, π/12}.
- **D (OP4):** Zellenwinkel · |Versatz nach m′ Umläufen| = q·φ, φ = 0,0395773, q ∈ {1, 3}, m′ ∈ {1, 2, 3, 4}.

Zwei Varianten für die zweite Zahl (beide vorab, keine weitere):
- **V1 (x, α):** der Zellenwinkel α ∈ (0, 2π] ist frei (in H565 war α ∈ {π, 2π}). Versatz = r_m(x).
- **V2 (x, h):** der Kopf startet um h ∈ [0, 1) Zellen versetzt, Versatz nach m Umläufen = m·x + h, auf (−½, ½] gefaltet; α ∈ {π, 2π}.
Eine dritte denkbare Variante (zwei unabhängige Windungszahlen, je Problem eine) entkoppelt die Probleme und wird nicht gerechnet;
sie wäre ohne Aussage.

## Messgrößen
1. **Alle vier (A, B, C′, D).** Das sind drei Gleichungen für zwei Zahlen. Je Variante wird C′ benutzt, um die zweite Zahl
   auszuschalten; es bleibt x im Fenster A mit zwei Restgleichungen B und D. Fehlmaß F₄ = min über x im Fenster und über alle diskreten
   Wahlen von max(d_B, d_D), d_B und d_D als Abstand des jeweiligen Versatzes vom Sollwert in Zellen. F₄ = 0 hieße exakter Treffer.
2. **Drei mit OP1 (A und zwei Gleichungen).** Zahl n₃ der Lösungen (x im Fenster, zweite Zahl zulässig, je diskrete Wahl einzeln
   gezählt) für die Paare (C′, D), (B, C′), (B, D).
3. **Kontrolle mit zufälligen Zielwerten** (Saat 568, 2000 Sätze): Fenster gleicher Breite mit Mitte gleichverteilt in [1, 10];
   φ′ logarithmisch gleichverteilt in [0,01; 0,1]; drei Winkel θ′ gleichverteilt in (0, π/2); Sollwert für B gleichverteilt in
   (0, ½]. Dieselben diskreten Wahlen. Daraus p₄ = Anteil der Sätze mit F₄′ ≤ F₄ und p₃ = Anteil mit n₃′ ≥ n₃.

## Hypothese und Kriterien
- **H568a (Überschuss).** Es gibt in V1 oder V2 ein Paar, das alle vier Ablesungen erfüllt: F₄ ≤ 5·10⁻⁸·(Ableitung von D nach φ)
  (Rundung von φ), praktisch F₄ < 10⁻⁶. *Erfüllt* dann; *nicht erfüllt* sonst.
- **H568b (selten unter Zufall).** p₄ ≤ 0,01 in mindestens einer Variante. Zwei Varianten werden geprüft, daher zählt die Schwelle
  0,005 je Variante.
- **H568c (drei mit OP1 sind mehr als ein Fit).** n₃ ≥ 1 und p₃ ≤ 0,005 je Variante.

## Urteilsregel
a erfüllt: trägt (rückwärts bestimmt, dann Bestandsprüfung der zwei Zahlen als Folgetest). a nicht, aber b oder c: trägt teilweise.
Keines: widerlegt (die zweite Zahl ist nur ein Fitparameter).

## Erwartung (offen gesagt, vor der Rechnung von Hand abgeschätzt, also nicht blind in diesen Punkten)
- A und B zugleich gehen in V1 nicht: B legt x = (n + ½)/m fest, im Fenster liegt keiner dieser Werte (nächster 3,625). In V1 ist also
  d_B ≥ etwa 0,05 und a nicht erfüllt.
- In V1 gibt es voraussichtlich genau eine Lösung von A mit C′ und D: m′ = 3, q = 3, θ = π/6, x ≈ 3,6394, α ≈ 1,45 (kein
  Bestandswinkel). Erwartet p₃ nicht klein.
- V2 ist nicht abgeschätzt (blind). Gesamterwartung: widerlegt.

## Vorwissen geprüft
- H565 (k834): eine Zahl, Viertelzelle, OP1 nie dabei; Zufallskriterium schwach. H563 (k832): Kette hat 4 + c Zellen, Kopf sieht nur
  den Nahtwinkel. H567 (k836): Viertelzelle = Wahl des Wörterbuchs; Versatz ½ gehört zur ganzen Zelle, die Ablesung B liest die
  Monodromie. Die Ablesungen bleiben hier trotzdem wie in H565, damit der Vergleich gilt; das ist eine gesetzte Lesart.
- Seed-Liste: φ ist reine Messzahl (Z3), Kern-Winkel 45° ist Z2, β ist Z1 mit S2.
- Zufallscheck: `tools/krypto/METHODEN.md` (Look-elsewhere über alle diskreten Wahlen; hier durch die Kontrolle mit denselben Wahlen
  abgedeckt).

## Frame und Versatz
Reine Zahlensuche in Zellen des Bands. Das Fenster A ist das 2σ-Fenster von m_W, schon in β übersetzt (k358); sonst keine
Frame-Abbildung. Kein Lehrbuchgesetz als Werkzeug.

## Seed-Liste
Senken könnte ein Treffer höchstens nach einem Folgetest (Herleitung der zwei Zahlen aus dem Bestand); dieser Test allein senkt nichts.
Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge
Python (mpmath/numpy, `k837_test_h568.py` → `k837_out.txt`), Gegenprobe Wolfram (`k837b_gegenprobe.wl` → `k837b_out.txt`) für die
Lösungen mit den echten Zielwerten. Kein Qiskit, kein HDL-Vergleich.
