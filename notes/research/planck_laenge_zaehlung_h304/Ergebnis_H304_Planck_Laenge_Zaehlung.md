# Ergebnis H304: Exponent der Frame-Planck-Länge aus der Zählung

**Stand:** 30. November 2026. **Erkundung, überwiegend nicht blind** (Vorab-Notiz `Vorab_Notiz_H304_Planck_Laenge_Zaehlung.md`, Commit 262cf96).
**Urteil: trägt** (nach dem Kriterium der Vorab-Notiz). Register v5.7.0 unverändert.

## Frage
Marc (30.11.): Wenn die Planck-Länge zum Photon hin kleiner ist, was ändert sich? Im Bestand stehen zwei Exponenten:
`thm:planck-photon` mit γ_L^(−3/2) (aus k(ħ) = 1, k(G_N) = 2, r19) und H82 mit γ_L^(±1/2). r64 hatte festgestellt, dass der erste
das Zählverhältnis doppelt benutzt. Hier wird gefragt, welchen Exponenten die Zählung selbst liefert.

## Befund
Horizont fester Fläche A, Flächenspektrum 8πγℓ_P² Σ√(j(j+1)); der Dual-Frame T zählt nur j = ½ (Gewicht 2), der Materie-Frame M alle Spins
(Gewicht 2) (r63.1).

| Größe | Python k528 (Gitter 1e-3) | Wolfram k528b | Erwartung |
|---|---|---|---|
| γ_min, γ_BI, γ_L | 0,1273840231; 0,2375329580; 1,86469976 | 0,127384023141; 0,237532957966; 1,86469976461 | r63.1 |
| Steigung ln N_M | 1,49263 (1,1·10⁻⁴ über 2πγ_BI; 5·10⁻⁵ bei Gitter 5e-4) | Pol s₀ = 1,492463591 | 2πγ_BI |
| Verhältnis der Steigungen M/T | 1,864907 (1,1·10⁻⁴ neben γ_L) | per Definition γ_L | γ_L |
| Betrag des Exponenten | 0,50009 (0,50004 bei 5e-4) | ½ | ½ |
| lokaler Exponent L1 bei A/4ℓ_P² ≈ 50 / 75 / 150 / 224 | 0,474 / 0,489 / 0,493 / 0,494 | 0,474 / 0,489 / 0,493 / 0,494 | → ½ |

1. **Die Zählung liefert den Exponenten ½, nicht 3/2.** Für große Flächen ist das Verhältnis der Zustandsdichten exakt γ_L = γ_BI/γ_min,
   die Planck-Fläche skaliert also mit γ_L^(±1), die Länge mit γ_L^(±1/2). Bei endlichen Flächen liegt der lokale Exponent etwas unter ½
   (0,474 bei A/4ℓ_P² = 50) und läuft von unten auf ½ zu, nie in Richtung 3/2. Kriterium erfüllt (Abweichung < 10⁻³ asymptotisch, < 0,05 ab 50).
2. **Das Vorzeichen hängt an der Lesart, nicht an der Rechnung:**
   - L1 (ein gemeinsames γ, Planck-Länge als Entropie-Zelle): T zählt weniger Zustände je Fläche, also ist seine Zelle größer:
     ℓ_T = √γ_L · ℓ_M = 2,21·10⁻³⁵ m.
   - L2 (jeder Frame mit eigenem γ, sodass S = A/4ℓ_P² überall gilt; Planck-Länge als kleinste Flächenlücke): ℓ_T = ℓ_M/√γ_L = 1,18·10⁻³⁵ m,
     also **kleiner**, wie Marc es erwartet.
   - Zum Vergleich thm:planck-photon: 6,35·10⁻³⁶ m (γ_L^(−3/2)); von der Zählung nicht gestützt.
3. **Nur M und T tragen eine Zählung.** Ruheframe R und Lichtpunkt P haben keine (r63, Frame-Tabelle). Für das „Photon“ im engen Sinn liefert
   die Zählung also keinen Wert; thm:planck-photon meint nach r24 den Ruheframe. Wer R einen Wert gibt (etwa Mitte der Rapidität), setzt ihn.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Betrag des Exponenten ½ aus den Zählregeln von r63 (exakt asymptotisch, numerisch bei endlicher Fläche).
- **Gesetzt:** die Zählregeln selbst (r63, OP1 offen); die Lesart L1 oder L2 (was „Planck-Länge eines Frames“ heißt); die Gleichheit der
  physikalischen Fläche in beiden Frames.
- **Nicht blind:** die Grenzwerte standen vorab analytisch fest. Blind war nur der Verlauf bei endlicher Fläche.

## Folgen
- Der Widerspruch thm:planck-photon (3/2) gegen H82 (½) löst sich in der Zähl-Lesart zugunsten von ½ auf. Die k-Werte von r19 (k(G_N) = 2)
  bekommen aus der Zählung keine Stütze (wie H82b, H83).
- Mit L2 und ½: −ln(Λℓ_P²) im Dual-Frame 280,5 statt 279,9 (Materie-Frame); keine Zahl dieser Größe im Bestand (r56.3 bleibt).
- Keine Registerzeile enthält ℓ_P; k525–k527 bleiben unverändert.

**Weggabel für Marc:** L2 (kleiner beim Dual-Frame, Flächenlücke) oder L1 (größer, Entropie-Zelle) als Lesart der Frame-Planck-Länge;
oder beides offen lassen. Empfehlung: L2 nur als Lesart vermerken, solange keine Messung zwei Frames vergleicht; Statusnotiz zu thm:planck-photon
in einer späteren Companion-Runde („Zählung gibt ½“).

## Dateien
`Vorab_Notiz_H304_Planck_Laenge_Zaehlung.md`, `k528_zaehlung_planck.py`, `k528_out.txt`, `k528_out_h5e-4.txt`, `k528b_gegenprobe.wl`, `k528b_out.txt`.
Werkzeuge: Python (exakte Rekursion auf Gitter, T exakt geschlossen), Wolfram (γ per FindRoot mit 30 Stellen, dominanter Pol der
Laplace-Transformierten als unabhängige Asymptotik). Qiskit nicht nötig (keine Schaltung). Vergeben: H304, k528. Nächste frei: H305, k529.
