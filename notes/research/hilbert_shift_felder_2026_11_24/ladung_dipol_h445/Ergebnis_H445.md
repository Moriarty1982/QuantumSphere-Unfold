# Ergebnis H445 · Ladung und Dipol getrennt: Welcher Teil sieht den Chiralitätssprung, und trägt er eine Kraft?

Datum 04.12.2026. Vorab: `Vorab_H445.md` (Commit 361d12c4, vor der Rechnung). Rechnung `k675_ladung_dipol_h445.py` → `k675_out.txt` (Python, sympy, numpy, Qiskit 2.6.3),
Gegenprobe `k675b_gegenprobe.wl` → `k675b_out.txt` (Wolfram über MCP), Commit 89ece30b. Python, Qiskit und Wolfram stimmen überein (Gordon- und Dirac-Residuen exakt 0).
Hinweise: Die Wolfram-Ausgabe ist aus den Rückgaben übertragen (Dateikopf); ein Block lief ins Zeitlimit und wurde geteilt; ein Lauf mit Dot::dotsh-Fehler wurde korrigiert. Im ersten
Python-Lauf waren M und P mit ψ̄ statt ψ† gebildet; das wurde vor dem Commit behoben.

## Urteil: trägt teilweise (K1 und K3 erfüllt, K2 verfehlt)

Die Trennung ist eindeutig: Die Ladung sieht den Chiralitätssprung nicht, nur der Dipolteil sieht ihn. Der Dipolteil gibt eine Kraft mit fester Form, aber sie ist **abstoßend**.
Die Länge 1,41 fm aus H443 bleibt nicht übrig; an ihre Stelle tritt eine Länge der Ordnung α^{1/3}/m, für zwei Elektronen etwa 59 fm.

## Antwort auf die Frage des Autors
1. **Welcher Teil sieht den Sprung?** Nur der Dipolteil. Die Gordon-Zerlegung teilt den Strom exakt in Konvektion (Ladung) und Dipol (Magnetisierung M und Polarisation P, Faktor e/(2m)).
   Die Ladungsdichte ist im Chiralitätsraum die Eins und vertauscht mit H = mX; das magnetische Moment vertauscht ebenfalls; nur die Polarisation P verbindet positive und negative Energie.
2. **Was macht die Ladung?** Reines Coulomb: ±α/r, spinunabhängig, keine zweite Ordnung, kein Leck, keine Länge.
3. **Trägt der Dipolteil eine Kraft?** Ja, mit fester Form, aber abstoßend: Im Mittel über Spins und Richtungen ΔE₂ = +3α²/(16 m₁²m₂²(m₁ + m₂) r⁶), bei gleichen Massen +3α²/(32 m⁵ r⁶).
   Das ist Niveauabstoßung vom Paarzweig (Dirac-See) her, der unterhalb liegt. Erste Ordnung ist die gewöhnliche Dipol-Dipol-Kopplung, im Richtungsmittel null.
4. **Was bleibt von 1,41 fm?** Nichts. Die Länge α/(m₁ + m₂) kam aus der Lesart „Punktquelle mit κ = α“, die Ladung und Dipol vermischt. Mit dem richtigen Dipolgesetz ist die Länge, bei
   der die Kopplung die Lücke erreicht, r*³ = α/(m₁m₂(m₁ + m₂)), bei gleichen Massen r* = 2^{−1/3} α^{1/3}/m = 0,154 Compton-Längen (e 59,4 fm, μ 0,288 fm, τ 0,0171 fm).

## Befunde in Zahlen
- **T1:** Gordon-Identität für μ = 0…3 exakt; j = e[Konvektion + ∇×M + ∂ₜP], M = (e/2m)ψ†(X⊗σ)ψ, P = (e/2m)ψ†(Y⊗σ)ψ; ψ†ψ = 1⊗1; [1, H] = [M, H] = 0, {P, H} = 0;
  im Ruhezustand positiver Energie ⟨M⟩ = (e/2m)⟨σ⟩ (g = 2, kein Zusatzfaktor), ⟨P⟩ = 0.
- **T2:** W_Q = q₁q₂α/r · 1 verschiebt das ganze Spektrum um q₁q₂α/r (Abweichung 5e-15).
- **T3:** W_D = A(X₁X₂ + Y₁Y₂) ⊗ S, A = q₁q₂α/(4m₁m₂r³), S = σ₁·(1 − 3r̂r̂)·σ₂ (Spektrum {0, −2, −2, 4}, S·Singulett = 0). |++⟩ koppelt nur an |−−⟩; exakt E = a + √(M² + a²).
  Erste Ordnung (r̂ = z, Einheiten A): Singulett 0, T(±1) −2, T(0) +4; Kugelmittel 0. Zweite Ordnung Spin- und Kugelmittel +3α²/(16m₁²m₂²M r⁶), Triplett +α²/(4m₁²m₂²M r⁶),
  Singulett 0; unabhängig vom Ladungsvorzeichen. Numerisch bestätigt für (m₁, m₂) = (1, 1), (1, 2,5), (0,3, 7).
- **T4:** Definition ‖AS‖ = 4A = m₁ + m₂ ⇒ r*³ = α/(m₁m₂(m₁ + m₂)); r*/(α/m) = 21,10 unabhängig von m; Variante mit Spin-Mittelwert √6 statt 4: e 50,5 fm. Gemischt e-μ 2,14 fm.

## Kriterien
| | Ergebnis |
|---|---|
| K1 Trennung ohne Wahl | **erfüllt:** Gordon-Zerlegung exakt, Faktor e/(2m) mit g = 2; Ladung vertauscht exakt mit H = mX |
| K2 Leck trägt Kraft | **verfehlt:** Bindung zweiter Ordnung abstoßend (+3α²/(32m⁵r⁶) bei gleichen Massen) |
| K3 Skala | **erfüllt:** Länge aus α und m allein, Exponent fest (r⁻⁶, r* ∝ α^{1/3}/m); der Zahlfaktor hängt an der Definition der Schwelle (Norm 4 oder Mittel √6) |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet** (exakt, drei Werkzeuge): Trennung Ladung/Dipol im Chiralitätsraum; Ladung sieht den Sprung nicht; nur P verbindet die Energiezweige; Dipol-Bindung zweiter Ordnung
  abstoßend mit festem Koeffizienten; Länge r*.
- **Gesetzt:** keine neue Setzung. Die Lesart „Punktquelle mit κ = α“ aus H441 ist für den Strang **abgelöst** (Ladung = Coulomb ohne Leck, Dipol mit Gordon-Faktor).
- **Nachträglich:** Die Abstoßung ist von der Form, die jede Kopplung an einen tiefer liegenden Zweig gibt; die Anziehung aus H440 stammte aus dem symmetrischen Ising-Modell ohne Dirac-See.
  Eine anziehende van-der-Waals-artige Kraft bräuchte Anregungen oberhalb des Zustands (wie bei Atomen), die der Chiralitätssprung eines ruhenden Teilchens nicht hat.
- **Nicht blind:** Gordon-Faktor, Dipolgesetz, Vertauschung der Ladung; Vorzeichen der Niveauabstoßung war nach H443 absehbar. Blind waren Koeffizient, Richtungs- und Spinmittel, Länge.

## Bilanz H436 bis H445 (Strang „Leck M ↔ T“)
H436, H438, H442 widerlegt; H439, H440, H441, H443, H444, H445 trägt teilweise. Ergebnis des Strangs: Das Leck des Autors ist auf Spinor-Ebene die chirale Drehung (H442), die Masse
ist die Sprungamplitude (H443), und nur der Dipolteil des Feldes sieht den Sprung (H445). Für Teilchen positiver Energie ergibt das keine anziehende Kraft, sondern eine kleine Abstoßung
∝ r⁻⁶. Die Anziehung aus H440/H441 war ein Effekt des Modells mit Punktquelle und ohne Dirac-See. Die Λ-Skala (r56) ist nicht berührt. Die offene Wahl ist aufgelöst, nicht weitergewandert:
Es gibt im Strang keine gesetzte Lesart mehr, und das Ergebnis ist negativ für eine anziehende Leck-Kraft zwischen Teilchen.

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg. Die Strang-Lesart „Punktquelle mit κ = α“ (nie auf der Liste) ist abgelöst.
