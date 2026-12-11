# Vorab-Notiz H551: Wie wirkt die Monodromie der Wand auf den Zustand?

**Stand:** 11.12.2026, vor der Rechnung festgelegt. **Überwiegend nicht blind:** Die Teile a und b sind vor der Rechnung im Kopf überschlagen
(Erwartungen unten); offen sind die vollständigen Tabellen und Teil c. Anlass: Wahl des Autors „A + C testen, dann Runde“ auf der Entscheidungskarte
vom 11.12.2026. Nummern: H551, k820 (gegen `origin/main` nach PR #912 geprüft). Modell für Hypothese, Kriterium und Urteil: Claude Fable 5.2;
Ausführung der Rechnung: kleines Modell und Wolfram.

## Frage
Der Bestand führt zwei Fassungen der Monodromie nebeneinander: „Blattvertauschung = Konjugation mit k“ (k776 P2) und „Monodromie = Ad_d(π)“
(k777 P6, k787 P1). H547 hat vermerkt, dass sie sich unterscheiden; H549 fand, dass sie als Wirkung auf den ruhenden Vektor verschiedene
Schließungen geben (mit k und s = +1 nur k ungerade). Welche Wirkung auf den Zustand ist die der Kette, und trennt sie dann k = 3 von k = 4?

## Vorwissen geprüft
- **k776:** i = [[0,1],[−1,0]], j = diag(1,−1), k = j·i; e± = ½(1 ± j); P2: k·e₊·k⁻¹ = e₋; P3: Ad_d(θ) dreht die (j,k)-Ebene; P5: auf dem Dublett
  b_S ↦ −b_S, b_C fest.
- **k777 P6, k785 Q2:** nach einem Umlauf ist die Spiegelrichtung −j = d(π)·j·d(π)⁻¹ = k·j·k; nur für j geprüft.
- **k778:** Paarraum mit Basis CC, AA; Monodromie = Austausch CC ↔ AA (σ_x im Paarraum), diag(+1, −1) auf B± = (CC ± AA)/√2; Strang-Vektoren
  C = (1,1)/√2, A = (1,−1)/√2; Identifikation I1 (Blatt e₊ = CC) ist Benennung.
- **k781, k788:** Halbverschiebung, B₋-Eigenphase π; Pfadmodell U_s(f) = |B₊⟩⟨B₊| + e^{isπf}|B₋⟩⟨B₋|, U_s(1) = X.
- **H547:** Zustandswirkung nicht eindeutig (J_B gegen d(π) = −L8 auf dem Kern). **H549:** Tabelle der Vektor-Schließungen; Strang-Raum und Paarraum
  dort als ein ℝ² behandelt (Einschränkung der Ergebnis-Notiz).
- Kein Test im Bestand leitet die Paarraum-Monodromie aus einer Wirkung auf die Stränge her.

## Aufbau (Skript k820, Gegenprobe k820b in Wolfram)
Kandidaten für die Wirkung eines Umlaufs der Klasse 1 auf einen Strang: X ∈ {k, d(π), d(−π), j, i, −1·jeweils}.
- **a.** Für jeden Kandidaten: adjungierte Wirkung auf (i, j, k) und auf e±; induzierte Wirkung X⊗X auf dem Paarraum span{CC, AA} (C, A wie k778).
  Welche Kandidaten geben (1) j ↦ −j, (2) e₊ ↔ e₋, (3) CC ↔ AA im Paarraum, (4) sind als Endpunkt der stetigen Drehung Ad_d(θ), θ: 0 → π,
  erreichbar (eindeutiger Lift d(θ))?
- **b.** Mit den Kandidaten, die (1) bis (4) erfüllen: Transport des ruhenden Strangs ψ₀ ∈ Kern(j + s·i), des Strahls und des zugehörigen
  Paarzustands ψ₀⊗ψ₀ sowie von B± längs der geschlossenen Lichtlinie, T = X·d(2πk) bzw. (X⊗X)·(d⊗d)(2πk), für k = 1…8, s = ±1; Rückkehr nach
  1, 2, 4 Umläufen.
- **c.** Familien unter der Monodromie: Ad_X(j + s·i) für die Kandidaten aus b; bleibt der Drehsinn i fest (Ad_X i = +i) oder kehrt er um?
  Welcher Paarzustand ruht in Familie s (AA oder CC), und sind B± Überlagerungen beider Familien?

## Frame und Versatz
Rahmenfreie Wandalgebra (Strang- und Paarraum); kein Werkzeug mit Frame-Bezug, keine Übersetzung. Das m_W-Fenster geht in kein Kriterium ein.

## Hypothesen und Kriterien
- **H551a (Eindeutigkeit):** Die Paarraum-Monodromie σ_x des Bestands wird von der stetigen Strang-Wirkung d(±π) induziert; k als Strang-Wirkung
  induziert auf dem Paarraum die Einheit und ist nicht stetig erreichbar. Erfüllt, wenn unter den Kandidaten genau die Klasse d(±π) (bis auf Vorzeichen)
  alle vier Bedingungen (1) bis (4) erfüllt. Erwartung: erfüllt; j erfüllt (1) bis (3), aber nicht (4).
- **H551b (Auswahl):** Mit dieser Wirkung schließt die Rückkehr eines ruhenden Zustands k = 3 aus und lässt k = 4 zu. Erwartung: nicht erfüllt
  (Paarzustände sehen d(2πk)⊗d(2πk) = 1 für jedes k; der Strang-Vektor hat Ordnung 4 für jedes k).
- **H551c (Drehsinn):** Die Wirkung aus a lässt i fest; der Drehsinn s ist um den Verzweigungskreis eindeutig, wenn man die Spiegelrichtung
  mitführt (j ↦ −j). Erfüllt, wenn Ad_X i = +i und Ad_X(j + s·i) = (−j) + s·i.
- **Kontrolle V0:** d(π)⁴ = 1, d(π)² = −1; C, A Eigenvektoren von k zu ±1; σ_x im Paarraum hat B± als Eigenvektoren zu ±1; Reste exakt 0.
- **Urteil:** trägt = a und b erfüllt; trägt teilweise = a erfüllt, b nicht (Zustandswirkung geklärt, keine Auswahl von k); widerlegt = a nicht erfüllt.

## Folge, vorab festgelegt
- Trägt teilweise: Der Befund aus H549 („mit der Blattvertauschung k ungerade“) wird als Folge der falschen Zustandswirkung eingeordnet
  (Präzisierung zu H549, neue Notiz, append-only); k = 4 bleibt vom Fenster gewählt.
- Widerlegt: Die zwei Fassungen bleiben unversöhnt; als offene Stelle der Kette vermerkt.
- **Seed-Liste:** kein Eintrag kann fallen. OP1 bleibt offen.
