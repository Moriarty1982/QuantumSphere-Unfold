# Ergebnis H515: Die Richtung der Kern-Kern-Kopplung entscheidet, welche Kern-Sonde profitiert, aber nur zusammen mit den verschiedenen Mustern der Kern-Zeilen

**06.12.2026. Vorab-Notiz `Vorab_H515.md` (Commit e92094a). Skript `k746_kern_kopplung_h515.py`, Ausgabe `k746_out.txt`; Gegenprobe `k746b_gegenprobe.wl`,
Ausgabe `k746b_out.txt`. Status: K1 erfüllt, K2 nicht erfüllt, K3 nicht erfüllt ⇒ widerlegt (nach Vorab-Regel, 1 von 3).**

## Kontrollen
- λ = 1 ist das Original (S[e₀, e₈] = −1, (S/√15)² = −1); λ = 0 und λ = 1 geben die bekannten Werte (Punkt 45: 2,08 / 2,12; H514: 1,91 / 2,40).
- Gleiche Muster: D(−1) + D(+1) = 9·10⁻¹⁶ bzw. 4·10⁻¹⁶, D(0) = 0 (wie vorab analytisch festgestellt; nicht blind). Wolfram exakt: P S(λ) P = S(−λ) bei gleichen Mustern, P diag(τ) P = diag(τ).
- Gegenprobe eines Treffers (λ = −1, e₀, Ziehung 108) in Wolfram: t₀ = 3,64178 wie in Python (3,641779), Gram-Rest 10⁻⁹.

## Ergebnis (Saat 514, Klasse B, 19600 Ziehungen, D = Median t₀(e₈) − Median t₀(e₀))
| λ (S[e₀,e₈] = −λ) | e₀: Treffer, Median t₀ | e₈: Treffer, Median t₀ | D |
|---|---|---|---|
| −1 | 52, 3,813 | 165, 2,014 | −1,799 |
| −½ | 53, 3,831 | 153, 2,056 | −1,775 |
| 0 | 57, 2,078 | 142, 2,120 | +0,042 |
| ½ | 62, 1,960 | 134, 2,223 | +0,263 |
| 1 (Original) | 66, 1,907 | 122, 2,404 | +0,497 |
| 3/2 | 70, 1,879 | 112, 8,000 | +6,121 |
| 2 | 75, 1,866 | 99, 6,720 | +4,855 |

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 Richtung tauscht die Rollen | D(−1) = −1,80 (e₀ 3,81 mit 52, e₈ 2,01 mit 165 Treffern) | D(−1) < 0, je ≥ 30 | erfüllt |
| K2 Stärke ordnet | monoton bis λ = 3/2, dann Abfall 1,27 | ≤ 1 Verletzung ≤ 0,05 | nicht erfüllt |
| K3 Kopplung allein trennt | beide τ-Muster D(+1) = −0,095; beide gleichförmig D(+1) = −0,148 | \|D\| ≥ 0,2 und D(+1) > 0 | nicht erfüllt |

Alle Varianten außer λ = 1 sind keine Vierteldrehung (keine Kopplung aus linken Kanten).

## Warum es so ausgeht
- Dreht man nur die Richtung des einen Eintrags e₀–e₈, tauschen die Kern-Sonden ihre Rollen, und zwar deutlich: e₀ läuft dann bis 3,81. Das ist exakt der Lauf mit
  getauschten Mustern aus H514 (K3, T_S), denn P S(−1) P = T_S (Wolfram exakt, P = Tausch e₀ ↔ e₈). **Nachträglich:** Der Muster-Tausch in H514 war also gleichwertig
  mit dem Drehen der Richtung dieser Kopplung; er hat Muster und Richtung nicht getrennt.
- Mit gleichen Mustern beider Kern-Zeilen trennt die Richtung allein die beiden Kern-Sonden kaum (0,1 bis 0,15) und mit umgekehrtem Vorzeichen. Der Vorteil von e₈ im Original
  entsteht erst aus dem Zusammenspiel: e₈ koppelt im τ-Muster, e₀ gleichförmig, und die Richtung des Eintrags e₀–e₈ legt fest, welche der beiden davon profitiert.
- Bei λ = 3/2 liegt der Median für e₈ an der Grenze des Rechenfensters (t = 8): mehr als die Hälfte der Treffer hat bis t = 8 keine Nullstelle. Der Abfall bei λ = 2 ist daher
  teils eine Folge des Fensters; nach dem Wortlaut der Vorab-Regel bleibt K2 nicht erfüllt.

## Lesart
- Hergeleitet (im Rahmen der gesetzten Zuordnung, Skala und Klasse B): Im Original entscheidet das Vorzeichen des einen Eintrags T[e₀, e₈] darüber, welche Kern-Sonde den
  OP5-Lauf verlängert; mit dem anderen Vorzeichen wäre e₀ die günstige Kern-Sonde (3,81). Dieses Vorzeichen ist durch die linken Kanten festgelegt (Punkt 33), nicht frei.
- Nicht getragen: dass die Kern-Kern-Kopplung den Vorteil allein trägt (K3) und dass ihre Stärke ihn geordnet steigert (K2).
- Nachträglich und offen: Mit verstärkter Kopplung (λ = 3/2) bleibt J für e₈ in der Mehrzahl der Treffer bis t = 8 positiv; das ist keine Kopplung aus linken Kanten mehr.
  J bleibt beschränkt (Normerhaltung), Expansion bis t → ∞ bleibt ausgeschlossen.
- Register v5.11.0 unverändert. **Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** OP5 offen, Λ bleibt Eingabe.

## Grenzen
Zufallsziehungen (Saat 514), Mediane nur über die Treffer; Fenster bis t = 8 (zensiert); Wolfram prüft die Symmetrien exakt und einen Treffer numerisch, nicht die Tabelle.
Wolfram-Ausgabe von Hand übertragen; erster Wolfram-Lauf scheiterte am geschützten Symbol C (im Skript auf cC umgestellt). Qiskit nicht verwendet (keine Schaltung).
