# Ergebnis H442 · Legt eine Masse des Bestands die Sprungamplitude Γ fest?

Datum 04.12.2026. Vorab: `Vorab_H442.md` (Commit 23dd747b, vor der Rechnung). Rechnung `k672_gamma_masse_h442.py` → `k672_out.txt` (Python, sympy, numpy, Qiskit),
Gegenprobe `k672b_gegenprobe.wl` → `k672b_out.txt` (Wolfram über MCP), Commit 40fb7f6c. Python und Wolfram stimmen in T1, T2 (linear) und T4 überein. Hinweis: Die
Wolfram-Ausgabe ist sinngemäß abgelegt (2D-Textsatz aufgelöst, drei Blöcke wegen Zeitlimit, ein verworfener Lauf mit undefiniertem LeviCivita); das steht im Dateikopf.

## Urteil: widerlegt (K1 verfehlt)

Γ = m ist im Bestand nur eine Umbenennung. Die Masse verbindet die beiden Chiralitäten eines Spinors mit fester Amplitude m. Der Sprung J_B verbindet aber nicht die
Chiralitäten, sondern einen Zustand mit seinem E↔B-Bild, und dafür hat die Masse keine feste Amplitude.

## Antwort auf die Frage des Autors
1. **Ist der Sprung J_B auf Spinor-Ebene eine Chiralitätsoperation?** Nur halb. Die chirale Drehung ψ ↦ e^{iθγ₅}ψ ist exakt die Dualitätsdrehung der Felder aus dem Spinor
   (E + iB ↦ e^{2iθ}(E + iB)). Das ist das Leck aus H436 auf Spinor-Ebene. Der Sprung J_B ist aber eine Spiegelung, keine Drehung. Linear geht er nur mit der Paritätsmatrix γ⁰:
   O = γ⁰ e^{iπ/4 γ₅}.
2. **Ist die Masse die Sprungamplitude?** In der Chiralitätsbasis {χ, γ⁰χ} ja, exakt: H = m X, also Γ = m, Lücke 2m. Zwischen einem Zustand und seinem J_B-Bild nicht: Die Lücke
   liegt je nach Zustand zwischen 0,707·2m und 2m, das Übergangselement zwischen 0,035 m und 0,998 m. Kein fester Faktor.
3. **Welche Länge käme heraus?** Mit Γ = m wäre ℓ = α/(2m) = r_e/2 = 1,409 fm für das Elektron. Die Λ-Länge (88 µm) ist 6·10¹⁰ mal größer; kein Anschluss.

## Befunde in Zahlen
- **T1 (exakt, zwei Werkzeuge, Dirac- und chirale Darstellung):** e^{iθγ₅} ⇒ E′ + iB′ = e^{+2iθ}(E + iB); |E|² + |B|² invariant, E·B und E² − B² einzeln nicht.
- **T2:** Suche über alle 16 Clifford-Matrizen × e^{iπk/8 γ₅}, linear und antilinear, dazu freie Suche über ℂ^{4×4} (300 Starts, Residuum ≤ 1e-16). Lineare Lösungen für
  E′ = B, B′ = E: γ⁰e^{iπ/4γ₅} und γ⁰γ₅e^{i3π/4γ₅}. Reine chirale Drehungen geben nur ±90°-Drehungen (J_B∘P). Antilinear gibt es Lösungen für alle Vorzeichen.
  O² = 1, aber [H, O] ≠ 0 (‖[H, O]‖ = 2,83 m).
- **T3:** Basis {χ, γ⁰χ}, χ chiral: H = mX bis 8e-16 (400 Zufallsspinoren). Basis {ψ, Oψ} mit linearem J_B: Lücke/(2m) ∈ [0,707; 1,0], |H₀₁|/m ∈ [0,035; 0,998]. Antilinear:
  Lücke/(2m) ∈ [0,044; 0,707]. Qiskit H = mX: P_flip = sin²(mt) bis 7e-16, Elektron halber Sprung nach 2,0·10⁻²¹ s.
- **T4 (exakt):** E₀ = −√(J² + (Γ₁ + Γ₂)²), Bindung −J²/(2(Γ₁ + Γ₂)). Grenzfall Γ₂ → ∞: Bindung → 0. Grenzfall Γ₂ → 0: −J²/(2Γ₁).
- **T5:** ℓ = α/(2m): e 1,40897 fm, μ 6,814e-3 fm, τ 4,052e-4 fm; ℓ_e/r_e = 0,5; L_Λ = ħc/(2,24 meV) = 88,09 µm, L_Λ/ℓ_e = 6,25·10¹⁰. Kein Treffer gesucht.

## Kriterien
| | Ergebnis |
|---|---|
| K1 Grund | **verfehlt:** J_B linear nur mit γ⁰; die Masse koppelt Zustand und J_B-Bild nicht mit festem Faktor (Γ = m nur in der Chiralitätsbasis) |
| K2 welche Masse | nach Urteilsregel nicht mehr maßgeblich; wäre die Masse der Quelle selbst |
| K3 Bedeutung | **verfehlt:** Bindung hängt an Γ₁ + Γ₂ und verschwindet für eine schwere Quelle; der Klein-Gordon-Term −V²/(2m) hängt nur an der leichten Masse |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet** (exakt): chirale Drehung = Dualitätsdrehung der Spinor-Felder mit Winkel 2θ; J_B linear nur als γ⁰e^{iπ/4γ₅}; Masse = Sprungamplitude genau zwischen den
  Chiralitäten; Bindung zweier Paare −J²/(2(Γ₁ + Γ₂)).
- **Gesetzt bleibt:** Γ (wie nach H441).
- **Nachträglich (nicht in der Vorab-Notiz):** Springt nur ein Paar (Γ₂ → 0, die Quelle hält ihren Zustand), ist die Bindung −J²/(2Γ₁); mit Γ₁ = m₁ ist das genau der attraktive
  Term −V²/(2m) der Klein-Gordon-Gleichung ((E − V)² = p² + m² enthält p² − V² + 2EV). Das ist ein Zahlentreffer der Form, nicht von K3 gedeckt, weil dafür das Paar in der
  Chiralitätsbasis springen müsste und die Quelle gar nicht. Die Bemerkung der Rechnung, die Klein-Gordon-Gleichung habe keinen V²-Term, betrifft die Energieentwicklung, nicht die
  wirksame Gleichung; sie wird nicht übernommen.
- **Nicht blind:** der Koeffizient −α²/(4mr²) bei Γ = m (aus H441). Blind waren T2, T3 und die Massenabhängigkeit in T4.

## Bilanz H436 bis H442 (Strang „Leck M ↔ T“)
H436 widerlegt, H438 widerlegt, H439/H440/H441 trägt teilweise, H442 widerlegt. Die offene Wahl ist gewandert: Vorzeichen → Abstandsprofil → Γ → (jetzt) Art des Sprungs. Neu ist,
dass das Leck (Dualitätsdrehung) auf Spinor-Ebene die chirale Drehung ist und die Masse genau sie bricht. Ein Sprung mit Amplitude m wäre ein Chiralitätssprung, nicht J_B.
Ob das Ziel selbst gesetzt ist: ja, die Λ-Skala bleibt Eingabe des OP5-Negativ-Schlusses (r56).

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg; Γ wird nicht übernommen.
