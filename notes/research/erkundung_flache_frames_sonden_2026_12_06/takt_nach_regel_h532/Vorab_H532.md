# Vorab-Notiz H532: Hält ein Takt W_k, der nur bei J = 0 gesetzt wird, den Zeitpfeil im OP5-Sonden-Lauf?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Takt nach Regel“ (22:08 UTC) nach Punkt 70. Hypothese, Kriterien, Urteil: Opus.
Skript `k764_takt_nach_regel_h532.py` (Python), Gegenprobe `k764b_gegenprobe.wl` (Wolfram, nach dem Hauptlauf mit dessen Ziehung).
Nummern gegen `origin/main` (nach H531) und alle Zweige geprüft: H531/k763 vergeben (Tunnel-Thread), H532 und k764 frei. Die Karte nannte noch H531.

## Anlass
H529: fester Takt W_k alle Δ = π/2 verlängert, hält J aber nie bis t = 8 (0 %). H531 (trägt): eine Wahl unter 16 Optionen an jedem festen Takt mit Blick
bis zum nächsten Takt hält J. Punkt 70: ob ein Takt J hält, entscheidet der Zustand im Moment des Takts (Kreuzterm B–e₈). Hier die andere Lesart von
„Takt nach Regel“: **kein Raster, keine Vorausschau, keine Wahl** – der Lauf läuft stetig, und nur wenn J auf null fällt, wird genau einmal W_k angewandt
(festes k je Lauf). Der Takt ist damit an ein Ereignis des Laufs gebunden, nicht an eine gesetzte Taktlänge Δ.

Vorüberlegung (exakt, vor der Rechnung): Ein Takt W_k ändert J um ΔJ = τ_k (|u₀|² − |u_k|²)/4 (Summe über beide Spalten); für k ≥ 9 (τ = −1) ist das
(|u_k|² − |u₀|²)/4. Bei J = 0 lebt der Lauf nach dem Takt genau dann weiter, wenn ΔJ > 0. Wie oft das an aufeinanderfolgenden Nullstellen gelingt, ist offen.

## Aufbau
Wie H529/H531: Klasse B, e₈ übernimmt den Anteil, i u′ = [i S/√15 + C/t³] u, Start t = ½, Fenster bis 8; **neue Ziehungen, Saat 532** (49 Paare × 400,
θ ∈ (0, π/2), φ ∈ [0, 2π)), Treffer nach J, H, ä > 0 bei t = ½.
- **Regel R(k):** stetig integrieren; bei J = 0 (fallend) u ↦ W_k u; ist danach J > 0, weiter; sonst t₀ = dieser Zeitpunkt. Höchstens 500 Takte je Lauf
  (wird die Grenze erreicht, wird das offen gesagt). k ∈ {9, …, 15}, W_k wie H529.
- Gemessen je k: Anteil A(k) der Treffer mit J > 0 bis t = 8, Median t₀, Zahl der Takte.

## Kriterien (blind für Saat 532)
- **K1 (Pfeil gehalten):** A(k) ≥ 0,30 für mindestens 5 der 7 Werte von k.
- **K2 (deutlich länger):** Median t₀ ≥ 6,0 für mindestens 5 der 7 Werte von k.

## Urteil (Regel)
trägt: K1 und K2. trägt teilweise: genau eines. widerlegt: keines. Ein Fall außerhalb der Regel wird offen genannt und nach dem Sinn der Frage entschieden.

## Nebenbefunde (vorab genannt, nicht im Urteil)
- Saat 514 (die 122 Treffer aus H514/H529) zum Vergleich mit H529.
- Wahl bei J = 0: k* = argmax ΔJ über k = 1 … 15 (lokal, ohne Vorausschau).
- Schwelle statt null: Takt bei J = J(½)/10.
- Wie oft ΔJ > 0 an der ersten Nullstelle gilt, getrennt nach S[e_k, e_B] = ±1 (Bezug zu Punkt 65/70).
- Fenster bis 16.

## Frame und Versatz
Werkzeug: kein Lehrbuchgesetz; Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix (wie H531). Rechen-Frame M (Sonden-Lauf), kein Transport: gemessen werden
Anteile und Zeiten im selben Lauf; die OP5-Zeit hat keine Skala. Kein Datenvergleich (OP5 ohne Messzahl).

## Kontrollen
Ohne Takt: Median t₀ der neuen Treffer (Erwartung ≈ 2,4); Saat 514 ohne Takt = H514 (122 Treffer, 2,40); ΔJ-Formel gegen direkte Auswertung von J vor/nach
dem Takt; Wolfram: ein Treffer mit R(k) (Taktzeiten, t₀) mit NDSolve.

## Vorwissen geprüft
H529 (`takt_wk_op5_h529/`), Punkte 64–66 (`takt_regel/`), Punkt 70 (`kern_kipp/`), H530 (`tunnel_e8_h530/`), Punkt 69 (`teildrehung_45/`), H531
(`wahlregel_pfeil_h531/`: Wahl unter 16 Optionen an festen Takten mit Vorausschau trägt), Punkt 41 (`k_op5_kern_takt.py`). Ein nur bei J = 0 ausgelöster Takt
ohne Raster wurde noch nicht gerechnet. `op5-vergleichsmodell-rechnen.md` „Bereits beantwortet“: J beschränkt, Expansion bis t → ∞ ausgeschlossen.
Zurückgestellte Ideen: kein Auslöser.

## Was auch bei „trägt“ nicht folgt
Die Regel (Takt bei J = 0, festes k) ist gesetzt; J bleibt beschränkt; OP5 offen; kein Wert für Λ.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen; trägt es, fiele die gesetzte Taktlänge Δ aus H529 weg (Δ steht nicht in der Liste). Erwartet: gleich.
