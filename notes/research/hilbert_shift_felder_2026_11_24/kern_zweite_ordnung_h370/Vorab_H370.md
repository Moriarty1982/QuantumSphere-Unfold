# H370 · Verlangt die Zählregel den Kern als Feld zweiter Ordnung?

02.12.2026, vor der Rechnung. Anlass: Weggabel aus H369, Option (a). Auftrag des Autors „prüfe das noch“ (2.12.2026, 22:33). Nummern H370, k598 (Wolfram, Hauptrechnung), k598b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Arbeitsteilung nach der Regel des Autors vom 2.12.2026: Hypothese, Kriterium und Urteil vom starken Modell, Gegenprobe darf ein kleineres Modell rechnen.

## Ausgangslage

H368: Auf dem Zylinder ℝ × S³ (Tiefe = ln r) legt die flache Gleichung erster Ordnung das Gewicht 3/2 fest, wenn man die Moden nach dem Spinor-Grad n (Eigenwert von K) ordnet; die Kompression des Operators auf den Kern gibt dann (n+1)² + 5/4. H369: 3/2 hat keine gemeinsame Herkunft mit |G| am Kern. Offen ist die Lesart „Kern als Feld zweiter Ordnung“ mit Gewicht 1.

## Idee

Die Zählregel zählt **Moden**, also Lösungen, und benennt sie nach dem Spin k/2 der Kern-Moden (H363, H364). Das ist der Winkelgrad m der **Kernkomponente** einer Lösung, nicht der Spinor-Grad n. Jede Komponente einer Lösung von Dψ = 0 ist harmonisch (D² = −Δ). Ordnet man die wachsenden und abfallenden Lösungen nach dem Grad der Kernkomponente, haben sie die Exponenten r^m und r^{−m−2}. Symmetrisch liegen diese um −1, also Gewicht 1 und Zylinderfrequenz ±(m+1). Ordnet man nach dem Spinor-Grad n, sind es r^n und r^{−n−3}, Gewicht 3/2.

## Hypothese

Für Moden, die nach der Kernkomponente benannt werden (so wie die Zählregel zählt), ist die Zylinderfrequenz auf dem Kern nativ ±(k+1). Dann folgt (k+1)² ohne die Setzung p₈² = 1. Gesetzt bleiben Tiefe = ln r (H368) und d = 4 (Kugel S³).

## Teilweise nicht blind

Dass jede Komponente harmonisch ist und harmonische Funktionen vom Grad m die Exponenten m und −m−2 haben (Kelvin-Transformation in d = 4), ist bekannt. Blind sind: ob die Kernkomponente auf beiden Zweigen für jeden Grad m tatsächlich auftritt (nicht null), wie die Zweige auf den Kern abgebildet werden (abfallender Spinor vom Grad n gibt Kernkomponente vom Grad n+1?), ob die zwei Kernkomponenten (1 und e₈) dieselbe Zuordnung haben, und ob die Zuordnung vom Tripel abhängt.

## Vorwissen geprüft

H363/H364 (Kern-Moden w₀^k tragen Spin k/2, nur zwei Moden je Stufe zählen), H365 (glatte Fläche (k+1)²), H367 (C H² C = k(k+2) + p₈²), H368 (Zylinder, Gewicht 3/2, Kompression (n+1)² + 5/4), H369 (keine gemeinsame Herkunft von 3/2 und |G|). Ordner `kern_moden_spin_h364`, `querimpuls_kugelgrad_h367`, `tiefe_radius_h368`, `gewicht_drei_halbe_h369`. Zurückgestellte Ideen I1–I8 gesichtet, keine greift direkt.

## Rechnung

Für alle 35 Tripel, Grad n = 0…3, Faser ℂ¹⁶:

1. Wachsende Lösungen: Kern von D auf P_n ⊗ ℂ¹⁶. Kernkomponenten C ψ: harmonisch, Grad n, Dimension des Bildes.
2. Abfallende Lösungen über Kelvin: ψ̃ = x̸ ψ / r^{2n+4} für jede wachsende Lösung ψ vom Grad n. Prüfen D ψ̃ = 0 (symbolisch für Stichproben), Kernkomponente C x̸ ψ: harmonisches Polynom vom Grad n+1, Dimension des Bildes.
3. Je Kerngrad m: Anzahl wachsender (aus n = m) und abfallender (aus n = m − 1) Kernmoden; Exponenten m und −m−2; Gewicht, das sie symmetrisch macht.
4. Kontrolle: dieselbe Rechnung für die Richtungskomponenten A ψ (sie sind ebenfalls harmonisch, Gewicht 1 erwartet). Damit wird sichtbar, ob das Gewicht 1 eine Eigenschaft des Kerns ist oder jeder Komponente.

## Kriterien

- **Trägt:** Für alle Tripel und m tritt die Kernkomponente auf beiden Zweigen auf, die Zuordnung ist eindeutig (m aus n = m und n = m − 1), und das Gewicht 1 ist für Kernmoden ohne Wahl festgelegt. Zusätzlich muss die Benennung nach der Kernkomponente aus dem Bestand folgen (H363/H364), nicht neu gesetzt werden. Dann fällt in S2/C2 die Setzung p₈² = 1 weg; gesetzt bleiben Tiefe = ln r und d = 4.
- **Trägt teilweise:** Die Zuordnung und das Gewicht 1 gelten, aber das Gewicht 1 ist keine Eigenschaft des Kerns (gilt für jede Komponente), sodass die Wahl nur von „p₈² = 1“ zu „nach Komponente statt nach Spinor-Grad zählen“ wandert; oder Tiefe = ln r bleibt als neue Setzung an Stelle von p₈² = 1.
- **Widerlegt:** Die Kernkomponente fehlt auf einem Zweig oder für manche m, oder die Exponenten liegen nicht symmetrisch um −1, oder das Ergebnis hängt vom Tripel ab.

**Seed-Liste:** Bei „trägt“ fällt die (k+1)²-Setzung in S2/C2 weg, die Zahl der Einträge bleibt gleich (Teil eines Eintrags), S2 wird enger. Sonst gleich. Kein Parameter wird an β angepasst.
