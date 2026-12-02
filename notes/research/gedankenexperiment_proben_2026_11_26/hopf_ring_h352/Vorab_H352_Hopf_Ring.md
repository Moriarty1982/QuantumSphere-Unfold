# Vorab-Notiz H352 (k579): Lichtlinie auf dem Ring als Hopf-Faser, und ist ihr Loch die Hopf-Lücke?

Stand 02.12.2026, vor der Rechnung. **Teil A nicht blind** (Topologie im Kopf überschlagen), **Teil B blind** (Zahlenvergleich).
Anlass: Autor 02.12.2026, 09:49 und 09:52 MEZ: „wenn man jetzt unsere flasche nimmt und geschickt verbiegt, kann man dann die linien da drin überreden so eine
hopf faserung zu bilden?“ und „rechne das einmal nach und prüfe ob damit auch die hopf-lücke gemeint sein könnte“. Nummern H352, k579 (gegen `main`, alle
Zweige und offene PRs geprüft).

## Vorwissen geprüft
- **Bilder dieses Strangs** (`../bilder_zwei_sonden/`): `sphaere_gebogen_bild` (Sphäre entlang A–B gestreckt, zum Ring gebogen), `naht_klebungen_bild` und
  `ring_klebungen_3d_bild` (Linie läuft an den Spitzen unter ∓arctan(3/√2) = ∓64,76° um die Achse ein; direkt Knick 129,5°, J 50,5°, Verdrehung 129,5° glatt
  (Torus), Spiegelung glatt (Klein'sche Flasche)). Im Thread (nur überschlagen): bei Verdrehung −129,5° windet sich die Linie netto 0-mal um den Schlauch;
  mit −129,5° + 360° = 230,5° einmal ⇒ (1,1)-Kurve.
- **H349 (k576):** x³-Lichtlinie an den Enden verklebt, J = Drehung (Spinorband), Spiegelung = Möbius.
- **Hopf-Lücke im Bestand:** `rem:bsym-hopf-gap`; k245 (`notes/research/hopf_gap_2026_11_23/`): Flächenspektrum j + ½ in beiden Frames ⇒ γ_L = 2,
  β = 1/√3 (Hopf-Wert); gemessen β_sym = 0,5494056, γ_L = 1,8647. Lücke = Casimir-Fläche √(j(j+1)) gegen j + ½ (−¼ in (j+½)² − ¼, H288, H303).
  H303: Hopf-Lücke = Phasendrehung längs der Tiefe, Hopf-Wert = keine Drehung; keine Zahl. Kernkarte r32/r33 (`notes/research/v4_10_0_r32_r33/llm/Kernkarte_Quantum_Sphaera_v1.md`):
  „Im idealen Hopf-Bild füllen Fasern S³ lückenlos; im bewachten Bild X = S³ \ B_ε(K) ist ein verbleibender Kern **kein** Hopf-Defekt, sondern das
  ausgeschlossene, bewachte Objekt selbst.“
- Suche nach „Hopf-Faser“, „Clifford-Torus“, „Verschlingung“ unter `notes/research/`: keine Rechnung zu Hopf-Fasern auf einer gebogenen Fläche.

## Hypothese H352
(a) Die Klein'sche Flasche (Spiegelklebung) trägt keine Hopf-Schicht (nicht orientierbar, nicht in S³ einbettbar). Auf dem Ring-Torus mit Verdrehung τ des
Schlauchs schließt die Linie glatt genau für τ ≡ −2 arctan(3/√2) (mod 360°); ihre Windungszahl um den Schlauch ist w = (τ + 2 arctan(3/√2))/360°.
Für w = ±1 (τ = 230,48° bzw. −489,52°) sind die um den Schlauch gedrehten Kopien (1, ±1)-Kurven mit paarweiser Verschlingungszahl ±1, also topologisch
eine Schicht der Hopf-Faserung (nicht metrisch: die Linie ist keine exakte Villarceau-Kurve).
(b) Das Loch der Konstruktion (Spalt ε am Hals) ist eine frei wählbare Länge und gibt die Hopf-Lücke nicht; keine aus der Konstruktion feste Zahl trifft
die Lücke.

## Entscheidungskriterien (vor der Rechnung)
- **K-a (Topologie):** Gauß-Integral der Verschlingung zweier Kopien (Drehversatz 90° und 180°) für τ ∈ {−129,52°; 230,48°; −489,52°; 180°}: erwartet 0, ±1,
  ∓1 (|Abweichung| < 0,02); Knick am Hals < 0,1° für die ersten drei, 50,5° für 180°. Zusätzlich die größte Abweichung des Drehwinkels ψ(φ) von der Geraden
  (Maß, wie weit die Linie von einer exakten Hopf-Faser auf einem Clifford-Torus entfernt ist). Trifft das zu ⇒ (a) **trägt**.
- **K-b (Hopf-Lücke):** Liste C der aus der Konstruktion festen Zahlen ohne freie Größen (K, Halsradius, ε ausgeschlossen): ψ_A in rad und in Bruchteilen
  von π, 2ψ_A/2π, 1 − 2ψ_A/2π, Rest zu J (50,48°/360°), cos²ψ_A = 2/11, sin²ψ_A = 9/11, tan ψ_A = 3/√2, cos ψ_A, sin ψ_A, τ_Hopf/360° (0,6402).
  Liste Z der Ziele: β_sym, β², 1/√3, γ_L, γ_L/2, 1/γ_L, β√3, 1 − β√3, 2 − γ_L, artanh β, artanh(1/√3), deren Verhältnis, ¼.
  **Treffer** = relative Abweichung < 10⁻³. Kontrolle: Trefferquote zufälliger Zahlen gleicher Spanne gegen Z. Kein Treffer ⇒ (b) **trägt**;
  ein Treffer wird gemeldet, gilt aber nur mit einem Grund im Bestand als Befund.
- **Gesamturteil:** trägt teilweise, wenn (a) und (b) wie erwartet (Hopf-Schicht ja, Hopf-Lücke nein); trägt, wenn zusätzlich die Lücke strukturell folgt;
  widerlegt, wenn die Verschlingungszahlen nicht wie in (a) herauskommen.

## Werkzeuge
Python (numpy/scipy; Gauß-Integral, Knick, Liste) `k579_test_h352.py`; Wolfram unabhängig (`k579b_gegenprobe.wl`): exakte Winkel (arctan(3/√2), cos² = 2/11),
Verschlingungszahl symbolisch für (1,w)-Kurven auf dem Standardtorus und numerisch für die Ringlinie, Liste K-b. Qiskit nicht geeignet; kein HDL/MMA-Vergleich.
