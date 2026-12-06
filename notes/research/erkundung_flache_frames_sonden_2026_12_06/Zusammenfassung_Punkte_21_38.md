# Zusammenfassung der Erkundung, Punkte 21–38 (06.12.2026)

Erkundung ohne H-Nummer, keine Hypothese, kein Urteil. Register v5.11.0 und Seed-Liste (6 Zahlen, 1 Bit, 8 Setzungen) unverändert, OP5 offen.
Einzelheiten, Skripte und Ausgaben: `Aufbau_Erkundung.md` (Punkte 1–38) und die `k_*.py` / `k_*_out.txt` in diesem Ordner.

## Kopplungen und OP5 (Punkte 21–23)
- Katalog möglicher Kopplungen (`Kopplungen_Liste.md`).
- Angepasst (Fitting): i·L(Nullteiler) zerfällt in vier 4×4-Blöcke, vier exakte OP5-Kopien (λ = 1) und vier Nullmoden aus dem Kern; das 7D-Kreuzprodukt stört.
- Das volle 16er-System verhält sich wie das Original: Expansion endet bei t ≈ 0,9, J wird in Fenstern wieder positiv.

## Kummer-Fläche und Zuordnung der Sonden (Punkte 24–27)
- 16 Sonden ↔ 16 Knoten der Kummer-Fläche (Konfiguration 16₆, Index-Gruppe F₂⁴); 28 Kummer-Strukturen.
- Die D4-Geometrie des Bildes lässt 2 Strukturen, nie 1; sie unterscheiden sich durch das Radikal auf 𝕆.
- HC auf Licht: in ¼ der Zuordnungen sitzen die Radikale auf E- und B-Halbachse (über 45°, H297, mit den Lichtlinien verbunden).
- Marcs Regel „Radikale = E- und B-Hälfte“: 5376 Zuordnungen, 32 Klassen bis auf GL(3,2), also 5 freie Bits.

## Zeitmatrix, Drehung, Spinoren (Punkte 28–33)
- Vorzeichentafel der Sedenionen als Zeitmatrix: vier Vierer-Kreise (Oktant-Paar, Bahnpaar); nur der Kern-Kreis ist positiv. Das ist eine Eigenschaft der Tafel.
- Kanten als Vierteldrehungen: einseitig (alle links oder alle rechts) sind alle vier Umläufe −1; die Tafel ist die gemischte Lesart (224 von 224). Kein Rahmenwechsel hebt −1 auf.
- Spin-Hebung: mit linken Kanten heben sich alle Umläufe zu −ω = Hebung einer vollen Drehung von G (224 von 224). Gemeinsame positive Zeit für die Spinor-Hälfte ω = −1.
- „Kanten links“ folgt aus der Händigkeit von G, wenn die Kanten mit dem G-Fluss mitgehen sollen (Verflechtung H288); diese Forderung ist Lesart.
- Die zu G passende Zeitmatrix wählt keine der 32 Klassen; feine Einteilungen hängen an der Basis-Konvention.

## Die 5 Bits (Punkte 34–38)
- 4 Bits sind Seiten-Bits: welches Mitglied eines Bahnpaars die Sedenion-Hälfte (+8) trägt (16 Muster, je 2 Sonden auf E, 2 auf B, 4 an Lichtlinien).
- Zwei Muster sind Halbebenen. Die mit Schnitt längs E (Seite = Vorzeichen von B) wird von der Zeitumkehr T (Spiegel an der E-Achse) getauscht.
  Gesetzt: „Sedenion-Hälfte = Halbebene“ und „T tauscht die Hälften“ ⇒ ein Muster, 2 Klassen.
- Das letzte Bit ist die Fano-Lage = Reihenfolge der Sonden auf den Lichtlinien (gemeinsamer Tausch auf allen vier Lichtlinien-Halbachsen, bei k = 1 M ↔ T).
  Es ist keine Händigkeit und nicht der Frame-Tausch J_B (J_B = L(e₈)·C ist die Drehung um 180°; Berichtigung zu Punkt 36 in Punkt 37).
- Der OP5-Lauf sieht das Bit mit G oder L(e₈) gar nicht und mit einem angepassten Nullteiler nur ohne klare Vorliebe. Das Bit bleibt eine Wahl.

## Stand
Gesetzt in dieser Erkundung: HC-Regel (Punkt 27), Halbebene längs E mit T-Tausch (Punkt 35), Kanten gehen mit dem G-Fluss (Punkt 32). Frei: 1 Bit (Fano-Lage).
Nichts davon ist in die Seed-Liste übernommen; ein Test mit H-Nummer wäre der nächste Schritt, um eine dieser Regeln zu prüfen.
