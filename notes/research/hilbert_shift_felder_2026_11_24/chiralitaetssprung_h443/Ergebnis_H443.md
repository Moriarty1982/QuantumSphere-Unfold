# Ergebnis H443 · Trägt ein Chiralitätssprung (Amplitude m) die Leck-Kopplung zweier Paare?

Datum 04.12.2026. Vorab: `Vorab_H443.md` (Commit cf76ae32, vor der Rechnung). Rechnung `k673_chiral_h443.py` → `k673_out.txt` (Python, numpy, sympy, Qiskit),
Gegenprobe `k673b_gegenprobe.wl` → `k673b_out.txt` (Wolfram über MCP), Commit a4d4a458. Python, Qiskit und Wolfram stimmen überein. Hinweis: Die Wolfram-Ausgabe ist in eine
Zeile je Ausdruck umgeschrieben (Dateikopf); ein Hermitizitätstest gab ohne ComplexExpand „False“ (symbolisches Conjugate[m₁], Artefakt), mit ComplexExpand „True“.

## Urteil: trägt teilweise (K1 und K3 erfüllt, K2 verfehlt)

Mit dem Chiralitätssprung ist das Modell ohne neue Wahl festgelegt, und die Länge folgt allein aus Masse und α. Das Leck des Autors erscheint als Pendeln des Dualitätswinkels mit
2m. Aber es ist in der Energiedichte u sichtbar, und die Bindung zweiter Ordnung ist im Sektor positiver Energie **abstoßend**. Anziehend ist sie nur im Zweig negativer Energie.

## Antwort auf die Frage des Autors
1. **Wie sehen die Felder im Chiralitätsraum aus?** E_i = −Y ⊗ σ_i, B_i = X ⊗ σ_i, H = mX (Weyl-Basis). Beide verbinden L und R; für reine Chiralität verschwinden sie. Die Form hängt
   nicht von der Spinrichtung ab; E und B zeigen beide entlang des Spins, also ist E × B für ein ruhendes Paar immer null.
2. **Ist das Leck da?** Ja, als Zitterbewegung: In einer Überlagerung positiver und negativer Energie pendelt der Dualitätswinkel um π/2 mit Frequenz 2m und kehrt nach π/m zurück
   (Elektron 4,05·10⁻²¹ s). Für reine Energiezustände steht er (E = 0, nur B). Anders als in H436 schwankt dabei u zwischen cos²β und 1; das Leck ist also nicht unsichtbar.
3. **Binden zwei Paare?** Die Kopplung ist W = (κ/r)(X₁X₂ + Y₁Y₂)(σ₁·σ₂), exakt. Erste Ordnung: s·κ/r mit s = σ₁·σ₂ (Triplett +1, Singulett −3, Spinmittel 0). Zweite Ordnung im Zustand
   beider positiver Energie: +s²κ²/(2(m₁ + m₂)r²), **abstoßend**. Im Zweig beider negativer Energie (Paarzweig) gleicher Betrag, anziehend; das ist genau die Form aus H442
   −J²/(2(Γ₁ + Γ₂)) mit Γ = m.
4. **Gibt es eine Länge?** Ja, ohne neue Setzung: r_J = α/(m₁ + m₂) (ħc = 1). Gleiche Massen: e 1,409 fm, μ 6,81·10⁻³ fm, τ 4,05·10⁻⁴ fm.

## Befunde in Zahlen
- **T1:** E_i = −Y⊗σ_i, B_i = X⊗σ_i, [H, B_i] = 0, {H, E_i} = 0; e^{iθγ₅}: E + iB ↦ e^{2iθ}(E + iB) (wie H442). Gemischter Spin mit Bloch-Vektor p: E = −p⟨Y⟩, B = p⟨X⟩.
- **T2:** arg(E + iB) = atan2(cos β, −sin β cos(2mt + χ₀)); u = |p|²(cos²β + sin²β cos²(2mt + χ₀)); E·B = −|p|² cos β sin β cos(2mt + χ₀); E × B = 0. Analytik, Numerik, Qiskit bis 1e-16.
- **T3:** Block {|++⟩, |−−⟩}: [[M + sx, −sx], [−sx, −M + sx]], M = m₁ + m₂, x = κ/r; exakt E₊₊ = sx + √(M² + s²x²). Python, Qiskit (4 Qubits) bis 1e-14, Wolfram symbolisch.
  Projektion auf positive Energie allein (Brown-Ravenhall-Art) gibt nur die erste Ordnung.
- **T4:** ΔE₂ = ±s²α²/(2(m₁ + m₂)r²), Koeffizient c = s²/2 (Triplett ½, Singulett 9/2, Spinmittel 3/2), Masse nur als Summe; m₂ → ∞ ⇒ ΔE₂ → 0, kein Klein-Gordon-Term −V²/(2m₁).
  Gemischte Paare r_J: eμ 1,356·10⁻² fm, eτ 8,10·10⁻⁴ fm, μτ 7,65·10⁻⁴ fm.

## Kriterien
| | Ergebnis |
|---|---|
| K1 Modell ohne Wahl | **erfüllt:** W aus den Bilinearen eindeutig, H = mX exakt, keine Spinachse; Singulett/Triplett ist der Zustand, keine Setzung. Weiter gesetzt: Lesart Punktquelle und ihre Normierung (Faktor 2 in W, aus H441) |
| K2 Leck und Bindung | **verfehlt:** Pendeln mit 2m und Rückkehr vorhanden, aber sichtbar in u; Bindung zweiter Ordnung bei positiver Energie abstoßend |
| K3 Skala | **erfüllt:** r_J = α/(m₁ + m₂), c = s²/2, Massenabhängigkeit eindeutig (Summe) |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet** (exakt, drei Werkzeuge): Operatorform der Felder im Chiralitätsraum; E × B = 0 für ruhende Paare; Zitterbewegung als Pendeln des Dualitätswinkels mit 2m;
  Kopplung (X₁X₂ + Y₁Y₂)(σ₁·σ₂); exakte Energie und Störungsreihe; Länge r_J.
- **Gesetzt bleibt:** die Lesart „Sonde = Punktquelle“ mit Normierung κ = α (H441). Γ ist **nicht mehr gesetzt**: Γ = m folgt aus dem Chiralitätssprung.
- **Nachträglich (nicht in der Vorab-Notiz):** Die erste Ordnung hängt am Spin (σ₁·σ₂), die Feldkopplung ruhender Paare ist also eine Spin-Spin-Kopplung, keine Coulomb-Kopplung;
  im Spinmittel verschwindet sie. Die anziehende Bindung aus H440–H442 lebt im Paarzweig (beide negative Energie), also dort, wo die Dirac-Theorie Antiteilchen-Zustände liest.
- **Nicht blind:** Frequenz 2m, Verschwinden der Tensor-Bilineare bei reiner Chiralität (Vorab genannt). Blind waren Operatorform, Vorzeichen, Koeffizient und Massenabhängigkeit.

## Bilanz H436 bis H443 (Strang „Leck M ↔ T“)
H436, H438, H442 widerlegt; H439, H440, H441, H443 trägt teilweise. Mit H443 ist die Sprungamplitude Γ = m keine Setzung mehr (Chiralitätssprung statt J_B), und eine Länge folgt aus
Masse und α. Die offene Wahl ist gewandert: Vorzeichen → Abstandsprofil → Γ → Art des Sprungs → **Vorzeichen der Bindung je Energiezweig**. Gesetzt bleibt die Lesart Punktquelle.
Ob das Ziel selbst gesetzt ist: Die Λ-Skala (r56) ist nicht berührt; die Längen liegen im fm-Bereich, nicht bei 88 µm.

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg; Γ war nicht auf der Liste und muss nicht aufgenommen werden.
