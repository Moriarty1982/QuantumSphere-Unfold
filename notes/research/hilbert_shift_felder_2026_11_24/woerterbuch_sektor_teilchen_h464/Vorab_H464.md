# Vorab H464 · Lassen sich Re- und Im-Sektor ohne Wahl auf Teilchen, Chiralität und Masse abbilden?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k694 (Python), Gegenprobe k694b (Wolfram). Ordner `woerterbuch_sektor_teilchen_h464/`.
Auftrag des Autors (Karte nach H463: „Wörterbuch Sektor ↔ Teilchen prüfen“).

## Frage
H463: Die Energie-Regeln aus H440/H443/H444 auf das gekoppelte System (Re, Im) zu übertragen, braucht Wahlen (Re ↔ Teilchen 1, Chiralität X/Y,
Masse M, Γ, Spin s, Kopplungsform; der Abstand r hat kein Gegenstück); je nach Zweig liegt σ_rel = +1 oder −1 tiefer.
**Hypothese:** Der Bestand enthält ein Wörterbuch, das jedes Objekt der Zwei-Teilchen-Rechnung (H443/H444) eindeutig (bis auf eine Symmetrie des
Bestands) auf ein Objekt der Lepton-Sektoren abbildet. Mit diesem Wörterbuch folgt der Energiezweig, und σ_rel ist energetisch festgelegt.

## Zu belegende Einträge (je Eintrag Kandidaten aus dem Bestand)
- E1 Teilchen: Re-Sektor = Neutrino-Familie, Im-Sektor = geladene Familie (H170, r69, H99-Lesart); Generation = Kopie (H265, B4).
- E2 Chiralität X/Y (L ↔ R): Kandidaten Kern/Richtung in ℂ ⊕ ℂ⁷ (H290, G = −3i/2 Kern, −i/2 Richtungen), chirale Drehung = Dualitätsdrehung (H442),
  J_B-Paar (H436–H440), Hand von G (H434).
- E3 Masse M und Γ: Brannen-Massen je Kopie (Koide, H247), Γ = m (H443), Massenoperator aus der Bahn (H300).
- E4 Spin s = σ₁·σ₂: Kandidaten Spinor-Ebene (H247 Spin-Lift), ohne Gegenstück?
- E5 Ladung: c = 0/1, Ladungsachse aus der Uhr (H407–H411), CT-003 (geladenes Lepton im Kern).
- E6 Abstand r bzw. Kopplungsstärke κ/r: Gegenstück oder keines.
- E7 Kopplungsform: welche der drei Formen (H440 J = 4q₁·q₂, H443 (κ/r)(X₁X₂+Y₁Y₂)(σ₁·σ₂), W[G] aus H434) ergibt sich unter E1–E6?

## Teile
- A: Je Eintrag E1–E7: Kandidaten mit Fundstelle; eindeutig, eindeutig bis auf Symmetrie des Bestands (welche?), oder Wahl. Strukturprüfung je
  Kandidat (z. B. erfüllen die Bilder die Relationen der H443-Objekte: X, Y, H = mX mit {H, Y} = 0, [H, X] = 0; Spin-Algebra).
- B: Mit dem Wörterbuch (soweit eindeutig) den Energiezweig bestimmen: Liegen die Leptonen im Zweig positiver Energie, im Grundzustand oder im
  Paarzweig? ΔE = E(σ_rel = +1) − E(σ_rel = −1) wie in H463.
- C: Kontrollen: H463 ΔE-Werte (Z-a +(√97−1)/8, Z-b −0,5), H443 T1 (Relationen), H462 W = −(i/2)Σ⟨R_m, I_m⟩.

## Kriterien
- K1: E1–E5 und E7 sind eindeutig (oder eindeutig bis auf eine Symmetrie des Bestands, die ΔE nicht ändert) belegt, mit Fundstelle; E6 entweder
  belegt oder nachweislich ohne Einfluss auf das Vorzeichen von ΔE.
- K2: Unter dem Wörterbuch folgt genau ein Energiezweig (keine zweite Bestandsregel gibt für dasselbe Objekt einen anderen).
- K3: In diesem Zweig hat σ_rel = +1 (Z01, s_b = +1) die tiefere Energie.

## Urteilsregel
- trägt: K1–K3 ⇒ σ_rel energetisch hergeleitet; Vorschlag, „ein g“ aus B4 zu streichen (Inhalt schrumpft, Zahl gleich); Entscheidung beim Autor.
- trägt teilweise: K1 erfüllt, K2 oder K3 nicht ⇒ Wörterbuch als Bestand vermerkt; Zweigfrage bzw. Spannung offen festgehalten.
- widerlegt: K1 nicht erfüllt (mindestens ein Eintrag braucht eine Wahl, die das Vorzeichen von ΔE ändern kann) ⇒ Energie-Begründung ohne Grundlage,
  „ein g“ bleibt in B4.
Seed-Eintrag, den der Test berührt: B4 (Inhalt). Die Zahl kann nicht sinken (B4 bleibt wegen t ∈ ℤ₃ ein Bit).

## Vorwissen geprüft
H463 (`energiezweig_h463/`, Wahlen im Wörterbuch, Zweige widersprechen sich), H462 (`kopplung_w_h462/`), H461, H443 (`chiralitaetssprung_h443/`),
H444 (`teilchen_antiteilchen_h444/`), H445 (`ladung_dipol_h445/`), H442 (`gamma_masse_h442/`), H440, H290/H291 (Produktformel), H247 (Spinor,
Brannen δ = θ/2), H300 (Massenoperator), H265 (Kopie = Generation), H170/r69 (Sektornamen), H407–H411 (`bruecke_ladung_zeit_h407/`,
`ladung_kopie_uhr_h408/`, `ladungserhaltung_ct003_h409/`), H342 (zwei Wörterbücher in 𝕊 schließen sich aus: Kopien- vs. Dixon-Wörterbuch nicht mischen).

## Blindheit
Teilweise nicht blind: H463 hat schon gezeigt, dass das Wörterbuch dort Wahlen brauchte, und dass r kein Gegenstück hat. Offen ist, ob eine
Bestandsstruktur (Kern/Richtung, J_B, Spin-Lift, Ladungsachse) die Einträge eindeutig belegt, und ob E6 das Vorzeichen von ΔE beeinflusst.
