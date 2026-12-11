# Vorab H570 (k840): Trägt der neu entworfene Heisenberg-Kompensator (Mittelung über die Klein-Gruppe, Abschluss statt Potential)?

11.12.2026, vor der Rechnung. Entwurf: `Entwurf_Kompensator_neu.md` (Abschnitt 4, Setzungen D1–D3). Hypothese, Kriterium und Urteil:
Fable 5.2. Nummern H570/k840 nach Prüfung gegen `origin/main` und alle offenen Zweige (H565 Band, H566 Shtuka, H567–H569 belegt
bzw. Puffer laut Koordination).

## Hypothese
Der Heisenberg-Kompensator ist die Mittelung über die Klein-Gruppe 𝒦 = {1, J_B = L8·C, X = R8·C, J_L = L8⁻¹R8}. Mit der
Abschlussgleichung des Bestands (R_C = 0 ⇔ [𝓜₁₆, P̂] = 0), 𝓜₁₆ in der Gruppenalgebra von 𝒦 und P̂ = Strahl des Zustands gilt:
(a) alle Kompensator-Objekte des Bestands sind Summen der vier Charakter-Projektoren;
(b) auf dem Kern ist Abschluss genau ±45° (K = ⅔), der Defekt ist ein Normquadrat, ohne λ_H, α₀ und ohne Kanalwahl;
(c) derselbe Abschluss ist mit dem Seed-Zustand auf den Richtungen und in den Kernwörtern verträglich.

## Vorwissen geprüft
- H386–H392 (`hilbert_shift_felder_2026_11_24/z2_frame_tausch_h386/` bis `kernblock_z2_h392/`): Z2 = S1 + Vorzeichen; Kanal offen;
  Klein-Gruppe und gemeinsamer Fixstrahl bei 45° (H389); keine Symmetrie wählt (H390); D4 auf dem Kernblock (H392).
- H387: ausintegriertes 𝓗_C mit Strafe λ_H; die Bestandsform Λ[𝓜₁₆, P̂] wurde dort als fester Hintergrund behandelt und **nicht** mit
  P̂ = Zustandsstrahl ausgewertet. Das ist der neue Schritt.
- H416: invariante Funktionale trennen Bildpaare nicht; ein Prinzip, das wählt, muss die verbindende Symmetrie brechen, und der Bruch ist
  die Setzung. Hier ist der Bruch D2/D3 und wird als Setzung geführt.
- H293/H295 (`lage_generationen_h293/`, `lage_vertraeglich_h295/`): Prüfgleichung, Rest² = cos² 6δ; Kernwörter (G) ab Grad 3, (N) ab Grad 6.
- H297 (r83), H311, H312, H359, H547, H551, H564: Rollen des HC; nichts davon wertet den Abschluss am Zustandsstrahl aus.
- v470/10 Z. 1958–1966, 2038–2070, 2255–2334; v470/12 Z. 250–278, 608–624: 𝓗_C, P̂_{C₇}, 𝓜₁₆. Der Rang von P̂ ist nicht angegeben.

## Frames und Werkzeuge
Gerechnet wird auf 𝕊 = ℝ¹⁶ mit reellen Matrizen (Konstruktion wie k616/k617, Felder wie k510), frame-unabhängige Operatoren; J_B ist
der Frame-Tausch M ↔ T (Konvention F), kein Vergleich von Größen verschiedener Frames. Python (numpy, exakte Brüche wo möglich) als
Hauptrechnung k840, Wolfram exakt als Gegenprobe k840b. Qiskit nicht nötig (keine Schaltung).

## Seed-Liste
Betroffen: Z2 (K = ⅔). Der Eintrag fiele nur, wenn D2 und D3 aus dem Bestand folgten. Erwartung: Zahl gleich; D2 ist neu gesetzt.

## Teile und Erwartungen
**Teil A (nicht blind, exakt; Erwartung auf Papier):**
- A1: 𝒦 ist Klein-Gruppe; Charakter-Projektoren e₊₊, e₋₊, e₊₋, e₋₋ mit Rängen 1, 1, 7, 7; ½(1 + J_B) = e₊₊ + e₊₋, ½(1 + X) = e₊₊ + e₋₋,
  ½(1 + J_L) = e₊₊ + e₋₊; e₊₊ = 45°-Strahl des Kerns.
- A2: Defekt D_a(ψ) = Σ a_g(|ψ|⁴ − ⟨ψ, gψ⟩²) = Σ a_g‖[g, P_ψ]‖²/2. Auf dem Kern D = (a_B + a_X)·cos² 2θ; Nullstellen ±45°; für 1000
  zufällige a ≥ 0 liegt das Minimum bei ±45° (oder flach bei a_B = a_X = 0), nie ein Maximum.
- A3: 𝒦_t = e^{tG}𝒦e^{−tG}: J_L fest; die Kern-Abschlussmenge ist für t ∈ (2π/3)ℤ dieselbe; auf den Richtungen verschiebt sie sich.
- A4: Kontrolle: mit C allein statt J_B läge der Abschluss bei 0°/90° (K = ⅓); mit P̂ = ganzer Kern ist [g, P̂] = 0 für alle g (leer).

**Teil B (Felder aus k510 unverändert; Erwartung notiert, daher nicht blind):**
- B1: Defekte der Generationsfelder d_k(δ) = cos²(2δ + 2πk/3) (unabhängig von n_k und Lage), 16·Π d_k = cos² 6δ = Rest² der Prüfgleichung
  in den reinen Lagen (N), (G). Am Im-Baum δ = π/12 ist genau ein Feld geschlossen, am Re-Baum δ = π/6 keines.
- B2: In den Zwischenlagen (H293 T4, Winkel χ) gilt die Gleichheit nicht (Rest ≥ |sin 2χ|, Produkt unverändert).

**Teil C (blind):**
- C1: Kernwörter des Seeds. Für (G) Grad 2 und 3, für (N) Grad 2 bis 6 alle Produkte der U_k (alle Klammerungen bis Grad 4, links
  genormte darüber): Kernanteil, Winkel im Kern, Defekt gegen J_B, am Baum δ = π/12 und bei δ = π/12 − φ. Frage: sind die Kernwörter der
  Datenlage (N) am Baum geschlossen (±45°)?
- C2: Gemeinsamer Abschluss. Gibt es ein t, für das alle drei U_k gegen 𝒦_t geschlossen sind, oder kopienweise t_k = t₀ + 4πk/3 (jede
  Kopie ihr eigener Kompensator)? Bei welchen δ?
- C3: Katalog. Nennt der Bestand einen Rang oder eine Spur für P̂_{C₇}, die D2 (Strahl) widerspricht oder stützt?

## Entscheidungskriterium
- **trägt:** A vollständig exakt, und C1: die Kernwörter der Lage (N) sind am Baum geschlossen, und C3 widerspricht D2 nicht.
  Dann ist der Abschluss ein Prinzip, das Kern (Z2) und Seed-Phase zugleich trifft.
- **trägt teilweise:** A vollständig exakt, C3 widerspricht nicht, aber C1/C2 zeigen keinen Abschluss des Seeds jenseits des Massen-Kerns.
  Dann ist der Entwurf eine Vereinheitlichung der Definition, und Z2 ist umgeschrieben auf D2 (Seed-Zahl gleich).
- **widerlegt:** ein Punkt von A scheitert, oder C3 zeigt, dass der Bestand P̂ mit einem Rang festlegt, der D2 ausschließt.

Zufall: In C1 gibt es je Wort vier geschlossene Winkel auf 360°; ein Treffer auf 1° genau hat für ein einzelnes Wort die Wahrscheinlichkeit
≈ 2 %. Gezählt werden alle geprüften Wörter; Treffer nur bei exaktem Abschluss (Rest < 10⁻¹²) und nur, wenn sie eine ganze Grad-Klasse
betreffen.
