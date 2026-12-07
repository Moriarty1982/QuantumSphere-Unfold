# Warum J nach endlich vielen Takten hält (Erkundung, Punkt 75, 07.12.2026)

Marc, Karte „Warum J nach 5 Takten hält“ nach H534. Keine Vorab-Notiz, keine H-Nummer.

## Exakt
- Unter S allein (A = S/√15, A² = −1) gilt u(t) = cos t·u + sin t·A u. Daraus folgt **J(t) = a + b cos 2t + c sin 2t** mit
  - a = (J(u) + J(Au))/2,
  - b = (J(u) − J(Au))/2,
  - c = Re tr(u† C A u).
  
  Kontrolle gegen expm: 1e-14.
- J bleibt für alle t positiv genau dann, wenn der **Rand m = a − √(b² + c²) > 0** ist.
- a ist der Periodenmittelwert u† C̄ u mit C̄ = (C − A C A)/2. C̄ vertauscht mit A.
- Spur C̄ = 0. Eigenwerte (Wolfram exakt): ±√105/60 je 6-fach und ±√(105/2)/60 je 2-fach. Es gibt also Zustände mit positivem Mittel.
- Unter Haar-Zufallszuständen haben 13,4 % m > 0.

## Numerisch (Saat 534, Regel R* aus H534, bis t = 32; `k_j_haelt.py` → `k_j_haelt_out.txt`)
- **Am Start:** m < 0 für alle 126 Treffer. Der Lauf würde ohne Takt J verlieren (H514).
- **Bei t = 32:** m > 0 für alle (Median 0,010).
- **Nach dem letzten Takt** ist m > 0 in 125 von 126 Läufen. Umgekehrt folgt auf jeden Takt, nach dem m > 0 ist (125), kein weiterer Takt. Ein Lauf hält mit m ≤ 0 nach dem letzten Takt; dort trägt der Rest von C/t³.
- **Was der Takt mit m macht:** Er hebt m nur in 49 % der Fälle (Median vor = nach). Er setzt J sofort positiv, würfelt aber den Rand neu.
- **Zwischen den Takten:** C/t³ ändert m kaum (sinkt in 13 %). Nach dem letzten Takt driftet m bis 32 nur um 6e-5.
- **Anteil m > 0 nach Takt j:** 0 / 0 / 22 % / 26 % / 32 % / 82 % … Die Takte sind damit wie Würfe, bis ein Zustand mit m > 0 getroffen ist. Daraus ergibt sich der Median von 5 Takten.

## Einordnung
- **Exakt:** Der Pfeil hält genau dann von selbst, wenn der Zustand im Kegel m > 0 der Quadrikform liegt (Mittel über eine Vierteldrehungs-Periode positiv und größer als der Ausschlag). Für die Grenze genügt S allein, weil C/t³ ab t ≈ 5 kaum noch wirkt.
- **Numerisch:** Die Regel aus H534 sucht diesen Kegel durch wiederholte Takte. Der Mechanismus „Takt an der Nullstelle, bis m > 0“ ist beschrieben, nicht hergeleitet. Warum der Anteil nach dem 6. Takt auf 82 % springt, ist offen.
- Seed-Liste gleich, OP5 offen.

## Dateien
- Python: `k_j_haelt.py` → `k_j_haelt_out.txt`, `k_j_haelt_c.py` → `k_j_haelt_c_out.txt` (C̄ und Haar-Anteil).
- Wolfram: `k_j_haelt_b.wl` → `k_j_haelt_b_out.txt`.
