# Ergebnis H351 (k578): Wie viele Schwingungen von M passen in einen Planck-Spalt?

Stand 02.12.2026. Vorab-Notiz: `Vorab_H351_Schwingungen_im_Spalt.md` (Commit a32132c, vor der Rechnung). **Überwiegend nicht blind.**

## Urteil
**Trägt** (nach dem Kriterium: K-1 wie erwartet). In der Sache negativ für I8 mit Planck-Spalt: In einen Planck-Spalt passen nur etwa 4·10⁻¹⁸
Schwingungen von M. Der Casimir-Austausch wäre dann gar nicht unterdrückt (g² = 1 auf 15 Stellen). Eine Brücke, die Cassini einhält, braucht einen
Spalt von mindestens 8·10⁻¹⁸ bis 3·10⁻¹⁶ m, also eine elektroschwache Länge, rund 10¹⁸ Planck-Längen.

## Befund
- **K-1:** ω aus der Bestandslesart H301 (m_gap = m_H): ω = 52,31 GeV. Mit ε = ℓ_M: ω·ε = 4,28·10⁻¹⁸; mit ℓ_T (L1/L2) 5,85·10⁻¹⁸ / 3,14·10⁻¹⁸. Zum
  Vergleich mit m_W, m_Z, v statt m_H: höchstens 1,15·10⁻¹⁷. Alle zwölf Werte < 10⁻¹⁰.
- **K-2 (nötiger Spalt bei ω = 52,31 GeV):** Cassini mit m₀: ≥ 5,3·10⁻¹⁷ m; r50 mit m₀: ≥ 3,1·10⁻¹⁶ m; Cassini mit m_gap: ≥ 8,1·10⁻¹⁸ m; r50 mit m_gap:
  ≥ 4,7·10⁻¹⁷ m. Zum Vergleich ħc/m_W = 2,5·10⁻¹⁸ m, ħc/m_H = 1,6·10⁻¹⁸ m: Der Spalt müsste etwa 3 bis 200 elektroschwache Compton-Längen messen.
- **K-3:** Bei ε = ℓ_P müsste M mit 2,1 bis 82 Planck-Frequenzen schwingen, also oberhalb der Planck-Skala.

## Folge
- Planck-Spalt (H304) und elektroschwache Frequenz von M (H301) passen nicht zusammen: Sie liegen 17 Größenordnungen auseinander. Damit ist die
  Kombination „1 + 3“ aus der Skalensuche auch physikalisch erledigt, nicht nur ohne absolute Wahl wie in H350.
- Was I8 bräuchte, ist ein Spalt auf der elektroschwachen Skala. Nachträglich, nicht gewertet: Das wäre die Größenordnung der Compton-Länge von M selbst
  (1/ω), multipliziert mit 2 bis 80. Ein Grund für diesen Faktor steht nicht im Bestand.
- Register unverändert; OP5 offen; r56 unverändert. I8 bleibt zurückgestellt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** die Zahlen (Umrechnung).
- **Gesetzt:** m_gap = m_H (H301, mit c_s = β_sym); Spalt = Planck-Länge des Frames (H304); Austausch als Yukawa-Faktor (H350).
- **Nachträglich:** Lesart „Spalt ≈ einige Compton-Längen von M“.

## Werkzeuge und Grenzen
Python (`k578_test_h351.py`, `k578_out.txt`), Wolfram unabhängig (`k578b_gegenprobe.wl`, `k578b_out.txt`; nur Warnungen zu Hilfssymbolen). Grenzen: ω nur aus
der gesetzten Identifikation m_gap = m_H bzw. den Vergleichsmassen; ein anderes ω ohne Bestandsgrund ist nicht untersucht.
