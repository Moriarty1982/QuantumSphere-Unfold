# H286 (k503): Folgt das gleiche Gewicht von Schub und Drehung aus der Strömungslehre?

| Datei | Inhalt |
|---|---|
| `Vorab_H286_Stroemungslehre.md` | Vorab-Notiz (Commit e790a0c; überwiegend nicht blind) |
| `k503_test_h286.py`, `k503_out.txt` | Python (numpy, scipy, sympy); Aufruf ohne Argumente, Laufzeit etwa zwei Minuten |
| `k503b_gegenprobe.wl`, `k503b_out.txt` | Wolfram Language, Gegenprobe (symbolische Nullreste, Fixpunkt mit Jacobi-Matrix, NDSolve) |
| `Ergebnis_H286_Stroemungslehre.md` | Ergebnis (trägt teilweise: Wandalgebra = Geschwindigkeitsgradienten, Q = −u², K = 2 ist die einfache Scherströmung; Haftung und Relaxation auf den Rand der Stabilität geben u² = 0 ohne Feinabstimmung, ihre Zutaten stehen nicht im Bestand) |

Der Kurztext für die Artikel steht in `../null_fluss_h276/Kurzfassung_fuer_Artikel.md` (Abschnitt „Ergänzung H286“).
