# Ergebnis H267 (k484): Hand des Flavor-i aus Feldgleichung und Ladungssektor

**Datum:** 2026-11-29. **Vorab:** `Vorab_H267_Hand_Feldgleichung.md` (Commit a6fabbb). **Urteil nach Vorab: trägt teilweise** (beide Lesarten des
Ladungssektors treffen je eine Hand). Python (k484) und Wolfram (k484b) stimmen.

## Befund
- **T1 (exakt):** Der Kopienwechsel-Erzeuger der Feldgleichung ist auf dem Kern G = −(3/2)·L(e₈), auf den Kopien-Richtungen G = +(1/2)·L(e₈).
  In Einheiten von L(e₈) laufen Kern und Richtungen also im Verhältnis **−3 : +1** (gegensinnig).
- **T2:** Bei θ = 2δ (H247) und Flavor-i = e₈ auf dem Kern:
  - Flavor-i auf den Richtungen als L(e₈) (**gleiche Hand**): Kern −3δ, Richtungen +δ, Verhältnis −3;
  - als R(e₈) = −L(e₈) (**Händigkeitsregel**): Kern −3δ, Richtungen −δ, Verhältnis +3.
- **T3 (nicht blind):** C01 C12 C20 ∝ e^{−3iδ}. Für die „Richtungsphase“ von C gibt es zwei Lesarten:
  - **A (Brannen-Phase der Eigenwerte):** +δ, Verhältnis −3, passt zu gleicher Hand. Aber die Eigenwert-Menge ist für +δ und −δ dieselbe; das Vorzeichen
    steckt nur in der Benennung Eigenvektor ↔ k.
  - **B (Phase je Kante im Flavor-Ort):** −δ je Kante (ohne die T-Vorzeichen), Kern = Summe = −3δ, Verhältnis +3, passt zur Händigkeitsregel.
  Keine Lesart ist durch C allein erzwungen.

## Lesart
Die Feldgleichung legt die innere Hand fest: Kopienwechsel drehen Kern und Richtungen gegensinnig (−3 : 1), und zwar als Linksmultiplikation. Ob das Flavor-i der
Ströme dieselbe Hand hat, hängt daran, welche Phase von C man als Richtungsphase liest. Flavor-Ströme leben auf Kanten, was für Lesart B spräche; die Kopien
tragen aber die Brannen-Phase der Eigenwerte (H247), was für Lesart A spricht. H266 zeigte: Die Daten verlangen (unter der Matrix-Konvention) gleiche Hand,
also Lesart A. **Die Spur bestätigt „links“ für die Feldgleichung selbst, legt aber nicht fest, dass die Flavor-Ströme dieser Hand folgen.**

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:** G = −(3/2)L(e₈) auf dem Kern, +(1/2)L(e₈) auf den Richtungen (exakt); Verhältnisse beider Lesarten.
- **Gesetzt:** Flavor-i = e₈ auf dem Kern; θ = 2δ (H247); Matrix-Konvention (H266).
- **Offen (für Fable):** welche Phase von C die Richtungsphase der Kopien ist (Eigenwert-Benennung gegen Kantenphase), gleichbedeutend mit der Benennung
  Eigenvektor ↔ Kopie k gegen −k. Das ist die letzte Form des Vorzeichenbits.

## Werkzeuge und Grenzen
Python (eigene Sedenionen), Wolfram symbolisch. Qiskit und HDL nicht einschlägig. Ein erster Lauf von k484 verglich die Eigenwerte mit Fourier-Vektoren (1, ω^k, ω^{2k}), die wegen der Vorzeichen in T keine Eigenvektoren von C sind; abgelegt ist nur der berichtigte Lauf (Vergleich über eigvalsh). Grenze: Der Vergleich Feldgleichung ↔ C geht über Phasenverhältnisse, nicht
über eine gemeinsame Wirkung.
