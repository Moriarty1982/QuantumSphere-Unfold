# Ergebnis H597 (k870): T als negativer Frequenzzweig von D_θ

**Datum:** 14.12.2026. **Vorab:** `Vorab_H597_T_eigenes_Feld.md` (Commit 6693a088, vor der Rechnung).
**Urteil: nur umbenannt** (nach der Vorab-Regel: a nur bei einzelnen θ, a(0); d nicht erfüllt).
Modell: Claude Opus 5.5 (Claude-Code-Cloud-Thread), Denktiefe nicht dokumentiert. OP1 bleibt offen, Register v5.13.0 unverändert.

## Werkzeuge und Prüfungen

- `k870_test_h597.py` → `k870_out.txt` (Python, numpy/scipy; 𝕊-Produkt wie k253/k840): **14 PASS, 0 FAIL**.
  Lauf 1 hatte eine Prüfung „mit Bedingung bleibt E₁ indefinit“ mit falscher Erwartung (im Skript, nicht in der Vorab-Notiz);
  der Lauf zeigte E₁ ≡ 0, die Prüfung ist jetzt als Bericht dieses Werts geführt. Danach Nachtrag a (Spin-Lift) im selben Skript.
- `k870b_gegenprobe.wl` → `k870b_out.txt` (Wolfram, exakt, θ symbolisch, Wolfram-MCP): W1–W11 stimmen mit Python überein.
  Meldungen Symbol::undefined2 und Solve::svars sind dokumentiert, kein Wert betroffen.
- `k870_belege_teil_d.md`: 13 Fundstellen.
- Wahl der Werkzeuge: Wolfram für die Operator-Identitäten und die Eindeutigkeit, Python für Zweige, Zählungen und Energieformen.
  Qiskit und HDL-Vergleich sind nicht einschlägig.
- Frame: alles im Rechen-Frame der Feldgleichung D_θ (H318, Minkowski-Lesart x₀ = it). Die Zuordnung „negativer Zweig ↔ Dual-Frame T“ ist die
  geprüfte Lesart.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium |
|---|---|---|
| a | J_B = L8·C16 antikommutiert mit allen acht Einheiten von D_θ **nur bei θ = 0 und θ = π** (Gitter mit 721 Punkten). Exakt: {J_B, L(eᵢ)} = 0, [J_B, L(e_{i+8})] = 0, {J_B, L8} = 0, also {J_B, L(u_θ(eᵢ))} = 2 sin θ·J_B L(e_{i+8}) (Wolfram symbolisch). Bei θ = 0 ist J_B bis auf den Faktor die **einzige** Matrix, die mit allen Einheiten antikommutiert (Dimension 1). Dort bildet J_B den Zweig +\|k\| von H(k) = iΣk_jL_j auf −\|k\| ab (je 8-fach, 50 k). Für θ = 0 und π/6 zugleich gibt es keine solche Matrix. | **nur a(0)** |
| a, Nachtrag | Für jedes θ ist J_B(θ) = S(θ) J_B S(θ)ᵀ mit dem Spin-Lift S(θ) = exp(θG) (H247) die einzige antikommutierende Matrix (Dimension 1 bei allen sieben θ, exakt bei π/6, π/4, 2π/3). J_B(θ) liegt für θ ≠ 0 nicht im Spann von {1, J_B, X, J_L, C16} (Rest 1,1–2,0). | Bericht |
| b | A = K·J_B (bei θ = 0) bildet Lösungen (k, ω) auf Lösungen (−k, −ω) ab (Rest 7·10⁻¹⁵; Wolfram: J_B·conj(H(k))·J_B = −H(−k)). Die Bedingung F = J_B F̄ ist verträglich und halbiert die reellen Parameter des Paars (k, −k) von 64 auf 32. Mit ihr ist der Zweig −\|k\| bei −k das J_B-Bild des Zweigs +\|k\| bei k. | erfüllt (Bericht) |
| c | Das J_B-Bild einer Mode (mit t ↦ −t) ist eine Lösung der Frequenz −\|k\|. E₁ = ⟨F, HF⟩ kehrt das Vorzeichen, Q = ⟨F, F⟩ und E₂ bleiben. **Unter der Bedingung F = J_B F̄ ist E₁ identisch null** (Python 1,4·10⁻¹⁴, Wolfram exakt 0). | Bericht |
| d | Keine Fundstelle legt (i) die Energieform E₁ und (ii) ein komplexes Feld ohne Bedingung zusammen fest. E₁ steht nur als Setzung S2 in H270, die Wahl Dirac- gegen Laplace-artig ist in H288 ausdrücklich offen. H345 führt das Feld reell, H35/H170 trennen die Ladungskonjugation vom Dual-Frame. (iii) „T = negativer Zweig“ steht nirgends. | **nicht erfüllt** |
| e | Eine hermitesche Kopplung zwischen Mode und J_B-Bild gibt stets reelle Eigenwerte und nie einen Jordan-Block. Das gilt auch für massenartige Terme m·C16, m·X, m·J_L, m·J_B. Einen Jordan-Punkt gibt nur eine Krein-Kopplung [[ω, g], [−g, −ω]] bei g = ω (wie H74). | Bericht |

## Urteil nach der Vorab-Regel

a gilt nur bei θ = 0 (und π), d ist nicht erfüllt, also **nur umbenannt**.

## Was die Rechnung zeigt

1. **J_B ist die Ladungskonjugation der Feldgleichung, aber nur bei θ = 0.** Bei θ = 0 ist J_B sogar eindeutig die Matrix, die D_θ in
   seinen Gegen-Zweig dreht. Bei jedem anderen Winkel übernimmt das die mitgedrehte Fassung J_B(θ) = S(θ) J_B S(θ)ᵀ, und die ist kein
   Bestandsoperator. Am Winkel des Bestands (θ = 2δ, δ in der Nähe von 2/9, H247) ist der Frame-Tausch J_B also **nicht** die Abbildung
   zwischen den Zweigen. „T = J_B-Bild = negativer Zweig“ gilt nur, wenn man J_B mit dem Feld mitdreht. Das ist eine neue Wahl: Welcher
   J_B ist der Frame-Tausch, der feste oder der mitgedrehte?
2. **Der negative Zweig ist nur unabhängig, wenn das Feld komplex ohne Bedingung ist.** Mit der Bedingung F = J_B F̄ (Majorana-artig) ist er
   das Bild des positiven, wie in Variante 2 aus H78, und es gibt keine T-Quanten. Ohne Bedingung ist er ein eigener Freiheitsgrad (Variante 1).
   Der Bestand legt das nicht fest: H270 rechnet auf ℂ ⊗ 𝕊, H345 baut das Komplexe aus einem reellen Feld.
3. **Die Energie erster Ordnung trägt das Vorzeichen, ist aber selbst gewählt.** E₁ ist J_B-ungerade, E₂ und Q sind J_B-gerade. Mit der
   Bedingung ist E₁ identisch null. Als klassische Energie taugt E₁ dann nicht, wie bei einem klassischen Majorana-Feld. Die Wahl
   E₁ gegen E₂ ist die Wahl „Dirac-artig gegen Laplace-artig“ aus H288. Nach H436 T4 bräche eine J_B-ungerade Energie S1.
4. **Selbst mit T als negativem Zweig erreicht die Dynamik von D_θ den Deckel nicht.** Jede hermitesche Kopplung hält die Eigenwerte reell.
   Der Jordan-Punkt u² = 0 der Stelle (H559) braucht eine Krein-Kopplung. Eine solche Kopplung ist in einer hermiteschen Gleichung erster
   Ordnung nicht vorhanden. Der Weg „T aus D_θ“ würde das T-Vorzeichen also zur Wahl des Zweigs umbenennen und u² = 0 trotzdem offen lassen.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt, zwei Werkzeuge):**
  - Antikommutation nur bei θ = 0 und π.
  - Formel {J_B, L(u_θ)} = 2 sin θ·J_B L(e_{i+8}).
  - Eindeutigkeit von J_B(θ) = S(θ) J_B S(θ)ᵀ als Ladungskonjugation.
  - J_B bildet die Zweige aufeinander ab (θ = 0).
  - E₁ ist J_B-ungerade, E₂ und Q sind J_B-gerade.
  - E₁ ≡ 0 unter F = J_B F̄.
  - Hermitesche Kopplungen geben nie einen Jordan-Block.
- **Gesetzt (bleibt):**
  - Minkowski-Lesart x₀ = it (H318).
  - Die Energieform (E₁ oder E₂).
  - Komplexes Feld mit oder ohne Bedingung.
  - Fester oder mitgedrehter J_B als Frame-Tausch.
  - Das T-Vorzeichen (H77 Lesart B).
  - u² = 0.
- **Nachträglich:**
  - Der Nachtrag a (Spin-Lift).
  - In Teil d die Fundstellen 12 (S6) und 13 (H444).
  - In Teil d die Einordnung, dass S6 positive Frequenz bezüglich des G-Flusses meint, nicht bezüglich H(k).
  - Teil c, E₁ ≡ 0: Die Vorab-Notiz verlangte dazu nur einen Bericht, die falsche Erwartung stand nur im Skript.
- Nichts ist rückwärts bestimmt.

## Seed-Liste

**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Das T-Vorzeichen hat keine eigene Seed-Zeile. Es heißt jetzt „negativer Zweig von D_θ als
eigener Freiheitsgrad“ und braucht drei Wahlen: ein komplexes Feld ohne Bedingung, die Energie erster Ordnung und einen mitgedrehten J_B.

## Grenzen

- Nur die freie Gleichung D_θ, ohne Massenterm aus dem Bestand.
- Der Teil e ist ein Zwei-Moden-Modell.
- θ wurde auf sieben Werten und einem Gitter geprüft, exakt bei θ = 0 und symbolisch über die Formel aus W5.
- Die Suche in Teil d ging nach einer festen Liste mit zwei nachträglichen Fundstellen.

## Möglicher Folgetest

Ist der Frame-Tausch des Bestands der feste J_B oder der mit dem Feld mitgedrehte J_B(θ)? Prüfen ließe sich, ob die Bestandsrechnungen mit
J_B (H570, H577, H579) unter S(θ) gleich bleiben. Erst wenn der mitgedrehte J_B der Bestand ist, trägt die Lesart „T = negativer Zweig“ bei
jedem θ.
