# Ergebnis H549 (k818): Kein Grund im Bestand für k = 4; die Zustands-Schließung wählt mit der Blattvertauschung sogar k ungerade

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H549_Auswahl_k_gleich_4.md` (Commit 5bdf069f, vor der Rechnung, unverändert).
Rechnung `k818_test_h549.py` → `k818_out.txt` (Python, 21 von 21 Kontrollen bestanden), Gegenprobe von V0 und Teil b (k = 3, 4)
`k817b_k818b_gegenprobe.wl` → `k817b_k818b_out.txt` (Wolfram, stimmt überein). Rechnung Claude Sonnet (Subagent); Hypothese, Kriterium, Gegenprobe
und Urteil Claude Fable 5.2. Freier Arbeitsspeicher 15 GB.

## Urteil: widerlegt
H549a nicht erfüllt, H549b nicht erfüllt. k = 4 bleibt vom m_W-Fenster gewählt (rückwärts bestimmt).

## Ergebnis
**Teil a (Grundbereich).** Konvention k791: z₁ = cos χ·e^{iξ₁}, z₂ = sin χ·e^{iξ₂}, β = sin χ; Ringkern = Faser über ∞ = {z₂ = 0}
(`k791_faserphase_meridianrate.py:19–21`), nur der Ring ist verzweigt (`k780_hopf_band_r_p3.py:31–35`). Der Tausch z₁ ↔ z₂ ist eine Isometrie, bildet
die Schicht χ auf 90° − χ ab, den Ringkern aber auf die unverzweigte Faser über 0 und die Naht (Meridian, k786) auf eine Longitude. Er lässt die
Daten der Kette nicht fest. Der Grundbereich χ ≤ 45° ist damit eine Wahl, keine Folge einer Symmetrie. Die Bilder β′ = √(1 − β_k²) liegen nicht auf
der Leiter (kleinste Abstände 6,3·10⁻³; 5,7·10⁻³; 1,2·10⁻³; 1,4·10⁻³ für k = 3…6, Nullmodell-Anteile 0,89; 0,87; 0,52; 0,56: unauffällig).

**Teil b (Zustands-Schließung).** Kern von u_eff: s = +1: ψ₀ ∝ (−1, 1) = B₋-Richtung; s = −1: ψ₀ ∝ (1, 1) = B₊-Richtung. d(2πk) = (−1)^k.

| s | Monodromie | Vektor kehrt auf der Basis zurück für | auf dem Blatt (zwei Umläufe) |
|---|---|---|---|
| +1 | ohne | k gerade | immer |
| +1 | M₁ = k (Blattvertauschung) | **k ungerade** | immer |
| +1 | M₂ = d(π) | nie (ψ₀ ↦ ±B₊, senkrecht) | nie (Faktor −1) |
| −1 | ohne | k gerade | immer |
| −1 | M₁ | k gerade | immer |
| −1 | M₂ | nie | nie (Faktor −1) |

Keine der zwei Monodromie-Lesarten des Bestands schließt k = 3 aus und lässt k = 4 zu. Mit M₁ und s = +1 gilt das Umgekehrte: k = 3 kehrt als
Vektor zurück, k = 4 nur bis auf das Vorzeichen. Ohne Monodromie wäre k gerade verlangt, aber die Lichtlinie umläuft den Verzweigungskreis einmal
(k780 P1), eine Schließung ohne Monodromie ist nicht die der Kette. Auf dem Blatt trennt nichts.

**Teil c.** β₁ = 3,124 und β₂ = 1,219 sind durch β = sin χ ≤ 1 ausgeschlossen (bekannt); ab k = 3 ist jede Sprosse geometrisch möglich.

## Lesart
- **Hergeleitet (exakt):** Die Tabelle; der ruhende Strahl der Familie s liegt in der B₋-Richtung (s = +1) bzw. B₊-Richtung (s = −1); der Tausch
  z₁ ↔ z₂ ist keine Symmetrie der Verzweigungsdaten.
- **Befund gegen die Kette in der Zustands-Lesart (wie vorab festgelegt berichtet):** Liest man die Blattvertauschung k als Wirkung auf den ruhenden
  Vektor und verlangt strikte Eindeutigkeit auf der Basis, dann passt s = +1 zu ungeradem k (k = 3: β = 0,7575) und k = 4 zu s = −1 (β = 0,4587).
  Keines der zwei Paare liegt im m_W-Fenster. Die Kette entgeht dem nur, weil sie die Schließung für die Spiegelrichtung (adjungiert, mod 2π) bzw.
  auf dem Blatt (mod π) fordert, nicht für den Vektor auf der Basis. Bis auf das Vorzeichen (Strahl) schließt jedes k.
- **Einschränkung:** Die Rechnung behandelt den Strang-Raum der Wandalgebra und den Paarraum (CC, AA) aus k778 als denselben ℝ². Diese
  Gleichsetzung ist die Identifikation I1 (k778:17–18), keine Herleitung. H547 hatte schon vermerkt, dass k776 P2 (Konjugation mit k) und k787 P1
  (Ad_d(π)) als Zustandswirkung verschieden sind; die Tabelle zeigt, dass sie auch verschiedene Schließungen geben.
- **Gesetzt bleibt:** die Auswahl von k. Die Regel aus H354 (iii-b) (kleinste Lösung mit β ≤ 1/√2) bleibt eine nach Sicht der Zahl formulierte Wahl.
  Auch nach einem Ausschluss von k = 3 bliebe k = 4 gegen 5, 6, … zu wählen.

## Kontrollen und Grenzen
Frame und Versatz: rahmenfreie Wandalgebra; keine Übersetzung, das Urteil hängt an keiner Frame-Abbildung. Das Fenster ging in kein Kriterium ein.
Grenzen: Leiter-Vergleich in Teil a mit w ≤ 3, k′ ≤ 40 und fünf r-Werten; exakte Ungleichheit β′ ≠ Leiterwert stützt sich auf die Transzendenz von c
(Gelfond–Schneider, Literatur; der Bestand hat nur die Irrationalität). Eine Kontrolle im Skript („M = σ_x auf (CC, AA)“) ist fest auf wahr gesetzt
und prüft nichts.

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. OP1 offen.
- Offene Präzisierung für eine künftige Runde: Welche Zustandswirkung hat die Monodromie (k oder d(π)), und in welchem Raum? Bis dahin ist „Schließung
  der Spiegelrichtung“ die einzige Fassung, unter der die Kette k = 4 mit s = +1 zulässt.
- Noch nicht in einer Companion-Runde (v5-r79).
