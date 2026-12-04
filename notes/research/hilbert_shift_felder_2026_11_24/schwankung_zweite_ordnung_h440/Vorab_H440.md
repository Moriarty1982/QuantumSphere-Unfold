# Vorab H440 · Schwankungen zweiter Ordnung: binden korrelierte J_B-Sprünge zweier Paare?

Datum 04.12.2026, vor der Rechnung. Anlass: Entscheidung des Autors vom 04.12.2026 (Karte nach H439, Option „Schwankungen zweiter Ordnung“).
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H440, k670 (mit dem Koordinator abgestimmt).

## Vorwissen geprüft
- **H439** (`vorzeichen_lage_h439/`): Vorzeichen des J_B-Austauschs nur als σ·sign(c)·r_A (σ neu); wegen J_B² = 1 ist die mittlere Kraft null, der Impuls zittert
  beschränkt (Varianz (b_3·u·cos ϑ)²/4).
- **H438** (`jb_sprung_austausch_h438/`): Zerlegung p = (E + B)/2 (J_B-gerade), q = (E − B)/2 (J_B-ungerade); u = 2(|p|² + |q|²), S = −2 p × q; J_B: q ↦ −q.
  An den Frames |p| = |q| (E·B = 0).
- **H436**: stetiges Leck = Dualitätsdrehung, unsichtbar.
- **I8/H350/H351**: Casimir-Brücke (Austausch aus Vakuumschwankungen) braucht eine nicht gesetzte Spaltbreite.
- **H344**: Zwei-Sonden-Bild; Gravitation koppelt an Energie (J-gerade).
- Vorwissen (Lehrbuch, nicht nachgeschlagen): Die van-der-Waals-Kraft entsteht aus korrelierten Dipolschwankungen; die Energieverschiebung zweiter Ordnung ist
  negativ, unabhängig vom Vorzeichen der Kopplung, und die Reichweite folgt aus dem Abstandsgesetz der Kopplung.

## Hypothese H440
Zwei Paare (1, 2), jedes springt mit J_B zwischen seinen zwei Zuständen (Amplitude Γ). Die Wechselwirkung der überlagerten Felder hat einen Anteil, der nur von den
korrelierten Sprungzuständen abhängt. In zweiter Ordnung gibt er eine Energieverschiebung mit festem Vorzeichen (Bindung), unabhängig von σ, der Hand und der Lage,
und damit eine Kraft und eine Skala.

## Modell der Rechnung
Überlagerte Felder E = E₁ + E₂, B = B₁ + B₂, Paar i im Zustand s_i = ±1 mit E_i = p_i + s_i q_i, B_i = p_i − s_i q_i. Wechselwirkungsenergie W = u − u₁ − u₂ = 2(E₁·E₂ + B₁·B₂).
Quantenmodell: zwei Qubits (s_i = Eigenwert von σ_z), Sprung als −Γ σ_x je Paar, Kopplung aus W.

## Tests
- **T1 Zerlegung der Kopplung:** Symbolisch für allgemeine p_i, q_i: W(s₁, s₂) = 4 p₁·p₂ + 4 s₁ s₂ q₁·q₂ (Erwartung) oder was herauskommt; Impuls ebenso
  (S_int = E₁ × B₂ + E₂ × B₁ in p, q). Welche Teile hängen von den Sprungzuständen ab? Für zwei Paare aus M-Zuständen mit beliebiger relativer Drehung R (Winkel ω
  um eine Achse): J = 4 q₁·q₂ und 4 p₁·p₂ als Funktion von ω.
- **T2 Zwei Qubits:** H = −Γ(σ_x¹ + σ_x²) + J σ_z¹σ_z² (+ konstanter Teil). Exaktes Spektrum (symbolisch), Grundzustandsenergie E₀(J); Verschiebung gegenüber J = 0;
  Reihe in J/Γ (zweite Ordnung). Prüfen: E₀(J) = E₀(−J) (Vorzeichen von J egal), Verschiebung ≤ 0 für alle J. Qiskit: Hamilton-Operator als SparsePauliOp,
  exakte Diagonalisierung und Zeitentwicklung aus |++⟩ oder |00⟩ für einige J/Γ; Korrelation ⟨σ_zσ_z⟩ im Grundzustand.
- **T3 Unabhängigkeit:** Verschiebung unter σ (H439), Hand (P), J ↦ −J (Lage), Zeitumkehr: invariant?
- **T4 Abstand:** Im Bestand sind die Felder homogen; J hängt vom Abstand nicht ab ⇒ keine Kraft. Zur Einordnung: mit gesetztem Profil |q_i(r)| ∝ r^(−n) (n = 1 Strahlung,
  n = 2, 3 statisch) Exponent der Bindungsenergie und der Kraft ausgeben (Erwartung E ∝ −J²/Γ ∝ r^(−4n)). Kennzeichnen: Profil gesetzt.
- **T5 Skala:** Einheiten der Verschiebung (J²/Γ mit J ∝ u, Γ Energie); dimensionslose Kombinationen; was eine absolute Skala bräuchte.

## Kriterien
- **K1 Vorzeichen:** Die Energieverschiebung zweiter Ordnung hat ein festes Vorzeichen (Bindung) ohne Wahl von σ, Hand oder Lage.
- **K2 Kraft:** Der Bestand gibt eine Abstandsabhängigkeit der Kopplung, sodass eine Kraft mit festem Vorzeichen entsteht.
- **K3 Skala:** Γ und die Reichweite folgen ohne neue Zahl.

## Urteil (Regel vor der Rechnung)
- **trägt:** K1, K2, K3 erfüllt.
- **trägt teilweise:** K1 erfüllt, K2 oder K3 verfehlt.
- **widerlegt:** K1 verfehlt.

## Erwartung vor der Rechnung (teilweise nicht blind)
Nicht blind: Die Form W = 4p₁·p₂ + 4s₁s₂ q₁·q₂ folgt aus einer Zeile Algebra; dass die Verschiebung zweiter Ordnung eines Ising-Paares im Querfeld negativ und gerade in J
ist, ist Lehrbuchwissen. Erwartet: K1 erfüllt, K2 verfehlt (homogene Felder, kein Abstandsgesetz im Bestand), K3 verfehlt (Γ gesetzt). Erwartetes Urteil: trägt teilweise.
Blind: exakte Form von E₀(J), Abhängigkeit von ω, Impulsanteil, ob der Impuls- oder Energieteil in zweiter Ordnung einen gerichteten Rest hat.

## Seed-Liste
Kein Eintrag kann sinken (Ziel OP5 nicht auf der Liste). K1 würde σ aus H439 überflüssig machen (kein neues Bit nötig); Γ und ein Profil wären neue Zahlen bzw. Setzungen
(nicht übernommen).
