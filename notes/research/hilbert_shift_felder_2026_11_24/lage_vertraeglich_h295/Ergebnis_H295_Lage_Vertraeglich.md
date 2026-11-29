# Ergebnis H295 (k512): Die Lage „keine Gerade“ ist mit H242 und H265 verträglich; i = ±2G ist keine eigene Wahl

Stand 29.11.2026. Vorab-Notiz: `Vorab_H295_Lage_Vertraeglich.md` (Commit b8dac7e, vor der Rechnung). Anlass: Weggabel 2 aus H293, vom Autor
freigegeben („weiter“). Bezug: OP4 (Setzung SÂ). Werkzeuge: Python (`k512_test_h295.py` → `k512_out.txt`), Wolfram exakt
(`k512b_gegenprobe.wl` → `k512b_out.txt`); beide stimmen überein.

**Urteil nach Vorab: trägt** (K1 bis K4 erfüllt). **Die Rechnung war überwiegend nicht blind:** Die Erwartungen zu allen vier Fragen standen
in der Vorab-Notiz und sind eingetroffen. Blind waren nur die Abzählungen und die Zahlenwerte in T4 und T5. „Trägt“ heißt hier: verträglich.
**Hergeleitet ist die Lage damit nicht.**

## Befund
1. **ε ist keine eigene Wahl (T1, K1).** Auf den Richtungen gilt exakt L(e₈) = 2G und R(e₈) = −2G. Erzeugt derselbe Operator I die
   Brannen-Phase (Felder exp(δI)·U_k(0)) und das Flavor-i, dann ist σ·λ = +2 sin 6δ für (N) und −2 sin 6δ für (G), **gleich für I = L(e₈)
   und I = R(e₈)** (alle 1344 und 336 Fälle; Wolfram symbolisch). Nur die gemischten Paarungen (Phase mit I, Algebra mit −I) drehen das
   Vorzeichen. Sie entsprechen einem antilinearen Wörterbuch. Die Wahl T5(c) aus H293 war eine solche Paarung.
   Damit: Unter einem ℂ-linearen Wörterbuch (das i der Brannen-Phase ist das i der Flavor-Algebra, wie im Modell) ist **σ = ℓ**, ohne
   Rest-Vorzeichen: +1 für „keine Gerade“, −1 für „Gerade“. Die L/R-Frage aus H264 bis H267 fällt hier heraus.
2. **σ hängt nicht an der Bijektion π (T2, K2).** Für alle sechs Zuordnungen Ort → Kopie ist σ·λ = ±2 sin 6δ mit demselben Vorzeichen. Die
   Lage sagt nichts über π und wird von π nicht berührt. H265 (π = id aus N̂ und Knotenkopie) bleibt unverändert; im Gesamtmodell liegen wie
   dort π = id und (0 1) im Fenster (T6).
3. **Die Kern-Definition aus H242 gilt für die Ströme, um 6δ gedreht (T3, K3).** Mit K₁ = Y₁₂, K₂ = Y₀₂, K₃ = Y₀₁ gilt exakt und zyklisch
   **K_aK_b = ℓ·(cos 6δ·K_c + sin 6δ·(2G)K_c) = ℓ·exp(6δ·2G)·K_c.**
   Bei δ = 0 ist das die alte Definition K₃ = K₁K₂ (für (N) mit Pluszeichen). Am Baum δ = π/12 ist es K₁K₂ = ℓ·(2G)K₃: dieselbe Definition
   mit dem Flavor-i davor, in allen 1344 Fällen mit +1, in allen 336 Fällen (G) mit −1. Der Schlussrest als Quaternion-Algebra ist |sin 6δ|;
   am Baum ist er maximal. Die Ströme bilden dort keine Quaternion-Algebra, sondern die Flavor-Algebra. Die Felder selbst schließen in (G) mit
   |sin 3δ| (H242), in (N) nie (Rest 1).
4. **Keine vierte Generation (T4, K4).** Das Komplement der Strom-Geraden hat vier Richtungen (im Beispiel e₁, e₂, e₄, e₇; die vierte ist
   n₃ = (n₀n₁)n₂). Ein viertes Feld auf n₃ gibt für **keine** Phase α₃ eine Darstellung von so(4): Rest² = 17/18 exakt, unabhängig von α₃.
   Grund (auf Papier): Jede Tripel-Relation verlangt 2(α_a + α_b + α_c) ≡ π/2 (mod π); mit drei Phasen im Abstand 2π/3 gibt es keine vierte.
5. **Kernphase (T5, Bericht).** Am Baum zeigt (G) im Kern ab Grad 3 den Winkel 3δ = 45°; (N) zeigt bis Grad 5 nichts und ab Grad 6 die
   Winkel 60°, 120° (das sind 2(α_a − α_b)) und 6δ = 90°. Bei der gemessenen Phase: 38,20° für (G), 76,39° für (N). Die beiden Lagen
   unterscheiden sich also in einer zweiten Größe, unabhängig vom Bit: (G) hat eine Kernphase dritter Ordnung, (N) erst sechster.

## Lesart
- Nach H293 und H295 lautet die Aussage: **Sind die Kantenströme die Kommutatoren der Generationsfelder und ist das Wörterbuch ℂ-linear, dann
  ist das Vorzeichenbit gleich der Lage: SÂ ⇔ die Generationen stehen nicht auf einer Geraden.** Händigkeit, Reihenfolge, Vorzeichen der
  Richtungen, Nummerierung der Kopien, Bijektion π und L/R haben keinen Einfluss.
- Die alte Kern-Gerade (H242) ist kein Hindernis. In (N) ist sie die Gerade der **Ströme**; die Generationen stehen auf drei der vier
  Richtungen ihres Komplements. H242 hatte die Kerne den Sektoren zugeordnet und offen gelassen, ob sie Generationen sind.
- Drei Generationen und nicht vier: Die vierte Richtung des Komplements kann nicht eintreten, solange die Phasen im Abstand 2π/3 stehen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** L(e₈) = 2G = −R(e₈) auf den Richtungen; σ unabhängig von I ∈ {L(e₈), R(e₈)} bei ℂ-linearem Wörterbuch und von π;
  K_aK_b = ℓ·exp(6δ·2G)K_c; Schlussrest |sin 6δ|; so(4)-Rest² = 17/18 für jedes α₃.
- **Gesetzt:** Ströme = Kommutatoren der Generationsfelder (H264 angewandt); ℂ-Linearität des Wörterbuchs (ersetzt „i := 2G“ aus H269);
  Prüfgleichung mit gemeinsamem λ > 0; Phasen 2πk/3 − δ; s = σ. **Die Lage (N) selbst bleibt gesetzt.**
- **Nicht blind:** T1 bis T4 in der Erwartung, T6.
- **Nachträglich (nur beobachtet):** (i) Vier Felder auf dem Komplement mit **gleicher** Phase α stellen so(4) dar, genau bei
  α = π/12 + nπ/6 (Rest² = cos² 6α, σ·λ = −2 sin 6α; Wolfram). Ohne den Kopien-Abstand 2π/3 gäbe es also eine vierte Richtung; mit ihm nicht.
  (ii) Die geschlossene Form exp(6δ·2G) in Befund 3. (iii) Der so(4)-Rest hängt nicht von α₃ ab.

## Kontrollen
- H293 reproduziert ((N) +1, (G) −1). Schnelles Produkt gegen rekursives Produkt geprüft. exp(δL(e₈))u(φ, n) = u(φ − δ, n) und
  exp(δR(e₈))u(φ, n) = u(φ + δ, n) bestätigt.
- Wolfram symbolisch in δ für T1, T2, T3 und in α₃ für T4; Warnung `Symbol::undefined2` betrifft nur lokale Namen.

## Grenzen
- Verträglichkeit ist kein Grund. Kein Befund im Bestand legt die Generationen auf eine Gerade, keiner auf „keine Gerade“.
- Ob das Wörterbuch ℂ-linear ist, ist eine Forderung an das Wörterbuch, kein Ergebnis. Sie ist naheliegend (im Modell gibt es ein i), aber
  gesetzt.
- Die Prüfgleichung ist ein Kriterium aus H269, kein Teil der Feldgleichung.
- Die Kernphasen aus T5 sind nicht mit Daten verglichen; ob im Modell eine Größe die Ordnung 3 oder 6 unterscheidet, ist offen.
- Qiskit und HDL-Vergleich nicht einschlägig. QAM-Lese-Server nicht erreichbar.

## Bilanz der Setzungen H293/H295
| Runde | Gesetzt | Hergeleitet | Wohin die Wahl wanderte |
|---|---|---|---|
| H293 | Ströme = Kommutatoren; i := 2G; Lage | σ = ε·ℓ·sign(δ); Händigkeit fällt heraus | von Händigkeit τ zu Lage ℓ und Vorzeichen ε |
| H295 | Ströme = Kommutatoren; ℂ-lineares Wörterbuch; Lage | ε fällt heraus; π ohne Einfluss; Kern-Definition gilt für Ströme; keine vierte | es bleibt die Lage ℓ |
Das Ziel (s = +1) ist eine Datenforderung (H268), keine Herleitung. Die offene Wahl ist jetzt eine einzige geometrische Angabe. Sie ist
nicht weiter verschoben worden, aber auch nicht begründet.

## Folge
Register unverändert; SÂ bleibt als Setzung geführt. OP4 bleibt offen. Keine Companion-Runde ohne Entscheidung des Autors.

## Weggabel für den Autor
1. **Companion-Runde:** Produktformel (H290), Messbarkeits-Satz (H291) und „Bit = Lage“ (H293/H295) als eine Runde festhalten; im Register
   die Begründungsspalte von SÂ auf „Lage der Generationen (gesetzt)“ umstellen, Zahlen unverändert.
2. **Grund für die Lage suchen:** ob die Feldgleichung oder die Massen (Koide-Kern, H247) zwischen Kernphase dritter und sechster Ordnung
   unterscheiden. Das wäre ein Test der Lage, der das Bit nicht benutzt.
3. **Ruhen lassen.**
Empfehlung: 1, weil der Stand jetzt abgeschlossen und exakt ist; 2 ist die offene Forschungsfrage danach.

## Nummern
Vergeben: H295, k512. Nächste frei: H296, k513, Companion-Runde r82; vor Vergabe gegen `main` und offene Zweige prüfen.
