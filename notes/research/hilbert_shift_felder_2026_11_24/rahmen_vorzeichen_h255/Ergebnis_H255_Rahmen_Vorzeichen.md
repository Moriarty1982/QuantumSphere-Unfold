# Ergebnis H255 (k472): Faktor 2/3 aus der Rahmenbasis, Vorzeichenbit aus der Orientierung von H251

**Datum:** 2026-11-29. **Vorab:** `Vorab_H255_Rahmen_Vorzeichen.md` (Commit 6883c6c, vor der Rechnung). **Rechnung:** `k472_test_h255.py` → `k472_out.txt`;
**Gegenprobe:** `k472b_gegenprobe.wl` → `k472b_out.txt` (Wolfram, eigener Aufbau ohne Sedenionen, exakt in x; alle Werte stimmen auf 10 Stellen).

**Urteil nach Vorab: trägt teilweise** (A nur mit neuer Setzung, B nicht erfüllt).
- **Teil A (Stärke): trägt teilweise.** Der Faktor 2/3 folgt **nicht** aus der dualen Rahmenbasis: Dieselbe Lesart auf N̂ angewandt verschiebt
  Δm²₂₁/Δm²₃₁ von 0,0308 auf 0,0757 (55σ) und ändert die Zweigwahl. Was trägt, ist die **Knotenkopie-Regel F3**: Nur die Kopie, deren Überlapp am Baum
  verschwindet (Kopie 2), legt ihre Änderung auf ihre Kante. Das gibt genau a = −30° und κ = 2√(2/3)·sin x, also κ/κ*(iv) = 1,0244 (+2,4 %). Das ist eine
  neue Setzung und in der Sache Regel (iii) in anderer Form: κ_F3/κ_iii = cos x exakt.
- **Teil B (Vorzeichen): nicht erfüllt.** Die zyklische Orientierung O+ (0→1→2), die H251 der Linksmultiplikation L(e₈) zuordnet, bringt keinen
  Kandidaten ins Fenster. Nur die Gegenrichtung O− (R) setzt F3 auf −30°. Das Vorzeichenbit der Störung ist also **nicht** dieselbe Wahl wie L(e₈),
  sondern die entgegengesetzte (unter der Zuordnung O± ↔ L/R über das Produkt P₀₁P₁₂P₂₀).
- Eingefrorene Vorhersagen (Register v5.6.0) sind nicht berührt. OP4 bleibt offen, φ bleibt Messzahl.

## Befunde
**Exakt (Wolfram, nicht blind):**
- Rahmenmetrik g_kl = cos(2π(k−l)/3), Eigenwerte 3/2, 3/2, 0; (3/2)g⁺ = Projektor. Koeffizienten der Feldrichtung c = (2/3)·o, Überlappe o = g·c.
- Δo = (y/2 − √3y²/4, y/2 + √3y²/4, −y) + O(y³) mit y = x; Summe exakt null. Am Baum ist o₂ = 0: die Knotenkopie.
- W2Δ unter (d4): κ = 2√(3 − 3cos x); unter (d4) ist W2Δ in G_anti das 3/2-fache des Einzelkantenstroms der Knotenkopie (erste Ordnung).

| Kandidat | (d4), H254 | O+ zyklisch (L) | O− antizyklisch (R) | κ | Stärke-Kriterium |
|---|---|---|---|---|---|
| W1 (Strom) | +147,73° | −168,12° (Umlauf 0,50) | +11,89° | √6 bzw. 2,117 | – |
| W2Δ (= F2, Faktor 1) | +148,87° | −168,62° | +11,38° | 0,0969 bzw. 0,0846 | – |
| F1 = (2/3)·W2Δ | +148,87° | −168,62° | +11,38° | 0,0646 bzw. 0,0564 | Konsistenz verletzt (N̂: 55σ) |
| F3 Knotenkopie | +150,00° | +150,00° | **−30,00°** | 2√(2/3) sin x = 0,06461 | **+2,44 %** gegen κ*(iv) |

- Unter O± bekommen W1, W2Δ und F1 einen Umlauf-Anteil; nach dessen Abzug liegen sie bei −168,6° bzw. +11,4°, außerhalb des Fensters.
- F3 ist unter (d4) und O+ identisch, weil die Knotenkopie auf der Kante (0,1) liegt, die in beiden in derselben Richtung läuft.
- **B2, volles Modell:** F3 bei −30° mit eigener Stärke: θ₁₃ 0,02186 (−1,10σ), θ₁₂ 0,30453 (+0,14σ), θ₂₃ 0,49443 (+1,44σ), δ_CP 101,15°,
  m_ββ 3,923/3,427 meV. Mit Regel (iv) identisch zur Referenz H252.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zweifach gerechnet):** Rahmenfaktor 3/2; Δo in x; die Lagen unter (d4)/O±; κ_F3 = 2√(2/3) sin x = cos x · κ_iii(−30°);
  F1-Lesart auf N̂ verletzt die Massen (55σ).
- **Widerlegt:** 2/3 aus der dualen Rahmenbasis (Teil A, F1); das Vorzeichenbit als L(e₈)-Orientierung (Teil B).
- **Gesetzt (neu):** Knotenkopie-Regel F3; Orientierung O− für das Vorzeichen. Die Zuordnung O+ ↔ L(e₈) selbst ist eine Lesart (über das Produkt
  P₀₁P₁₂P₂₀ in H251).
- **Nicht blind:** Teil A und F3 in Teil B (von Hand vorab, so ausgewiesen). Blind waren die Lagen von W1, W2Δ, F1 unter O± und B2.

## Bilanz der Setzungen (Pflicht nach H254 und H255, je „trägt teilweise“ zur selben offenen Voraussetzung)
Offene Voraussetzung: **Lage, Vorzeichen und Stärke der θ₁₂-Störung im geladenen Sektor** (OP4).

| Runde | gesetzt | hergeleitet | wohin die offene Wahl wanderte |
|---|---|---|---|
| H249 | Lage −30° als Halbschritt, Vorzeichen | G_anti dreht ℤ₃ um −120° | Lage → Halbschritt-Raster |
| H250 | – (widerlegt) | Fourier-Dual nicht eichinvariant | Lage nur relativ zum neutralen Sektor |
| H251 | Kernphasen-Bedingung, L(e₈) | θ₁₂-Steigung −1 (Daten-Vorzeichen) | Vorzeichen der Steigung → Chiralität von D |
| H252 | Regel (iv) „θ₁₃ fest“ | (iii) folgt nicht aus H207 | Stärke → Regel (iv) |
| H253 | – (widerlegt) | G_anti = geladen, T-ungerade; Nabe = e | Kandidat muss an Strom koppeln |
| H254 | (d3), (d4), (d5); Vorzeichen c₂ | f_anti = 1, Lagen −150°+δ_ν, 150°−x, 150°−x/2 | Lage → W2Δ, Bit c₂, Stärke-Faktor 2/3 |
| H255 | Knotenkopie F3, Orientierung O− | 2/3 nicht aus Rahmen; κ_F3 = cos x·κ_iii | Lage und Stärke → F3; Bit → O− (≠ L) |

- **Ist das Ziel selbst gesetzt?** Teilweise. Das Fenster [−40°, −18°] kommt aus den Daten; die Punktlage (−27,7°, −30°, −31,1°, −32,3°) aber
  nicht: θ₁₂ unterscheidet sie um weniger als 0,4σ. Die Suche nach der „genauen Lage“ optimiert also eine Größe, die heute keine Messung festlegt.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Ja, zum Teil. Das Vorzeichenbit existiert nur im Wörterbuch Kopie ↔ Kante ((d3),
  Orientierung (d4)/O±) der Ein-Feld-Form (H173). Ohne dieses Wörterbuch gibt es kein Bit, aber auch keine Lage.
- **Stillschweigend gewählte Weggabel:** In H251 wurde die θ₁₂-Steigung über L(e₈) festgelegt, für die Störung selbst wurde κ > 0 angenommen. H255
  zeigt, dass beide Vorzeichen unter derselben Orientierungslesart verschiedene Händigkeiten verlangen (L für die Steigung, R für die Störung).
  Entweder ist die Zuordnung O± ↔ L/R falsch gelesen, oder das Vorzeichen der Störung ist ein eigenes, unabhängiges Bit.
- **Netto:** F3 ersetzt zwei Setzungen (Halbschritt-Lage `anchor-hub-or-tree` mit Baum, Stärke-Regel `theta13-fixed-by-phi`) durch eine
  (`node-copy`), das Vorzeichenbit bleibt. θ₁₃ ist dann keine Eingabe mehr, sondern Folge (−1,10σ statt −1,50σ).

## Weggabel für den Autor
1. F3 (Knotenkopie) als eine Setzung übernehmen, das Vorzeichenbit offen als Bit führen, den Strang ruhen lassen, bis JUNO θ₁₂ schärfer misst oder
   die Feldgleichung ein Orientierungsprinzip liefert (empfohlen).
2. Weiter nach einem Prinzip für das Vorzeichenbit suchen (z. B. Orientierung der Kanten aus der Feldgleichung selbst statt aus P₀₁P₁₂P₂₀).
3. Beim bisherigen Stand bleiben (Regel (iv), Halbschritt −30°) und F3 nur als Lesart vermerken.

## Werkzeuge
Python (numpy/scipy, Maschinerie k471/k466), Wolfram exakt. Qiskit und HDL-Vergleich nicht einschlägig.

Vergeben: H255, k472. Nächste frei: H256, k473.
