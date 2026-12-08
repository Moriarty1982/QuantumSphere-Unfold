# Punkt 84 (Erkundung, ohne Vorab-Notiz): Rückwirkung a³ = J/t im OP5-Sonden-Lauf

Marc, Karte „Rückwirkung a³ = J/t rechnen“ (08.12.2026) nach Punkt 82. Skript `k_rueckwirkung.py` → `k_rueckwirkung_out.txt` (Daten `k_rueckwirkung_daten.json`);
Gegenprobe Wolfram `k_rueckwirkung_b.wl` → `k_rueckwirkung_b_out.txt`. Werkzeuge: Python (BDF, steif), Wolfram (NDSolve, ein Treffer); Qiskit nicht nötig.
Vorwissen: H516 (a³ = J/t nur als Ablesung, I3 widerlegt), Punkt 76 (kein Coleman-Bounce; ein Bounce bräuchte eine nichtlineare Rückwirkung, nicht im Bestand), Punkt 75 (Kegel m > 0), H534/H536 (Takte mit Wahlregel).

## Ansatz (gesetzt)
Im Lauf i u′ = [i S/√15 + C/t³] u wird t³ durch die Ablesung a³ = λ J/t ersetzt: i u′ = [i S/√15 + C t/(λ J)] u. Die Gleichung ist nichtlinear (J = Tr u†Cu), bleibt aber hermitesch (Norm erhalten).
- **L1:** λ = t₀⁴/J(t₀), damit a = t am Start (je Lauf, gesetzt).
- **L2:** λ = 1 (Ablesung wörtlich). Dann ist die Kopplung am Start rund 200-mal größer als im Original; der Lauf wird so steif, dass 12 Läufe bis t = 8 nach über 25 min nicht fertig waren. **Nicht ausgewertet.**
Kein Takt, keine Wahlregel. Klasse B, e₈, Saat 536 (105 Treffer).

## Befunde
- **Ohne Rückwirkung:** J erreicht 0 in allen 105 Läufen, Median t₀ 2,43 (wie H536).
- **Mit Rückwirkung L1:** J erreicht 10⁻⁶ in **keinem** der 105 Läufe bis t = 32. Das kleinste J liegt im Median am Start (t = ½); J(32) ist in allen Läufen größer als J(½) (Median 7,8·10⁻³ gegen 2,7·10⁻³). Kleinstes J über alle Läufe 3,1·10⁻⁶ (ein Lauf kommt nahe an 0 und kehrt um).
- Kontrollen: Löser ohne Fehler; Norm bis t = 32 auf 4·10⁻⁵ erhalten (BDF ist nicht normtreu); rtol 10⁻⁹ statt 10⁻⁷ (5 Läufe): J(32) relativ auf 1·10⁻³ gleich, keiner erreicht 0.
- **Wolfram (Treffer 0, bis t = 6):** J(½) = 2,74·10⁻⁴ ist das Minimum, J(1…6) = 1,42/2,02/2,05/1,48/2,42/1,60·10⁻³, Norm √2 auf 10⁻⁸; ohne Rückwirkung Nullstelle bei 2,4853 (wie Python).

## Mechanismus (Lesart, nicht bewiesen)
Der Kopplungsterm vertauscht mit C und ändert J nicht direkt: dJ/dt kommt nur aus S. Er dreht aber die Phasen zwischen den Sonden mit τ = +1 und τ = −1 mit der Rate ≈ t/(2λJ). Wird J klein, dreht er so schnell, dass der Kreuzterm, der J nach unten treibt, sich wegmittelt; J kann 0 dann nicht in endlicher Zeit erreichen (Zeno-artige Sperre). Das ist eine Abschätzung, keine Herleitung.

## Einordnung
- Mit der Rückwirkung hält der Pfeil **von selbst, ohne Takt und ohne Wahlregel** (L1, numerisch, 105 von 105). Das ersetzt die gesetzte Wahlregel durch eine andere Setzung: die Ablesung a³ = J/t wird zur Gleichung, und die Normierung λ (L1) ist gewählt.
- Kein Coleman-Bounce im Sinn von Punkt 76 (kein Tunneln, keine Wirkung e^(−B)); J kehrt vor der Null um oder steigt gleich vom Start an.
- J bleibt beschränkt (Norm), Expansion bis t → ∞ nicht gezeigt, kein Wert für Λ. Offen: L2 (wörtlich), andere λ, andere Saaten, ob J nach t = 32 klein bleibt.
- Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen.
