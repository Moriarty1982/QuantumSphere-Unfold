# Vorab-Notiz H491 · Welche Messgröße trennt ½ ln 3 vom Registerwert β_sym = 0,5494056?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (je Kriterium vermerkt). Anlass: Der Autor wählte am 06.12.2026 um
03:04 MEZ auf der Entscheidungskarte „Was trennt die zwei Zahlen? (H491)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung,
Gegenprobe und Fundstellen: kleines Modell (Sonnet-Subagent), Python `k722_trennung_h491.py` → `k722_out.txt`, Wolfram
`k722b_gegenprobe.wl` → `k722b_out.txt`.

## Frage
Zwei Zählungen liegen im Fenster von m_W: das Zählpostulat des Registers (Gewicht 2, Casimir-Fläche; β_sym = 0,5494056, m_W = 80,3615 GeV)
und die Kette H485 bis H490 (β = ½ ln 3 = 0,5493061, m_W = 80,3572 GeV, nicht registriert). Abstand Δβ = 1,0·10⁻⁴. Frage: Welche Messgröße
außer m_W unterscheidet die beiden, heute oder absehbar, und wie genau müsste sie gemessen sein?

## Vorwissen geprüft
- Register `qam/recipes/data/register_v5_11_0.json`: β_sym steht ausdrücklich in H15 (m_W = 80,3615 ± 0,0018 GeV), H96 (Ω_m = β² = 0,30185),
  H9 (sin²θ₁₂ = β²/cos²θ₁₃ = 0,30862 ± 0,00018), H112 (Gleichheit beider Stellen); Modellstand: γ_L = 1,8646998, γ_M = γ_BI = 0,2375330.
  `not_registered`: m_W = 80,3572 GeV für ½ ln 3; einseitige Schranke m_W ≥ 80,3572 GeV „kein Test“.
- H271 (r81): ½ ln 3 bei −0,68σ, Zählpostulat +0,13σ gegen den damaligen m_W-Wert; nicht blind.
- H316, H355: Die Nähe beider Zahlen folgt nicht aus der Zählregel; 2, ½, 3 sind eine Zahl.
- H105 (Zeile `H105-area-steps`): Flächenstufen ΔA = 4 ln 2 l_P² und Linien ω_n = n ln 2/(2π)·κ + mΩ_H unter der Setzung V1.
- H45: Maske der Mischung mit ε = artanh β_sym.
- Abhängigkeitskarte `notes/research/abhaengigkeiten_modellgroessen_k525/`.
- H486 bis H490: In der Kette ist der Faktor je Stufe 1/3, β = Tiefe.
Eine Liste der Messgrößen, die die zwei Lesarten trennen, gibt es im Bestand nicht.

## Aufbau
Zwei Modellstände: (R) Register: x_R aus der Zählregel, γ_L = −log₂ x, β = √((γ_L − 1)/(γ_L + 1)). (A) Alternativlesart: β = ½ ln 3, Faktor je
Stufe 1/3. Für jede Zeile des Registers und jede Größe des Modellstands, die von β_sym, γ_L, γ_M oder der Zählung abhängt, wird der Wert in
(R) und in (A) gerechnet. Wo (A) eine Größe nicht festlegt (zum Beispiel γ_M), wird das gesagt und nicht ergänzt.

## Kriterien
- **K1 (nicht blind für die vier ausdrücklichen Zeilen, blind für den Rest):** vollständige Liste der Zeilen und Modellgrößen mit
  Abhängigkeit von β_sym (direkt oder über γ_L, γ_M, ε = artanh β), je mit Wert in (R) und (A) und der Differenz. Dazu: Woher kommt die
  Unsicherheit ± 0,0018 GeV in H15, und wie groß ist sie in (A)?
- **K2 (Stand der Messung, mit Quelle und Datum):** je Größe die heutige Messunsicherheit und die absehbare (JUNO für θ₁₂; DESI, Euclid für
  Ω_m; LHC, HL-LHC, FCC-ee für m_W). Trennung = Differenz geteilt durch die quadratische Summe aus Messunsicherheit und Modellunsicherheit.
- **K3 (Entscheidung, vorab):** „trennt heute“ ab 2σ, „trennt absehbar“ ab 3σ mit einer veröffentlichten Zielgenauigkeit. Erwartung (nicht
  blind): Ω_m und θ₁₂ trennen nicht (Differenz etwa 1,1·10⁻⁴); m_W trennt heute nicht und braucht etwa 1 MeV.
- **K4 (m_W im Einzelnen):** nötige Messunsicherheit für 2σ und 3σ mit und ohne die Modellunsicherheit; welche Eingabe die
  Modellunsicherheit bestimmt.
- **K5 (blind): Größen, die nicht nur über β abhängen.** In (R) ist die Basis der Zählung 2 (γ_L = −log₂ x, Flächenstufe 4 ln 2); in (A) ist
  der Faktor je Stufe 1/3. Prüfen an den Quellen von H105 und der Zählformeln (r67, H355): Woher kommt ln 2 in ΔA = 4 ln 2 l_P² und in
  ω_n, hängt es an derselben 2 wie die Zählung, und was stünde in (A) an dieser Stelle (ln 3, ln 2 oder nichts Festgelegtes)? Ebenso für
  γ_M = γ_BI und γ_L. Nur ablesen, was die Quellen hergeben; keine neue Setzung einführen. Gibt die Kette (A) für eine dieser Größen einen
  anderen Wert, ist das ein Kandidat für eine trennende Messgröße; folgt der Wert in (A) nicht, wird das als offen vermerkt.
- **K6 (Kontrolle):** β_R = 0,5494056, β_A = 0,5493061, m_W-Werte 80,3615 und 80,3572 GeV aus der Formel des Bestands reproduziert.

## Entscheidungsregel, vorab festgelegt
- **trägt:** Eine Größe außer m_W trennt absehbar (K3) und ihr Wert in (A) folgt aus der Kette ohne neue Setzung.
- **trägt teilweise:** Nur m_W trennt absehbar, oder eine weitere Größe trennt nur unter einer zusätzlichen Lesart (K5 offen).
- **widerlegt:** Keine Größe trennt absehbar, auch m_W nicht.
Was nicht folgt: Der Test entscheidet nicht zwischen den Lesarten und ändert keine Zeile des Registers. Eine neue Vorhersage für (A) würde
nur als „nicht registriert“ vermerkt; Registrierung wäre eine Entscheidung des Autors in einer neuen Fassung.

## Seed-Liste
Senkt keinen Eintrag. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
