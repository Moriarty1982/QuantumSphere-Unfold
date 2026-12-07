# Vorab-Notiz H534: Hält die Wahl des besten W_k an jeder Nullstelle von J den Zeitpfeil, ohne Raster und ohne Vorausschau?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Wahl bei J = 0 blind“ (22:20 UTC) nach H532. Hypothese, Kriterien, Urteil: Opus.
Skript `k766_wahl_bei_null_h534.py` (Python), Gegenprobe `k766b_gegenprobe.wl` (Wolfram, nach dem Hauptlauf mit dessen Ziehung).
Nummern gegen `origin/main` und alle Zweige geprüft: H533/k765 vergeben (Tunnel-Thread, PR #871, Punkt 73), H534 und k766 frei (k766 nur in Bilddateien als Bytefolge). Die Karte nannte noch H533.

## Anlass
H532 (widerlegt, Punkt 72): W_k mit festem k nur an Nullstellen von J hält 20–28 % bis t = 8. Nachträglich (k764c, Saat 532, nicht blind): Wird an jeder
Nullstelle das k ∈ {1, …, 15} mit dem größten J nach dem Takt gewählt, bleiben 100 % bis 8, 16 und 32 positiv, im Median nach 5 Takten; mit nur einer Hälfte
(k = 9–15 oder 1–7) 21–28 %. H531 (trägt): Wahl mit Vorausschau an festem Raster. H533 (widerlegt): lokale Regeln an festem Raster (größter Sprung 37 %).
Hier wird der nachträgliche Befund aus H532 blind mit neuer Saat geprüft.

## Aufbau
Wie H532: Klasse B, e₈ übernimmt den Anteil, i u′ = [i S/√15 + C/t³] u, Start t = ½; **neue Ziehungen, Saat 534** (49 Paare × 400), Treffer nach J, H, ä > 0 bei t = ½.
- **Regel R\*:** stetig integrieren; bei J = 0 (fallend) u ↦ W_k* u mit k* = argmax_k J(W_k u) über k = 1 … 15 (Gleichstand: kleineres k); ist danach J > 0, weiter,
  sonst t₀ = dieser Zeitpunkt. Höchstens 500 Takte je Lauf (Erreichen wird offen gesagt).
- Gemessen: Anteil A₈ bzw. A₃₂ der Treffer mit J > 0 bis t = 8 bzw. 32; dazu A₈ mit Optionen nur k = 9 … 15 (A₈⁻).

## Kriterien (blind für Saat 534)
- **K1 (Pfeil bis 8):** A₈ ≥ 0,80.
- **K2 (Pfeil hält weiter):** A₃₂ ≥ 0,70.
- **K3 (beide Hälften nötig):** A₈⁻ ≤ A₈/2.

## Urteil (Regel)
trägt: K1, K2, K3. trägt teilweise: K1 und genau eines von K2, K3. widerlegt: K1 nicht erfüllt, oder K1 allein. Fälle außerhalb der Regel werden offen genannt.

## Nebenbefunde (vorab genannt, nicht im Urteil)
- **Kontrolle „irgendeine helfende Drehung“:** an jeder Nullstelle zufällig ein k mit ΔJ > 0 (Saat 534, 10 Wiederholungen). Damit wird geprüft, ob es auf „das beste“ ankommt.
- Optionen nur k = 1 … 7; Zahl der Takte; Zeitpunkt des letzten Takts.
- Zustand nach dem letzten Takt: Anteil der oberen und unteren Hälfte sowie des Kerns, Minimum von J danach.
- Saat 532 wiederholt (100 % erwartet).
- T-Lesart (C → −C) mit R\*.

## Frame und Versatz
Werkzeug: kein Lehrbuchgesetz; Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix. Rechen-Frame M (Sonden-Lauf), kein Transport; die OP5-Zeit hat keine Skala,
gemessen werden Anteile im selben Lauf. Kein Datenvergleich.

## Kontrollen
- Ohne Takt: Median t₀ ≈ 2,4.
- ΔJ = τ_k(|u₀|² − |u_k|²)/4.
- Wolfram: ein Treffer mit R\* (Folge der Wahlen, Taktzeiten, J bei t = 8) mit NDSolve.

## Vorwissen geprüft
H529, H531 (`wahlregel_pfeil_h531/`), H532 (`takt_nach_regel_h532/`, k764c), H533 (PR #871, `…/H533`-Ordner des Tunnel-Threads: lokale Regeln an festem Raster), Punkte 64–72.
`op5-vergleichsmodell-rechnen.md` „Bereits beantwortet“: J beschränkt, Expansion bis t → ∞ ausgeschlossen. Zurückgestellte Ideen: kein Auslöser.

## Was auch bei „trägt“ nicht folgt
Die Regel (Wahl bei J = 0) ist gesetzt, eine Taktlänge Δ wird nicht gebraucht; J bleibt beschränkt; OP5 offen; kein Wert für Λ; „die Natur wählt so“ wäre Lesart.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: gleich.
