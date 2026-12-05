# Vorab H458 · Was sagt die Feld-Lesart (t = 2) über die Mischung, und ist die Spannung zur Messung echt?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k688 (Python), Gegenprobe k688b (Wolfram). Ordner `feld_lesart_t2_h458/`.
Auftrag des Autors (Karte nach H457: „Feld-Lesart ernst nehmen (H458)“).

## Frage
H456/H457: Der Bestand schließt die Lesart „S8 liest im Re-Sektor das Feld“ nicht aus. Mit Zweig + folgt dann eindeutig t = 2
(Lage a(φ) = +88,87°, kein Z01). Die Strom-Lesart lässt t ∈ {0, 2}; t = 0 gibt Z01 (Register v5.10.0).
**Hypothese:** Die Feld-Lesart (t = 2) ist durch die gemessene Mischung ausgeschlossen, und zwar so, dass keine andere offene Wahl des
Bestands (Vorzeichen s, Kante edge, Zweigpartner s_b, Reihenfolge) sie retten kann. Dann ist die Spannung echt und die Feld-Lesart fällt
durch die Daten (rückwärts, keine Herleitung).

## Teile
- A: Mit derselben Maschine (k525 `full_model`, Zuordnungen aus H454) für t = 0, 1, 2 je mit s = ±1, edge = ±1 und beiden Zweigpartnern
  (s_b = ±1): sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, δ_CP, |U_e1|², J. Kontrolle: t = 0, s = +1, edge aus Z01 gibt das Register v5.10.0
  (sin²θ₁₂ 0,30405, sin²θ₁₃ 0,02180, sin²θ₂₃ 0,49449, |δ_CP| 101,5°).
- B: Abstand jeder Konfiguration zur Messung (globaler Fit wie im Register, NO; Werte und Fehler wie in H347 und im Register verwendet),
  je Größe in σ und gemeinsam als χ² (θ₁₂, θ₁₃, θ₂₃; δ_CP getrennt, weil schwach gemessen).
- C: Gibt es unter den t = 2-Konfigurationen eine, die innerhalb 3σ liegt? Wenn ja, welche Wahl rettet sie?
- D: Einordnung t = 1 (aus H456: Lage −151,13°, s_b = −1; mit s → −s äquivalent a + 180°).

## Kriterien
- K1: Kontrolle t = 0 reproduziert das Register (Abweichung < 1e-6).
- K2: Alle t = 2-Konfigurationen liegen in mindestens einer gut gemessenen Größe (θ₁₂ oder θ₁₃) ≥ 3σ neben der Messung.
- K3: Keine Kombination der übrigen offenen Wahlen (s, edge, s_b, Reihenfolge) bringt t = 2 unter 3σ in θ₁₂ und θ₁₃.

## Urteilsregel
- trägt: K1–K3 ⇒ Feld-Lesart durch Daten ausgeschlossen; t ∈ {0, 2} der Strom-Lesart wird durch Daten zu t = 0 (rückwärts bestimmt).
  Seed-Liste: B4 bleibt (Auswahl durch Daten senkt nichts), Vermerk „t = 2 durch Daten ausgeschlossen“.
- trägt teilweise: K1, K2 erfüllt, K3 nicht (eine Wahl rettet t = 2) ⇒ Spannung hängt an dieser Wahl; benennen.
- widerlegt: K2 nicht erfüllt (t = 2 mit den Daten verträglich) ⇒ Daten entscheiden die Lesart nicht; B4 hat dann zwei verträgliche Werte.
Seed-Eintrag, den der Test senken könnte: keiner (Datenauswahl ist „rückwärts bestimmt“); der Test prüft eine Spannung, keine Herleitung.

## Vorwissen geprüft
H347 (`rueckwaerts_seed_h347/`: a₀ rückwärts 28,33° ± 11,38°, s ↔ λ-Vorzeichen, Kante), H454 (12 Zuordnungen, 1 von 3 im Fenster), H456/H457
(t je Lesart, Lagen +88,87° / −151,13°), k525 (`abhaengigkeiten_modellgroessen_k525/k525_modell.py`, `full_model`), H431 (`b2_bahn_woerterbuch_h431/`,
Zweigpartner), Register v5.10.0 (`register_v5_10_0.json`).

## Blindheit
Weitgehend nicht blind: H454 zeigt schon, dass a₀ = 270° (≡ 90° mod 180°) weit außerhalb des rückwärts bestimmten Fensters liegt
(≈ 5 σ in a₀). Neu ist die volle Rechnung aller Observablen und ob eine andere offene Wahl t = 2 retten kann (K3).
