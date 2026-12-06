# Liste möglicher Kopplungen (Punkt 21, Erkundung, 06.12.2026)

Marc 18:46: „stelle erstmal eine Liste mit möglichen Kopplungen zusammen, dann kann man versuchen Werte einzusetzen und die Matrix zu reduzieren,
ist zwar Fitting, aber so könnte man schneller an den Mechanismus kommen“. Diese Liste ist ein **Katalog**; noch nichts ist angepasst.
Alles, was später eingesetzt wird, gilt als **angepasst (Fitting)**, nicht als hergeleitet. Zählungen: `k_kopplungen.py`, Ausgabe `k_kopplungen_out.txt`.

Rahmen (OP5-Drei-Moden-Lauf, Punkt 20): i u̇ = [M + (ρ_vac/t + 1/(κ t³)) C] u, a³ = tr(u†Cu)/t. Kopplungen gehen in M (Hermitesch) ein, die Zeitmatrix in C.

## A. Geometrisch (lageabhängig, aus dem flachen Bild)
| Familie | freie Stärken | Bemerkung |
|---|---|---|
| A0 alle Paare der 16 Sonden, symmetrisch | 136 (120 Kopplungen + 16 Diagonale) | ohne jede Symmetrie |
| A1 Z4-invariant (nur Drehung 90°, händig) | 36 (32 + 4) | davon 4 Bahnpartner-Klassen (hart) |
| A2 D4-invariant (Drehung 90°, Spiegel an E-Achse, enthält J_B) | 22 (20 + 2) | 2 Bahnpartner-Klassen (hart), 18 übrige; Klassen nach Winkelabstand im Skriptausgabe |
| A3 D8-invariant (auch Drehung 45°, Achse ↔ Lichtlinie, Konvention H297) | 13 (12 + 1) | 1 Bahnpartner-Klasse (hart), 11 übrige |
| A4 nach gekreuzten Grenzen (Punkt 11) | 5 | Klassen 8/32/32/32/16; 0 = Oktant-Paar mit positiver Zeit, 4 = Bahnpartner |
| A5 Aktivierung A ∈ {−1, 0, +1} je Klasse | 3^5 = 243 Muster (A4) | Schleifenbedingung: gerade Zahl −1 (Punkt 15) |
| A6 Schale/Kern | 1 | gleiche Kopplung aller 15 an jede Sonde (erste Schale, Punkt 12) |

## B. Algebraisch (Cayley-Dickson-Bild)
| Familie | Bausteine | Spektrum / Bemerkung |
|---|---|---|
| B1 Vierteldrehungen i·L(e_k), k = 1..15 | 15 | ±1, keine Nullmode; i·L(e₈) = X ⊗ J = Bahnpartner (Punkt 18) |
| B2 Doppeldrehungen L(e_i)L(e_j) | 210 | 126 antisymmetrisch (→ i·M), 84 gemischt (Assessor-Paare; Hermitescher Teil) |
| B3 Nullteiler i·L((e_i ± e_j)/√2) | 84 | je 4 Nullmoden (wie die 0 im OP5-Selektor) |
| B4 7D-Kreuzprodukt i(n ×) | 7 (Richtung n) | ±1 (je 3) + 1 Nullmode, G₂; jede Fano-Gerade = eine Drei-Moden-Kopie (Punkte 19/20) |
| B5 Produkte 8 ⊗ 2: L_𝕆(e_k) ⊗ {1, σ_x, σ_z, J} | 32 | alle symmetrisch oder antisymmetrisch, also Hermitesch machbar |

## C. Selektor (Zeitmatrix)
C = diag(τ)/4, τ ∈ {−1, 0, +1}: 7D 3⁷ = 2187, 16D 3¹⁶; mit Symmetrie aus A und Kern-Paar 0 nur wenige Muster.

## D. Gesetzt im Lauf
κ, ρ_vac, Anfangsdaten u (n × 2, u†u = I), Stärken der gewählten Kopplungen.

## Status
Katalog ohne Anpassung. Register und Seed-Liste unverändert, OP5 offen. Welche Familie zuerst angepasst wird und gegen welches Ziel, entscheidet Marc.
