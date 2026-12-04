# Vorab H437 · Sind die neutralen Felder die Kantenströme des geladenen Sektors?

Datum 04.12.2026, vor der Rechnung. Auftrag: Marc, Karte „Neutrale Felder als Ladungsströme“ nach H435.
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H437, k667 (gegen `origin/main` und alle
offenen Zweige geprüft; H436/k666 belegt der Thread zum Energie-Leck).

## Vorwissen geprüft
- H435 (`lesart_c1_h435/`): Z01 ist auf der Stromebene formuliert (Kantenstrom-Koeffizienten o_k = cos(δ_ν + 2πk/3), H263/k480, k661); der Re-Fluss
  (k662) liefert ein Feld mit Feldphase δ_ν. Der Faktor ½ ist Feld gegen Strom, gilt aber nur mit „Re liest Strom, Im liest Feld“; dieselbe Regel
  in beiden Sektoren bricht den Im-Baum. Bilanz H432–H435 dort.
- H434 (`chirale_kopplung_h434/`): +G, S6, g schließen den exakten B2-Partner aus; j = 2 gibt einen Nachbarn (Winkel ≈ 1e-3, sin δ_CP +0,982).
- H430 (`versatz_woerterbuch_h430/`, trägt): Klasse des geladenen Sektors aus T ↔ g, Elektron auf der g-festen Richtung, τ = ψ∘g, S8.
- H293 (`lage_generationen_h293/`): Ströme als Kommutatoren der Generationsfelder; nachträglich Felder bei π/12 ↔ Ströme bei π/6.
- H264 (`woerterbuch_g2_h264/`): Kantenstrom ↔ Kommutator [u_a, u_b] (gesetzt). H263 (`kopie_kante_h263/`): Kopie k ↔ Kante gegenüber Ort k.
- H325 (`delta_cp_vorzeichen_h325/`) Teil A: Im-Baum θ = ±π/6, Re-Baum θ = ±π/3. H426: δ_I = sign(c)·δ_R. H425/H427: Kettenbaum, Fluss vorwärts.

## Hypothese
Die neutralen Felder sind die Kantenströme der geladenen Felder: V_k ∝ [U_{k+1}, U_{k+2}] (Kopie k ↔ Kante gegenüber, Reihenfolge g). Dann liegt der
Re-Sektor von selbst auf der Stromebene des Im-Sektors (keine Zuordnung je Sektor), und die Klasse j des Re-Sektors folgt aus der Klasse von H430.

## Tests
- **T1 Baum:** Bei x = 0 die Ströme J_k = [U_{k+1}, U_{k+2}] der geladenen Felder (Klasse H430, Kettenbaum δ_I = +π/12, Reihenfolge g) bilden und mit
  den Re-Feldern am Re-Baum vergleichen (k662/k663, Basis j = 0). Rest nach bestmöglicher positiver Normierung, je Komponente; auch Phase und Lage.
- **T2 Klasse:** Welche Klasse j erhält der Re-Sektor aus der Konstruktion? Eindeutig? Basis (j = 0) oder Nachbar (j = 2)?
- **T3 Abweichung x:** Re-Sektor mit x ≠ 0 als Ströme geladener Felder bei verschobener Phase (Feldphase so, dass die Stromphase δ_ν ist). Lage gegen
  Z01 (Wert und da/dx = −½); s_b-Fit (exakt und Toleranz 0,01) und B2-Partner (+G, S6, g) wie k664. Ausdrücklich angeben, ob die x-Verschiebung
  aus dem Bestand kommt oder eine neue Regel ist.
- **T4 Fallen:** (a) Reihenfolge im Kommutator [U_{k+2}, U_{k+1}] (Vorzeichen = Orientierung): liefert sie den B2-Partner, und legt g sie fest?
  (b) Antikommutator statt Kommutator. (c) Zuordnung Kopie k ↔ Kante k (statt gegenüber). (d) Klasse des geladenen Sektors um 120° verschoben.
- Wolfram-Gegenprobe von T1 (Rest, Phasen) und T3 (Lagen).

## Kriterium
- **trägt:** T1 Rest 0 (Re-Baum = Ströme der geladenen Felder bis auf positive Normierung), T2 eindeutige Klasse, T3 Z01 exakt mit genau einem s_b und
  ohne neue Regel für x, T4 zeigt die Kommutator-Orientierung durch g festgelegt. Dann sind Ebenen-Zuordnung und Klasse j hergeleitet, B2 fällt
  (Bits 2 → 1). Gilt relativ zu H264 (Strom ↔ Kommutator, gesetzt). s_b rückwärts aus den Winkeln bestimmt, Vorzeichen von δ_CP als Folgerung,
  nicht blind gegenüber Daten.
- **trägt teilweise:** T1 trägt (Baum = Ströme), aber Klasse, Orientierung oder die x-Verschiebung brauchen eine neue Wahl. B2 auf diese Wahl verschoben.
- **widerlegt:** T1 Rest ≠ 0 (Re-Baum sind nicht die Ströme der geladenen Felder), oder beide s_b passen auch nach T2/T4. B2 bleibt.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“.

## Werkzeuge
Python `k667_neutral_als_strom_h437.py` → `k667_out.txt`; Wolfram `k667b_gegenprobe.wl` → `k667b_out.txt`. Qiskit nicht einschlägig.
