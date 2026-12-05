# Ergebnis H466 · Gibt es im Bestand eine Regel, die zwischen getrennten diskreten Wahlen auswählt?

Datum 05.12.2026. Vorab: `Vorab_H466.md` (vor der Rechnung festgeschrieben, unverändert). Rechnung `k696_auswahlregel_h466.py` → `k696_out.txt` (Python, numpy/scipy; importiert per exec ohne deren Ausgaben k691 und darüber k690/k664/k517; 15 s), Gegenprobe `k696b_gegenprobe.wl` → `k696b_out.txt` (Wolfram über MCP, exakt/symbolisch bzw. 20-stellig, ein Lauf unter 58 s; nur `Symbol::undefined2`, `General::messages`). Nicht in Wolfram: Prüfgleichung, Sedenionenprodukt, 16×16-Symmetrien, Matrix-Zählung (nur Python). Qiskit nicht eingesetzt (keine neue Schaltung; H440-Form als Formel aus H462).
Bezeichnung wie H461–H465: σ_rel = ε_R·ε_I (Bezug ε_I = +1), j ∈ ℤ₃ Klasse der Re-Phasen (Phase 2π(εm+j)/3 an der Richtung n_m). **Strukturbefund:** (ε_R, j) ist das relative Element σ(g) = εg + t ∈ S₃ der Zuordnung Generation → Kopie (H454), nur durch Phasen an festen Richtungen beschrieben; D1 und D2 sind also zwei Koordinaten **eines** Objekts (B4 = Element von S₃, Bahn schließt ε = − nur über gleiche Reihenfolge aus, H460). t ↔ j ist die Lesart von H454 D (j_eff = 0 für t = 0); für t = 1, 2 hängt die Zuordnung an der S8-Lesart (H455/H456). Alle Pfade unter `notes/research/hilbert_shift_felder_2026_11_24/`.

## Urteil: widerlegt (K1 streng nicht erfüllt, K3 nicht erfüllt)
Urteil des starken Modells nach der Regel der Vorab-Notiz; der Vorschlag „trägt teilweise“ (unten) wird nicht übernommen. Kein Mechanismus des Bestands reduziert die Alternativen von D1 oder D2 ohne neue Regel: M1, M3, M4, M6 wirken auf D1/D2 in 0 von 8 Zellen; M2 wirkt auf D1 nur über die Erweiterung der Prüfgleichung auf gemischte Ströme (neue Regel, gilt nur am Baumpunkt x = 0, nicht bei Z01: Rest 0,0593); M5 wirkt nur mit der Übertragung der H440-Form (neu, H462 C1) und dem Zweig „Grundzustand“, während der Zweig ++ (H443) σ_rel = −1 verlangt (K3). B4 bleibt eine getrennte Anfangsbedingung. Die Bilanz der diskreten Wahlen steht unten (Matrix, Teil C). Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 9 Setzungen)**; Vermerk bei B4.
Neuer, offen benannter Befund: **j-aufgelöst sieht die Energie j** (H462 C1 sagte „die Energie sieht j nicht“ nur für die Form F1 = |W|): in der H440-Form E₀ = −√(J²+4) hat bei J = F4 (|ov|, das ist die H440-Form selbst) und bei F3 (|Im W|, der hermitesche Kopplungsoperator iG) das Element (σ_rel = +1, j = 0) das einzige tiefste E₀ unter allen sechs Elementen von S₃ (F4: −3,6051 gegen −2,531, −2,469, −2,000; F3: −2,4998 gegen −2,145, −2,127, −2,000); bei F2 (|Re W|) liegt j = 2 am tiefsten, bei F1 sind die drei Drehungen entartet. Im Zweig ++ (H443) liegen für alle vier Formen die Spiegelungen (σ_rel = −1, j beliebig) am tiefsten. Das ist die Fähigkeit „Überlapp maximal = Identität“ und hängt an Form, Zweig und an dem Vorzeichen der Kopplung; es ist eine Eigenschaft eines Hamiltonoperators mit relativem Phasenfreiheitsgrad, nicht eine Auswahl im Bestand (Fluss erhält j und σ_rel, A6).

## Urteil: widerlegt (K1 nicht erfüllt, K3 nicht erfüllt)
Urteil des starken Modells nach der Regel der Vorab-Notiz; der Vorschlag wird übernommen. K1: Kein Mechanismus des Bestands reduziert die Alternativen von D1 (σ_rel) oder D2 (t) ohne neue Regel (12 Zellen: 0 wirken, 9 wirken nicht, 3 nur bedingt mit neuer Regel). Symmetrien des Bestands lassen σ_rel unverändert (0 von 18), die Topologie trennt nichts über die Definition hinaus (Holonomie für alle gleich, Windungszahl = ε, Verschlingungszahl ±3 trennt nur die relative Hand), Entscheidung am HC und Fluss wirken nicht. Bedingt: Prüfgleichung über die Sektorgrenze (neu; σ_rel = +1, j frei, bei Z01 nicht lösbar) und Grundenergie in H440-Form mit J = |ov| oder |Im W| (neu; einzig tiefstes (σ_rel = +1, j = 0)). K3 verletzt: Zweig ++ verlangt σ_rel = −1, die Form |Re W| verlangt j = 2.
Strukturbefund (neu): σ_rel und die Klasse j sind ein Objekt, das relative S₃-Element σ(g) = εg + t der Zuordnung Generation → Kopie (t ↔ j gesichert nur für t = 0). B4 ist damit inhaltlich die Wahl eines Elements von S₃ (6 Alternativen) bei Phasen an festen Richtungen; die Bahn schließt die gespiegelten aus, soweit die Orientierung gleich gewählt ist (H460–H465).
Nachträglich, als Kandidat vermerkt: Die Grundenergie mit J = |ov| (Überlapp) wählt genau die Register-Konfiguration (σ_rel = +1, j = 0) als einziges Minimum. Sie braucht zwei neue Regeln (Übertragung der H440-Form auf (Re, Im) und den Zweig „Grundzustand“), und andere Formen wählen anders; kein Herleiten.
B4 bleibt getrennte Anfangsbedingung. Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 9 Setzungen)**; Vermerk bei B4.

## Urteilsvorschlag (Regel der Vorab-Notiz): trägt teilweise, nach Wortlaut; inhaltlich an der Grenze zu widerlegt
Vorschlag; endgültiges Urteil beim Autor. Nach Wortlaut „K1–K3 nur über eine Kopplung an eine andere Setzung (Teil C)“: Es gibt zwei Kandidaten, die zusammen (σ_rel, j) = (+1, 0) treffen: (a) die auf gemischte Ströme erweiterte Prüfgleichung (löst bei σ_rel = +1, s = +1, j beliebig; bei σ_rel = −1 nie; quantisiert die Re-Relativphase auf 60°·n mit σ_P = (−1)ⁿ, bei fester Hand ℤ₃) und (b) die Grundzustandsenergie der H440-Form mit F3/F4 (wählt j = 0). Beide sind **neue Regeln** (Ausdehnung auf die Sektorgrenze; Übertragung der H440-Form und Zweigwahl) und zählen nicht als Herleitung; ersetzt würde B4 durch „Prüfgleichung gilt über die Sektorgrenze“ und „Re/Im koppeln über J ∝ ⟨R, I⟩ im Grundzustand“, das ist Umbenennen (Seed-Regel).
- **K1 streng nicht erfüllt, nach Wortlaut teilweise.** Zahlen: A1: 18 Symmetrie-Zeilen (A, Cm, ψ, je auf beiden Sektoren, 6 Elemente): σ_rel geändert in 0, |W|, |Im W|, |S_K| erhalten in allen; die Kontrollen „nur Re“ ändern σ_rel in 12 von 18, aber |W| um bis 1,5 (keine Symmetrie des Gesamtsystems). A2: Prüfgleichung im Sektor löst für 12 von 12 Re-Fällen (beide ε_R, alle j, beide s); über die Grenze (Baumpunkt d₀ = π/12): σ_rel = +1 in 3 von 6 (j, s) (alle j bei s = +1), σ_rel = −1 in 0 von 6; bei x = φ (d₀ = (π/6−φ)/2) in 0 von 6 (Rest 0,0593 bzw. 0,8348). A5: s. o. A3 (M3): keine Unterscheidung (unten). A4/A6: keine.
- **K2 nur für die beiden Kandidaten erfüllt:** (σ_rel = +1, j = 0) ist die Dateninfo (Z01, H454 D). Der Kandidat (a) lässt j frei (3 von 3), (b) trifft j = 0 nur bei F3/F4.
- **K3 nicht erfüllt.** Der Bestandszweig ++ (H443/H444) verlangt σ_rel = −1 (alle vier Formen; Spiegelungen, j entartet); F2 verlangt j = 2; H465: Energie wählt nicht zwischen getrennten Hamiltonoperatoren; die Prüfgleichung-Erweiterung gilt bei Z01 (x = φ) nicht (0 von 6).

## Matrix Mechanismus × Wahl (36 Zellen; aus `k696_out.txt`, Teil Z2)
Alternativen: D1 σ_rel (2), D2 t bzw. j (3), D3 sign c (2), D4 Lage (N)/(G) (2), D5 Zweig π/6 ∓ φ (2), D6 absolute Hand (2). „vorher → nachher“ zählt physikalisch verschiedene Alternativen. „Status“: verbucht = in Seed-Liste/früherem Ergebnis; neu = in H466 erstmals gerechnet.

| Zelle | Urteil | vorher → nachher | Status | Rechnung / Fundstelle |
|---|---|---|---|---|
| M1×D1 | wirkt nicht | 2 → 2 | verbucht (H460, H461 K1); Zeilen neu | 18 Zeilen: σ_rel geändert in 0; Kontrolle „nur Re“ 12 von 18, |W| 1,5 → 0,5/0 |
| M1×D2 | wirkt nicht | 3 → 3 | verbucht (H455 T_a, H430); ψ-Anker neu | Cm: (j, s) → (−j, −s); ψ: j → j+1 nur mit Versatz des Im-Ankers; bei festem s = +, k = 0 keine Identifizierung |
| M1×D3 | wirkt (Konvention) | 2 → 1 | verbucht (H426, H404, S6) | Cm: (G, R(e₈)) → (−G, −R(e₈)) Rest 0; \|W\|, lk gleich; nur sign(Im W) hängt an c |
| M1×D4 | wirkt nicht | 2 → 2 | verbucht (H416, S4) | Assoziator-Norm 2,000 gegen 0 (G₂-invariant), alle 1344 (N)-Tripel gleich |
| M1×D5 | wirkt nicht | 2 → 2 | verbucht (H245 A) | δ → π/3 − δ tauscht die Zweige, b² +0,0350 gegen −0,0335 (Python und Wolfram) |
| M1×D6 | wirkt (Konvention) | 2 → 1 | verbucht (H405, S5 entfallen) | globale Spiegelung (K G K, K R8 K = −L8): lk +3 wie (G, R8) |
| M2×D1 | bedingt | 2 → 1 | verbucht (H461 G4); j, s neu | Erweiterung auf gemischte Ströme: σ_rel = +1: 3 von 6, −1: 0 von 6 (nur am Baumpunkt; bei Z01 0 von 6) |
| M2×D2 | wirkt nicht | 3 → 3 | verbucht (H454 K3, H455); ℤ₃-Quantisierung neu | erweiterte Prüfgleichung löst bei χ = 60°·n mit σ_P = (−1)ⁿ, bei fester Hand ℤ₃, alle j gleich (192 Tripel) |
| M2×D3 | wirkt nicht | 2 → 2 | verbucht (S6, H404) | positive Frequenz legt I = sign(c)R(e₈) fest, nicht c |
| M2×D4 | wirkt (gegen Daten) | 2 → 1 | verbucht (H416 F1) | Fano-Abschluss wählt (G) |
| M2×D5 | wirkt | 2 → 1 | verbucht (H245, H413, S11) | Im: Wurzeln ≥ 0 hergeleitet; Re: N̂ reell = Setzung S11 |
| M2×D6 | wirkt nicht | 2 → 2 | verbucht (H405) | Prüfgleichung löst mit +G (σ_P = +1) und −G (σ_P = −1): Hand in σ_P absorbiert |
| M3×D1 | wirkt nicht | 2 → 2 | neu; Windung = ε verbucht (H460) | Holonomie −1 gleich (Rest 3·10⁻¹⁶); w_R·w_I = σ_rel (Umschreibung); Pfad ε: 1 → −1, \|W\| 1,5 → 0 stetig, kein Schutz |
| M3×D2 | wirkt nicht | 3 → 3 | neu | Windung (+1), \|W\| (3/2), Holonomie entlang χ ∈ [0, 4π/3] konstant: j ist ein Punkt auf einem Kreis |
| M3×D3 | wirkt nicht | 2 → 2 | neu | Hopf-Wert lk = +3,0003 (Wolfram 3,0022 bei N = 240) für I = ±R(e₈) und ±G |
| M3×D4 | wirkt nicht | 2 → 2 | neu (Zahl) | Assoziator trennt (N)/(G), wählt nicht; \|W\| gleich |
| M3×D5 | wirkt nicht | 2 → 2 | neu | Holonomie = Gegenphase nur auf den Feldern; C(d) und C(d+π) haben verschiedene Spektren (Wolfram: gleiche Mengen False) |
| M3×D6 | wirkt nicht (stützt Konvention) | 2 → 1 | neu | lk(G, R8) = +3, lk(K G K, R8) = −3, globale Spiegelung +3 |
| M4×D1 | wirkt nicht | 2 → 2 | verbucht (H324) | Ausgänge ½ : ½, Martingal 2·10⁻¹⁶ (Wolfram symbolisch 0), Cm-Bilder, σ_rel erhalten |
| M4×D2 | wirkt nicht | 3 → 3 | verbucht (H455) | t = 0 ↔ j = 0 unter Cm erhalten |
| M4×D3 | wirkt (statistisch) | 2 → Ausgang | verbucht (H324, S10) | HC-Ausgang ist die Wahl sign(c) |
| M4×D4 | wirkt nicht | 2 → 2 | verbucht (H324) | SÂ gerade |
| M4×D5 | wirkt nicht | 2 → 2 | neu (aus A1 abgeleitet) | Cm erhält den Zweig |
| M4×D6 | wirkt nicht | 2 → 2 | verbucht (H324) | lk(C G C) = +3 |
| M5×D1 | bedingt | 2 → 1 (Grundzustand) | teils verbucht (H462 C1, H463, H465) | Grundzustand σ_rel = +1 tiefer, Zweig ++ σ_rel = −1; Bestand nennt keinen Zweig |
| M5×D2 | bedingt | 3 → 1 (F3, F4); F2: j = 2; F1: 3 → 3 | neu | s. Befund oben; Form und Zweig nicht aus dem Bestand |
| M5×D3–D6 | wirkt nicht | je 2 → 2 | verbucht (H465, H416, H405); D5 neu | \|W\|, \|Im W\| invariant unter Cm; beide Zweige \|W\| = 1,5 |
| M6×D1–D6 | wirkt nicht | je gleich | verbucht (H416, H465 C); j neu | Fluss erhält (\|W\|, arg W): 6 von 6 Elementen Fixpunkt, Abw. 4·10⁻¹⁶; Multiplikatoren Betrag 1 |

Zählung: 28 wirkt nicht, 5 wirkt (Konvention/Abschluss: M1×D3, M1×D6, M2×D4, M2×D5, M4×D3), 3 bedingt (M2×D1, M5×D1, M5×D2); 27 Zellen verbucht, 9 neu. Auf D1/D2 (12 Zellen): 9 wirkt nicht, 3 bedingt, 0 wirkt.

## Teil B · D1 und D2 je Mechanismus
- **D1 (σ_rel):** M1 2 bleiben (keine Symmetrie bildet +1 auf −1 ab; relative Invariante); M2 im Sektor 2, mit Erweiterung 1 (+1); M3 2 (Windung, Holonomie, Hopf-Wert); M4 2; M5 1 im Grundzustand, 1 (−1) im Zweig ++; M6 2. Daten (σ_rel = +1): getroffen von M2-Erweiterung und M5-Grundzustand, verfehlt von M5-Zweig ++.
- **D2 (t ↔ j):** M1 3; M2 3 (ℤ₃ folgt aus der erweiterten Prüfgleichung bei fester Hand, ohne Auswahl); M3 3; M4 3; M5 1 (F3, F4 → j = 0), 1 (F2 → j = 2), 3 (F1); M6 3. Daten (t = 0 ↔ j = 0): F3/F4 treffen, F2 nicht. Die Abhängigkeit von t an S8-Lesart und Zweig (H455–H458) bleibt (Fundstellen unten).

## M3 (Topologie) im Einzelnen
- **ℤ₂-Holonomie exp(2πG) = −1:** auf allen 16 Komponenten (Rest 7,5·10⁻¹⁵; Wolfram exakt −Id auf Richtungs- und Kernblock); wirkt auf jedes Re-/Im-Feld als −1, relative Holonomie Re/Im = (−1)(−1) = +1; W bleibt (Rest 0); R → −R allein gäbe W → −W (kein Bestandsvorgang). Unterscheidet keine Alternative.
- **Windungszahlen:** w = ε (Im ±1; Re ±1 unabhängig von j); w_R·w_I = σ_rel, w_R + w_I ∈ {2, 0, −2}. Eine Bedingung „Summe 0“ (σ_rel = −1, gegen Daten) oder „Differenz 0“ (σ_rel = +1) wäre dieselbe Wahl in anderer Schreibweise; im Bestand nicht gesetzt. Stetiger Pfad ε = 1 − 2λ: |W| 1,5 → 0, E₀(F4) −3,605 → −2,000, kein Maximum dazwischen; die Windung springt nur, wo eine Phasendifferenz durch π geht (Schnitt der Zählung, keine Feldsingularität). σ_rel und j sind **nicht topologisch geschützt**; die Werte ε = ±1, j ∈ ℤ₃ entstehen aus ψ³ = g³ = 1.
- **Hopf-Wert / Verschlingungszahl** der G-Bahnen in der gewichteten Hopf-Faserung (Kern + Richtung, Ladungen ±3/2 : ±1/2): lk = +3,0003 (Gauss-Summe, N = 700; Wolfram N = 240: 3,0022) für G, −G, C G C mit I = ±R(e₈); lk = −3 für K G K mit I = ±R(e₈) und für G mit I = ±L(e₈) (dort gemischte Ladungsvorzeichen, S6-Spektralbedingung verletzt); globale Spiegelung (K G K, K R8 K = −L8): +3. Der Hopf-Wert unterscheidet die relative Hand (G gegen I), nicht D3 und nicht die absolute Hand D6.
- **ℤ₃-Neutralität:** W ≠ 0 ⇔ gleicher ℤ₃-Charakter (H462); eine relative ℤ₃-Symmetrie (ψ auf Re allein) verbietet W für alle Elemente (W' = e^{−2πia/3}W). Nur Auswahl, wenn die Kopplung gesetzt ist.
- **ℤ₂ von ℤ₆ (H245):** Die Holonomie ist auf den Feldern die Gegenphase θ → θ+π (u(θ+π) = −u(θ), 3·10⁻¹⁶), im Operator aber nur Konjugation; die Gegenphase d → d+π ersetzt X durch −X und ändert das Spektrum ({0; 0,634; 2,366} gegen {−0,366; 1,366; 2,000}). Der Zweig bleibt Gültigkeitswahl (M2).
- **Assoziator:** G₂-invariante ℤ₂-Klasse (2,000 gegen 0), trennt (N) von (G), wählt nicht.
Ergebnis: **keine topologische Größe unterscheidet die Alternativen von D1 oder D2 anders als durch die Definition der Alternativen selbst.**

## Teil C · Kopplungen zwischen Wahlen
- **σ_rel und t sind ein Objekt** (S₃-Element); |W| = 3/2 für die Drehungen (t = 0, 1, 2), 0 für die Spiegelungen (je 5376 Zeilen, 1344 Tripel × 2 δ × 2 Zweige). Eine Wahl legt die andere nicht fest; die Phase arg W (−91,13°, +148,87°, +28,87°) trägt j.
- **σ_rel an D3/D6:** |W| und das Muster 3/2 gegen 0 unabhängig von c und h; nur sign(Im W) hängt am Produkt c·h. S6 legt I = sign(c)R(e₈) fest (Ladungen einheitlich negativ nur für η = sign c); die zwei c sind Cm-Bilder (G → −G, R8 → −R8). Keine Setzung von D3/D6 legt σ_rel fest.
- **t an D4/D5:** D5 (Zweig) lässt |W| gleich und verschiebt arg W um φ = 2,268°, j-Raster (120°) bleibt; D4: |W| für (N) und (G) gleich. t hängt über S8-Lesart und Zweig (H455: Index + S8-Im t = 0, Index + S8-R t = 2; H456, H458) an den Re-Lesarten, nicht an D4/D5.
- **D3 × D6:** vier Alternativen, zwei physikalisch verschiedene (Produkt c·h), gleichwertig unter Cm (H405, H426).

## Teil D · Kontrollen (reproduziert)
H460: A bildet σ = +1-Felder auf σ = −1-Felder ab (Rest 0), Bahnrest 0,966 (H460 B1); H454/H459: Bahnrest 1,1·10⁻¹⁶ gegen 0,966; H405: C G C = −G (0), Prüfgleichung absorbiert die Hand; H324: ½ : ½ und Martingal; H462: W = −0,02968 − 1,49971 i, |W| = 1,5 gegen 0 (Python und Wolfram exakt); H464/H465: Spinmittel-Zweig positiv (Wolfram Reduce True); H247: Holonomie −1 (7,5·10⁻¹⁵); G Eigenwerte ±3/2 (1), ±1/2 (7).

## Hergeleitet, gesetzt, nachträglich, nicht blind
- **Hergeleitet (Python, Wolfram wo genannt):** Symmetrie-Wirkung auf (σ_rel, j, s); Windungszahl = ε; Holonomie, Hopf-Wert, Assoziator; W-Formel W = −(i/2)·3·e^{−i(2πj/3 − s d₀ + δ)} (Wolfram symbolisch) und die S₃-Tabelle; j-aufgelöste Grundenergien; Prüfgleichung-Erweiterung mit j, s und stetigem χ; Martingal.
- **Gesetzt:** (ε_R, j) ↔ S₃/t-Zuordnung (Lesart aus H454 D); H440-Form E₀ = −√(J²+4Γ²) mit Γ = 1 und J = Form F1–F4 (Übertragung aus H462); Zweig ++ aus H443; Ausdehnung der Prüfgleichung auf gemischte Ströme (aus H461 G4).
- **Nachträglich gefunden:** dass (σ_rel, t) ein S₃-Element sind und die Prüfgleichung-Erweiterung χ in 60°-Schritten quantisiert (σ_P wechselt); dass F3/F4 j = 0 allein als tiefstes treffen (nicht vorab erwartet, im Gegensatz zur Aussage „Energie sieht j nicht“ aus H462 für F1).
- **Nicht blind:** Teil D und die meisten verbuchten Zellen (aus H460–H465, H416, H405, H324); blind waren M3 (Hopf, Windung, Pfade), j-Aufschlüsselung von M2/M5 und die S₃-Struktur.
- **Grenzen:** Prüfgleichung, Sedenionenprodukt und 16×16-Symmetrien nur Python; Hopf-Zahl numerisch (Diskretisierung ~3·10⁻⁴); Zellen M4×D5 und einzelne M5/M6-Zellen stützen sich auf Zitate bzw. Ableitung aus A1; t ↔ j nur für t = 0 gesichert.

## Seed-Liste (Liste selbst nicht geändert)
**Zahl gleich (6 Zahlen, 1 Bit, 9 Setzungen).** B4 bleibt. Vermerk-Vorschlag für B4: „H466 (widerlegt nach strenger Lesart): Keine Regel des Bestands wählt zwischen den getrennten diskreten Wahlen; (σ_rel, t) ist ein Element von S₃ (Phasen an festen Richtungen: (ε_R, j)), und weder Symmetrie (0 von 18 Zeilen ändern σ_rel), Abschluss (Prüfgleichung im Sektor löst 12 von 12), Topologie (Holonomie −1 gleich; Windung = ε; Hopf-Wert +3 für ±G; σ_rel und j stetig verbunden, kein Schutz), HC (½ : ½, Cm-Bilder) noch Fluss (6 von 6 Fixpunkte) reduziert D1/D2. Bedingt: die auf gemischte Ströme erweiterte Prüfgleichung (σ_rel = +1, s = +1, j frei; nur am Baumpunkt, bei Z01 0 von 6) und die Grundenergie der H440-Form mit |Im W| oder |ov| (einziges Minimum (+, j = 0)); beide sind neue Regeln, der Zweig ++ (H443) verlangt σ_rel = −1.“
