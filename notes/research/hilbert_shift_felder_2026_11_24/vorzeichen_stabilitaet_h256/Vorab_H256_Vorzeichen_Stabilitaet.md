# Vorab H256 (k473): Vorzeichen der θ₁₂-Störung aus der Stabilität (Gegenumlauf zum geladenen Sektor)

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc wählte nach der Bilanz in H255 „Prinzip fürs Vorzeichen suchen“ (02:23 MEZ).
Nummern H256/k473 gegen `origin/main` (cfe9730) geprüft. **Einstufung:** Teil B nicht blind (Vorzeichen von Hand vorab), R1–R3 blind.

## Vorwissen geprüft
- **H255/k472:** Knotenkopie-Regel F3: Störung = Strom allein auf der Kante (0,1) der Knotenkopie 2, Betrag √2 sin x; Fenster nur mit Vorzeichen
  P = −√2 sin x·j₀₁ (a = −30°). Die Orientierung O+ (L(e₈), H251) gibt +150°. Bilanz: Bit entsteht im Wörterbuch Kopie ↔ Kante.
- **H254/k471:** Umlauf U = j₀₁ + j₁₂ + j₀₂ fällt im Massenfit heraus; umlauffreie Kandidaten (W2Δ) liegen in G_anti.
- **H253/k470:** G_anti = ℤ₃-geladen und T-ungerade; Nabe = Elektron.
- **H222/H245:** Zweig der Daten, δ_e = π/12 − x + 2π/3 ≈ 132,7° (Vorzeichen hergeleitet aus √m ≥ 0, N̂ reell).
- **k290:** K-Terme mit positivem Vorfaktor sind nach unten beschränkt; Vorzeichen von c₂ dort frei.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser trifft zu.
- **Bilanz-Regel:** Die Bilanz nach H254/H255 ist gezogen (Ergebnis H255). Der Autor hat die Weggabel entschieden; dies ist der gewählte Ast.

## Von Hand vor der Rechnung (nicht blind)
- Geladener Sektor C = 1 + (ρ/√2)(e^{iδ_e}T + e^{−iδ_e}Tᵀ), T = ((0,0,1), (−1,0,0), (0,−1,0)). Sein T-ungerader Teil ist (ρ/√2)·sin δ_e·i(T − Tᵀ)
  = (ρ/√2)·sin δ_e·U: ein Umlauf mit dem Vorzeichen von sin δ_e.
- ⟨C, j_ab⟩ = Re Tr(C†j_ab) = √2·ρ·sin δ_e > 0 für jede Kante in der Orientierung von U (j₀₁, j₁₂, j₀₂).
- **Prinzip (Kandidat):** Die Störung geht in die Energie des geladenen Sektors als E = c·‖C + P‖² mit c > 0 ein (Norm, nach unten beschränkt).
  Bei festem Betrag |P| (aus F3) wählt das Minimum das Vorzeichen mit ⟨C, P⟩ < 0: Die Störung läuft gegen den Umlauf des geladenen Sektors.
- Für F3: P = s·√2 sin x·j₀₁, ⟨C, P⟩ = s·2ρ sin x sin δ_e. Minimum bei s = −1, also P = −√2 sin x·j₀₁, a = −30°: das Datenfenster.
- Für umlauffreie Kandidaten (W2Δ unter (d4)) ist ⟨C, P⟩ = 0: Das Prinzip wählt dort kein Vorzeichen. Es greift nur bei einem Einzelkantenstrom.

## Ansatz
Maschinerie k472/k471/k466 unverändert. C(ρ, δ_e) aus k370 (über `m.k370["C"]`). Neu nur das Auswahlprinzip ⟨C, P⟩ < 0 bzw. die Linie E(s) = ‖C + sP‖².

## Tests und Kriterien
- **B (nicht blind):** Das Prinzip wählt für F3 das Vorzeichen, das a = −30° gibt.
- **R1 (blind): nachgefittetes Vakuum.** Wird P angelegt und (ρ, δ_e) nachgefittet (Massen fest), bleibt ⟨C_fit, P⟩ < 0 für das gewählte Vorzeichen,
  und ‖C_fit + P‖² ist für das gewählte Vorzeichen kleiner als für das andere.
- **R2 (blind): Massenebene.** Dasselbe Prinzip mit M_e = C² (bzw. C C†) statt C wählt dasselbe Vorzeichen.
- **R3 (blind): Zweig.** Auf dem verworfenen Zweig (sin δ_e < 0, H222) würde das Prinzip das andere Vorzeichen wählen; berichtet wird, ob dann das
  Fenster verfehlt wird (Konsistenz: das Vorzeichen hängt am hergeleiteten Zweig, nicht an einer neuen Wahl).
- **R4 (Bericht):** Für alle Kandidaten aus H254/H255 (W1, W2Δ, F1, F3) unter (d4), O+, O−: ⟨C, P⟩ und welches Vorzeichen gewählt würde.
- **R5 (Bericht):** volles Modell mit dem gewählten Vorzeichen und der F3-Stärke (θ₁₃, θ₁₂, θ₂₃, δ_CP, m_ββ).

**Urteil (vorab):**
- **trägt:** B, R1 und R2 erfüllt. Dann folgt das Vorzeichen aus Stabilität (c > 0) und dem hergeleiteten Zweig sin δ_e > 0; die neue Setzung ist
  nur, dass P über ‖C + P‖² koppelt.
- **trägt teilweise:** B erfüllt, aber R1 oder R2 nicht.
- **widerlegt:** B nicht erfüllt.
- Schwäche, vorab benannt: Das Prinzip wählt das Vorzeichen über den Umlauf-Anteil von P, also gerade über den Teil, den der Massenfit als Verschiebung
  von δ_e aufnimmt. R1 prüft, ob die Auswahl das Nachfitten übersteht.

## Werkzeuge
Python `k473_test_h256.py` → `k473_out.txt`; Wolfram `k473b_gegenprobe.wl` → `k473b_out.txt` (exakt: ⟨C, j_ab⟩, ⟨C², j_ab⟩, Vorzeichenwahl in ρ, δ_e).
Qiskit und HDL-Vergleich nicht einschlägig.

## Gesetzt
Alles aus H246–H255, dazu F3 (Knotenkopie) als Stärke- und Lageregel. Neu: Kopplung der Störung über ‖C + P‖² mit c > 0. OP4 offen, φ Messzahl,
eingefrorene Vorhersagen unberührt.
