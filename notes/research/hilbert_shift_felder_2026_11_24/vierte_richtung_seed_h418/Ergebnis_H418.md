# H418 · Trägt die vierte Richtung keine Teilchen, sondern den Seed? Ergebnis

04.12.2026. Vorab-Notiz `Vorab_H418.md` (Commit 04c39528, vor der Rechnung). Rechnung `k648_vierte_richtung_h418.py` → `k648_out.txt`
(Definitionen aus k512 kopiert, 1344 (N)- und 336 (G)-Fälle); Gegenprobe Wolfram exakt `k648b_gegenprobe.wl` → `k648b_out.txt`
(lange Nulllisten in der Ablage gekürzt), keine Abweichung.

**Urteil: trägt teilweise** (nach Vorab-Regel; Erwartung vorab genannt, also überwiegend nicht blind). Aus der vierten Richtung lässt sich
ein reiner Bit-Wechsel bauen, und zwar genau für die Lage (S4 ⇔ SÂ). Unsere Seite wählt aber nur die Bedingung „die vierte Richtung
existiert“ (Assoziator ≠ 0), und die ist S4 in neuer Gestalt. Die vierte Richtung trägt den Seed als **Etikett**, nicht als Grund.
**Seed-Liste: Zahl gleich** (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde
1. **Bestimmtheit (T1).** In Lage (N) ist w = (n₀n₁)n₂ in allen 1344 Fällen eine imaginäre Einheit, senkrecht zu den drei Generationen
   und zur Strom-Geraden; das Komplement der Strom-Geraden ist genau {n₀, n₁, n₂, w}. Der Assoziator [n₀, n₁, n₂] ist in allen (N)-Fällen
   ≠ 0. In Lage (G) ist w = ±1 reell und der Assoziator 0 (336 von 336): **In unserer Lage gibt es die vierte Richtung, in der anderen fällt
   sie in den Kern.** Das Vorzeichen von w hängt nur an Vorzeichen und Reihenfolge der n_k, nicht an den Phasen.
2. **Wirkung (T2), δ = π/12.**
   | Operation aus der vierten Richtung | Bild | reiner Bit-Wechsel |
   |---|---|---|
   | L(n₃), R(n₃) im Wandprodukt (Bestand) | Felder auf einer Geraden, δ′ = −δ, σ bleibt +1 | nein: Lage und Vorzeichen von δ wechseln zusammen |
   | Links- bzw. Rechtsmultiplikation mit n₃ auf beiden Hälften (Hilfskonstruktion) | (N) → (G), δ′ = +δ, σ: +1 → −1 | ja, 1344/1344 |
   | dieselbe von (G) aus mit einer Komplement-Richtung m | (G) → (N), σ: −1 → +1 | ja, 2688/2688 |
   | Spiegelung an n₃, Ad(n₃), n₃ ↦ −n₃ | Felder unverändert (bis θ + π) | nein (trivial) |
   | viertes Feld ε·u(α₃, n₃) | keine Lösung mit vier Feldern; Rest unabhängig von α₃ (17/18 bei ε = 1) | nein |
   Von (G) aus gibt es keine eigene vierte Richtung: Jede der vier Komplement-Richtungen m tut es, die Wahl von m ist frei.
   Bei δ = π/12 − φ gilt die Prüfgleichung schon für die drei Felder nicht (bekannt aus H293, nur bei π/12 + nπ/6); die Phasenaussagen
   (δ′ = ±δ) gelten dort genauso.
3. **Auswahl ohne Daten (T3).**
   - (i) „Die vierte Richtung existiert“ ⇔ Assoziator ≠ 0 ⇔ (N), exakt. Eine vom Bit unabhängige Forderung nach einem nicht verschwindenden
     Assoziator der drei Generationsrichtungen steht nicht im Bestand (Suche in `v4100-post-release-layers.tex`, `v5-research-layers.tex`,
     `notes/research`: Assoziator nur als Leck/Scherung H287, Wandmuster H288, Energie H289, Paarung k257, Lage-Befund H298). Also
     **Umbenennung** von S4, wie H298 („kein ungerades Kernwort“).
   - (ii) „Ein Feld auf der vierten Richtung entkoppelt“ gilt in beiden Lagen (Rest unabhängig von α₃), wählt nichts.
   - (iii) „Bild wieder lösbar“ gilt von beiden Seiten aus, wählt nichts.
4. **Vier gegen vier (T4, Bericht).** Im Oktonion-Bild ist von den acht Achsen aus H417 nur die Lage (D7) dargestellt; die Versatzvorzeichen
   erscheinen als Vorzeichen von δ, aber der Bestands-Operator L(n₃) legt sie nur zusammen mit der Lage um. Kernwinkel, Baumzuordnung,
   Ebene, Zweig und Kante liegen außerhalb der Felder u(θ, n). Die Übereinstimmung „4 Komplement-Richtungen ↔ 4 Klassen im Datenfenster“
   ist Zufall: Die 4 Klassen unterscheiden sich in Kante, Ebene, Zweig und Lage, die vierte Richtung erreicht davon nur die Lage.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** w imaginär ⇔ Assoziator ≠ 0 ⇔ (N); L(n₃)U_k = u(−θ_k, n₃n_k), R(n₃)U_k = u(−θ_k, n_kn₃) im Wandprodukt (Wolfram,
  δ symbolisch); die Hilfsmultiplikation auf beiden Hälften ist ein reiner Lage-Wechsel mit σ ↦ −σ.
- **Gesetzt geblieben:** die Lage S4 selbst; „vierte Richtung existiert“ ist ihre Umbenennung.
- **Nicht blind:** T1 und das Ergebnis von T3(i) standen in der Vorab-Notiz.
- **Nachträglich (nur beobachtet):** Der Bestands-Operator L(n₃) verbindet die zwei Lagen mit entgegengesetzter Phase:
  (N, +δ, σ = +1) ↔ (G, −δ, σ = +1). Das Bit hat also zwei gleichwertige Schreibweisen, Lage oder Vorzeichen von δ bei festem σ. Ob daraus
  ein Zusammenhang zwischen S4 und dem Versatzvorzeichen in S3/S11 folgt, ist nicht geprüft.

## Antwort auf Marcs Frage
Die Idee ist teilweise richtig. Die vierte Richtung trägt keine Teilchen, und in ihr steckt tatsächlich ein Bit des Seeds: Ihre bloße
Existenz ist die Lage unserer Generationen (SÂ), und Multiplikation mit ihr schaltet zwischen den beiden Lagen um. Sie erklärt das Bit aber
nicht, sie gibt ihm nur einen Ort. Für die anderen Bits und Zahlen des Seeds (Kante, Ebene, Zweig, Kernwinkel, Baumzuordnung) ist sie
nicht zuständig.

## Seed-Liste
Zahl gleich. Kein Eintrag fällt weg. S4 bekommt den Zusatz: gleichbedeutend mit „die vierte Komplement-Richtung existiert“ (H418).

## Weggabel für Marc
1. Strang hier anhalten (Empfehlung): Die Lage ist zum vierten Mal umbenannt (H295, H298, H300, H418).
2. Nachtrag prüfen: Hängen S4 und das Versatzvorzeichen über L(n₃) zusammen (zwei Schreibweisen desselben Bits)? Kleiner Test.
3. Maß über die Landschaft aus H417 (offen aus der vorigen Weggabel).
