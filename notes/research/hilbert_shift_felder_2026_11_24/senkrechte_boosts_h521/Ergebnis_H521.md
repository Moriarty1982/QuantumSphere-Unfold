# Ergebnis H521: Der Bestand hat keinen Träger für Zählregeln als Frames mit senkrechten Boosts; seine Frame-Kugel kennt von jedem Boost nur den Lorentz-Faktor quer zum Feld

**07.12.2026.** Vorab-Notiz `Vorab_H521.md` (Commit 8fbfbbff, vor der Rechnung). Hauptrechnung `k752_senkrechte_boosts.py` (Python), Ausgabe `k752_out.txt`;
Gegenprobe `k752b_gegenprobe.wl` (Wolfram, symbolisch), Ausgabe `k752b_out.txt`. Beide stimmen überein. Teil A nicht blind, Teil B teilweise nicht blind.

## Urteil
**Widerlegt** nach der Vorab-Regel: K1 (Träger) und K2 (Zahlen) sind beide nicht erfüllt.
Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Register v5.11.0 unverändert, OP1 offen.

## Kontrollen
Schub η_sym quer zum Feld gibt b_C = 0,536279415 = 1/γ_L; Norm der Kugel auf 9·10⁻¹⁶; γ_L = 1,864699765; Kramers 0,189138. Der Rest zu A2 ist absolut
1,2·10⁻⁹ bei Energiedichten bis etwa 10⁴ (Boosts bis 0,99 c), relativ 3,7·10⁻¹³. Die Vorab-Schranke 10⁻¹² war absolut gemeint und wird so nicht
erreicht; maßgeblich ist der symbolische Nullrest der Gegenprobe für einen allgemeinen Boost. Die Schranke wird nicht nachträglich umgedeutet,
der Punkt ist hier offen benannt.

## Ergebnis
| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A1 | b_S = 0 für jeden Boost des Feldes von R (symbolisch exakt; 2000 Doppel-Boosts: 3·10⁻¹⁵). Die Bahn von R unter der ganzen Lorentz-Gruppe ist ein Meridian. | K1 | gilt |
| A2 | u/u_R = 1/b_C = 2Γ⊥² − 1 mit Γ⊥² = 1 + (p² + q²)/(1 − v²), exakt. Ein Schub längs des Feldes ändert nichts. | K1 | gilt |
| A3 | Schub a (x), dann b (y): u/u_R = 2 cosh² a cosh² b − 1, exakt. Das ist nicht cosh 2a · cosh 2b. | K1 | gilt |
| A4 | M_x und M_y (je η_sym) haben gegeneinander den Lorentz-Faktor cosh² η_sym = 1,43235, liegen aber im selben Punkt der Kugel (Abstand 0). | K1 | gilt, also **K1 nicht erfüllt** |
| B1 | Gesetz γ ∝ Γ: keine Stufe belegt (nächstes Verhältnis E1/ABCK, 4,7·10⁻³ daneben). Gesetz γ ∝ u: nur Stufe 1 belegt, und zwar durch DL/ABCK selbst. | zwei Stufen über einer Basis | nicht erfüllt |
| B2 | Zwischenwerte 0,173948 (m = 2), 0,156790 und 0,192984 (m = 3): nächste Regeln 5·10⁻³ bis 2·10⁻² daneben | alle Zwischenwerte | nicht erfüllt |
| B3 (nicht blind, nur Bericht) | E2/S1 = 1,365440 gegen √γ_L = 1,365540 (7,4·10⁻⁵, im Fenster). Zufallserwartung bei 55 Paaren und 4 Zielen: 0,5 Treffer. | – | ohne Gewicht |

## Was das heißt
1. **Senkrechte Boosts gibt es, aber der Bestand unterscheidet ihre Frames nicht.** Die Raumzeit des Feldes hat drei Boost-Richtungen. Die Kugel der
   Feldzustände (r70), auf der die Frames R, M, P, T liegen, enthält aber nur Lorentz-Invarianten und den Anteil der strömenden Energie. Deshalb landet jeder
   Beobachter, egal in welche Richtung er sich bewegt, auf demselben Meridian. Zwei Frames, die durch senkrechte Schübe aus R entstehen, sind dort **ein
   Punkt**. „Frame = Höhe“ lässt für senkrecht bewegte Beobachter keine verschiedenen Zählregeln zu. Damit fehlt genau das, was der Satz aus H520 für mehr
   als ein Paar braucht.
2. **Was die Höhe misst.** Die Höhe ist der Lorentz-Faktor Γ⊥ der Bewegung quer zum Feld, gegen R gemessen: 1/h = u/u_R = 2Γ⊥² − 1. Senkrechte Schübe
   multiplizieren Γ⊥ (cosh a · cosh b), sie multiplizieren nicht die Energiedichten. Das ist ein Ruhesystem-Gesetz im Sinn von H520 (Teil b2): Jeder Frame hat
   eine Zahl gegen R, das Verhältnis zweier bewegter Frames ist kein Lorentz-Faktor ihrer Relativbewegung.
3. **Die Zahl γ_L steht in diesem Bild zwischen R und M, nicht zwischen M und T.** γ_L = cosh 2η_sym = u_M/u_R (so schon H296). Im Katalog erfüllt das genau
   ein Paar, DL/ABCK. Weitere Stufen (zwei oder drei senkrechte Schübe, Verhältnisse 3,103 und 4,877) kann der Katalog nicht belegen: Sein größtes Verhältnis
   ist 2,15. Auch mit dem Gesetz γ ∝ Γ oder mit gleichen Schritten zwischen ABCK und DL findet sich keine Kette.
4. **Der Einzeltreffer E2/S1 ≈ √γ_L zählt nicht.** Er war beim Entwurf schon gesehen, ist ein einzelnes Paar (nach H520 ohne Inhalt), hat keine Fortsetzung
   zu einer Kette, und bei 55 Paaren und 4 Zielen ist ein halber Treffer durch Zufall zu erwarten.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, symbolisch):** A1 bis A4; die Formel u/u_R = 2Γ⊥² − 1; senkrechte Schübe multiplizieren Γ⊥.
- **Hergeleitet (numerisch, zwei Rechnungen):** Katalog von elf Regeln und alle Abgleiche in B.
- **Gesetzt bleibt:** γ_DL/γ_ABCK = cosh 2η_sym für ein Paar und die Zuordnung der beiden Regeln zu Frames (S2, Z1).
- **Nachträglich (zählt nicht):** Die Zwischenregel mit linearem Spektrum und halbzahligen Spins ist exakt ln 3/(2π) (KrE = 0,174850); sie liegt 0,5 %
  neben dem Zwischenwert für zwei gleiche Schritte. Die Zahl ln 3 ist im Bestand aus H486/H493 bekannt.

## Einordnung
Die Lesart mit mehreren Raumrichtungen, die H520 offen gelassen hatte, trägt im Bestand nicht. Wer sie will, müsste die Frames neu fassen: als
Vierergeschwindigkeiten statt als Höhen auf der Feldkugel, und dazu Zählregeln, die von der Richtung der Bewegung abhängen. Beides wären neue Setzungen.
Die Frage „Verhältnis zweier Barbero–Immirzi-Werte = Lorentz-Faktor“ ist damit für den Bestand beantwortet: ein Paar, als Setzung.
