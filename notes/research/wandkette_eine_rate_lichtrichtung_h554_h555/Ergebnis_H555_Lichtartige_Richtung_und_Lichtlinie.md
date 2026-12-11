# Ergebnis H555 (k824): Die Lichtlinie ist keine lichtartige Richtung der Wand; keine geschlossene Kurve auf dem Schlauch ist es

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H555_Lichtartige_Richtung_und_Lichtlinie.md` (Commit 7a02b22b, vor der Rechnung, unverändert).
Rechnung `k824_test_h555.py` → `k824_out.txt` (sympy exakt, mpmath 50 Stellen, 16 von 16 Kontrollen bestanden, erster Lauf ohne Fehler),
Gegenprobe `k823b_k824b_gegenprobe.wl` → `k823b_k824b_out.txt` (Wolfram, stimmt überein). Rechnung Claude Sonnet (Subagent); Hypothese,
Kriterium, Gegenprobe und Urteil Claude Fable 5.2. Freier Arbeitsspeicher 15,7 GB. Überwiegend nicht blind (Teil a, b, d standen vorab
fest), blind nur die Zahlen in Teil c.

## Urteil: widerlegt
H555a, H555b und H555c sind nicht erfüllt.

## Ergebnis
**Teil a.** Im festen Rahmen ist der Erzeuger längs a∂_ρ + b∂_ℓ + c∂_m gleich X = a·u(θ) − ((bK + cK_perp)/2)·i mit
X² = (a² − (bK + cK_perp)²/4)·1, unabhängig von K_ρ. Auf der Fläche (a = 0) sind die lichtartigen Richtungen genau die Niveaulinien von θ.

**Teil b.** Δθ/2π = p(k + c) + qz mit c = τ₀/2π = −0,359781… irrational (cos τ₀ = −7/11, Niven). Für p ≠ 0 ist Δθ nie null. Lichtlinie
am Ausgang k = 4: Δθ/2π = 4,6402 und 2,6402 (z = 1), 5,6402 und 1,6402 (z = 2). Kleinster Wert im Scan (p ≤ 50, |q| ≤ 400):
0,00547 bei p = 25, für jedes k gleich (er hängt nur am Bruchteil von p·c). Kein k ist ausgezeichnet.

**Teil c.** 450 Vergleiche, kein Treffer unter 10⁻³. Lichtlinie: nötiger Tiefenhub 5,15 bis 17,7, beste relative Abweichung von einer
der drei Längen 3,69. Nächstes Paar überhaupt: (p, q, z) = (1, −4, 1), Δρ = 1,1303 gegen ln 3 (2,9 %), kein Treffer und keine Lichtlinie.

**Teil d.** Ohne Schließgleichung wäre die Lichtlinie bei β = 2/z lichtartig, also bei 2 oder 1; beides außerhalb des Fensters.

## Lesart
- **Hergeleitet (exakt):** Die lichtartigen Richtungen der Wand auf der Schlauchfläche sind die Linien gleicher Spiegelrichtung. Wegen
  des irrationalen Nahtwinkels schließt sich keine davon; die Lichtlinie des Bestands kreuzt sie.
- Der Nachtrag aus H552 ist damit erledigt: Die lichtartige Richtung im festen Rahmen hat im Bestand keine Rolle und wählt weder k
  noch die Meridianrate.
- **Nachträglich (kein Befund):** β = 1 in Teil d (z = 2) ist der Wert des Lichtpunkts. Das ist die Aussage „ein Umlauf dreht so weit
  wie ein Meridian“, ohne Naht, und hat mit der Kette am Ausgang nichts zu tun.

## Kontrollen und Grenzen
Frame und Versatz: rahmenfreie Wandalgebra, keine Frame-Abbildung, das Fenster ging in kein Kriterium ein. Grenzen: Winkel linear in
den Koordinaten; Lichtlinie als (1, ±1)-Klasse mit Drehung längs der Seele.

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. OP1 offen. Register v5.13.0 unverändert.
