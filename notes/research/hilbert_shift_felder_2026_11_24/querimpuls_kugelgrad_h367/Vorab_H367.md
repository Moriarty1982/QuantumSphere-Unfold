# H367 · Bindet die Feldgleichung den Querimpuls an den Grad der Kugel?

02.12.2026, vor der Rechnung. Anlass: offene Frage aus H366 („ob die Feldgleichung selbst den Querimpuls und seine Einheit an einen Grad der Kugel bindet“), Auftrag des Autors „weitermachen, mit Wolfram rechnen“. Nummern H367, k595 (Wolfram, Hauptrechnung) und k595b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Abweichend von der üblichen Reihenfolge rechnet Wolfram die Hauptrechnung (Wunsch des Autors); Python prüft unabhängig mit der Tabelle des Repos (`qam/recipes/hs_tower.py`).

**Teilweise nicht blind.** Vor der Rechnung ist analytisch absehbar: Die Querterme iΓ_a mit a ≤ 7 bilden den Kern C = span{1, e₈} in die Richtungen ab, also C Γ_aΓ_b C = 0 für a ≠ b. Damit sieht der Austausch BB† auf dem Kern nur die Summe der Quadrate. Ebenfalls absehbar ist für drei antikommutierende Γ_a das Dirac-artige Spektrum {k², (k+2)²} auf der ganzen Faser. Blind sind: ob diese Erwartung für alle Tripel und beide Orientierungen gilt, wie B†B und A H² A auf den 14 Richtungen zerfallen und ob ein Port den Wert (k+1)² trägt.

## Vorwissen geprüft

H270 (Symbol H_θ(p) = Σ p_μ iΓ_μ, Γ_μ = L(u_θ(e_μ)), Γ₈ = L(e₈); {Γ_μ, Γ_ν} = −2δ), H288 (−G² = ¼ + 2C), H362 (Laplace-Moden der Hopf-Sphäre, −Δ = k(k+2)), H363/H364 (Kernmoden, Spin k/2), H365 (kubischer Dirac-Operator, Quadrat (k+1)², keine Herleitung aus dem Bestand), H366 (BB† = |p⊥|² C, b frei, Portabstand eins im Feld), Erkundung Spinpartner (D_a = 2σ·J_R + a, gleiche Zweigquadrate nur bei a = 1), H293 (Gerade gegen keine Gerade). Die OP5-Notizen betreffen räumliche Quellen, nicht dieses Symbol. Zurückgestellte Ideen I1–I8 gesichtet; I8 (Casimir-Brücke als Austauschterm) berührt die Frage, wird hier nicht vorausgesetzt.

## Bilanz vor dieser Runde (Regel nach zwei Runden „trägt teilweise“)

H360–H364 trugen je teilweise, H365 und H366 sind für die Kugelleiter widerlegt. Gesetzt blieben C1 (nur die Kernmoden zählen) und C2 (Fläche = Casimir). Gewandert ist die offene Wahl von „welcher Operator“ (H362–H365) zu „welche relative Einheit b“ (H366). Ziel k(k+2) ist selbst die gesetzte Casimir-Fläche; die Frage entsteht in der Zerlegung Kern/Richtungen aus H270. Der Autor hat die Weggabel auf einer Karte vorgelegt bekommen; H367 ist die empfohlene Option.

## Ansatz

Die Kugel S³ = SU(2) wird mit den linksinvarianten Feldern beschrieben. Auf Grad k trägt J_R den Spin k/2, J_L nur die Vielfachheit k+1. Quantisiert werden drei Querimpulse eines Tripels T = (a, b, c) ⊂ {1,…,7}: p_a → 2J_R,a (Einheitsradius, damit −Δ = 4J_R² = k(k+2)). Die übrigen vier Querimpulse sind null, p₈ bleibt eine Zahl. Operator auf ℂ¹⁶ ⊗ ℂ^{k+1}:

H_T(k, p₈) = Σ_{a∈T} iΓ_a ⊗ 2J_a + p₈ iΓ₈ ⊗ 1, θ = 0 (Kopienwechsel ist Konjugation mit exp(θG) und vertauscht mit C).

Geprüft für k = 0…6, alle 35 Tripel (7 Fano-Geraden, 28 andere), beide Orientierungen, p₈ ∈ {0, 1, 3, symbolisch}:

1. Spektrum von H_T².
2. Kernkompression C H_T² C und Austausch BB† mit B = C H_T A, A = 1 − C.
3. B†B und A H_T² A auf den 14 Richtungen (Ränge, Spektren).
4. Kontrolle: kommutierende Impulse (c-Zahlen mit |p⊥|² = k(k+2)) geben H366 zurück.

## Kriterien

- **Trägt:** Für alle k ≥ 1 liefert H_T ohne weitere Wahl auf einem nativen Port die Laplace-Zahl k(k+2) und auf dem anderen nativen Port (k+1)², mit relativer Einheit aus dem Kommutator (kein freies b), unabhängig vom Tripel oder mit nativ ausgezeichnetem Tripel.
- **Trägt teilweise:** Die relative Einheit ist nativ fest und ein nativer Port (Kern) trägt für alle k genau k(k+2), aber (k+1)² braucht eine Zusatzverschiebung, oder die Wahl des Tripels (Gerade/keine Gerade) ist eine Setzung.
- **Widerlegt:** Kernkompression oder Austausch hängen von p₈, der Orientierung oder einer freien Skala ab, oder geben nicht k(k+2) für alle k.

Kontrollen: k = 0 (Kern 0); Gerade gegen keine Gerade; Orientierung; J_L statt J_R; p₈-Unabhängigkeit von BB†.

**Seed-Liste:** Der Test könnte bei „trägt“ in S2 den Teil C2 (Fläche = Casimir) tragen, damit Z1 nur an C1 hängen. Bei „trägt teilweise“ bleibt die Zahl gleich. Kein Parameter wird an β angepasst.
