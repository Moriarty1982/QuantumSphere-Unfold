# H412 Gravitonen mit v > c (Graviton überlichtschnell): Rechenordner

Stand 03.12.2026, **Urteil: **widerlegt** (`Ergebnis_H412.md`). Der Bestand liefert kein überlichtschnelles Graviton; Bestandsgeschwindigkeiten sind durch GW170817 ausgeschlossen, negative Masse entsteht nicht.

| Datei | Inhalt |
|---|---|
| `Vorab_H412.md` | Vorab-Notiz mit Kriterium (maßgeblich) |
| `k640_katalog.md` | Teil B: Fundstellen im Bestand (Geschwindigkeit/Masse des Gravitons, Frame-Abbildungen, negative Masse/Energie), Status, Abschnitt „Nicht gelesen“ |
| `k640_test_h412.py` | Teil A, C(ii) bis C(v) und Tabelle D (Python: numpy, sympy, mpmath, scipy) |
| `k640_out.txt` | Ausgabe des Skripts |
| `k640b_gegenprobe.wl` | Wolfram-Gegenprobe (exakt): A, Abbildungen, w = −1, μ_max |
| `k640b_out.txt` | Print-Ausgaben der Gegenprobe, Rückgabewert und Warnungen getrennt vermerkt |

Aufruf (aus diesem Ordner): `python3 -I k640_test_h412.py > k640_out.txt`. Wolfram: Inhalt von `k640b_gegenprobe.wl` im Kernel auswerten.

Grenzen: Gaszeilen sind klassisch, ebene Wellen, Amplitude je Schale gleich; Spin 2 geht nur über Polarisationszahl und den gemeinsamen kinematischen Faktor ein. Konstanten (h, H₀, Λ, Planck-Masse) sind gemessene Eingaben, nicht Bestand. Kein Qiskit.
