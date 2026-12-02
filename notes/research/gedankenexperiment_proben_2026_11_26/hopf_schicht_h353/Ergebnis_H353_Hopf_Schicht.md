# Ergebnis H353 (k580): Die Lichtlinie legt die Hopf-Schicht nicht fest; π/β_sym ≈ 5,72 ist H271 in anderer Form

Stand 02.12.2026. Vorab-Notiz: `Vorab_H353_Hopf_Schicht.md` (Commit 74b3e66). Teil A nicht blind, Teil B blind.

## Urteil
**Trägt teilweise** (nach dem Kriterium: (A) und (B) wie erwartet). Die Erkenntnis aus H352 bringt für β_sym keinen neuen Zugang. Sie übersetzt β_sym in
die Wahl einer Torus-Schicht der Hopf-Faserung, aber die Lichtlinie wählt keine Schicht aus.

## Befund
- **K-A (Ganghöhe):** 2π/ln 3 = 5,719202 (H280/H283) und π/β_sym = 5,718166 unterscheiden sich relativ um +1,81·10⁻⁴. Sie sind genau dann gleich, wenn
  β = ½ ln 3 (sympy, Wolfram), und die Abweichung ist genau die von β_sym gegen ½ ln 3. Der vermutete Zusammenhang ist also die Identifikation aus H271
  (½ ln 3 = artanh ½ bei −0,68σ), keine neue Beziehung; für sie gibt es weiterhin keinen Grund im Bestand (H277, H316).
- **K-B1 (Verschlingung je Schicht):** Lk = +1,0000 für χ = 0,3; arcsin β_sym; arcsin(1/√3); 1,0; 1,3. Jede Schicht trägt dieselbe Topologie.
- **Schichtblind (exakt):** Der Verlauf ψ(φ) der Linie hängt nicht von der Streckung ab (Ringwinkel = Bruchteil der Wurst). Die Dicke des Rings ist durch
  die Linie nicht bestimmt.
- **K-B2 (Abstand zur Hopf-Richtung):** Mittlerer Winkel D(χ) zwischen Tangente und Hopf-Feld: 0,006° bei χ → 0, Maximum 3,24° bei χ = 0,811, 0,008° bei
  χ → π/2; **kein inneres Minimum** (Wolfram: ebenso, Maximum 3,44° bei 0,8115). An den ausgezeichneten Schichten nichts Besonderes: D(arcsin β_sym) = 2,93°,
  D(arcsin 1/√3) = 3,02°. Mit dem Gegen-Hopf-Feld (i z₁, −i z₂) bis 86,7°, also die Linie folgt der richtigen Händigkeit.
- Die Linie ist nur an den Rändern (Kernkreise, χ → 0 bzw. π/2) beinahe eine echte Hopf-Faser. Das ist trivial: Dort fallen alle (1,1)-Richtungen zusammen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Gleichwertigkeit 2π/ln 3 = π/β ⇔ β = ½ ln 3; Schichtunabhängigkeit von ψ(φ) und der Verschlingung; Form von D(χ).
- **Gesetzt:** wie H352 (Verformung, Verdrehung 230,48°); Schicht als Clifford-Torus (cos χ e^{iφ}, sin χ e^{iψ}) mit den Ring-Winkeln als Torus-Winkeln; D als Maß.
- **Nachträglich, nicht gewertet:** Das Maximum von D liegt bei χ = 0,811 (sin χ = 0,725), nahe 45° (0,785), ohne Bezug zu β_sym.

## Folge
Register unverändert; β_sym bleibt beim Zählpostulat, OP1 offen. Die Hopf-Lesart gibt β_sym eine Bedeutung als Schicht (Lage von M auf der Basis, wie im
Companion), aber keinen Wert. Ein Wert bräuchte eine Regel, die die Dicke des Rings festlegt; die Lichtlinie liefert sie nicht.

## Werkzeuge und Grenzen
Python (`k580_test_h353.py`, `k580_out.txt`; Kurve aus k579), Wolfram unabhängig (`k580b_gegenprobe.wl`, `k580b_out.txt`; eigene Kurve und eigenes Raster,
nur statische Warnungen). Grenzen: nur die Zuordnung Ring-Winkel = Torus-Winkel und ein Abstandsmaß (D); andere Maße (z. B. Krümmung in S³) nicht gerechnet.
