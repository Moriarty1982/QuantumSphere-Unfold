# Vorab H463 · Welcher Energiezweig gilt für die Kopplung von Re- und Im-Sektor?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k693 (Python), Gegenprobe k693b (Wolfram). Ordner `energiezweig_h463/`.
Auftrag des Autors (Karte nach H462: „Zweig H440 gegen H443 klären“).

## Frage
H462: Überträgt man die Energie-Regel auf die Kopplung von Re- und Im-Sektor (J aus W, |W| = 3/2 bei σ_rel = +1, W = 0 bei σ_rel = −1), so
hängt das Vorzeichen des Effekts am Zweig. Grundzustand nach H440 (E₀ = −√(J² + 4Γ²)): jede Kopplung senkt, also σ_rel = +1 bevorzugt.
Zustand beider positiver Energie nach H443 (E₊₊ = sx + √(M² + s²x²), zweite Ordnung +s²x²/(2M)): Kopplung hebt, also W = 0 (σ_rel = −1) bevorzugt.
**Hypothese:** Der Bestand legt fest, welcher Zustand des gekoppelten Systems (Re, Im) die beobachteten Leptonen trägt, und mit der Kopplungsform
des Bestands ergibt dieser Zweig σ_rel = +1.

## Kandidaten für die Zweig-Regel (aus dem Bestand)
- Z-a: Leptonen sind Zustände positiver Energie (H443: Γ = m, Masse = Sprungamplitude; H444: Teilchen gegen Antiteilchen) ⇒ Zweig ++ (H443).
- Z-b: Der Modellzustand ist der Grundzustand (HS(0) stabil, E minimal, H324; H440 Grundenergie) ⇒ Zweig H440.
- Z-c: Dirac-See / Paarzweig (H444: Triplett bindet über −2α/r, Leck in Summe sichtbar) ⇒ Kopplung virtuell über den See, Vorzeichen wie Paarzweig.
- Z-d: Die Kopplung ist keine Energie zwischen Teilchen, sondern Teil des Massenoperators eines Zustands (H300, H462 C3) ⇒ Spektrum
  unverändert (H462), keine Energie-Bevorzugung.
Dazu die Kopplungsform: (i) H440 J = 4q₁·q₂ (reell, ohne G), (ii) H443 (κ/r)(X₁X₂ + Y₁Y₂)(σ₁·σ₂), (iii) W[G] aus H434. Prüfen, welche Form zu welchem
Zweig gehört und ob eine davon auf (Re, Im) ohne Wahl abbildet (wer spielt X/Y, q, σ, M, Γ für die Sektoren?).

## Teile
- A: Wörterbuch: Wie bilden sich Re- und Im-Sektor auf die Objekte von H440/H443/H444 ab (Paar, Chiralität, Masse, Γ)? Eindeutig oder mit Wahl?
- B: Je Zweig Z-a bis Z-d und je Kopplungsform: Energie bei σ_rel = ±1 (über die (N)-Tripel und Re-Lagen aus H461/H462), Vorzeichen des Unterschieds.
- C: Welche Zweig-Regel nennt der Bestand für ein Objekt mit beiden Sektoren (Fundstelle)? Widersprechen sich Z-a und Z-b für dasselbe Objekt?
- D: Kontrollen: H440 E₀, H443 E₊₊ (T3, exakt), H462 |W| und Energiedifferenzen.

## Kriterien
- K1: Der Bestand legt den Zweig für das gekoppelte System (Re, Im) fest (eine Regel mit Fundstelle, die beide Sektoren als ein Objekt behandelt;
  keine zweite Regel des Bestands gibt für dasselbe Objekt den anderen Zweig).
- K2: Das Wörterbuch (Teil A) und die Kopplungsform folgen ohne Wahl; der Energieunterschied zwischen σ_rel = ±1 ist ≠ 0 (≥ 1e-3 relativ oder exakt).
- K3: Im festgelegten Zweig hat σ_rel = +1 (Z01, s_b = +1) die tiefere Energie.

## Urteilsregel
- trägt: K1–K3 ⇒ σ_rel energetisch hergeleitet; Vorschlag, „ein g“ aus B4 zu streichen (Inhalt schrumpft, Zahl gleich); Entscheidung beim Autor.
- trägt teilweise: K1 und K3, K2 nur mit benannter Wahl (Wörterbuch oder Form) ⇒ Vermerk bei B4.
- widerlegt: K1 nicht erfüllt (Zweig offen oder widersprüchlich) ⇒ Energie entscheidet nicht; oder K3 verletzt (festgelegter Zweig bevorzugt
  σ_rel = −1) ⇒ Spannung zur Messung, offen festhalten, nicht nachjustieren.
Seed-Eintrag, den der Test berührt: B4 (Inhalt). Die Zahl kann nicht sinken (B4 bleibt wegen t ∈ ℤ₃ ein Bit).

## Vorwissen geprüft
H462 (`kopplung_w_h462/`, Zweig-Zweideutigkeit), H461 (`hand_g_orientierung_h461/`), H440 (`schwankung_zweite_ordnung_h440/`, Grundenergie, Bindung immer
negativ), H442 (`gamma_masse_h442/`, chirale Drehung, Masse = Sprung, −J²/(2(Γ₁+Γ₂))), H443 (`chiralitaetssprung_h443/`, positiver Zweig abstoßend,
Paarzweig anziehend), H444 (`teilchen_antiteilchen_h444/`, Triplett bindet über den See), H445 (Ladung sieht Sprung nicht, Dipol abstoßend),
H324 (`stoss_entscheidung_h324/`, HS(0) stabil), H300 (Massenoperator).

## Blindheit
Teilweise nicht blind: Die Vorzeichen in beiden Zweigen sind aus H440/H443 bekannt. Neu ist, ob der Bestand für (Re, Im) einen Zweig festlegt
(K1) und ob das Wörterbuch Sektor ↔ Paar/Chiralität ohne Wahl besteht (K2).
