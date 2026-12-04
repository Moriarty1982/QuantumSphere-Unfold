# H413 · Sind S3 (Re-Baum π/6 mit gemeinsamem Versatz) und S11 („N̂ reell“) am Rand b = 0 eine Setzung? Vorab

04.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „S3 und S11 am Rand b = 0“ (Seed-Kandidat V5 aus `seed_ziel_erkundung/Katalog_Seed_Ziele.md`).
Hypothese, Kriterium und Urteil schreibt das starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **S3:** Bäume π/6 (Re-Sektor, neutrale Leptonen) und π/12 (Im-Sektor, geladene Leptonen) mit gemeinsamem Versatz φ (H173, H221, H273).
- **S11:** N̂ wird reell aus den Brannen-Wurzeln gebaut (H173, Ein-Feld-Form mit gleicher Diagonale).
  - H173: b² = cos δ (cos δ − √3 sin δ)/2, also b² ≥ 0 genau für δ ∈ [0, π/6]. Bei δ = π/6 ist b = 0 und die Mischung tribimaximal.
  - H245: Von π/6 ∓ φ ist nur π/6 − |φ| reell. S11 wählt damit im Re-Sektor den Zweig. Im Im-Sektor wählt die Positivität der Wurzeln (√m ≥ 0, Lesart der gemessenen Koide-Beziehung) den Bereich [0, π/12] und erzwingt φ > 0.
- **H357:** Der Re-Baum π/6 liegt genau auf dem Rand b = 0, π/6 + φ schon außerhalb. Beide Bäume liegen am Rand ihres Gültigkeitsbereichs (H245).
- **H273:** Lässt man die Sektoren frei, laufen ihre Winkel zu den Endpunkten π/12 und π/6 (Vakuumminima). Der gemeinsame Versatz ist dort kein Gleichgewicht, sondern eine Bindung.
- **H378:** S11 und S4 sind verschieden. Den Re-Zweig wählt auch die neue Regel σ_Re = σ_Im (gleiche Orientierung der Flavor-Algebra); sie deckt sich mit „N̂ reell“ auf [0°, 60°], global nur zur Hälfte.

## Vorab-Analyse (nicht blind, auf Papier)
- S11 hat im Bestand vermutlich zwei Rollen:
  - **(R1) Zweig:** Sie wählt π/6 − φ statt π/6 + φ.
  - **(R2) Form:** Sie legt fest, dass N̂ eine reelle symmetrische Matrix mit gleicher Diagonale ist. Daraus folgen TM1, θ₂₃ = 45°, |sin δ_CP| = 1 am Baum und sin²θ₁₃ ≈ 2φ/(3√3).
- **Zu (R1):** Ist der gemeinsame Versatz von S3 als **vorzeichenbehaftete** gemeinsame Drehung definiert (δ_Re − π/6 = δ_Im − π/12), dann folgt R1 aus S3 und der Positivität im Im-Sektor: Die Positivität verlangt δ_Im ≤ π/12, also liegt auch δ_Re unter π/6 und damit im reellen Bereich. Jeder Sektor hat aber eigene Symmetrien der Brannen-Form (δ ↦ −δ, δ ↦ δ + 2π/3, Spiegelung um den Baum). Ein Vorzeichen des Versatzes ist nur dann sektorübergreifend definiert, wenn ein gemeinsamer Repräsentant gewählt ist. Das könnte genau die Regel σ_Re = σ_Im aus H378 sein, also eine neue Setzung.
- **Zu (R2):** Eine reelle Form ist eine CP-artige Bedingung an N̂. Eine allgemeine Form (komplex-symmetrisch bei Majorana, oder hermitesch) mit denselben Eigenwerten und gleicher Diagonale hat mehr Freiheit. Ob die Messgrößen davon abhängen, ist offen. Hängen sie nicht davon ab, ist R2 eine Konvention.
- **Umgekehrte Richtung:** Folgt der Re-Baum π/6 aus S11? π/6 ist der einzige Punkt in [0, π/3), an dem N̂ reell ist und zugleich auf dem Rand liegt. Er ist aber auch das Vakuumminimum aus H273. Ist das Zufall oder dieselbe Bedingung?
- **Erwartung:** eher „trägt teilweise“ (R1 folgt nur mit einer gemeinsamen Repräsentantenwahl, R2 bleibt) oder „widerlegt“. Das ist eine Erwartung, keine Rechnung.

## Hypothese
S11 ist keine eigene Setzung. Am Datenzweig folgt sie aus S3 und den übrigen Einträgen, oder S3 und S11 sind am Rand b = 0 dieselbe Bedingung. Kandidaten:
- **(K1) Zweig aus dem gemeinsamen Versatz:** Der gemeinsame, vorzeichenbehaftete Versatz von S3 zusammen mit der Positivität im Im-Sektor wählt den Re-Zweig π/6 − φ ohne S11. Prüfen, ob der Bestand den Versatz vorzeichenbehaftet und sektorübergreifend definiert, und ob das unter den Symmetrien jedes Sektors wohldefiniert ist.
- **(K2) Reelle Form aus dem Bestand:** Die reelle Form von N̂ folgt aus Einträgen der Liste (S1 Tausch J, S6/S8 Zeit und Wörterbuch, Majorana, ℤ₃ und ungerades ℤ₂ aus k262) oder ist für alle Messgrößen ohne Wirkung (dann Konvention).
- **(K3) Baum und Rand dieselbe Bedingung:** Das Vakuumminimum des Re-Sektors (H273) und der Rand b = 0 fallen aus einem gemeinsamen Grund zusammen (etwa: Stationarität von e_Re ⇔ b = 0), sodass S3 im Re-Sektor und S11 zusammen nur eine Setzung tragen.

## Vorwissen geprüft
- H173 (`mischung_h173/`, k368): Ein-Feld-Form, b²-Formel, TM1 am Baum, θ₁₃ aus dem Versatz (Zahl −14,7σ, später durch H246–H269 ersetzt).
- H245 (`z6_zweig_h245/`, k462): ℤ₆ = ℤ₃ × ℤ₂, Zweigwahl aus Positivität (Im) und N̂ reell (Re), φ > 0 erzwungen, 1 von 128 Regeln.
- H222 (Determinante, q < 0), H221 (gemeinsame Drehung φ), H168 (gemeinsamer Versatz), H236 (Doppelzählung q/φ).
- H273 (`sektor_drift_h273/`, k490): freie Sektoren laufen zu π/12 und π/6, gemeinsamer Versatz kein Gleichgewicht.
- H357 (`ordnung_bit_h357/`): π/6 auf dem Rand b = 0; S11 nachgetragen.
- H378 (`zweig_lage_h378/`, k606): S11 ≠ S4; Regel σ_Re = σ_Im wählt am Baum denselben Zweig, global nur zur Hälfte.
- H246–H269 (θ₁₂-Strang, Register v5.7.0), H325 (Zweig B2, δ_CP-Vorzeichen), H320 (θ ↦ −θ unter J, nur θ = 0 J-fest), H281 (Sektoren als Seiten der Wand).
- Seed-Katalog `seed_ziel_erkundung/Katalog_Seed_Ziele.md`, Varianten V5 und V7.

## Test
- **A (nicht blind, exakt):** b²(δ) und die Bereiche; Symmetrien der Brannen-Form je Sektor (δ ↦ −δ, δ ↦ δ + 2π/3, Spiegelung um den Baum); wie sich ein gemeinsamer Versatz unter diesen Symmetrien transformiert.
- **B (blind, Katalog):**
  - Jede Stelle, an der S11 benutzt wird, mit Rolle (R1 Zweig, R2 Form, andere) und Status.
  - Wie der Bestand den gemeinsamen Versatz definiert: mit Vorzeichen, sektorübergreifend, mit welchem Repräsentanten (H168, H221, H236, H245, H273).
  - Wo der Bestand eine Bedingung an die Phasen von N̂ stellt (CP, Realität, Majorana).
- **C (blind, rechnend):**
  - (K1) Für φ ∈ ±[0,01; 0,06] und alle Kombinationen der Sektor-Symmetrien: Wählen „vorzeichenbehafteter gemeinsamer Versatz + Positivität im Im-Sektor“ ohne S11 den Re-Datenzweig? Anteil der Repräsentantenwahlen, unter denen das gilt; Vergleich mit der Regel σ_Re = σ_Im (H378).
  - (K2) Allgemeine N̂ mit den Brannen-Eigenwerten bei δ = π/6 − φ, gleicher Diagonale (Betrag) und den Symmetrien aus k262, ohne Realität: Dimension der Lösungsfamilie, und ob sin²θ₁₃, sin²θ₁₂, sin²θ₂₃, δ_CP auf der Familie konstant sind. Prüfen, ob S1, S6 oder S8 die Familie auf die reelle Lösung einschränken.
  - (K3) Vakuumenergie e_Re(δ) aus H273 gegen b²(δ): Ist das Minimum von e_Re genau dort, wo b² = 0 ist, und aus welchem Grund (gleicher Faktor, gleiche Symmetrie)? Gegenprobe bei einem anderen Wert von K.
- **D:** Tabelle Kandidat × (Ergebnis | ersetzt R1? | ersetzt R2? | neue Setzung nötig?).

## Kriterium
- **trägt:** S11 fällt ganz weg. R1 und R2 folgen aus den übrigen Einträgen ohne neue Setzung (R2 darf auch als Konvention ohne Wirkung auf Messgrößen herauskommen), oder K3 zeigt, dass S3 im Re-Sektor und S11 dieselbe Bedingung sind. Die Seed-Liste sinkt auf 8 Setzungen.
- **trägt teilweise:** Eine der beiden Rollen folgt (etwa R1 aus dem vorzeichenbehafteten gemeinsamen Versatz), die andere bleibt als Setzung. Oder es braucht eine neue Regel, die nur umbenennt (etwa σ_Re = σ_Im). S11 wird verkleinert oder umbenannt, die Zahl bleibt gleich.
- **widerlegt:** Eine der folgenden Lagen tritt ein:
  - Der Bestand definiert den gemeinsamen Versatz nicht vorzeichenbehaftet und sektorübergreifend, sodass K1 nicht wählt.
  - Die reelle Form ist nicht erzwungen und ändert Messgrößen (K2).
  - Minimum und Rand fallen nur zufällig oder nur bei K = ⅔ zusammen (K3).
  - S11 bleibt dann wie bisher.

## Seed-Liste
Ziel ist S11 (bei „trägt“ fällt sie weg: **7 Zahlen, 2 Bits, 8 Setzungen**). S3 kann dabei nur verkleinert werden. Erwartet: gleich, **7 Zahlen, 2 Bits, 9 Setzungen**.

## Werkzeuge
- Katalog `k641_katalog.md`.
- Python `k641_test_h413.py` → `k641_out.txt`.
- Wolfram-Gegenprobe `k641b_gegenprobe.wl` → `k641b_out.txt` (exakt: b², Symmetrien, Lösungsfamilie von N̂, Minimum von e_Re).
- Kein Qiskit (keine Schaltung, kein Messproblem).
