# Vorab-Notiz H310: Spirale als wachsende Verzögerungsstrecke und Übergabe der Daten durch die Drehung (Umkreis der Köpfe)

**Stand:** 30.11.2026, vor der Rechnung festgelegt. **Teilweise nicht blind:** Die Sätze unter „Analytisch vorab“ stehen fest; blind
sind die Zahl der Übergabe-Kanäle je Umkreis, die Periodenlängen der Raster-Maschine und das Verhalten bei verteilten Nähten. Anlass:
Marc, 30.11.2026 11:16 (MEZ), zur nächsten Frage 1 aus H309: „versuche es, bedenke bitte auch, dass je nachdem wie weit die Köpfe
auseinander liegen, also je nachdem wie groß ihr Umkreis ist, es auch passieren könnte, dass der Schreibkopf etwas schreibt, sich das
System beim Weiterlaufen dreht und auf einmal der andere Lesekopf diese Daten bekommt.“

Für: Paket V (S₄ → S₅) der Maschinen-Hierarchie. Register unverändert. Coprozessor und HDL werden nicht angefasst.

## Vorwissen geprüft
- **H309 (k533, `Ergebnis_H309_Drei_Kopf_Maschine.md`):** Reine Drehung beschränkt; Fall SL (Schreibkopf vor Lesekopf auf einer Linie)
  hat Nachwirkung, aber nur d getrennte Ein-Bit-Schleifen (Periode ≤ 2d); Regel 110 aus Schritten „zwei lesen auf Linie m, einer
  schreibt auf Linie m + 1“. Der angepasste Test (Klassen 1 topologisch, 2 symmetriegeschützt, 3 metrisch) gilt hier weiter.
- **Gekräuselte Wand:** H280 (`kraeuselwand_h280`, Verdrehung K/2, Ganghöhe 5,72 Wandtiefen), H283 (`ganghoehe_skala_h283`: Ganghöhe =
  π × Einheit der Wand, keine eigene Länge, keine Skala). Dort ist die Schraube ein Feldprofil, keine Bandgeometrie; eine Länge je Zelle
  kommt nicht vor.
- **Suche** „Spirale|Trochoide|Zykloide|Warteschlange|Tag-System“ in `notes/research`, `wiki`: nur Treffer ohne Bezug (H246, H247 zum
  Wort „Spirale“ als Bild). Keine Rechnung zu Kopfbahnen oder wachsenden Bändern im Bestand.
- **Literatur (aus Vorwissen, ungeprüft):** Tag-Systeme und Warteschlangen-Automaten sind universell (Post; Cocke–Minsky); Regel 110 ist
  universell auf unbegrenztem Band mit periodischem Hintergrund (Cook 2004); Rojas 1998 zur Z3.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser. **Gesamtbild:** T14 (QAM als Maschine), keine These geändert.
- **Rechenwerkzeuge:** Python (numpy) für Bahnen, Raster-Maschine und Ringe; Wolfram exakt für die Kreuzungsgleichung und die
  Schwellen. Qiskit und HDL-Vergleich entfallen (keine Schaltung, `RUN_TAPE` nicht berührt).

## Teil C: Übergabe durch die Drehung (Marcs Zusatz)
**Modell.** Gerade Linien, Köpfe drehen mit ω um den Schwerpunkt, der mit v längs der Linien läuft:
p_k(t) = (v t + R cos(ωt + φ_k), R sin(ωt + φ_k)), φ_k = 2πk/3; S = Kopf 2 schreibt immer, L₁ = Kopf 0 und L₂ = Kopf 1 lesen.
Kennzahl **λ = v/(ωR) = Vorschub je Umlauf / Umfang des Umkreises.** Großer Umkreis heißt kleines λ.

**Analytisch vorab (nicht blind).**
- C-A1: Ein Lesekopf j trifft zur Zeit t₂ > t₁ den Punkt, an dem S zur Zeit t₁ stand, genau wenn mit a = ωt₁ + φ_S gilt:
  2 cos a = λ·(π − 2a + Δφ_j + 2πn), n ganz, rechte Seite > 0, Δφ_j = φ_S − φ_j. Die Verzögerung ist Δt = 2R cos a / v.
- C-A2: Für jeden Lesekopf gibt es bei **jedem** λ > 0 mindestens einen Kanal; für λ → ∞ liegt er an den zwei Ausnahmelagen vom
  Typ SL (a → +π/6 bzw. −π/6). Die Übergabe an „den anderen“ Lesekopf gibt es also immer; der Umkreis entscheidet, **wie viele**
  Kanäle es gibt und aus wie vielen Umläufen zurück sie kommen (n ≥ 1 erst unterhalb von Schwellen in λ).
- C-A3: S trifft seine eigene Spur (Selbstkreuzung, „S_alt ist eigene Ausgabe“) genau für λ < 1.
- C-A4: Die Kreuzungen sind quer (transversal), ihre Anzahl also zwischen den Schwellen Klasse 1; die Schwellen selbst sind Klasse 3.
- C-A5: Alle Verzögerungen sind ≤ 2R/v. Auf geraden Linien mit gleichmäßigem Vorschub bleibt der Speicher beschränkt, auch mit
  Übergabe.

**Rechnung.**
- C1: Zahl der Kanäle N_j(λ) je Umlauf für L₁, L₂ und S selbst aus C-A1 (Nullstellen zählen) für
  λ ∈ {4; 2; 1; 0,5; 0,3; 0,2; 0,1; 0,05}; Gegenzählung durch Schnittpunkte der gerechneten Bahnen; dazu mit ungleichen Köpfen
  (Ecken um 0,03·R verschoben, 50 Ziehungen).
- C2: Raster-Maschine: Zellen der Kantenlänge ℓ, 48 Schritte je Umlauf, Vorschub 6 Zellen je Umlauf, R/ℓ ∈ {1; 2; 4; 8; 16}
  (λ = 6/(2πR/ℓ)). In jedem Schritt liest jeder Lesekopf die Zelle unter sich, S schreibt f(L₁, L₂, S_alt) in die Zelle unter sich;
  256 Regeln; frisches Band 0. Gemessen: Anteil der Lesungen, die auf von S beschriebene Zellen treffen (je Lesekopf, und S_alt);
  größte Periode der Bandfolge in Umläufen über alle Regeln und 8 Zufallsstarts; Nachwirkung eines umgedrehten Bits in Umläufen.

**Kriterien.**
- **Kc1:** Die Zählung aus C-A1 und die Schnittpunkte der Bahnen stimmen für alle acht λ überein, und die Zahl bleibt mit ungleichen
  Köpfen in mindestens 45 von 50 Ziehungen gleich, wenn λ mehr als 10 % von einer Schwelle entfernt ist. Sonst ist C-A1 oder C-A4
  falsch.
- **Kc2 (Marcs Vermutung):** „Trägt“, wenn die Zahl der Kanäle zu jedem Lesekopf mit dem Umkreis wächst (N bei λ = 0,05 größer als bei
  λ = 4) und unterhalb einer Schwelle Daten aus früheren Umläufen ankommen (n ≥ 1). „Trägt teilweise“, wenn das gilt, die Übergabe an
  beide Leseköpfe aber schon beim kleinsten Umkreis da ist (C-A2), der Umkreis also nicht „ob“, sondern „wie viel“ entscheidet.
  „Widerlegt“, wenn N nicht von λ abhängt.
- **Kc3 (macht die Übergabe aus den getrennten Ein-Bit-Schleifen ein gekoppeltes Register?):** Größte Periode P_max(R) der
  Raster-Maschine. „Gekoppelt“, wenn P_max für mindestens ein R größer ist als 2·(Zahl der Zellen, die S je Umlauf beschreibt), der
  Schranke für getrennte Schleifen. Blind.
- **Kc4:** P_max ist für jedes R endlich und die Nachwirkung eines Bits endet oder wird periodisch: Speicher beschränkt (C-A5). Ein
  Wachstum ohne Schranke hier würde C-A5 widerlegen.

## Teil S: Spirale
**Modell.** Eine einzige Linie als Spirale; Windung m hat N_m Zellen. Die Köpfe laufen um die Mitte der Spirale; zwei lesen auf Windung
m, der dritte schreibt auf Windung m + 1 (die Rastlage Typ A aus H309). Nach einem Umlauf liest die Maschine, was sie geschrieben hat:
Fall SL mit einer Verzögerung von einer ganzen Windung. Drei Varianten, was eine Zelle ist:
- **W (Winkelzellen):** jede Windung hat gleich viele Zellen, N_m = N₀.
- **Ln (Längenzellen, eine Naht):** N_m = N₀ + c·m, c = 2π·Ganghöhe/ℓ; die c neuen Zellen je Umlauf entstehen an einer Stelle (Naht)
  und sind leer (0).
- **Lv (Längenzellen, verteilt):** wie Ln, aber die c neuen Zellen entstehen gleichmäßig über die Windung verteilt (starre Köpfe: der
  äußere Kopf legt je Schritt einen etwas längeren Bogen zurück).

**Analytisch vorab (nicht blind).**
- S-A1: W ist ein Ring fester Breite: unbeschränkte Zeit, beschränkter Raum, also ein endlicher Automat (die Z3-Schleife, nur dass
  jede Runde auf frisches Band schreibt).
- S-A2: Ln gibt einen wachsenden Ring. Eine Rechnung, die sich mit höchstens u Zellen je Schritt ausbreitet, läuft darauf wie auf dem
  unbegrenzten Band, solange c ≥ u und die Naht im leeren Bereich liegt (für Regel 110: Ausbreitung nur nach links, u = 1).
- S-A3: Die Länge ℓ einer Zelle ist eine Größe der Klasse 3. Ohne sie (Variante W) gibt die Spirale keine Unbeschränktheit.

**Rechnung.** Regel 110 mit Bitpaaren wie in H309/Kb5, Start: 40 Zufallszellen in einem Ring N₀ = 200, sonst 0, Naht gegenüber. Vergleich
mit Regel 110 auf einem Band, das groß genug ist (Referenz), über 3000 Schritte, für c ∈ {0, 1, 2, 3} in Ln und c ∈ {1, 2, 3} in Lv;
W ist c = 0. Gemessen: erster Schritt mit Abweichung von der Referenz im aktiven Bereich; Zahl verschiedener Zustände (W: Periode).

**Kriterien.**
- **Ks1:** W (c = 0) weicht ab, sobald die Rechnung um den Ring herum ist, und wird periodisch. Ln mit c ≥ 1 weicht in 3000 Schritten
  nicht ab. Weicht Ln mit c ≥ 1 ab, ist S-A2 falsch.
- **Ks2 (blind):** Lv: Schritt der ersten Abweichung für c = 1, 2, 3. Weicht Lv früh ab (vor Schritt 200), dann gilt: starre Köpfe auf
  der Spirale stören die Rechnung, und die Naht ist eine eigene Setzung.
- **Ks3, Urteil für V_∞ aus der Spirale:** „Trägt“, wenn schon die starre Maschine (Lv) unbeschränkt und fehlerfrei rechnet.
  „Trägt teilweise“, wenn es nur mit Längenzellen und einer gesetzten Naht geht (Ln). „Widerlegt“, wenn auch Ln scheitert.

## Folge, vorab festgelegt
- Kein Schluss „Companion bei S₅“. Geprüft wird nur, ob in Marcs Bild die Drehung mit einer Spirale die Unbeschränktheit liefern kann
  und was dafür gesetzt werden muss.
- Keine Zahl des Registers ist berührt. Ein Vergleich der Ganghöhe mit H280/H283 wird nicht gezogen (H283: die Ganghöhe ist dort keine
  eigene Länge; hier braucht es gerade eine Länge je Zelle).

## Dateien
`k534_test_h310.py` → `k534_out.txt`; `k534b_gegenprobe.wl` → `k534b_out.txt`.

## Nachtrag 30.11.2026, nach Lauf 2 von k534 und vor k534c (nicht blind, Erkundung)
Lauf 2 gibt in Teil C2 für alle fünf Umkreise: keine Regel mit Periode > 1, kein umgedrehtes Bit wirkt länger als zwei Umläufe nach,
der Endzustand hängt nie vom Start ab. Die Übergabe findet statt, aber die Daten werden nicht gehalten. Vermutete Ursache (auf dem
Papier): Ein Kanal legt den Winkel fest, bei dem S schreiben muss, damit ein Lesekopf die Zelle später trifft. Was S beim Lesen
dieser Zelle schreibt, steht bei einem anderen Winkel und liegt nur dann wieder auf einem Kanal, wenn Umkreis und Vorschub abgestimmt
sind (Resonanz). **Zusatz k534c:** Abtastung R/ℓ = 1 … 16 in Schritten von 0,25 und Vorschub 3, 6, 12 Zellen je Umlauf, 256 Regeln,
ein Start, 140 Umläufe, Bit-Umdrehung in Umlauf 20 an acht verschiedenen Schritten des Umlaufs. Gezählt: Regeln, bei denen das Bit
bis zum Ende nachwirkt, und Regeln mit Periode > 1. Erwartung: null an den meisten Stellen, einzelne Umkreise mit Nachwirkung. Finden
sich keine, gilt für dieses Raster: Die Übergabe durch Drehung trägt keinen Speicher. Ausgabe `k534c_out.txt`.
