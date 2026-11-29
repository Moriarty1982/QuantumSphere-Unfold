# Ergebnis H263 (k480): Kopie↔Kante-Wörterbuch aus N̂ und Knotenkopie

**Datum:** 2026-11-29. **Vorab:** `Vorab_H263_Kopie_Kante.md` (Commit 721773c). **Urteil nach Vorab: trägt teilweise** (das Wörterbuch trifft eine
Fenster-Zuordnung, aber nicht mit den N̂-Vorzeichen). Python (k480) und Wolfram (k480b) stimmen.

## Befund
- **Das Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ wählt die Zuordnung eindeutig: Z01.** Von den acht Vorzeichenklassen sind nur die beiden
  gleichförmigen (s01, s12, s02) = ±(1, 1, 1) umlauffrei (also S₃-äquivariant im Sinn von H258); beide sind exakt Z01. Z11 wird von keiner Klasse erreicht.
  Mit (+, +, +) liegt die Störung bei −30° − x/2 = −31,1338° im Fenster (Wolfram: Umlauf-Anteil symbolisch 0, Lage numerisch auf 8 Stellen gleich).
- **Volles Modell** (Anteils-Stärke aus H261): θ₁₃ −1,22σ, θ₁₂ +0,07σ, θ₂₃ +1,44σ, δ_CP 101,5° (wie V1 in H261).
- **Vorzeichen:** Das Bit ist jetzt das globale Vorzeichen des Wörterbuchs, also die Orientierung der Ströme relativ zu den Kopien: (+, +, +) gibt das Fenster,
  (−, −, −) den verworfenen Zweig (+148,87°).
- **N̂-Vorzeichen (+, −, +) scheitern** (Lage −70,4°, Umlauf-Anteil ≠ 0). Grund: N̂ hat reelle symmetrische Einträge, keine Ströme; deren Vorzeichen sind
  keine Stromrichtungen. Diese Wahl in der Vorab-Notiz war eine Vermutung; das Urteil folgt ihr trotzdem („trägt teilweise“).

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:** Unter dem Wörterbuch sind nur gleichförmige Vorzeichen umlauffrei; diese sind exakt Z01. Damit ist Z11 ausgeschlossen, sobald Kopie k mit der
  Kante gegenüber Ort k verbunden ist.
- **Gesetzt:** das Wörterbuch selbst. Es fasst zwei bisherige Setzungen zusammen: die Lage der Kopie mit kleinstem |l| auf der Kante (0,2) in N̂ (H173) und die
  Knotenkopie-Regel F3 (H255, Kante (0,1)). Neu ist nur die Vervollständigung Kopie 0 ↔ Kante (1,2), die aus der Symmetrie folgt. Das globale Vorzeichen
  (Orientierung Kopie → Strom) bleibt gesetzt.
- **Nachträglich:** Z01 ist W2Δ aus H254, die seit H254 bekannte Fenster-Lage.

## Was für die Feldgleichung (Fable) offen bleibt
1. **Warum Kopie k zur Kante gegenüber Ort k gehört.** In der G₂-Sprache (H237) wäre das: die k-te G₂-Kopie fixiert die Richtung, die zu Generation k gehört,
   und wirkt auf den beiden anderen. Ein Beweis aus der Oktonionen-/Sedenionen-Struktur fehlt.
2. **Orientierung (Vorzeichenbit):** ob die Kopie ihren Strom im Umlaufsinn von L(e₈) oder R(e₈) trägt. H251/H255/H259 zeigen, dass die Daten im Gegensinn
   zur L(e₈)-Kernphase laufen; ein Prinzip dafür braucht die Feldgleichung.

## Werkzeuge und Grenzen
Python (k475-Maschinerie), Wolfram exakt für Umlauf-Anteil und Lage. Qiskit und HDL nicht einschlägig. Grenze: getestet nur das Wörterbuch „gegenüber“; das
Wörterbuch „Kopie k ↔ eine Kante durch Ort k“ ist nicht S₃-eindeutig (zwei Kanten je Ort) und wurde nicht geprüft.
