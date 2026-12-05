# Vorab H465 · Ist „Leptonen sind Zustände positiver Energie“ im Bestand begründet, und hält dann die Spannung zu Z01?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k695 (Python), Gegenprobe k695b (Wolfram). Ordner `positive_energie_h465/`.
Auftrag des Autors (Karte nach H464: „Spannung ‚positive Energie‘ prüfen“).

## Frage
H464 (nachträglich): Liest man die Lepton-Sektoren als zwei Teilchen positiver Energie (Zweig ++ nach H443), liegt im Spinmittel 3:1 die
entgegengesetzte Orientierung σ_rel = −1 tiefer, für jeden Rahmen und alle Massen (Verschiebung zweiter Ordnung des obersten Niveaus
c₂(φ) ≥ 0, erste Ordnung cos φ fällt im Spinmittel weg). Z01 braucht σ_rel = +1. Im Triplett hebt σ_rel = +1 (ΔE = +2), im Singulett senkt es (−1,58).
**Hypothese (zweiseitig):** Der Bestand begründet die Zuordnung „positive Energie“ und die Spin-Gewichtung; dann ist entweder die Spannung echt
(σ_rel = −1 tiefer) oder sie löst sich auf (σ_rel = +1 tiefer). Beides wäre ein Befund; vorher festgelegt ist nur, welche Kriterien entscheiden.

## Kandidaten für die Regel „positive Energie“ (aus dem Bestand)
- P1: Zeitrichtung S6 (Fluss e^{tG}, H324, H432): positive Frequenz = positive Energie?
- P2: Teilchen gegen Antiteilchen (H443, H444; Ladungskonjugation C, H409/H411): Leptonen = Teilchen, nicht Antiteilchen.
- P3: Massen als Sprungamplitude (H442/H443, Γ = m > 0) und Brannen-Massen l_k² ≥ 0 (H247): legt das ein Energievorzeichen fest oder nur |E|?
- P4: Grundzustand HS(0) (H324) gegen Anregung: Sind die Leptonen Anregungen über einem Vakuum (dann ++-Zweig) oder Teil des Grundzustands?

## Kandidaten für die Spin-Gewichtung
- S-a: Spinmittel 3:1 (ungewichtete Summe über Spinzustände, H443 „Spinmittel 0“ erster Ordnung).
- S-b: festes Spinsystem aus dem Bestand (H247 Spin-Lift, Z₂-Holonomie; H464: kein su(2)-Gegenstück).
- S-c: Vorzeichen spinunabhängig? (Prüfen, ob irgendeine zulässige Kopplungsform das Vorzeichen für alle Spinzustände gleich gibt.)

## Teile
- A: Je Kandidat P1–P4 Fundstelle; gilt die Regel für ein Objekt mit beiden Lepton-Sektoren, oder nur für ein Feld/Paar? Widerspricht eine andere
  Bestandsregel für dasselbe Objekt?
- B: Je Spin-Kandidat S-a bis S-c und Kopplungsform (H443-Doublett; J_B-Paar nach H440 als Kontrolle) ΔE = E(σ_rel = +1) − E(σ_rel = −1) im ++-Zweig,
  über Rahmen φ, Hand o und Massen (Brannen-Massen der drei Generationen, nicht nur M = 2).
- C: Größenordnung: ΔE im Verhältnis zu den Massen; trägt ΔE überhaupt eine Auswahl unter diskreten Konfigurationen (gibt es eine Dynamik, die
  zwischen σ_rel = ±1 wechselt, oder sind beide getrennte Welten wie bei H324)?
- D: Kontrollen: H464 (ΔE Triplett +2, Singulett −1,575571, Spinmittel +(√97−1)/8 bei M = 2, x = 1,5), H463 Z-b −0,5.

## Kriterien
- K1: Eine Bestandsregel (Fundstelle) ordnet die Lepton-Sektoren als Objekt dem Zweig positiver Energie zu, und keine andere Regel gibt für dasselbe
  Objekt einen anderen Zweig.
- K2: Die Spin-Gewichtung folgt aus dem Bestand, oder das Vorzeichen von ΔE ist für alle zulässigen Spinzustände gleich.
- K3: Eine Regel des Bestands macht die Energie zur Auswahlregel zwischen σ_rel = ±1 (Teil C), sonst bleibt ΔE ohne Folgen für die Wahl.

## Urteilsregel
- trägt (Spannung echt): K1–K3 und σ_rel = −1 tiefer ⇒ Bestand und Z01 widersprechen sich; offen festhalten (OP4, B4-Vermerk), nicht nachjustieren;
  Entscheidung über Folgen beim Autor.
- trägt (Auflösung): K1–K3 und σ_rel = +1 tiefer ⇒ σ_rel energetisch hergeleitet; Vorschlag, „ein g“ aus B4 zu streichen.
- trägt teilweise: K1 erfüllt, K2 oder K3 nicht ⇒ Spannung hängt an benannter Spin-Lesart bzw. an einer fehlenden Auswahlregel; Vermerk.
- widerlegt: K1 nicht erfüllt ⇒ „positive Energie“ ist eine Lesart, die Spannung ist keine Aussage des Bestands; Vermerk bei B4.
Seed-Eintrag, den der Test berührt: B4 (Inhalt). Die Zahl kann nicht sinken (B4 bleibt wegen t ∈ ℤ₃ ein Bit).

## Vorwissen geprüft
H464 (`woerterbuch_sektor_teilchen_h464/`, Spannung nachträglich), H463 (`energiezweig_h463/`, keine Zweig-Regel, 0 Treffer „Lepton“ + „positiver
Energie“), H462, H443 (`chiralitaetssprung_h443/`), H444 (`teilchen_antiteilchen_h444/`), H442 (`gamma_masse_h442/`), H324 (`stoss_entscheidung_h324/`,
HS(0) stabil, Zeitrichtung und Hand getrennte Bits, Zweige als getrennte Anfangsbedingungen), H432 (Fluss e^{tG}), H409/H411 (Ladungskonjugation,
Lepton im Kern), H247 (Spin-Lift).

## Blindheit
Teilweise nicht blind: Vorzeichen im ++-Zweig je Spinzustand sind aus H464 bekannt. Offen sind K1 (Regel mit Fundstelle für die Lepton-Sektoren als
Objekt; H463 fand per Schlagwortsuche keine), K2 mit Brannen-Massen und K3 (Energie als Auswahlregel).
