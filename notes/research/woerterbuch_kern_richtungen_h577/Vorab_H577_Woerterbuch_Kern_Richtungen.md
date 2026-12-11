# Vorab-Notiz H577 (k850): Wörterbuch von Kern und Richtungen zur Wand

Stand: 11.12.2026, vor jeder Rechnung festgeschrieben. Auftrag des Autors (Karte nach H575): „Wörterbuch mit Richtungen“.
Nummern: H577 und k850 (H576 und k849 hat der Kompensator-Thread, Hinweis des Koordinators vom 11.12.2026; gegen main 8a2f773d geprüft).

## Frage

H575 hat das Wörterbuch nur auf dem Kern (Ebene 1, e₈) geprüft und gefunden: kein Wörterbuch vom Rang 2 trägt G, die Zeitumkehr C und den Frame-Tausch J_B zugleich, wenn jedes Wand-Gegenstück ein einzelner Bestandsoperator ist. Hier wird das Wörterbuch auf die ganzen Sedenionen erweitert (Kern und sieben Richtungen, 16 reelle Dimensionen) und es werden zusammengesetzte Gegenstücke zugelassen. Frage: Legt die Forderung, dass ein einziges Wörterbuch L8, R8 und C (und damit G, J_B, X, J_L) trägt, die Lage der Kern-Achse fest (Spiegel-Typ D1 gegen Dreh-Typ DW oder D2)?

## Seed-Eintrag

Der Test könnte Z2 (Kern bei 45°) senken, falls der Spiegel-Typ erzwungen wird und W′ dann folgt. Erwartung: Zahl bleibt gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Vorwissen geprüft

- H575 (k848, `kern_achse_woerterbuch_h575/`): Kern allein, einfache Gegenstücke; D1 hat E_C und J1, DW hat E_G und E_C. Nachträglich dort: C und J_B antikommutieren auf dem Kern.
- H479 (D1, D2, D3, DW; W′ ⇔ Z2 unter D1), H567 (D(χ), Viertelzelle), H488 (J_B als L(S) an der Einbahn-Wand), H276/H277 (Spiegel-Lesart, Seitentausch).
- H570 (k840, `kompensator_neu_h570/`): Klein-Gruppe {1, J_B = L8·C, X = R8·C, J_L = L8⁻¹R8}, Charakter-Projektoren der Ränge 1, 1, 7, 7; Definitionen C16 = diag(1⁸, −1⁸), G = −L8/2 − R8 werden von dort übernommen.
- H290, H295, H247 (Sprache ℂ ⊕ ℂ⁷, L8 = −R8 auf den Richtungen, G = L8/2 dort, −3/2·L8 auf dem Kern).
- k776, H551 (Blattwechsel = Konjugation mit k, Monodromie Ad_d(π)); H546/k815 (Ad(k) als Automorphismus in E2).
- H342: „Wörterbuch“ heißt dort Kopien- gegen Dixon-Wörterbuch, ein anderer Gegenstand. D1 bis D3 hier sind die Wörterbücher aus H479, nicht die Setzungen aus H570.
- Kein früherer Test hat ein Wörterbuch 𝕊 → Wandalgebra auf allen 16 Dimensionen klassifiziert (Suche nach „Ad(k)“ zusammen mit Zeitumkehr ohne Treffer).

## Aufbau

- Sedenionen 𝕊 wie in k840 (Cayley–Dickson, Basis e₀ … e₁₅): L8, R8, C = C16, daraus J_B = L8·C, X = R8·C, J_L = L8⁻¹R8, G = −L8/2 − R8.
- Wandalgebra wie in k848: reelle 2×2-Matrizen mit i, j, k, komplexifiziert; e± = (1 ± j)/2, n± die zwei nilpotenten Matrixeinheiten; G_j = −L(j)/2 − R(j); κ Konjugation; i_c die komplexe Einheit.
- Wörterbuch: ℂ-lineares D von 𝕊 ⊗ ℂ (16) nach der komplexen Wandalgebra (4), 64 komplexe Unbekannte.
- Zuordnung 𝒜 = (ℓ, r, c): L8 ↦ ℓ, R8 ↦ r, C ↦ c mit Bedingungen D·L8 = ℓ·D, D·R8 = r·D, D·C = c·D.
  Raster: ℓ = σ·L(S)·A, r = σ′·R(S′)·A′, c = A″ mit S, S′ ∈ {i, j, k}, σ, σ′ ∈ {1, −1, i_c, −i_c} und A, A′, A″ ∈ 𝔄 = {1, Ad(i), Ad(j), Ad(k), κ, κ·Ad(i), κ·Ad(j), κ·Ad(k)}. Das sind 96 · 96 · 8 = 73 728 Zuordnungen. Die Gegenstücke von J_B, X, J_L, G sind dann ℓ·c, r·c, ℓ⁻¹·r, −ℓ/2 − r.
- Für jede Zuordnung: komplexe Dimension des Lösungsraums, größter Rang von D, Rang auf dem Kern, Kern-Typ, Reell-Lösung, W′.
  Kern-Typ (nur bei Kern-Rang 2 und D(1) invertierbar): Ŝ = D(e₈)·D(1)⁻¹; Spiegel-Typ, wenn Ŝ² = +1; Dreh-Typ, wenn Ŝ² = −1; sonst „anderer Typ“. Ist der Typ innerhalb eines Lösungsraums nicht einheitlich, wird das vermerkt.
  Reell-Lösung: es gibt ein D ≠ 0 im Lösungsraum mit Kern-Rang 2, das reelle Sedenionen in die reelle Wandalgebra abbildet.
  W′ wie in H575: reeller Kern-Strahl v und reelles u ≠ 0 mit u² = 0 und u·D(v) = 0.

## Teile und Kriterien

**H577a (exakt, nicht blind; von Hand vor der Rechnung):**
1. Die Klein-äquivarianten Wörterbücher {D : D·J_B = L(j)·D, D·X = R(j)·D} haben komplexe Dimension 16 = 1 + 1 + 7 + 7. Sie bilden die vier Charakter-Sektoren aus H570 auf e₊, e₋, n₊, n₋ ab (welcher 7er-Sektor auf welches n geht, legt die Rechnung fest). Auf dem Kern ist das bei gleichen Gewichten D1.
2. Mit D·C = Ad(k)·D dazu ist die Dimension 8, und dann gelten D·L8 = L(j)·Ad(k)·D und D·G = ±G_j·Ad(k)·D von selbst: der Erzeuger G erscheint auf der Wand als G_j mal Blattwechsel.
3. Blocksatz: G, C, J_B erhalten Kern und Richtungen; die Kern-Einschränkung jedes D erfüllt die Bedingungen von H575. Mit einfachen Gegenstücken (Liste aus H575) bleibt D auf dem Kern null, auch mit Richtungen.
H577a ist erfüllt, wenn 1 bis 3 exakt bestätigt werden.

**H577b (blind):** Über das ganze Raster kommt unter den Lösungen mit Rang 4 und Kern-Rang 2 genau ein Kern-Typ vor.

**H577c (blind):** Unter den Zuordnungen ohne i_c (σ, σ′ = ±1) mit Reell-Lösung, Rang 4 und Kern-Rang 2 kommt genau ein Kern-Typ vor, und er hat W′.

**H577d (blind, Zusatz ohne Einfluss auf das Urteil):** Für welche Lösungsklassen gibt es ein D mit D(1) = 1, das auf einer Quaternionen-Unteralgebra span{1, e_a, e₈, e_a·e₈} (a = 1 … 7) multiplikativ ist? Wie viele Richtungen sieht D (Rang auf den 14 Richtungs-Dimensionen)?

## Urteilsregel

- **trägt:** H577b erfüllt; oder H577c erfüllt und die Forderung „reell“ steht als Aussage im Bestand (Fundstelle nennen).
- **trägt teilweise:** H577c erfüllt, „reell“ ist gesetzt.
- **nur umbenannt:** mehrere Kern-Typen, auch reell; jeder Typ ist dadurch gekennzeichnet, welcher Bestandsoperator (J_B, G oder L8) ein einfaches Gegenstück hat, und keine Bestandsaussage wählt.
- **widerlegt:** keine Zuordnung des Rasters hat eine Lösung mit Rang 4 und Kern-Rang 2 (dann ist auch die Handrechnung a2 falsch).

## Erwartung (offen gesagt)

Nur umbenannt. Ich erwarte, dass mit zusammengesetzten Gegenstücken sowohl der Spiegel-Typ (J_B einfach, G = G_j mal Blattwechsel) als auch der Dreh-Typ (G einfach, J_B zusammengesetzt) alle Operatoren tragen und dass in beiden C als Blattwechsel erscheint. Ob im reellen Teilraster nur der Spiegel-Typ bleibt, weiß ich nicht (ein reeller Dreh-Typ mit e₈ ↦ i ist denkbar).

## Frame und Versatz

Gerechnet wird im Materie-Frame M an der Wand zu M (Wandalgebra aus H276/H280) und in den Sedenionen ohne Frame-Abbildung; J_B ist der Frame-Tausch M ↔ T als Operator auf 𝕊, keine Größe wird zwischen Frames verglichen. Die komplexe Einheit i_c der Komplexifizierung ist weder die Tachyon-Abbildung (z ↦ iz) noch die Zeitumkehr; C ist die Zeitumkehr des Bestands (C16). Kein Versatz φ, keine Messzahl geht ein, nichts wird rückwärts bestimmt.

## Werkzeuge und Grenzen

Hauptrechnung Python (`k850_test_h577.py`, Raster numerisch mit numpy, die Aussagen von H577a und alle Lösungsklassen mit Rang 4 exakt mit sympy), Gegenprobe Wolfram (`k850b_gegenprobe.wl`) für H577a und eine Stichprobe des Rasters. Speicher vor dem Lauf prüfen.
Grenzen: nur ℂ-lineare D nach einer einzigen Kopie der Wandalgebra, endliches Raster von Gegenstücken, S nur aus {i, j, k} (keine gedrehte Achse χ), antilineare Gegenstücke nicht im Raster.
