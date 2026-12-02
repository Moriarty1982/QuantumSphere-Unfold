# Ergebnis H344 (k571): Zwei Arme am Mittelpunkt vorbei – der Bestand gibt 4m/b, aber über eine gesetzte Kopplung

**Stand 02.12.2026.** Vorab-Notiz `Vorab_H344_Zwei_Arme_Ablenkung.md` (Commit 4ddd551, vor der Rechnung; teilweise nicht blind, dort offengelegt).
Skripte: `k571_test_h344.py` (Python, scipy/sympy; Ausgabe `k571_out.txt`), Gegenprobe `k571b_gegenprobe.wl` (Wolfram Language, anderer Weg: Impulsstoß
erster Ordnung entlang der ungestörten Geraden statt numerischer Geodäten; Ausgabe `k571b_out.txt`). Alle gemeinsamen Zahlen stimmen überein.
Qiskit nicht eingesetzt (keine Schaltung). Kein HDL/MMA-Vergleich. Kein Guard berührt; OP1 bis OP5 bleiben offen.

## Gesamturteil: **trägt teilweise**

| Teil | Ergebnis | Urteil |
|---|---|---|
| K-a | Mit W1/W2 (Einstein–Cartan) ist der Ablenkwinkel rechenbar: Licht 4m/b (numerisch 4,0013 bei m/b = 10⁻⁴, Rest Ordnung m/b), massive Sonden 2m/b·(1/v² + 1), Schwarzschild exakt gleich; größte Abweichung von der Formel 5,8·10⁻⁴ (< 2·10⁻³). Wolfram: b·δ/(2m) = 1/v² + γ exakt. | **trägt**, aber **gesetzt**: γ = 1 kommt aus der Autorentscheidung „Einstein–Cartan“ (r81), nicht aus der Sphaera |
| K-b | Skalar mit Kopplung α: Jordan-Metrik gibt m_K = (1 + α²)m̃, γ = (1 − α²)/(1 + α²); Licht je Kepler-Masse 4m/b·1/(1 + α²); Licht selbst sieht den Skalar nicht (4m̃/b in beiden Rahmen). Cassini (2σ): α² < 3,4·10⁻⁵. Der Bestand gibt keinen Wert für α. | **trägt teilweise** (Struktur, keine Zahl) |
| K-c | Mit b/a = μ = v² (thm:hc-quasiconformal: μ = β²; R 0, M β_sym², P 1, T 1/β_sym²) gilt exakt: große Halbachse (a + b)/a ↔ ART, Kreisradius ↔ Newton, kleine Halbachse (a − b)/a ↔ skalare Gravitation; bei P: 4m/b, 2m/b, 0. Gewichtung mit Energieanteilen (b²/a²) gäbe γ_eff = v², für Licht gleich, für massive Sonden falsch. | **Lesart konsistent**, nicht hergeleitet |

Vorgabe in der Vorab-Notiz war α² < 1,2·10⁻⁵; die Rechnung nimmt die 2σ-Grenze einseitig mit dem Mittelwert (γ − 1 < 2,1 + 2·2,3 = 6,7·10⁻⁵) und
kommt auf 3,4·10⁻⁵. Die Größenordnung ist dieselbe; das Urteil hängt nicht daran.

## Was die Rechnung zeigt
1. **Die Kopplung gibt es inzwischen.** Am 26.11. hieß es „keine Kopplung an eine Metrik im Bestand“. Das stimmte schon damals nur halb: W1 (r81) ist
   Einstein–Cartan mit 16 Weyl-Zuständen und Yang–Mills, W2 (r82) mit Higgs-Dublett ohne nichtminimale Kopplung, die Einstein-Gleichung ist seit
   v4.10.0-r01 (H90) voll nichtlinear hergeleitet und im Vorzeichen korrigiert. Außerhalb der Masse ist die Torsion null (sie ist algebraisch an die
   Spin-Dichte gebunden, r81.1(b)), Eichfelder koppeln ohnehin nicht an sie. Beide Arme, der Maxwell-Arm und der Weyl-Arm, laufen im Strahlengrenzfall
   auf Null-Geodäten des Schwarzschild-Feldes: **4m/b für beide**.
2. **„ART-Arm“ und „Quanten-Arm“ unterscheiden sich im Bestand nicht.** Eine Welle (quantenmechanische Sonde) im selben Feld folgt im Strahlengrenzfall
   derselben Bahn. Unterschiede kämen erst bei Wellenlänge/Stoßparameter (helizitätsabhängige Querverschiebung, „gravitativer Spin-Hall-Effekt“) und in
   Schleifenkorrekturen der Ordnung ħG²M/b³ (Literatur aus dem Gedächtnis, nicht nachgeschlagen, nicht gerechnet). Keine davon steht im Bestand.
3. **Der kleine Austauschterm trägt zur Ablenkung direkt nichts bei.** Zwei Kandidaten im Bestand:
   - der Skalar aus H147 (neutral, masselos, gleich an alle vier Kopien): Licht sieht ihn nicht (Maxwell ist konform, Spur null). Er macht Materie
     schwerer gegeneinander und senkt so den Winkel je gemessener Masse um α²/(1 + α²). Mit Cassini muss α² unter etwa 3·10⁻⁵ liegen.
   - die gerichtete Kopplung g_m des OP5-Vergleichsmodells (r50, H120c): Im Vakuum verlangsamt sie Licht mindestens um ε ≥ √(7g_m²/6); mit der
     Laborgrenze ε ≤ 10⁻¹³ folgt g_m² ≲ 8,6·10⁻²⁷. **Das ist der Wert „um 10⁻²⁶“, an den sich der Autor erinnert** (eine Obergrenze aus Messdaten,
     kein Modellwert). Eine gleichförmige Verlangsamung lenkt nicht ab; nur ein Gradient würde es tun, und der wäre höchstens von der Ordnung 10⁻¹³
     relativ. Einen Wert um 10⁻³⁶ gibt es im Bestand nicht; der Treffer 5,8·10⁻³³ in `OP5_J_Sende_Empfangsports.md` ist dort als Rundungsrest gekennzeichnet.
4. **Die Zwei-Hälften-Lesart wird schärfer als am 26.11.** Im schwachen Feld zerfällt der Winkel in einen Zeitanteil 2m/(b v²) (aus g₀₀) und einen
   Raumanteil 2γm/b (aus g_ij); ihr Verhältnis ist γ·v². In der Sprache von H159 ist der Zeitanteil der Kreisradius a und der Raumanteil der zweite Kreis b
   mit b/a = μ = v². Dann ist der ART-Winkel die große Halbachse a + b, Newton der Kreis a allein, die skalare Gravitation die kleine Halbachse a − b.
   Am Lichtpunkt (a = b) sind das genau die drei Lehrbuchwerte 4m/b, 2m/b, 0. **Zusatz (J-Parität):** Der Tausch J vertauscht |a| und |b|; die große
   Halbachse ist J-gerade (wie alle Energiegrößen in H159), die kleine J-ungerade (wie die Ladung). Weil Gravitation an Energie koppelt, passt die
   J-gerade Wahl, also der ART-Arm. Das ist ein Grund für die Wahl der Halbachse, aber keine Herleitung: die Zuordnung „Ablenkwinkel = Halbachse des
   Schattens“ und „b/a = Geschwindigkeit der Sonde zum Quadrat“ bleiben gesetzt.

## Zusatz nach Autorfrage (02.12.2026, nachträglich, nicht in der Vorab-Notiz): Gravitation im Tachyonsektor
Frage des Autors: „wirkt die Gravitation auf Teilchen/Energien im Tachyonsektor exakt gleich oder stößt sie da ab?“
- **Bestand:** Das T-Bild ist dieselbe Wirkung in zweiter Lesart, (a − b)·S_M (H79, r84.3, Autorentscheidung). Die komplexe Lorentz-Transformation
  Λ(iπ) = diag(−1, 1, 1, −1) lässt die Metrik fest (r84.3(c)); die Vorzeichenkorrektur der Gravitationswirkung (r01) gilt für beide Teile und ändert ihr
  Verhältnis nicht. Konforme Felder (Licht, masselose Fermionen) sehen das Bild auf FRW gar nicht (r84.4). **Keine Abstoßung.** Anders ist nur die
  Stärke: G_N skaliert in der zweiten Lesart mit γ und passt zu keiner der drei Gewichtsregeln (H82/H83).
- **Rechnung (k571 Teil D, k571b):** Eine überlichtschnelle Sonde (raumartige Geodäte) im selben Feld wird **zur Masse hin** abgelenkt, um
  2m/b·(1 + 1/v²): bei v = 1/β_sym (Geschwindigkeit des Dual-Frames) 2,604 m/b (numerisch 1,30204 bzw. Schwarzschild exakt 1,30211 gegen Formel 1,30185
  in Einheiten 2m/b), für v → ∞ bleibt nur der Raumanteil 2m/b. In der Halbachsen-Lesart ist das der T-Frame mit μ_T = 1/β_sym² = v_T².
  Nebenbei: Der Winkel der T-Sonde ist gleich dem der M-Sonde mit vertauschter Rolle von Zeit- und Raumanteil (1 + β_sym² in Einheiten 2m/b
  gegen 1/β_sym² + 1 in Einheiten 2m/(b v²)); das ist der Tausch μ ↔ 1/μ aus H159, nachträglich bemerkt.

## Zusatz 2 nach Autorfrage (02.12.2026, nachträglich): Teilchen oder Antiteilchen in der zweiten Sonde?
Frage des Autors: „Besteht die zweite Sonde aus normalen oder Antiteilchen?“
- **Bestand:** Nicht festgelegt. Im W1-Bild ist der zweite Arm dasselbe Feld; in der Halbachsen-Lesart ist er der gegenläufige Kreisanteil
  b·e^{−iφ}. Dieser trägt die entgegengesetzte Ladung (Q = ω(a² − b²), H159) und wird vom Tausch J mit dem ersten vertauscht. In der Ladungs-Lesart ist
  er also antiteilchen-artig, eine Zuordnung zu Antimaterie im Sinn von C ist aber nicht gezeigt.
- **Folge für den Ablenkwinkel (ohne neue Rechnung, aus Teil C):** Zählt der gegenläufige Anteil mit gleichem Vorzeichen, ergibt sich die große
  Halbachse a + b, also der ART-Arm mit 4m/b. Würde er abgestoßen, also mit umgekehrtem Vorzeichen zählen, ergäbe sich die kleine Halbachse a − b. Das ist
  die skalare Gravitation mit 0 bei P. „Antiteilchen fallen nach oben“ ist in dieser Lesart dasselbe wie der Nordström-Arm, und den schließen die
  Lichtablenkung (γ = 1 auf 10⁻⁵) und ALPHA-g (Antiwasserstoff fällt nach unten, 2023; aus dem Gedächtnis, nicht nachgeschlagen) aus. Im Bestand
  (W1, CPT-verträglich) fallen Teilchen und Antiteilchen gleich.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (Lehrbuch, nachgerechnet):** δ = (2m/b)(1/v² + γ) für alle v (auch v > 1), γ(α) des Skalars, Cassini-Grenze, Halbachsen-Identitäten.
- **Gesetzt:** γ = 1 über Einstein–Cartan (Autorentscheidung r81); μ = β² (thm:hc-quasiconformal); Zuordnung Ablenkwinkel ↔ Halbachse; Kopplung α
  des H147-Skalars (offen).
- **Nachträglich gefunden:** J-Parität als Grund für die große Halbachse; Tachyon-Sonde (Teil D) und der Tausch μ ↔ 1/μ.

## Bilanz und Weggabel
Der Test kann jetzt gerechnet werden, aber er prüft die Sphaera nicht: das Ergebnis 4m/b ist die eingesetzte ART. Eine echte Vorhersage entstünde nur,
wenn der Bestand **γ** oder **α** selbst festlegt. Mögliche nächste Schritte:
1. **Halbachsen-Lesart als Kopplung ausbauen:** prüfen, ob eine Wirkung, in der die Sonde an die große Halbachse ihres Schattens koppelt, für massive
   Sonden γ = 1 erzwingt (dann wäre die Einstein–Cartan-Wahl hergeleitet). Erst Rückwärtssuche, dann Test.
2. **α aus H147:** die Kopplung des Rest-Skalars an Materie über die vier Kopien normieren (c ∘ c = (1, 1, 1, 1)) und gegen die Cassini-Grenze stellen.
3. **Ruhen lassen** (Empfehlung, falls kein neuer Baustein kommt): Ergebnis festhalten, Idee 1 bleibt Lesart mit klarer Form.

Vergeben: H344, k571, k571b. Nächste freie Nummern: H345, k572 (H343/k570 im Vorzeichen-Thread).
