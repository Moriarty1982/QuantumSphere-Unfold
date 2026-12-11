# Vorab-Notiz H557 (k826): Legt die Wandkette fest, ob die Umkehr des Drehsinns (Bit H540) eine Umkehr der Reihenfolge ist?

Stand 11.12.2026, vor der Rechnung. **Überwiegend nicht blind** (siehe unten). Anlass: Auftrag des Autors („weiter“, Kandidat C der Karte
vom 11.12.2026). Bezug: OP1, OP4, H540, H546, H550, k776, k778, k787, k788. Nummern H557, k826 gegen `main` und offene PRs geprüft (frei).

## Frage
H546 ließ offen: Die Gleichsetzung „H540 = Teil ‚ein g‘ von B4“ braucht die Lesart, dass s ↦ −s die Umkehr der Faktor-Reihenfolge ist
(Anti-Automorphismus: Transposition F4 oder Konjugation ψ̄ F3) und kein Automorphismus (Ad(j), Ad(k)). k787 nennt die konjugierte Familie
nur „entgegengesetzte Sektorfolge“. Zeichnen die Objekte der Wandkette (Drehfamilie, Wandlösung, Paar-Pfadmodell aus k788, Ablesung V8)
eine der zwei Arten aus?

## Vorwissen geprüft
- **H546 (k815):** in E2 wirken F3, F4 einseitig (σ_rel wechselt), F1 = Ad(j), F2 = Ad(k) gemeinsam; auf den Sedenionen kehren C und J_B
  den Drehsinn als gemeinsame Operationen um. „Bestand entscheidet nicht.“
- **k787, k788:** konjugierte Familie τ₀ ↦ −τ₀; alle diskreten Identitäten gleich; Pfadmodell U_s(f) = |B₊⟩⟨B₊| + e^{isπf}|B₋⟩⟨B₋|;
  V8: P = (1 + s)/2.
- **H550 (k819):** s = σ_K·σ_τ, relative Orientierung von Algebra-Fluss und Ring-Geometrie. **H551 (k820):** Monodromie d(±π).
- **H549 (k818):** ruhender Vektor Kern(u_eff): s = +1 ∝ B₋, s = −1 ∝ B₊.
- Suche nach „Anti-Automorphismus“, „Reihenfolge“ in der Topologie-Spur: kein Vorbefund außer H546.

## Aufbau (sympy exakt, Gegenprobe Wolfram)
Wandalgebra wie k776. Operationen: F1 = Ad(j), F2 = Ad(k), F0 = Ad(i), F3 = Clifford-Konjugation ψ̄ (i, j, k ↦ −i, −j, −k mit Umkehr
der Reihenfolge), F4 = Transposition, F6 = Inverse (auf Gruppenelementen), F7 = komplexe Konjugation (nur im Paar-Pfadmodell).
Objekte: (O1) Drehfamilie d(sθ); (O2) Tiefen-Erzeuger u_eff(s) = j + s·i und Wandlösung ψ = d(sKℓ)·exp(ρ·u_eff(s))·ψ₀, mit s als
relativem Vorzeichen von Spiegel und Drehung bei festem Sinn von ρ und ℓ; (O3) Paarraum: Wirkung d ⊗ d auf span{CC, AA, …}, die
Ebene von B₋ und die komplexe Phase des Pfadmodells; (O4) Ablesung V8, P = (1 + s)/2.
- **Teil a.** Für jede Operation und jedes Objekt: bildet sie die Familie s auf −s ab, lässt sie s fest, oder führt sie heraus
  (zum Beispiel durch Umkehr der Tiefe)? Tabelle.
- **Teil b.** Menge Σ der Operationen, die s auf allen Objekten umkehren, auf denen sie definiert sind. Enthält Σ nur
  Anti-Automorphismen, nur Automorphismen oder beide?
- **Teil c (Bericht).** Wirkung der Operationen aus Σ in der Einbettung E2 (einseitig oder gemeinsam, aus H546 übernommen und
  nachgerechnet).

## Entscheidungskriterien (fest)
- **H557a:** Σ ist nicht leer.
- **H557b:** Σ enthält nur Operationen einer Art (nur Umkehrungen der Reihenfolge oder nur Automorphismen).
- **Urteil:** *trägt*, wenn a und b gelten (dann ist die Lesart aus H546 entschieden, in die eine oder andere Richtung). *Widerlegt*,
  wenn Σ beide Arten enthält (die Kette legt die Lesart nicht fest) oder leer ist.
- **Was nicht zählt:** eine nachträglich gewählte Teilmenge der Objekte oder Operationen; die Einbettung E2 selbst bleibt gesetzt.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind: Auf O1 kehren Ad(j), Ad(k) und die Transposition alle den Drehsinn um (j·i·j = −i, k·i·k = −i, iᵀ = −i). Auf O2 gibt
  Ad(j) j − s·i und die Transposition ebenfalls j − s·i. Also enthält Σ voraussichtlich beide Arten.
- Blind: die Wirkung auf O2 für Ad(k), Ad(i) und ψ̄ (dort dreht sich auch der Spiegel um), die Wirkung auf dem Paarraum (O3) und
  ob eine Art dort ausfällt.
- Erwartetes Urteil: widerlegt.

## Seed-Liste
Könnte bei „trägt“ mit Lesart Reihenfolge-Umkehr den Weg öffnen, das Bit B4 („ein g“) und H540 zusammenzulegen; fallen würde dadurch
allein noch nichts. Erwartet: Liste gleich.

## Frame und Versatz
Rahmenfreie Wandalgebra und Paarraum, keine Frame-Abbildung, kein Vergleich mit Messwerten.

## Grenzen
Pfadmodell aus k788 ist minimal und gesetzt; E2 gesetzt (H281); nur die genannten sieben Operationen.
