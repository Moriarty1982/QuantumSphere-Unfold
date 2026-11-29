# Ergebnis H298 (k515): Die Lage „keine Gerade“ ist genau die Lage, in der jede Generation ihr eigenes Vorzeichen frei hat. Der Bestand erzwingt sie nicht

Stand 29.11.2026. Vorab-Notiz: `Vorab_H298_Lage_Grund.md` (Commit 1123828, vor der Rechnung). Anlass: Weggabel 2 aus H295, vom Autor
gewählt („dann versuchen wir 2. zuerst“). Bezug: OP4 (Setzung SÂ). Werkzeuge: Python (`k515_test_h298.py` → `k515_out.txt`; Nachtrag
`k515c_nachtrag.py` → `k515c_out.txt`), Wolfram exakt (`k515b_gegenprobe.wl` → `k515b_out.txt`); beide stimmen überein.

**Urteil nach Vorab: trägt teilweise.** K1 erfüllt, K2 erfüllt, K3 nicht erfüllt.
- Blind waren T3 (allgemeine Lage), T4 (Wirkung der Ströme) und T6 (Nullteiler). T1, T2, T5 und T7 waren nicht blind; ihre Erwartungen
  standen in der Vorab-Notiz und sind eingetroffen.
- Nachträglich (`k515c`, nach dem ersten Lauf gestellt): Summenfeld mal Summenstrom für alle Phasen und Zwischenlagen; die zyklische
  Verschiebung der Generationen als Automorphismus.

## Befund

Schreibweise wie H293: Felder U_k = u(2πk/3 − δ, n_k), Ströme Y_ab = ½[U_a, U_b]; (N) keine Gerade, (G) Gerade (Quaternion-Tripel);
φ₃(n₀, n₁, n₂) = ⟨n₀ × n₁, n₂⟩.

1. **Die Darstellung erzwingt die Orthogonalität (T3, blind, K2 erfüllt).** In H293 waren die drei Richtungen orthonormal **gesetzt**.
   Lässt man beliebige Einheitsvektoren zu, dann gilt:
   - Scharen: Zwei Richtungen im Winkel 85°, 75°, 60° mit dritter Richtung wie in (N) oder (G) geben den kleinsten Rest 0,166, 0,464,
     0,771 (Wolfram: 0,165592, 0,464109, 0,770951, jeweils bei δ ≡ 15° mod 30°). Gleichwinklige Tripel mit φ₃ = 0 und Paar-Kosinus 0,1,
     0,3, 0,5 geben 0,316, 0,750, 0,932. Lösungen gibt es nur beim Winkel 90°.
   - Suche: 300 zufällige schiefe Tripel, je zwei Läufe, lokale Minimierung des Rests über Tripel und Phase. **Alle 600 Läufe enden bei einer
     exakten Lösung** (Rest < 10⁻⁷), und jede Lösung ist orthonormal (größter Paar-Kosinus 1,6·10⁻⁸) mit δ ≡ 15° (mod 30°) und λ = 2.
     556 Lösungen haben φ₃ = 0 und das Vorzeichen +1, 44 haben |φ₃| = 1 und das Vorzeichen −1. Dazwischen liegt keine.
   - Damit ist „orthonormal“ keine eigene Setzung mehr. Die Prüfgleichung lässt nur die beiden Lagen (N) und (G) übrig; das Vorzeichen ist
     in jedem Lauf das aus H293. Das ist eine numerische Aussage (Suche von 600 Startpunkten), kein Beweis.
2. **Paritäts-Satz (T1, T2; nicht blind; K1 erfüllt).**
   - Einen Automorphismus P von 𝕊 mit P U_k = −U_k für alle drei Generationen gibt es genau bei φ₃ = 0. Geprüft: 200 schiefe Tripel mit
     φ₃ = 0 (P ausdrücklich gebaut, Defekt 5·10⁻¹⁵); 200 Tripel mit φ₃ ≠ 0 (kleinster Abstand zur Parität immer > 0, zwischen 0,34·φ₃² und
     0,80·φ₃²); (G) Abstand 0,75.
   - **Einzel-Paritäten:** Für jede Generation einzeln gibt es einen Automorphismus P_a (n_a ungerade, die beiden anderen gerade) genau
     dann, wenn das Tripel orthonormal ist und in Lage (N) steht. In (N) sind das acht der 24 Automorphismen aus H291 (Wolfram exakt). In
     (G) gibt es nur die Muster mit einer geraden Zahl von Vorzeichenwechseln. Ein schiefes Tripel mit φ₃ = 0 hat die gemeinsame Parität,
     aber keine Einzel-Parität (Abstand 0,046 bei Paar-Kosinus 0,3).
   - **Ladungen in (N):** Feld a trägt den Einheitsvektor von 𝔽₂³, Strom Y_ab die Summe zweier, die vierte Richtung (n₀n₁)n₂ trägt
     (1, 1, 1), der Kern 0. Unter der gemeinsamen Parität sind die Felder ungerade und die Ströme gerade.
   - **Kern:** Bei φ₃ = 0 hat kein Wort ungeraden Grades einen Kernanteil: exakt 0 für alle 54, 3402 und 288684 Wörter vom Grad 3, 5, 7
     in (N), am Baum und bei der gemessenen Phase; Wolfram symbolisch in δ für Grad 3. Sonst ist der größte ungerade Kernanteil genau
     |φ₃| (Summe der Quadrate über Grad 3: 12 cos² χ). In (G) ist der Kern von (U₀U₁)U₂ gleich −cos 3δ + sin 3δ·e₈. In (N) hängt der Kern
     erst ab Grad 6 von δ ab, in (G) ab Grad 3 (wie H291, H295).
3. **Abschluss spricht für die Gerade (T5, Erwartung notiert, eingetroffen).**
   - (G): Die Felder erzeugen für δ ≢ 0 eine achtdimensionale Algebra (eine Oktonion-Algebra ℍ ⊕ ℍe₈), bei δ = 0 die Quaternionen.
     Kern, Felder und Ströme zusammen sind abgeschlossen (Rest 0; Wolfram: alle 64 Produkte im Spann).
   - (N) und jede Zwischenlage: Die Felder erzeugen ganz 𝕊; kein Spann aus Kern, Feldern und Strömen ist abgeschlossen (Rest 1).
   - Das Gewicht 3/2 von G auf dem Kern ist dreimal das Gewicht ½ der Richtungen. In (G) ist das Tripel-Wort ein Kernelement mit Phase 3δ
     (am Baum 180° ∓ 45°); in (N) liegt es auf der vierten Richtung.
4. **Wirkung der Ströme auf die Felder (T4, blind).** Für beide Lagen und jedes δ dreht L(Y_ab) die Felder a und b exakt ineinander
   (U_a ↦ U_b, U_b ↦ −U_a). Das dritte Feld U_c wird nicht auf null abgebildet: in (N) auf die vierte Richtung (Wolfram:
   −sin(δ + π/6), −cos(δ + π/6) auf e₇, e₁₅), in (G) in den Kern. Die Operator-Fassung der Prüfgleichung
   ([ρ(Y_e), ρ(Y_f)] = λ·c·ρ((2G)Y_g) für ρ = L, R, ad) gilt in **keiner** Lage (relativer Rest 0,88 bis 1,00). Die Darstellung der
   Flavor-Algebra ist also eine Aussage über die drei Klammern der Ströme, nicht über ihre Wirkung auf die Felder. Kein Unterschied
   zwischen den Lagen, der eine von beiden auszeichnet.
5. **Nullteiler (T6, blind; Nachtrag).**
   - Das Summenfeld F = U₀ + U₁ + U₂ ist für jede orthonormale Lage ein Nullteiler (q = Σ e^{2iθ_k} = 0), ebenso die drei anderen
     Vorzeichen-Summen und die Vorzeichen-Summen der Ströme. Der Annihilator ist vierdimensional.
   - **In (N) ist F·J = J·F = 0 für den zyklischen Summenstrom J = Y₀₁ + Y₁₂ + Y₂₀, für jedes δ** (Wolfram symbolisch: alle 16 Komponenten
     null). In (G) ist F·J = −3 cos 3δ − 3 sin 3δ·e₈, also ein reines Kernelement. Für Zwischenlagen ist |F·J| = 3·|cos χ| = 3·|φ₃|.
     Der Annihilator von F liegt in (N) ganz in den Richtungen der Felder, der Ströme und der vierten Richtung (Anteile ¼, ½, ¼), in (G)
     ganz außerhalb der Geraden.
   - Lesart: Der Kernanteil von F·J ist der Überlapp der Ströme mit den Feldern (⟨Y_ab, U_c⟩ = ±cos 3δ in (G), 0 in (N)). In (N) sind
     Felder und Ströme verschiedene Freiheitsgrade; in (G) liegt jeder Strom in der komplexen Geraden der dritten Generation.
6. **Unentschieden (nicht blind):** Die zyklische Verschiebung U_k ↦ U_{k+1} ist in beiden Lagen ein Automorphismus (Element von G₂ mal
   Phase 2π/3; Defekt 6·10⁻¹⁶). Die Entsprechung „Strom zu Feld wie Re- zu Im-Baum“ gilt nur am Baum (2δ_Im = π/6 = δ_Re); am
   Registerpunkt ist 2δ_Im = 25,465° gegen δ_Re = 27,732°, der Unterschied ist genau φ. Sie unterscheidet die Lagen nicht.

## Was die Kandidaten sagen

| Forderung | Stand im Bestand | wählt |
|---|---|---|
| Darstellung der Flavor-Algebra (H269, H293) | gestellt (Kriterium) | orthonormal, (N) oder (G); nicht zwischen beiden |
| Abschluss, Leck (H238, H242) | gestellt für Kopien und Kerne, nicht für Generationen | (G) |
| Kern-Gewicht 3/2 = 3 · ½ (H247, H290) | Beobachtung | passt zum Kernterm dritter Ordnung von (G) |
| ℤ₃ der Kopien (H241), Kopie = Generation (H265) | gestellt | keine |
| Feld und Strom wie Im- und Re-Baum (H293) | Beobachtung, nur am Baum | keine |
| Nullteiler (H139, H287) | keine Forderung | (N) hat ein Nullteiler-Paar aus Summenfeld und Summenstrom, (G) keines |
| Messbarkeit (H291) | Satz, keine Forderung | (N): nur gerade Wörter im Kern; (G): auch ungerade |
| **Einzel-Paritäten der Generationen** | **neu** | **(N), und die Orthogonalität dazu** |

**K3 fällt:** Keine Forderung, die im Bestand schon gestellt ist, wählt (N). Die einzige, die überhaupt eine Lage wählt (Abschluss), wählt
(G); sie ist im Bestand aber nur für die Kopien und die alten Kerne gestellt, nicht für die Generationen (H295: die Kern-Gerade ist in (N)
die Gerade der Ströme).

## Lesart
- **Was (N) bedeutet.** Drei gleichwertige Fassungen (exakt, für orthonormale Tripel):
  1. Das Vorzeichen jeder einzelnen Generation ist frei wählbar (Einzel-Paritäten sind Automorphismen).
  2. Der Kern enthält kein Wort mit ungerader Felderzahl, insbesondere keinen Term aus je einem Feld jeder Generation.
  3. Summenfeld und Summenstrom löschen sich aus (F·J = 0); Felder und Ströme überlappen nicht.
- **Warum Fassung 1 naheliegt.** Auf der Matrix-Seite des Wörterbuchs (j_ab = i(E_ab − E_ba), Mischungsmatrix) ist das Vorzeichen jedes
  Basisvektors eine Konvention: Die Beträge der Mischungsmatrix und die Jarlskog-Größe ändern sich nicht. Verlangt man, dass das
  Wörterbuch diese Konvention auf die Algebra-Seite überträgt (wie H295 es für das i verlangt hat: ℂ-linear), dann muss U_a ↦ −U_a bei
  festen U_b, U_c ein Automorphismus sein. Das gibt (N) und die Orthogonalität. In (G) wäre das Vorzeichen einer einzelnen Generation
  über den Kernterm dritter Ordnung sichtbar.
- **Was das nicht ist.** Die Forderung ist zu (N) gleichwertig. Sie ist eine Umformulierung mit physikalischem Namen, kein Beweis aus dem
  Bestand. Ob das Modell die Vorzeichen-Freiheit haben muss, ist eine neue Forderung an das Wörterbuch.
- **Gegenlesart.** Wer Abschluss verlangt (die Generationen bilden mit Kern und Strömen eine Algebra), bekommt (G) und damit das
  verworfene Vorzeichen. Die beiden Forderungen schließen sich aus: Parität oder Abschluss. Die Daten (H268) stehen auf der Seite der
  Parität.
- **Folge, die das Bit nicht benutzt.** In (N) kann der Kernwinkel 45° (H247) nicht als 3δ des Generations-Tripels gelesen werden
  (H290 hatte diese Lesart notiert); im Kern stehen erst 2(α_a − α_b) und 6δ. Das ist keine Messgröße des Registers.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** Paritäts-Satz mit Einzel-Paritäten und Ladungen in 𝔽₂³; ungerade Kernwörter null genau bei
  φ₃ = 0 (Grad 3 symbolisch, Grad 5 und 7 numerisch exakt 0); Abschluss von (G) als Oktonion-Algebra; L(Y_ab) als Drehung der Felder a, b;
  F·J = 0 in (N) für jedes δ, F·J = −3(cos 3δ + sin 3δ·e₈) in (G), |F·J| = 3|cos χ|.
- **Numerisch, blind:** Die Prüfgleichung hat in allgemeiner Lage nur orthonormale Lösungen mit φ₃ ∈ {0, ±1} (600 von 600 Läufen).
  Kein Beweis.
- **Gesetzt (unverändert):** Ströme = Kommutatoren der Generationsfelder (H264 angewandt); ℂ-lineares Wörterbuch (H295); Prüfgleichung
  mit gemeinsamem λ > 0; Phasen 2πk/3 − δ; s = σ. **Neu benannt, nicht hergeleitet:** die Einzel-Paritäten.
- **Entfallen als Setzung:** „orthonormale Richtungen“ (folgt aus der Prüfgleichung numerisch, aus den Einzel-Paritäten exakt).
- **Nicht blind:** T1, T2, T5, T7.
- **Nachträglich:** F·J für alle Phasen und Zwischenlagen; die vier Vorzeichen-Paare (a, a) mit (Σ a_kU_k)(Σ a_kY_k) = 0; die zyklische
  Verschiebung als Automorphismus; die Lesart „Parität oder Abschluss“.

## Kontrollen
- H293 reproduziert ((N) +1, (G) −1). Schnelles Produkt gegen rekursives Produkt geprüft.
- **Lauf 1 war in zwei Auswertungen fehlerhaft** und liegt als `k515_out_lauf1_fehlerhaft.txt` bei: (i) Die Dimension der erzeugten
  Algebra war falsch (16 statt 8 für (G)), weil der Spann aus den ersten Spalten einer QR-Zerlegung gebildet wurde; jetzt über die
  Singulärwerte. (ii) In T3(b) war das Vorzeichen nicht um das Vorzeichen von λ bereinigt (267 gegen 269). Beide Fehler sind vor der
  Auswertung behoben; die Lösungsmenge selbst (600 von 600, alle orthonormal, φ₃ ∈ {0, ±1}) war in Lauf 1 dieselbe. Kein Kriterium
  wurde geändert.
- Sucher für die Parität: an (N) 1,5·10⁻¹¹, an (G) 0,750, Zwischenlage 45° 0,201.
- Wolfram: Warnung `Symbol::undefined2` betrifft nur lokale Namen. Symbolische Nullreste und Rückgabewerte sind in `k515b_out.txt`
  getrennt benannt.

## Grenzen
- Der Satz „nur orthonormale Lösungen“ stützt sich auf eine Suche. Lösungen, die die Suche nicht erreicht (isolierte Punkte mit kleinem
  Einzugsbereich), sind nicht ausgeschlossen.
- Die Prüfgleichung ist ein Kriterium aus H269, kein Teil der Feldgleichung (wie in H293, H295).
- Die Vorzeichen-Freiheit auf der Matrix-Seite ist die allgemeine Umeichungs-Freiheit einer Mischungsmatrix; sie ist hier nicht am
  Gesamtmodell (k485) nachgerechnet.
- Für die Massen liest das Modell Projektionen auf eine feste Kopie (H291); diese sind keine Invarianten der Automorphismen. Ob die
  Einzel-Paritäten mit dieser Lesart verträglich sind (U_a ↦ −U_a verschiebt die Phase um π), ist nicht geprüft.
- Qiskit und HDL-Vergleich nicht einschlägig. QAM-Lese-Server in dieser Sitzung nicht verfügbar; keine MMA-Belege abgerufen.

## Bilanz der Setzungen H293, H295, H298
| Runde | Gesetzt | Hergeleitet | Wohin die Wahl wanderte |
|---|---|---|---|
| H293 | Ströme = Kommutatoren; i := 2G; orthonormal; Lage | σ = ε·ℓ·sign(δ); Händigkeit fällt heraus | von Händigkeit τ zu Lage ℓ und Vorzeichen ε |
| H295 | Ströme = Kommutatoren; ℂ-lineares Wörterbuch; orthonormal; Lage | ε fällt heraus; π ohne Einfluss; Kern-Definition gilt für die Ströme | es bleibt die Lage ℓ |
| H298 | Ströme = Kommutatoren; ℂ-lineares Wörterbuch; Lage **oder** Einzel-Paritäten | „orthonormal“ folgt; Lage ⇔ Einzel-Paritäten ⇔ kein ungerades Kernwort ⇔ F·J = 0 | von „Lage“ zu „Vorzeichen jeder Generation ist Konvention“ (gleichwertig) |

- **Ist das Ziel selbst eine gesetzte Eingabe?** Das Ziel s = +1 ist eine Datenforderung (H268, θ₁₃ bei −22σ für s = −1). Es ist nicht
  gesetzt, aber auch nicht hergeleitet.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Zum Teil. „Lage“ gibt es nur, weil H293 jeder Generation eine eigene Richtung
  gibt. Im Massen-Bild (H247) liegen die drei Generationen als Kopien-Amplituden **eines** Feldes auf einer Richtung; dort gibt es keine
  Ströme als Kommutatoren (H264: nur ein Kernteil). Dass die Generationen drei Richtungen haben, ist die Setzung, an der die ganze Frage
  hängt.
- **Stillschweigend gewählte Weggabelung:** „Parität oder Abschluss“. Bis H269 war Abschluss die stillschweigende Wahl (Quaternion-Tripel
  wie die alten Kerne). Die Daten verlangen die andere Seite. Diese Wahl liegt beim Autor.
- Diese Runde hat die Wahl einmal umbenannt und eine Setzung entfernt (orthonormal). Eine weitere Runde, die nur wieder einen
  gleichwertigen Namen findet, wäre kein Fortschritt.

## Folge (wie vorab festgelegt)
Register unverändert; SÂ bleibt als Setzung geführt. OP4 bleibt offen. Keine Companion-Runde ohne Entscheidung des Autors.

## Weggabel für den Autor
1. **Die Forderung annehmen:** „Das Vorzeichen jeder Generation ist eine Konvention“ als Postulat führen, an der Stelle von SÂ (in der
   nächsten Companion-Runde; Zahlen des Registers unverändert, nur die Begründungsspalte). Das Bit hieße dann: Parität statt Abschluss.
2. **Die Forderung prüfen:** ob die Einzel-Paritäten mit der Massen-Lesart (Projektion auf eine feste Kopie, H173/H247) und mit N̂
   verträglich sind, und ob irgendein Befund im Bestand den Abschluss der Generationen braucht. Das wäre der Test, der Fassung 1 stützt
   oder zu Fall bringt.
3. **Ruhen lassen.**
Empfehlung: 2 vor 1. Die Forderung ist exakt und hat einen physikalischen Namen, aber sie ist noch nicht gegen die Massen-Lesart geprüft.

## Nummern
Vergeben: H298, k515 (k515, k515b, k515c). Nächste frei: H299, k516, Companion-Runde r84; vor Vergabe gegen `main` und offene Zweige
prüfen.
