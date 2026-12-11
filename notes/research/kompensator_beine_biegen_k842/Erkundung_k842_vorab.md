# Erkundung k842 (vorab, 11.12.2026): Beine des Kompensators verbiegen

Status: **Erkundung**, kein Urteil, keine H-Nummer. Auftrag des Autors: prüfen, wie man die einzelnen Beine verbiegen müsste,
damit beide Kreise (Kernwörter und Generationsfelder) übereinander passen. Anschluss: k841, H570. Kein Seed-Eintrag kann fallen.

## Lesart (gesetzt)
Ein Bein ist eine Spiegelung J = U J_B Uᵀ. In k841 war U = e^{tG}: ein Parameter je Bein, der Kern (Rate 3/2) und Richtungen (Rate 1/2) starr koppelt.
„Verbiegen“ = zweiter Parameter je Bein, der den Kern gegen die Richtungen dreht: U = e^{tG} e^{sK} mit K = (L8 + R8)/2
(erwartet: K = 0 auf den 14 Richtungen, Drehung im Kern; wird geprüft). t stellt das Bein auf ein Feld, s biegt es im Kern auf eine Wortmarke.

## Was gerechnet wird
Für Baum δ = π/12 und gemessen δ = π/12 − φ, Lage (N): je Bein k das t_k, das Feld k einseitig schließt, und die Biegung s_k,
die den festen Kernstrahl auf die Marke 0°, 60° oder 120° legt. Dann Zählung: schließen die drei gebogenen Beine alle 414 Kernwörter und alle drei Felder zugleich?

## Erwartung vor der Rechnung
Die Felder schließen bei t_k = 60° + 120°·k (Baum, aus k841), dort steht der Kernstrahl bei 135°. Nötige Biegung also 45° − 60°·k am Baum,
allgemein 3δ − 60°·k (Kernphase = 3δ, bekannte Beziehung). Die drei Beine wären dann die drei Kopien (Schritt 120° in t), nur dass der Kern
je Kopie um 60° statt 180° mitgeht. Frage: Ist das ein bekannter Erzeuger des Bestands (z. B. L8 allein statt G)?

Werkzeuge: Python Hauptrechnung, Wolfram exakt für die Winkel. Rechen-Frame: Algebra 𝕊.
