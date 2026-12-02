# H373 · Kern mit k(k+2) gegen die Zählregel S2. Ergebnis

02.12.2026. Vorab-Notiz: `Vorab_H373.md` (vor der Rechnung committet, 8738f49). Hauptrechnung Wolfram (`k601_zaehlregel.wl` →
`k601_out.txt`), Gegenprobe Python (`k601b_gegenprobe.py` → `k601b_out.txt`).

**Urteil: widerlegt.** Kein einzelner Wert der Kernkonstanten c gibt für Zählung und Wand zu M zugleich ein β im Korridor. Die Zählregel S2
zählt den Kern schon mit k(k+2): Die Casimir-Fläche ist c = 0, die glatte Fläche c = 1. Die bekannte Nähe β_sym ≈ ½ ln 3 (D ≈ 10⁻⁴) braucht
zwei verschiedene Zählungen des Kerns: c = 0 für β, c = 1 für die Tiefe ½ ln 3, gelesen mit der Null-Wand (c = 0). Mit einer einzigen Wand
zu M (H372) geht das nicht.

## Befunde

| Teil | Befund |
|---|---|
| A | Familie a_k(c) = √((k(k+2) + c)/(3 + c)), a₁ = 1. c = 0: γ = 1,864700, β_B = 0,549406 (Zählpostulat). c = 1: γ = 2 exakt, β_B = 1/√3 = 0,577350. Die Zählregel des Bestands ist also c = 0, das heißt der Kern zählt k(k+2). |
| B | Δ(c) = ρ(c) − β_B(c) fällt von +0,30 (c = −1) über +0,0495 (c = 0) und −0,0774 (c = 1) auf −0,158 (c = 2). Einziger Vorzeichenwechsel: c* = 0,3286. |
| C | Einheitlich c = 0: Tiefe η = artanh(1/γ) = −ln β_B = 0,598918, Null-Wand gibt ρ = η = 0,5989, nicht β_B = 0,5494. Einheitlich c = 1: Spiegel gibt ρ = tanh(½ ln 3) = ½, nicht β_B = 0,5774. Gemischt (β aus c = 0, Tiefe aus c = 1, Null-Wand): 0,549406 gegen 0,549306, D = 9,95·10⁻⁵ wie H316. |
| D | β_B(c*) = 0,559757, außerhalb des Korridors [0,549074; 0,549784]. c* liegt bei keiner einfachen Zahl (Abstand zu ¼: 0,079). |

## Einordnung

1. **S2 zählt schon k(k+2).** Die Frage „Kern mit k(k+2) statt (k+1)²“ hat für die Zählregel eine einfache Antwort: Das ist die
   Casimir-Fläche, also das Zählpostulat selbst. Die Zahl (k+1)² des Strangs H365–H372 ist die glatte Fläche, die γ = 2 und damit die
   Tiefe ½ ln 3 gibt.
2. **Die Nähe zu ½ ln 3 mischt zwei Kerne.** β_sym kommt aus c = 0, die Tiefe ½ ln 3 aus c = 1, und die Null-Lesart, die beide vergleicht,
   ist wieder c = 0. Zieht man eine Konstante durch, verschwindet die Nähe: bei c = 0 um 0,0495, bei c = 1 um 0,0774.
3. **Die selbstkonsistente Lösung trifft nicht.** c* = 0,3286 gibt β = 0,5598 (etwa 2 % zu hoch) und hat keinen Grund im Bestand.
4. **Nachträglich (zählt nicht):** Weil artanh(1/γ) = −ln β_B identisch gilt, hieße Selbstkonsistenz bei c = 0 genau β = −ln β, also
   β = W(1) = 0,567143 (Omega-Konstante). Das liegt außerhalb.

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| Casimir-Fläche = c = 0 (Kern k(k+2)), glatte Fläche = c = 1 ((k+1)²) | **hergeleitet** (Umformung) |
| Kein einzelnes c gibt β im Korridor; einzige Selbstkonsistenz c* = 0,3286, β = 0,5598 | **hergeleitet** (blind) |
| Nähe β_sym ≈ ½ ln 3 braucht c = 0 und c = 1 zugleich | **hergeleitet** |
| Register: Zählpostulat (c = 0) | **gesetzt** wie bisher |
| β = W(1) als Bedingung bei c = 0 | nachträglich |

## Seed-Liste

Zahl gleich. Kein Eintrag fällt weg. Neu festgehalten: S2 (Casimir-Fläche) ist die Kernzählung c = 0; die Lesart β_sym ≈ ½ ln 3 (OP1)
verlangt zusätzlich die glatte Zählung c = 1 für die Tiefe. Beides an einer Wand zu M ist nicht vereinbar.

## Grenzen

Summen bis k = 400 wie k540; die Familie a_k(c) ist eine Wahl (die einfachste, die c = 0 und c = 1 verbindet). Die Wand-Lesart nimmt die
Frame-Leiter aus H276 (tanh η = 1/γ) und die Grundmode k = 0 aus H372. Kein Parameter an β angepasst; Gitter fest.

## Weggabel

- (a) Strang ruhen lassen und H368–H373 als Runde v5-r07 einbauen (Empfehlung: der Strang endet mit einer klaren Aussage, die zwei Werte
  von c lassen sich im Bestand nicht zusammenführen).
- (b) Die Wand zu M als andere Wand als die Kerntiefe bestimmen (H275, H318).
