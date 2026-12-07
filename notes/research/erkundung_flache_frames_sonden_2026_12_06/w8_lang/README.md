# Punkt 62: W₈ in allgemeinen Nullteiler-Wörtern (Erkundung)

Teil der Erkundung „Frames im flachen Vier-Sektoren-Bild“, Text in `../Aufbau_Erkundung.md`, Punkt 62.

`k_w8_lang.py` sucht vollständig nach Wörtern aus den 336 Nullteiler-Vierteldrehungen Q_L(ẑ)^{±1}, Q_R(ẑ)^{±1}, die exakt W₈ oder W₈⁻¹ ergeben
(Mitte-Treffen: A·B = T ⇔ B = A⁻¹T, Hash v₁ᵀBv₂ der 37,9 Mio. Wörter der Länge 3, Prüfung jedes Kandidaten als volle Matrix).

- `python3 k_w8_lang.py` → `k_w8_lang_out.txt`: Länge 5 und 6.
- `python3 k_w8_lang.py kontrolle` → `k_w8_lang_kontrolle_out.txt`: dieselbe Suche findet W₉ und W₁ bei Länge 6.
- `python3 k_w8_lang.py k6` → `k_w8_lang_k6_out.txt`: Kontrolle der symmetrie-reduzierten Suche (Ziele W₉ … W₁₅ und Inverse).
- `python3 k_w8_lang.py l7 0 120` → `k_w8_lang_l7_out.txt`: Länge 7.
- `python3 k_w8_lang.py l8 <von> <bis>` (Bahnen 0–120 in vier Teilen) → `k_w8_lang_l8_out.txt` (die vier Teilausgaben zusammengefasst, je ca. 2 h): Länge 8.

Wolfram-Gegenprobe `k_w8_lang_b.wl` → `k_w8_lang_b_out.txt`: 16 reine Vorzeichen-Automorphismen (wie Python), 8 davon mit e₈ → −e₈.

Symmetrie: die 2688 Automorphismen der Sedenionen, die als vorzeichenbehaftete Permutationen wirken (GL(3,2) auf den unteren drei Index-Bits, Bit 3 fest,
16 Vorzeichenmuster), erhalten e₀, schicken e₈ auf ±e₈ und permutieren die 336 Erzeuger (2 Bahnen: alle linken, alle rechten). Ein Wort ergibt W₈^{±1} genau dann,
wenn sein Konjugat es tut; daher genügen die 120 Bahnen der Anfangspaare (g₁, g₂).

Ergebnis: kein Wort der Länge ≤ 8 ergibt W₈ oder W₈⁻¹ (kürzere Längen sind über Einschübe g·g⁻¹ in den Längen 5–8 enthalten). Länge 9 wäre etwa 336-mal teurer.
