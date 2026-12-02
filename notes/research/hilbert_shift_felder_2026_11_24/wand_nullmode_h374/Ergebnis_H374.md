# H374 · Welche Wand ist die Wand zu M, wenn sie nicht die Kerntiefe ist? Ergebnis

02.12.2026. Vorab-Notiz: `Vorab_H374.md` (vor der Rechnung committet, 2344594). Hauptrechnung Wolfram (`k602_nullmode.wl` → `k602_out.txt`),
Gegenprobe Python (`k602b_gegenprobe.py` → `k602b_out.txt`).

**Urteil: trägt teilweise.** Die φ⁴-Wand aus k449/H275 trägt alle drei Lesarten an einer Wand: Das Profil ist ein Spiegel (tanh), die Lage
der Wand ist wegen der exakten Nullmode null (u² = 0 ohne Wahl), die Formmode ist eine Verdrehung. Liest M an dieser Wand den Feldwert aus
der glatten Zählung (φ* = 1/γ_s = ½) und die Lage über die Nullmode, folgt X*/w = ½ ln 3 im Korridor. Der Widerspruch aus H372/H373 (zwei
Werte von c an einer Wand) löst sich dort auf: Das Profil zählt glatt, die Lage misst linear. Gesetzt bleiben aber „M liest die Lage“
(H275 K2), die Wandform φ⁴ (Sinus-Gordon gibt 0,561 oder 0,881, außerhalb) und die glatte statt der Casimir-Zählung (Casimir gibt 0,5989).

## Befunde

| Teil | Befund | Werkzeug |
|---|---|---|
| A φ⁴-Wand | Kink tanh(x/w) erfüllt die BPS-Gleichung; m² = V″(1) = 8λ. Schwankungsoperator: Nullmode sech²(x/w) ∝ φ_K′ mit Eigenwert 0, Formmode sech·tanh mit ω² = ¾ m², Kontinuum ab m². | Wolfram exakt; Python (auch Gitter) |
| B Dreiteilung | Lage X: Erzeuger in (X, Ẋ) nilpotent (Quadrat 0), Fluss 1 + s, linear. Formmode: Quadrat −ω² (Verdrehung). Profil: φ = b/a mit (a, b)′ = (b, a) gibt φ′ = 1 − φ², Erzeuger mit Quadrat +1 (Spiegel, cosh/sinh). Exakt die Dreiteilung aus H276/H371. | Wolfram exakt |
| C Werte | Glatte Zählung γ_s = 2: φ* = ½, X*/w = artanh ½ = ½ ln 3 = 0,549306, im Korridor. Casimir-Zählung γ_C = 1,8647: φ* = 0,53628, X*/w = 0,59892 = −ln β_sym, außerhalb. | Wolfram; Python |
| D Wandform | Sinus-Gordon-Wand: Nullmode exakt (Eigenwert 0), aber keine Formmode (Potential 1 − 2 sech²). Lage bei f = ½: 0,8814 (eigene Einheit), 0,5611 (Anschluss Steigung 1), beide außerhalb. | Wolfram; Python |
| nicht blind | Die Formmode hat ω/m = √3/2 = sech(½ ln 3), den Betrag von ½ + J aus H288. Vor der Rechnung bemerkt; zählt nicht als Treffer. | Wolfram exakt |

## Einordnung

1. **u² = 0 ist an einer Wand keine Wahl.** Jede Wand bricht die Verschiebung, ihre Lage ist eine Nullmode, und deren Fluss ist exakt linear.
   Das ist der erste Ort im Bestand, an dem die Null-Lesart aus einer Symmetrie folgt statt gesetzt zu werden. Die Setzung wandert aber: Sie
   heißt jetzt „M liest die Lage der Wand, nicht ihren Feldwert“. Das ist die Setzung K2 aus H275 und eine weitere Fassung von u² = 0 (wie
   Haftung, Lichtkegel, kleinste Verdrehung; Bilanz H284–H287).
2. **Der Widerspruch aus H373 ist an der Wand auflösbar.** Die zwei Werte von c gehören an der Wand zu zwei verschiedenen Größen: Die glatte
   Zählung (c = 1) gibt den Feldwert ½ (Spiegel, Profil), die Nullmode die Lage ½ ln 3 (Null). An der Kerntiefe mussten beide dieselbe Größe
   sein.
3. **Der Preis ist die glatte Zählung.** Mit der Casimir-Zählung des Bestands (S2) liegt die Lage bei −ln β_sym = 0,5989, außerhalb. Das
   Wandbild verlangt also, S2 von Casimir auf glatt zu stellen und β_sym = ½ ln 3 zu lesen (H271: −0,68σ) statt des Zählpostulats (−0,13σ).
4. **Die Zahl hängt an der Wandform.** Nur die φ⁴-Wand mit Anschluss in der Mitte gibt ½ ln 3; Sinus-Gordon nicht (wie H275 C7).

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| Nullmode der Wand exakt, Lage-Fluss linear (u² = 0), Formmode Verdrehung, Profil Spiegel | **hergeleitet** (exakt; Lehrbuch, nicht blind) |
| Glatte Zählung ⇒ Lage ½ ln 3 im Korridor; Casimir-Zählung ⇒ 0,5989 außerhalb | **hergeleitet** |
| M liest die Lage (H275 K2) | **gesetzt** (Fassung von u² = 0) |
| Wandform φ⁴ | **gesetzt** (Sinus-Gordon gibt andere Zahlen) |
| Glatte statt Casimir-Zählung | **gesetzt** (Gegenteil von S2/C2) |
| ω_Form/m = sech(½ ln 3) | nicht blind bemerkt |

## Seed-Liste

Zahl gleich. Kein Eintrag fällt weg, die Liste und das Register bleiben beim Zählpostulat. Festgehalten: Ein Wandbild ohne Widerspruch für
β_sym = ½ ln 3 bräuchte gegenüber der jetzigen Liste die glatte statt der Casimir-Fläche in S2 (Tausch, Zahl gleich) und zwei neue Einträge
(„M liest die Lage“, „Wandform φ⁴“), also +2. Das ist keine Senkung.

## Grenzen

Ebene Wand in einer Dimension, ein reelles Feld; Kopplung der Wand an die H270-Gleichung nicht gerechnet. Zählung bis k = 400 wie k540. Kein
Parameter an β angepasst; Korridor aus H276.

## Weggabel

- (a) Strang ruhen lassen und H368–H374 als Runde v5-r07 einbauen (Empfehlung: die Wand-Lesart ist jetzt vollständig benannt, sie senkt die
  Seed-Liste nicht).
- (b) Prüfen, ob die H270-Gleichung selbst eine Wand mit Nullmode in Richtung e₈ hat (Kopplung Wand–Feld), sodass „M liest die Lage“ aus dem
  Feld folgen könnte.
