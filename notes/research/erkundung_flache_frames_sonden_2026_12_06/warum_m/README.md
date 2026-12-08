# Punkt 82 (Erkundung, ohne Vorab-Notiz): Warum „größtes m“?

Marc, Karte „Warum m: Regel herleiten“ (08.12.2026) nach Runde v5-r45. Skript `k_warum_m.py` → `k_warum_m_out.txt` (nutzt `../rm_strich_blind_h536/k768_rm_strich_blind_h536.py`); Gegenprobe Wolfram `k_warum_m_b.wl` → `k_warum_m_b_out.txt`.
Werkzeuge: Wolfram (Identität, exakt), Python (Läufe, Saat 536, 105 Treffer); Qiskit nicht nötig. Baut auf Punkt 75 (Kegel), H536 (R_m′) und Punkt 81 (Frame-Thread, PR #881: ein Takt ändert J um τ_k(w₀ − w_k)/4, die Regel „größtes J“ ist ein Vergleich der Zeilengewichte) auf.

## Befunde
1. **Exakt (Punkt 75 + Wolfram):** Unter S allein ist J(t) = a + R cos(2t − φ) mit R = √(b² + c²). Also ist **m = a − R = min_t J(t)**, die kleinste Zukunft von J unter dem freien Lauf, und a das Zeitmittel (unter S erhalten). „Größtes m“ heißt damit genau: **die Drehung wählen, die das schlechteste künftige J am größten macht** (Maximin). Das ist eine Umdeutung, keine Herleitung aus dem Lauf.
2. **Was die Wahl tatsächlich treibt (numerisch, 199 Takte unter R_m′):** Die Wahl nach m stimmt mit „kleinste Amplitude R“ in 62 % überein (am ersten Takt 82 %), mit „größtes Zeitmittel a“ nur in 24 % (erster Takt 19 %), mit „größtes J“ (H534) in 3,5 % (erster Takt 0 %). Vor dem Takt (J = 0) ist R ≈ 6 a (Median 0,0064 gegen 0,0010): der Zustand schwingt stark um ein kleines Mittel. R_m′ hebt a meist leicht (61 % der Takte) und ändert R in beide Richtungen.
3. **Läufe (Saat 536):** R_m′ 100 %, Median 2 Takte, ein Takt 48,6 %; **R_R′ (kleinste Amplitude unter den helfenden) gleich gut** (100 %, Median 2, ein Takt 48,6 %, höchstens 8); R_a′ (größtes Zeitmittel) 100 %, Median 2, aber ein Takt nur 22,9 %; zufällige helfende Drehung Median 4 (andere Zufallsfolge als H536, höchstens 16).

## Einordnung
- Hergeleitet: m = min_t J(t) unter S (exakt). Damit ist R_m′ die Maximin-Regel für J; das erklärt, warum sie den Pfeil hält, sobald m > 0 erreicht ist (Punkt 75).
- Nicht hergeleitet: dass der Lauf so wählt. Weder die Erhaltungsgröße a (größtes Mittel) noch das momentane J (H534) noch ein Energieprinzip gibt dieselbe Wahl; nahe kommt nur „kleinste Schwingung von J“ (Wahl wie R_m′ am ersten Takt in 82 %, gleiche Leistung). Beide Lesarten (Maximin, kleinste Schwingung) bleiben gesetzt.
- Gegenüber Punkt 81: „größtes J“ vergleicht nur Zeilengewichte am Takt (lokal, kurzsichtig); m und R sehen die ganze nächste Schwingung unter S. Der Unterschied ist Vorausschau über eine Periode π, nicht mehr.
- Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen, J beschränkt, kein Wert für Λ.
