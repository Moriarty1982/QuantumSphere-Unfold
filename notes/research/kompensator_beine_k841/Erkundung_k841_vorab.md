# Erkundung k841 (vorab festgehalten, 11.12.2026): zwei Kreise, zusätzliches Bein

Status: **Erkundung**, kein Test mit Urteil, keine H-Nummer (Auftrag des Autors: „Wir spielen jetzt ein wenig rum“).
Anschluss: H570 (k840), Nachtrag k840c. Strang Z2. Seed-Liste: kein Eintrag kann durch eine Erkundung fallen.

## Idee des Autors
Zwei übereinander liegende Kreise (Marken der Kernwörter bei 0°/60°/120°, Abschlussstrahlen des Kompensators im Abstand 90°)
gegeneinander verschieben, bis sie sich decken; dem Kreis, dem „ein Bein fehlt“, ein zusätzliches Bein einsetzen.

## Lesart (von mir gewählt, gesetzt)
Der Kompensator-Kreis hat zwei Beine (die zwei Eigenstrahlen der Spiegelung J_B,t im Kern, Abstand 90°), der Wort-Kreis drei
Marken (Abstand 60°). Das fehlende Bein sitzt also beim Kompensator. Bauarten, alle aus dem mit dem Fluss mitgeführten J_B,t = e^{tG} J_B e^{−tG}:

- A (Bestand, H570): eine Spiegelung, Abschluss [J, P_ψ] = 0. Zwei Strahlen.
- B (drei Stellungen): drei Spiegelungen im Abstand 20°, geschlossen, wenn eine schließt. Sechs Strahlen.
- C (drittes Bein): drei Spiegelungen im Abstand 40°, Abschluss einseitig Jψ = ψ (nur der feste Strahl zählt). Drei Strahlen im Abstand 60°.
- D (Vergleich): eine Spiegelung, einseitig. Ein Strahl.

## Was gezählt wird
Für t₀ im Raster 0,5°, Baum δ = π/12 und gemessen δ = π/12 − φ: Zahl der geschlossenen Kernwörter der Lage (N) (Grad 2, 4, 6)
und der Lage (G) (Grad 2 bis 6), Zahl der geschlossenen Generationsfelder (gemeinsames t und kopienweise t_k = t₀ − 4πk/3).

## Fragen
1. Sind die drei Stellungen die Kopien-ℤ₃? Erwartung vor der Rechnung: nein. Der Kernblock von J_B,t hat in t die Periode 120°,
   der Kopienschritt 120° wirkt im Kern also gar nicht; die Schritte 20° bzw. 40° sind ein Sechstel bzw. Drittel davon.
2. Schließt Bauart C alle Kernwörter (N) in einer Stellung? Erwartung: ja (414 von 414), und kein Wort der Lage (G) am gemessenen δ.
3. Schließen in derselben Stellung auch die Felder? Erwartung offen (bei A stehen Felder und Wörter um die Viertelphase versetzt).
4. Trennt die Beinzahl (N) von (G), oder nur die Stellung? Erwartung: nur die Stellung, die Beinzahl allein wählt nicht.

Werkzeuge: Python (numpy, scipy) als Hauptrechnung, Wolfram exakt für die Kernblock-Formeln. Rechen-Frame: Algebra 𝕊, keine Frame-Übersetzung.
