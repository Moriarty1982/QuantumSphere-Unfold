# Ergebnis H262 (k479): Vorzeichen und Zuordnung aus Anteils-Lesart und sin 3a

**Datum:** 2026-11-29. **Vorab:** `Vorab_H262_Vorzeichen_Zuordnung.md` (Commit ef467b6). **Einstufung: Erkundung, nicht blind.**
**Befund: Die Zuordnung wird nicht gewählt (exakt), das Vorzeichen nur über eine gesetzte Orientierung.** Python (k479) und Wolfram (k479b) stimmen.

## Befund
- **Zuordnung (exakt, alle Ordnungen):** Das Produkt M01 M12 M20 ist
  (9√2 r (2r² + e^{2iδ}κ²) e^{−3iδ} + 2i√3 κ³ sin 3a)/72, also hängt die Kernphase von der Richtung a nur über sin 3a ab (Wolfram; H259 als Reihe).
  sin 3a ist invariant unter a ↦ −60° − a. Z01 und Z11 sind genau Spiegelbilder um −30° (Versatz −30° ∓ x/2, Kraft −30° ∓ x), und mit der Anteils-Stärke
  aus H261 ist κ für beide gleich. Die Kernphase ist daher für Z01 und Z11 identisch (Python: Unterschied 0 bzw. 3·10⁻¹⁴ Grad). Die Anteils-Lesart
  skaliert nur κ³ und ändert daran nichts. Der vorgeschlagene Weg trennt die Zuordnungen nicht.
- **Vorzeichen:** a ↦ a + 180° kehrt sin 3a um; die Kernphase trennt die Vorzeichen um ±0,0016° (Versatz: −0,1209° im Fenster gegen −0,1176°).
  Im Fenster wirkt der Term dritter Ordnung **gegen** die Kernphasen-Änderung des Feldes unter L(e₈) (+3x). Als Regel gelesen („die Störung schirmt die
  Kernphase des Feldes ab“, Lenz-artig) gäbe das das Daten-Vorzeichen; das ist dieselbe Aussage wie in H259 und keine Herleitung.
- **Volles Modell:** Z01 und Z11 unterscheiden sich nur in den Daten (θ₁₂ +0,07σ gegen +0,22σ beim Versatz, +0,02σ gegen +0,32σ bei der Kraft); beide im
  Fenster. Die Zuordnung ist damit ein Vorhersageband von ±x/2 (bzw. ±x) um −30°, keine Lücke im Fenster.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:** exakte Form des Kernphasen-Produkts; Spiegel-Invarianz; Z01/Z11 kernphasengleich bei gleicher Stärke.
- **Gesetzt (unverändert):** Zuordnung Z01/Z11, Orientierung (L(e₈) gegen R(e₈)) und damit das Vorzeichen, Anteils-Lesart (H261), V = cos 6δ (Kraftlesart).
- **Nachträglich:** Lenz-artige Lesart des Vorzeichens (Abschirmung) ist nach den Daten formuliert.

## Bilanz der Setzungen
Siehe `Bilanz_H254_H262.md`. Ergebnis: Stärke ist seit H261 nicht mehr frei; die offene Wahl sitzt jetzt allein in **einem Bit (Vorzeichen)** und **einer
Zweierwahl (Z01/Z11)**, die beide im Fenster liegen. Kein Ein-Sektor-Prinzip (H257) und keine Kernphasen-Größe (H259, H262) erreicht sie.

## Werkzeuge und Grenzen
Python (k475-Maschinerie), Wolfram exakt. Qiskit und HDL nicht einschlägig. Grenze: geprüft wurde nur die Kernphase des Ladungssektors; eine Größe, die
die Spiegelung um die Kante (0,1) bricht, ist nicht ausgeschlossen (die Ortsgruppe des Vakuums enthält diese Spiegelung nicht; das σ = (0↔2)K aus H257/H258
spiegelt um eine andere Achse).
