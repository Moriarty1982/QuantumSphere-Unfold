# Coleman-Bounce im Kern-Paar (Erkundung, Punkt 76, 07.12.2026)

Marc, Karte „Coleman-Bounce rechnen“ nach Runde v5-r44. Frage: Hat der OP5-Sonden-Lauf im Kern-Paar (e₀, e₈) eine euklidische Bounce-Lösung, und folgt daraus eine Zahl für Λ?
**Als Erkundung geführt, keine H-Nummer:** Bei der Vorbereitung zeigte sich, dass die Antwort aus der Struktur des Laufs vor jeder Rechnung feststeht (linear, hermitesch, ohne Skala). Nach der Regel „nicht blind = offen sagen“ ist das kein blinder Test.

## Exakt (Python und Wolfram)
- **Kein Bounce.** Bei eingefrorenem t ist H(t) = iS/√15 + C/t³ hermitesch. Unter dem euklidischen Fluss u(τ) = e^(−Hτ)u gilt d⟨H⟩/dτ = −2 Var H ≤ 0 (Wolfram allgemein für 2×2, Python für 16×16 an 1000 Zuständen). ⟨H⟩ fällt also monoton; eine Lösung, die zum Startzustand zurückkehrt (Bounce), gibt es nur für Eigenzustände, und die sind stationär. Der Lauf ist linear; ein Coleman-Bounce braucht eine nichtlineare Feldgleichung mit einem falschen Vakuum, und das hat der Sonden-Lauf nicht.
- **Kein falsches Vakuum im Kern.** C ist auf dem Kern null. Die Kompression von H₀ auf (e₀, e₈) ist (1/√15)·σ_y. Auch mit den Sonden ausintegriert (Schur-Komplement bei t = ½, 2, 8 und E = −1,5, −0,5) bleibt die Kern-Wirkung eine hermitesche 2×2-Matrix. Damit ist V auf der Kern-Kugel eine Sinusform mit genau einem Minimum und einem Maximum (Gitter: min V = λ_min, max V = λ_max auf 4–5 Stellen). Es gibt keine zwei Mulden und keine Barriere.
- **Kein Tunnelfaktor.** Im Kern-Paar allein ist der euklidische Anteil von e₈ nach τ gleich sinh(τ/√15)/√cosh(2τ/√15) (Wolfram exakt). Er strebt gegen 1/√2, den Eigenvektor zu −1/√15. Das ist ein Hyperbel-Gesetz, kein e^(−B). Das passt zu H530 (kein WKB-Gesetz).
- **Keine Zahl für Λ.** Die OP5-Zeit hat keine Skala. Ablesbar ist nur das dimensionslose Λ_eff·t² = 3(Ht)². Am de-Sitter-Augenblick (t = ½, H = 2/3, Punkt 48) ist das 1/3. Dieser Augenblick ist aber Datenwahl (Punkt 48, H525), keine Auszeichnung.

## Einordnung
- Exakt: Im OP5-Sonden-Lauf gibt es keinen Coleman-Bounce, weil Lauf und Kern-Wirkung linear und hermitesch sind. Λ bleibt Eingabe (r56); OP5 offen.
- Ein Bounce bräuchte eine nichtlineare Rückwirkung, etwa die Lesart a³ = J/t als dynamisches Feld mit eigener Gleichung. Die steht nicht im Bestand (H516: nur Ablesung).
- Frame (Frame-Werkzeug-Matrix, Zeile `coleman_bounce`): B und Γ/V je 4-Volumen wären invariant; hier gibt es kein B. Rechen-Frame M, kein Transport. Kern-Weg e₈ (Zeile `kern_pfad_e8`) bleibt offen.
- Seed-Liste: gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Dateien
- Python: `k_coleman.py` → `k_coleman_out.txt`.
- Wolfram: `k_coleman_b.wl` → `k_coleman_b_out.txt`.
