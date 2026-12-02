# Vorab-Notiz H359 (k587): Folgen die Gewichte des HC aus der Feldgleichung?

Stand 02.12.2026, vor der Rechnung. Anlass: Autor, 02.12.2026 („ja“ zur Reihenfolge: nach dem Bit Ordnung die Gewichte des HC); Weggabel 1
aus H345. **Eintrag der Seed-Liste, den der Test senken könnte: S10 (Gewichte des HC).** Kein Wörterbuch nötig (keine Mischung).

## Vorwissen geprüft

- H345 (`zeit_feld_hc_h345/`): Auf homogenen Lösungen gilt ∂₈f = L(e₈)∂₀f; ein Schritt σ in der Tiefe wirkt auf die Drehsinne als
  A ↦ e^{κ}A, B ↦ e^{−κ}B, κ = cσ(½ + T₈). Das ist ein HC-Ausgang der Stärke m = tanh 2|κ| bis auf die Normierung. Die Wahrscheinlichkeiten
  (1 ± mz)/2 stehen nicht in der Feldgleichung. Drei Fassungen des HC auf dem ganzen Feld (längs I, längs G, wie die Tiefe).
- H343 (`zeit_fliessen_h343/`): Strom ⟨Ḟ, GF⟩ = c·z·n₀, exakt und unter dem Fluss erhalten.
- H324 (`stoss_entscheidung_h324/`): HC aus HS(0) exakt ½ : ½; Regel des HC als Messung auf den zwei Drehsinnen.
- H312, H313 (`hc_einbahn_h312/`, Rückweg): HC läuft in beide Richtungen; keine Zahl.
- H356 (`zaehlregel_hc_shift_h356/`): glatte Zählregel = Kette des fairen HC; schiefe Kette schließt nicht.
- H327: Richtung der Zeit = Seite der Wand; die Feldgleichung wählt die Seite nicht.

## Aufbau

Zustand eines Sektors: Normen N_A, N_B der zwei Drehsinne, z = (N_A − N_B)/(N_A + N_B), η = artanh z. Ausgänge: Schritt +σ oder −σ in der
Tiefe, η ↦ η ± μ mit tanh μ = m (aus der Feldgleichung, H345). Unbekannt: die Gewichte w₊(z), w₋(z) = 1 − w₊.

- **Teil A (auf Papier vorab gerechnet, nicht blind):** Verlangt man nur, dass der Strom im Mittel erhalten bleibt,
  w₊·tanh(η + μ) + w₋·tanh(η − μ) = tanh η, dann ist das eine lineare Gleichung mit der einzigen Lösung w± = (1 ± mz)/2. Das Gewicht ist
  dann zugleich der Anteil an der Norm, N(±σ)/(N(σ) + N(−σ)). Umgekehrt: Ausgänge als Schritt mal Zahl, c±·U(±σ), mit erhaltener Norm für
  alle Zustände geben c₊² = c₋² = 1/(2 cosh 2κ) eindeutig. Zu prüfen: numerisch auf Zufallszuständen und symbolisch (Wolfram).
- **Teil B (blind):** Hat die Feldgleichung selbst einen erhaltenen Strom quer zur Wand, der die Gewichte liefert? Alle Bilinearformen
  ρ = ⟨g, Mf⟩, j = ⟨g, M′f⟩ mit ∂₀ρ + ∂₈j = 0 auf homogenen Lösungen bestimmen (16 × 16, symmetrisch und antisymmetrisch; auch mit
  g = ∂₀f). Für jede: Wert von j auf der Lösung aus A und B bei Tiefe ±σ; prüfen, ob eine Aufteilung j(±σ)/Summe = (1 ± mz)/2 ergibt.
- **Teil C (blind):** Ganzes Feld (Kern κ = +3cσ/2, Richtungen κ = −cσ/2). Gibt es Zahlen c± mit erhaltener Norm für alle gemischten
  Zustände? Wenn nicht: Ist die Normierung als Operator N = (U₊ᵀU₊ + U₋ᵀU₋)^(−1/2) eindeutig, und welche der drei Fassungen aus H345 ist
  K± = U(±σ)·N? Bleiben die Ströme von Kern und Richtungen einzeln im Mittel erhalten?
- **Teil D (Bericht):** Kette aus dem reellen Feld mit diesen Gewichten gegen H345 (Gemisch) und H356 (erster Stoß fair).

## Kriterien, vorab festgelegt

- K1 (nicht blind): Die Lösung der Stromgleichung ist eindeutig und gleich (1 ± mz)/2, Rest unter 10⁻¹² auf 1000 Zufallszuständen und
  symbolisch null; Norm-Fassung gibt dasselbe.
- K2 (blind): Es gibt einen Erhaltungssatz der Feldgleichung (Teil B), dessen Strom quer zur Wand die Gewichte (1 ± mz)/2 auf 10⁻¹⁰
  wiedergibt, ohne weitere Forderung.
- K3 (blind): Auf dem ganzen Feld ist die Normierung eindeutig und gibt die Fassung „wie die Tiefe“ (Rest unter 10⁻¹²); die Ströme beider
  Sektoren bleiben im Mittel erhalten.

## Folge, vorab festgelegt

- **trägt:** K1 und K2 erfüllt. Die Gewichte folgen aus der Feldgleichung allein; S10 wird gestrichen.
- **trägt teilweise:** K1 erfüllt, K2 nicht. Die Gewichte folgen eindeutig aus „Ausgänge = Schritte in der Tiefe“ (Feldgleichung) und
  einer Erhaltungsforderung beim Spalten, die nicht aus der Feldgleichung kommt. S10 wird dann durch diese Forderung ersetzt; die Zahl der
  Einträge bleibt gleich (Umbenennen zählt nicht), der Eintrag wird aber von einer Regel mit Funktion zu einer Forderung ohne Zahl.
- **widerlegt:** K1 nicht erfüllt (Gewichte nicht eindeutig oder anders), oder Teil C zeigt, dass es auf dem ganzen Feld keine
  widerspruchsfreie Normierung gibt.

Meine Erwartung, offen gesagt: K2 wird nicht erfüllt, weil die Norm längs der Tiefe wächst und erhaltene Ströme nur die gemischten Terme
aus A und B enthalten können. Register unverändert. Werkzeuge: Python (numpy, Nullraum-Rechnung), Wolfram symbolisch; Qiskit für die
Kette nicht nötig (H324, H356 haben den HC als Schaltung geprüft).
