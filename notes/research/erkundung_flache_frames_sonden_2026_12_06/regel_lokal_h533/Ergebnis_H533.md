# Ergebnis H533: Lokale Regel ohne Vorausschau im OP5-Sonden-Lauf

**07.12.2026.** Vorab `Vorab_H533.md` (Commit f1950b38, vor der Rechnung). Skript `k765_regel_lokal_h533.py` → `k765_out.txt`; Nachtrag `k765c_nachtrag.py` → `k765c_out.txt`
(nachträglich); Gegenprobe Wolfram `k765b_gegenprobe.wl` → `k765b_out.txt`.

## Urteil: widerlegt (nach Vorab-Regel)
Die Hauptregel R1 („an jedem Takt die schwerste untere Sonde in den Kern drehen“) hält J in **keinem** der 134 Treffer (Saat 533) bis t = 8 positiv,
weder bei Δ = π/2 noch bei Δ = π/4. K1, K2, K3 alle nicht erfüllt.

| Δ | R1 | Wahlregel H531 (Vorausschau) | Zufallswahl |
|---|---|---|---|
| π/2 | 0,000 (Median t₀ 4,76) | 0,560 | 0,023 |
| π/4 | 0,000 (Median t₀ 1,63) | 0,978 | 0,015 |

Ohne Takt: Median t₀ 2,417, Anteil 0 (wie H531). R1 verlängert bei π/2 (4,76 gegen 2,42), verkürzt aber bei π/4 (1,63): Das ständige Drehen nach Gewicht
zerstört den Lauf, sobald die Takte dicht liegen. Fenster bis 16: R1 ebenfalls 0 %.

## Nebenregeln (vorab genannt, nicht im Urteil)
| Regel | Δ = π/2 | Δ = π/4 |
|---|---|---|
| R1b (nur takten, wenn w_k > w₀) | 0,000 (gleich R1: die schwerste untere Sonde war an jedem Takt schwerer als e₀) | 0,000 |
| R2 größter Sprung von J (alle 16 Optionen) | **0,373** | 0,000 (wählt dieselben Takte wie R1) |
| R3 größte Steigung dJ/dt (alle 16 Optionen) | 0,172 | 0,000 |
| R4 zufällige untere Sonde | 0,062 | 0,014 |

T-Lesart (72 Treffer, Δ = π/4): R1 gespiegelt (obere Sonde) 0 %, ungespiegelt 0 %.

## Nachtrag (nachträglich, k765c, nicht im Urteil)
Was wählt die Wahlregel mit Vorausschau? Bei Δ = π/2 (418 Takte) ist die gewählte Option in 56 % der Takte die mit dem größten Sprung von J, aber nur in 32 %
die R1-Wahl; nach der Steigung dJ/dt liegt sie meist auf Rang 2. Bei Δ = π/4 (1194 Takte) hat die gewählte Option in 44 % der Takte einen negativen Sprung
(J fällt beim Takt) und nur in 25 % den größten Sprung. „Kein Takt“ wählt sie nie. Die Vorausschau nimmt also oft einen Verlust im Augenblick in Kauf, der
sich erst bis zum nächsten Takt auszahlt.

## Lesart
- Exakt (vor der Rechnung): ein Takt W_k ändert J sofort um ±(w_k − w₀)/4 (Kontrolle: Fehler 3·10⁻¹⁵). Lokale Größen im Augenblick des Takts (Gewichte, Sprung,
  Steigung) sehen die Phase der schnellen Schwingung nicht, deren Minima die Nullstellen von J bestimmen (Punkt 50). Das erklärt, warum Gewicht allein nicht reicht.
- Was eine lokale Regel tragen kann, zeigt der parallele Test H532 (Punkt 72, PR #870, anderer Thread, hier nicht nachgerechnet): Wird nicht nach festem Takt,
  sondern **an jeder Nullstelle von J** gedreht, bleiben dort alle Läufe positiv, aber nur mit beiden Hälften wählbar. Der Auslöser „J = 0“ trägt dann die
  Information, die bei festem Takt die Vorausschau liefert. H533 schließt nur die Regeln mit festem Takt aus.
- Gesetzt bleiben: Takt Δ, Wahl der Erzeuger W_k, die Regel. OP5 offen, J beschränkt, Expansion bis t → ∞ ausgeschlossen, kein Wert für Λ.

## Frame und Versatz
Rechen-Frame M (Sonden-Lauf), kein Transport; die Anteile sind im selben Lauf invariant, eine Übersetzung R → M (cosh η) oder unter Z1 (γ_L) skaliert Takte und
Fensterrand gemeinsam. Kern-Weg nur über W₈ in R2/R3 als Option (Zeile `kern_pfad_e8`, Status offen). M ↔ T: T-Lesart als Nebenbefund (0 %); D_MT und R im
Sonden-Lauf nicht definiert. Kein Datenvergleich.

## Kontrollen
Propagator gegen direkte Integration (30 Treffer): max |Δt₀| 6,9·10⁻⁷. Sprungformel: 2,7·10⁻¹⁵. Wolfram (NDSolve, Treffer 0): Takte W12, W9 wie Python,
t₀ 4,80404 gegen 4,80340 (Gitter 0,002).

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Zahl **gleich**.
