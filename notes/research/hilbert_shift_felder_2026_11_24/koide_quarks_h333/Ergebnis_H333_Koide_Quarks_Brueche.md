# Ergebnis H333 (k560): Die Vermutung K_Down = ¾, K_Up = 8/9 steht heute in Spannung zu den genauesten Massen (p = 1,7 %); widerlegt ist sie nicht

**Datum:** 2026-12-01. **Festschreibung und Vorab:** `Vorab_H333_Koide_Quarks_Brueche.md` (Commit f36e71aa, vor der Rechnung).
**Urteil nach der festen Regel: Spannung** (z_Down = −2,40, z_Up = −1,53, χ² = 8,1, p = 0,017). **Nachträglich motiviert, im Ergebnis nicht
blind:** Ich hatte vor der Notiz überschlagen, dass beide Werte knapp unter der Vermutung liegen. Blind waren die Fehlerrechnung, die
Gegenrechnungen, die Skalenabhängigkeit und die zwei Folgezahlen. OP3 bleibt offen, das Register bleibt unverändert.

## Werkzeuge und Prüfungen
- `k560_test_h333.py` → `k560_out.txt` (Python, numpy, scipy; 200 000 Ziehungen). Keine Warnungen.
- `k560b_gegenprobe.wl` → `k560b_out.txt` (Wolfram: Zentralwerte exakt aus Brüchen, Fehler linear über Ableitungen statt Ziehungen, die
  Folgezahlen mit FindRoot). Ein Lauf. K_Down = 0,748893 ± 0,000464 (z = −2,38), K_Up = 0,887419 ± 0,000954 (z = −1,54), χ² = 8,06,
  p = 0,018: stimmt mit Python überein.
- Quellen, gelesen am 01.12.2026: FLAG Review 2024 (arXiv:2411.04268v3), PDG 2025 (Summary Table Quarks), Huang und Zhou 2020
  (arXiv:2009.04851, Tabelle 2). Qiskit und HDL-Vergleich nicht einschlägig.
- **Grenzen:** m_b/m_c = 4,578(8) ist ein Einzelwert, kein FLAG-Mittel, und seine Zuordnung in der aus dem PDF gezogenen Tabelle war nicht
  eindeutig lesbar. Die Umrechnung von m_c und m_t auf M_Z ist aus Huang und Zhou übernommen und auf den neuen Wert von m_c(m_c)
  nachgeführt, nicht selbst gerechnet. Fehler unkorreliert gezogen. „MS-bar bei M_Z“ ist für m_c nicht eindeutig (siehe Gegenrechnungen).

## Ergebnis

| Größe | gemessen (maßgebliche Rechnung) | Vermutung | Abstand |
|---|---|---|---|
| K_Down | 0,74889 ± 0,00046 | 0,75000 | −2,40 σ |
| K_Up bei M_Z | 0,88743 ± 0,00096 | 0,88889 | −1,53 σ |
| beide zusammen | χ² = 8,10 bei zwei Freiheitsgraden | | p = 0,017 |

Eingaben dazu: m_s/m_d = 19,94 ± 0,33, m_b/m_s = 53,87 ± 0,20, m_c/m_u = 506 ± 18, m_t(M_Z)/m_c(M_Z) = 270,7 ± 5,2. Bei K_Down kommt der
Fehler vor allem aus m_u/m_d (0,00031) und m_c/m_s (0,00024), bei K_Up fast ganz aus m_t/m_c (0,00095), also aus α_s und der Umrechnung
von m_c auf M_Z.

**Gegenüber H332 ist K_Down genauer geworden und hat sich kaum bewegt** (0,74779 ± 0,00111 mit den Daten aus k401, jetzt 0,74889 ± 0,00046).
Der Wert liegt näher an ¾, der Fehler ist aber stärker geschrumpft, sodass der Abstand von 2,0 auf 2,4 Standardabweichungen gewachsen ist.

## Gegenrechnungen (ändern das Urteil nicht)

| Rechnung | K_Down | z | K_Up | z | p | Einstufung |
|---|---|---|---|---|---|---|
| FLAG N_f = 2+1 | 0,74969 ± 0,00130 | −0,24 | 0,88739 ± 0,00095 | −1,57 | 0,28 | verträglich |
| PDG-2025-Verhältnisse | 0,74893 ± 0,00044 | −2,41 | 0,88745 ± 0,00095 | −1,52 | 0,017 | Spannung |
| m_b/m_c = 4,586(12) (HPQCD 21) | 0,74905 ± 0,00050 | −1,91 | 0,88742 ± 0,00095 | −1,54 | 0,050 | Spannung (Grenze) |
| m_t/m_c bei μ = M_t | 0,74889 ± 0,00046 | −2,40 | 0,88766 ± 0,00095 | −1,29 | 0,025 | Spannung |
| m_c(M_Z) aus der Theorie mit 5 Flavours | 0,74889 ± 0,00046 | −2,40 | 0,88679 ± 0,00096 | −2,19 | 0,005 | Spannung |
| m_b/m_s mit Anpassung an das volle Standardmodell | 0,74912 ± 0,00046 | −1,90 | 0,88742 ± 0,00095 | −1,54 | 0,051 | verträglich (Grenze) |

Das Bild ist stabil: Beide Werte liegen in jeder Rechnung **unter** der Vermutung. Die N_f = 2+1-Werte sind nur wegen ihrer größeren Fehler
verträglich. Wie man „bei M_Z“ für m_c und m_b genau liest, verschiebt p zwischen 0,005 und 0,051.

## Skalenabhängigkeit (blind)
Mit dem Laufen aus Huang und Zhou, auf die maßgeblichen Zentralwerte angewandt:

| Skala | K_Up | z | K_Down | z |
|---|---|---|---|---|
| M_Z | 0,88744 | −1,5 | 0,74889 | −2,4 |
| M_h | 0,88753 | −1,4 | 0,74859 | −3,1 |
| M_t | 0,88768 | −1,3 | 0,74833 | −3,6 |
| 10⁵ GeV | 0,88977 | +0,9 | 0,74445 | −12 |
| 10⁸ GeV | 0,89116 | +2,4 | 0,74181 | −18 |
| 10¹² GeV | 0,89242 | +3,7 | 0,73932 | −23 |

**Es gibt keine gemeinsame Skala, bei der beide Gleichungen besser stimmen als bei M_Z.** Nach oben wird Up besser (8/9 wird zwischen M_t
und 10⁵ GeV gekreuzt) und Down schnell schlechter. Unterhalb von M_Z ändert sich K_Down nicht mehr (dort ist es unter dem Laufen fest), und
m_t ist dort keine laufende Masse. Die Vermutung ist also eine Aussage genau bei der elektroschwachen Skala; an einer hohen Skala gilt sie
nicht.

## Die zwei Folgezahlen (das, woran sich die Vermutung später entscheidet)
- **(a) K_Down = ¾ verlangt m_u/m_d = 0,555 ± 0,029** (aus m_s/m_ud, m_c/m_s und m_b/m_c wie gemessen). Gemessen: 0,465(24)
  (FLAG N_f = 2+1+1), 0,485(19) (FLAG N_f = 2+1), 0,462(20) (PDG). Gleichbedeutend: m_s/m_d = 21,16 statt 19,94 ± 0,33.
- **(b) K_Up = 8/9 verlangt m_t(M_Z)/m_c(M_Z) = 278,7 ± 0,5.** Gemessen 270,7 ± 5,2. Mit m_c(M_Z) = 0,6219 GeV hieße das m_t(M_Z) = 173,3 GeV
  statt 168,3 ± 0,8; mit m_t(M_Z) = 168,26 GeV hieße es m_c(M_Z) = 0,604 GeV statt 0,622 ± 0,012.

Die schärfere der beiden ist (a): m_u/m_d ist eine reine Gittergröße ohne Skalenfrage, und die Vermutung liegt dort heute 2,4
Standardabweichungen neben dem Messwert. Bei (b) hängt alles an α_s und an der Umrechnung von m_c.

## Urteil nach der festen Regel
- |z_Down| = 2,40 liegt zwischen 2 und 3; p = 0,017 liegt zwischen 0,27 % und 5 %. **Spannung.**
- Nicht widerlegt: kein |z| über 3, p über 0,27 %.
- Nicht „heute verträglich“: Diese Stufe verlangte |z| ≤ 2 in beiden Sektoren und p ≥ 5 %.

## Lesart
- **Die Vermutung hat ihre erste Prüfung nicht bestanden, aber auch nicht verloren.** Mit genaueren Eingaben ist der Abstand bei Down
  gewachsen, nicht geschrumpft. Das ist die Richtung, in die sich ein Zufallstreffer entwickelt; ein Beweis dafür ist es bei 2,4
  Standardabweichungen nicht.
- **Was gegen sie spricht, über die Zahlen hinaus:** kein Mechanismus im Bestand; nachträglich gesehen (H329, H332); die Zufallsquote aus
  H332 (3 % für diese Größe, 8 % für die ganze Suche); und sie gilt nur bei einer Skala, für die der Bestand keinen Grund nennt.
- **Was für sie spricht:** eine einfache Folge ⅔, ¾, 8/9; K_Down ist unter dem Laufen unterhalb von M_Z fest und liegt auf 0,15 % bei ¾.
- **Hergeleitet ist nichts.** „Spannung“ heißt hier: Die gesetzten Zahlen passen heute schlechter zu den Daten, als es bei einer richtigen
  Beziehung in 98 % der Fälle zu erwarten wäre.

## Hergeleitet, gesetzt, gemessen, nachträglich

| Größe | Status |
|---|---|
| K_Down = ¾, K_Up = 8/9, Skala M_Z | **gesetzt** (festgeschrieben 01.12.2026) und **nachträglich motiviert** |
| Massenverhältnisse (FLAG 2024, PDG 2025), Umrechnung auf M_Z (Huang und Zhou) | **gemessene Eingaben** bzw. Rechnung Dritter |
| K_Down = 0,74889 ± 0,00046, K_Up = 0,88743 ± 0,00096; z = −2,40 und −1,53; p = 0,017 | aus den Eingaben gerechnet |
| Keine gemeinsame Skala besser als M_Z | gerechnet (blind) |
| Folgezahlen m_u/m_d = 0,555 ± 0,029 und m_t/m_c = 278,7 ± 0,5 | folgen aus der Vermutung |
| Mechanismus | **keiner** |

## Festschreibung für später (unverändert gegenüber der Vorab-Notiz)
Die Vermutung wird neu entschieden, sobald die Unsicherheit von K_Down (heute 0,00046) oder K_Up (heute 0,00096) halbiert ist, spätestens
zum 31.12.2030, mit derselben Regel (verträglich: beide |z| ≤ 2 und p ≥ 5 %; Spannung; widerlegt: ein |z| > 3 oder p < 0,27 %). Die Zahlen
¾ und 8/9 und die Skala M_Z werden nicht nachjustiert. Maßgeblich ist bei Down, was die Gitter-QCD für m_u/m_d findet: Die Vermutung
verlangt 0,555 ± 0,029. Register v5.8.0 unverändert; ob die Vermutung in das Register der nächsten Version kommt, entscheidet der Autor.

## Weggabel für den Autor
1. **So stehen lassen (Empfehlung):** Die Vermutung ist datiert festgeschrieben, steht in Spannung und wartet auf genauere Werte von
   m_u/m_d. Nicht ins Register aufnehmen, solange es keinen Mechanismus gibt.
2. **Ins Register der nächsten Version aufnehmen,** als gesetzte, nachträglich motivierte Zeile mit dem heutigen Status „Spannung“.
3. **Zurückziehen.** Das ginge nur in einer neuen Version mit Begründung; nach der Regel ist das bei „Spannung“ nicht nötig.

## Nummern
H333, k560, k560b. Nächste freie Nummern: H334, k561 (vor Vergabe gegen `main` und offene Zweige prüfen).
