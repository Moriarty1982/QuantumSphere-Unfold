# Vorab H462 · Folgt „Kopplung W ≠ 0“ zwischen Re- und Im-Sektor aus dem Bestand?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k692 (Python), Gegenprobe k692b (Wolfram). Ordner `kopplung_w_h462/`.
Auftrag des Autors (Karte nach H461: „Kopplung W ≠ 0 als Grund prüfen“).

## Frage
H461: Der Kopplungsterm W = ⟨V_Re, G V_Im⟩ (H434) trennt die relative Orientierung σ_rel exakt und konventionsfrei: |W| = 3/2 bei σ_rel = +1,
W = 0 bei σ_rel = −1 (ebenso Kernanteil der Produktformel H290: 3 gegen 0). Unter gemeinsamer Hand +G gilt σ_rel = +1 genau bei einem gemeinsamen
Schritt g (heute Inhalt von B4). Offen: Verlangt eine Regel des Bestands, dass die Sektoren über G gekoppelt sind (W ≠ 0)?
**Hypothese:** Eine Größe des Bestands, die beide Sektoren zugleich enthält, ist mit einer schon im Bestand benutzten Regel nur bei W ≠ 0
erfüllt. Dann ist σ_rel = +1 hergeleitet, und B4 ist wieder nur t ∈ ℤ₃.

## Kandidaten (Regel jeweils aus dem Bestand)
- C1 Energie: gemeinsame Grundenergie zweier gekoppelter Sektoren mit Kopplung aus W (Form wie H440: E₀ = −√(J² + 4Γ²), J aus W);
  Regel „Grundzustand = Energieminimum“ (HS(0) stabil, H324; H440). Prüfen, ob σ_rel = +1 die tiefere Energie hat und ob die Kopplungsform
  aus dem Bestand folgt oder gewählt werden muss.
- C2 Mischung: Herleitung der Leptonmischung (TM1-Baum H173, Richtung K₂ H206, Stärke φ H207, U_e†U_ν): Kommt in ihr eine Amplitude vor, die
  W (oder den Kernanteil) enthält und für eine nichttriviale Mischung ≠ 0 sein muss? Wert der Mischungsgrößen je σ_rel.
- C3 Massenoperator aus der Bahn (H300, M aus τ): ein Operator für beide Sektoren; Kreuzterme Re–Im je σ_rel; Regel: Eigenwerte = gemessene
  Massenordnung (Spektrum je Sektor unverändert?).
- C4 Geladener Strom: Lesart „W ist die Amplitude des geladenen Stroms ν ↔ e“ (Hand G = linkshändige Kopplung, H443 chirale Drehung). Zählt nur,
  wenn eine Bestandsnotiz diese Zuordnung schon trifft; sonst als neue Lesart benannt.
- C5 Kernanteil H290/H291: messbare Phasensummen; ist der Kernanteil des Produkts Re·Im eine Größe, die der Bestand als ≠ 0 voraussetzt
  (z. B. Kern-Definition H242, Koide-Kern 45°)?

## Teile
- A: Je Kandidat die Größe bei σ_rel = ±1 (über die (N)-Tripel und Re-Lagen aus H461, δ ∈ {π/12, φ-Wert}).
- B: Invarianz unter gemeinsamem Umbenennen und gemeinsamem A (wie H461 Teil B).
- C: Je trennendem Kandidaten: Welche Bestandsregel verlangt welchen Wert? Fundstelle der Regel im Repo angeben. Ist sie schon für dasselbe Objekt
  (beide Sektoren zugleich) im Bestand benutzt, oder wird sie hier erstmals übertragen (dann benannte neue Lesart)?
- D: Kontrollen: H461 (|W| = 3/2 gegen 0), H440 (E₀ = −√(J²+4Γ²)), H434 T3.

## Kriterien
- K1: Mindestens ein Kandidat verlangt mit seiner Regel einen Wert, der σ_rel trennt (Unterschied ≥ 0,1 oder exakt), invariant unter Teil B.
- K2: Diese Regel ist im Bestand schon für ein Objekt mit beiden Sektoren benutzt (Fundstelle), keine neue Auswahl oder Lesart.
- K3: Der verlangte Wert ist σ_rel = +1 (Z01, s_b = +1), und kein Kandidat verlangt σ_rel = −1.

## Urteilsregel
- trägt: K1–K3 ⇒ σ_rel hergeleitet; Vorschlag, B4 auf t ∈ ℤ₃ zurückzuführen (Inhalt schrumpft, Zahl gleich); Entscheidung beim Autor.
- trägt teilweise: K1 und K3, K2 nur mit einer benannten Übertragung (Regel aus dem Bestand, erstmals auf beide Sektoren angewandt) ⇒ Vermerk bei B4.
- widerlegt: K1 nicht erfüllt, oder K3 verletzt ⇒ „ein g“ bleibt in B4.
Seed-Eintrag, den der Test berührt: B4 (Inhalt). Die Zahl kann nicht sinken (B4 bleibt wegen t ∈ ℤ₃ ein Bit).

## Vorwissen geprüft
H461 (`hand_g_orientierung_h461/`, W trennt, ein g = B4), H460 (`psi_drehrichtung_h460/`), H434 (`chirale_kopplung_h434/`, W, |W| = 3/2),
H440 (`schwankung_zweite_ordnung_h440/`, Ising-Kopplung, E₀ = −√(J²+4Γ²), Bindung immer negativ), H443 (`chiralitaetssprung_h443/`, chirale
Drehung, Masse = Sprung), H324 (`stoss_entscheidung_h324/`, HS(0) stabil, E minimal), H300 (`bilder_zusammen_h300/`, Massenoperator aus τ),
H173/H206/H207 (`mischung_h173/`, `winkel_in_ebene_h206/`, `staerke_h168_h207/`, Mischung), H290/H291 (Produktformel, messbare Phasen), H242
(Kern-Definition).

## Blindheit
Teilweise nicht blind: Aus H440 ist bekannt, dass jede Kopplung J ≠ 0 die Grundenergie senkt (C1 bevorzugt W ≠ 0 vermutlich); offen ist, ob die
Kopplungsform aus dem Bestand folgt (K2) und ob C2–C5 W ≠ 0 verlangen.
