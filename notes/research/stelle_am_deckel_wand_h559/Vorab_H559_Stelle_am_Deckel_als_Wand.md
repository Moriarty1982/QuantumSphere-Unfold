# Vorab-Notiz H559 (k828): Die Stelle am H74-Deckel als Wand u² = 0

Stand 11.12.2026, vor der Rechnung. **Überwiegend nicht blind** (siehe unten). Anlass: Entscheidung des Autors auf der Karte vom
11.12.2026 („η bauen (H543)“). Bezug: OP1, H543, H74, k771–k813 (Stelle), Wandkette (k776–k795, H545–H558), H280, H286.
Nummern H559, k828 gegen `main` und offene PRs geprüft (frei).

## Frage
Die Stelle (k771 ff.) und die Wandkette sind bisher zwei getrennte Aufbauten. Die Stelle hat einen Druck zu kleinerem η und einen
Deckel (H74: direkte Kopplung stabil nur für ε < ½ sinh² 2η), aber nichts, was η festlegt (H543 offen, ε „das offene Datum“, k806).
Die Wandkette hat eine Schließzahl β_k = 2/(k + c), braucht aber u² = 0, k = 4 und den Drehsinn als gesetzte Stücke.
Frage: Ist der H74-Deckel der Stelle dasselbe Objekt wie die Wand u² = 0 der Kette, und legt die Verbindung η fest oder gibt sie
wenigstens einen Grund für u² = 0 oder für k = 4?

## Vorwissen geprüft
- **H74 (k188):** ein Feld positiver und eines negativer Energie, Kopplung ε: beschränkt genau für ε < |ω₁² − ω₂²|/2; bei gleichen
  Frequenzen Wachstum mit Rate ε/(2ω). **H75:** bei Photon-Gewichten höchstens lineares Wachstum (Jordan-Block).
- **k771–k775:** E_int der Stelle (alle Moden positiver Energie, symmetrische Kopplung) steigt streng monoton in η, kein Extremum.
- **k806:** der Druck zeigt auf den H74-Deckel η_min(ε) = ½ asinh √(2ε) (0,4407 bei ε = ½; 0,5731 bei ε = 1), „Kontakt“; der Kontakt
  legt η nicht fest, weil ε frei ist; Deckel-Hierarchie H74 1,2386 < Var-b 1,6244 < Var-a γ_L am Ziel. k806 nimmt den Deckel aus H74
  (ein Feld negativer Energie), die Energie aber aus k771 (alle positiv); das ist gemischt.
- **k776, H280, H548:** Wandalgebra i² = −1, j² = k² = +1; u_eff = j + (K/2)·i, u_eff² = 1 − K²/4, Rang 1 genau bei K = ±2.
- **H286:** Relaxation zu u² = 0 braucht eine Dämpfung, die nicht im Bestand steht (Modell endete einseitig).
- **H284–H287, H296, H311:** u² = 0 mehrfach umbenannt, nie begründet.
- **k797 W4, k798, k802:** keine dokumentierte Periode oder Konstante trifft die Anforderungswerte von H543.
- Suche in `op_stelle_aufbau_2026_12_09/`, H74/H75 und den Runden v5-r60–r77 nach „Jordan“, „Ausnahmepunkt“, Kettengitter η_k zusammen
  mit dem Deckel: kein Vorbefund. Die Verbindung Deckel ↔ u² = 0 und das Kettengitter in der Stelle sind nicht gerechnet.

## Aufbau
Einheiten ω_T = 1. M-Mode ω_M = cosh 2η (positive Energie), T-Mode ω_T = 1 (negative Energie, H74-Lage), Kopplung ε q_M q_T.
Bewegungsgleichung q̈ = −D q mit D = [[cosh² 2η, ε], [−ε, 1]]. S = cosh² 2η + 1, Δ = cosh² 2η − 1 = sinh² 2η.
Normalfrequenzen ω±² = S/2 ± √(Δ²/4 − ε²). Kettengitter: β_k^s = 2/(k + s·c), c = τ₀/2π, s = ±1, η_k^s = artanh β_k^s (nur |β| < 1).
Hauptrechnung Python (sympy exakt, mpmath), Gegenprobe Wolfram.

- **Teil a (nicht blind, im Kopf hergeleitet).** D = (S/2)·1 + u mit u = (Δ/2)·j + ε·i, j = σ_z, i = iσ_y. Das ist die Wandalgebra;
  u² = Δ²/4 − ε². Der H74-Deckel ε = Δ/2 ist genau u² = 0 (Rang 1, Jordan-Block). Mit K_St := 4ε/Δ ist u = (Δ/2)(j + (K_St/2) i),
  dieselbe Form wie u_eff; Deckel ⇔ K_St = 2. Zu prüfen: exakt, Rang, Jordan-Struktur, lineares statt exponentielles Wachstum.
- **Teil b (nicht blind für die Zwei-Moden-Stelle, blind für die Stelle mit Vermittler).** Druck: E₊ = ½(ω₊ + ω₋) und
  E₋ = ½(ω₊ − ω₋) (Nullpunktsenergie mit Vorzeichen der Energie). Im Kopf: (ω₊ + ω₋)² = S + 2√(cosh² 2η + ε²),
  (ω₊ − ω₋)² = S − 2√(cosh² 2η + ε²), beide steigen mit η; E₋ = 0 genau am Deckel. Zu prüfen für alle ε der k771-Liste (15 Werte)
  auf dem stabilen Bereich. Blind: dieselbe Frage mit Vermittler V (ω_V² = 2 sinh 2η, Kopplung ε an M und T wie k771 Variante b),
  V einmal mit positiver, einmal mit negativer Energie: Wo liegt der Rand der Stabilität, ist er ein Jordan-Punkt, zeigt der Druck
  dorthin?
- **Teil c (zweite Beziehung; c1 und c2 nicht blind, c3 blind).** Am Deckel gilt nur ε = ½ sinh² 2η, eine Gleichung für zwei
  Größen. Vorab festgelegte Kandidaten für die zweite Beziehung, mehr werden nicht geprüft:
  - c1: Spiegelstärke in der Wandeinheit gleich 1 (wie in u_eff): Δ/2 = 1. Im Kopf: cosh 2η = √3, β = tanh η = 0,5176.
  - c2: dasselbe für den Erzeuger erster Ordnung Ω = √D am Deckel, spurfreier Teil u/(2ω_w), ω_w² = S/2: Δ = 4ω_w.
    Im Kopf: cosh² 2η = 5 + 4√2, weit außerhalb.
  - c3: Raste. Bei festem ε ruht die Stelle am kleinsten Gitterpunkt η_k^s ≥ η_min(ε). Für jedes ε der k771-Liste: welcher
    Gitterpunkt (nur s = +1; beide s)? Liegt η_min(ε) für ein ε der Liste auf einem Gitterpunkt (β = tanh η_min im m_W-Fenster
    oder |Δβ| ≤ 3,6·10⁻⁴ zu einem Gitterpunkt, das ist die halbe Fensterbreite; Vergleiche zählen)? Im Kopf schon bekannt: mit s = +1 wählt die Raste k = 4 für ε ∈ (0,560; 1,239], also
    für ε = 1, nicht für ε = ½.
- **Teil d (Bericht).** Was H74 selbst über ε sagt („höchstens extrem schwach gekoppelt“) und was die Raste dann wählt.

## Kriterien
- **H559a:** Deckel der Zwei-Moden-Stelle ⇔ u² = 0 in der Wandalgebra, exakt, mit Rang 1 und Jordan-Block.
- **H559b:** Beide Energien E₊ und E₋ steigen auf dem ganzen stabilen Bereich mit η, für alle 15 ε; mit Vermittler gilt dasselbe
  in mindestens einer der zwei Vorzeichen-Lesarten, und der Rand ist dort ein Jordan-Punkt.
- **H559c:** Eine der vorab genannten zweiten Beziehungen c1–c3 legt β im m_W-Fenster (etwa 0,54907 bis 0,54978; maßgeblich die
  Fenstergrenzen w₁, w₂ aus k793) fest, ohne das Fenster zu benutzen.

## Urteilsregel
- **trägt:** H559a, H559b und H559c erfüllt.
- **trägt teilweise:** H559a und H559b erfüllt, H559c nicht. Dann ist u² = 0 der Ruhepunkt der Stelle bei festem ε (Deckel und Wand
  sind ein Objekt), η bleibt offen, und die Auswahl k = 4 ist gegen ein ε-Intervall getauscht.
- **nur umbenannt:** H559a erfüllt, H559b nicht (kein Druck zum Deckel in der einheitlichen Rechnung).
- **widerlegt:** H559a nicht erfüllt.
Erwartung: trägt teilweise. Zufallstreffer in Teil c zählen nicht ohne Bestandsgrund; ε aus der Liste ist kein Bestandsposten.

## Frame und Versatz
Rechen-Frame: Stelle in Einheiten ω_T = 1; ω_M/ω_T = γ_L = cosh 2η ist die erklärte Abbildung M gegen T aus der Auslesefrequenz-Notiz
(17.11.2026). Die T-Mode trägt negative Energie (H74-Lesart des Dual-Frames), gesetzt. Die Wandalgebra ist rahmenfrei. Übersetzt wird
β = tanh η (Schub R → M). Das m_W-Fenster geht nur in H559c als Vergleich ein, in keine Auswahl. Der Versatz ½ kommt nicht vor.

## Seed-Liste
Der Test könnte keinen Eintrag direkt senken (u² = 0 und k = 4 sind Restannahmen der Alternativlesart, keine Seed-Einträge; η ↔ S2/Z1
nur bei „trägt“). Erwartet: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Ressourcen
RAM frei 15 GB (Cloud-Container), Rechnung klein.
