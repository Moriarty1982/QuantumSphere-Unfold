# Vorab-Notiz H562 (k831): Ist der Deckel der Stelle die Aussage „ein Potential am Summenfeld“? Ein Grund für ε

**11.12.2026, vor der Rechnung festgeschrieben. Auftrag des Autors (Karte nach H561): „Grund für ε suchen“. OP1, H543.
Modell: Claude Fable 5.2 (Hypothese, Kriterien, Urteil); Rechnung und Buchführung durch ein kleines Modell.**

## Frage
Nach H559 und H560 fehlt der Stelle genau eine Zahl: die Kopplung ε (am Deckel ε = ½ sinh² 2η, am Kettenpunkt 1,238652 ω_T²).
Der Deckel selbst (u² = 0) war eine Bedingung, die eine Dämpfung brauchte. Die Frage hier: Gibt es eine Lesart der Stelle aus dem
Bestand, in der ε keine freie Zahl ist, sondern aus dem Massenterm folgt, und legt sie η fest?

## Vorwissen geprüft
- `stelle_am_deckel_wand_h559/`, `kette_stelle_woerterbuch_h560/`: D = (S/2) + (Δ/2) j + ε i, u² = Δ²/4 − ε², Deckel = Wand, ε offen;
  „kein ungeprüfter Kandidat mehr im Aufbau Kette + Stelle“.
- `predictions/Ergebnis_H74_Stabilitaet_MT.md`: L = ½(q̇₁² − ω₁²q₁²) − ½(q̇₂² − ω₂²q₂²) − ε q₁q₂, stabil für ε < |Δω²|/2; ε frei.
- `predictions/Ergebnis_H77_Lesart_Tachyonbild.md`: Lesart B, im Tachyonbild wechselt der kinetische Teil das Vorzeichen, ein
  Potential ohne Ableitungen behält es; T-Mode ω² = k² − m², M-Mode ω² = k² + m², dieselbe Masse m.
- `hilbert_shift_felder_2026_11_24/gamma_masse_h442`, `chiralitaetssprung_h443`, `ladung_dipol_h445`: Masse = Sprungamplitude nur
  zwischen den Chiralitäten (H = mX); für den Sprung J_B (Zustand gegen sein E↔B-Bild) keine feste Amplitude (H442 widerlegt).
  Ein Weg „ε aus der Sprungamplitude erster Ordnung“ ist damit im Bestand schon ohne festen Wert.
- `op_stelle_aufbau_2026_12_09/` (k771–k813): ε-Liste, „ε das offene Datum“ (k806); Frequenzen der Stelle sind dort
  Auslesefrequenzen (ω_T = ln 2·T_H, ω_M = γ_L ω_T), keine Dispersionsrelationen.
- H543 (v5_r61): Anforderungsposten (C) und (T_U), beide unbesetzt (k798, k802, H560).
- 45°-Stellen des Bestands, die für Teil b geprüft werden: H380 (Kern 45° ⇔ fair unter Zeitumkehr), k776/k778 (45°-Dualität
  tauscht j ↔ k; π-Sprung = diag(+1, −1) auf B± = (CC ± AA)/√2), H296/H297 (Port ½(1 + T)), Postulat Frame-Gleichberechtigung.
- Suche nach „Summenfeld“, „q_M + q_T“ im Repo: nur Kopien-Summenfelder (H298, H396), keine Summe aus M- und T-Bild.

## Aufbau (Massen-Lesart der Stelle, gesetzt)
M- und T-Mode als Bilder **eines** Feldes mit gleichem k und gleicher Masse m (H77, Lesart B):
L = ½(q̇_M² − k² q_M²) − ½(q̇_T² − k² q_T²) − V, mit V = ½ m² (a q_M + b q_T)² als Potential eines gemeinsamen Feldes a q_M + b q_T.
Übersetzung zur Stelle: ω_M/ω_T = cosh 2η, tanh η = β. Mit Φ = q_M + i q_T ist der kinetische Teil ½ Re(Φ̇² − k²Φ²) und für a = b = 1
V = m² (Re e^{−iπ/4}Φ)².

## Hypothese und Kriterien
- **H562a (exakt, nicht blind, von Hand vorab gerechnet):** Die Bewegungsmatrix ist D = k² + m²[(a² − b²)/2 + ((a² + b²)/2) j + ab·i],
  u² = m⁴(a² − b²)²/4 ≥ 0, Frequenzquadrate k² und k² + m²(a² − b²). Kein Wachstum durch Resonanz (u² < 0 kommt nicht vor; instabil nur, wenn k² + m²(a² − b²) < 0); u² = 0 genau bei |a| = |b|, dann Rang 1, Jordan-Block, ω_w = k (die
  Masse fällt aus der Frequenz), ε = ±m². Getrennte Potentiale V(q_M) + V(q_T) (H77 wörtlich) geben ε = 0.
  Erfüllt, wenn zwei Werkzeuge das exakt bestätigen (16 Prüfungen: Matrix, u², Rang, Jordan, ω_w, Grenzfälle a = 0, b = 0).
- **H562b (Urteil am Bestand, blind):** Der Deckel zerfällt in (i) gleiche Gewichte |a| = |b| und (ii) Rang 1 des Potentials
  (ein gemeinsames Feld, gleichbedeutend: nur die 45°-Quadratur von Φ spürt die Masse). Erfüllt, wenn der Bestand **beide** als
  Aussagen führt, die nicht an der Stelle selbst gebildet sind. Nur (i) oder nur (ii) aus dem Bestand: teilweise. Keine: nicht erfüllt.
  Geprüft wird an den oben genannten Stellen (H77, H380, k776/k778, H296/H297, Frame-Gleichberechtigung) im Wortlaut.
- **H562c (blind bis auf die genannten Fälle):** Mit dem Deckel als Identität ist η ↔ k/m: x = k²/m² = (1 + β⁴)/(2β²) (am
  Kettenpunkt x = 1,8073). Liefert die Kette k/m? Vorab feste Liste: k·L = 2πn + s·τ₀ mit L ∈ {Ring 2π/β, Blatt 4π/β,
  Meridian 2π, Ganghöhe π, Tiefe ½ ln 3} in Wandeinheiten, Wandeinheit nach U2 (1/m) oder U1 (2k/m²) aus H560, s = ±1,
  n = 0…12. Jede Wahl ist eine Gleichung für β. Erfüllt, wenn eine Lösung im Fenster (0,54907; 0,54978) liegt **und** nicht
  mehr als 1 Treffer bei Zufall zu erwarten war (Erwartung aus Fensterbreite gegen Streuung der Lösungen mitrechnen).
  Nicht blind (von Hand vorab): Ring, U2, s = +1, n = 2, 3, 4 gibt β = 0,691; 0,527; 0,445; s = −1, n = 2, 3 gibt 0,560; 0,464;
  Ring, U1, s = +1, n = 7 gibt β ≈ 0,5475. Alle außerhalb.
- **H562d (Bericht, kein Kriterium):** k771-Fall (beide kinetischen Vorzeichen positiv) mit demselben Potential; Lage von
  ε/ω_T² = m²/(k² − m²) und von K_St; Verhältnis zu (C) und (T_U) aus H543; was aus Teil b für die Wand der Kette (u² = 0,
  Restannahme) folgt oder nicht folgt.

## Urteilsregel
**Trägt:** a, b und c erfüllt. **Trägt teilweise:** a erfüllt und b ganz oder teilweise erfüllt, c nicht. **Nur umbenannt:** a erfüllt,
b nicht erfüllt („ein Potential am Summenfeld“ ist dann nur ein anderer Satz für ε = Δ/2). **Widerlegt:** a nicht erfüllt.
Erwartung (offen gesagt): a erfüllt, c nicht erfüllt; b ungewiss.

## Frame und Versatz
Rechen-Frame: Moden der Stelle, M-Bild positiver, T-Bild negativer kinetischer Energie (H74, H77 Lesart B); Tachyon-Abbildung
(z ↦ iz), nicht Zeitumkehr. Invariant: u², Rang, Jordan-Struktur. Übersetzt: ω_M/ω_T = cosh 2η und tanh η = β (erklärte Abbildung,
gesetzt); gemeinsames k und m für beide Bilder (neu gesetzt, in der Stelle bisher Auslesefrequenzen); Wandeinheit U1/U2 (H560,
gesetzt). Das m_W-Fenster geht nur als Vergleich in c ein.

## Seed-Liste
Kein Eintrag der Seed-Liste kann durch diesen Test fallen (ε und u² = 0 stehen als Restannahmen der Wandkette bzw. H543 außerhalb
der Zählung). Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Ressourcen
Kleine exakte Rechnung (sympy), Wurzelsuche in einer Variablen; Gegenprobe Wolfram (Teile a und c). RAM vor dem Lauf prüfen.
