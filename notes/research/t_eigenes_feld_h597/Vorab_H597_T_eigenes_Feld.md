# Vorab H597 (k870): Ist T in der Feldgleichung D_θ ein eigener Freiheitsgrad, der negative Frequenzzweig?

Stand 14.12.2026, vor der Rechnung festgeschrieben. Auftrag des Autors: Karte „T als eigenes Feld begründen“ (Folgetest aus H596, OP1).
Modell: Claude Opus 5.5 (Claude-Code-Cloud-Thread). Nummern H597, k870 gegen `origin/main` und offene PRs geprüft (frei, keine offenen PRs).

## Gegenstand

H596: J_B kehrt die Wirkung um (L_T = −L_M), nicht die Energie eines Feldzustands. Negative T-Energie braucht T als eigenen
Freiheitsgrad (Variante 1, H78); 0 von 13 Bestandsstellen legen das fest. H597 sucht den Grund nicht in der Maxwell-Lesart (zweite
Ordnung), sondern in der Feldgleichung erster Ordnung des Bestands, D_θ = ∂₀ + Σᵢ L(u_θ(eᵢ))∂ᵢ + L(e₈)∂₈ auf 𝕊
(k452, H247, H318; u_θ(eᵢ) = cos θ·eᵢ + sin θ·e_{i+8}). In der Minkowski-Lesart x₀ = it (H318 K2) ist das eine Dirac-artige Gleichung
i∂_t F = H F mit H(k) = i Σ_j k_j L_j (L_j die acht Einheiten), H(k)² = |k|², Eigenwerte ±|k| je achtfach. Eine Gleichung erster
Ordnung hat von selbst einen negativen Frequenzzweig.

## Hypothese H597

T ist der negative Frequenzzweig von D_θ: J_B = L8·C16 (C16 = diag(1⁸, −1⁸), k840) antikommutiert mit allen acht Einheiten, bildet
also den Zweig +|k| auf −|k| ab, und dieser Zweig ist ein unabhängiger Freiheitsgrad mit negativer Energie (erste-Ordnung-Energie
E₁ = ⟨F, H F⟩). Dann wäre „T als eigenes Feld mit negativer Energie“ aus D_θ hergeleitet.

## Erwartung von Hand (nicht blind für θ = 0)

Bei θ = 0: L(eᵢ), i < 8, erhalten die Hälften (vertauschen mit C16), L8 tauscht sie (antikommutiert mit C16); L8 antikommutiert
mit L(eᵢ) (Clifford, H318 A). Daraus J_B L(eᵢ) J_B = −L(eᵢ), J_B L8 J_B = −L8. Für θ ≠ 0 enthält L(u_θ) den Anteil L(e_{i+8});
ob J_B damit antikommutiert, weiß ich nicht (in 𝕊 gilt Clifford nicht allgemein). Dann ist K·J_B (K komplexe Konjugation) eine
antilineare Symmetrie von D_θ (Ladungskonjugation), und die Bedingung F = J_B F̄ (Majorana-artig) ist verträglich. Mit ihr ist der
negative Zweig das Bild des positiven (Variante 2, keine T-Quanten), ohne sie unabhängig (Variante 1). Die Energie E₁ ist J_B-ungerade,
die Energie zweiter Ordnung E₂ = ½(|∂_tF|² + |∇F|²) (aus D̄D = □) J_B-gerade. Ich erwarte: a bei θ = 0 sicher, sonst offen; d nicht
erfüllt (der Bestand legt weder die Energieform noch die Unabhängigkeit fest).

## Teile und Kriterien

- **a (Antikommutation, exakt):** Für θ ∈ {0, π/12, π/6, π/4, π/3, 0,7, 2π/3} und alle acht Einheiten: {J_B, L_j} = 0? Ebenso für die
  übrigen Klein-Elemente X = R8·C16, J_L = L8⁻¹R8 und C16 zum Vergleich. Wenn ja: J_B bildet den Eigenraum +|k| von H(k) auf −|k|
  ab (Dimension 8 je Zweig) für 50 zufällige k. Python (numpy) und Wolfram (exakt, symbolisches θ).
  **a erfüllt**, wenn die Antikommutation für alle θ gilt; **a(0)**, wenn nur bei θ = 0 (bzw. einzelnen θ).
- **b (Ladungskonjugation):** A = K·J_B bildet Lösungen auf Lösungen ab (Rest ≤ 10⁻¹² an zufälligen ebenen Wellen); F = J_B F̄ ist
  verträglich (J_B reell, J_B² = 1). Bericht, ob der negative Zweig mit dieser Bedingung festgelegt ist (Zählung der freien reellen
  Parameter je k: 16 ohne, 8 mit Bedingung).
- **c (Energieformen):** Für eine Mode F₊ (ω = +|k|) und ihr Bild J_B F₊(−t): E₁ kehrt das Vorzeichen, E₂ und die Ladung Q = ⟨F, F⟩
  bleiben. Unter der Bedingung aus b: Vorzeichen von E₁ für ein Feld aus einer Mode und ihrem Bild.
- **d (Bestand):** Legt eine Bestandsaussage fest, (i) welche Energieform das Feld von D_θ hat (E₁ oder E₂/Ladung), (ii) ob F komplex
  ohne Bedingung oder mit einer Realitäts-/Majorana-Bedingung zu führen ist, (iii) dass T der negative Zweig ist? Feste Suchliste:
  H318, k452, H247, H270, H288, H345, H35 (Ladungskonjugation = Zeitumkehr-Anteil), H401, H436, S1 (Seed-Liste), r07 (artqft, Wick).
  **d erfüllt**, wenn mindestens eine Stelle (i) auf E₁ und (ii) auf „ohne Bedingung“ festlegt.
- **e (Deckel, Bericht):** Kopplung V zwischen einer Mode und ihrem J_B-Bild: (i) V hermitesch bezüglich ⟨·,·⟩ (wie jeder Massenterm
  einer hermiteschen Gleichung) → Eigenwerte reell, Jordan-Block möglich? (ii) V J_B-selbstadjungiert (Krein) → Jordan-Punkt wie H74?
  Erwartung: (i) nie, (ii) ja.

## Urteilsregel

- **trägt:** a erfüllt und d erfüllt (T als unabhängiger negativer Zweig mit E₁ aus dem Bestand); dann fällt die Setzung
  „T-Vorzeichen (H77 Lesart B)“.
- **trägt teilweise:** a erfüllt, d nicht: J_B ist die Ladungskonjugation von D_θ und T der negative Zweig als Struktur der
  Feldgleichung, die Wahl (Energieform E₁/E₂, Bedingung ja/nein) bleibt gesetzt.
- **nur umbenannt:** nur a(0) (Antikommutation nur bei einzelnen θ), d nicht.
- **widerlegt:** Antikommutation bei keinem θ.

## Seed-Liste

Das T-Vorzeichen hat keine eigene Seed-Zeile (H596). Die Zahl kann nicht sinken; im besten Fall fällt eine ungezählte Setzung.
Eintrag u² = 0 und Deckel (S-Zeilen der Stelle) könnte nur über e berührt werden, nicht senken.

## Werkzeuge

Python (numpy, 𝕊-Produkt wie k253/k840) → `k870_test_h597.py`, `k870_out.txt`; Wolfram (exakt, θ symbolisch) → `k870b_gegenprobe.wl`,
`k870b_out.txt`; Belege d → `k870_belege_teil_d.md`. Frame: alles im Rechen-Frame von D_θ (Feldgleichung, H318), J_B als Operator auf 𝕊;
keine Abbildung zwischen Frames nötig, die Zuordnung „negativer Zweig ↔ Dual-Frame T“ ist die geprüfte Lesart.
