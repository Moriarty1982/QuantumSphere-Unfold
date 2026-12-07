# Vorab-Notiz H533: Hält eine lokale Regel ohne Vorausschau den Zeitpfeil im OP5-Sonden-Lauf?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Regel ohne Vorausschau suchen“ nach H531. Hypothese, Kriterien, Vorwissen und Urteil: Opus.
Skript `k765_regel_lokal_h533.py` (Python), Gegenprobe `k765b_gegenprobe.wl` (Wolfram, nach dem Hauptlauf mit dessen Ziehung). Nummern gegen `origin/main`
und alle offenen Zweige geprüft: H533, k765 frei (H532/k764 vergibt ein paralleler Thread).

## Anlass
H531 (trägt): Die Wahlregel „größtes J am nächsten Takt“ hält J in 57 % der Treffer bis t = 8 (Zufallswahl 2 %), mit nur W₉…W₁₅ als Optionen in 100 %.
Die Regel schaut aber einen Takt in die Zukunft (sie rechnet jede Option bis zum nächsten Takt durch). Frage: Leistet eine Regel, die nur den Zustand im
Augenblick des Takts kennt, dasselbe?

## Vorwissen geprüft
H529 (`takt_wk_op5_h529/`, fester Takt 0 %), H530 (`tunnel_e8_h530/`), H531 (`wahlregel_pfeil_h531/`, Wahlregel 57 %, nur W₉…W₁₅ 100 %, Zufall 2 %),
Punkte 41, 64–69, 71 (`Aufbau_Erkundung.md`), Punkt 70 (`kern_kipp/`, Kern-Anteil). `op5-vergleichsmodell-rechnen.md` „Bereits beantwortet“: J beschränkt,
Expansion bis t → ∞ ausgeschlossen, Λ Eingabe. Zurückgestellte Ideen I1–I8: kein Auslöser.

Exakt (vor der Rechnung, aus dem Aufbau): W_k bildet e₀ → e_k und e_k → −e₀ ab, lässt alles andere fest. Mit w_i = Σ_Spalten |u_i|² ändert ein Takt W_k mit
unterem k (τ = −1) J sofort um (w_k − w₀)/4, mit oberem k (τ = +1) um (w₀ − w_k)/4. Die Regel R1 unten ist also „größter Sprung von J nach oben unter den
unteren Drehungen“; sie ist nicht blind in diesem Sinn, ihr Langzeit-Ergebnis aber schon.

## Aufbau
Wie H531 (Klasse B, e₈ übernimmt den Anteil, i u′ = [i S/√15 + C/t³] u, Fenster ½ … 8, Takte bei ½ + nΔ, n ≥ 1), **neue Ziehungen, Saat 533** (49 Paare × 400),
Treffer nach J, H, ä > 0 bei t = ½. Gemessen: Anteil A der Treffer mit J > 0 bis t = 8.

**Hauptregel R1 (Marcs Beispiel, gesetzt):** An jedem Takt die untere Sonde e_k (k = 9 … 15) mit dem größten Gewicht w_k im Augenblick des Takts in den Kern drehen
(Takt W_k); immer takten; Gleichstand: kleineres k.

**Vergleich:** Wahlregel aus H531 (Vorausschau, alle 16 Optionen) und Zufallswahl (16 Optionen gleichverteilt, 20 Wiederholungen je Treffer, Saat 533) auf denselben Treffern.

## Kriterien (blind für Saat 533)
- **K1 (Pfeil gehalten):** Δ = π/2: A_R1 ≥ 0,30.
- **K2 (so gut wie die Vorausschau, besser als Zufall):** A_R1 ≥ 0,5 · A_Wahl **und** A_R1 ≥ 3 · A_Zufall.
- **K3 (nicht nur bei einem Δ):** Δ = π/4: A_R1 ≥ 0,30.

## Urteil (Regel)
- **trägt:** K1, K2, K3.
- **trägt teilweise:** K1 und genau eines von K2, K3.
- **widerlegt:** K1 nicht erfüllt, oder K1 allein.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

## Nebenregeln (vorab genannt, nicht im Urteil)
- **R1b:** wie R1, aber nur takten, wenn w_k > w₀ (sonst kein Takt).
- **R2 „größter Sprung“:** unter allen 16 Optionen die mit dem größten J direkt nach dem Takt (Gleichstand: kein Takt, dann kleineres k).
- **R3 „größte Steigung“:** unter allen 16 Optionen die mit dem größten dJ/dt direkt nach dem Takt (aus der Bewegungsgleichung im Augenblick, kein Blick nach vorn).
- **R4 „schwerste Sonde unten, Zufall“:** ein zufälliges k aus 9 … 15 (prüft, ob die Auswahl nach Gewicht zählt oder nur die untere Hälfte).
- Häufigkeit der gewählten k; Fenster bis t = 16; T-Lesart (C → −C, Rollen getauscht, R1 gespiegelt: schwerste obere Sonde k = 1 … 7) bei Δ = π/4.

## Frame und Versatz
- Werkzeug: kein Lehrbuchgesetz; Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix (Drehungen e₀ → e_k; W₈ nur in R2/R3 als Option; Status offen).
- Rechen-Frame M (Sonden-Lauf), Transport keiner: die Messgrößen sind Anteile im selben Lauf, invariant; eine Übersetzung R → M (cosh η) oder unter Z1 (γ_L)
  skaliert Fensterrand und Takte gemeinsam und ändert die Anteile nicht.
- Kern und M ↔ T getrennt: T-Lesart als Nebenbefund (Weg über J_B); D_MT und R im Sonden-Lauf nicht definiert (offen).
- Kein Datenvergleich (OP5 ohne Messzahl).

## Kontrollen
Ohne Takt: Median t₀ der neuen Treffer (Erwartung ≈ 2,4); Propagator gegen direkte Integration; exakte Sprungformel ΔJ = (w_k − w₀)/4 an Stichproben;
Wolfram: ein Treffer mit R1 (Folge der Takte und J am Fensterrand) mit NDSolve.

## Was auch bei „trägt“ nicht folgt
Regel und Δ bleiben gesetzt; J bleibt beschränkt, Expansion bis t → ∞ bleibt ausgeschlossen; OP5 offen; kein Wert für Λ. „Die Natur wählt so“ wäre Lesart.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: Zahl gleich.
