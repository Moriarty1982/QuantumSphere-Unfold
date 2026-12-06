# H506 (k737): Gibt die Feldgleichung die Kopplung der Kopien als Produkt zweier Generationsfelder her (Lesart C1)?

Vorab: `Vorab_H506.md` (festgeschrieben, unverändert). Skript `k737_c1_feldgleichung_h506.py` (Python, numpy, sympy), Ausgabe `k737_out.txt`, Fehler `k737_err.txt` (leer). Gegenprobe `k737b_gegenprobe.wl` (Wolfram, exakt), Ausgabe `k737b_out.txt` (von Hand übertragen). Fundstellen `k737_fundstellen.md`. Fehlläufe: keine; der erste Lauf (ohne den später ergänzten Abschnitt K1-Zusatz) wurde durch den vollständigen Lauf überschrieben, die übrigen Zahlen sind gleich.

Messwerte (Kurz): siehe Rückmeldung der Rechnung; Ergebnisse stehen vollständig in `k737_out.txt`.
- (N): Kompression von L(V), R(V) exakt null (sympy, δ symbolisch): das Dreierprodukt n_a·(n_c × n_b) der Lage (N) verschwindet.
- (G+), (G−): Kompression exakt antisymmetrisch; u-linearer Teil = S-Linie (allg. J: 0,5556) + Zirkulante Ũ mit u-linearem Koeffizienten (0,4444); T, C ≤ 1e-31; Rest ≤ 1e-30.
- K2: G, L(e8), R(e8) komprimieren auf null (alle Lagen); S(π/6), S(π/3): Vielfaches der Einheit (Zirkulante).
- K3: L(U_c)L(U_c′) enthalten S und Zirkulanten (Ũ, 1), T, C ≤ 1e-31.

Urteil: widerlegt (Feldgleichung erster Ordnung koppelt die Generationsfelder in (N) nicht; kein Operator erzeugt T oder C; siehe `Ergebnis_H506.md`) (Opus).
