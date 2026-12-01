# Ergebnis H266 (k483): Händigkeitsregel für Kopien-Ströme

**Datum:** 2026-11-29. **Vorab:** `Vorab_H266_Haendigkeit.md` (Commit 4dfe13f), davor `Bilanz_H263_H265.md`. **Urteil nach Vorab: trägt teilweise**
(T3 stützt die Matrix-Konvention nicht). Inhaltlich: **Unter der Matrix-Konvention gibt die Händigkeitsregel den verworfenen Zweig; „gleiche Hand“ gibt die
Daten.** Python (k483) und Wolfram (k483b) stimmen.

## Befund
- **T1 (exakt, symbolisch):** Auf dem Kern span{1, e₈} ist L(e₈) = R(e₈). Auf den Kopien-Richtungen ist L(e₈) = −R(e₈); L(e₈) dreht u_θ(p) auf
  u_{θ−90°}(p), R(e₈) auf u_{θ+90°}(p). Die Hand ist also nur auf den Richtungen sichtbar, nicht auf dem Kern (passt zu H247: reine Richtungsdrehung (L − R)/2).
- **T2 (Vorzeichenkette):** Mit (i) E_ab ↔ u_a u_b (Zeile = linker Faktor) und dem Flavor-i als e₈:
  - **gleiche Hand** (i wirkt wie die Masse als L(e₈), H265 T4): s = +1, das Fenster (−31,13°, Daten);
  - **Händigkeitsregel** (i wirkt auf den Richtungen als R(e₈)): s = −1, der verworfene Zweig (+148,87°, θ₁₃ −22σ).
- **T3 (blind):** Die Kopien-Multiplikation gibt (Kante 01)(Kante 12) = +u₁(p × q) und umgekehrt −u₁(p × q), beide mit Gewicht 1. Matrizen geben
  E₀₁E₁₂ = E₀₂ und E₁₂E₀₁ = 0. Welches Vorzeichen E₀₂ trägt, hängt an der Wahl des Vektors der Kante 02; T3 entscheidet die Konvention (i) also nicht.

## Lesart
Die Daten verlangen, dass Flavor-Ströme und Masse **dieselbe** Hand haben, wenn Matrizen von links wirken (Konvention (i)). Mit der umgekehrten Matrix-Konvention
(Zeile = rechter Faktor) wäre es umgekehrt, und die Händigkeitsregel würde passen. Das Bit sitzt damit in einer einzigen Frage: **Wirken die Flavor-Matrizen
auf die Oktonion-Richtungen von links oder von rechts, relativ zur Masse?** Eine Herleitung aus der Chiralität der schwachen Ströme gibt das Modell nicht her:
Es enthält keinen Chiralitätsprojektor, der Flavor-Ströme mit einer Multiplikationsrichtung verbindet.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:** L = R auf dem Kern, L = −R auf den Richtungen; L(e₈) = Drehung um −90° im Kopien-Kreis.
- **Gesetzt:** Matrix-Konvention (i) E_ab ↔ u_a u_b; Flavor-i ↔ e₈ (H265 T4); Kopie = Generation (H265).
- **Ergebnis der Kette (keine neue Setzung):** gleiche Hand ⇒ Daten; Händigkeitsregel ⇒ verworfener Zweig, beides unter (i).
- **Offen (für Fable):** ein Prinzip, das die Wirkrichtung der Flavor-Matrizen auf die Oktonion-Richtungen festlegt (z. B. aus der Feldgleichung: Wirkt der
  Flavor-Index wie der Ableitungsindex über L(u_θ(eᵢ)) in D_θ, H247? Dann wäre „links“ und damit „gleiche Hand“ vorgegeben). Dieser Hinweis ist ungeprüft.

## Werkzeuge und Grenzen
Python (eigene Sedenionen), Wolfram symbolisch. Qiskit und HDL nicht einschlägig. Grenze: Die Kette verbindet Flavor-Matrizen und Oktonion-Produkte über
gesetzte Identifikationen; ein Rechenweg aus einer gemeinsamen Wirkung fehlt.
