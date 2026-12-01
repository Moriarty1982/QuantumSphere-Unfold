# Ergebnis H313 (k537): Der Rückweg des Bestands liefert keine eigene Zahl für β im Fenster

**Datum:** 2026-11-30. **Vorab:** `Vorab_H313_Rueckweg_Lesart.md` (Commit 4eaecda, vor der Rechnung).
**Urteil: widerlegt** (kein Kandidat im Fenster, zweites Kriterium nicht erfüllt; wie vorab erwartet). **Im Ausgang nicht blind:** Dass
ein Rückweg von der Größe x außerhalb landet, stand vorab fest. Blind waren die acht Zahlen, die Tiefen und die Trefferdichte.
OP1 bleibt offen, das Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k537_test_h313.py` → `k537_out.txt` (Python, mpmath mit 30 Stellen). Keine Warnungen.
- `k537b_gegenprobe.wl` → `k537b_out.txt` (Wolfram Language; geschlossene Lösung mit DSolve, Nullstellen mit 25 Stellen). Alle Zahlen
  stimmen auf die gezeigten Stellen. Keine Warnungen.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein endlicher Such- oder Guard-Ablauf).
- Berichtigung zur Vorab-Notiz: Dort stehen arctan β = 0,502375 und artanh β = 0,617492 (von Hand); richtig sind 0,502387 und 0,617530.
  Kein Kriterium hängt daran.
- Grenzen: Fluss t′ = 1 + (B/A) t² aus H277/H285 mit Anschluss A = 1 und Tiefe ½ ln 3; der Rückweg wird als fester Faktor längs der
  ganzen Tiefe eingesetzt.

## Befund

**A Die acht Zahlen.** Keine liegt im Fenster [0,549074; 0,549784].

| Kandidat | Rückweg B/A | selbstkonsistent (x = β²) | mit x = ⅓ |
|---|---|---|---|
| K1 | −x | 0,534072 | 0,531602 |
| K2 | +x | 0,567843 | 0,568495 |
| K3 | −√x | 0,522166 | 0,519485 |
| K4 | +√x | 0,584022 | 0,583595 |

Zum Vergleich: Null-Lesart 0,549306, Zählpostulat 0,549406, Spiegel 0,5, Verdrehung 0,612151. Die Kandidaten liegen 0,015 bis 0,035
daneben; das Fenster ist 0,0007 breit. Am nächsten an einer Bestandsgröße liegt K1 selbstkonsistent bei 1/γ_L = 0,536279 (Abstand 0,0022,
kein Treffer). Der Hopf-Punkt 1/√3 = 0,577350 wird von K4 um 0,006 verfehlt.

**B Tiefen.** Mit dem Rückweg von M erreicht der Fluss M bei den Tiefen 0,567 (K1), 0,534 (K2), 0,583 (K3) und 0,522 (K4). Keine liegt
näher als 0,014 an einer der vier Bestandstiefen (½ ln 3, −ln β, arctan β, artanh β). Das zweite Kriterium verlangt 0,0003. Die
Null-Lesart erreicht M bei 0,549406, das ist 0,0001 neben ½ ln 3.

**C Der Rand aus H285.** K1 mit x = β² ist exakt der Fall, in dem der Fluss von R aus bei T endet (fester Punkt t* = 1/√x = 1/β = 1,820149).
M liegt dann bei der Tiefe artanh(β²)/β = 0,567067, P bei artanh(β)/β = 1,123996, T im Unendlichen. Das ist eine geschlossene Lesart der
Leiter, aber sie braucht für M die Tiefe 0,567 statt ½ ln 3 und trifft keine Zahl.

**D Trefferdichte (Kontrolle).** Lässt man Potenzen zu (B/A = ±xⁿ, ±(√x)ⁿ, n = 1 bis 8, x = β² oder ⅓), liegen 18 von 64 Werten im
Fenster. Jede hinreichend kleine Zahl trifft, weil die Null-Lesart selbst im Fenster liegt. Ein Treffer mit einer Potenz hätte kein Gewicht.

**E Rückwärts.** Das Fenster verlangt einen Rückweg wie x hoch 4,0 bis 4,6 (obere und untere Kante, x = β²), das Zählpostulat wie x hoch
5,28 (B/A = +0,0018005). Keine dieser Hochzahlen ist ganz.

## Urteil nach den festen Kriterien
- Erstes Kriterium (Zahl im Fenster): von keinem Kandidaten erfüllt.
- Zweites Kriterium (Tiefe von M): von keinem Kandidaten erfüllt.
- **widerlegt.** Der Rückweg, den der HC des Bestands in einer Runde hat, ist mit beiden Lesarten von β unverträglich, wenn man ihn als
  Rückweg der Wand zu M einsetzt.

## Was das heißt
- Die Wand zu M kann nicht die Runde des Bestands sein, einmal durchlaufen. Die Runde hat einen Rückweg von 30 %, die Daten erlauben 0,9 %.
- Die Kette H311 bis H313 ist damit geschlossen: Der HC erklärt die Zwei (H311), er läuft aber in beide Richtungen (H312), und sein Rückweg
  gibt keine brauchbare dritte Zahl (H313).
- Die Lesart ½ ln 3 verlangt weiter s = 0 an der Wand als eigene Setzung.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| die acht Zahlen, die Tiefen, der Rand „Fluss endet bei T“ für B/A = −x | **hergeleitet** (zwei Werkzeuge) |
| Rückweg : Hinweg = x in der Runde des Bestands | hergeleitet in H312 |
| Rückweg der Runde = Rückweg der Wand zu M, als fester Faktor längs der Tiefe | **gesetzt** (das ist die geprüfte Annahme; sie trägt nicht) |
| Anschluss A = 1, Tiefe ½ ln 3 | **gesetzt** (H275, H288) |
| Trefferdichte 18 von 64, Hochzahlen 4,0 bis 5,3 | Kontrolle, **nachträglich** ohne Gewicht |

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart).

## Folge (wie vorab festgelegt)
Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread. Als Nächstes folgt H314 (Zählpostulat als
kleine Gegenwelle), wie vom Autor bestellt.

## Vergeben
H313, k537, k537b. Nächste freie Nummern: H314, k538 (H314 ist für den Folgetest in diesem Thread vorgesehen).
