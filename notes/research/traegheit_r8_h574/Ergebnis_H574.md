# Ergebnis H574 (k847): R8 allein lässt eine Trägheit zu, wählt aber nichts aus; L8 allein leistet dasselbe

11.12.2026. Vorab `Vorab_H574.md` (Commit fe3822e9, vor der Rechnung; Teil b nicht blind). Python `k847_test_h574.py` → `k847_out.txt`,
Wolfram exakt `k847b_gegenprobe.wl` → `k847b_out.txt` (alle Dimensionen gleich). Anschluss: H564, H566, H571. Modell: Claude Fable 5.2.

**Urteil: nur umbenannt** ((a) erfüllt, (b) nicht erfüllt, (c) nicht erfüllt, weil L8 allein dasselbe leistet; die Tabelle zeichnet weder die
Ordnung 3 noch ein Gewicht aus).

## Befunde
1. **(a) erfüllt.** Mit J = L8⁻¹R8 hat der Raum N = A X C die Dimension 28. Mit σ_R = e^{(2π/3)R8} vertauscht ein Teilraum der Dimension 14,
   mit σ_L = e^{(2π/3)L8} ebenfalls 14, mit ψ 0 (H566 bestätigt). Der Schur-Einwand aus H566 fällt weg, sobald die Trägheit den Kern mitdreht.
2. **(b) nicht erfüllt (nicht blind).** R8 und L8 vertauschen mit J, also F σ F⁻¹ = h σ h⁻¹. Die Kandidaten 1 und J_L lassen σ fest (q ≡ 1),
   J_B, C16 und X kehren σ um (q ≡ −1). Bei Ordnung 3 sind also q ≡ 1 und q ≡ 2 (mod 3) möglich, q = 3 nicht. Das Gewicht ½ des Bestands
   (H288) verträgt keine Trägheit der Ordnung 3, gleich mit welchem Erzeuger.
3. **(c) nicht erfüllt.** Bei q = 5 (Gewicht ⅔) gibt es mit σ_R ein Tripel (h ∈ {J_B, C16, X}, gemeinsamer N-Raum der Dimension 7 je Vorzeichen),
   mit ψ keines. Aber σ_L liefert Zeile für Zeile dieselben Dimensionen. R8 allein ist gegenüber L8 allein nicht ausgezeichnet.
4. **Tabelle (Bericht).** Für σ = e^{(2π/n)R8} oder e^{(2π/n)L8} ist ein Tripel genau bei q ≡ ±1 (mod n) möglich, der N-Raum hat für n ≥ 3 immer
   Dimension 14 (n = 2: 28). q = 3 geht mit n = 2 und n = 4, q = 5 mit n = 2, 3, 4, 6. Das ist nur die Arithmetik „h lässt σ fest oder kehrt es um“.
   Keine Ordnung und kein Gewicht wird ausgewählt.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet (exakt, zwei Werkzeuge): Dimensionen 14 / 14 / 0; Wirkung der fünf h auf R8 und L8; Regel q ≡ ±1 (mod n).
- Gesetzt (Lesart des Tests): R8 oder L8 allein als Trägheit, F = h(1 + wJ), die Liste der h, die Ordnung 3. Keine davon folgt aus dem Bestand;
  H477 und H571 zeigen, dass der Bestand einseitige Schritte nicht führt.
- Berichtigung zur eigenen Vermutung (H566, H571): Nicht „gleiche Phase auf Kern und Richtungen“ ist nötig. Es genügt, dass σ den Kern
  mitdreht und mit J vertauscht; L8 (entgegengesetzte Phasen) tut es so gut wie R8.
- Nachträglich (kein Befund): Für q = 3 ist n = 4 zulässig, und e^{(π/2)R8} = R8 selbst; J_B, C16 und X kehren R8 um. Ohne Auswahlgrund nur notiert.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Z1 bleibt gesetzt, Register v5.13.0 unverändert, OP1 und OP3 offen.

## Stand der Weil–Deligne-Spur
H564: Form ohne Auswahl von q. H566: ψ scheidet aus. H574: einseitige Drehungen gehen, wählen aber weder q noch die Ordnung.
Eine Auswahl bräuchte einen Grund für die Ordnung der Trägheit im Bestand; der einzige Dreier des Bestands (ψ) scheidet aus.
