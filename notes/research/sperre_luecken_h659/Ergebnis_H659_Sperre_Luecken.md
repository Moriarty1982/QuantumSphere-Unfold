---
test: H659
blind: partial
not_blind: [Sätze 5 und 6 als Handrechnung vor jedem Werkzeug, Daten des Kriteriums a aus k929 bekannt, Erwartung zu c]
---
# Ergebnis H659: J erreicht null nicht nur auf der bekannten Ausnahmefamilie; es gibt eine zweite, tangentiale

**25.12.2026.** Vorab `Vorab_H659_Sperre_Luecken.md` (Commit 1b93d67, vor Rechnung und Gegenlesen). Beweis
`Beweis_H659.md` (Commit a9262ed, danach Abschnitt „Nach dem Gegenlesen“). Rechnung `k934_sperre_luecken.py` →
`k934_out.txt` (`k934_daten.json`); Wolfram `k934b_gegenprobe.wl` → `k934b_out.txt`; Bild `k934_bild.png`.
Werkzeuge: Python (DOP853 in C, scipy Radau), Wolfram; Qiskit nicht nötig. Modelle: Hypothese, Sätze 5 und 6, Urteil
Claude Fable 5.2; Gegenleser zwei Opus-Instanzen (Satz 6′ und Satz 7 stammen von ihnen); Rechnung Sonnet.
**Kein Mensch hat die Beweise geprüft.**

## Urteil: widerlegt nach Wortlaut der Vorab-Regel (a nicht erfüllt; b erfüllt; c über den Zweig „Gegenbeispiel“ erfüllt)
Die Regel sagt „widerlegt“, sobald a nicht erfüllt ist. In der Sache ist nichts an den Sätzen widerlegt: a scheitert an
der Numerik für s = +1, die ich wieder nicht richtig vorgeschrieben habe. Der eigentliche Befund steht in c.

- **a nicht erfüllt (Ausnahme für s = +1 numerisch).** Sechs Fälle (n3 und n16, je drei), Taylor-Start, ε = 10⁻⁴ und
  10⁻⁵:

  | Fall | a1 Vorzeichen | a2 (Schwelle 10⁻⁵) | a3 (10⁻⁶) | a4 (10⁻²) | 0,05 beidseitig |
  |---|---|---|---|---|---|
  | n3/1 | ja | 3,8·10⁻² | 2,6·10⁻⁴ | nicht erreicht | nein |
  | n3/2 | verletzt | 0,51 | 1,8·10⁸ | 0,30 | ja |
  | n3/3 | ja | 3,7·10⁻² | 2,8·10⁻⁶ | 1,2·10⁻⁸ | nein |
  | n16/1 | ja | 8,1·10⁻² | 8,5·10⁻⁵ | 2,0·10⁻¹¹ | nein |
  | n16/2 | verletzt | 3,5 | 2,7·10⁹ | 3,4·10⁻¹¹ | ja |
  | n16/3 | ja | 9,8·10⁻³ | 3,0·10⁻⁶ | 8,7·10⁻⁷ | ja |

  Der Selbsttest bestätigt die Formeln für Y′(0). Nachträglich, ohne Wertung: die zwei a1-Verletzungen sind Artefakte
  des Ersatzverfahrens Radau (Tr u†Cu weicht dort bis zum 5·10⁵-Fachen von t x³ s ab, t x³ s hat das richtige Vorzeichen);
  a2 scheitert, weil |Y′(0)| bis 1,4·10³ groß ist und ε = 10⁻⁴, 10⁻⁵ dafür zu grob sind (mit ε bis 10⁻⁸ konvergiert J an
  den erreichten Punkten, letzter Schritt ≤ 8·10⁻⁶). Für s = +1 schwingt die Lösung schon bei |x| ~ 0,005 schnell
  (Bild, unteres Feld). **Lücke 1 ist damit nicht geschlossen:** die Ausnahme für s = +1 ist bewiesen (Satz 4), in
  kleinen Proben der Gegenleser bestätigt, aber nicht nach einer Vorab-Regel im Repo belegt.
- **b erfüllt.** Beide Gegenleser: kein Fehler in Satz 5 und Satz 6. Satz 6: erreicht eine Lösung J = 0 transversal
  (J ≥ c(T* − t)) und bleibt H beschränkt, so ist sie nahe T* genau ein Mitglied der Familie aus Satz 4.
- **c erfüllt über den Zweig „Gegenbeispiel“.** Beide Gegenleser haben unabhängig voneinander dieselbe zweite Familie
  gefunden und je bewiesen (Satz 7 in `Beweis_H659.md`): bei j_T = 0 und D_T = Tr u_T†[C, [A_T, C]]u_T > 0 gibt es
  Lösungen mit J = a(T − t)^α, α = 4/(q + 2) = 12/7, 4/3, 12/11 für s = −1, 0, +1, mit derselben Formel für a. Dort
  berührt J die Null tangential. **Nicht jede Lösung, die J = 0 erreicht, gehört zur Familie aus Satz 4.** Die Frage aus
  Lücke 2 ist damit verneint, nicht geschlossen. Einschränkung: die Beweise der Gegenleser stehen nur als Skizze im Repo,
  ihre Skripte gar nicht; gegenseitig bestätigt sind sie nur durch die Übereinstimmung zweier unabhängiger Herleitungen.
- **d (ohne Wertung).** Integralformeln aus Satz 6 an glatten Stellen auf 10⁻¹⁵ oder besser (q = 1/3, 1; n16 meist
  x < 0), n3/3 ≤ 2,7·10⁻⁶; an schnell schwingenden Stellen konvergiert die Quadratur nicht (nachträglich ein Fall mit
  2048 Stücken: 4,6·10⁻¹⁴).
- **Wolfram:** 6 von 6 Wertepaaren gleich (größte Abweichung 3,3·10⁻⁷), nur Lesart n3 (Abweichung: kein n16-Fall; der
  zweite Fall wurde nach dem Lauf gewählt).

## Stand der Sperre nach H654 und H659 (zwei Gegenleser, kein Mensch)
1. Solange der Impuls P des Kompensators nicht verschwindet, bleibt J über einer ausdrücklichen Schranke (Satz 2).
2. J kann null erreichen: transversal auf der Familie aus Satz 4 (J ~ |j_T|(T − t)), tangential auf der Familie aus
   Satz 7 (J ~ a(T − t)^α). In beiden verschwindet P zugleich linear in T − t, und H bleibt beschränkt.
3. Transversale Nullstellen sind genau die Familie aus Satz 4 (Satz 6; „H beschränkt“ ist nach Satz 6′ entbehrlich,
   Satz 6′ ist nur von einem Gegenleser).
4. Offen: Enden mit j_T = 0 und D_T ≤ 0, Enden ohne Potenzverhalten, unbeschränktes H, das Maß der Ausnahmemengen.
   Vermutung (kein Beweis): für fast alle Starts gilt die Sperre.

## Mängel der Vorab-Notiz und Abweichungen
- **a:** ε = 10⁻⁴ und 10⁻⁵ ohne vorherige Messung von |Y′(0)| festgelegt; Radau als Ersatz erlaubt, ohne die
  Zwangsbedingung J = t x³ s zu prüfen; Ausgabepunkte bis |x| = 0,1 für eine Lösung, die ab 0,005 schnell schwingt. Die
  Urteilsregel macht aus einem numerischen Fehlschlag „widerlegt“.
- **c:** verlangt Bestätigung „durch beide Gegenleser“ nur für den Beweis-Zweig; für das Gegenbeispiel steht „belegt“.
  Ich werte zwei unabhängige Herleitungen mit Zahlenprobe als belegt und nenne die Einschränkung oben.
- Abweichungen des Rechners: Zeitgrenzen für Radau (300 s) und d (100 s) selbst gesetzt; a3 mit 15 Punkten je Seite
  und auf weniger Punkten, wo nicht erreicht; a4 mit ε = 10⁻⁵ gewertet; Bild mit ε = 10⁻⁷; Rechenbudget überschritten.

## Hergeleitet, gesetzt, nachträglich, offen
- **Hergeleitet (bewiesen, zweifach gegengelesen):** Sätze 5 und 6.
- **Von den Gegenlesern (unabhängig doppelt hergeleitet, nicht von dritter Seite gelesen):** Satz 7. **Nur ein
  Gegenleser:** Satz 6′.
- **Nachträglich:** Erklärungen zu a (Radau-Artefakt, ε bis 10⁻⁸), Skalierung min J ~ δ^{2/q} bei gestörten Ausnahmen.
- **Gesetzt wie zuvor:** M → M + γH, γ, λ_H, μ, Λ, s, isotrope Reduktion, a³ = J/t.
- **Offen:** siehe Punkt 4 oben; sauberer numerischer Beleg für s = +1; Satz 7 ausgeschrieben und gegengelesen; kleine
  μ; Tiefe der Täler. Keine Expansion, kein Wert für Λ. **OP5 bleibt offen.**

## Seed-Liste
Unverändert.
