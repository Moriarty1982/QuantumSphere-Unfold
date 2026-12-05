# Ergebnis H441 · Gibt der Bestand ein Abstandsprofil für die Kopplung zweier J_B-Paare?

Datum 04.12.2026. Vorab: `Vorab_H441.md` (Commit 00ad91d6, vor der Rechnung). Rechnung `k671_abstand_h441.py` → `k671_out.txt` (Python, sympy, scipy, Qiskit),
Gegenprobe `k671b_gegenprobe.wl` → `k671b_out.txt` (Wolfram über MCP), Commit d72657eb. Python und Wolfram stimmen überein. Hinweis: Die Wolfram-Ausgabe ist sinngemäß
abgelegt, nicht Byte für Byte (zwei Läufe im Zeitlimit, ein Neulauf in drei Blöcken; eine Zeile um eine Klammer ergänzt, eine vereinheitlicht); das steht im Dateikopf.

## Urteil: trägt teilweise (K1 nur mit Lesart, K2 erfüllt, K3 verfehlt)

Mit der Lesart „die Sonde ist eine Punktquelle“ gibt der Bestand (Maxwell aus W1, H296) ein Abstandsprofil: Die Kopplung zweier springender Paare fällt wie 1/r, die
Bindung aus H440 wird eine **anziehende** Kraft mit festem Exponenten. Eine Länge entsteht aber erst mit der Sprungamplitude Γ: ℓ = κ/(2Γ). Ohne Γ ist alles skalenfrei.

## Antwort auf die Frage des Autors
1. **Wie fällt das Feld eines Paares ab?** Das Feld einer Ladung, die sich mit β_sym bewegt, ist überall vom Typ M-artig: E ⊥ B exakt, |B|/|E| = β_sym·sin α, und genau
   senkrecht zur Bewegung ist es der Zustand M. Gerader und ungerader Anteil sind überall gleich groß (|p| = |q|) und fallen wie 1/r².
2. **Wie koppeln zwei Paare über den Abstand?** Die Feldenergie zweier Punktquellen ist (e₁e₂ + g₁g₂)/(4πr). Der Sprung J_B vertauscht elektrische und magnetische Ladung.
   Damit ist die Kopplung exakt W = 4(a₁a₂ + s₁s₂ b₁b₂)/(4πr), mit a = (e + g)/2 und b = (e − g)/2; die sprungabhängige Kopplung ist J(r) = κ/r mit κ = b₁b₂/π.
   Für eine rein elektrische Quelle (b = e/2) ist κ = e²/(4π) = α.
3. **Gibt das eine Kraft?** Ja, immer anziehend: F = −κ²/(r²√(κ² + 4Γ²r²)). Für große Abstände (r ≫ ℓ) wie −κ²/(2Γr³), für kleine (r ≪ ℓ) wie −κ/r², also Coulomb-artig.
4. **Gibt es eine Länge?** Nur die Übergangslänge ℓ = κ/(2Γ) = α/(2Γ). Ohne Γ gibt es keine.

## Befunde in Zahlen
- **T1:** E·B = 0 und |B|/|E| = β sin α exakt; |p| = |q| für jedes α; Exponenten: |p|, |q| ∝ R^(−2), p·q ∝ R^(−4), p·q = E²(1 − β² sin²α)/4 ≥ 0.
- **T2:** ∫E₁·E₂ d³x = 1/(4πr) (numerisch 1e-10, Exponent −1); W-Form ohne Kreuzterme, Faktor 1; κ = α = 0,0072974 (in der Normierung W = 2(E₁·E₂ + B₁·B₂); ohne den
  Faktor 2 wäre κ = α/2). Gleiche Geschwindigkeit β beider Quellen: U = e₁e₂γ/(4πρ′)[(1 + β²) − β²r_⊥²/ρ′²], ρ′² = γ²x² + r_⊥²; parallel zur Bewegung Faktor 1 + β² = 1,30185,
  senkrecht Faktor γ = 1,19681.
- **T3:** E₀ = −2Γ − κ²/(4Γr²) + κ⁴/(64Γ³r⁴) − …; Exponenten von |F|: −2,000 (r ≪ ℓ), −3,000 (r ≫ ℓ). Qiskit (κ = 2, Γ = 1, ℓ = 1) bis 1e-8 gleich: r/ℓ = 0,1 → E₀ −20,0998,
  ⟨Z₁Z₂⟩ −0,9950; r/ℓ = 1 → −2,8284, −0,7071; r/ℓ = 10 → −2,0100, −0,0995.
- **T4 (Weg b, Tiefe = ln r gesetzt):** Δ₄(r^a Y_m) = r^(a−2)(a − m)(a + m + 2) Y_m ⇒ a = m oder −m − 2; Kopplung zweier m = 0-Moden ∫∇G₁·∇G₂ d⁴x = 1/(4π²r²); Bindung
  −κ₄²/(4Γr⁴), Kraft anziehend, ℓ₄ = √(κ₄/(2Γ)).
- **T5:** κ dimensionslos (= α), ℓ·Γ = α/2 = 0,0036487. Keine Länge ohne Γ.

## Kriterien
| | Ergebnis |
|---|---|
| K1 Profil | **nur mit Lesart:** Sonde = Punktquelle (Weg a, Maxwell aus W1) bzw. Tiefe = ln r (Weg b, Setzung aus H370) |
| K2 Kraft | **erfüllt:** anziehend in beiden Wegen; Exponenten fest (a: r^(−3) weit, r^(−2) nah; b: r^(−5) weit, r^(−3) nah) |
| K3 Skala | **verfehlt:** einzige Länge ℓ = α/(2Γ) hängt an Γ |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet** (exakt, zwei Werkzeuge): Feld einer bewegten Ladung ist M-artig mit |p| = |q|; Kopplung W = 4(a₁a₂ + s₁s₂b₁b₂)/(4πr); J = κ/r mit κ = α für eine
  elektrische Ladung; Kraft immer anziehend; Exponenten; Übergangslänge ℓ = κ/(2Γ).
- **Gesetzt:** die Lesart „Sonde = Punktquelle“ (Weg a) bzw. „Tiefe = ln r“ (Weg b, schon unter S2 vermerkt); die Sprungamplitude Γ.
- **Nachträglich (nicht in der Vorab-Notiz):** |p| = |q| gilt im ganzen Feld der bewegten Ladung, nicht nur bei α = 90°. Die Geschwindigkeitskorrektur hängt von der Richtung ab
  (1 + β² parallel, γ senkrecht). Hinweis zur Einordnung, nicht gerechnet: Bindet man Γ an eine Ruheenergie m, ist ℓ = α/(2m) ein halber klassischer Radius dieses Teilchens.
- **Nicht blind:** Coulomb-Profil, 1/r-Wechselwirkung, harmonische Exponenten (Vorab genannt). Blind waren T1 im Ganzen, die Form von κ, die γ-Korrektur und die Zahlen.

## Bilanz H436 bis H441 (Strang „Leck M ↔ T“)
H436 widerlegt, H438 widerlegt, H439 trägt teilweise, H440 trägt teilweise, H441 trägt teilweise. Hergeleitet: Leck = unsichtbare Dualitätsdrehung; Sprung J_B tauscht Impuls
ohne mittlere Kraft; korrelierte Sprünge zweier Paare binden immer; mit Punktquellen wird daraus eine anziehende Kraft mit Kopplung α. Gesetzt bleiben die Lesart
„Punktquelle“ und die Sprungamplitude Γ. Die offene Wahl ist gewandert: Vorzeichen → Abstandsprofil → Γ. Γ ist eine Energie; eine absolute Energie hat der Bestand nur in
den Messzahlen Z6 (m_τ) und Z7 (Δm²₃₁). Ob das Ziel selbst gesetzt ist: Ja, die Skala für Λ ist die Eingabe des OP5-Negativ-Schlusses (r56); dieser Strang hat sie nicht
ersetzt, aber auf eine einzige Energie Γ zurückgeführt.

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg. Lesart „Punktquelle“ und Γ werden nicht übernommen.
