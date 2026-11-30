# Ergebnis H299 (k516): Paritäts-Forderung gegen Massen-Lesart (H247) und N̂ (H173)

Datum: 30.11.2026. Vorab-Notiz: `Vorab_H299_Paritaet_Massen.md` (Commit e503caa, vor der Rechnung). Für OP4. Register v5.7.0 unverändert.

## Urteil
**Trägt teilweise** (nach der Vorab-Regel: verträglich nur passiv und nur mit einer benannten neuen Setzung; T6 widerlegt).
In Worten: **Als Symmetrie des Modells trägt die Paritäts-Forderung nicht.** Massen-Lesart, N̂ und Kopplung sind linear in den Amplituden;
jede Parität ändert die Registerzahlen weit außerhalb der Fenster. Verträglich ist sie nur als Umbenennung, bei der die Ablese-Richtungen
mitgedreht werden. Dann sagt sie nichts über die Massen, und sie ist auch kein Grund für die Lage mehr (siehe Berichtigung).

## Berichtigung zu H298 (append-only, hier statt dort)
H298 las die Einzel-Paritäten als „Umeichungs-Freiheit der Mischungsmatrix auf der Feld-Seite“. Das war zu stark.
- Auf der Matrix-Seite wirken D und −D gleich (die Ströme sind bilinear, Y_ab → ε_aε_b·Y_ab). Es gibt nur vier verschiedene Wirkungen, und
  die erzeugen schon die vier **geraden** Muster (+++), (+−−), (−+−), (−−+).
- Die geraden Muster sind in **jeder** orthonormalen Lage Automorphismen: in (N), auf der Geraden (G) und in der Zwischenlage 45° (T1, Wolfram A).
- Die Lage (N) zeichnet also nur die **ungeraden** Muster aus, gleichwertig die gemeinsame Parität P. Die Umeichung der Mischungsmatrix
  verlangt sie nicht. Der Paritäts-Satz aus H298 bleibt richtig; die Lesart als Grund fällt.

## Befunde
**T1 (nicht blind).** Automorphismus je Muster: (N) 8 von 8; (G) und Zwischenlage 45° je 4 von 8, genau die geraden.

**T2, Massen-Lesart a_k = 1/√2 + ε_k o_k.**
- Koide: K = ⅔ nur für die einheitlichen Muster (+++) und (−−−). Die sechs anderen geben K = 0,35 bis 8,3.
- Gemeinsame Parität (−−−): K bleibt ⅔, aber das Spektrum ist das Spiegelbild bei der Phase π/3 − δ*: m₁/m₃ = 0,0375 und m₂/m₃ = 0,525
  gegen gemessen 2,876·10⁻⁴ und 0,0595. Die einzige ungerade symmetrische Funktion ist cos 3δ = 4·o₀o₁o₂ (exakt); Π a_k = (−√2 + 2cos 3δ)/8.
- Kernwörter der drei Felder bis Grad 6 (alle Klammerungen, 34 491 Wörter): In (N) tragen nur Wörter mit geradem Grad in jedem Feld einen
  Kern; die Algebra legt **keines** der drei Vorzeichen fest. In (G) und in der Zwischenlage kommt die Klasse (1,1,1) dazu (ab Grad 3);
  die Algebra legt **eines** fest, das Produkt der drei. In (G) ist der Kern von (U₀U₁)U₂ gleich −cos 3δ + i·sin 3δ.
- Folge: Die Massen-Lesart braucht alle drei Vorzeichen (zwei für Koide, das dritte entscheidet zwischen Spektrum und Spiegelbild).
  (N) liefert davon keines, (G) genau das dritte.

**T3, N̂ (exakt in Wolfram C).** c = √2·o_j, b² = −o_i·o_k, Dreieck N₀₁N₁₂N₂₀ = −b²c = (√2/4)·cos 3δ_ν. Eigenwerte 1 + c und
1 − c/2 ± ½√(8b² + c²). Unter P wird N̂ zu 2 − N̂ (also b, c → −b, −c) mit denselben Eigenvektoren, aber l → 2 − l. Die Regel „c zum
betragskleinsten Eigenwert“ gibt für das Bild b² = −0,033, also keine reelle Form. R = Δm²₂₁/Δm²₃₁ wird 0,05332 statt 0,03084
(gemessen 0,03002 ± 0,00046: 51σ).

**T4 (blind), volles Modell.**

| Fall | sin²θ₁₂ | sin²θ₂₃ | sin²θ₁₃ | δ_CP |
|---|---|---|---|---|
| Register | 0,30405 | 0,49449 | 0,02180 | +101,5° |
| nur s → −s (H268) | 0,34434 | 0,50399 | 0,01012 (−22σ) | +72,0° |
| P_ν (2 − N̂ und s → −s) | 0,97116 | 0,53833 | 0,64902 | −72,5° |
| P_e (C − 1 → −(C − 1)) | 0,68167 | 0,98012 | 0,49099 | −75,9° |
| P_ν und P_e | 0,40310 | 0,17823 | 0,17157 | +30,4° |

Kein Bild liegt im Fenster, keines fällt mit einer der 24 Kombinationen aus H268 zusammen. Unter P_e stimmen auch die Massen nicht mehr
(√(m_e/m_τ) 0,194 statt 0,0170).

**T5, Kern von V_c·Y_ab (exakt in Wolfram D).**
- (N): Re-Felder auf den Richtungen der Im-Felder: alles null. Auf der vierten Richtung: alles null. **Auf der Strom-Geraden:** genau die
  drei Paare „Kopie c, Kante gegenüber c“, Kernzahl ∓e^{i(2δ_I + δ_R)} (Vorzeichen = Umlaufsinn der Kante).
- (G): dasselbe schon auf den Richtungen der Im-Felder, weil dort Strom-Gerade und Feld-Richtungen zusammenfallen.
- Die Kernzahl hat für alle drei Kopien Betrag 1 und dieselbe Phase (am Baum 60°, am Registerpunkt 60° − 3φ, Ladung 3 wie in H291).
  Sie trägt **nicht** die Amplituden o_c oder Δo_c. Das Wörterbuch aus H265 erscheint nur als Inzidenz, die Stärke der Kopplung
  (H258, H261) ist keine Kernzahl.

**T6 (blind), „Re-Felder sind die Im-Ströme“.** Die Ströme haben auf ihrer Geraden die Phase 2δ_I (exakt, Wolfram E). Gleichsetzen
gibt δ_ν = 2δ_I, also x_ν = 2φ = 0,0791547 (Gegensinn: −2φ). R = 0,02313 (−15σ) bzw. 0,06930 (+86σ); sin²θ₁₃ = 0,0487 (+47σ) bzw.
0,0058 (−30σ). **Widerlegt.** Am Baum stimmt die Gleichsetzung (30°), der gemessene Versatz der beiden Sektoren ist aber gleich (φ und
x_R ≈ 1,1φ), nicht 1 : 2.

## Lesart
- Die Paritäten sind Automorphismen der Algebra, aber keine Symmetrien der Ablesung. Eine Ablesung, die linear in den Amplituden ist,
  braucht eine Bezugsrichtung mit Vorzeichen; das ist eine Angabe von außen, in (N) drei Vorzeichen, in (G) zwei.
- Damit kehrt sich das Argument aus H298 um: Für die Massen ist (G) die sparsamere Lage (cos 3δ ist dort ein Kernwort, wie in H247 der
  Kern des einen Feldes), für die Mischung verlangen die Daten (N). Das ist dieselbe Weggabel „Parität oder Abschluss“, jetzt mit einem
  Preis auf jeder Seite.
- Nachträglich: In (N) entsteht das Wörterbuch nur, wenn der Re-Sektor auf der Strom-Geraden sitzt. Die Strom-Gerade ist selbst ein
  Tripel in Lage (G). Lesbar als „Im-Sektor in Lage (N), Re-Sektor in Lage (G)“. Das ist eine Lesart, kein Befund; die starke Fassung
  (T6) fällt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** gerade Muster sind in jeder orthonormalen Lage Automorphismen; K = ⅔ ⇔ Σε_k o_k = 0 oder
  Σa_k = 0; P entspricht δ → π/3 − δ; cos 3δ = 4o₀o₁o₂; N̂ in den Amplituden; 2 − N̂; Kern von V_c·Y_ab; Stromphase 2δ_I.
- **Numerisch:** Kernwort-Klassen bis Grad 6; T4; die Zahlen in T2, T3, T6.
- **Gesetzt (unverändert):** alles aus H293/H295/H298; Massen-Lesart H247; N̂ reell (H173); Kopplung H258/H261; SÂ.
  **Neu benannt, nicht hergeleitet:** „Re-Sektor auf der Strom-Geraden“ (nur nötig, wenn man das Wörterbuch als Kernzahl lesen will).
- **Nicht blind:** T1, die Vorzeichenregeln in T2 und T3, Erwartung zu T5. **Blind:** T4, T6, die Zahlen in T2/T3, die Klassenzählung.
- **Nachträglich:** Kernzahl trägt keine Amplituden; Lesart „zwei Sektoren, zwei Lagen“.

## Kontrollen und Abweichungen
- **Fehler in der Vorab-Notiz (P2):** Dort steht „Σa_k² = 3 für jedes Vorzeichenmuster“. Richtig ist Σa_k² = 3 + √2·Σε_k o_k (Wolfram B).
  Die Folgerung „K = ⅔ genau bei einheitlichem Muster“ gilt trotzdem für allgemeines δ: K = ⅔ ⇔ S(√2 + ⅔S) = 0 mit S = Σε_k o_k.
  Kein Kriterium hing daran.
- Registerzeile in T4 reproduziert (0,30405 / 0,49449 / 0,02180 / 101,51°), die Zeile „nur s → −s“ reproduziert H268.
- Python und Wolfram stimmen in allen gemeinsamen Zahlen (R-Werte, Spiegelspektrum, Kernzahlen, Stromphase).
- Wolfram: Meldung `Symbol::undefined2` betrifft nur lokale Namen. Fallstrick „N vor Sort“ in Teil F beachtet.

## Grenzen
- P_ν und P_e sind hier als Vorzeichenwechsel der Amplituden bei festem Bezug umgesetzt (2 − N̂, C − 1 → −(C − 1)). Eine andere Umsetzung
  der Parität am Modell ist denkbar; die passive Fassung ändert per Definition nichts.
- T5 prüft drei Platzierungen, nicht alle. Die Stärke der Kopplung bleibt gesetzt (H261).
- Qiskit und HDL-Vergleich nicht einschlägig. QAM-Lese-Server in dieser Sitzung nicht verfügbar; keine MMA-Belege abgerufen.

## Bilanz der Setzungen H293, H295, H298, H299 (zwei Runden in Folge „trägt teilweise“)
| Runde | Gesetzt | Hergeleitet | Wohin die Wahl wanderte |
|---|---|---|---|
| H293 | Ströme = Kommutatoren; orthonormal; Lage | σ aus Lage, Händigkeit fällt heraus | von Händigkeit zu Lage |
| H295 | dazu ℂ-lineares Wörterbuch | ε fällt heraus, π ohne Einfluss | es bleibt die Lage |
| H298 | Lage **oder** Einzel-Paritäten | „orthonormal“ folgt; Lage ⇔ ungerade Paritäten ⇔ kein ungerades Kernwort | von „Lage“ zu „Vorzeichen ist Konvention“ |
| H299 | Lage; Bezugsvorzeichen der Ablesungen | gerade Muster sind immer frei; Ablesungen sind paritäts-ungerade; (N) legt 0, (G) 1 Vorzeichen fest | zurück zur Lage; die Paritäts-Forderung entfällt als Grund |

- **Ist das Ziel selbst gesetzt?** s = +1 ist eine Datenforderung (H268), nicht gesetzt, nicht hergeleitet.
- **Entsteht die Frage nur in der gewählten Zerlegung?** Ja, deutlicher als nach H298: Die Lage gibt es nur, weil H293 jeder Generation
  eine eigene Richtung gibt. Die Massen-Lesart benutzt ein Feld auf einer Richtung und braucht dessen Vorzeichen. Beide Bilder zugleich
  kosten in (N) drei Vorzeichen von außen.
- **Stillschweigende Weggabel:** drei Richtungen (H293) oder eine Richtung mit drei Phasen (H247) für die Generationen. Bisher wurden
  beide nebeneinander benutzt.
- H298 hat die Wahl umbenannt, H299 hat die Umbenennung geprüft und zurückgenommen. Der Strang „Grund für die Lage“ hat damit keinen
  Kandidaten mehr im Bestand.

## Folge
Register unverändert; SÂ bleibt Setzung; OP4 bleibt offen. Fassung 1 der Weggabel aus H298 („Vorzeichen jeder Generation ist Konvention“
als Postulat an der Stelle von SÂ) wird **nicht** empfohlen.

## Weggabel für den Autor
1. **Strang anhalten** (Empfehlung): SÂ bleibt als Setzung im Register; H298/H299 gehen bei Gelegenheit als Nachtrag in eine Companion-Runde.
2. **Die zwei Bilder zusammenführen:** prüfen, ob die Kommutator-Ströme aus H293 auch mit einem Feld auf einer Richtung (H247) zu haben
   sind oder ob die drei Richtungen nötig sind. Das ist die Zerlegungsfrage aus der Bilanz.
3. **Lesart „Im in (N), Re in (G)“ testen:** ob die Prüfgleichung (H269) für den Re-Sektor auf der Strom-Geraden etwas Prüfbares gibt.
   Risiko: wieder eine Umbenennung.

## Nummern
Vergeben: H299, k516 (k516, k516b). Nächste frei: H300, k517, Companion-Runde r84; vor Vergabe gegen `main` und offene Zweige prüfen.
