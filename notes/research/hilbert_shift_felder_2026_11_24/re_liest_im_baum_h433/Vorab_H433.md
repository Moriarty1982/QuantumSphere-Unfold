# Vorab H433 · Liest der Re-Sektor den Im-Baum? (Kopplung über die relative Basis der Mischung)

Datum 04.12.2026, vor der Rechnung. Auftrag: Marc, Karte „Re-Sektor liest Im-Baum (H433)“ nach H432.
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H433, k663 (gegen `origin/main` und
offene Zweige geprüft).

## Vorwissen geprüft
- H432 (`re_sektor_woerterbuch_h432/`): Fluss von G im Re-Sektor gibt Reihenfolge g und Kettenphase dc = +δ_ν (Faktor 1). Die Lage Z01
  (a = −30° − x/2, H263/H264) braucht dc = +δ_ν/2, das entspricht dem Zustand bei θ = π/6 − x, also dem Im-Baum-Winkel. Klasse j bleibt frei;
  bei freiem j passen beide s_b. Prüfgleichung im Re-Zustand ohne Lösung, S8 aus dem Im-Sektor übernommen.
- H431 (`b2_bahn_woerterbuch_h431/`): N̂ braucht eine Drehung φ(δ_ν) ~ √x mit Drehsinn s_b; B2 = gemeinsame Umkehr von s_b, Ortsreihenfolge im
  Re-Sektor und Klasse.
- H430 (`versatz_woerterbuch_h430/`, trägt): Klasse von δ_e im geladenen Sektor aus T ↔ g, Elektron auf der g-festen Richtung (H174/H300),
  τ = ψ∘g, S8.
- H428: B2 = R(0↔2)∘K, spektrum-invariant. H427: Kettenbaum = Fluss von G vorwärts. H325 Teil A: Im-Baum θ = ±π/6, Re-Baum θ = ±π/3.
- H173: N̂ mit c = −√2 sin(δ_ν + π/6), nur b² fest. k525: Matrixmodell C(ρ, δ), P = s·κ(cos a E1 + sin a E2).
- Allgemein (Standardphysik, kein neuer Befund): Die Mischmatrix ist relativ, U_PMNS = U_e† U_ν. Eine Phase, die im Re-Sektor allein frei ist,
  kann relativ zum geladenen Sektor festliegen.

## Hypothese
Z01 ist die Lage des Re-Sektors **relativ zum geladenen Sektor**. Der Re-Sektor liest den Im-Baum, weil die Mischung nur die relative Basis
U_e† U_ν sieht. Dann bringt die in H430 hergeleitete Klasse des geladenen Sektors die Klasse j und die Reihenfolge des Re-Sektors mit, und genau
ein s_b passt zu den gemessenen Winkeln.

## Feste Liste der Konstruktionen (vor der Rechnung, nicht erweitern)
- **C1 Lesart:** Re-Zustand bei θ = π/6 − x (Im-Winkel) unmittelbar. Zählt als neue Lesart, nicht als Bestand.
- **C2 Relativphase:** dc_rel = dc_Re − dc_Im mit dc_Re aus dem Re-Fluss (H432, θ_Re = π/3 − 2x) und dc_Im aus der Kette am Im-Baum (δ_I = +π/12).
- **C3 Basiswechsel:** Re-Zustand im Eigenbasis-Rahmen des geladenen Sektors, V_rel = U_e† V_Re, mit U_e aus der Kette in der Klasse von H430.
- **C4 Mittel:** dc = (dc_Re + dc_Im)/2.
- **C5 Kettenprodukt:** Re-Zustand nach Anwendung des Im-Kettenoperators (U₀U₁)U₂ aus H425 (Ankunft).
C2 und C3 gelten als Bestand (relative Basis + H430). C1, C4, C5 gelten als neue Lesart.

## Tests
- **T1:** Für C1–C5 die Lage a(x) berechnen und gegen Z01 (−30° − x/2) prüfen, exakt in x (Ableitung und Wert), über den Bereich von x aus k525.
- **T2:** Für jede Konstruktion, die Z01 trifft: legt sie j und Reihenfolge fest (bei Übernahme der H430-Klasse), oder bleibt j frei?
- **T3:** Für jede treffende Konstruktion mit festem j: welche s_b passen zu den Registerwinkeln (Toleranz 0,01 wie k661/k662), Vorzeichen von δ_CP.
- **T4:** Gegenprobe mit der B2-Partnerwahl (s_b → −s_b, a → 180° − a, j → j+2): wird sie durch die Konstruktion ausgeschlossen oder nur mitgedreht
  (Falle aus H427/k657c: B2-Zweig darf nicht stillschweigend mitgedreht werden)?
- Wolfram-Gegenprobe der Lagen und Phasen.

## Kriterium
- **trägt:** C2 oder C3 (Bestand) trifft Z01 exakt in x, legt j und Reihenfolge ohne neue Wahl fest, T4 schließt den B2-Partner aus, und genau ein
  s_b passt. Dann fällt B2 (Bits 2 → 1); s_b ist rückwärts aus den Winkeln bestimmt, das Vorzeichen von δ_CP ist die Folgerung (nicht blind
  gegenüber Daten und H125, ohne Nachjustieren berichtet).
- **trägt teilweise:** Z01 und eindeutiges s_b nur über C1, C4 oder C5 (neue Lesart), oder C2/C3 treffen Z01, aber j kommt nur mit einer
  zusätzlichen Zuordnung. B2 ist dann auf diese Lesart verschoben. Netto 0.
- **widerlegt:** Keine Konstruktion trifft Z01 exakt, oder jede treffende lässt j offen bzw. lässt beide s_b passen (T4 mitgedreht). B2 bleibt. Netto 0.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“.

## Werkzeuge
Python `k663_re_liest_im_h433.py` → `k663_out.txt`; Wolfram `k663b_gegenprobe.wl` → `k663b_out.txt`. Qiskit nicht einschlägig.
