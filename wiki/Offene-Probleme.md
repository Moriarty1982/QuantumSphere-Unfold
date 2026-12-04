# Offene Probleme und wo die Arbeit festsitzt

**Stand: 7. November 2026, nach v4.10.0-r09.** Diese Seite beschreibt, was offen ist, warum, und was der nächste sinnvolle Schritt wäre. [Inhaltsübersicht](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Inhalt) · [Forschungslinie](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungslinie) · [GitHub Issues](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues)

## Der gemeinsame Kern: Es fehlt eine Dynamik

**Seed-Liste als Maßstab (Entscheidung des Autors vom 02.12.2026, nach H347).** Was das Modell zusammen als gesetzt braucht, steht in einer
Liste: 7 Zahlen (β_sym, K, φ, λ, a₀, Skala der geladenen Leptonen, Skala der Neutrinos), 2 Bits (Ebene, Zweig; das Bit Ordnung ist seit H357 hergeleitet) und 9 strukturelle
Setzungen (Tausch J, Zählregel, Bäume mit gemeinsamem Versatz, Lage ⇔ SÂ, [Hand von Feldgleichung und Ladung entfallen seit H406; absolute Hand ist Konvention, H405], Fluss von G = Zeit mit positiver Frequenz (seit H404 eine Setzung statt zwei), ℂ-lineares
Wörterbuch, S1 aus H125, Stromerhaltung beim Spalten des HC (seit H359 statt „Gewichte des HC“), N̂ reell). Jeder Test wird daran gemessen, ob er die Zahl der Einträge senkt; ein Eintrag fällt nur weg,
wenn er aus den übrigen hergeleitet ist, Umbenennen zählt nicht. Quarks sind noch nicht enthalten. [Seed-Liste](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/Seed_Liste.md)

**Runde v5-r15 vom 04.12.2026 (OP1, Seed-Liste).** Die Tests H414 und H415 stehen als Runde v5-r15 im Companion (Register v5.9.0 unverändert, keine Veröffentlichung). H414 widerlegt: Keine antilineare Symmetrie des Bestands wirkt auf dem neutralen Träger unter S6 als CP-Bedingung G = ±1; die Cayley–Dickson-Involution aus H8 ist Symmetrie der Feldgleichung, aber nur bezüglich L(e₇) antilinear, die Trägergruppe hat nur Spiegelungen mit det −1, und eine andere verträgliche Abbildung (R#23) gibt G′ = 1 in der ℤ₃-Basis (sin δ_CP = 0); nachträglich ist S11 („N̂ reell“) gleichwertig zur Wahl des Trägers s (k262), der Strang S11 ist angehalten (Entscheidung des Autors vom 04.12.2026). H415 widerlegt: Die stromerhaltende Kette S10 ab dem reellen Feld ist das Gemisch aus H345, ihre Summe ist 4/(1 − m²) − 3, sie schließt also nur bei m = 0, während der Bestand für M nur m ≠ 0 benutzt; der Schluss mit den Erhaltungssätzen gibt faire Gewichte, S10 nicht; nur eine Regel, die nicht im Bestand steht („Zählung vor dem Zweig, Messung im Zweig“), würde S2 und S10 versöhnen. Bilanz der Seed-Tests H407–H415: seit H406 nur Umbenennungen oder Spannungen. Berichtigungen zur Vorab-Notiz H414 (welche Symmetrien unter S6 antilinear sind; Sektor-c ist nicht die Flussrate c). Seed-Liste unverändert (7 Zahlen, 2 Bits, 9 Setzungen). Kein OP geschlossen.

**H416 vom 04.12.2026 (OP1, Seed-Liste).** Urteil widerlegt. Frage: Will sich das System selbst stabilisieren, und legt ein Stabilitätsprinzip mehrere Seed-Einträge zugleich fest? Teil A (exakt, nicht blind): G hat auf 𝕊 die Eigenwerte ±3i/2 (Kern) und ±i/2 (siebenmal, Richtungen); D_θ + cG ist reell antisymmetrisch, der Fluss erhält jede Norm, die Linearisierung am Seed-Zustand hat nur Multiplikatoren vom Betrag 1. Der Seed ist neutral stabil, aber kein Attraktor; eine Dämpfung ist nicht im Bestand. Teil B (blind): Drei Dämpfungen mit vom Bestand festgelegtem Vorzeichen (F1 Abschluss-Defekt, F2 Energie aus S6, F3 Strom-Defekt aus S10) wählen auf Z2 (45° gegen 0°), S4 (N gegen G), S11-Zweig und B2 (Vorzeichen von δ_CP) in keiner Zelle die Daten. Nur F1 wählt bei S4 (Defekt 24 gegen 0), aber (G), also gegen die Daten (nicht blind, H298). F2 ist flach (3/2 auf dem Kern, 1/2 auf den Richtungen), F3 ist identisch null (Martingal). Grund (nachträglich): Die Alternativen bei Z2, S11-Zweig und B2 sind Bilder unter C bzw. J_B; ein invariantes Funktional trennt sie nicht, ein Symmetriebruch wäre selbst die Setzung. Python (k644) und Wolfram (k644b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Weggabel beim Autor: (a) Strang anhalten, H416 in Runde v5-r16 (empfohlen), (b) Bits als Wahl eines Symmetriebruchs führen und prüfen, ob ein Bruch alle vier festlegt, (c) Abschluss gegen Parität (H298) wieder aufnehmen. Kein OP geschlossen. [Ergebnis H416](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/selbststabilisierung_h416/Ergebnis_H416.md)

**H415 vom 04.12.2026 (OP1, Seed-Liste).** Frage: Sind S10 (Stromerhaltung beim Spalten) und S2 (Zählregel) verträglich, und folgt eine aus der anderen? Die stromerhaltende Kette schließt nur bei Stärke m = 0 (Summe − 1 = 4m²/(1 − m²)); der Bestand benutzt für M aber β_sym oder m_M = 0,8440405. Bei β_sym ist die Summe 2,729 und der Abstand zur Casimir-Verteilung 0,378 (faire Kette 0,0492). Keine Regel folgt aus der anderen: Die Erhaltungssätze mit dem Schluss wählen faire Gewichte (s = 0), S10 wählt s = 1; der Faktor 2 je Spin kommt aus den zwei Schritten der Feldgleichung. Verträglich wären sie nur unter der Regel „Zählung vor dem Zweig, Messung im Zweig“ (Gewichte aus ⟨z⟩ = 0); sie steht nicht im Bestand und wird nicht übernommen. Python (k643), Wolfram (k643b) und Qiskit (k643c) stimmen überein. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** S2 und S10 bleiben, die Spannung ist gerechnet. Kein OP geschlossen. [Ergebnis H415](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/s10_s2_kette_h415/Ergebnis_H415.md)

**H414 vom 04.12.2026 (OP1, Seed-Liste).** S11 („N̂ reell“) folgt nicht aus einer antilinearen Symmetrie des Bestands mit G = ±1. Unter S6 wirken die ungeraden Elemente der Trägergruppe als z ↦ A z̄ mit Spiegelungen A (det −1); die Cayley–Dickson-Involution aus H8 ist nur bezüglich L(e₇) antilinear. Nachträglich: S11 ist gleichwertig mit dem Träger s aus k262. Urteil widerlegt, **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen**. Weggabel beim Autor: Strang S11 anhalten und S10 gegen S2 (empfohlen), Träger s aus der Ladung, oder Runde v5-r15 später. Kein OP geschlossen (k642, Gegenprobe k642b). [Ergebnis H414](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/s11_cp_g1_h414/Ergebnis_H414.md)

**H413 vom 04.12.2026 (OP1, Seed-Liste).** S11 („N̂ reell“) folgt nicht aus S3 am Rand b = 0. Der Zweig des gemeinsamen Versatzes ist nur unter gleicher Orientierung beider Sektoren gewählt (σ_Re = σ_Im, H378; Umbenennung); die reelle Form ist ein Punkt einer 3- bis 4-dimensionalen Familie und ändert θ₁₃, θ₂₃ und δ_CP (entspricht der CP-Bedingung G = 1). Nachträglich: Re-Baum π/6 und Rand b = 0 teilen den Faktor cos(δ + π/3). Urteil widerlegt, **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen** (S11 mit zwei Rollen gefasst). Weggabel beim Autor: Runde v5-r14 bauen (empfohlen), S11 als CP-Bedingung G = 1 angreifen, oder S10 gegen S2. Kein OP geschlossen (k641, Gegenprobe k641b). [Ergebnis H413](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/s3_s11_rand_h413/Ergebnis_H413.md)

**Runde v5-r14 vom 04.12.2026 (OP1, OP5, Seed-Liste).** Die Tests H412 und H413 stehen als Runde v5-r14 im Companion (Register v5.9.0 unverändert, keine Veröffentlichung). H412 widerlegt: v > c heißt m² < 0, nicht m < 0 (E = μ/√(v² − 1); negative Energie misst nur ein Beobachter mit u > c²/v). Das masselose Graviton bleibt unter allen sieben Frame-Abbildungen lichtschnell; Bestandsgeschwindigkeiten von 1,30 bis 3,31 c sind durch GW170817 um 14 bis 15 Größenordnungen ausgeschlossen (μ ≲ 10⁻²⁰ eV); ein tachyonisches Gravitongas hat w ≥ ⅓ (harte Strahlung, keine dunkle Energie); keine rahmenunabhängige negative Masse; der Strang ruht (Entscheidung des Autors vom 04.12.2026). H413 widerlegt: S11 („N̂ reell“) hat zwei Rollen, den Zweig (gleichwertig zu σ_Re = σ_Im) und die reelle Form (gleichwertig zur CP-Bedingung G = 1; sie wirkt auf θ₁₃, θ₂₃, δ_CP), und folgt nicht aus S3; nachträglich teilen der Re-Baum π/6 und der Rand b = 0 den Faktor cos(δ + π/3), unabhängig von K. Berichtigungen zur Vorab-Notiz H413; Präzisierung zu H245: φ > 0 gilt in der Lesart „Drehung des Feldwinkels“, im Brannen-Winkel ist es darstellungsabhängig. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein OP geschlossen.  [Runde v5-r14](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r14_graviton_baum_rand/README.md)

**Runde v5-r13 vom 03.12.2026 (OP1, OP5).** Die Tests H407 bis H411 (mit der Erkundung H408) stehen als Runde v5-r13 im Companion (Register v5.9.0 unverändert, keine Veröffentlichung). H407 widerlegt: Die Brücke Q − ½ ∝ i·G besteht nur auf 𝕆; auf 𝕊 hat G auf den Sektoren q = ⅓, ⅔ beide Vorzeichen, das ℂ-lineare Wörterbuch (S8) bleibt gesetzt. H408 (Erkundung, Satz): Keine Ladung auf 𝕊 ist zugleich einer Oktonion-Kopie treu und vertauscht mit der Uhr G. H409 trägt teilweise: Die Ladungsachse e₈ folgt aus [Q, G] = 0 unter S6 (16 Ladungen, auf dem neutralen Block Q^{L/R}_{±e₈}). H410 trägt teilweise: Der Typ L folgt aus S6 (berichtigt „offen, unbenutzt“ aus H406); übrig bleibt ein Bit, ob das geladene Lepton im Kern (|G| = 3/2) liegt. H411 widerlegt: Weder Massenwand noch Koide-Lage noch Ruhe-Rate wählen dieses Bit; die Massenordnung gilt nur unter den Leptonen (berichtigt eine Bemerkung in H410). Berichtigung zu H406: Q(e₇) = ½ + (i/3)·G₈. CT-003 ist von „Achse e₈ statt e₇“ auf das eine Bit „geladenes Lepton im Kern“ verkleinert, gestützt nur durch die Lesart H247; Bilanz H409–H411: Die offene Wahl wanderte von der Achse über das Vorzeichen gegen die Uhr zu einer Teilchenart, das Ziel ist nicht gemessen. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein OP geschlossen.  [Runde v5-r13](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r13_ladungsachse_uhr/README.md)

**Runde v5-r12 vom 03.12.2026 (OP1, OP5).** Die Erkundung „Nächstes Ziel auf der Seed-Liste“ und die Tests H404 bis H406 stehen als Runde v5-r12 im Companion (Runde ohne eigene Rechnung, Register v5.9.0 unverändert, keine Veröffentlichung). Die Seed-Liste sinkt von 11 auf 9 strukturelle Setzungen (7 Zahlen, 2 Bits, 9 Setzungen; 20 → 18 Einträge). H404 trägt: S7 (positive Frequenz) folgt aus S6; die Positive-Frequenz-Einheit von c·G ist eindeutig, I = sign(c)·R(e₈) (Kommutant der Dimension 100); Berichtigung zur Vorab-Notiz: Vorzeichenkonvention des Bestands G = −I·H. H405 trägt teilweise: die absolute Hand ist Konvention, die Spiegelung K bildet Hand, Uhr, Ladung, Anomalie-Auswahl, Wörterbuch, Lage und δ_CP gemeinsam ab; die relative Hand D_θ/Q(e₈) blieb (Q(e₈) − ½ = (i/3)G nur bei gleicher Hand). H406 trägt: 1 : 2 in Q und G folgt aus der Aufspaltung 3 : 1; nachträglich gilt auf 𝕆 Q(e₇) = ½ + (i/3)·G₈ (Vorzeichen berichtigt in H407); kein Ergebnis hängt an der relativen Hand, S5 entfällt. Grenzen: Die Urteile H404 und H406 hängen an vorab festgelegten Abgrenzungen („Spektralbedingung = Axiom der Quantenmechanik“, „unbenutzte relative Hand ist kein Eintrag“); anders gezogen ergäbe sich „trägt teilweise“ und die Zahlen 11 bzw. 10. Der Typ L/R der Ladung Q_* auf 𝕊 bleibt offen, ist aber unbenutzt. Kein OP geschlossen. [Runde v5-r12](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r12_seed_liste_elf_auf_neun/README.md)

**Runde v5-r11 vom 03.12.2026 (OP1, OP4, OP5).** Festgehalten: Strang W (H393–H403) angehalten; widerlegt H393, H398, H399, H402, trägt teilweise H394–H397, H400, H401, H403, keiner trägt. W = Austauschteil des Summenfelds von vier gleich gekoppelten Moden (N = 4 und D4 aus dem Bestand, S₄ nicht); W = 2g·L(e₈)G als Spektrum des Erzeugers G mit L statt R (Lesart A, H267; Spannung zu S6/S7); die Lesarten mit Sonden und als Spektrum von G sind unverträglich; außerhalb der W-Kette hängt kein Ergebnis an W. Kein OP geschlossen. [Runde v5-r11](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r11_w_strang_angehalten/README.md)

**Runde v5-r10 vom 03.12.2026 (OP1, OP4, OP5).** Festgehalten: Spinbilanz des W-Vermittlers (ε = g, χ = √2 g, Kopplungsvektor gesetzt; H382–H385); Z2 als ein offenes Bit (Vorzeichen β ⇔ Kompensator-Kanal ⇔ keine stetige Symmetrie der Kernphase; H386–H392), Wert ⅔ seit H386 nicht angepasst; Berichtigung zu H390 (kπ/3 nur auf dem Kern, auf 𝕊 kπ, H391). Strang Z2 angehalten, kein OP geschlossen. [Runde v5-r10](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r10_w_vermittler_kompensator_z2/README.md)

**H405 vom 03.12.2026 (OP1, OP5).** Die Hand der Feldgleichung (S5) ist als absolute Hand Konvention: Die Spiegelung K bildet Hand und Uhr gemeinsam ab, und Ladung, Anomalie-Auswahl, Wörterbuch, Lage und δ_CP spiegeln mit (48 Fälle je Lage, Python + Wolfram); G als Erzeuger von D_θ ist hergeleitet (Kommutant Dimension 1). Es bleibt eine relative Hand: Q(e₈) − ½ = (i/3)·G (H334) gilt nur, wenn D_θ und Q dieselbe Hand haben, gemischt ist der Rest 1,41; die Gewichte L : R = 1 : 2 stehen in Q und in G unabhängig voneinander. Urteil trägt teilweise, Seed-Liste gleich (7 Zahlen, 2 Bits, 10 Setzungen), S5 neu gefasst. Weggabel beim Autor: H406, gemeinsamer Ursprung der Gewichte 1 : 2 (empfohlen; sonst fiele S5, Zahl 9), oder Runde v5-r12. Kein OP geschlossen. [Ergebnis H405](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hand_konvention_h405/Ergebnis_H405.md)

**H406 vom 03.12.2026 (OP1, OP5).** Die Gewichte L : R = 1 : 2 in der Ladung Q und im Erzeuger G haben einen gemeinsamen Ursprung: Beide folgen aus der Aufspaltung 3 : 1 zwischen span{1, e} und e^⊥ mit dem Gewicht ½ (Form ½·L(e)(1 + 2J_e), exakt für e₇ auf 𝕆 und e₈ auf 𝕊); nachträglich gilt auf 𝕆 Q(e₇) = ½ + (i/3)·G₈ (Vorzeichen berichtigt in H407) (Rest 0, Python und Wolfram). Keine Bestandskonstruktion verbindet die Hände, aber kein Ergebnis hängt an der relativen Hand zur Ladung (Q(e₈) wird außerhalb von H334/H405 nirgends benutzt). Urteil trägt, **S5 entfällt, Seed-Liste 7 Zahlen, 2 Bits, 9 Setzungen** (vorher 10). Grenze: Abgrenzung „eine relative Hand, die kein Ergebnis benutzt, ist kein Eintrag“ (sonst trägt teilweise, Zahl 10); Typ L oder R der Ladung auf 𝕊 bleibt offen, ist aber unbenutzt. Weggabel beim Autor: Runde v5-r12 bauen (empfohlen), Brücke e₇ → e₈ im Turm (S8), oder nächster Seed-Eintrag. Kein OP geschlossen. [Ergebnis H406](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ursprung_eins_zwei_h406/Ergebnis_H406.md)

**H407 vom 03.12.2026 (OP1, OP5).** Die Brücke von der Ladung zum Zeit-Erzeuger trägt das ℂ-lineare Wörterbuch (S8) nicht. Auf 𝕆 ist der Verflechter der Verdopplungsstufe ab Dimension 8 eindeutig, und Q(e₇) = ½ + (i/3)·G₈ bindet das äußere i an G₈ (exakt). Auf 𝕊 vertauschen nur Q^L_{e₈} und Q^R_{e₈} mit G, und auf den Sektoren q = ⅓, ⅔, auf denen die Generationsfelder und Kantenströme liegen, hat G beide Vorzeichen; die Turm-Hebung, die die Ladung trägt, vertauscht nicht mit G (‖[Q^L_{e₇}, G]‖ = 1). Das i der Brannen-Phase und das Flavor-i sind im Bestand derselbe Operator I = ±2G, das Wörterbuch bleibt gesetzt. Urteil widerlegt, **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen**. Berichtigung zu H406: Das Vorzeichen in Q(e₇) = ½ + (i/3)·G₈ ist „+“ (H406 schrieb „−“; Urteil unberührt, Wiki berichtigt, Runde v5-r12 bleibt, Berichtigung in v5-r13). Weggabel beim Autor: Strang anhalten (empfohlen), nächster Seed-Eintrag, oder die Spannung e₈ gegen e₇ (r65.3). Kein OP geschlossen. [Ergebnis H407](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/bruecke_ladung_zeit_h407/Ergebnis_H407.md)

**H408 vom 03.12.2026 (OP1, OP5), Erkundung, nicht blind.** Eine Ladung auf 𝕊 kann nicht zugleich einer Oktonion-Kopie treu sein und mit der Uhr G (oder KGK) vertauschen: G² trennt die Einheit 1 (−9/4) von den Richtungen (−1/4), Q₈^(k) mischt 1 und die Achse u_k (Mischung 1/2). Nur die Achse e₈ ist mit der Uhr verträglich; Vertauschen mit I = R(e₈) bleibt mit Kopientreue verträglich. Prüfrechnung in Python und Wolfram: Rest 2/√13 für G und KGK in allen Fällen, Kontrollen (I, Achse e₈) Rest 0, kein Widerspruch zum Satz. Die Spannung e₈ gegen e₇ aus r65.3(c) ist damit strukturell, nicht ein Mangel der Familie Q^{L/R}_u; unter S6 und Ladungserhaltung ist die Achse e₈ erzwungen. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen**; CT-003 ist kein Seed-Eintrag. Weggabel beim Autor: CT-003 prüfen (empfohlen), Strang anhalten und H407, H408 mit der Berichtigung zu H406 als Runde v5-r13 einbauen, oder nächster Seed-Eintrag. Kein OP geschlossen. [Erkundung H408](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ladung_kopie_uhr_h408/Erkundung_H408.md)

**H409 vom 03.12.2026 (OP1, OP5).** Die Ladungsachse e₈ (CT-003) folgt aus der Erhaltung der Ladung unter dem Fluss von G (S6): [Q, G] = 0 liefert [Q, ψ] = 0 (exp((2π/3)G) = −ψ), und die Rückwärtssuche über den Kommutant von {G, su(3)_c} (Dimension 8) ergibt eine endliche Lösungsmenge von 16 Ladungen; auf dem neutralen Block ist jede gleich Q^L_{±e₈} oder Q^R_{±e₈}, kopientreue Achsen (e₇, e₁₅) kommen nicht vor (mit H408: Q|_𝕆 = Q₈ ausgeschlossen). N3 (3 → ⅔) ist Eingabe, nicht Teil von CT-003; der Typ L/R ist Konvention (H405, H406). Offen bleibt das Vorzeichen der Achse relativ zur Uhr (ν im ψ-Sektor ω oder ω̄ auf N = ker Q), das r13.3 benutzt; ob die Konjugation des äußeren i bei fester Uhr (H404) frei ist, ist nicht gerechnet. Urteil trägt teilweise, CT-003 auf dieses Bit verkleinert, Guards ZWEI-GENERATIONEN und EPSILON-C unberührt. Abgrenzung: „Ladungserhaltung ist Grundsatz“. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen**; CT-003 ist kein Seed-Eintrag. Weggabel beim Autor: Vorzeichenbit unter S6 prüfen (empfohlen), Strang anhalten und H407–H409 mit der Berichtigung zu H406 als Runde v5-r13 einbauen, oder nächster Seed-Eintrag. Kein OP geschlossen. [Ergebnis H409](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ladungserhaltung_ct003_h409/Ergebnis_H409.md)

**H410 vom 03.12.2026 (OP1, OP5).** Unter S6 ist der Typ der Ladung festgelegt: Auf dem Ein-Teilchen-Raum E₊ (8 komplexe Dimensionen) trägt nur Q^L_{±e₈} den Inhalt einer Generation (ν, e⁺, 3 × u, 3 × d̄), Q^R lässt ν oder e⁺ fehlen; das berichtigt H406 und H409 (Typ „offen“ bzw. „Konvention“ galt nur auf ℂ⊗𝕊 mit abstraktem i). Das Vorzeichenbit der Achse bleibt, wird aber zu einer physikalischen Aussage: Liegt das geladene Lepton e⁺ im Kern span{1, e₈} (|G| = 3/2) und ν auf den Richtungen (|G| = ½), oder umgekehrt? Das gemeinsame Umdrehen von sign(c) und Achse ist Konvention; im Bestand entscheidet die Frage nur die ungeprüfte Lesart in H247. CT-003 neu gefasst als „geladenes Lepton im Kern“, gesetzt, kein Seed-Eintrag. Urteil trägt teilweise. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Weggabel beim Autor: anhalten und Runde v5-r13 mit Bilanz H409/H410 bauen (empfohlen), „e⁺ im Kern“ aus der Massenwand prüfen, oder nächster Seed-Eintrag. Kein OP geschlossen. [Ergebnis H410](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vorzeichenbit_s6_h410/Ergebnis_H410.md)

**H411 vom 03.12.2026 (OP1, OP5).** Das Restbit von CT-003 („geladenes Lepton im Kern“, |G| = 3/2) folgt weder aus der Massenwand von G (Jackiw–Rebbi-Ladungen: Wandpaar in beiden Wahlen Σq = 4, keine Bestandsbedingung an die Wandladung) noch aus der Ruhe-Rate als Masse (unter Leptonen richtig, mit Quarks in beiden Wahlen falsch; |G| ist im Bestand eine Rate) noch aus der Koide-/Sektorablesung (Re/Im bezüglich I trennt keine Ladung auf E₊). Urteil widerlegt; CT-003 bleibt unverändert gesetzt („geladenes Lepton im Kern“, gestützt nur durch die Lesart in H247). Berichtigung zu H410: Die Nachbemerkung zur Massenordnung gilt nur unter den Leptonen. Bilanz H409–H411: Die offene Wahl wanderte von der Achse über das Vorzeichen zu einem physikalischen Bit; Empfehlung, den Strang anzuhalten. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Weggabel beim Autor: Runde v5-r13 bauen (empfohlen) oder nächster Seed-Eintrag. Kein OP geschlossen. [Ergebnis H411](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lepton_im_kern_h411/Ergebnis_H411.md)

**H404 vom 03.12.2026 (OP1, OP5).** S6 („Fluss von G = Zeit“) und S7 („positive Frequenz“) sind eine einzige Wahl. Unter S6 ist die Einheit, die positive Frequenz festlegt, eindeutig: G hat keinen Nullraum, der Kommutant von G hat Dimension 100, und jedes orthogonale J mit J² = −1 im Kommutanten hat Energie K·|G| mit einer Involution K; positiv ist sie genau für K = 1, also I = sign(c)·R(e₈) (exakt in Python und Wolfram, 2000 Stichproben). Auf der Lösungsfamilie des Flusses fallen positive ∂_t-Frequenz und I = +i zusammen; jeder Gebrauch von S7 im Bestand hängt an sign(c) bzw. am Zweig (Katalog: 19 Stellen der Kette, 7 mit anderer Bedeutung). Berichtigung zur Vorab-Notiz: Vorzeichenkonvention des Bestands (G = −I·H, e^{−iΩt}). Die Spannung aus H401 steht jetzt gegen S6, nicht gegen einen eigenen Eintrag. Urteil trägt, unter der Abgrenzung „Spektralbedingung = Axiom der Quantenmechanik“; sonst wäre S7 nur umbenannt (Zahl 11). Seed-Liste gesunken: 7 Zahlen, 2 Bits, 10 Setzungen (S7 entfällt). Weggabel beim Autor: Senkung festschreiben (empfohlen) oder die Spektralbedingung als Eintrag zählen. Kein OP geschlossen. [Ergebnis H404](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/s6_s7_eine_wahl_h404/Ergebnis_H404.md)

**H403 vom 03.12.2026 (OP1, OP5).** Außerhalb der W-Kette braucht nichts die Sondengrößen (Arbeitspunkt (3g, −g), z = 3g, χ = √2 g, Gewichte ¼, ¼, ½), auch W selbst nicht: 17 Dateien geben die Kette nur wieder, das Register führt W nicht, die übrigen 3:1 des Bestands sind das 3:1 von G. Innerhalb der Kette liefert W als Spektrum von L(e₈)·G ohne Sonden (Lesart II, H400) nur den Quotienten (−3 mit L, +3 mit R, Betrag 3); Arbeitspunkt, χ, Schur-Bedingung, Gewichte ¼, ¼, ½ und die 45°-Richtung fehlen, der Mischblock Kern–Richtungen ist null. Das Ziel (3g, −g) ist selbst gesetzt (H379/H380); die L/R-Spannung zu S7 aus H401 bleibt. Urteil trägt teilweise. Strang W (H393–H403): kein Test trägt; teilweise H394–H397, H400, H401, H403; widerlegt H393, H398, H399, H402. Empfehlung: Strang W anhalten und als Runde v5-r11 einbauen. Seed-Liste gleich, kein OP geschlossen. [Ergebnis H403](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/w_ohne_sonden_h403/Ergebnis_H403.md)

**H402 vom 03.12.2026 (OP1, OP5).** Die Vier-Moden-Lesart mit Sonden (I, H394–H396) und die G-Lesart (II, H400, M = L(e₈)·G) sind unverträglich: In (II) ist der ganze Kern span{e₀, e₈} 3/2-Eigenraum, in (I) liegt (e₀ − e₈)/√2 im −1-Raum; der W-Typ (3, −1, −1, −1)/2 braucht genau eine Kernrichtung, e₀ und e₈ zugleich geben (3, 3, −1, −1)/2. Der Bestand verneint Sonden = Generationen; alle 45 geprüften G-verträglichen Operatoren sind blockdiagonal Kern ⊕ Richtungen und koppeln Kern und Sonden nicht; Brücken über J_B brauchen zwei gesetzte Zusatzwerte und brechen die G-Invarianz. Zwischen (I) und (II) ist eine Wahl nötig, die Gewinne aus H395 und H400 gehören zu verschiedenen Lesarten. Urteil widerlegt. Strang W (H393–H402): kein Test trägt; teilweise H394–H397, H400, H401; widerlegt H393, H398, H399, H402. Seed-Liste gleich, kein OP geschlossen. [Ergebnis H402](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_zuordnung_w_h402/Ergebnis_H402.md)

**H401 vom 03.12.2026 (OP1, OP5).** Das ℂ-lineare Wörterbuch (S8) erzwingt nicht L statt R: L/L und R/R sind beide ℂ-linear und geben dasselbe σ, antilinear sind nur die gemischten Paare. Für L spricht die Hand der Feldgleichung (H267, D_θ ist mit L gebaut; S5), für R die Uhr von G (H345): R(e₈)·G = ½(3, 1, 1, 1) hat nur positive Frequenzen (S6, S7), die W-Ablesung L(e₈)·G = ½(3, −1, −1, −1) läuft auf den drei Generationsrichtungen gegen diese Uhr. L/R ist die Lesart A/B aus H267, nicht Z2 (auf dem Kern L = R) und nicht SÂ; keine Zeitumkehr des Bestands tauscht L·G und R·G. Die ℂ ⊕ ℂ⁷-Sprache aus H290 ist rechtshändig. Gesetzt: „G mit seiner Hand statt seiner Uhr ablesen“. Urteil trägt teilweise, mit Gegenbefund. Strang W (H393–H401): kein Test trägt; teilweise H394–H397, H400, H401; widerlegt H393, H398, H399. Seed-Liste gleich, kein OP geschlossen. [Ergebnis H401](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/l_statt_r_h401/Ergebnis_H401.md)

**H400 vom 03.12.2026 (OP1, OP5).** Im Bestand gibt es keine Regel, die auf einer Vier-Moden-Kopplungsmatrix (λJ₄, Lepton-Gram) den Eigenanteil abzieht; b → −a gilt nur für N = 2. Dafür gibt der Erzeuger G, gelesen mit der Hand der Feldgleichung (H267), die hermitesche Ablesung H = L(e₈)·G auf Kern ⊕ drei Generationsebenen mit Spektrum ½(3, −1, −1, −1): spurfrei, exakt G-invariant, W-Spektrum = 2g·L(e₈)G; der Abzug des Eigenanteils ist Spurfreiheit eines Erzeugers, der W-Quotient 3 : −1 ist das 3 : 1 von G. Gesetzt bleiben L statt R (R gibt ½(3, 1, 1, 1)), die Modenbasis (der 3-Eigenvektor ist der reine Kern, S₄-Gleichheit nur in gewählter Basis) und die Zuordnung (Kern = eine Mode plus drei Generationen, nicht das Paar (e₀, e₈) aus H395). Urteil trägt teilweise. Bilanz Strang W (H393–H400): kein „trägt“, „trägt teilweise“ bei H394–H397 und H400, widerlegt bei H393, H398 und H399; Seed-Liste gleich, kein OP geschlossen. [Ergebnis H400](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/eigenanteil_spurfrei_h400/Ergebnis_H400.md)

**H399 vom 03.12.2026 (OP1, OP5).** Die Gram-Gruppe der 9 HS(5)-Kopien ist S₃ ≀ ℤ₂ (Ordnung 72) und enthält S₄ nicht; der Stabilisator induziert auf jeder Lepton-Auswahl genau die D4 (Ordnung 8), die 9 Auswahlen bilden eine Bahn. Von 27647 Turmoperatoren permutiert keiner die Kopienräume außer der Identität, keine der 126 Viererauswahlen ist gleich gekoppelt, das Bahnmittel gibt die D4-Gram unverändert zurück. Nachträglich: G = ½ J₄ + ½ V; selbst V = 1 gäbe die Diagonale +½ statt b = −a, D4 → S₄ und Eigenanteil sind getrennte Lücken. Urteil widerlegt. Bilanz Strang W seit H393 (sechs Rechnungen) ohne „trägt“; gesetzt: D4 → S₄, Abzug des Eigenanteils, Z2, Ψ_⊥ = Kern. Seed-Liste gleich, kein OP geschlossen. [Ergebnis H399](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/d4_s4_kopien_h399/Ergebnis_H399.md)

**H398 vom 03.12.2026 (OP1, OP5).** Das H147-Dublett (c ⊗ e₀, c ⊗ e₇) lebt im Trägerraum V = ⊕ₖ 𝕆 der vier Kopien und liegt im Kern der Kopieneinbettung Φ: V → HS(5) (Φd₀ = Φd₇ = 0, exakt); es ist die lineare Abhängigkeit der Kopien, kein Objekt in HS(5). Der Kern span{e₀, e₈} ist Teilraum von 𝕊 ⊂ HS(5), e₈ in keiner Kopie; keine Turmabbildung (Einschluss, Verdopplung, 3673 Operatoren) verbindet beide, nur T1 steigt über Φ auf C₃₂ ab, L_e₇ nicht. Die Übereinstimmung aus H397 ist rein strukturell (D4). Urteil widerlegt. Bilanz Strang W seit H393 ohne „trägt“; gesetzt: D4 → S₄, Abzug des Eigenanteils, Z2, Ψ_⊥ = Kern. Kein OP geschlossen. [Ergebnis H398](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/dublett_kern_einbettung_h398/Ergebnis_H398.md)

**H397 vom 03.12.2026 (OP1, OP5).** Vier Kopien der 9 H142-Auswahlen mit Kern ∋ 0, 1 teilen sich durch c = (−1, −1, 1, 1) in 2 + 2; Gram-Symmetrie D4 (nicht S₄), Lepton-Gram ½J₄ + ½·1 + Rest, Spektrum {5/2, ¾, ¾, 0}. Der Führungsvektor (1, 1, 1, 1)/2 gibt nach Zusammenlegen eines Paares exakt (¼, ¼, ½). Das H147-Dublett (c ⊗ e₀, c ⊗ e₇) trägt exakt die Kernstruktur (T1 = C, L_e₇ = L8, L_e₇·T1 = σ_x = J_B, D4); θ = π/4 = σ_x-Fixpunkt = Koide-45° = Kern-45°. Gesetzt bleiben D4 → S₄, Abzug des Eigenanteils (b = +½ statt −a), Zuordnung Paar ↔ Rolle und Einbettung HS(5) ↔ 𝕊. Bilanz: vierte Runde in Folge teilweise (H394–H397); die offene Wahl wanderte von „N = 4 mit Zuordnung“ zu „D4 → S₄“. Seed-Liste gleich, kein OP geschlossen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierheit_kopien_w_h397/Ergebnis_H397.md)

**H396 vom 03.12.2026 (OP1, OP5).** Keine Mehrkern-Bilinearform im Bestand gibt g(J₄ − 1); gleiche Beträge auf vier Moden nur aus dem H147-Vektor (1, 1, 1, 1) (Skalaraustausch λJ₄, Diagonale λ statt −λ). Ein Summenfeld ohne Eigenanteil gäbe genau g(J_N − 1), steht aber nicht im Bestand; der Vierkern-Generator der Erkundung hat S₄-Anteil 0. Endstand: W = Austauschteil des Summenfelds von vier gleich gekoppelten Moden; gesetzt N = 4 mit Zuordnung, Abzug des Eigenanteils (H381) und Z2. Bilanz: dritte Runde in Folge teilweise (H394–H396). Seed-Liste gleich, kein OP geschlossen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/mehrkern_ablesung_h396/Ergebnis_H396.md)

**H395 vom 03.12.2026 (OP1, OP5).** Mit Ψ_⊥ = Kern und innerem Block g·J_B erzwingt die J_B-Invarianz w ∝ (1, 1) = Kern-45°, ε = g ohne Spinbilanz, 135° entkoppelt mit −g; die Beträge (innerer Block = g, |w| = g) bleiben gesetzt, nur die volle S₄ der vier Moden gibt sie (nicht im Bestand). Innerer Block C gibt den W-Punkt bei 0°, J_B gegen C ist Z2 in neuer Gestalt; die Spin-Lesart H382 ist der invariante Dreiraum der Kern-Lesart. Bilanz: offene Wahl ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B statt C, gleiche Beträge); Ziel (3g, −g) selbst gesetzt. Seed-Liste gleich, kein OP geschlossen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/psi_perp_kern_h395/Ergebnis_H395.md)

**H394 vom 03.12.2026 (OP1, OP5).** Keine Bestandsform legt χ/g_Y fest; der W-Punkt folgt im gleich gekoppelten Graphen genau für dim Ψ_⊥ = 2 (vier gleich gekoppelte Moden, Ω + g = g·J₄), diese Dimension ist gesetzt. Bilanz W H382–H394: die offene Wahl wanderte ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2. Seed-Liste gleich, kein OP geschlossen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/austauschslots_op5_h394/Ergebnis_H394.md)

**H393 vom 03.12.2026 (OP1, OP5).** Kein Bestandsweg vom Kern auf die Triade; Φ = ±1 ist reine Konvention, M1 und M2 scheitern, M3 ohne Matrix; W behält die Setzung C ↔ S (H384). Seed-Liste gleich, kein OP geschlossen. Nächster Schritt H394 (Austauschslots in OP5). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_triade_abbildung_h393/Ergebnis_H393.md)

**Runde v5-r09 vom 03.12.2026 (OP1, OP5).** Festgehalten: K = ⅔ und λ = ⅔ teilen den ebenen Rahmen, K = λ ⇔ θ = 45° ist Z2 (H379); Kern fair unter der Zeitumkehr nur durch eine zweite Zeitumkehr (H380); die Sonden-Koframe legt die Nullmode ε = 2g des W-Vermittlers nicht fest (H381, widerlegt); drei Erkundungen (#626–#628). Kein OP geschlossen. [Runde v5-r09](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r09_faire_haelfte_viertelphase/README.md)

**Runde v5-r08 vom 03.12.2026 (OP1, OP4).** Festgehalten: β = η ist im x₈-Fluss der Wandgleichung nicht unterzubringen (H377, widerlegt); S11 und S4 sind zwei verschiedene Setzungen (H378). Kein OP geschlossen. [Runde v5-r08](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r08_wandfluss_zweig/README.md)

**Runde v5-r07 vom 02.12.2026 (OP1).** Festgehalten: Die Null-Lesart u² = 0 ist an einer Wand keine Wahl (Lage = Nullmode, H374); mit G als Masse trennt eine Wand der H270-Gleichung den Kern von den Richtungen im Verhältnis 3 : 1 (H375, H376). Gesetzt bleibt, dass M die Rapidität der Stufe abliest (β = η). (k+1)² und u² = 0 sind an einer Wand unvereinbar (H372, H373). Kein OP geschlossen. [Runde v5-r07](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r07_tiefe_wand_kern/README.md)

**Runde v5-r06 vom 02.12.2026 (OP1).** Festgehalten: Das Zählpostulat (S2) hat auf der Hopf-Sphäre S³ Träger für Leiter, Gewicht 2 und Casimir-Fläche, aber keinen Grund; der Feldkern empfängt bei quantisiertem Querimpuls exakt k(k+2) (H367), die Verschiebung +1 zur glatten Fläche ist nicht nativ. Seed-Liste als Maßstab, Bit Ordnung hergeleitet (H357). Kein OP geschlossen. [Runde v5-r06](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r06_seed_zaehlregel_sphaere/README.md)

**Runden v5-r03 und v5-r04 vom 02.12.2026 (OP1, OP3, OP4, OP5).** Festgehalten: Die Zwei in K = 2 ist hergeleitet, u² = 0 und die Lesart ½ ln 3 bleiben gesetzt (OP1); das
Vorzeichen von δ_CP hängt an drei Setzungen und an der Wahl des Wörterbuchs, beide Wörterbücher passen in 𝕊 nicht zugleich (OP4); keine Quarkmassen und
kein Mechanismus für die Koide-Werte der Quarks (OP3); die einzige absolute Länge im Zwei-Sonden-Bild ist Planck, die Casimir-Brücke bräuchte einen
elektroschwachen Spalt (OP5). Kein OP geschlossen. [Runde v5-r03](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r03_zeit_sonden_ring/README.md) · [Runde v5-r04](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r04_hc_zeit_spiegel/README.md)

**Runde v5-r02 vom 02.12.2026 (OP3, OP4).** Die Tests H335 bis H338 zum Frame-Tausch bei den Quarks sind als Companion-Runde festgehalten,
der Strang ist vom Autor angehalten. Offen bleibt, was die Größe des Richtungsanteils gegen den Kern bindet (bei den Leptonen gesetzt, bei
den Quarks frei) und welcher Term der Feldgleichung die Ladung enthält. Keine Zahl für K_d, K_u. [Runde v5-r02](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r02_frame_tausch_quarks/README.md)

**Korrektur v5-r01 vom 01.12.2026.** Die Chiralitätswahl gilt für die im Dixon-Vergleich gesetzte Farb- und schwache Wirkung. Der Beweis bestimmt die zulässigen Projektoren und ihre Anomaliesummen innerhalb dieses Ansatzes. Die Herleitung der Wirkung aus der Struktur (OP4) und die metrische Normierung der OP5-Auslese bleiben offen.

**Erkundungen vom 01.12.2026.** Die Zwei-Zeitfelder- und Vierform-Modelle liefern ein kalibriertes Beispiel für OP1 und OP4. Der Zielwert und der Schutz des Familienwinkels bleiben offen. Die drei HC-Ausgänge klassifizieren den invarianten Eingangswert in einem idealen Messnetz. Die Modellkopplung, die Licht selbst schalten würde, bleibt offen. Für OP5 lässt sich der Abstand der Vakuumdichte zur Planck-Dichte nicht durch Wahl des Beobachters verändern. Λ bleibt Eingabe und HS(0) hat in dieser Untersuchung keine aus der Dynamik hergeleitete Polmasse. Einzelbefunde und Quellen stehen im [Forschungsstand](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungsstand).

Fast alle offenen Punkte hängen an derselben Lücke: Es gibt keine gemeinsame, in allen Feldern variierte Wirkung, aus der die Größen folgen. Bisher werden sie gesetzt. Aus den Ergebnissen der Runden ergibt sich ziemlich genau, was eine solche Dynamik leisten müsste:

1. **Eine Wirkung für alle Felder.** Coframe, Verbindung und Materie müssen eigene, rückwirkende Felder sein. Eine nur aus den Sonden zusammengesetzte Geometrie wird flach (r69).
2. **Materie und Tachyon mit demselben Lichtkegel.** Beide brauchen denselben kinetischen Term. Die Abbildung $z \mapsto iz$ muss eine Symmetrie der Wirkung sein.
3. **Der Kompensator als Kopplung**, nicht als nachträglicher Projektor.
4. **$\Lambda$ als Integrationskonstante** (unimodular oder sequestrierend). Zustand, Frame und Normierung legen den absoluten Vakuumterm nie fest (r69).
5. **Ein Randterm, der nur eine U(1) zählt.** Die innere Einheit $J = L_{e_7}$ wählt in $SU(2)$ genau eine U(1) aus. Das könnte die Zählregel hinter $\beta_{\mathrm{sym}}$ begründen (Vermutung).
6. **Triality als Symmetrie der Kinetik**, gebrochen durch die Chiralität.
7. **Eine Uhr aus der Phasendifferenz** zwischen Materie und Tachyon; ein gemeinsamer Energieversatz ist nicht beobachtbar.

**Wurzelkarte, 18.11.2026 (Erkundung):** Die Zahlenwerte von OP2 bis OP5 lassen sich alle auf die eine Zahl aus OP1 zurückführen (Versatz = β_sym; Restbiegung π/4 − γ_M/2; |U_e2|² = β² und ε = η; Ω_M = β²; dazu cot θ_W = γ_L). Die fünf Übersetzungen dieser Zahl in die Sektoren sind aber einzeln gesetzt, vier davon nachträglich, und nichts im Bestand erzeugt zwei davon zugleich. Daneben hat jedes OP einen eigenen strukturellen Rest (Generationen, ℤ₂ und δ_CP, CKM, absoluter Vakuumwert, Existenz von D₋, C5, C6). Lesart: OP1 ist die Wurzel; eine gemeinsame Übersetzungsschicht würde mehrere OPs zugleich betreffen, müsste aber einen eigenen Zustand zwischen den Sektoren haben (kein Frame-Wechsel). [Notiz](../notes/research/op_root_map_2026_11_18/README.md).

**Vermittler-Profil, 18.11.2026 (Erkundung):** Keiner der Kandidaten I1, I4, k185 erzeugt die fünf Übersetzungen; I1 berührt zwei (OP1, OP3) unter CT-002 und CT-004, I4 bringt nur eine Skala, k185 setzt η voraus. Ein direkt koppelnder Vermittler ist nach H74 nur mit verstimmten Spektren stabil, was γ_L ≠ 1 erfüllt, aber nicht festlegt. [Notiz](../notes/research/op_mediator_profile_2026_11_18/README.md).

**Querschnittslücken, 23.11.2026 (Erkundung, als Runde v4.10.0-r55 im Companion):** Neben der Wurzel (eine Zahl, fünf Übersetzungen) und den eigenen Resten gibt es zwei Lücken quer zu den OP-Nummern. (Q1) Auslese: Rahmen u, Achse n und Zeitorientierung fehlen in OP1 (Lesart B), OP3 (Vorzeichen des Oktantschritts, H118) und OP5 (gerichtete Kopplung); in r45.4 benannt, nach r48 verwandt, nicht gleich. (Q2) Dynamik: keine Skala und kein Vermittler mit eigenem Zustand; I1 berührt als einziger Kandidat OP1, OP3 und OP5. Seit r31 und r52 hängt OP1 allein an den Zählregeln. Die offenen Punkte von Preprint 5.6 und Physik-Paper sind zugeordnet. [Notiz](../notes/research/op_cross_map_2026_11_23/README.md). **Nachtrag r54 (H122, 23.11.2026):** Für den Zweig Q1b (Rahmen und Achse) ist geprüft, ob die Auslese ihren Rahmen selbst festlegt. OP1: Q_F(u) − Q_F(R) = 2(E₀² + B₀²) sin²θ sinh²η ≥ 0, Minimum im Rahmen E ∥ B, entartet genau entlang der Achse (H122a bestätigt). OP5: Das Ruhesystem der Präparation ist ein Sattel der Gezeitenauslese unter Detektorboosts, modeweise, im Azimutmittel und isotrop, und die Achse ist keine Entartungsrichtung (H122b, H122c widerlegt). Trägt nicht: Ein gemeinsames Gesetz für Rahmen und Achse braucht eine zusätzliche Setzung, etwa die Zuordnung aus r48.2 oder (nachträglich gefunden) eine Präparation nur quer zur Achse. Q1 offen. [Ergebnis](../llm/Ergebnis_H122_Auslese_Extremum.md). **Nachtrag r58 (H123, 23.11.2026):** Für den Zweig Q1a (Orientierung) ist eine zeitlich geordnete Oktant-Auslese auf Punktierungen vom Spin j geprüft. Sie unterscheidet |j, ±j⟩ bei gleichem Betrag, ohne eine Orientierung zu wählen, aber nur für j ∉ 2ℕ (H123b widerlegt); als Zählregel verfehlt sie Leptonfenster und m_W (H123d trägt nicht). Oktantvorzeichen und Gewicht 2 der Zählung sind in dieser Form nicht derselbe Datensatz; die Herkunft der Zeitrichtung τ bleibt offen. Q1a offen. [Ergebnis](../llm/Ergebnis_H123_Zeitliche_Oktantauslese.md).

**Achse der Frames und Typ des Tauschs, 26.11.2026 (r70, offen):** Der HC des Feld-Dubletts misst entlang b_C = E·B/u, und Konvention F legt die Frames über die Worte „compensator port“ auf diese Achse. Die Sektorregel (Materie heißt Re s > 0) benutzt die Achse b_S = (|E|² − |B|²)/(2u); beide gehen durch eine Dualitätsdrehung um 45° ineinander über, und welche gemeint ist, ist nicht entschieden. Ebenso offen: Die Notizen k297 und k350 nennen den Tausch der zwei Kreisanteile „J“; liest man die Anteile als Ports, ist das in Konvention F die Abbildung D oder ϑ. Außerdem unentschieden, ob der Zahlentreffer κ = (γ_L + 1/γ_L)/2 (nur bei b/a = β_sym²) Zufall ist.

Ein erster Test dieser Skizze (H48) zeigt eine Grenze: In der einfachsten Reduktion folgt $\beta_{\mathrm{sym}}$ nicht aus der Dynamik, weil ein eingefrorener Wert immer die Expansionsgeschichte mitträgt. Ein dimensionsloser Strukturwert müsste aus einem dimensionslosen Verhältnis kommen, zum Beispiel aus zwei Zählungen (r63) oder einem Winkel je Ereignis (r27: 28,78° statt 30°).

## OP1: Woher kommt $\beta_{\mathrm{sym}}$?

**Gemeinsame Erkundung mit OP4 (30.11.2026).** Ein Potential für zwei gekoppelte Flavons wählt unter benannten Kopplungen ein stabiles Vakuum. Die Identifikation seiner neutralen Komponenten mit $B$ und $\sqrt{E^2-B^2}$ sowie die Kalibrierung auf den Registerwert bleiben Eingaben. Der Versatz wird im Modell damit nur durch Kalibrierung reproduziert, nicht hergeleitet; jede Modellstufe hat einen freien Parameter, der auf denselben Zielwert gesetzt wird (Prüfung 01.12.2026). Seine Herkunft aus dem Companion bleibt offen. [Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/417472a62c9ebc5794b63cc6685e6e283de3cfb0/notes/research/op1_op4_variationsansatz/README.md).

$\beta_{\mathrm{sym}} \approx 0{,}549$ wird aus zwei veröffentlichten Barbero–Immirzi-Werten gebildet und eingesetzt. Die Zähl-Lesart (r63) liest es als Verhältnis einer Minimal-Spin-Zählung (Tachyon) zu einer Voll-Spin-Zählung (Materie). Sie trifft das aus der Leptonmischung gewonnene Fenster. Allerdings nur mit der U(1)-Behandlung der Horizontzustände; die besser begründete SU(2)-Behandlung gibt 0,604 (r68).

**Nachtrag 15.11.2026 (Erkundung, nicht blind):** Unter der Annahme, dass die Frame-Abbildungen auf Horizont-Punktierungen über dieselbe SU(2) wirken wie auf dem Feld-Dublett, wirken sie nur bei j = ½ irreduzibel. „T zählt irreduzible Punktierungen, M das invariante Extremdublett je j“ gibt genau das Paar aus H98 und ersetzt die gescheiterte Energiebedingung P2; die Brücke und die Asymmetrie zwischen M und T sind gesetzt.

**Nachtrag 16.11.2026 (Runde r24, Erkundung, nicht blind):** Die Statistik je Frame (T fermionisch, M bosonisch), die r17.5 für die Strang-Lesart braucht, ist aus der Frame- und Portstruktur nicht begründbar: Alles, was die Tachyon-Abbildung vertauscht, wirkt strangweise. Mit I1 lässt sich die T-Regel ohne Statistik lesen: T zählt Querungen des Horizonts, eine Querung trägt einen Strang, also j = ½. Die Stütze dafür sind `thm:core` (der Kern erreicht das Außen nur als Tachyon), r64(e) und r63.3, nicht T11; T11 widerspricht der früheren Setzung „T = String-Sektor“ sogar. Lesart, kein Test. Unter der zusätzlichen Setzung V1 (jede Querung ist ein T-Quant) folgt ein Test: H105, Flächenschritte $4\ln 2\,\ell_P^2$ und Echos im Ringdown, Frist 31.12.2028.

**Flächenquant und Boosts, 18.11.2026 (Erkundung, Literatur):** Nach Rovelli–Speziale (gr-qc/0205108) sieht ein unitär geboosteter Beobachter dasselbe Flächenspektrum. Das frame-abhängige Flächenquant, mit dem die Zuordnung nach r10 gleichwertig ist, kann deshalb weder aus dem Boost noch aus der Dualität kommen; offen bleibt nur eine nicht-unitäre Frame-Abbildung (J_B mit iπ/2). [Notiz](../notes/research/op1_area_quantum_boost_2026_11_18/README.md). **Geprüft in H121 (23.11.2026, Runde r52):** J_B ist ein Automorphismus der Lorentz-Algebra; eine Konjugation, auch nicht-unitär, lässt jedes Spektrum fest. Liest T die Fläche über die transformierte Simplizitätsbedingung ab, wird γ quer zur M–T-Achse zu −1/γ und bleibt entlang der Achse: bei γ_M −4,21 bzw. 0,2375, weder γ_T noch γ_L (H121c widerlegt). Damit trägt kein struktureller Kandidat des Bestands ein frame-abhängiges Flächenquant; OP1 hängt an den Zählregeln selbst (U2, T-Regel). [Ergebnis](../llm/Ergebnis_H121_JB_Flaechenoperator.md).

**T-Regel, 18.11.2026 (Erkundung):** Keiner der fünf Gründe für j = ½ in T ist datenfrei und tragfähig. Die Dimensionsleiter gilt nur für Einheiten in [1; 1,0757) · γ_T, ist für T also im Kreis. Offene Kandidaten: J_B als Auswahl der Dubletts (Nachtrag: entfällt; J_B² = −1 wählt Kramers, jedes j oder j = 1, 3, 5, …, nie allein j = ½), eine unabhängige Einheit (Nachtrag: entfällt; 0 von 47 vorab festgelegten Einheiten im Fenster). [Notiz](../notes/research/op1_t_rule_2026_11_18/README.md).

**Zählregel als Dimensionssatz, 23.11.2026 (Runde v4.10.0-r53, Erkundung, nicht blind, Wolfram):** In natürlichen Einheiten r_j = e^{−2π√(j(j+1))} ist jede Zählgleichung eine Moran-Gleichung mit Dimension γ < 1, und die Entropieraten-Dimensionsformel (OpenAI-Familie 148, in Lean formalisiert) gilt auch bei exakten Überlappungen. Mit den Gibbs-Gewichten ist γ = Entropie je Punktierung durch Lyapunov-Exponent. Fallen |j, +j⟩ und |j, −j⟩ als Abbildungen zusammen oder lässt die Auslese nur einen zu, folgt γ₁ = 0,1616 statt γ_M; für T bliebe Dimension 0. Das Gewicht 2 verlangt also eine Auslese, die die beiden Orientierungen unterscheidet, ohne eine auszuwählen (Bezug H118, Q1). Gespiegelte Kopien mit eigenem Zentrum zählen voll; eine Zählung ohne Reihenfolge der Punktierungen kollabiert den Attraktor auf einen Punkt. Lesart; U2 und die T-Regel bleiben unbegründet. [Notiz](../notes/research/openai_148_149_fulltext_2026_11_23/README.md).

**U2 unter (B), 18.11.2026 (Erkundung):** Ein Boost mit der Rapidität von M entlang der Normalen bevorzugt die Extremzustände einer Punktierung (Verbleib 0,74–0,82 gegen 0,49–0,73), wählt sie aber nicht aus; U2 folgt aus (B) allein nicht. Scharf wäre die Auswahl erst in der masselosen Grenze. [Notiz](../notes/research/op1_u2_boost_2026_11_18/README.md).

**Gemeinsame Prämisse, 18.11.2026 (Erkundung):** Die sechs Begründungen der Zuordnung teilen keine einzelne Prämisse. Für M haben drei denselben Kern U2 (nur Extremzustände |j, ±j⟩); „alle Spins“ ist nur gesetzt; für T gibt es fünf verschiedene, teils unverträgliche Gründe für j = ½. Angriffspunkt U2, schwächste Stelle die T-Regel. [Notiz](../notes/research/op1_common_premise_2026_11_18/README.md).

**Zufallsabschätzung, 18.11.2026 (Erkundung, nicht blind):** Unter einem vorab festgelegten Katalog (16 Messgrößen, 8 Formen, 2σ) trifft DL/ABCK drei Ziele (sin²θ₁₂, cot θ_W, Ω_m). Bei freier Wahl unter den 36 Zählregel-Paaren erwartet man 0,64–0,81 Paare dieser Güte; der Befund ist damit mit Zufall verträglich. Er wöge nur, wenn die Zuordnung datenfrei begründet wäre, also mit OP1. [Notiz](../notes/research/chance_estimate_2026_11_18/README.md).

**Hopf-Lücke als Nullpunkt, 23.11.2026 (Erkundung, nicht blind, k245):** Mit dem halbklassischen Flächenspektrum j + ½ in beiden Frames ist γ_L exakt 2 und β_sym exakt 1/√3 (Hopf-Wert). Die Lücke zum gemessenen 0,549 lässt sich damit als Quantenkorrektur √(j(j+1)) gegen j + ½ der Spin-½-Punktierung lesen. Die Daten trifft nur das exakte Spektrum; warum M alle Spins und T nur j = ½ zählt, bleibt offen. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hopf_gap_2026_11_23/README.md)

**Licht als Taktgeber der Zeitrichtung, 24.11.2026 (Erkundung, nicht blind, k247):** Löst ein Lichtsignal die Oktant-Auslese aus, ist ihre Zeitrichtung τ in M festgelegt; unter der Tachyon-Abbildung (holomorphe Adjungierte) kippt τ, und T liest das entgegengesetzte Oktantvorzeichen. Das gibt τ eine physikalische Herkunft (Q1a), wählt aber ε nicht; OP1 und Q1a bleiben offen. P erfüllt das Vermittler-Profil r30.7 nicht. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/licht_vermittler_zeit_2026_11_24/README.md)

**Offen:** warum die Frames gerade diese Zählregeln wählen. **Nächster Schritt:** die U(1)-Auswahl aus der inneren Einheit $J$ herleiten oder ausschließen.

**Zählregel und Grunddaten, 16.11.2026:** Die Zählregel des Frames M ist die U(1)-Zählung von Domagala–Lewandowski (γ = 0,237533); die neuere Literatur bevorzugt für Horizonte SU(2) bzw. Ghosh–Mitra (γ = 0,274). Daran hängen γ_L = 1,8647, H102 (mit 0,274: m_τ ≈ 1868 MeV), H15, H46 und H96. DL folgt aus U1 (M liest nur eine U(1)-Ladung, J = L_e7) und U2 (j = |m|, Extremdublett der Port-Auslesung). Offen ist U1. [Notiz](../notes/research/op1_counting_rule_data_2026_11_16/README.md). **U1 geprüft:** Die Achse ist nativ die Helizitätsachse der Dualität (Ports, Frame M über den Kompensator-Port); offen bleibt (S1), Punktierungsspin = χ-Qubit eines Strangs. Der U(1)-Befund selbst steht schon in r68.3. [U1](../notes/research/op1_u1_check_2026_11_16/README.md). **(S1) geprüft:** Als Gleichheit der Gruppen nicht haltbar (χ ist unter Drehungen ein Singulett). Die Lesart „masselose Querung entlang der Normalen“ (S1′) begründet U1 und U2 zusammen und gibt die DL-Zählung, kippt aber Annahme (A) und damit die r17.3-Begründung der T-Regel. [S1](../notes/research/op1_s1_check_2026_11_16/README.md). **Literatur:** U(1)-Achse in ABK = Horizontnormale; U2 folgt nach Mitra aus der Entropie, wenn nur Horizontzustände gezählt werden. Offen bleibt damit allein U1. Eine einheitliche Auslesung in R mit sektorerhaltenden Frame-Abbildungen gibt keine M/T-Asymmetrie (Vorprüfung, r10.4(c)); offen sind verschiedene Objekte oder sektormischende Boosts. [Vorprüfung](../notes/research/op1_r_readout_precheck_2026_11_16/README.md). **Verwischte Auslesung (16.11.):** Das Gewicht 2 je Spin ist mit voller Drehinvarianz verträglich, wenn die Auslesung die Achse verwischt (Spur 2, Annahme 2/(2j+1)); offen ist dann, ob die Horizontentropie von M eine Zustandszahl oder die Spur einer unscharfen Auslesung ist. [Notiz](../notes/research/op1_hc_blur_2026_11_16/README.md). **Entropie (17.11.):** Das Register erklärt die Zählung von P (alle 2j + 1) und R, nicht die von M; die Regel von M entspricht reinen Strängen mit unbekanntem Port. [Notiz](../notes/research/op1_entropy_count_2026_11_17/README.md). Zusammengefasst in Runde r28 (r28.2–r28.7). **Flusslinien (17.11.):** Am isolierten Horizont quert keine Strahlung (φ₀ = 0); seine Punktierungen sind Flusslinien und liegen auf der χ-Kugel bei P, nicht an den Ports. (S1′) als Querung passt dort nicht; die Gewicht-2-Zählung von M bleibt unbegründet. [Notiz](../notes/research/op1_flux_lines_2026_11_17/README.md). **Frequenz (17.11.):** Die Quasinormal-Frequenz ist genau die Übergangsfrequenz der Gewicht-2-Regel von M, aber nur bei linearem Flächenspektrum (γ = ln 3/π, Schritt 4 ln 3); dann fällt die Datenpaarung von H98. [Notiz](../notes/research/op1_readout_frequency_2026_11_17/README.md). **Moran-Lesart (17.11.):** Die Zählgleichung ist eine Moran-Gleichung; γ_L ist die Hausdorff-Dimension des M-Fraktals. 2 ist die größte ganze Kopienzahl je Skala, deren Fraktal auf eine Fläche passt; die SU(2)-Zählung passt nicht. Lesart, nicht blind. [Notiz](../notes/research/op1_moran_geometry_2026_11_17/README.md). **Eine Zahl (17.11.):** Frame-Faktor, Moran-Dimension, Frequenzverhältnis, Lorentz-Faktor und Registerbreite sind dieselbe Zahl; die Boost-Lesart der Frequenz (Bit-Frequenz von T vom Gegenbeobachter) ist nach Prüfung zurückgenommen: Das Beobachterpaar aus r11.5(b) ist (M, M̄), nicht (M, T); ein Boost erhält s, T liegt um iπ/2 verschoben. [Notiz](../notes/research/op1_one_number_2026_11_17/README.md). **Zwei Lesarten (17.11.):** Die Registerbreite ist nach dem Test eine Beobachtergröße φ = sech 2η (Lesart B); die Frequenzkette gilt nur unter der Helizitätslesart. OP1 ist damit die Frage nach β_sym als Geschwindigkeit der Flächenauslesung. [Notiz](../notes/research/op1_two_readings_2026_11_17/README.md). **Literatur EPRL/Bianchi:** Boosts mischen Sektoren, aber im thermischen Zugang fällt γ aus der Entropie heraus (S = A/4 für jedes γ); OP1 verschiebt sich auf die Frage, warum M mikrokanonisch im Flächen-Ensemble zählt. H102 hängt zusätzlich an der Spektrumsform √(j(j+1)).

**Test H164, 26.11.2026 (k355):** Für OP1: In der Lesart „Hopf-Sphäre = Himmelskugel von Lichtrichtungen“ ist β_sym = sin(θ_H/2) der Überlapp des Hopf-Zustands mit dem Gegenpol und zugleich die Geschwindigkeit des Systems, in dem beide gegenüberliegen (Rapidität = ε der Maske, γ_L als relativer Lorentz-Faktor der Frames ±β). Derselbe Boost führt den R-Zustand auf die Besetzungen des Materie-Zustands (cos 2α = 1/γ_L). Das verbindet die Winkel- und die Geschwindigkeits-Lesart, die im Companion nebeneinander standen; es sind Identitäten in β, die für jeden Wert gelten. **Der Wert von β_sym folgt daraus nicht, OP1 bleibt offen.** Am Hopf-Wert 1/√3 ist der Winkel der Tetraederwinkel (Erkundung).

**Test H165, 26.11.2026 (k356), und Runde r66:** H164 steht als Runde v4.10.0-r66 im Companion. H165 fragt, woher β_sym kommen kann: γ_L ist die Wurzel von Σ_k 2^(1 − γ_L·√(k(k+2)/3)) = 1 (β = 0,5494056410). Eine Sichtung zählt 37 frühere Versuche; keiner leitet den Wert her. Die Schließung über die Überlappe kohärenter Zustände, Σ_j 2β^{4j} = 1, erzwingt den Hopf-Wert 1/√3 und nicht den gemessenen; H165 ist widerlegt. Gesetzt bleiben die U(1)-Zählung mit Gewicht 2, das Casimir-Spektrum, die Ein-Bit-Einheit und die Zuordnung der zwei Regeln zu den Frames. OP1 bleibt offen.

**Runde r67, 26.11.2026 (Zählpostulat):** Der Autor nimmt die Zählregel als Postulat an: (C1) Gewicht 2 je Spin im Frame M, (C2) Fläche √(j(j+1)), (C3) T zählt nur j = ½ mit einem Bit, samt Zuordnung zu den Frames. Daraus folgt β_sym = 0,5494056410 als berechnete Zahl (γ_L = 1,8646997646); mit j + ½ gäbe dieselbe Regel 1/√3. **OP1 ist damit nicht geschlossen.** Es lautet jetzt: Leite das Zählpostulat her, also warum ein Spin mit der Casimir-Fläche wiegt, warum Gewicht 2 und warum T nur j = ½ zählt.

**Test H249/k466, 28.11.2026 (trägt teilweise):** Die Mischungsbausteine lassen sich im Spinorbild exakt übersetzen. v₀ ist der Zustand der negativen
Neutrino-Wurzel; TM1 heißt „Feldrichtung senkrecht auf einer Kopie“, mit θ₁₃ ∝ √x. ℤ₃ dreht die θ₁₂-Ebene um −120°, und der Halbschritt −30° liegt neben
dem Datenwinkel, das Vorzeichen ist aber gesetzt. Majorana-Parität und φ werden nicht festgelegt; m_ββ = 3,4 bzw. 3,9 meV. OP4 bleibt offen.

**Test H250/k467, 28.11.2026 (widerlegt):** Keine kanonische Orientierungsabbildung zwischen Halbwinkel und G_anti legt das Vorzeichen der θ₁₂-Richtung
fest; das Fourier-Dual der beiden ℤ₃ ist nicht eichinvariant. Neuer Kandidat a = −δ_ν = −27,7° (Vorzeichen gesetzt) mit θ₁₂ +0,4σ, θ₁₃ −1,2σ.
Die Spinor-Lesart der Majorana-Phase fällt weg; m_ββ bleibt 3,44 oder 3,94 meV. OP4 bleibt offen.

**Test H251/k468, 29.11.2026 (trägt teilweise):** Das θ₁₂-Vorzeichen folgt aus der Chiralität der Feldgleichung: Unter L(e₈) trägt der Kern −3δ, die
Richtungen +δ, und die gesetzte Bedingung „gleiche Kernphase im Fourier-Dual“ wählt dann die Orientierung der Daten (mit R(e₈) das falsche Vorzeichen).
Anker (−27,7° oder −30°) und Majorana-Lesart bleiben offen. OP4 bleibt offen.

**Test H269/k486, 29.11.2026 (widerlegt nach Vorab):** Mit dem Flavor-i als Erzeuger der Kopien-Drehung gilt die Flavor-Algebra nur bei δ = π/6 + nπ/3 (Baumwert).
Das Vorzeichen folgt aus der Händigkeit des Kopien-Tripels; die naheliegende (H242) gibt den verworfenen Zweig. OP4 offen.

**Test H272/k489, 29.11.2026 (trägt teilweise):** Weder die Asymmetrie von G noch √m ≥ 0 legen das Vorzeichenbit fest. Das Spektrum ist exakt gerade in s;
G vertauscht mit einer Ebenen-Spiegelung, die die Händigkeit umkehrt. Die Feldgleichungen haben 16 Vorzeichen-Symmetrien, keine kehrt die Händigkeit um.
Das Bit ist das Vorzeichen Â von ⟨Kern, geordnetes Produkt der drei Kopien-Anteile⟩ (exakt (X₀X₁)X₂ = −τκ(ψ), σ = Â); Daten: Â = +1, messbar als |U_e1|² > 2/3.
Â = +1 ist nachträglich und nicht hergeleitet. OP4 bleibt offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/bit_spiegel_h272/Ergebnis_H272_Bit_Spiegel.md)

**Setzung SÂ, 29.11.2026 (Entscheidung des Autors):** Das Vorzeichenbit wird als benannte Setzung Â = +1 geführt (Händigkeit des geordneten
Kopienprodukts relativ zum Kern). Gesetzt und nachträglich an den Daten abgelesen, nicht hergeleitet; die H242-Orientierung gäbe Â = −1. Platzhalter,
bis die Feldgleichung das Vorzeichen liefert. OP4 bleibt offen. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/bit_spiegel_h272/Setzung_Haendigkeit_2026_11_29.md)

**Test H268/k485, 29.11.2026 (widerlegt nach Vorab):** Von 24 diskreten Vorzeichen-Kombinationen passen nur die mit s · sign(δ_e) = +1. Das Bit ist die relative
Orientierung der geladenen Brannen-Phase gegen die Kopien-Ströme, physikalisch und mit den vorhandenen Bausteinen nicht wählbar. OP4 offen.

**Test H267/k484, 29.11.2026 (trägt teilweise):** Die Feldgleichung dreht Kern und Richtungen gegensinnig (−3 : 1, Linksmultiplikation). Ob die Flavor-Ströme
dieser Hand folgen, hängt daran, ob die Brannen-Phase der Eigenwerte oder die Kantenphase von C die Richtungsphase ist (für Fable). OP4 offen.

**Test H266/k483, 29.11.2026 (trägt teilweise):** Die Händigkeitsregel (Ströme mit der zur Masse entgegengesetzten Hand) gibt unter der Matrix-Konvention den
verworfenen Zweig; „gleiche Hand“ gibt die Daten. Offen bleibt, ob Flavor-Matrizen von links oder rechts auf die Oktonion-Richtungen wirken (für Fable). OP4 offen.

**Test H265/k482, 29.11.2026 (trägt teilweise):** „Kopie = Generation“ folgt aus N̂ (H173) und der Knotenkopie (H255) zusammen; die von N̂ offengelassene Wahl
ist exakt s_b mit δ_CP-Spiegel. Das Vorzeichenbit (i ↔ ±e₈ bzw. L/R) braucht ein neues Prinzip (für Fable). OP4 offen.

**Erkundung H264/k481, 29.11.2026:** Das Kopie↔Kante-Wörterbuch folgt aus der Produktregel der G₂-Kopien (Kommutator zweier Kopien liegt in der dritten),
mit gleichförmigen relativen Vorzeichen, also Z01; gesetzt bleibt „Kopie = Generation“. Das Vorzeichenbit ist die Multiplikationsrichtung L/R und braucht
eine Abbildung Flavor-i ↔ ±e₈ (für Fable). OP4 offen.

**Test H263/k480, 29.11.2026 (trägt teilweise):** Das Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ (aus N̂ und der Knotenkopie) wählt die Zuordnung Z01
eindeutig (nur gleichförmige Vorzeichen sind umlauffrei). Offen bleiben das globale Vorzeichen (Orientierung) und die Herkunft des Wörterbuchs aus der
Feldgleichung (für Fable). OP4 offen.

**Erkundung H262/k479 und Bilanz H254–H262, 29.11.2026:** Die Kernphase wählt die Zuordnung Z01/Z11 nicht (exakt spiegelsymmetrisch um −30°), das
Vorzeichen nur über die gesetzte Orientierung. Offen bleiben ein Vorzeichenbit und die Zuordnung (Vorhersageband ±x/2 im Fenster); beide gehören zur
Feldgleichung (Kopie↔Kante-Verbindung, Orientierung). OP4 offen.

**Test H261/k478, 29.11.2026 (trägt):** Die Stärke der θ₁₂-Störung folgt aus dem straffen Rahmen der drei Kopien: Ströme tragen den Anteil (2/3)·o_k, Massen
den Überlapp o_k (gesetzt). Ohne Regel (iv) liegen alle blinden Varianten im Fenster, θ₁₃ wird Vorhersage (−0,98σ bis −1,50σ). Vorzeichen und Zuordnung der
Dreier-Symmetrien bleiben offen. OP4 offen.

**Tests H259/k476 und H260/k477, 29.11.2026 (widerlegt bzw. trägt teilweise):** Die Chiralität (Kernphase) wählt die Zuordnung der Dreier-Symmetrien nicht;
sie sieht die Richtung der θ₁₂-Störung erst in dritter Ordnung (sin 3a, das Vorzeichenbit; Daten im Gegensinn zur L(e₈)-Kernphase). Kraftkopplung an das
symmetrische Kopien-Potential erklärt, warum nur der Versatz koppelt (Baum-Anteil null), Lage im Fenster; Stärke bleibt eine Konstante (2/3 nach 1/V″). OP4 offen.

**Test H258/k475, 29.11.2026 (trägt teilweise):** Kopien-Amplituden als eigener Freiheitsgrad mit S₃-äquivarianter Kopplung an die Kantenströme: Wurzel aus H257
beseitigt, Kopplung bis auf eine Konstante eindeutig, aber die Lage hängt an der Zuordnung der Dreier-Symmetrien (12 Möglichkeiten, Geraden alle 30°, zwei im
Fenster bei −30° ∓ x/2). Ganzes o gibt K₂ im Wortlaut; Baum-Symmetrie wählt gegen das Fenster; Stärke wieder mit Faktor 2/3. Offen für Fable: Strom-Kopplung,
Zuordnung aus der Feldgleichung. OP4 offen.

**Test H257/k474, 29.11.2026 (trägt teilweise, Diagnose):** Warum Vorzeichen, Stärke und 2/3 der θ₁₂-Störung nicht schließen: Wirkungen eines Sektors sind
bei festen Massen blind (G_anti liegt in der unitären Bahn); die Restsymmetrie am Baum tauscht s_b, nicht x; N̂ enthält die Knotenkopie nur als
b = √(cos(π/6 − x) sin x), sodass analytische Kopplungen e₂ ∝ √x und Lagen um ±80° geben. Linear in x steht die Information nur auf der Kopien-Ebene.
Weggabel: Strang ruhen lassen oder Kopien-Amplituden als eigenen Freiheitsgrad. OP4 offen.

**Test H256/k473, 29.11.2026 (trägt teilweise):** Das Vorzeichen der θ₁₂-Störung folgt bei festem Vakuum aus der Stabilität (Kopplung c·‖C + P‖², c > 0):
Gegenumlauf zum geladenen Sektor, gebunden an den hergeleiteten Zweig sin δ_e > 0, gibt a = −30°. Nach dem Nachfitten der Massen sind beide Vorzeichen
energiegleich (‖C + P‖² = Σm²), also bleibt es eine Regel. OP4 bleibt offen.

**Test H255/k472, 29.11.2026 (trägt teilweise, Bilanz der Setzungen):** Der Faktor 2/3 folgt nicht aus der dualen Rahmenbasis (auf N̂ 55σ). Die
Knotenkopie-Regel (nur die Kopie mit Überlapp null am Baum trägt ihre Änderung) gibt a = −30° und die Stärke auf 2,4 %, als neue Setzung. Das
Vorzeichenbit ist nicht die L(e₈)-Wahl aus H251. Weggabel beim Autor. OP4 bleibt offen.

**Test H254/k471, 29.11.2026 (trägt teilweise; K₂ im Wortlaut widerlegt):** Der K₂-Term am Spinorfeld der drei Kopien gibt im Wortlaut a = −122°
(Stärke √6). Seine Antwort auf den Versatz zeigt nach −30° − x/2 = −31,13° und die Stromvariante nach −32,27°, beide im Fenster, aber nur mit
gesetztem Vorzeichen von c₂; die Stärke stimmt erst mit nachträglichem Faktor 2/3. G_anti = Kantenströme ohne Umlauf, a = −30° = Strom auf Kante (0,1).
OP4 bleibt offen.

**Test H253/k470, 29.11.2026 (widerlegt):** Die parameterfreie Kommutator-Kopplung ‖[M_e, M_ν]‖² der Sektorfelder legt die θ₁₂-Störung nicht fest:
f_anti 0,81, Lage a = +106° statt im Fenster [−40°, −18°], kein Minimum der Stärke. Die Nabe von G_anti ist das Elektron (G_anti = geladen und
T-ungerade). Die Setzungen aus H246–H252 bleiben. OP4 bleibt offen.

**Test H252/k469, 29.11.2026 (trägt teilweise, grob):** Die nachträgliche Stärke-Regel κ = tan x / cos a folgt nicht aus H207 (e₂ trägt zu θ₁₃ bei); sie
wird durch die gesetzte Regel „θ₁₃ bleibt beim H207-Wert“ ersetzt. Bei a = −30°: θ₁₂ +0,21σ, θ₂₃ +1,45σ, δ_CP ≈ 101°. OP4 bleibt offen.

**Test H247/k464, 28.11.2026 (trägt teilweise):** Die Feldgleichungen erster Ordnung des Kopien-Kreises sind eine Gleichung in einem mitgedrehten
Spinorfeld (S(2π) = −1, Erzeuger −½L(e₈) − R(e₈)); der Kopien-Schritt erzeugt ℤ₆. Kern und Richtungen laufen mit Ladung 3 : 1, daher gehört zur
Brannen-Phase δ die Kernphase 3δ. Die starre Familie hat K = ⅔ genau am Baum π/12. Der Versatz φ wird dadurch nicht festgelegt (kein Treffer unter
168 parameterfreien Winkeln); die Daten verlangen einen festen Kern und gedrehte Richtungen, was angepasst ist. φ, OP3 und OP4 bleiben offen.

**Test H246/k463, 28.11.2026 (trägt teilweise):** Mit nur rein ℤ₃-geladenen Korrekturen ist θ₁₂ nicht festgelegt; der Boden (0,264) liegt unter den Daten.
Korrektur zu H208: Boden 0,3155 und θ₁₂↔CP-Weggabel galten nur für Paare. Nachträglich trifft eine Familie in der Ebene aus K₂ und e₂ θ₁₂ = 0,3036 mit
|sin δ| = 0,98; der Winkel ist offen. OP4 bleibt offen.

**Test H245/k462, 28.11.2026 (trägt, A–D nicht blind):** Das Zweigvorzeichen (H222) folgt aus zwei Gültigkeitsbedingungen, die das ℤ₂ der
Gegenphase brechen: Wurzeln der geladenen Leptonen ≥ 0 (δ ≤ π/12) und N̂ reell (δ_ν ≤ π/6). Daraus folgt auch φ > 0. φ selbst und OP4 bleiben offen.

**Test H244/k461, 28.11.2026 (trägt teilweise):** Die Belegung (2/3, 1/6, 1/6) von Baum und v₀ folgt nicht aus der Kopien-Schlussregel. Sie ist
„zwei Kopien in Phase“, und der Baum erreicht sie nur bei δ_ν = π/6. Das ist eine Umformulierung von H173. OP4 bleibt offen.

**Test H243/k460, 28.11.2026 (trägt teilweise):** In der Ladungsbasis sind die θ₁₃-Richtungen (b ∝ √x, K₂) rein ℤ₃-geladen, der TM1-Baum aber nicht
geschlossen (Klasse-0-Anteil 2/3 wie v₀; θ₁₂ sitzt im geladenen Teil). OP4 bleibt offen.

**Erkundung k459, 28.11.2026 (nicht blind):** φ ist keine kleine ℤ₃-Brechung. Die geschlossenen Lagen liegen 12,7° und 27,7° entfernt, und die Leck-Energie
legt φ auf π/8 statt auf x. φ bleibt die einzige Messzahl des Leptonbilds; die Ruheregel gilt weiter.

**Test H242, 28.11.2026 (k458):** Die alte Kernel-Definition e₃ = e₁e₂ mit komplexen z_k schließt in 𝕊 genau bei α₁ + α₂ + α₃ ≡ 0 (mod π). Gemeinsame Phase
ergibt die drei Kopien, Kopien-Belegungen schließen genau bei g₁ + g₂ + g₃ ≡ 0 (mod 3) (trägt, nicht blind). Offen bleibt, ob diese ℤ₃-Ladung die Generationen
sind; dazu fehlen Massen und Mischung.

**Test H241, 28.11.2026 (k457):** Die drei Kopien bilden eine exakte Parität (u₁ + u₂ + u₃ = 0), und ihr Produkt folgt dem Gesetz k₁ + k₂ + k₃ ≡ 0 (mod 3),
symbolisch bewiesen. Daraus folgt L = 42·sin²3θ aus H238 analytisch. Der Klartext-Block eines Nullteilers ist eine eigene Oktonion-Algebra mit e₈ quer zu
den Kopien. Offen bleibt, ob das ℤ₃-Gesetz eine Generationenregel ist.

**Test H240, 28.11.2026 (k456):** Zwei RAIDZ2, anders verschaltet? In keiner Verschaltung entstehen zwei RAIDZ2. Fest für alle Nullteiler ist die
Blockzerlegung: der Quaternion-Block ℍ_x ⊕ ℍ_x·e₈ ungeschützt, das Komplement als 4 Spiegelpaare (trägt teilweise). Offen bleibt, ob dieser Block
physikalisch etwas bedeutet.

**Test H239, 28.11.2026 (k455):** Zweimal RAIDZ2? Nullteiler-Codes haben die Kapazität 12/16, spalten aber weder an der Wand e₈ noch (allgemein) an
einer anderen 8+8-Aufteilung und verkraften keinen Ausfall je Gruppe. Nach Wortlaut trägt teilweise, inhaltlich keine Paritätsstruktur. 1 und e₈ bleiben
ungeschützt. Offen bleibt, ob eine andere, G₂-invariante Übersetzung eine Paritätsstruktur zeigt.

**Test H238, 28.11.2026 (k454):** Zur Generationsfrage. Auf dem Kreis wellenfähiger Richtungsräume ist die Leck-Energie L(θ) = 42·sin²3θ mit genau drei
nicht entarteten Minima an den drei Kopien (trägt). Koide ⅔ entspricht w = √2 im Feld 1 + w·u (Identität). Die gemessenen Brannen-Phasen liegen abseits der
Minima. Generationen weiter offen.

**Test H237, 28.11.2026 (k453):** Zur Generationsfrage (Kopien aus H138). Die drei G₂-stabilen Oktonion-Kopien sind auf ganz 𝕊 wellenfähig (D̄D = Δ, mit e₈ volle 8er-Clifford-Menge) — trägt; die Dreizahl kommt aber aus der Abgeschlossenheit, nicht aus der Feldgleichung (ganzer Kreis wellenfähiger Richtungsräume). Kopien = Generationen weiter offen; `notes/research/hilbert_shift_felder_2026_11_24/sedenion_bereiche_h237/`.

**Test H279, 29.11.2026 (k496, widerlegt, teils nicht blind):** Für OP3. φ durch die HC-Schleife: Die selbstjustierende Schleife aus k395
vergisst φ und läuft immer zum Hopf-Punkt α = π/6 (Fixpunkte nur π/24 … π/6); als Störung trifft φ β_sym nicht. Ein HC entlang der Sektor-Achse erhält
den Sektortausch; nur ein selektiver Kollaps auf anderer Achse bricht ihn, mit Gewichten ≥ 0, und schiebt das Minimum nur zwischen π/12 und π/6. Für
φ bräuchte es das Gewicht −1,606 (Gegenphase statt Messung). Die HC-Kohärenz bindet die Sektoren nicht, der Überlapp cos²((δ_Im − δ_Re)/2) verstärkt
die Drift aus H273. φ bleibt Messzahl. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_schleife_phi_h279/Ergebnis_H279_phi_durch_HC_Schleife.md)

**Test H290, 29.11.2026 (k507, trägt teilweise; Teil A nicht blind, Phasen und φ blind):** Für OP3. In der Sprache ℂ ⊕ ℂ⁷ (Kern = ℂ,
Richtungen = Im 𝕆 ⊗ ℂ) ist das Produkt von 𝕊 eine Formel: (z₁ + w₁)(z₂ + w₂) = [z₁z₂ − h(w₁, w₂)] + [z̄₁w₂ + z₂w₁ + conj(w₁ × w₂)].
Daraus folgen exakt die Kopien als reelle Formen bei θ = kπ/3 (H237), die Leck-Energie 42 sin² 3θ (H238), das S₃ aus Phase e^{2πi/3} und
Konjugation (H241), der Spin-Lift als Phase −i/2 und −3i/2 (H247) und die Nullteiler als Nullvektoren (H289). Messbar im Kern sind nur
geschlossene Phasensummen (Tripel; nachträglich auch Vierer). Für φ ist die vorab festgeschriebene Kandidatenmenge leer: Jede Richtung
trägt eine feste Phase, Nullstellen und Extrema liegen nur bei π/12, π/8, π/6 und um π/4 verschoben. φ bleibt Messzahl, OP3 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/komplexe_sprache_h290/Ergebnis_H290_Komplexe_Sprache.md)

**Erkundung H291, 29.11.2026 (k508, widerlegt nach Vorab-Regel; teils blind):** Für OP3 und OP4. Die Vermutung „im Kern messbar sind nur
Tripel- und Vierer-Summen der Phasen“ fällt. Richtig ist (exakt, alle 127 Teilmengen der sieben Richtungen): Sobald drei Felder nicht auf
einer Geraden liegen, ist genau das messbar, was die 24 diagonalen Automorphismen von 𝕊 (ℤ₃ × (ℤ₂)³) fest lassen; auf einer Geraden nur
die Tripel-Summe. Vierer-Summen sind Differenzen zweier Tripel-Summen, haben Ladung 0 und sind vom gemeinsamen Versatz φ unabhängig; am
Registerpunkt geben sie nur Vielfache von π/12. φ steht nur in Summen mit Ladung 3 oder 6. Der gemeinsame Versatz (H273) ist eine einzige
Phase von ℂ⁷ gegen den Kern (Umformulierung, keine Begründung). φ bleibt Messzahl; OP3 und OP4 bleiben offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierer_summen_h291/Ergebnis_H291_Vierer_Summen.md)

**Test H293, 29.11.2026 (k510, trägt teilweise; teils blind):** Für OP4 (Setzung SÂ). Nimmt man die Kantenströme als Kommutatoren der
Generationsfelder (H264) und prüft die Flavor-Algebra wie in H269 (i := 2G), dann gibt es die Darstellung genau bei δ = π/12 + n·π/6
(Rest² = cos² 6δ, exakt). Das Vorzeichen hängt nicht mehr an einer Händigkeit: Jede Lage der drei Generationen, die keine Gerade der
Fano-Ebene ist, gibt σ = +1 (1344 von 1344 Fällen, der Zweig der Daten), jede Gerade σ = −1 (336 von 336). Zwischenlagen haben keine Lösung.
Nummerierung der Kopien und Gegenalgebra bei festem G drehen das Vorzeichen nicht; δ → −δ und i := −2G drehen es. Damit ist SÂ, unter der
Setzung „eine Drehung“, gleichbedeutend mit „die Generationen stehen nicht auf einer Geraden“. Diese Lage ist nicht hergeleitet, und ihre
Verträglichkeit mit der Kern-Definition aus H242 ist nicht geprüft. Register unverändert, SÂ bleibt Setzung, OP4 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lage_generationen_h293/Ergebnis_H293_Lage_Generationen.md)

**Companion-Runde v4.10.0-r84 (30.11.2026):** Für OP4. Die Tests H298, H299 und H300 stehen als Schicht r84 im Companion (nur Quelle). Der Autor
hat den Strang „Grund für die Lage der Generationen“ angehalten: Drei Tests in Folge fanden keinen Grund. Die Lage „keine Gerade“ (gleichwertig zu SÂ)
bleibt gesetzt, das Register von v5.7.0 ist unverändert, OP4 bleibt offen.
[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r84_lage_bahn/README.md)

**Test H300, 30.11.2026 (k517, trägt teilweise; Auswahl der Lage blind):** Für OP4. Die drei Felder auf drei Richtungen (H293) und das
eine Feld mit drei Kopien-Phasen (H247) sind eine Bahn: U_k = τ^k U₀ mit τ = ψ∘g (ψ Phase e^{2πi/3}, g Automorphismus der Ordnung 3).
Der Massen-Operator 1 + (1/√2)(e^{Iδ*}τ + invers) hat das Spektrum des Zirkulanten; das Elektron sitzt auf der g-festen Richtung.
Die Zusammenführung wählt keine Lage (σ = ±1 je Lage wie H293); die Lage ist die Wahl von g. Der Umlauf-Strom erzeugt die Verschiebung
nicht, der Kandidat „Re-Sektor auf der Strom-Geraden“ besteht die Prüfgleichung nicht. SÂ bleibt Setzung, OP4 offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md)

**Test H299, 30.11.2026 (k516, trägt teilweise; volles Modell und starke Fassung blind):** Für OP4. Geprüft wurde die Paritäts-Forderung
aus H298 gegen Massen-Lesart (H247), N̂ (H173) und Kopplung. Als Symmetrie trägt sie nicht: Die Ablesungen sind linear in den Amplituden,
die gemeinsame Parität gibt das Spiegelspektrum (m₂/m₃ = 0,525), R = 0,0533 (51σ) und sin²θ₁₃ = 0,65. Berichtigung zu H298: Die Umeichung
der Mischungsmatrix braucht nur die geraden Muster, die in jeder Lage Automorphismen sind; die Lesart als Grund für die Lage fällt.
Ohne Gerade legt die Algebra keines der drei Vorzeichen der Massen-Lesart fest, auf der Geraden eines. Das Wörterbuch aus H265 entsteht
als Kernzahl nur mit dem Re-Sektor auf der Strom-Geraden; x_ν = 2φ ist widerlegt. SÂ bleibt Setzung, OP4 offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/paritaet_massen_h299/Ergebnis_H299_Paritaet_Massen.md)

**Test H298, 29.11.2026 (k515, trägt teilweise; allgemeine Lage blind, Paritäts-Satz nicht blind):** Für OP4. Gesucht war ein Grund für die
Lage „keine Gerade“ aus H293/H295. Die Prüfgleichung erzwingt orthonormale Richtungen (600 von 600 Suchläufen; bisher gesetzt) und lässt
nur „keine Gerade“ und „Gerade“ übrig. Die Lage „keine Gerade“ ist exakt gleichwertig zu: Jede Generation hat ihr eigenes Vorzeichen frei
(Einzel-Paritäten sind Automorphismen); im Kern steht kein Wort mit ungerader Felderzahl; Summenfeld mal Summenstrom ist null. Abschluss
spricht dagegen für die Gerade (Oktonion-Algebra aus Kern, Feldern und Strömen, Kernterm dritter Ordnung). Der Bestand entscheidet nicht:
Die Forderung „Vorzeichen jeder Generation ist Konvention“ wählt die Lage eindeutig, ist aber neu und nicht hergeleitet. Register
unverändert, SÂ bleibt Setzung, OP4 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lage_grund_h298/Ergebnis_H298_Lage_Grund.md)

**Test H295, 29.11.2026 (k512, trägt im Sinn von verträglich; überwiegend nicht blind):** Für OP4. Geprüft wurde die Lage „keine Gerade“ aus
H293 gegen den Bestand. Bei einem ℂ-linearen Wörterbuch (dasselbe i für Brannen-Phase und Flavor-Algebra) ist das Vorzeichen unabhängig von
L(e₈) oder R(e₈); die Wahl i := −2G aus H293 war ein antilineares Wörterbuch. Die Bijektion Ort → Kopie (H265) hat keinen Einfluss. Die alte
Kern-Definition (H242) gilt für die Ströme in der Form K_aK_b = ℓ·exp(6δ·2G)K_c; die Kern-Gerade ist die Gerade der Ströme, die
Generationen stehen in ihrem Komplement, und dessen vierte Richtung kann nicht als vierte Generation eintreten. Damit ist SÂ gleichbedeutend
mit einer einzigen geometrischen Angabe, der Lage. Sie ist verträglich, aber nicht hergeleitet. Register unverändert, OP4 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lage_vertraeglich_h295/Ergebnis_H295_Lage_Vertraeglich.md)

**Test H292, 29.11.2026 (k509, widerlegt; Kandidaten blind, Sätze nicht blind):** Für OP3. Idee des Autors: Der Kern sitzt nur mit einer
gewissen Wahrscheinlichkeit bei 45° und sonst daneben, vielleicht mit β_sym als Wahrscheinlichkeit. Symmetrische Streuung erzeugt kein φ.
Koide begrenzt die Streuung des Kerns auf 0,32° (Überlagerung) oder 0,08° (Mischung); der Versatz der Richtung beträgt 2,27°. Eine
einseitige Verschiebung, die die Richtung mitnimmt, verletzt Koide um 1700 bis 12 500 σ. Unter 5984 festgeschriebenen Verteilungen
(Lagen und Gewichte aus G, ℤ₃, HS-Stufen, Spinor-Hälfte, Zählregel, β_sym) gibt es keinen Treffer und keinen nahen Kandidaten.
φ bleibt Messzahl, OP3 bleibt offen. Notwendige Bedingung für später: eine reine Richtungsdrehung, die den Kern bei 45° lässt.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_streuung_h292/Ergebnis_H292_Kern_Streuung.md)

**Test H294, 29.11.2026 (k511, widerlegt; Kandidaten blind, Sätze nicht blind):** Für OP3. Umgekehrte Variante zu H292: Der Kern bleibt
scharf, die Richtungsphase ist gemischt. Das Feldmittel verletzt Koide (höchstens 0,32° zwischen zwei Phasen). Als Mischung der Massen
gibt es keinen Treffer, und nachträglich exakt: Jede Phase mit |δ| < π/12 ist ein Eckpunkt der Menge aller Mischungen; das Spektrum der
geladenen Leptonen lässt sich durch keine Verteilung der Richtungsphase darstellen. Die normierte Überlagerung ist eine Drehung mit
freiem Gewicht; unter 1656 Kandidaten (auch β_sym als Wahrscheinlichkeit) kein Treffer. Kern und Richtung sind scharf, φ ist ein fester
Drehwinkel. φ bleibt Messzahl, OP3 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/richtung_mischung_h294/Ergebnis_H294_Richtung_Mischung.md)

**Test H236, 28.11.2026 (k451):** Für OP3. Doppelzählung geklärt: φ trägt den Lepton-Versatz, q (H167) ist nur das Vorzeichen der Zweigwahl (2σ-Bereich q ∈ [−0,029; 0]); kein Urteil aus H221–H235 kippt, H227-Vorhersagen unverändert — trägt. OP3 offen; `notes/research/hilbert_shift_felder_2026_11_24/doppelzaehlung_h236/`.

**Test H235, 28.11.2026 (k450):** Für OP3. Casimir-Verdrehung mit Zählgewichten (Im 2, Re 1) bricht den Sektortausch, aber ein reiner φ-Term lässt x_ν,pred = 0,0630 (+9,2σ) unverändert, und x ist nur lokal stabil — widerlegt. Nachträglich: q-Fit (H167) und φ tragen den Versatz im H225-Modell doppelt. OP3 offen; `notes/research/hilbert_shift_felder_2026_11_24/casimir_verdrehung_h235/`.

**Test H234, 28.11.2026 (k448):** Für OP3. Gemeinsame Feinstufe (Grob/Fein): φ, β_sym − ½, D/B − 1 und x_ν − x folgen nicht aus einer Zahl ε (ε = φ: β − ½ 36σ daneben; freies ε nur Zufallsniveau, p = 0,74) — widerlegt. OP3 offen; `notes/research/hilbert_shift_felder_2026_11_24/feinstufe_h234/`.

**Test H233, 28.11.2026 (k447):** Für OP3 (F18). Einrastung auf 8 Stellungen mit Halbierung bis 8 Bit: Baumwerte sind Stellungen, φ liegt 392σ neben dem nächsten Gitterpunkt, kein Rastfehler-Kandidat trifft; Mischungswinkel-Treffer = Zufall (P = 0,22) — widerlegt. OP3 offen; `notes/research/hilbert_shift_felder_2026_11_24/einrastung_f18_h233/`.

**Test H232, 28.11.2026 (k446):** Für OP3. Rückwärtssuche nach dem Brecher des Sektortauschs: An jedem Gleichgewicht ist φ der Mittelwert der beiden Sektor-Versätze (exakt). Ein symmetrischer Term q cos 3δ + r cos 6δ macht x höchstens zu einem lokalen Minimum (nie global), mit q = −0,0852 liegt x_ν 22,8σ daneben; ein Ladungsterm der Größe α reicht nicht — widerlegt. OP3 offen; `notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts_brecher_h232/`.

**Test H231, 28.11.2026 (k445):** Für OP3. Expansion als Uhr (Hubble-Reibung, Idee des Autors): φ friert nur beim Startwert ein oder läuft ins Minimum π/8; nur m = 0,97 H₀ gibt heute x, mit einer Drift der Elektronmasse von 2,7·10⁻¹⁰ pro Jahr (10⁶-fach über der Atomuhr-Grenze) — widerlegt. φ bleibt Anfangsbedingung oder braucht einen echten Tauschbrecher; OP3 offen.

**Test H230, 28.11.2026 (k444):** Für OP3. Symmetriepunkt π/8 (und 0) in den Materie-Frame übertragen: keine Frame-Abbildung (Masken auf das Spektrum, Aberration, Kontraktion; ε₀ und 2ε₀) trifft φ, kleinstes Bild 0,116 — widerlegt und abgehakt. φ braucht einen echten Brecher des Sektortauschs; OP3 offen.

**Test H229, 28.11.2026 (k443):** Für OP3. J bei Ordnung 6 auf Probe gelockert (volles N², λ ≥ 0): Zweigwahl folgt aus Stabilität, aber die Minima der Vakuumenergie liegen nur bei π/12, π/6 oder π/8, und ohne Drehung bleibt der Im-Zweig unverschoben — für φ widerlegt. φ bleibt Messzahl, OP3 offen.

**Test H228, 28.11.2026 (k442):** Für OP3. φ als Asymptote widerlegt: kein anziehender Fixpunkt einfacher Winkelschleifen (Länge ≤ 5, 111 110 Wörter) im 2σ-Fenster, nächster 27σ; auf dem Gradientenfluss von 0 nach π/8 liegt φ bei t/τ = 0,1321, keine natürliche Uhr trifft (nächste ⅛, 2650σ). φ bleibt Messzahl, OP3 offen.

**Test H227, 28.11.2026 (k441):** Für OP3. Bilanz der Leptonenmassen: drei Zahlen (φ, μ_e, μ_ν) tragen sechs Massen; Koide 0,43σ, Neutrino-R 1,80σ; festgeschrieben Σm = 59,30 ± 0,24 meV, m_β = 8,87 meV, m_ββ 1,3–4,0 meV. Das Skalenverhältnis ist frei. OP3 offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/massen_bilanz_h227/Ergebnis_H227_Massen_Bilanz.md).

**Test H226, 28.11.2026 (k440):** Für OP3. Kein einfacher tauschbrechender Term legt φ auf den Messwert: Der Konjugationsterm nur im geladenen Sektor gibt höchstens ein lokales Minimum bei x und sagt angepasst x_ν = 0,495 voraus (212σ); ungleiche Stärken wirken nicht. φ bleibt gemessen. OP3 offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/tauschbruch_phi_h226/Ergebnis_H226_Tauschbruch_phi.md).

**Test H225, 28.11.2026 (k439):** Für OP3. φ als dynamischer Modulus: Die minimale gemeinsame Vakuumenergie beider Lepton-Sektoren legt φ auf π/8 (bzw. 7π/24), nicht auf den Messwert 0,0396. Grund ist der exakte Tausch der Sektorpotentiale; π/8 gäbe beiden Sektoren dasselbe Spektrum. φ bleibt gemessen; ein dynamischer Wert bräuchte einen Term, der die Sektoren unterscheidet. OP3 offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/modulus_phi_h225/Ergebnis_H225_Modulus_phi.md).

**Test H224, 28.11.2026 (k438):** Für OP3. Das Vorzeichen des Zweigwahl-Terms ist auf Wahl des Autors gesetzt. Der Wert des gemeinsamen Drehwinkels φ ist keine Wigner-Drehung der Frame-Boosts (48 Kandidaten, nächster 118σ daneben). φ bleibt die eine gemessene Zahl des Lepton-Bildes. OP3 offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/wigner_drehung_h224/Ergebnis_H224_Wigner_Drehung.md).

**Test H223, 28.11.2026 (k437):** Für OP3. Kein natürlicher Elternterm (Quadrat einer kubischen Invariante) bindet unter J das Vorzeichen des Zweigwahl-Terms; die natürlichen geben das falsche oder keines. Das Daten-Vorzeichen steckt im J-verbotenen Teil von N². Widerlegt; das Vorzeichen bleibt gesetzt, oder J gilt bei Ordnung 6 nicht. OP3, OP4 offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/elternterm_vorzeichen_h223/Ergebnis_H223_Elternterm_Vorzeichen.md).

**Erkundung k436, 28.11.2026 (nicht blind):** Für OP3. Das Vorzeichen des Zweigwahl-Terms aus H222 folgt weder aus J noch aus Stabilität; N² ist unter J verboten, und die J-erlaubte Ordnung 6 ist für beide Vorzeichen gleich beschränkt. Es bleibt eine Setzung, bis die Feldgleichung es liefert. [Erkundung](../notes/research/hilbert_shift_felder_2026_11_24/vorzeichen_kubisch_k436/Erkundung_k436_Vorzeichen_kubisch.md).

**Test H222, 28.11.2026 (k435):** Für OP3 (Lepton-Massen), Fortsetzung von H221. Die doppelte Entartung nach der gemeinsamen Drehung wird ohne Skala aufgelöst: Das Vorzeichen der kubischen Spektralinvariante cos 3δ (bis auf Konstanten die Determinante der Wurzelmatrix) wählt in beiden Sektoren mit demselben Vorzeichen den Zweig der Daten; der verworfene neutrale Zweig läge 51σ neben R. Trägt. Gesetzt bleiben das Vorzeichen und der Drehwinkel selbst; ein Vorzeichen aus der Feldgleichung ist nicht gezeigt. OP3, OP4, OP5 bleiben offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/zweigwahl_skalenfrei_h222/Ergebnis_H222_Zweigwahl_skalenfrei.md).

**Test H221, 28.11.2026 (k434):** Für OP3 (Lepton-Massen) und die offene Frage nach einer Skala aus der Wirkung. Der neutrale Sektor trennt die beiden Wege aus H167, das Elektron zu heben: Mit gleichen dimensionslosen Koeffizienten in beiden Sektoren gibt der skalenfreie Konjugationsterm dem neutralen Sektor keinen Versatz (23σ) und der Term sechster Ordnung mit Sektorskala das 1,59-Fache (9σ). Eine gemeinsame Drehung des Mischungswinkels gibt beiden exakt denselben Versatz, ohne Skala. Lesart: Der gemeinsame Versatz ist ein Winkel, keine Skala; das spricht in diesem Aufbau für skalenfrei. Offen: der Wert des Winkels und eine Zweigwahl ohne Skala. Python + Wolfram einig. OP3, OP4, OP5 bleiben offen.

**Test H215, 28.11.2026 (k428):** Für OP1, Stabilitätstest des Coprozessor-Plans als Rückwärtssuche. Keine kurze Verkettung von Operationen des Rahmens (HC-Schleife, Quadrat/Wurzel, Komplement, Boost-Addition, halbe Rapidität, 1/γ, Doppelwinkel, 2^(1−γ); 66 429 Schleifen der Länge ≤ 5) hat β_sym als exakt anziehenden Fixpunkt. Im 2σ-Fenster liegen nur drei Schleifen, weniger als bei 89,5 % der Zufallskontrollen. Nachträglich: β_sym ist fast ein abstoßender Fixpunkt von 2^(1−γ) (die Nähe aus k396). **Widerlegt**; Stabilität erklärt β_sym nicht. OP1 bleibt offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/stabilitaet_rueckwaerts_h215/Ergebnis_H215_Stabilitaet_Rueckwaertssuche.md).

**Tests H216–H218, 28.11.2026 (k429–k431):** Folgetests zu H215. Umkehrschleifen (H216): kein exakter Treffer. Der formale Überschuss im Fenster (240 Wörter) kommt nachträglich besehen fast ganz aus Abwandlungen von 2^(1−γ) mit dessen bekanntem Fixpunkt 1,6·10⁻⁴ neben β_sym; ohne sie ist β_sym unauffällig. Flächenvarianten (H217): Die Suche wählt die Casimir-Fläche nicht, nur j + ½ (1/√3) hat exakte Treffer, weil γ = 2 eine geschlossene Form ist. χ und Λ (H218): keine Schleife und kein Zielwert ohne neue Setzung. OP1 bleibt offen, die Casimir-Fläche bleibt Postulat. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/stabilitaet_folgetests_h216_h218/README.md).

**Test H219, 28.11.2026 (k432):** Endzahlen-Suche. Wer nur die Zielzahl vorgibt und aus 1, 2, 3, π, ln 2 bis zur Größe 9 sucht, trifft β_sym und 16 Messgrößen nicht früher als gleich genaue Zufallszahlen (kein p < 0,05). β_sym braucht 6 Bausteine (1/π + (ln 2)⁴), die Kontrollen 5. **Widerlegt**; eine Formel für β_sym muss aus einer Herleitung kommen, nicht aus einer Suche. OP1 bleibt offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/endzahlen_suche_h219/Ergebnis_H219_Endzahlen_Suche.md).

**Test H220, 28.11.2026 (k433):** Zweite Endzahlen-Suche, nur mit strukturellen Bausteinen (Dimensionen, Casimir-Flächen, ⅔, γ_L). Die Tiefe wurde so gewählt, dass ein Treffer aussagekräftig wäre. Für m_e/m_μ, m_μ/m_τ, sin²θ_W und α_em⁻¹ gibt es keinen Treffer: **widerlegt**. β_sym war kein Ziel, weil γ_L als Baustein drin ist. OP1 bleibt offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/endzahlen_struktur_h220/Ergebnis_H220_Endzahlen_Struktur.md).


**Fehlerkorridor und Lorentz-Lesart, H271 (29.11.2026, trägt teilweise, nicht blind):** m_W (PDG 2026) lässt nur β ∈ [0,549074; 0,549784] zu (2σ, ±0,06 %). Darin liegen β_sym aus dem Zählpostulat (−0,13σ), 2^(1−γ_L) (−1,47σ, nur 2σ), der Fixpunkt β = 2^(1−γ(β)) (−0,62σ) und artanh ½ = ½ ln 3 = 0,549306 (−0,68σ): die Rapidität von v = c/2, bei uns als Geschwindigkeit gelesen (Abbildung der Maske H45, eine Stufe höher; gleichwertig e^(2β) = 3). γ_L = cosh 2η ist schon der Lorentzfaktor des Doppelboosts β ⊕ β. Zufallsbasis: p = 3,5 % in der kleinsten Grammatik (20 Ausdrücke aus ½), 8–23 % in den nächstgrößeren, 11 % für verschachtelte Boosts bis Tiefe 3. Alle anderen Frame-, Boost- und Versatzbilder von ½ (tanh, ⊕, γ(½), Doppler, arctan im Dual-Frame, Versatz φ) verfehlen weit. Die Lesart „Rapidität als Geschwindigkeit gemessen“ ist gesetzt, der Wert nachträglich gefunden, und mit dem Zählpostulat zusammen überbestimmt (Abstand 1,8·10⁻⁴). Festgeschrieben: m_W = 80,3572 GeV (½ ln 3) gegen 80,3615 GeV (Zählpostulat), Abstand 4,3 MeV, durch eine künftige m_W-Messung trennbar. OP1 offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/beta_lorentz_h271/Ergebnis_H271_Beta_sym_Lorentz.md).

**Auseinanderdriftende Sektoren, H273 (29.11.2026, trägt, führende Ordnung q → 0⁻ nach H236, Endpunkte nicht blind):** Für OP3. Mit eigenem Drehwinkel je Lepton-Sektor laufen die Winkel zu π/12 (Im) und π/6 (Re) auseinander; der Mittelwert ist genau π/8, beide Spektren werden gleich und entartet (δ = 0). π/8 ist bei freiem Abstand kein Gleichgewicht, der gemeinsame Versatz (H168) ist eine Setzung. Am Datenpunkt zieht die Vakuumenergie am Re-Winkel 1,6-mal stärker. Heute: Im-Drift durch Atomuhren < 2·10⁻¹⁸ pro Jahr, Re-Drift 10⁷-mal freier (Kosmologie bei festem Δm²₃₁; bei fester Skala nur Labor, dann JUNO-prüfbar). Rapiditäts-Lesart aus H271: Grenze v = tanh 1, dort m_W = m_Z. Neue offene Frage: Was bindet die Sektoren? OP3 offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/sektor_drift_h273/Ergebnis_H273_Sektor_Drift.md).

**Lichtlinie als Spinorband, H349 (02.12.2026; trägt teilweise, teilweise nicht blind):** Die an den Enden verklebte x³-Lichtlinie wird mit J
als Dualitätsdrehung ein Spinorband (−1 nach zwei Umläufen); eine gedrehte Spiegelwand darauf bindet nur K·S = π/2 + nπ, keine Länge im Bestand
gibt K = 2 (k576, Gegenprobe k576b). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/spinorband_kubisch_h349/Ergebnis_H349_Spinorband_Kubisch.md)

**Lichtlinie auf dem Ring als Hopf-Faser, H352 (02.12.2026, trägt teilweise):** Auf dem zum Ring gebogenen Zwei-Sonden-Bild wird die x³-Lichtlinie mit
Verdrehung 230,48° eine (1,1)-Kurve; ihre Kopien sind paarweise einmal verschlungen (topologisch eine Hopf-Schicht, gewählte Verdrehung). Das Loch der
Konstruktion (Spalt ε) ist nicht die Hopf-Lücke β_sym ↔ 1/√3: 0 Treffer, die Lücke bleibt eine Zählgröße. OP1 offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/hopf_ring_h352/Ergebnis_H352_Hopf_Ring.md)

**Hopf-Schicht und β_sym, H353 (02.12.2026, trägt teilweise):** Die Lichtlinie aus H352 legt die Hopf-Schicht (β_sym = sin χ) nicht fest; π/β_sym ≈ Ganghöhe
2π/ln 3 ist dieselbe Nähe wie β_sym ≈ ½ ln 3 (H271), ohne Grund im Bestand. OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/hopf_schicht_h353/Ergebnis_H353_Hopf_Schicht.md)

**Drehregel um den Ring, H354 (02.12.2026, widerlegt):** Der Kandidat 1/β = 2 − arctan(3/√2)/(2π) aus k581 hält nur längs der Seele des Rings; längs der
Bogenlänge der Lichtlinie gibt dieselbe Regel β = 0,6758. OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/drehung_ring_h354/Ergebnis_H354_Drehung_um_den_Ring.md)

## OP2: Dirac-Operator auf dem antisymmetrischen Sektor

**Rapidität aus der Wand, H275 (29.11.2026, trägt teilweise, überwiegend nicht blind):** Geprüft wurde, ob die Kopplung von innerem und äußerem Feld (Wand aus k449, Wand je Stufe aus k452, Casimir-Spalt) die Lorentz-Lesart aus H271 begründet. Hergeleitet ist die Additivität: Die Wandgleichung φ′ = (1−φ²)/w ist die Boost-Gleichung, die Tiefe in der Wand ist eine Rapidität, und gestapelte Wände ohne Zwischenphase addieren ihre η = ½ ln(k₁/k₂) bei Reflexion r = tanh η. Der Casimir-Spalt hängt nur vom Produkt der Reflexionen ab und trägt nichts bei. Im Bestand gilt bereits 1/γ_L = tanh(−ln β); der glatte Fall (b = ½, β = 1/√3) ist eine Wand 3 : 1 mit η = ½ ln 3. Nicht hergeleitet ist die Richtung: β_sym ist im Modell ein Amplitudenverhältnis, und als solches gibt die Wand nur ½ oder 1/√3 (beide weit außerhalb). Dass wir die Tiefe η selbst ablesen, verlangt die neue Setzung „innerer Feldwert = Lage in der äußeren Wand, in Wandbreiten“. Das Zählpostulat erreicht der Mechanismus nicht; ½ ln 3 bleibt Alternativlesart (m_W 80,3572 gegen 80,3615 GeV). OP1 bleibt offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rapiditaet_wand_h275/Ergebnis_H275_Rapiditaet_aus_Wand.md)

**Feldregel und Null-Einheit, H276 (29.11.2026, trägt teilweise, überwiegend nicht blind):** Geprüft wurde, ob die Setzung aus H275 aus der Feldregel ψ′ = u w ψ folgt. An einer Spiegelwand (j² = +1) gibt die Regel tanh der Tiefe, an einer Verdrehung tan; der Wechsel zwischen den Basen (1, j) und ½(1 ± j) ist die bisher gesetzte Regel x = (1−b)/(1+b). Sind Spiegel und Verdrehung gleich stark, ist u² = 0 und das Verhältnis exakt gleich der Tiefe; solche Null-Einheiten gibt es genau bei mindestens zwei Wänden mit mindestens einem Spiegel. Die Lorentz-Lesart aus H271 ist damit der Fall u² = 0 mit Spiegel-Lesart ½ (gleichwertig tanh β_sym = ½). Dass dieser Fall für den Materie-Frame gilt, ist im Bestand nicht ausgezeichnet und bleibt gesetzt; die Daten verlangen die Gleichheit auf besser als ein Prozent (q² ∈ [−0,0086; +0,0042], Zählpostulat bei −0,0018). OP1 bleibt offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/null_fluss_h276/Ergebnis_H276_Feldregel_Lage_in_der_Wand.md)

**Kein Grund für u² = 0, H277 (29.11.2026, widerlegt, überwiegend nicht blind):** Gesucht war ein Grund für die verbleibende Setzung aus H276.
Der Erzeuger an der Wand zerfällt in Hinweg und Rückweg, u = A n₊ + B n₋ mit u² = −AB; u² = 0 heißt also: Wand ohne Rückweg. Stabilität gibt nur
AB ≥ 0, Selbstdualität liegt bei √2 − 1, Dephasierung friert den Fluss ein. Die Frame-Gleichberechtigung (Tausch der Seiten) und die Erhaltung der
Intensität verlangen dagegen |A| = |B| (Spiegel oder Verdrehung). Im Bestand gibt es damit keinen Grund; die Lesart ½ ln 3 braucht eine eigene,
symmetriebrechende Annahme. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/einbahn_h277/Ergebnis_H277_Grund_fuer_Null_Einheit.md)

**G und die Wand ohne Rückweg, H278 (29.11.2026, trägt teilweise, überwiegend nicht blind):** Geprüft wurde, ob die Links-Asymmetrie des
Kopienwechsel-Erzeugers G (H267) die Seiten der Wand unterscheidet. Als Verdrehung (e₈² = −1) tut G das nicht. An einer Spiegelwand hat G die
Eigenwerte ∓3/2 auf den Seiten und ∓½ auf Hinweg und Rückweg; die Einbahn-Richtungen sind genau seine Eigenrichtungen. G erhält aber u² und
erzwingt B = 0 nicht. Die Übertragung von G auf eine Spiegelwand ist gesetzt. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/einbahn_g_h278/Ergebnis_H278_G_Asymmetrie_Einbahn.md)

**Gekräuselte Spiegelwand, H280 (29.11.2026, trägt teilweise, teilweise nicht blind):** Dreht sich die Spiegelrichtung der Wand gleichmäßig
mit der Rate K, so wirkt das wie eine Verdrehung der Stärke K/2, und u² = 1 − K²/4 verschwindet genau bei K = 2. Eine Kräuselung ohne Drehsinn
(sinusförmig, zufällig oder quer zur Wand) schwächt den Spiegel nur und führt von der Lesart ½ ln 3 weg. Im Bestand legt nichts K fest; K = 2
ist die Setzung aus H276 in anderer Gestalt. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kraeuselwand_h280/Ergebnis_H280_Gekraeuselte_Spiegelwand.md)

**Sektortausch und Seitentausch, H281 (29.11.2026, trägt teilweise, überwiegend nicht blind):** Liest man die Kopplungen der beiden
Lepton-Sektoren als ein Element der Wandalgebra, so ist der Sektortausch eine Operation der Wand. Als Seiten gelesen ist er ein Seitentausch,
aber der Datenpunkt liegt dann weit von der Wand ohne Rückweg. Mit dem Im-Sektor als Verdrehung und dem Re-Sektor als Spiegel ist die
Sektorstruktur dieselbe Aussage wie „Spiegel und Verdrehung gleich stark“, und φ ist der Rest (K = 2 cos 2φ). Die Lesart der Tiefe ½ ln 3 liegt
dann je nach Normierung knapp außerhalb (0,548961) oder innerhalb (0,549220) des Fensters. Das zählt nach dem Kriterium nicht. G würde die
Sektoren im Verhältnis −3 : 1 auseinanderdrehen. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/sektor_seite_h281/Ergebnis_H281_Sektortausch_und_Seitentausch.md)

**Lesart bei u² ≠ 0, H282 (29.11.2026, widerlegt, überwiegend nicht blind):** Die zwei Zahlen aus H281 gehören zu zwei verschiedenen Auslesen
(vom Lichtpunkt P aus wie in H276, von einer Seite aus wie in H277), nicht zu zwei Normierungen. Mit einer Auslese, die ohne Blick auf φ
feststeht, liegt die Zuordnung „Im = Verdrehung, Re = Spiegel“ beim gemessenen φ außerhalb des 2σ-Fensters der W-Masse: von P aus bei
β = 0,548959 (−2,6σ), von der Seite aus bei 0,5375. Die Lesart im Fenster verlangt Seiten, die sich mit φ mitdrehen. Die Struktur aus H281
bleibt stehen; das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/normierung_lesart_h282/Ergebnis_H282_Normierung_der_Lesart.md)

**Grund für K = 2, H284 (29.11.2026, trägt teilweise, überwiegend nicht blind):** Im Bestand bindet nichts die Drehrate der gekräuselten Wand
an die Spiegelstärke. Windungszahl und die zwei Routen aus r70.2(d) scheitern; Stationarität und Selbstkonsistenz mit G sind Umformulierungen
von u² = 0. K = 2m ist aber der Rand zwischen exponentiellem und beschränktem Fluss: Verlangt man die kleinste Verdrehung ohne exponentielles
Wachstum, so liegt das Minimum für eine lange Kreis-Wendel exakt bei K = 2m, mit Knick und ohne Feinabstimmung. Das Minimalprinzip ist neu,
und bei der Wandtiefe ½ ln 3 allein greift es nicht. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/k_gleich_2_h284/Ergebnis_H284_Grund_fuer_K_gleich_2.md)

**Routen auf der Höhenlinie, H285 (29.11.2026, trägt teilweise, überwiegend nicht blind):** Auf der Höhenlinie des Zustands wirken Schub und
Dualitätsdrehung aus r70.2(d) als die zwei Möbius-Gruppen, deren Erzeuger mit der Dehnung die Wandalgebra bilden. Der Null-Fluss (K = 2) ist
dort der Fluss mit gleich gewichteten Routen. Das berichtigt H284: Die Routen vertauschen nur im Feldraum; auf der Höhenlinie sind sie die
Einheiten k und i der Wand. Bei der Tiefe ½ ln 3 gibt es keine scharfe Bedingung (aus den Frames nur B/A > −0,3018), und das gleiche Gewicht
folgt weder aus Casimir-Energie noch aus G noch aus der Zählregel. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rand_der_stabilitaet_h285/Ergebnis_H285_Rand_der_Stabilitaet_Hoehenlinie.md)

**Strömungslehre an der Wand, H286 (29.11.2026, trägt teilweise, überwiegend nicht blind):** Als ebene, volumentreue Strömung gelesen ist die
Wandalgebra die Algebra der Geschwindigkeitsgradienten: Drehung = Wirbel, Schub und Spiegel = Verzerrung, Q = −u². K = 2 ist die einfache
Scherströmung. Sie stellt sich ohne Feinabstimmung ein, wenn die Strömung an einer Wand haftet (Satz) oder auf den Rand der Stabilität
relaxiert (Modell: u² = ν² unabhängig von den übrigen Parametern; der Rand ist das Rayleigh-Kriterium). Zähigkeit, Antrieb und Dämpfung stehen
nicht im Bestand; Beltrami und Kelvin-Helmholtz tragen nicht. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/stroemungslehre_h286/Ergebnis_H286_Stroemungslehre.md)

**Haftung als Nullteiler, H287 (29.11.2026, trägt teilweise, teils blind):** Bis drei Wände sind „der Erzeuger hat einen Kern“, u² = 0 und
Scherung in allen Vorzeichenmustern dasselbe und verlangen eine Spiegelwand. Die Nullteiler der Sedenionen sind dagegen Drehungen mit
ruhendem Unterraum (schon H277). Neu und blind: Der Durchgang L_x L_y durch zwei Wände mit x·y = 0 ist für alle 336 Paare nilpotent
(Exponent 3) und gleich dem negativen Assoziator, also das Leck als Abbildung. Der Bestand gibt weder einen Nullteiler noch diesen Durchgang
als Wand zu M vor; er minimiert die Leck-Energie (H238). Die Bilanz der Setzungen H284 bis H287 steht in der Notiz. Das Register bleibt beim
Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/nullteiler_haftung_h287/Ergebnis_H287_Nullteiler_Haftung.md)

**Herkunft der Eingabe ½, H288 (29.11.2026, trägt teilweise, Turm blind):** Die ½ der Spiegel-Lesart ist das Gewicht des Spin-Lifts
G = −L(e₈)(½ + J): In der Ebene (1, J) hat ½ + J genau die Rapidität ½ ln 3, und die Ladungen von Kern und Richtungen stehen 3 : 1. Das
Gewicht folgt in allen 28 nicht assoziativen Wandmustern eindeutig, auch an Spiegelwänden. Nachträglich: −G² = 2C + ¼, also |G| = j + ½.
Nicht im Bestand steht, dass die Wand zu M diese Rapidität trägt; das ist gleichwertig zur Fläche j + ½ statt der Casimir-Fläche im
Zählpostulat und bleibt gesetzt, ebenso u² = 0. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/eingabe_halb_h288/Ergebnis_H288_Eingabe_Halb.md)

**Frames als elektrisch bzw. magnetisch dominante Felder, H296 (29.11.2026, trägt teilweise, überwiegend nicht blind):** Idee des Autors.
In der Lesart mit der Achse b_S (in r70 offen gelassen) ist R das reine E-Feld, P das Nullfeld, T magnetisch dominiert, und M sieht exakt
|B|/|E| = β_sym; die Portgewichte sind die Energieanteile von E und B. R und M haben dieselben Invarianten (ein Zustand, zwei Beobachter),
deshalb legt keine Invariante β_sym fest. Der Feldtensor ist ein Erzeuger der Wandalgebra (E Schub, B Drehung, u² = ¼(E² − B²)), und
u² = 0 heißt „der Übergang wird vom Feld des Lichtpunkts erzeugt“: eine weitere Umbenennung der Setzung, kein Grund. Kein anderer Kandidat
der festen Liste liegt im Fenster der W-Masse. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/frames_e_b_h296/Ergebnis_H296_Frames_E_B.md)

**Die Zwei in K = 2 aus dem HC, H311 (30.11.2026, trägt teilweise, Schleifen blind):** Idee des Autors. Der HC ist ein Projektor und teilt
deshalb ½ : ½; ein Erzeuger, der nur in eine Richtung über ihn führt, enthält Verdrehung und Spiegel zu gleichen Teilen, also K = 2 (ab drei
Wänden nur bei gleich großen Hälften, nicht beim Kern-Kompensator). Die HC-Runde aus k395 hat ihren aperiodischen Grenzfall genau bei
gleicher Teilung, und die Schleife L3 steht beim scharfen HC von sich aus dort, aber zum Eigenwert null: Es summiert sich kein Verhältnis
längs der Tiefe auf. Gesetzt bleibt die Einseitigkeit. OP1 selbst (Zählpostulat) braucht u² = 0 nicht; nur die Lesart ½ ln 3 braucht es.
Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_zwei_haelften_h311/Ergebnis_H311_HC_Zwei_Haelften.md)

**Einseitigkeit am HC und Lichtanteil, H312 (30.11.2026, widerlegt, Muster und Zahlen blind):** Frage und Kandidat des Autors. Im Bestand
läuft der Übergang über den HC in beide Richtungen: kohärent gleich stark, in Gewichten Rückweg zu Hinweg wie das Portgewicht x (0,3018
für M); einseitig ist nur der Netto-Strom, den der Austausch schließt. Die beiden Einbahn-Richtungen sind die zwei Nullfelder (s = 0), die
längs der HC-Achse gegeneinander laufen. Einseitig ⇒ s = 0 gilt in allen 14 Mustern, die Umkehrung nur bei zwei Wänden; ab drei Wänden
gibt es Null-Elemente mit beiden Anteilen, für die das Verhältnis ebenfalls gleich der Tiefe ist. Die Lesart ½ ln 3 braucht also s = 0 und
nicht die Einseitigkeit. Der schwache, wiederholte HC gibt eine Null nur am eingestellten Punkt und nicht längs n₊. Gesetzt bleibt s = 0
an der Wand zu M. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_einbahn_lichtanteil_h312/Ergebnis_H312_HC_Einbahn_Lichtanteil.md)

**Rückweg des Bestands als eigene Lesart, H313 (30.11.2026, widerlegt, Zahlen blind):** Setzt man den Rückweg einer Runde des Bestands
(Rückweg zu Hinweg wie x) als Rückweg der Wand zu M ein, so geben die vier Kandidaten ±x und ±√x Zahlen zwischen 0,519 und 0,584 und keine
im Fenster der W-Masse. B/A = −x ist der Rand, an dem der Fluss bei T endet. Die Daten erlauben höchstens 0,9 % Rückweg, die Runde hat
30 %. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckweg_lesart_h313/Ergebnis_H313_Rueckweg_Lesart.md)

**Zählpostulat als Wand mit kleiner Gegenwelle, H314 (30.11.2026, trägt teilweise nach der Regel, keine Herleitung):** Bei der Tiefe
½ ln 3 entspricht das Zählpostulat einer Gegenwelle B/A = +0,0018005. Diese Zahl folgt nicht aus der Zählregel: Mit glatter Fläche wäre
sie +0,478, und sie geht erst beim Abzug λ₀ = 1,002954 durch null. Ein Katalogwert, (1/γ_L − ½)·(p₁ − ½), trifft auf 0,94 %, ist aber
keine Gleichheit und nach der Kontrolle als Zufall verträglich. Die Notiz enthält die Bilanz H311 bis H314; empfohlen wird, den Strang
anzuhalten. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zaehlpostulat_gegenwelle_h314/Ergebnis_H314_Zaehlpostulat_Gegenwelle.md)

**Zahlentreffer aus H314 geprüft, H315 (30.11.2026, widerlegt):** Der Katalogwert (1/γ_L − ½)·(p₁ − ½) begleitet die Gegenwelle des
Zählpostulats nicht. Ein Prozent Abstand von der Casimir-Fläche verschiebt die Gegenwelle um das Mehrfache und dreht ihr Vorzeichen,
der Katalogwert bleibt fast stehen (Steigungsverhältnis −0,007). Ein Treffer gleicher Güte kommt bei 9,3 % beliebiger Ziele vor. Der
Treffer wird nicht weitergeführt; OP1 bleibt offen, das Register bleibt beim Zählpostulat.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/katalogtreffer_h315/Ergebnis_H315_Katalogtreffer.md)

**Nähe von Zählpostulat und ½ ln 3, H316 (30.11.2026, widerlegt, Zahlen blind):** Ändert man das Gewicht je Spin (3/2, 3, 4 statt 2)
oder den Spin-Inhalt (nur halbzahlig, nur ganzzahlig, ohne Spin ½) und rechnet beide Seiten neu, so liegen Regel des Bestands und
Wand-Lesart um 0,3 bis 1,0 auseinander. Sie schneiden sich quer bei g₀ = 2,000194. Die Nähe (H271) folgt also nicht aus der Form der
Zählregel und bleibt nachträglich gefunden. Gesetzt und unbegründet bleiben die Casimir-Fläche (Register) und s = 0 an der Wand zu M
(Alternativlesart). OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/naehe_casimir_h316/Ergebnis_H316_Naehe_Casimir.md)

**Gewicht 2 der Zählregel, H355 (02.12.2026, trägt teilweise):** Das Gewicht 2 je Spin ist der Faktor 2 des Zählpostulats (C1). Mit
glatter Fläche verlangt der Hopf-Wert genau das Gewicht 2, wenn M und T den Spin ½ gleich zählen; daraus folgen ½ = 1/γ und 3 = γ + 1
in ½ ln 3. Von sieben Zählungen liegt nur „zwei Zustände je Spin“ im Fenster. Die Kopplung an K = 2 der Wand trägt nicht. Im Register
bleibt das Gewicht 2 Postulat; OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/gewicht_zwei_h355/Ergebnis_H355_Gewicht_Zwei.md)

**Zählregel als Kette des HC, H356 (02.12.2026, trägt teilweise):** Die glatte Zählregel ist exakt die Kette des fairen HC (Term für
Spin k/2 = Wahrscheinlichkeit für k + 1 gleiche Ausgänge, Schluss nur bei x = ½, Terme 2^(−k) wie die Stufen des Hilbert-Shift-Turms).
Die Zählregel des Registers mit Casimir-Fläche ist keine HC-Kette (Totalvariation 0,049 gegen Schwelle 10⁻³). Register unverändert;
OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zaehlregel_hc_shift_h356/Ergebnis_H356_Zaehlregel_HC_Shift.md)

**Schiefer erster Stoß, H358 (02.12.2026, widerlegt):** Der erste Term 2^(1−γ_L) = 0,549 der Zählregel ist kein schiefer erster
Stoß, sondern die Rückwirkung der höheren Spins (Casimir-Fläche größer als glatte, γ_L < 2). Seine Nähe zu β_sym (−0,045 %) ist
keine Identität. Ein rückwärts eingestellter Seed trifft β nur mit Parametern ohne Lesart; die vorab festgelegte Kontrolle wird nicht
getroffen. Register unverändert; OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/erster_stoss_schief_h358/Ergebnis_H358_Erster_Stoss_Schief.md)

**Casimir-Fläche als Betrag, H360 (02.12.2026, trägt teilweise):** Die Casimir-Fläche ist der invariante Betrag von ½ + (j+½)J in
der Ebene des Kopienwechsels, die glatte Fläche dessen J-Anteil; bei Spin ½ ist das das g der Feldgleichung mit der Wandtiefe ½ ln 3.
Eine Wand fester Tiefe für alle Spins liegt außerhalb des Fensters (β = 0,5383). Dass M den Betrag zählt, und die Fortsetzung auf
höhere Spins bleiben gesetzt; die Kontrolle wird nicht getroffen. Register unverändert; OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/casimir_betrag_h360/Ergebnis_H360_Casimir_Betrag.md)

**Höhere Spins im Turm, H361 (02.12.2026, trägt teilweise):** Der Turm trägt echte Spins nur bis 3 (Derivationen g₂); durch G läuft
keine Drehgruppe, und die Verdopplungen geben nur Spin ½ (Clifford). Die Zählregel braucht für das Fenster Spins bis mindestens 5;
mit Spins bis 3 käme β = 0,5472. Die Spin-Leiter bleibt Teil des Zählpostulats (S2). Register unverändert; OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hoehere_spins_h361/Ergebnis_H361_Hoehere_Spins.md)

**Spin-Leiter aus der Sphäre, H362 (02.12.2026, trägt teilweise):** Die Hopf-Sphäre S³ trägt als Raum von Feldmoden alle Spins;
der Laplace-Operator gibt dort exakt die Casimir-Fläche (k(k+2)), derselbe Operator mit Krümmungsterm +1 die glatte ((k+1)²).
Von 14 Modenzählungen liegt nur die des Registers im Fenster. Das Gewicht 2 braucht eine Auswahl (ein Faser-Sektor, m = ±j)
und bleibt gesetzt, ebenso das Modenbild und der fehlende Krümmungsterm. Seed-Liste gleich, OP1 offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/sphaere_spinleiter_h362/Ergebnis_H362_Sphaere_Spinleiter.md)

**Gewicht 2 aus G, H363 (02.12.2026, trägt teilweise):** G hat auf jeder Stufe der Sphäre genau zwei Moden größter Ladung (Kern-Ebene,
3k/2), in Dimension 4, 8, 16 und allen Mustern mit Verdrehung. Das hängt nicht an der Hand von G, nur daran, dass L und R gleichsinnig
eingehen. Die Regel „nur diese Moden zählen“ und die Stufe HS(2) (S³ statt S⁷, S¹⁵) bleiben gesetzt. Seed-Liste gleich, OP1 offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/gewicht_zwei_g_h363/Ergebnis_H363_Gewicht_Zwei_G.md)

**Spin der Kern-Moden, H364 (02.12.2026, trägt teilweise):** Unter jeder su(2) durch L(e) oder R(e) tragen die zwei Kern-Moden in
Dimension 4, 8 und 16 den Spin k/2 (Standardmuster, exakt); die Stufe HS(2) aus H363 ist für die Fläche nicht nötig. Gesetzt bleiben,
dass nur diese Moden zählen (C1) und dass die Fläche der Casimir ist (C2). Bilanz H360 bis H364 in der Notiz, Empfehlung: Strang
anhalten. Seed-Liste gleich, OP1 offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_moden_spin_h364/Ergebnis_H364_Kern_Moden_Spin.md)

**H365 (02.12.2026).** Auf S³ behalten die beiden Spinormoden größter G-Ladung die räumlichen Kernmoden aus H363 und tragen entgegengesetzte Spinpolarisationen. Der kubische Dirac-Operator ergibt bei Gewicht 2 und k≥1 den Hopf-Wert 1/√3. Sein Quadrat hat das Spektrum (k+1)². Ein Frame-Tausch kann es deshalb nicht in das skalare Spektrum k(k+2) überführen. Die Beschränkung auf die tiefste Stufe im Dual-Frame bleibt gesetzt. [Ergebnis H365](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/dirac_laplace_frames_h365/Ergebnis_H365.md) OP1 bleibt offen.

**H366 (02.12.2026).** Im Kopienfeld trägt der Kern gegenüber den Richtungen exakt eine Einheit mehr im Betrag des Erzeugers G (3/2 gegen 1/2). Die signierten Tiefenschritte erhalten die Sektoren. Ein Querimpuls im vollen Dirac-Symbol koppelt den Kern an zwei Richtungen, mit Rückkehrterm |p⊥|² C. Für eine Kopplung an die Kugelmoden fehlen die Abbildung der Träger und die relative Normierung. S2 bleibt gesetzt, OP1 offen. [Ergebnis H366](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_portterm_h366/Ergebnis_H366.md)

**H367 (02.12.2026).** Werden drei Querimpulse des H270-Symbols als Drehimpulse der Kugel S³ quantisiert (p_a → 2J_R,a), empfängt der Feldkern über den Austausch mit den Richtungen exakt den Laplace-Wert k(k+2), auf jedem Grad, für alle 35 Tripel und beide Orientierungen, ohne freien Faktor. Die ganze Faser trägt die Dirac-Quadrate k² und (k+2)². Die Zahl (k+1)² erscheint auf dem Kern nur bei Tiefenimpuls p₈² = 1, das ist der freie Faktor b aus H366 unter neuem Namen. Trägt teilweise, Seed-Liste gleich, OP1 offen. Wolfram (Hauptrechnung) und Python (exakte Gegenprobe) stimmen überein. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/querimpuls_kugelgrad_h367/Ergebnis_H367.md)

**H368 (02.12.2026).** Liest man die Tiefe e₈ als Logarithmus des Radius, wird der flache Raum aus drei Querrichtungen und Tiefe zum Zylinder ℝ × S³; die Bindung des Tiefenimpulses an den Radius (p₈ ∝ 1/R) folgt dann von selbst. Die Feldgleichung erster Ordnung legt das Gewicht aber eindeutig auf 3/2 fest (für alle 35 Tripel; kein Gewicht aus G ersetzt es), und der Kern sieht (k+1)² + 5/4 statt (k+1)². Den Wert 1 gibt nur die Gleichung zweiter Ordnung (Kern als skalares Feld) oder der Versatz 5/4 aus H274. Nachträglich: Auf Kern und Austauschträger steht jeweils k(k+2) − G². Urteil: trägt teilweise; p₈² = 1 ist umbenannt, nicht hergeleitet; Seed-Liste gleich, OP1 offen. [Ergebnis H368](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/tiefe_radius_h368/Ergebnis_H368.md)

**H369 (02.12.2026).** Das Spinor-Gewicht der flachen Gleichung ist (d − 1)/2 und hängt von der Zahl d der flachen Richtungen ab; |G| am Kern ist 3/2 = 1 + ½ unabhängig davon (−G² = 5/4 + J, J = +1 am Kern). Beide treffen sich nur bei d = 4, das aus der Kugel-Setzung S³ kommt; kein Gewicht aus ℝ[G] = span{1, L(e₈), R(e₈), L(e₈)R(e₈)} ersetzt 3/2 (eindeutige Lösung). Bei d = 4 stehen Kern und Austauschträger beide als n(n+2) − G², das ist aber eine einzige Bedingung (d − 1 = 3). Urteil: trägt teilweise; keine gemeinsame Herkunft, p₈² = 1 umbenannt in „d = 4 und Abzug von 5/4“; Seed-Liste gleich, OP1 offen. [Ergebnis H369](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/gewicht_drei_halbe_h369/Ergebnis_H369.md)

**H370 (02.12.2026).** Zählt man die Lösungen der flachen Gleichung so wie die Zählregel, nach dem Spin der Kernkomponente (H363, H364), dann füllen die Kernkomponenten beider Zweige ganz C ⊗ Harm_m (für m ≥ 1; bei m = 0 fehlt der abfallende Partner), mit Exponenten r^m und r^{−m−2}. Das gibt Gewicht 1 und die Zylinderfrequenz ±(k+1), also (k+1)² am Kern ohne weitere Wahl (alle 35 Tripel). Die Operator-Kompression aus H368 mischte bei festem Spinor-Grad zwei Kerngrade, daher dort 5/4 zu viel. Das Gewicht 1 gilt für jede Komponente, nicht nur für den Kern; gesetzt bleibt Tiefe = ln r. Urteil: trägt teilweise; die Fassungen aus H367–H369 laufen auf die eine Setzung „Tiefe = ln r“ zu; Seed-Liste gleich, OP1 offen. [Ergebnis H370](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_zweite_ordnung_h370/Ergebnis_H370.md)

**H371 (02.12.2026).** Die konformen Abbildungen längs der Tiefe e₈ bilden für das Spinorfeld eine exakte sl(2,ℝ) (Streckung D = E + 3/2, Verschiebung P₈, spezielle konforme Abbildung K₈ mit Spinterm; alle 35 Tripel). Sie ist genau die Zwei-Wand-Algebra aus H276: D = Spiegel, P₈ = Null-Einheit (u² = 0, Spiegel und Verdrehung gleich stark), P₈ + K₈ = Verdrehung, Killing-Form = 8u². „Tiefe = ln r“ ist damit die Spiegel-Lesart des Bestands, „Tiefe = x₈“ die Null-Lesart; der Bestand wählt zwischen beiden nicht. Für (k+1)² braucht man D, für ½ ln 3 die Null-Lesart an der Wand zu M; für dieselbe Wand widerspräche sich das (benannt, nicht aufgelöst). Unter der sl(2) des Feldes trägt der Kern Gewicht 3/2 und wird mit den Richtungen gemischt; Gewicht 1 bleibt die Lesart aus H370. Urteil trägt teilweise, Seed-Liste gleich (Setzung in S2 genauer: Tiefen-Erzeuger = Streckung D). [Ergebnis H371](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/tiefe_logarithmus_h371/Ergebnis_H371.md)

**H372 (02.12.2026).** Liest man den Kern als Feld zweiter Ordnung auf dem Zylinder ℝ × S³ (τ = ln r), hat die Mode vom Kugelgrad k die Rate² k(k+2) + c. c = 1 ist die harmonische Gleichung im flachen Raum (Gewicht 1, gibt (k+1)²), c = 0 das Potential 1/r² mit der kritischen Hardy-Konstanten von d = 4 (native Kompression aus H367, gibt k(k+2)). Die Wand zu M kann nur dann die Kerntiefe sein, wenn die Grundmode null ist: Das geht nur bei c = 0 (Verhältnis bei ½ ln 3 gleich 0,549306, im Korridor); bei c = 1 ist sie ein Spiegel mit tanh(½ ln 3) = ½. „(k+1)²“ und „u² = 0 an der Wand zu M“ sind damit zwei Werte einer Konstanten c und schließen sich für dieselbe Wand aus. Das Feld erster Ordnung hat bei k = 0 gar keinen Tiefenfluss (M = 0), sonst die Raten k und k+2 (alle 35 Tripel); der Kern sieht ihr Produkt k(k+2). Urteil trägt teilweise, Seed-Liste gleich. [Ergebnis H372](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/wand_kerntiefe_h372/Ergebnis_H372.md)

**H373 (02.12.2026).** Die Zählregel S2 zählt den Kern schon mit k(k+2): Die Casimir-Fläche ist die Kernkonstante c = 0 aus H372, die glatte Fläche ist c = 1 ((k+1)², γ = 2, Tiefe ½ ln 3). Zieht man eine Konstante c durch Zählung und Wand zu M, gibt kein Wert ein β im Korridor: c = 0 liefert an der Null-Wand 0,5989 statt 0,5494, c = 1 am Spiegel ½ statt 0,5774; die einzige selbstkonsistente Lösung c* = 0,3286 gibt β = 0,5598. Die bekannte Nähe β_sym ≈ ½ ln 3 (D ≈ 10⁻⁴) braucht beide Zählungen zugleich (c = 0 für β, c = 1 für die Tiefe) und ist mit einer einzigen Wand zu M nicht vereinbar. Urteil widerlegt, Seed-Liste gleich. [Ergebnis H373](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_kk2_zaehlregel_h373/Ergebnis_H373.md)

**H374 (02.12.2026).** Ist die Wand zu M die φ⁴-Wand aus k449/H275, trägt sie alle drei Lesarten an einer Wand: Das Profil ist ein Spiegel (tanh), die Lage der Wand ist wegen der exakten Nullmode null (u² = 0 ohne Wahl), die Formmode (ω² = ¾ m²) ist eine Verdrehung. Mit dem Feldwert aus der glatten Zählung (φ* = 1/γ_s = ½) gibt die Lage X*/w = ½ ln 3 im Korridor; der Widerspruch aus H372/H373 löst sich dort auf, weil die zwei Werte von c zu zwei verschiedenen Größen gehören. Gesetzt bleiben „M liest die Lage“ (H275), die Wandform φ⁴ (Sinus-Gordon gibt 0,561 oder 0,881) und die glatte statt der Casimir-Zählung (Casimir gibt 0,5989). Urteil trägt teilweise, Seed-Liste gleich (das Wandbild bräuchte +2). [Ergebnis H374](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/wand_nullmode_h374/Ergebnis_H374.md)

**H375 (02.12.2026).** Mit G als ortsabhängigem Massenterm hat die H270-Gleichung längs e₈ eine Wand mit exakten Nullmoden (Jackiw–Rebbi, Γ₈G = ½ + J): Am Antikink sind genau die zwei Kernmoden {1, e₈} gebunden (Rate 3/2·μ), am Kink genau die 14 Richtungen (Rate ½·μ), für jedes Profil mit Vorzeichenwechsel. Unter den Kandidaten 1, L(e₈), R(e₈), J, G gibt nur G ungleiche Raten; ihr Verhältnis 3 : 1 gibt nach der Stufenformel aus H275 η = ½ ln 3 ohne die Wandform φ⁴. Gesetzt bleiben der Vorzeichenwechsel der Masse, der Vergleich von Kink und Antikink und die Lesart β = η; der Querimpuls mischt gebundene und ungebundene Moden. Urteil trägt teilweise, Seed-Liste gleich. [Ergebnis H375](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/massenwand_nullmode_h375/Ergebnis_H375.md)

**H376 (02.12.2026).** Ein Wandpaar mit G-Masse (Kink links, Antikink rechts, Abstand d) trägt beide Wandmoden in einer Feldkonfiguration: die Kern-Fast-Nullmode am Antikink, die Richtungs-Fast-Nullmode am Kink. Exakte Nullmoden gibt es im Paar nicht (Index 0); die Energien fallen wie e^{−2|λ|μd}, also e^{−3μd} und e^{−μd}, das Verhältnis der Exponenten geht gegen 3. Der Vergleich der zwei Raten ist damit eine Eigenschaft einer Lösung; dafür braucht die Masse zwei Vorzeichenwechsel (zusammengelegt, nicht hergeleitet). Kein vorab festgelegter Abstand (E_K = E_A, E_K = Schwelle, ln-Verhältnis) gibt eine Lesung im Korridor; ½ ln 3 steht nur im Grenzfall d → ∞, also wieder über β = η. Nachträglich: Bei μw = 1 sehen Kern und Richtungen an derselben Wand dieselbe Mulde −¾ sech². Urteil trägt teilweise, Seed-Liste gleich. [Ergebnis H376](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/wandpaar_spalt_h376/Ergebnis_H376.md)

**H380 (03.12.2026, trägt teilweise).** Ist der Kernanteil ½ (Kern bei 45°, Z2) die faire Hälfte eines HC des Bestands? Der HC der Ablesung ist die
Zeitumkehr C; K = ⅔ ⇔ Kern fair unter C (exakt). Erzwungen wird das nur durch eine zweite Zeitumkehr, 45° gegen C gedreht (= T1 aus H322); die
Feldregel wählt unter den Zeitumkehrungen exp(a L(e₈) + b R(e₈))·C keine. Z2 bleibt gesetzt, Seed-Zahl gleich. [Ergebnis H380](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_hc_halb_h380/Ergebnis_H380.md)

**H379 (03.12.2026, trägt teilweise).** Sind K = ⅔ (Z2) und λ = ⅔ (Z4) dieselbe Aussage? Beide kommen aus dem ebenen Rahmen der Kopien (λ = d/N, K = 1/(N cos²θ), in der Ebene bei 45° K = λ = 2/N für jedes N). K = λ ist aber gleichbedeutend mit θ = 45°, also Z2 selbst; keine Zahl fällt. [Ergebnis H379](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zwei_drittel_h379/Ergebnis_H379.md)

**H378 (03.12.2026, trägt teilweise).** Fällt S11 („N̂ reell“) mit S4 (Lage „keine Gerade“, ⇔ SÂ) zusammen? Nein. Im Feldbild aus H293/H295 steht die Lage in beiden Sektoren als Faktor ℓ vor σ·λ = 2ℓ sin 6δ und fällt aus jedem Sektorvergleich heraus. Den Re-Zweig π/6 − |φ| wählt erst die neue Regel „gleiche Orientierung der Flavor-Algebra in beiden Sektoren“; sie stimmt auf [0°, 60°] mit b² ≥ 0 überein, auf dem Kreis nur zur Hälfte. OP4 offen, Seed-Liste gleich. [Ergebnis H378](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zweig_lage_h378/Ergebnis_H378.md)

**H377 (02.12.2026, widerlegt).** Folgt die Lesart β = η aus der Wandgleichung? Nein. Mit Querimpuls ist der Fluss längs x₈ im Kernblock ein Schub (T² = m² + p²); null wird er nur bei p = ± i m, und dort sind Kern- und Richtungsrate gleich (½), also η = 0. Wo η = ½ ln 3 gilt, ist der Fluss ein Schub mit den Lesungen ½ oder 1/√3. β = η bleibt gesetzt; OP1 offen. [Ergebnis H377](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/null_lesart_h377/Ergebnis_H377.md)

**Läuft β_sym mit der Zeit?, H323 (01.12.2026, trägt teilweise; teilweise nicht blind):** Der Bestand enthält keine Bewegungsgleichung
für β(t); Ausweg (b) aus v4.8.0-r17 (β² = Ω_M(z)) ist notiert, gewählt ist Ausweg (a). Aus cot θ_W = γ_L folgt
d ln sin²θ_W/d ln β = −2,06. Ein Lauf mit |d ln β/d ln t| ≥ 0,01 ist ausgeschlossen, sobald α an θ_W hängt (zulässig < 7·10⁻⁸,
Atomuhren) oder die Fermionmassen daran hängen (zulässig < 2·10⁻⁶). Nicht gebunden ist er nur bei festem α und G_F. Ein laufendes β
bräuchte vier neue Setzungen und gibt keine neue Zahl. OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/beta_lauf_h323/Ergebnis_H323_Beta_Lauf.md)

**Halte-Fluss in der Feldgleichung, H320 (01.12.2026, widerlegt; Wirkung von J blind):** Der Frame-Tausch J wirkt auf D_θ als
Raumspiegelung von x_n und x₈ mit θ ↦ −θ (nur in der Fortsetzung der Sprache ℂ ⊕ ℂ⁷). Der Tiefen-Erzeuger ist darunter gerade oder
gemischt, nie ungerade; der J-ungerade Fluss aus H319, der M und T hält, steht in D_θ nicht. Das Halte-Bild (zeitartige Mode mit
v_m = 0,8440, Tiefe egal) und die Lesart ½ ln 3 (lichtartige Mode, feste Tiefe) schließen sich aus. Kein Gewicht des Bestands trifft
0,8440. OP1 bleibt offen, das Register bleibt beim Zählpostulat.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/j_ungerader_fluss_h320/Ergebnis_H320_J_ungerader_Fluss.md)

**Grenzfälle von β_sym und c in den Frames, H319 (01.12.2026, trägt teilweise; überwiegend nicht blind):** Der Lichtpunkt ist unter
jedem Schub und unter J fest, c ist also in R, M und T gleich; zwischen den Frames ändern sich die Zählgröße und |B|/|E|. β_sym → 0 ist die
Welt mit nur Spin ½ in der Zählregel (θ_W = 45°, kein Materieanteil); bei β_sym → 1 bricht der β-Block schon bei 0,9219. Ein Fluss, der
M anzieht und T abstößt, hat die Form „J-ungerade“ (Drehung plus Dehnung), sein Gewicht 1/0,8440 ist aber β in anderer Schreibweise. Die
lichtartige Mode aus H318 ist nicht der Grenzfall β_sym → 1; der Faktor i ist die Abbildung, die J in die Tachyon-Abbildung überführt, und
bleibt gesetzt. OP1 bleibt offen, das Register bleibt beim Zählpostulat.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/beta_grenzfaelle_h319/Ergebnis_H319_Beta_Grenzfaelle.md)

**„t = it“ und der erste Stoß, H317 (01.12.2026, trägt teilweise; ab drei Wänden blind):** Als Tausch von Drehung und Schub gelesen hat
„t = it“ zwei feste Lagen: Kern bei 45° (Koide K = ⅔) und Wand-Erzeuger mit u² = 0. Entsteht der Erzeuger als „Richtung mal Kern“, dann
gilt bei äußerer Spiegelwand u² = n²·cos 2κ exakt (14 Muster bis vier Wände), und das gemessene K legt β = ½ ln 3 auf 4·10⁻⁷ fest. Gesetzt
bleiben „Richtung mal Kern“ (das Feld des Bestands ist additiv), die Spiegel-Lesart und die Rapidität von G. Zeitumkehr und Frame-Tausch J_B
erzwingen u² = 0 nicht; für das ganze Modell gilt der Tausch nicht (cos θ_W ↔ sin θ_W). OP1 bleibt offen, das Register bleibt beim
Zählpostulat.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zeit_tausch_stoss_h317/Ergebnis_H317_Zeit_Tausch_Stoss.md)

**Erzeuger quer zur Wand in D_θ, H318 (01.12.2026, trägt teilweise; Struktur in 𝕊 blind):** Der Tiefen-Erzeuger der Feldgleichung ist ein
Produkt, M = −L(e₈)⁻¹(a + b·L(u)), mit M² = −(a² + b²) exakt. Mit x₀ = it wird M² = ω² − k²: Die Spiegel-Lesart ist die Minkowski-Zeit, und
u² = 0 ist der Lichtkegel (Lösung exakt linear in der Tiefe). Gesetzt bleibt, dass die Mode zur Wand zu M lichtartig ist. Die Bindung an
Koide fehlt um einen Faktor i (Polarisation 1 ∓ i·e₈ gegen Kern (1 ± e₈)/√2); die Feldgleichung liefert ihn nicht. OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/tiefen_erzeuger_h318/Ergebnis_H318_Tiefen_Erzeuger.md)

**Zweiter Tausch, H338 (02.12.2026; widerlegt, nur Umbenennung):** Der Tausch von Kern- und Richtungsanteil steht im Bestand
(Multiplikation mit e₇ oder e₁₅) und ist das ursprüngliche Postulat J (gleiche Norm, H155 bis H158). Er wirkt auf Leptonblock und
Quark-Produkt gleich (fester Punkt ρ = 1) und ist keine Symmetrie der Feldgleichung. Auf den Quarkfeldern gibt es nur die Vierteldrehung
J_c; jede Abbildung des Bestands vertauscht dort mit J_c. K = ⅔ der Leptonen braucht κ = 45° (erster Tausch, Symmetrie von D_θ) und
ρ = 1 (gesetzt, H247). Offen: was ρ bindet, bei Leptonen wie bei Quarks. Strang nach der Bilanz H335 bis H338 zum Anhalten empfohlen.
OP3 und OP4 offen (k565, Gegenprobe k565b).

**Vierte Generation, H339 (02.12.2026; widerlegt):** Ein viertes Generationsfeld schließt mit den drei anderen nur bei gleicher Phase
(eine Kopie, gleiche Massen); mit den Kopienphasen bleibt der so(4)-Rest ≥ 17/18. Die Phasensymmetrie hat Ordnung 3. Unter dem Elektron
gibt es kein Brannen- oder Koide-Glied; ein viertes leichtes aktives Neutrino widerspricht der Z-Breite, eine sequentielle schwere
Generation der Higgs-Produktion. Nur ein steriles Singulett bleibt möglich. OP4 offen (k566, Gegenprobe k566b). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierte_generation_h339/Ergebnis_H339_Vierte_Generation.md)

**Rückwärtsrechnung und Seed, H347 (02.12.2026; trägt teilweise, überwiegend nicht blind, alles rückwärts bestimmt):** Aus m_W, den
Leptonmassen, θ₁₂, θ₁₃ und Δm²₃₁ zurückgerechnet liegen β_sym, K, λ und a₀ alle unter 1 σ bei ihren Setzungen; die nicht benutzten
Kontrollen passen (Ω_m +0,5 σ, sin²θ₂₃ +1,4 σ, Δm²₂₁/Δm²₃₁ +1,8 σ, Vorzeichen J_CKM). Von den Vorzeichen-Bits entscheiden die Daten nur
die Ebene und schwach den Zweig; s, Kante und s_b sind Schreibweisen von λ und a. Der Seed umfasst 7 Zahlen, 3 Bits und die
strukturellen Setzungen; woher er kommt, bleibt offen. OP1 und OP4 offen, Register unverändert. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts_seed_h347/Ergebnis_H347_Rueckwaerts_Seed.md)

**Gewichte des HC, H359 (02.12.2026; trägt teilweise, Teil A nicht blind):** Die Gewichte (1 ± mz)/2 folgen eindeutig aus zwei Dingen:
Die Ausgänge sind Schritte ±σ in der Tiefe (Feldgleichung), und der Strom c·z bleibt beim Spalten im Mittel erhalten (Forderung). Die
Bornsche Regel und die Fassung des HC auf dem ganzen Feld („wie die Tiefe“) sind dann Folge. Die 128 Erhaltungssätze der Feldgleichung in
der Ebene (Zeit, Tiefe) liefern die Gewichte nicht; sie geben ½ : ½. OP4 und OP1 offen, Register unverändert. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_gewichte_h359/Ergebnis_H359_HC_Gewichte.md)

**HC, Tiefe und Zeit, H345 (02.12.2026; trägt teilweise, teilweise nicht blind):** Ein HC-Ausgang ist exakt ein Schritt in die Tiefe x₈
der Feldgleichung (κ = c·σ·(½ + T₈)); die zwei Ausgänge sind die zwei Richtungen quer zur Wand. Der HC erzeugt aus dem reellen Feld ein
zweites Feld Π = ∓ε·R(e₈)·F₀, und η = artanh z ist als Feld +3c·x₈ (Kern), −c·x₈ (Richtungen). Die Kette ist ein Gemisch zweier
unabhängiger Folgen, (1 + z)/2 die Wahrscheinlichkeit des Zweigs. Die Rate c erzeugt der HC nicht; c ≠ 0 bleibt Setzung, die Gewichte
des HC stehen nicht in der Feldgleichung. Die gemeinsame Zeit-Einheit von Kern und Richtungen begründet die Hand von G nicht (Folge der
Feldgleichung, spiegelbildlich). OP4 offen, Register unverändert. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zeit_feld_hc_h345/Ergebnis_H345_Zeit_Feld_HC.md)

**Fließen der Zeit, H343 (02.12.2026; widerlegt nach der Vorab-Regel, überwiegend nicht blind):** Der Strom längs des Flusses von G
ist exakt c·z (Port-Größe z aus H312/H324), ungerade unter der Zeitumkehr und im reellen Feld null; die Phase läuft im Mittel mit
c·sign(z). Der HC ist der Pfeil (z² wächst, Entropie fällt im Mittel; |z| wächst nur für |z| < m), in beiden Zweigen gleich. Das
Vorzeichen von δ_CP folgt nur relativ zur eigenen Zeit-Einheit (alle acht Erzeuger, beide Zweige); das i der Ladung ist nicht die
Zeit-Einheit R(e₈). „Der Fluss von G ist die Zeit“ (Rate frei) bleibt Setzung, ebenso positive Frequenz und ℂ-lineares Wörterbuch; nicht
weniger Setzungen als in H325. OP4 offen, Register unverändert. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zeit_fliessen_h343/Ergebnis_H343_Zeit_Fliessen.md)

**Platz für beide Wörterbücher in 𝕊, H342 (02.12.2026; widerlegt, teilweise nicht blind):** In 𝕊 schließen sich das Kopien-Wörterbuch der
Mischung (drei orthonormale Richtungsfelder mit Generationswechsel g) und das Dixon-Wörterbuch (Farb-su(3) aus G₂, Leptonen als Singuletts)
aus. Jede su(3) aus G₂ lässt genau eine Richtung farblos; die Generationsfelder der Mischung sind in der Dixon-Lesung Farbtripletts mit
halb Ladung ⅓, halb ⅔. Neben Familie und Generationswechsel bleibt keine su(3) (kompakter Kommutant su(2) ⊕ su(2) ⊕ u(1)), neben Farbe und
Familie kein Generationsindex (Kommutant ℍ bzw. ℂ). Der Kern (1, e₈) ist beiden gemeinsam. Das Register hängt an keinem der beiden
Wörterbücher. OP3 bleibt offen: Ein Träger für drei Generationen neben der Farbe liegt nicht in 𝕊 (k569, Gegenprobe k569b).

**Abbildung zwischen Kopien- und Familien-Wörterbuch, H341 (02.12.2026, trägt teilweise; teilweise nicht blind):** Der farbige Block ist
exakt (Familien-Dublett) × (drei Generationen): Generation = Bildraum aus H328, der Generationswechsel g vertauscht mit der Familie, die
Brannen-Phase ist die Familien-Drehung um die 8-Achse. Die Generationen sind keine Darstellung der Familien-su(2). S1 folgt daraus nicht:
Die CP-Phase der Leptonen liegt im Kopien-Wörterbuch im farbigen Block, den H125 den Quarks zuschreibt; das Blockvorzeichen von H125 trennt
dort Kern und Richtungen. Die Stützen H125 und H325 für sin δ_PMNS < 0 stehen in zwei verschiedenen Wörterbüchern. Nachträglich: g liegt in
der su(3)_c des Dixon-Wörterbuchs. OP3 und OP4 bleiben offen, das Register unverändert (k568, Gegenprobe k568b).

**Steriles Teilchen, H340 (02.12.2026; widerlegt):** Kein Zustand in ℂ⊗𝕊 ist für alle drei Kopien neutral. Der einzige farblose Rest
außerhalb der Kopien ist e₈ (mittlere Ladung ½, Partner von e₀ im Kern, Einheit der Zeit), kein Teilchen mit Ladung 0. Ein Singulett gibt
im Seesaw nur eine leichte Masse; H227 braucht drei. Ein steriles Neutrino wäre eine neue Setzung ohne Zahl. OP4 offen (k567, Gegenprobe
k567b). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/steriles_teilchen_h340/Ergebnis_H340_Steriles_Teilchen.md)

**Ladungsphase und Fluss, H337 (01.12.2026; trägt teilweise, in der Sache negativ):** Die Feldgleichung erzeugt keine Ladungsphase. Auf
jedem Quark-Bild ist G = ½·σ·J_c mit einer Involution σ, die der Tausch umkehrt; für ein tauschfestes Feld ist a·S(t)a reiner Kern, also
K_q = ⅓ längs des Flusses, und alle 22 geprüften Abbildungen des Bestands geben ⅓ oder keinen Wert. Allgemein
K_q = ⅓ + tan²χ/(6·cos²(t/2)); der Tausch legt t/2 = 45° fest und lässt χ frei, dort ist χ der Winkel θ aus k376. Der Tausch der
Feldgleichung und der Tausch χ ↦ 90° − χ aus k376 sind verschieden. Offen: ein Term der Feldgleichung, der J_c bzw. σ enthält. OP3 und OP4
offen (k564, Nachtrag k564c, Gegenprobe k564b; Bilanz H335 bis H337 in der Notiz).

**Kopienfeste Größe der Quarks, H336 (01.12.2026; trägt teilweise):** Kopienfest sind im farbigen Block erst Größen zweiten Grades; auf
ihnen wirken alle Tausche gleich. Das Produkt zweier Felder desselben Quark-Bilds ist leptonartig mit kopienfestem Kern; für tauschfeste
Felder ist der Kern reell und K_q = ⅓ + tan²χ/6 mit χ der relativen Ladungsphase (Lesart am Produkt gesetzt). χ bleibt frei; keine Zahl für
K_d, K_u, keine Trennung von Up und Down. Offen: Herkunft des zweiten Felds, Festlegung von χ, ladungsungerader Term. OP3 und OP4 offen
(k563, Gegenprobe k563b).

**Frame-Tausch auf dem farbigen Block, H335 (01.12.2026; trägt teilweise):** Der Tausch der Feldgleichung ist bei den Quarks nicht
gebrochen (exakte Spiegelung auf jedem der drei Bilder aus H328). Er bindet K nur über den Kern, den der Kopienwechsel ψ fest lässt; die
Bilder haben keinen solchen Anteil, ihre feste Achse hängt an der Kopie (45°, 105°, 165°). Keine Zahl für K_d, K_u; der Tausch vertauscht
mit der Ladung und trennt Up und Down nicht. Berichtigt die Begründung von H178. Offen: kopienfeste Größe der Quarks und ein
ladungsungerader Term. OP3 und OP4 offen (k562, Gegenprobe k562b, Nachtrag k562c).

**Mechanismus für K = ⅔, ¾, 8/9, H334 (01.12.2026, Erkundung; nichts gefunden):** Die Reihe ist gleichbedeutend mit T = 1 − t/5
(T = 1/(3K − 1); t = 0, 1, 2 = dreifache Ladung modulo 1). Einzige exakte Gerade unter 50 Prüfungen, aber 23 % der Paare einfacher Brüche
haben eine solche; die 5 kommt im Bestand nur als Zählung vor. Up und Down unterscheidet im Bestand nur die Ladung. Kein Mechanismus;
Festschreibung H333 und Register unverändert, OP3 offen (k561, Gegenprobe k561b, Nachtrag k561c).

**Vermutung K_Down = ¾, K_Up = 8/9, H333 (01.12.2026, festgeschrieben; heute Spannung):** Gesetzt und nachträglich motiviert, MS-bar bei
M_Z, ohne Mechanismus. Mit FLAG 2024, PDG 2025 und Huang/Zhou: K_Down = 0,74889 ± 0,00046 (−2,4 σ), K_Up = 0,88743 ± 0,00096 (−1,5 σ),
p = 0,017; nicht widerlegt. Keine gemeinsame Skala stimmt besser als M_Z. Folgezahlen: m_u/m_d = 0,555 ± 0,029 (gemessen 0,465(24)) und
m_t(M_Z)/m_c(M_Z) = 278,7 (gemessen 270,7 ± 5,2). Neue Entscheidung bei halbiertem Fehler, spätestens 31.12.2030. OP3 bleibt offen, das
Register unverändert (k560, Gegenprobe k560b).

**Rückwärtssuche Up/Down, H332 (01.12.2026, Erkundung, kein Test):** Mit vorab fester Kandidatenliste und Zufallskontrolle treffen bei M_Z
elf von 32 Größen einen Kandidaten auf 1 % (erfundene Paare im Mittel 6,3; Quote 0,084, unter der Schwelle). Alle elf folgen aus
K_Up ≈ 8/9 und K_Down ≈ ¾, einer schon gesehenen Stelle (1,5 und 2,0 Standardabweichungen neben dem Messwert). Bei den (E, B)-Paaren aus H331
nichts. Keine Beziehung hebt sich vom Zufall ab. OP3 bleibt offen, das Register unverändert (k559, Gegenprobe k559b, Nachtrag k559c).

**E und B als zwei Eingaben, H331 (01.12.2026, trägt teilweise):** Mit A = G + B·X + i·E·Ψ_k (gesetzt; Wörterbuch aus H296) gibt es in vier
Fassungen Felder (E, B), die Up treffen, und andere für Down: zwei freie Zahlen je Sektor, ein anderer Name für (K, δ). Im Lichtfall
|E| = |B| bleibt m₃/m₂ unter 44, keine Lösung. Als E/B-Spiegel von Up wird Down in 1152 Vorhersagen nie getroffen (Kontrolle 13,5 je
verschobenem Ziel). OP3 bleibt offen, das Register unverändert (k558 zweiter Lauf, Gegenprobe k558b, Nachtrag k558c; zwei Pannen offen
gelegt).

**Kopplungsterm in der Feldgleichung, H330 (01.12.2026, widerlegt; teilweise nicht blind):** G_g = G + g·Ψ_k (Spiegel der eigenen
Richtung; gesetzt) ist normerhaltend, lässt den Block jeder Kopie fest und hat die Frequenzen √(1 + g²) ± ½ bzw. √(¼ + g²) ± 1. K steigt
höchstens auf 0,810; Down wird in einer von vier Fassungen erreicht, Up in keiner. Mit g an m₃/m₂ angepasst kein Doppeltreffer bei m₂/m₁
(Up um Faktor 100 bis 500 daneben), Kontrolle ohne Unterschied. OP3 bleibt offen, das Register unverändert (k557, Gegenprobe k557b,
Nachtrag k557c).

**Massen über Spiegel und Lichtkoppler, H329 (01.12.2026, trägt teilweise nach Vorab-Regel; für Quarkmassen negativ):** Die Ablesung am
gespiegelten Feld ist exakt b_k = Re z − cos φ_k (Kern gleich, Richtungsteil umgekehrt). Ein balancierter Koppler trennt Kern und Richtung.
Kein fester Koppler der Liste (448 Kombinationen) trifft Up oder Down auf einen Faktor 2; Kontrolle an verschobenen Zielen 2,4 Treffer je
Ziel. Quarks bräuchten T = 0,80 (Down) und 0,60 (Up) bei M_Z, also einen Kopplerwinkel je Sektor; das ist eine Umbenennung von K. Die
Lesart „Koppler zweier Ablesungen“ ist gewählt, der Bestand gibt keine Regel vor. OP3 bleibt offen, das Register unverändert (k556,
Gegenprobe k556b).

**Leptonen und Quarks als Spiegelbilder, H328 (01.12.2026, trägt teilweise; teilweise nicht blind):** R(e_c) mit farbigem e_c bildet den
Leptonblock in den farbigen Block ab und kehrt alle drei Familien-Achsen um; unter 96 Kandidaten gibt es nur Spiegel. Der farbige Block
zerfällt in genau drei solche Bilder (Farbe der su(3)_c nicht geprüft). Der Spiegel vertauscht nicht mit dem Fluss von G (−⅓ auf dem Kern,
−1 auf den Richtungen; das Bild hat keinen Kern), also folgen weder Quarkmassen noch CKM-Winkel, und S1 bleibt gesetzt. J3 und C lassen die
Blöcke fest. OP3 und OP4 bleiben offen, das Register unverändert (k555, Gegenprobe k555b).

**Zeitrichtung aus der Feldgleichung, H327 (01.12.2026, trägt teilweise; überwiegend nicht blind):** G erzeugt die Familie exakt,
D_θ = S(θ)·D₀·S(−θ), und sein Fluss ist für jede Rate c eine mögliche Entwicklung in x₀ (Tiefenraten +3c/2 auf dem Kern, −c/2 auf den
Richtungen; gleichwertig ein Zusatzterm c·G, der in D_θ nicht steht). Die Richtung folgt nicht: Beide Symmetrien mit c ↦ −c kehren die Tiefe
x₈ um, „Zeit längs G“ ist gleichbedeutend mit einer Orientierung der Tiefe. Die Setzung (a) aus H325 bleibt gesetzt. Bilanz H324 bis H327 in
der Ergebnis-Notiz: Das Vorzeichen wandert von Orientierung zu Orientierung, ein absoluter Anker fehlt. OP4 und OP1 bleiben offen, das
Register unverändert (k554, Gegenprobe k554b).

**H125 und Zeit-Einheit, H326 (01.12.2026, trägt teilweise; teilweise nicht blind):** Das Blockvorzeichen von H125 ist exakt
Σ = T₇T₈T₁₅ mit T_a = −L(e_a)R(e_a), also dreimal „L gegen R“ (gilt genau für die sieben Tripel durch e₈). Längs des Flusses von G dreht die
Familie mit −2 (Leptonen) und +1 (Quarks), im Spiegelzweig umgekehrt. Für Leptonen folgt die Seite R aus der Zeit-Einheit, für Quarks
nicht. S1 bleibt gesetzt: Die Richtungsphase aus H325 ist auf allen Richtungen gleich, und eine Abbildung zwischen Kopien-Wörterbuch und
Familien-Wörterbuch fehlt. OP4 bleibt offen, das Register unverändert (k553, Gegenprobe k553b).

**Vorzeichen von δ_CP relativ zur Zeitrichtung, H325 (01.12.2026, trägt teilweise; im Ergebnis nicht blind):** H125 beantwortet das
Vorzeichen über die Quarks (S1, J_CKM > 0 ⇒ sin δ_PMNS < 0). Ein zweiter Anker ist die Zeitrichtung des eigenen Zweigs: Die Polarzerlegung
G = −I·H ist eindeutig, I = R(e₈), H = 3/2 (Kern) und ½ (Richtungen), also laufen Kern und Richtungen längs des Flusses von G bezüglich I mit
positiver Frequenz. Relativ zu dieser Einheit gibt das volle Modell sin δ_CP = −0,97989 (258,49°), in beiden Zweigen gleich, dasselbe
Vorzeichen wie H125 (Zufallsquote ½). Das Vorzeichen hängt allein an δ_e = δ_I (ℂ-lineares Wörterbuch, H295). Gesetzt bleiben: Zeit längs
des Flusses von G aus dem reellen Feld (neu), positive Frequenz legt i fest, ℂ-lineares Wörterbuch. OP4 bleibt offen, das Register
unverändert (k552, Gegenprobe k552b, Nachtrag k552c).

**Erster Stoß als 50:50-Entscheidung, H324 (01.12.2026, trägt teilweise; überwiegend nicht blind):** Aus HS(0) gibt ein HC längs der
Laufrichtung für jede Stärke exakt ½ : ½; die zwei Zweige sind bis auf das Vorzeichen von δ_CP nicht zu unterscheiden (24 Registerzeilen
gleich). G ist unter der Zeitumkehr kovariant und bricht nur die Hand; HS(0) ist stabil. Der Bestand legt die Richtung nicht fest, und keine
gesetzte Wahl (SÂ, Hand von G, u² = 0) wird an den Stoß gebunden. Offen für OP4: welches Vorzeichen von δ_CP zum Zweig unserer Materie
gehört. OP1 bleibt offen, das Register bleibt unverändert.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/stoss_entscheidung_h324/Ergebnis_H324_Stoss_Entscheidung.md)

**„t = it“ als Postulat, H322 (01.12.2026, widerlegt als Symmetrie des ganzen Feldes):** Der Tausch 1 ↔ e₈ ist im Bestand X_T = S(π/3)∘C.
Fest sind genau Kern ±45° mit δ = π/12 + nπ/6, also der Baum (m_e = 0, m_μ/m_τ 21 % daneben); die Daten liegen um φ daneben. Als Spiegelung
lässt der Tausch u² frei. Haltbar bleibt die eingeschränkte Fassung mit zwei Stücken: (T1) Kern tauschfest ⇒ K = ⅔; (T2) Mode an der Wand
zu M lichtartig ⇒ u² = 0. OP1 bleibt offen, das Register bleibt beim Zählpostulat.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/postulat_tausch_h322/Ergebnis_H322_Postulat_Tausch.md)

**Achse der Frames als Konvention, H297 und Runde r83 (29.11.2026, trägt teilweise, nicht blind):** Der Autor hat festgelegt, dass die
Frames elektrisch bzw. magnetisch dominant sind (Achse b_S). Das ist die Wahl des Dualitätsrahmens und legt keine Zahl fest. Erzwungen ist:
Die Gewichte 1 : x liegen auf den Ports von ½(1 + T) (Energieanteile von E und B), der Kompensator ½(1 + J_B) zeigt für alle Frames ½ : ½,
und J_B tauscht M und T wieder, wie r02.3 es von J verlangt. Mit der Umsetzung V1 (Wahl des Autors) gelten r04.3, r27.1, r28.1, r70.1 und
r70.2 mit denselben Zahlen; in r28.1 tauschen J_B und T die Rollen. Preis: Die Zuordnung der C5-Anteile zu M und T (r20.4, r21.1) und die
Verbindung von C5-Schritt und Frame-Schritt in r27 verlieren ihren Inhalt als Lesarten. OP1 (Wert von β_sym) bleibt offen und unberührt.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/achse_konvention_h297/Ergebnis_H297_Achse_Konvention.md)

**Higgs-Vakuum als Ablesung eines Fundamentalfelds, H301 (30.11.2026, widerlegt als Quelle der Zahlen, teilweise nicht blind):** Idee des Autors:
Das gemessene Higgs-Feld ist die Ablesung eines Fundamentalfelds aus M, und β_sym ist unser Bewegungszustand gegen dieses Feld. Ein Vakuum mit
konstantem Erwartungswert hat kein Ruhesystem, ein Boost ändert daran nichts. Ein Feld mit Ruhesystem (rotierendes Kondensat) liest sich
Higgs-artig: Das negative Massenquadrat ist eine Folge der Bewegung, und Higgs-Lücke und Erwartungswert sind die Energie- und Impulskomponente
einer Grundfrequenz, 2ω(cosh η, sinh η). Skalenfrei folgt der Hopf-Wert 1/√3. Die Gleichsetzung c_s = β_sym tauscht β_sym aber nur gegen
m₀²/ω² = 2 − γ_L, die Kopplung λ₀ bleibt frei, und weder cot θ_W = γ_L noch ein Anteil β² entsteht. Der eine Zahlentreffer
(√γ_L · m_Z = 124,52 GeV) war nicht blind, braucht eine neue Setzung und liegt auf Zufallsniveau. In der Raumzeit ist das Modell durch die
Higgs-Kinematik ausgeschlossen. OP1 bleibt offen, das Register beim Zählpostulat.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/higgs_ablesung_h301/Ergebnis_H301_Higgs_Ablesung.md)

**Zahlentreffer m_H = √γ_L · m_Z geprüft, H302 (30.11.2026, widerlegt, überwiegend nicht blind):** Die Urrelation hinter dem Treffer aus H301,
λ⁰ = (g⁰² + g′⁰²)/8, ist das Quadrat der Eichladungsdichten; im Bestand erzeugt das nichts (skalenfreies HC-Potential, rotierendes Feld,
Gewichts-Abbildung, W2). Mit den gemessenen Kopplungen gilt die Relation nur bei 158,9 GeV; am vorab festgelegten Maßstab M_Z folgt
M_h = 119,58 GeV. Die Gewichts-Abbildung nennt keinen Maßstab, und über die elektroschwache Skala läuft die Vorhersage um 10,8 GeV.
Der Treffer wird nicht weiter geführt. OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/higgs_urrelation_h302/Ergebnis_H302_Higgs_Urrelation.md)

**Hopf-Lücke als Drehung in der Tiefe, H303 (30.11.2026, trägt teilweise, zum großen Teil nicht blind):** Die Casimir-Fläche der Zählgleichung
ist a(j)² = (j + ½)² − ¼. Ein rotierendes Feld wie in H301 mit Phasengradient q längs der Tiefe hat exakt die Abfallrate κ² = m_h² − (2q)²;
mit m_h = j + ½ und 2q = ½ ist das die Casimir-Fläche, der Hopf-Wert γ_L = 2 ist der Fall ohne Drehung. Eine Zahl folgt nicht: 2 − γ_L ist
in der Familie nicht proportional zu μ², und keine von neun Mittelgrößen trifft ein Ziel aus β_sym. Die offene Wahl steht wie nach H288 bei
der Frage, warum M mit der Casimir-Fläche zählt. OP1 bleibt offen, β_sym bleibt Zählpostulat.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hopf_luecke_massenterm_h303/Ergebnis_H303_Hopf_Luecke_Massenterm.md)

**Leck-Scherung im Turm, H289 (29.11.2026, Erkundung, trägt teilweise, teils blind):** Der Durchgang M = L_x L_y aus H287 bildet mit seiner
Transponierten ein exaktes sl(2)-Tripel; 𝕊 zerfällt in zweimal Spin 1, viermal Spin ½ und den ruhenden Rest span{1, e₈}. Der Spin-½-Anteil
und M² sind Scherungen erster Stufe und tragen die Wandalgebra (+, −) mit Spiegel- und Verdrehungs-Element, ohne dass eine Wand gespiegelt
ist. Nachträglich: Die Scherungen erzeugen sl(7, ℂ) auf Im 𝕆 ⊗ ℂ. Die Scherung sieht die drei Kopien nicht und misst nicht die Leck-Energie
aus H238; der Nullteiler ist kein Stabilitätsrand wie K = 2 (das Maß berührt die Null nur). Bei fünf Wänden geht die Scherung für 1344 von
5040 Paaren verloren. Keine Aussage des Bestands macht die Scherung zur Wand zu M. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/leck_scherung_h289/Ergebnis_H289_Leck_Scherung.md)

Die alte Fassung markiert Existenz und Selbstadjungiertheit von $`D_- = L_0\vert_{H^+_-}`$ als geschlossen. Beide Beweise stützen sich aber auf die Riemann-Arbeit, die seit v4.8.0-r04 keine Beweisquelle mehr ist. Der letzte Schritt, den Versatz aus dem Spektrum abzulesen, ist dasselbe Problem wie OP1.

**Erkundung H270/k487, 29.11.2026 (trägt teilweise, Kriterien vorab, nicht blind):** OP2 ohne die Riemann-Arbeit. Als L₀ dient der Dirac-Hamiltonian der Kopien-Feldgleichung (k452/H237), Symbol Σ k_μ iΓ_μ mit Γᵢ = L(u_θ(eᵢ)), Γ₈ = L(e₈); er ist selbstadjungiert (Clifford-Menge, konstante Koeffizienten). Als J dient −L(e₈)R(e₈) (gesetzt): +1 auf dem Kern span{1, e₈}, −1 auf den 14 Kopien-Richtungen, der Kompensator ist also die Projektion auf den Kern. L₀ vertauscht nicht mit J (ungerader Anteil exakt 7/32), die alte Einschränkung D₋ = L₀|_{H₋} gibt es nativ nicht. Die Kompression D₋ = A L₀ A ist selbstadjungiert und erfüllt D₋² = |k|² − K mit K = A L₀ C L₀ A vom Rang 2; Spektrum (x − k₈)(x + k₈)(x² − |k|²)⁶, also zwölf Moden ±|k| und zwei, die nur entlang e₈ laufen. Damit sind Existenz und Selbstadjungiertheit (T1, T2) nativ erfüllt, mit expliziter Korrektur für (D2). (D3) trägt nicht: Der Spektralversatz auf H₋ ist ½ (Spinor-Holonomie S(2π) = −1), nicht β_sym; der Rest β_sym − ½ ist derselbe wie in OP1. OP2 bleibt offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/op2_dirac_nativ_h270/Ergebnis_H270_OP2_Dirac_nativ.md)

**Erkundung H274/k491, 29.11.2026 (trägt teilweise, nicht blind):** J = −G² − 5/4 ist eine Funktion von G und die einzige nichttriviale Involution
in ℝ[G] (Zentrum des Kommutanten von G; Kommutant von G und g₂). Mit den 16 Spiegeln der Feldgleichung allein bleiben 256 Involutionen, 16 davon mit
derselben kleinsten Kopplung 7/32 wie J. Die Setzung S1 aus H270 lautet jetzt schwächer „Involution aus G allein“, bleibt aber Setzung. Das
Schur-Komplement gibt genau ±|k| (je achtfach); die ±k₈-Moden der Kompression sind Artefakte, die Kompression bleibt die selbstadjungierte Definition.
Der Versatz ist für jede Wahl ½; (D3) bleibt beim Rest von OP1. OP2 offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/j_eindeutig_h274/Ergebnis_H274_J_Eindeutigkeit.md)

## OP3: Zulässige Hüllen-Übergänge

**Ein-Feld-Prinzip, 24.11.2026 (Erkundung, nicht blind, k278):** Mit einem einzigen Flavon-Feld in der Albert-Algebra gibt es keinen Σv⁴-Term, für jede Ladungsmischung a. Die Ausrichtung ist dann ℤ₃ oder keine. ℤ₂ für die Neutrinos verlangt ein zweites, unabhängiges Feld. OP3/OP4 offen.

**Zweites Feld im Spin-2-Teil, 25.11.2026 (Erkundung, nicht blind, k279):** Ein Ein-Feld-Potential im Spin-2-Teil hat als Vakuum drei Kreise gleicher Tiefe, mit Restgruppe ℤ₂ fast überall und V₄ an einzelnen Punkten. ℤ₂ ist damit möglich, aber nicht festgelegt; die flache Richtung ist exakt. Offen bleibt, was sie aufhebt (Kopplung an das erste Feld) und ob der freie Winkel mit einem Mischungswinkel zusammenhängt. OP3 bleibt offen.

**Kopplung der beiden Felder, 25.11.2026 (Erkundung, nicht blind, k280):** Die Kopplung des ℤ₃-Felds an das Spin-2-Feld setzt den freien Winkel auf 45° und gibt in nullter Ordnung die TM1-Spalte (2/3, 1/6, 1/6) oder, bei anderem Vorzeichen, (0, 1/2, 1/2). Sie bricht zugleich die ℤ₂ in erster Ordnung. Offen: das Vorzeichen und die Größe der Kopplung sowie die Aufspaltung der entarteten Eigenwerte. OP3 bleibt offen.

**Beide Felder als ein Element, 25.11.2026 (Erkundung, nicht blind, k281):** Als ein Element der Albert-Algebra gelesen, füllen die beiden Felder den ganzen spurfreien Teil von H₃(ℂ). Das Potential ist dann SU(3)-invariant und das Vakuum eine entartete Bahn ohne Restgruppe. Die Ausrichtungen aus k278 bis k280 beruhen also auf der Einschränkung auf Teilräume, und die ist gesetzt. Offen: ein Grund, der Spin 1 und Spin 2 trennt. OP3 bleibt offen.

**Test H128, 25.11.2026 (teilweise nicht blind, k283):** Über den Sedenionen hat die Albert-Algebra H₃(𝕊) die Symmetrie g₂ ⊕ su(3) (Dimension 22, H128a mit 17 widerlegt). Für ein Feld in der Ladungsebene (e₇) bleibt davon die Familien-SO(3), und die algebraweite Massenform trennt Spin 1 und Spin 2 im Verhältnis 9/10 (H128b bestätigt für e₇, widerlegt für e₈). Das Vorzeichen, mit dem diese Form im Potential steht, legt der Turm nicht fest; es bleibt offen bis zur Feldgleichung. SO(3) → A₄ kommt weiter nur aus der Ladung. OP3 und OP4 bleiben offen.

**Test H130, 25.11.2026 (teilweise nicht blind, k258):** Farbstabile Oktonion-Unteralgebren der Sedenionen gibt es nur mit Ladungsrichtung senkrecht zur Verdopplungseinheit (die drei Kopien O_0, O_120, O_240). Damit ist das Verhältnis 9/10 aus H128 festgelegt, sobald eine Generation wie bei HS(3) verlangt wird. Gesetzt bleiben diese Forderung, die Massenform und ihr Vorzeichen. OP3 und OP4 bleiben offen.

**Drei Kopien auf drei Plätzen, 25.11.2026 (Erkundung, nicht blind, k259, k260):** Die Lösungsmenge aus H130 ist exakt vollständig (Wolfram). Verteilt man die drei Oktonion-Kopien auf die drei Plätze, bleibt die Würfelgruppe S₄, mit der Ladung A₄. Die Zuordnung ist gesetzt, der Teilraum ist keine Unteralgebra, eine Mischungsmatrix ist nicht gerechnet. OP3 und OP4 bleiben offen.

**Test H131, 25.11.2026 (teilweise nicht blind, k261):** S₄ aus k260 mit der Ladung als verallgemeinerter CP legt bei ℤ₃ (geladene Leptonen) und ℤ₂ mit CP (Majorana-Neutrinos) eine einzige Klasse fest: TM2 mit δ = 0 oder 180°, sin²θ₂₃ = 0,395 oder 0,605. Das passt schlecht zu den Daten (H39: Spalte 3,6σ von JUNO) und nicht zu H8. Die Spannung trifft die Setzungen dieser Lesart. OP3 und OP4 bleiben offen.

**Träger der Neutrinos, 25.11.2026 (Erkundung, nicht blind, k262):** Auf dem Realteil der drei Einträge wirkt die Gruppe aus k260 als volle S₄, linear. Majorana-Neutrinos dort geben mit ℤ₃ und einer ungeraden ℤ₂ die TM1-Spalte mit θ₂₃ = 45° und |sin δ| = 1 (Muster von H8) oder θ₁₃ = 0; auf dem komplexen Triplett (H131) ist TM1 mit keinem Paar von Untergruppen erreichbar. Die Spannung aus H131 liegt also am Träger, der eine Setzung ist. Beide Lesarten stehen laut Register schlecht gegen JUNO. OP3 und OP4 bleiben offen.

**Test H134, 25.11.2026 (teilweise nicht blind, k263):** Die Maske mit ε = Rapidität des Materie-Frames (H45), unverändert auf die TM1-Klasse aus k262 angewandt, macht sie mit JUNO 2026 verträglich, wenn sie auch auf die Neutrinos wirkt (56 Treffer); θ₂₃ und δ werden dabei nicht scharf, und auch der Hopf-Wert trifft. „TM1 nach JUNO disfavorisiert“ gilt nur ohne Frame-Korrektur. Verträglichkeit, keine Vorhersage. OP3 und OP4 bleiben offen.

**Tests H138, H139, 25.11.2026 (k321, k322):** In den Sedenionen gibt es genau drei G₂-stabile Oktonion-Kopien (Abschlussbedingung Im(z³) = 0), linear abhängig; höhere Stufen haben mehr (HS(5): 9 oktonionische), nie zwei orthogonale oktonionische. Was zwischen den Kopien liegt, ist ab gleichem Gewicht ein Nullteiler; die zusätzlichen orthogonalen Anordnungen sind Nullteiler-Familien. „3 je Verdopplung“ ist erzwungen, „Kopien = Generationen“ nicht gezeigt. OP3 und OP4 bleiben offen.

**Test H140, 25.11.2026 (k323):** Die drei Sedenion-Kopien tragen dieselbe Farbe (S₃-symmetrisch) und je eine Generation, aber keine gemeinsame Ladung (exakt) und zusammen nur 15 statt 24 Zustände. In ℂ⊗𝕊 sind sie keine drei Generationen. OP3 und OP4 bleiben offen.

**Test H141, 25.11.2026 (k324):** Die 9 Zustände, die drei getrennte Kopien gegenüber ℂ⊗𝕊 zu viel haben, bilden 1 ⊕ 1 ⊕ 1 ⊕ 3 ⊕ 3̄: einen ladungsstabilen Quark-Satz (⅓, ⅔) und drei leckende Singuletts (½). Kein abgeschlossener vierter Sektor, keine gemeinsame Ladung. OP3 und OP4 bleiben offen.

**Test H142, 25.11.2026 (k325):** Mit vier Kopien auf HS(5) ist der Rest in 9 von 126 Auswahlen eine vollständige, ladungsstabile Generation (0, ⅓³, ⅔³, 1), wenn die vier Richtungen eine Wechselrelation erfüllen. Eine gemeinsame Ladung entsteht nicht, die Orientierung der Kopien ist durch die Symmetrie transportiert, das Vorzeichen bleibt offen. OP3 und OP4 bleiben offen.

**Test H143, 25.11.2026 (k326):** Mit fünf Kopien auf HS(5) trägt der Rest höchstens eine vollständige Generation (45 von 126 Auswahlen), immer die aus einer H142-Wechselrelation. Die Zahl der Rest-Generationen ist exakt die Zahl der Richtungsrelationen mit Koeffizientensumme 0. Die fünfte Kopie bringt nur Quarks ohne Leptonen oder Leck; keine gemeinsame Ladung. OP3/OP4 bleiben offen, das Vorzeichen der Orientierung ebenfalls.

**Test H144, 25.11.2026 (k327):** Die Rest-Generation trägt unter der Sektorregel (ℂ als C-Faktor der Frames) keinen eigenen Sektor: gleiche Signatur wie eine Kopien-Generation (Quarks s = 0, Leptonen |s| = ½). Die Zeitumkehr z ↦ z̄ ist der globale Vorzeichenwechsel der Orientierung; das offene Vorzeichen ist damit die Wahl der Zeitrichtung. OP3, OP4 offen.

**Test H145, 25.11.2026 (k328):** Die Rest-Generation ist eine ganze Oktonion-Kopie über einer reellen, ladungsfreien Linie (HS(0)-Merkmale), aber kein eigenes HS(0) als Algebra; ein neuer Turm wächst nicht. Die Zerlegung K = (D⁰ ⊗ e₀) ⊕ (R ⊗ Im𝕆) erklärt die Zählregel aus H143. OP3, OP4 offen.

**Tests H146, H147, 25.11.2026 (k329, k330):** Die Kopien geben in der Gram-Auslesung weder Koide 2/3 noch die Massenhierarchie (OP3 offen), aber eine exakt masselose Rest-Generation. Deren HS(0)-Linie ist ein neutraler, masseloser Skalar (Dilaton-artig), kein Spin-2-Graviton; Spin 2 bietet die Algebra nur antisymmetrisch. OP5 und die Gravitationsfragen offen.

**Test H148, 25.11.2026 (k331):** Für OP3: K = ⅔ folgt exakt aus dem Mischwinkel π/4 zwischen reeller Einheit (HS(0)) und Kopienrichtung (Amplituden-Auslesung); offen bleiben, warum θ = π/4, die Phase δ = 2/9 und die Skala. OP3 offen.

**Test H149, 25.11.2026 (k332):** Für OP3: θ = π/4 ist der Fixpunkt des Tauschs Materie- ↔ Tachyon-Frame (Ψ lichtartig); ein tauschsymmetrisches Potential ist dort stationär, Minimum oder Maximum hängt am Vorzeichen von 2a − b (offen). δ = 2/9 legt kein Term ohne Anpassung fest; die kubische Norm wählt ohne Anpassung nur π/12 (masseloses Elektron). OP3 offen.

**Test H150, 25.11.2026 (k333):** Für OP3: Ob θ = π/4 ein Minimum ist, hängt am Vorzeichen von 2λ − κ, und die Feldgleichung legt es nur fest, wenn man skalenfrei rechnet und die Skala durch Kondensation (κ < 0) entstehen lässt. Mit der tatsächlichen Komponentenzahl landet der Fluss bei K ≈ 0,672 statt ⅔. OP3 offen, Vorzeichen offen.

**Test H151, 25.11.2026 (k334):** Für OP3: Die Koide-Verschiebung des Flusses hängt weder mit δ = 2/9 noch mit einer anderen Setzung noch mit der Frame-Differenz zusammen; sie folgt aus der ungleichen Komponentenzahl. δ bleibt Eingabe. OP3 offen.

**Test H152, 25.11.2026 (k335):** Für OP3: Der vollständige skalenfreie Ansatz wählt die Brannen-Phase δ = 0 oder π/3 (zwei gleiche Massen), nie 2/9; K bleibt startabhängig. Eine Phase dazwischen bräuchte einen nicht skalenfreien Term sechster Ordnung. OP3 offen.

**Test H153, 25.11.2026 (k336):** Für OP3: Eine Normierung von A und B wählt nur den Startstrahl des Flusses; K bleibt startabhängig, δ bleibt 0 oder π/3. K = ⅔ exakt folgt nur, wenn die Schleife allein über die Unteralgebra {1, U} läuft; ob die Algebra das erzwingt, ist offen (bisher Setzung). OP3 offen.

**Test H154, 25.11.2026 (k337):** Für OP3: Die Algebra erzwingt nicht, dass nur {1, U} im Fluss läuft; n_B = 1 bleibt eine Setzung (U′ kein Freiheitsgrad oder schwer, dann mit Skala). Die Abweichung von ⅔ ist Messrauschen (0,43σ, ganz aus m_τ); ⅔ exakt verlangt m_τ = 1776,969 MeV. OP3 offen.

**Test H155, 25.11.2026 (k338):** Für OP3, mit Skala als Setzung: Tauschsymmetrische Massen- und Quartikterme geben K = ⅔ am Baumgraph, und das Laufen stört erst in zweiter Ordnung. δ zwischen 0 und π/3 ist mit dem Term sechster Ordnung möglich, 2/9 bleibt aber ein angepasster Parameter. Offen: Verlangt die Algebra μ_A² = μ_B²? OP3 offen.

**Test H166, 26.11.2026 (k359):** Für OP3, zur Phase δ der Brannen-Form. Aus m_μ/m_e allein folgt, dass K = ⅔ und δ = 2/9 auf Polmassen nicht beide exakt gelten (442σ); unter dem Postulat J ist der Zielwert δ* = 0,2222220471, relativ 7,9·10⁻⁷ neben 2/9, und die τ-Masse trennt die Lesarten nicht. Ein polynomiales Potential mit algebraischen Koeffizienten kann 2/9 nur annähern (tan(2/9) ist transzendent). δ ist der unter der Konjugation ungerade Dipol entlang der Zyklusachse, tan δ = −√3 B/D. Die Maske mit festem ε₀ = artanh β_sym erzeugt das Lepton-Spektrum aus keinem nativen Winkel (blind, kein Treffer). Offen bleibt, was den Dipol gegen den Quadrupol festlegt. OP3 und OP4 bleiben offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/delta_h166/Ergebnis_H166_Phase_der_Nebendiagonale.md).

**Test H167, 26.11.2026 (k362):** Für OP3, mit Skala als Setzung (Entscheidung des Autors). Zwei Terme der Algebra sehen die Phase: die Konjugation (cos 2δ) und der Spin-1-Term, der mit Ladungsmischung c um χ = arctan c verdreht ist. Mit c = 1 (gesetzt, Projektor-Lesart) gibt der Spin-1-Term allein den Oktanten δ = π/12 mit masselosem Elektron. Unter dem Postulat J sind die Terme, die δ festlegen, dimensionslos; die Skala tritt erst bei Ordnung 6 ein, wählt zwischen zwei entarteten Zweigen und hebt dabei das Elektron (nachträglich). Die Leptonen verlangen α/α′ = 0,0793 oder β₃v₀²/(α′Λ²) = −0,0852; keine native Zahl trifft (blind). Offen: warum c = 1, und was das kleine Verhältnis festlegt. OP3 und OP4 bleiben offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md).

**Test H168, 26.11.2026 (k363):** Für OP3 und OP4, zur Frage des Autors, ob die Skala mit den Sektoren zusammenhängt. Mit dem Spin-1-Term allein liegt das Minimum für die Ladungsmischung c = 0 bei π/6 und für c = 1 bei π/12; der Abstand π/12 ist die Verschiebung zwischen Neutrino- und Lepton-Phase aus H99. Beide Sektoren liegen um denselben Versatz x = 0,0396 unter ihrem Minimum (Daten: x_ν = 0,0434 ± 0,0021). Eine feste gemeinsame Skala kann den Versatz nicht liefern: im Neutrinosektor wäre er 10⁻¹², und R = 0,0407 liegt 23σ neben den Daten. Der Versatz ist also dimensionslos, oder die Skala wächst mit dem Sektor. Unter acht Kandidaten passt nur π/6 − x (blind); keine native Zahl trifft x (blind). Alles steht unter H99. OP3 und OP4 bleiben offen. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md).

**Test H169, 26.11.2026 (k364):** Für OP3 und OP4, zur Frage, ob der Chiralitätsprojektor aus r42 die Ladungsmischung c = 1 erzwingt. Nein: Der Projektor ist der komplexe Punkt c = i, dort verschwindet der Spin-1-Term. c = 0 und c = ±1 sind genau die Fälle fester σ-Parität (gerade, ungerade); c = 1 heißt invariant unter Cσ (Tausch Spin 1 gegen Spin 2). Die H99-Verschiebung π/12 ist der Paritätstausch. Offen bleibt, warum der Term des geladenen Sektors Cσ-symmetrisch ist, und die gemeinsame Beimischung tan 2x = 0,0793. Nicht blind. OP3 und OP4 bleiben offen.

**Test H170, 26.11.2026 (k365):** Für OP3 und OP4, zur Frage des Autors, was die Multiplikation von c mit −i bewirkt. Sie ersetzt e₇ durch i·e₇ (Quadrat +1): Die Ebene bekommt die Signatur (1,1), die Ladungsmischung wird ein Schub, die Chiralitätsprojektoren sind der Lichtkegel. Am Projektorpunkt ist die quadratische Form holomorph; ihr Realteil ist der neutrale, ihr Imaginärteil der geladene Term, und −i führt vom einen zum anderen (gefaltet π/12 aus H99). Nicht gezeigt ist, dass die Ebene Raumzeit ist. Ein Zahlenvergleich mit β_sym gab einen Beinahe-Treffer bei 7·10⁻⁴, der als Gleichung ausgeschlossen ist. Offen: warum der geladene Sektor den Imaginärteil liest, und der Versatz x. Nicht blind. OP3 und OP4 bleiben offen.

**Test H171, 26.11.2026 (k366):** Für OP3 und OP4. Die Achteldrehung aus r13 neu (K = ⅔) und die aus H170 (Schritt neutral → geladen) sind zwei verschiedene Drehungen: polar und azimutal, mit verschiedenen Einheiten. Beide sind Fixachsen eines Tauschs (J, Cσ); zusammen geben sie den Baumpunkt des geladenen Sektors, auf einem Zweig den Oktanten. K = ⅔ und c = 1 kommen nicht aus einer Operation. Bilanz: Seit H167 wurde die Setzung umformuliert, nicht entfernt. Offen: warum Cσ im geladenen Sektor gilt, und der Versatz x. OP3 und OP4 bleiben offen.

**Test H172, 26.11.2026 (k367):** Für OP3 und OP4. Die Regel „Phasenlage linear in der Ladung“ (χ = |Q|·π/4, Versatz x), auf Quarks ausgedehnt, ist widerlegt: δ_d = 0,100 und δ_u = 0,052 bei M_Z liegen 128σ und 25σ neben dem nächsten vorhergesagten Wert. K = ⅔ gilt für Quarks ohnehin nicht, und δ hängt dort von der Skala ab. Die Lepton-Lesart unter H99 ist nicht berührt. Offen: warum die Lepton-Struktur für Quarks nicht gilt (Kandidat Farbe). Nicht blind bezüglich der Daten. OP3 und OP4 bleiben offen.

**Test H173, 26.11.2026 (k368):** Für OP3 und OP4, Strang Mischung. Mit der Ein-Feld-Form (gleiche Diagonale) für das neutrale Feld ist der in k262 freie Drehwinkel festgelegt: Er folgt aus der Neutrino-Phase δ_ν. Am Baumwert π/6 ist die Mischung exakt tribimaximal; der Versatz x erzeugt θ₁₃. Quantitativ widerlegt: sin²θ₁₃ = 0,0143 gegen 0,0225 (−14,7σ), mit der Maske (Variante A) kein Fall innerhalb 3σ, gemeinsame Anpassung von R und θ₁₃ χ² = 58. Die Ein-Feld-Form ist eine Setzung. OP3 und OP4 bleiben offen.

**Erkundung k369, 26.11.2026 (nicht blind):** Für OP3 und OP4, Strang Mischung. Die Abweichung bei θ₁₃ aus H173 ist eine Lücke im Phasenversatz: Die Mischung verlangt x_th = 0,0649, die Massen geben 0,0396 (geladene Leptonen) bzw. 0,0434 (R) her (Faktor 1,5 bis 1,64; 7,7σ). Der Drehwinkel hängt exakt nicht vom Koide-Wert der Neutrinos ab. Vier mögliche Quellen sind beziffert (K_ν = 0,629; Diagonale 4 bis 5 % ungleich; zweites kleines ε ≈ 0,02 bis 0,03; Drehung der geladenen Leptonen um 0,045 bis 0,052), keine ist hergeleitet, jede kostet mindestens eine freie Zahl. Offen bleibt, welche Stelle die Algebra festlegt. Kein OP geschlossen.

**Test H174, 26.11.2026 (k370):** Für OP3 und OP4, Strang Mischung. Eine Beimischung der neutralen Form bei den geladenen Leptonen (η = ±tan x, ±tan 2x) liefert die nach k369 nötige e–μ-Drehung nicht: kein Zweig verträglich, der beste verfehlt θ₁₂ um 10,6σ; Baumpunkt plus Beimischung widerlegt. Der nötige Term steht rund 78° gegen die neutrale Form und ist zur Hälfte imaginär-antisymmetrisch. Offen: woher ein solcher Term kommt. Kein OP geschlossen.

**Test H175, 26.11.2026 (k371; Erkundung k372, Nachtrag k373):** Für OP3 und OP4, Strang Mischung. Die s–v-Kopplung bei den geladenen Leptonen kann die Mischung mit zwei freien Zahlen treffen (χ² = 2,0), ist aber nicht ausgezeichnet und allein in einer Richtung nicht ausreichend. Die ℤ₃-brechenden Eingaben zerfallen in drei, die θ₁₃ bewegen, und fünf, die θ₁₂ und die Massenstruktur bewegen. Nachträglich: κ = tan x in Richtung (K₁ + K₂)/√2 trifft R und alle drei Winkel mit einer Zahl (χ² = 2,9), verlangt aber x = 0,0448 statt 0,0396 (5,7σ). Offen: Herkunft von Richtung und Stärke; ob Neutrino- und Lepton-Versatz gleich sind. Kein OP geschlossen.

**Erkundung k374 und Vorab-Notiz H176, 26.11.2026:** Für OP3 und OP4. Je Sektor sind zwei Stellgrößen für die Massen nötig (K, δ) und für jede Mischung ein Bruch der Dreiersymmetrie von 0,08 bis 0,17 der Diagonale, überwiegend reell symmetrisch; CKM hat den Baumwert Einheitsmatrix. Reelle zirkulante Formen (HS(0)) kennen nur δ = 0 oder π/3. Nachträgliche Beobachtung: δ halbiert sich grob von Neutrinos über Leptonen und Down zu Up (nicht getestet, skalenabhängig). H176 schreibt den Ein-Zahl-Kandidaten für die Leptonmischung für künftige Daten fest. Kein OP geschlossen.

**Test H177, 26.11.2026:** Für OP3 und OP4. Die grobe Halbierung der Phase von Sektor zu Sektor (k374) wird bei keiner gemeinsamen Skala zwischen M_Z und der Planck-Skala exakt; δ_d und δ_u laufen gegenläufig und nur um wenige Prozent. H177 ist widerlegt. Die Quarkzahlen (K, δ) bleiben unerklärt; OP3 und OP4 bleiben offen. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/konfigurationen_h177/`.

**Erkundung k376, 26.11.2026:** Für OP3 und OP4. K ≠ ⅔ bei den Quarks ist ein Bruch des Frame-Tauschs J bei erhaltener Dreiersymmetrie (θ − 45° = 3,1° Down, 7,2° Up); ein Bruch der Dreiersymmetrie müsste dafür exakt die Stärke √(9K − 6) = 0,85 bzw. 1,41 haben, weit mehr als die Mischung braucht. Warum J nur bei Quarks gebrochen ist, ist offen. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/quarks_k376/`.

**Test H178, 26.11.2026:** Für OP3 und OP4. J legt θ = 45° nur in der farblosen Ebene fest (J² = +1 dort, J² = −1 auf den Farbrichtungen); für Felder mit Farbanteil ist der Winkel frei. Damit ist erklärt, warum K = ⅔ nur bei den Leptonen gilt. Die Größe der Quarkabweichung bleibt angepasst (zwei Koeffizienten, gesetzter Farbanteil). OP3 und OP4 bleiben offen. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/farbe_h178/`.

**Erkundung k378, 26.11.2026:** Für OP3 und OP4. Ein Farbtriplett hat keinen gebrochenen Farbanteil (sin²α = 1); die Setzung aus H178c ist zurückgenommen. Die Farbe erklärt den Unterschied zwischen Up und Down nicht und verschiebt bei gleich ausgerichteten Kopien auch δ nicht. ρ_d, ρ_u und die Abstände x vom masselosen Punkt bleiben unerklärt. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/farbanteil_k378/`.

**Test H179, 26.11.2026:** Für OP3 und OP4. Standarderwartung geprüft: Eichladungen ändern K nicht; kein Ladungsgesetz trennt Up und Down. Die Georgi-Jarlskog-Relation trifft die Down-Konfiguration auf 0,3 bis 5 %, ist nach den vorab gesetzten Kriterien aber widerlegt. Up bleibt frei. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/standardphysik_h179/`.

**Erkundung k380, 26.11.2026:** Für OP3 und OP4. Vier Sektoren (zwei farblose Ebenen, zwei Farbblöcke) gibt es erst auf HS(4); J legt nur den Sektor mit Kopienrichtung U auf K = ⅔ fest. Offen: Zuordnung der Sektoren, die Koeffizienten der Farbblöcke und ob K_ν = ⅔ gedeckt ist (Weggabelung für den Autor). Quelle: `notes/research/hilbert_shift_felder_2026_11_24/hs_stufe_k380/`.

**Test H180, 26.11.2026:** Für OP3 und OP4. Mit freiem K_ν legen R und die Mischungswinkel K_ν = 0,660 (0,634 bis 0,701) fest; die Setzung K_ν = ⅔ ist innerhalb des Modells von den Daten gestützt. Alternative ohne kleine Drehung (K_ν = 0,629, χ² = 8,2) nicht ausgeschlossen; JUNO trennt über sin²θ₁₂. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/neutrino_k_h180/`.

**Erkundung k384, 26.11.2026:** Für OP3 und OP4. Die endliche Symmetrie S₃ von 𝕊 verknüpft die zwei Farbblöcke als Dublett; U = e₇ bricht sie auf ℤ₂, der Unterschied der Blöcke bleibt ein freier Koeffizient (keine Zahl für Up). Die Ladung Q₀ trennt die Blöcke nicht (je ⅓ und ⅔); offen ist, ob Up gegen Down der Blockindex oder der Ladungs-Eigenraum ist. Nichts geschlossen.

**Test H182, 26.11.2026:** Für OP3 und OP4. In ℂ ⊗ 𝕆 lässt J genau im Farbblock eine hermitesche Form zu, die die Ladungen ⅓ und ⅔ verschieden gewichtet, und keine im Farblosen: K_ν = K_e bleibt geschützt, θ_u ≠ θ_d ist erlaubt. Die Größe des Unterschieds (zwei Verhältnisse) ist angepasst. Teil b in der vorab geschriebenen Form widerlegt (bilineare Form im Farblosen). Nichts geschlossen.

**Test H183, 26.11.2026:** Für OP3 und OP4 (Feldgleichung). Mit einem Feld und invariantem Potential bis Grad 4 sind Leptonzustand und Quarkzustand nie zugleich stabil (widerlegt; konvexes Programm, Grund exakt: Vorzeichen von b₂). Offen: ein Vakuum mit Schwingungen, getrennte Felder oder höherer Grad. Nichts geschlossen.

**Test H184, 26.11.2026:** Für OP3 und OP4 (Feldgleichung, Lesart „ein Vakuum, Sektoren schwingen“). Um das zirkulante Leptonvakuum in H₃(𝕆) haben die
Farbschwingungen drei Frequenzen je sechsfach (hermitesche Zirkulante, feste Fourier-Richtungen); mit der Spiegelung τ sind zwei gleich. Drei freie
Größen für drei Massen, keine Zahl vorhergesagt. In F₄-invarianten Potentialen sind die Farbschwingungen masselos; ihre Frequenzen kommen nur aus
Termen, die U auszeichnen (nachträglich). Offen: Up und Down im komplexen Feld, Stabilität des Vakuums, was α und β festlegt. OP3 und OP4 bleiben
offen. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/schwingungen_h184/`.

**Test H185, 26.11.2026:** Für OP3 und OP4. Im komplexen Feld ℂ ⊗ H₃(𝕆) gibt es um das Leptonvakuum zwei Sätze von Farbschwingungen (Ladung ⅓, ⅔).
Erlaubt sind sechs ladungserhaltende und sechs ladungsmischende Massenterme; die mischenden entfallen nur mit einer Phasensymmetrie auf den
Farbrichtungen. Up ≠ Down verlangt die Brechung der ℂ-Konjugation; Potentiale aus Jordan-Spuren liefern sie nicht (H185d widerlegt), nötig ist ein
Term mit dem Ladungsoperator. Keine Zahl vorhergesagt. OP3 und OP4 bleiben offen. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/updown_h185/`.

**Test H186, 27.11.2026:** Für OP3 und OP4. Elf Terme mit dem Ladungsoperator bis Grad 4: Sie spannen alle drei Richtungen des Unterschieds zwischen
Up und Down auf (keine Vorhersage), und kein einzelner trifft die Daten (nächster 1018σ). Nachträglich: Der gemessene Unterschied liegt fast ganz auf
dem Produkt der zwei Vakuum-Eigenwerte des Paars. OP3 und OP4 bleiben offen. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/ladungsterm_h186/`.

**Test H187, 27.11.2026:** Für OP3 und OP4. Terme mit Adjunkter und Kreuzprodukt liefern l_k, l_k² und das reine Produkt l_i l_j (bestätigt), aber
weder eine noch zwei Funktionen je Sektor geben die sechs Quarkmassen; Down wird nie getroffen (bester Abstand 11,8σ). Bilanz H184 bis H187: Zahl und
Form der Zustände folgen, die Massen nicht. Offen: Ableitungsterme oder andere HS-Stufe. OP3 und OP4 bleiben offen. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/adjunkte_h187/`.

**Test H188, 27.11.2026:** Für OP3 und OP4. Die Ableitungsterme K₁ bis K₄ tragen zu kleinen Schwingungen um ein ruhendes Vakuum nicht bei (exakt,
nicht blind). Eine kinetische Normierung aus dem Vakuum trifft mit einer Potentialfunktion nicht (widerlegt), mit zweien so oft wie der Zufall
(63 %, ohne Urteil). Nachträglich: eine gemeinsame Form m ∝ (a·l_k + b·l_k²)/(l_i + l_j)² trifft beide Sektoren, je Sektor zwei angepasste Zahlen,
kein Test. Offen: bewegtes Vakuum (dort wirken K₁, K₂, K₄ in zweiter Ordnung) oder Wechsel der Lesart. Beide Probleme bleiben offen.

**Test H189, 27.11.2026:** Für OP3 und OP4. Bei drehendem Vakuum ändern K₁ bis K₄ nur die Ausbreitung der Farbschwingungen (K₂: 2(l_i − l_j)²,
K₄: −2(l_i² + l_j²) − 4l_k²), für beide Ladungen gleich; die Ruhefrequenzen bleiben. Die daraus folgende träge Masse trifft die Quarkmassen nicht
(bester Abstand 14σ, widerlegt). Die Lesart „Quarks als Farbschwingungen um das Leptonvakuum“ hat damit in sechs Tests keine Quelle für die
Massen geliefert. Beide Probleme bleiben offen.

**Test H190, 27.11.2026:** Für OP3 und OP4. Eine Drehung des Vakuums in der Ebene zweier Generationen koppelt zwei der drei Farbschwingungen
gyroskopisch und kann eine Frequenz beliebig klein machen (hergeleitet, für beide Ladungen gleich). Gegen die Daten trifft Down allein (2,5σ),
Up nie (7,1σ), keine gemeinsame Form trifft beide (widerlegt). Bilanz H184 bis H190: Die Lesart „Quarks als Farbschwingungen um das
Leptonvakuum“ ist in allen benannten Wegen geprüft, ohne Quelle für die Massen. Beide Probleme bleiben offen.

**Test H191 und Erkundungen k398, k399, 27.11.2026:** Für OP1. Auf der nachgezogenen Maschine (Coprozessor Stufe 2) wurde eine Schleife über Bänder verschiedener Spins gerechnet: Erzeugt sie als Gewichtsprofil die Casimir-Fläche √(j(j+1))? Nein (widerlegt, 0 von 12 Gitterpunkten; ohne Drehung kommt exakt die glatte Fläche j+½ heraus). Das Profil folgt den Clebsch-Gordan-Faktoren (Abfall 1/k), nicht der Casimir-Fläche (1/k²). Primzahl-Rauschen (k398) wirkt wie Zufallsrauschen gleicher Streuung; die Riemann-Vermutung gibt nur Fehlerschranken für π(x), keine Formel für Primzahlen und keine Folge für RSA/ElGamal. Geometrie-Erkundung k399: Möbiusband = Spinor-Vorzeichen, Band am Äquator = Clifford-Torus, mehrere Bänder = platonische Winkel, Turmstufen = Hopf-Faserungen; eine Zahl entsteht erst mit einem hergeleiteten Gewicht je Band und Spannungsgesetz. OP1 bleibt offen.

**Test H192, 27.11.2026:** Für OP3 und OP4 (Richtung „Lesart wechseln“: Quarks auf eigener HS-Stufe). Fünf Bänder als HS-Stufen auf einer Sphäre, Gewicht nach Dimension, Abstoßung 1/sin: Das vorab benannte Paar 𝕆–𝕊 trifft den Oktant (89,5°, stabil über vier Gewicht/Gesetz-Wahlen), aber das Paar ℂ–ℍ (49°) trifft keinen Companion-Winkel und läuft mit der Wahl von Gewicht und Gesetz (49–59°). Teilweise: Die Geometrie gibt die Oktant-Struktur, nicht die kleinen Winkel. Die Lesart „Winkel aus der Lage der HS-Stufen auf einer Sphäre“ ist erledigt; die Weggabelung getrennte Felder je Stufe liegt beim Autor. OP3/OP4 bleiben offen.

**Test H214, 27.11.2026:** Für OP3/OP4, Fortsetzung nach H213 (Massenschema). Polmassen sind das Schema des Rahmens: nur dort (und gleichwertig bei laufenden Massen je an eigener Skala) gilt K = ⅔, die Voraussetzung dafür, dass der Versatz x überhaupt definiert ist; laufende Massen an gemeinsamer Skala verfehlen K um 110σ bis 229σ (H154). Kein zulässiges Schema kann den Abstand x_ν − x_lepton schließen (verlangt wären +22,6 % in m_e/m_μ). R ist schemafest. Die M_Z-Lesart aus H213c entfällt; der Abstand bleibt 1,78σ und wird durch bessere Δm²₂₁-Daten entschieden. Python + Wolfram einig. OP3 und OP4 bleiben offen.

**Test H213, 27.11.2026:** Für OP4 (und OP3, Massenverhältnis), Fortsetzung nach H208. Der in H207 genannte 4,2σ-Abstand zwischen Neutrino-Versatz x_ν = 0,0434 (aus R) und Lepton-Versatz x_lepton = 0,0396 war ein Fehler im Nenner (Fit-Unsicherheit 0,00091 aus H175 statt σ(x_ν) = 0,00213 aus R). Richtig **1,78σ** (Monte Carlo 1,79σ), mit laufenden Massen bei M_Z 1,22σ; invertierte Ordnung bietet keinen näheren Zweig. Urteil: trägt — keine signifikante Spannung zwischen den Sektor-Versätzen. Offen im Mischungs-Strang bleibt die θ₁₂↔CP-Korrelation (H208). Python + Wolfram einig. OP3 und OP4 bleiben offen.

**Test H208, 27.11.2026:** Für OP4 (Mischungswinkel), Fortsetzung nach H207 (Autor „mach das" — θ₁₂/TM1-Problem). Senkt eine struktur-erhaltende Deformation sin²θ₁₂ von 0,3195 (+2,5σ) auf 0,3036, ohne θ₁₃, Massen und maximale CP zu brechen? **Befund: teilweise.** Die feste Spalte v₀=(1,0,1)/√2 ist exakt Eigenvektor von N̂ für jedes b,c (Wolfram, λ=1+c), |U_e1|²=⅔ fest ⇒ sin²θ₁₂=(1−3s₁₃)/(3(1−s₁₃))=0,318 (TM1). Nicht starr: ein erlaubter Zusatzterm (S+d) senkt bei erhaltenen Massen+maximaler CP auf 0,3155 (+1,9σ), nicht auf den Zentralwert. Tiefer nur gegen die maximale CP-Verletzung — massenerhaltender θ₁₂-Boden springt von 0,234 (|sinδ|≈0,65) auf 0,3155 (|sinδ|≥0,8). Daten bräuchten |U_e1|²=0,681 (bricht Ein-Feld-Form). Neue testbare Korrelation: θ₁₂≳0,315 + maximale CP **oder** θ₁₂ zentral + submaximale CP (JUNO + DUNE/T2K). Zusatzterm S+d erlaubt, nicht hergeleitet; Korrelation nachträglich. Python (numpy), Wolfram exakt. Teilweise nicht blind. OP4 bleibt offen.

**Test H207, 27.11.2026:** Für OP4, Fortsetzung nach H206 (Stärke / H168-Spannung). **Befund: die H168-Spannung war ein Richtungs-Artefakt.** Mit der massenerhaltenden Richtung K₂ (H206) fällt der gemeinsame Versatz für θ₁₃ auf x\* = 0,0409, nur 1,5σ vom Lepton-Versatz x_lepton = 0,0396 (H176 nannte 5,7σ mit der Halbierenden). Der reine H168-Versatz (x = x_lepton überall, null Parameter) gibt sin²θ₁₃ = 0,0216 (−1,5σ), sin²θ₂₃ = 0,494 (+1,4σ), sin δ ≈ 1 — nur sin²θ₁₂ = 0,320 (+2,5σ, TM1) daneben. Die Stärke ist also (fast) der gemeinsame Versatz; θ₁₃/θ₂₃/δ sind null-parametrig innerhalb ~1,5σ. Rest-Spannung verschoben: 4,2σ zwischen Neutrino-R-Versatz (0,0434) und Lepton-Versatz (0,0396), plus sin²θ₁₂ (TM1). Python (numpy). Teilweise nicht blind. OP4 bleibt offen.

**Test H206, 27.11.2026:** Für OP4 (Mischungswinkel), Fortsetzung nach H205 („weiter"). Welche Richtung in der Ebene ⊥ v₀ ist strukturell erzwungen? **Befund: eindeutig K₂ (massenerhaltend), aber θ₁₂ ungelöst.** In der zirkulanten Eigenbasis (T-Eigenwerte 1, ω, ω²) ist diag(K₂) = {0,0,0}, diag(K₁) = {0, −1/√3, +1/√3} ≠ 0 (Wolfram exakt); die Massen-Erhaltung erzwingt ψ = 90° (K₂) eindeutig. Mit H205 ist die θ₁₃-Richtung vollständig strukturell bestimmt (nur Stärke/Vorzeichen frei). K₂ sagt nahezu maximales θ₂₃ und maximale CP-Verletzung voraus (θ₂₃=45°, |sin δ|=1 in erster Ordnung; phys. Stärke 0,494/0,9998) und trifft θ₁₃, lässt aber sin²θ₁₂ = 0,320 zu hoch (+2,5σ, TM1-Problem). Die gefittete Halbierende (K₁+K₂)/√2 (H176) senkt θ₁₂, bricht dafür Massen-Erhaltung (Koide 1,0→0,985) und CP (|sin δ|→0,964) — nicht strukturell. Bilanz gezogen: θ₁₃-Richtung hergeleitet; offen bleiben die Stärke (H168-Spannung, 5,7σ) und sin²θ₁₂ (TM1). Python (numpy), Wolfram exakt. Teilweise nicht blind. OP4 bleibt offen.

**Test H205, 27.11.2026:** Für OP4 (Mischungswinkel), vom Autor gewählter Wechsel zum Mischungsstrang („erstmal die winkel"). Ist die θ₁₃-Korrekturrichtung geometrisch erzwungen? **Befund: erzwungen, exakt.** v₀ = (1,0,1)/√2 ist Eigenvektor der neutralen Form N̂ für jedes b, c (feste Spalte, baumunabhängig); die A-ungeraden (Ladungs-)Generatoren K₁, K₂ haben Achsen exakt senkrecht zu v₀ und spannen (Rang 2) genau die Ebene ⊥ v₀ auf (die Rotationen, die v₀ kippen = θ₁₃ öffnen); (K₁+K₂)/√2 halbiert die beiden übrigen Baum-Richtungen exakt (45°). Die Richtungsklasse der θ₁₃-Korrektur im Ladungssektor ist damit hergeleitet; Stärke, Vorzeichen und der Winkel in der Ebene bleiben frei, die H168-Spannung offen. Kein Datensieg: nach H175 verlangen die Daten den Ladungssektor nicht (erlaubter Raum 5-dim) — strukturelle, keine Datenauszeichnung. Python (numpy), Wolfram exakt. Teilweise nicht blind. OP4 bleibt offen.

**Test H204, 27.11.2026:** Für OP3/OP4, vom Autor gewählte Weggabel nach H203 (Elter-F4-Darstellung). Sind B (ladungsgerades l_k²) und D (ladungsungerades l_k²) zwei Zweige **einer** höheren F₄-Darstellung, deren Verzweigung D/B festlegt? **Befund nein.** Die unter der Ladung kovariante l_k²-Operatoralgebra auf dem Farbblock ist exakt **2-dimensional** ({1, iL_U}, (iL_U)² = 1; Wolfram: L_U² = −1), mit genau zwei minimalen Idempotenten P_up, P_dn (Spur je 18, orthogonal, vollständig). Eine **einzelne** Darstellung erzwingt D/B nur diskret {0, +1, −1, ∞}; der scharfe Datenwert D/B = 1,0085 ± 0,0010 liegt **8,5σ** vom nächsten (+1) entfernt ⇒ eine zweite Komponente nötig. Zudem liegen B (Feldgrad 5) und D (Feldgrad 4) in **verschiedenen** F₄-Tensorgraden (Sym⁵ vs Sym⁴) ⇒ keine einzelne irreduzible F₄-Darstellung trägt beide. D/B ist eine freie relative Normierung, kein Clebsch–Gordan-Verhältnis. Bestätigt H202 (Rang 4), schließt die Elter-Route. Teilweise nicht blind (Grad-Trennung aus H201; neu: Branching-Lesart + diskret-vs-Daten-Abgleich). Python (numpy/sympy), Wolfram exakt. OP3/OP4 bleiben offen. Verbleibende Weggabeln: Mischung-Strang oder ruhen.

**Test H203, 27.11.2026:** Für OP3/OP4, vom Autor gewählte neue Eingabe nach H202 (Lepton-Kopplung). Binden die Lepton-Massen / δ die Quark-Kopplungen? In der Lesart „ein Vakuum, Sektoren schwingen" (H184): ein F₄-invariantes, W₀-stationäres Potential (bindet die Leptonen) macht alle Farbmoden masselos (Regel 2(v′(l_i)−v′(l_j))/(l_i−l_j), Wolfram exakt); 7 der 13 Spur-Invariant-Kopplungen ändern die Quark-(Farb-)Frequenzen, lassen aber den farblosen Lepton-Sektor (zweite Variation + Gradient) exakt unberührt. **Befund nein:** der Lepton-Sektor ist blind gegen die Quark-Kopplungen (Quarks = F₄→SU(3)-Brechung über U). δ ist geteilt (steckt in den l_k), legt A/B/C/D nicht fest; D/B bleibt frei. Lepton-Kopplung ist nicht die bindende Eingabe. Python/numpy, Wolfram exakt. OP3/OP4 bleiben offen.

**Test H202, 27.11.2026:** Schritt (2) für OP3/OP4 — Abschluss des chiralen Strangs. Folgt D/B = 1,0085 aus den Strukturkoeffizienten, oder ist der ~0,9-%-Rest frei? Die Abbildung von acht Invariant-Kopplungen (gerade F4-Invarianten, ungerade H186-Formen) auf (A, B, C, D) hat **Rang 4** (numpy + Wolfram; gerade → nur (A,B), ungerade → nur (C,D), Blöcke 2+2); jede Basis mit ≤ 3 Kopplungen ist verworfen (bestes χ² = 8 312 gegen 7,91 bei 4); minimal nötig 2 gerade + 2 ungerade = 4 Kopplungen = 4 Koeffizienten. **Befund: D/B frei**, der ~0,9-%-Rest ist ein Eingabewert. Damit schließt der Strang: weder Grad (H201), Symmetrie (H197), Laufeffekt (H199), globale Holomorphie (H200) noch minimale Invariant-Zahl (H202) legt die Quark-Kopplungen fest. Alle Bausteine identifiziert, Kopplungen frei; ein nächster Schritt braucht eine neue Eingabe (Lepton-Kopplung / Elter-Darstellung / ruhen) — dem Autor vorgelegt. Python/numpy, Wolfram exakt. OP3/OP4 bleiben offen.

**Test H201, 27.11.2026:** Fortsetzung für OP3/OP4. Ist die Chiralität der Quintik (H200) eine **Grad-Selektion** (nur der höchste l_k-Grad chiral)? Die vier Massenkoeffizienten nach Feldgrad zerlegt (sympy + Wolfram exakt): ladungsgerades l_k² (B) erst bei Grad 5, ladungsungerades l_k² (D) schon bei Grad 4; linearer Term mit geradem Anteil (A, Grad 3) und ungeradem (C, Grad ≤ 4). Ein chiraler Term braucht B und D aus **einem** Grad — sie kommen aus verschiedenen (5 bzw. 4), also ist „Top-Grad = chiral" **keine Grad-Ordnung**. Der Fit bestätigt: saubere Grad-Selektion (C = 0, D = B) ist χ² = 11 206 verworfen, weil C 91σ von 0 entfernt ist (C/A = −2,056; linearer Term ladungsgespalt, weder blind noch chiral). **Befund nein:** D ≈ B ist eine gradübergreifende Zahlen-Koinzidenz; der ~0,9-%-Rest (D/B − 1) ist der Grad-4/Grad-5-Versatz. Python/sympy/numpy, Wolfram exakt. OP3/OP4 bleiben offen.

**Test H200, 27.11.2026:** Fortsetzung für OP3/OP4. Kann die Chiralität der Ladung (P_up, H198) ein **Strukturprinzip der Feldgleichung** sein (ist die Feldgleichung holomorph unter der Ladung)? Drei Modelle am Quarkdatensatz, numpy und Wolfram exakt einig. **Global holomorph: nein** — ein ganz aus P_up gebauter Massenzähler macht die Down-Quarks masselos (P_up auf dem Down-Raum ist 0; χ² = 4,5·10⁴, 77–181σ). **Gradselektiv (nur die Quintik chiral): trifft das Muster (b_down = 0), aber nur näherungsweise** — strikt D = B ist bei ~9σ verworfen (χ² 320,7 dof 3 gegen 7,91 frei; D/B = 1,0085, ~0,9 % über dem RG-Budget 0,4 % aus H199). **Teilweise:** Chiralität ist dominant, approximativ und gradselektiv, kein globales Prinzip. Offen bleibt, warum gerade der Grad-5-Term chiral koppelt und woher der ~0,9-%-ladungsblinde Rest kommt. Python/numpy/scipy, Wolfram exakt. OP3/OP4 bleiben offen.

**Tests H198/H199, 27.11.2026:** Für OP3 und OP4 (beide vom Autor gewünschten Richtungen nach H197). **1a (H198):** Der Up-Typ-Projektor aus H197 ist exakt **P_up = ½(1 + i·L_U)** (L_U = Linksmultiplikation mit U = e₇; aus Q₀ = ½ + (i/6)L_U, H182) — der Projektor auf eine **Chiralität der Ladungs-U(1)** (Spur 18, (iL_U)² = 1, P_up² = P_up; Wolfram exakt). Damit ist „Down linear" (D = B) äquivalent dazu, dass das l_k²-Massenglied **holomorph (chiral) unter der Ladung** ist: nur die chirale Kopplung gibt b_down = 0 (ladungsblind D = 0, J-Form Q₀−½ gibt D/B = −1). Teilweise: P_up ist mit einem bekannten Objekt identifiziert und D/B auf eine Symmetrieannahme (Chiralität) reduziert; der F4-Rahmen erlaubt die Chiralität, erzwingt sie aber nicht (H178: U(1) nicht gefordert, Kinetik ladungsblind). **1b (H199):** 1-Schleifen-SM-RGEs von M_Z bis zur Planck-Skala — D/B läuft nur von 1,0085 auf 1,0123 (0,4 % über 17 Dekaden), bleibt nahe 1, fern von 0/⅓/−1 (Befund nein). Die Skalenstabilität stützt 1a: D = B ist ein struktureller Zug, kein Laufeffekt. Erste Deutung der Up/Down-Stärke-Asymmetrie; offen bleibt, warum der Massenterm chiral ist, während die Kinetik ladungsblind ist. Python/numpy/scipy/sympy, Wolfram exakt. OP3/OP4 bleiben offen.

**Test H197, 27.11.2026:** Für OP3 und OP4 (erzwingt eine Symmetrie D = B, ist „Down linear" aus H196 Auswahlregel oder Fit?). Befund: **nein, kein Symmetriezwang.** (1) B (ladungsgerades l_k²) braucht eine F₄-Invariante vom Grad 5, D (ladungsungerades l_k²) existiert schon bei Grad 4 (H186-Krümmungen c4/c5, c7/c9, c11 tragen −⅓, +⅙, −⅙ mal l_k²) — verschiedener Grad, verschiedene Invarianz, unabhängige Kopplungen (Rang 2, D/B frei). (2) Die einzige von J (H182) ausgezeichnete ladungsungerade Form ist Q₀−½ (J-Eigenwert −1, gibt antisymmetrisches D/B = −1); D = B entspricht dem Up-Typ-Projektor P_up = 3(Q₀−⅓), der nicht J-kovariant ist (J bildet P_up auf P_down ab — die Up↔Down-Vertauschung, die der Farbblock nicht hat). (3) Die Daten verlangen scharf D/B = 1,009 ± 0,001 (2σ-Breite 0,002); die symmetrienahen Werte {0, ⅓, −1} liegen bei Δχ² ≈ 6·10⁴, fester-D/B-Fit und Kontrolle treffen in 0,0 %. „Down linear" ist damit eine empirische Auswahlregel, die der Rahmen nicht erzeugt; der Befund benennt das fehlende Objekt (P_up), das nur aus einer neuen Eingabe (Beziehung zu bekannter Projektgröße, oder Lauf der Kopplungen) kommen kann. Python/sympy, Wolfram exakt. OP3/OP4 bleiben offen.

**Test H196, 27.11.2026:** Für OP3 und OP4 (verschiebt der Ladungsterm das Quintik-Glied für Up anders als Down?). H182 gibt den Ort: Up und Down unterscheiden sich durch das Vorzeichen s = ±1 eines ladungsungeraden Terms. Modell m_s = [A·l_k + B·l_k² + s·(C·l_k + D·l_k²)]/(l_i+l_j)² mit dem H195-Nenner. Teilweise. Ein fester ladungsungerader Kandidat aus H186 (3 Parameter) trägt nicht (Up 237σ) — der H195-Nenner behebt H186 nicht. Die volle Struktur (4 Parameter) trifft (χ² 7,9): das ladungsungerade l_k² (D) ist nötig, Vorzeichen +, und D ≈ B, also b_up = B+D stark und b_down = B−D ≈ 0 — die Ladung macht Up quadratisch und Down linear. Strukturell ist die Frage mit Ja beantwortet (der Unterschied sitzt im Vorzeichen eines ladungsungeraden l_k²-Terms), quantitativ bleibt es ein Fit: die vier Parameter sind H194 umparametrisiert, kein fester Kandidat trägt, D ≈ B ist nicht erzwungen. OP3/OP4 bleiben offen.

**Erkundung k405, 27.11.2026:** Für OP1 (Einordnung, kein Fortschritt). Eine Stufe HS(−1) unter ℝ gibt es in der Regel des Turms nicht. Das
Vorzeichen ℤ₂ ist die Einheitssphäre von HS(0); als Algebra ist es eine Spiegelstufe neben ℂ (j² = +1), deren Idempotent der HC-Projektor ist.
Größe ½ hat nur der Nullpunkt mit unsichtbarem Vorzeichen. Die Schleife L3 aus k395 ist exakt c ↦ c². Im glatten Vergleichsfall der Zählregel
sind die Gewichte 2^(−k) die formalen Dimensionen negativer Stufen; für die Casimir-Fläche des Postulats gilt das nicht. Keine Zahl, keine
Herleitung; OP1 bleibt offen.

**Test H195, 27.11.2026:** Für OP3 und OP4 (Herleitung der H188-Form aus der Feldgleichung). Zweite Variation um das Leptonvakuum. Nenner hergeleitet: Peirce-Zerlegung gibt W₀∘X = ½(l_i+l_j)X (exakt, verifiziert), eine W²-gewichtete kinetische Norm liefert damit den Nenner (l_i+l_j)². Zähler nicht hergeleitet: Die F₄-Krümmung wird auf dem festen Vakuum (Tr=3, K=⅔ ⇒ e₂=3/2) ein Polynom in l_k, dessen l_k² erst ab Potentialgrad 5 erscheint; die einfache hergeleitete Form A+B·l_k (Grad ≤4) verwerfen die Daten (Up 93σ), die H188-Form mit l_k² trifft, braucht aber Grad 5 und freie Koeffizienten. Teilweise: Der Nenner folgt aus der kinetischen Struktur, der Zähler ist feldgleichungs-fähig (ab Grad 5), aber nicht vorhergesagt — a, b und das Fehlen der Konstante bleiben Setzungen, Up/Down (verschiedene b/a) nicht erklärt. OP3/OP4 bleiben offen.

**Test H194, 27.11.2026:** Für OP3 und OP4 (Kartenwahl „H188-Form testen“). Der nachträgliche H188-Kandidat m ∝ (a·l_k + b·l_k²)/(l_i+l_j)² (l_k = Eigenwerte des Leptonvakuums, δ=2/9 aus den geladenen Leptonen) mit zwei vorab festgelegten unabhängigen Vorhersagen. (b) Gemeinsame Gestalt widerlegt: ein einziges b/a für beide Sektoren scheitert (80σ/75σ), die sektorweisen b/a (−57,9 und −0,085) liegen Faktor 680 auseinander (Up ~ l_k²/z, Down ~ l_k/z). (c) Spezifität bestätigt: nur Zuordnung B von sechs trifft (χ² 4,8/3,1), zufällige l-Tripel reproduzieren beide Sektoren in 0,0 % (auch mit eigener bester Permutation 0,00 %/5000). Gesamt teilweise: Die Form ist kein beliebiger Fit, sondern bindet die Quarkmassen spezifisch an die geladenen Leptonen — die erste Quark-Lesart mit mehr als einem reinen Fit. Grenze: die Funktionsform selbst ist nachträglich gewählt (nicht kontrolliert), je Sektor zwei Zahlen angepasst, Herleitung der Form offen. OP3/OP4 bleiben offen.

**Test H193, 27.11.2026:** Für OP3 und OP4 (zweite Weggabelung der Richtung „Lesart wechseln“: getrennte Felder je HS-Stufe statt gemeinsamer Geometrie). Jede HS-Stufe trägt ein eigenes Feld, die drei Generationen eines Sektors liegen auf drei aufsteigenden Stufen (ℂ,ℍ,𝕆,𝕊). Legt die Stufe die Skala fest (feste Regel aus Dimension, Casimir oder Zählregel-Gewicht, kein Fit je Feld), bleiben die Verhältnisse bei Faktor 1–2 (höchstens 16 exponentiell); die Quarks brauchen 20–589, bester Einzelsektor 154σ, keine gemeinsame Regel trägt Up ≠ Down (217σ). Widerlegt (die vorab offengelegte Erwartung). Freie Skala je Feld = sechs Zahlen für sechs Massen (inhaltsleer); 2000 erfundene Sätze treffen einen Sektor in 0,7 %, beide in 0,0 %. Damit sind nach „Lesart wechseln“ beide Gabeln geprüft: gemeinsame Geometrie (H192, teilweise) und getrennte Felder (H193, widerlegt). Die Zuordnung Stufe/Dimension (H178–H182) trägt die Sektorstruktur, aber keine Massenquelle. OP3/OP4 bleiben offen.

**Erkundungen k394 bis k396, 27.11.2026:** Für OP1, OP3 und OP4. Übersicht der Stellgrößen (k394): Jede Einzelzahl der Quarkmassen ist mit
einer Stellgröße erreichbar, zwei im selben Sektor nur für Up gut, alle vier nie. Selbstjustierende Schleife durch den HC (k395): Fixpunkt
b = ½ (Hopf-Punkt), nicht β_sym; Schranken durch Wiederholen löschen Übergänge, liefern aber keine Zahl. β_sym als Erwartungswert (k396): 1/γ_L
ist ½ plus der mittlere Flächenüberschuss der höheren Spins; das verlagert die Frage auf die Casimir-Fläche, die Postulat bleibt. Keine
Herleitung, alle drei Probleme bleiben offen.

**Test H181, 26.11.2026:** Für OP1 (Rolle von β_sym im HC). Der Zustand mit b/a = β_sym² (alte Lesart aus k292/k297) trägt als gemeinsamer Zustand die Ablesungen m_W, Ω_M, sin²θ₁₂ und die Maske nicht; widerlegt. Der Zahlentreffer κ → m_h = 124,8 GeV bleibt ohne Herleitung und trennt die Lesarten nicht. Quelle: `notes/research/hilbert_shift_felder_2026_11_24/zwei_lesarten_h181/`.

**Test H156, 26.11.2026 (k339):** Für OP3: Die Algebra verlangt μ_A² = μ_B² nicht. Die passende Symmetrie ist genau der Tausch J (Materie- ↔ Tachyon-Frame), der eine Isometrie, aber kein Automorphismus ist. K = ⅔ mit Skala ruht damit auf dem Postulat der Frame-Gleichberechtigung. OP3 offen.

**Runde r65, 26.11.2026:** H162 und k361 stehen als Runde v4.10.0-r65 im Companion. Für OP3/OP4: Weg A und das relative CP-Vorzeichen gelten für jede Ladungsachse und beide Ladungstypen; die Frage aus r64.2 ist damit beantwortet. Offen bleiben die Wahl der Achse (ψ-fest oder kopientreu), die Setzung der Seite und die dritte Generation. OP3 und OP4 bleiben offen.

**Erkundung k361, 26.11.2026:** Für OP4: Das relative CP-Vorzeichen von Leptonen und Quarks (H125 Stufe A) setzt voraus, dass dieselbe Seite der Sedenionen-Multiplikation die Familie in beiden Sektoren trägt; auf den Quarks sind beide Seiten zulässig und entgegengesetzt orientiert. Offen ist, ob eine Wirkung die Seite festlegt.

**Test H162, 26.11.2026 (k360):** Für OP3/OP4: Weg A und das relative CP-Vorzeichen (H125 Stufe A) hängen nicht an der Achse e₈, sondern nur an der Form der Ladung Q_u; sie gelten auch für e₇. Die Achse bleibt eine Setzung zwischen zwei Kriterien (ψ-fest: e₈; kopientreu: e₇). Zwei Generationen, nicht drei. OP3 und OP4 offen.

**Runde r64, 26.11.2026:** H128–H136 und H105 stehen als Runde v4.10.0-r64 im Companion. Für OP3/OP4 wichtig: Oktonionische, farbstabile Träger gibt es in 𝕊 nur senkrecht zur Verdopplungseinheit (H130), der Platzhalter CT-003 (Ladungsachse e₈) wird davon nicht gestützt; ob Weg A und das CP-Vorzeichen auf u = e₇ bestehen, ist nicht gerechnet. Der Tausch J aus r63 ist antilinear (J_B-Typ), nicht die Tachyon-Abbildung z ↦ iz. Für OP1: Der Feldgleichungs-Ansatz auf dem Turm legt weder β_sym noch eine Skala fest (H129, H132, H133, H135, H136). OP1–OP5 bleiben offen.

**Runden r62 und r63, 26.11.2026:** Die Befunde H138–H156 stehen jetzt als Runden v4.10.0-r62 (Kopien und Rest-Generation) und v4.10.0-r63 (Koide-Punkt) im Companion. OP3 und OP4 bleiben offen. Nicht gezeigt sind: dass Kopien Generationen sind (die Generationszahl bleibt Eingabe), dass die Rest-Generation ein physikalischer Zustand ist, woher δ = 2/9 kommt (Fit), woher die Skala kommt (Setzung) und das Postulat der Frame-Gleichberechtigung selbst (von Marc vorerst angenommen, nicht hergeleitet). Die Vorzeichen bleiben offen bis zur Feldgleichung.

**Test H157, 26.11.2026 (k340):** Für OP3, unter dem Postulat J: Nur gerade Ordnungen sind erlaubt, N(W) ist verboten. Im Drei-Felder-Modell bleibt δ bis Ordnung 10 bei 0 oder π/3; drei verschiedene Massen brauchen dort Ordnung 12. OP3 bleibt offen.

**Test H158, 26.11.2026 (k341):** Für OP3 und OP4: In der Albert-Algebra ist das P-invariante Vakuum eine Zirkulante mit Brannen-Eigenwerten. δ ist die Phase der Nebendiagonale (tan δ = v/s), K = ⅔ die gleiche Norm von Spur und Nebendiagonale (unter Postulat). 2/9 folgt nicht; offen ist, was v/s festlegt. OP3 und OP4 bleiben offen.

**Konjugation und Einheit, 25.11.2026 (Erkundung, nicht blind, k282):** Die Terme Tr(W∘σW) und Tr((CW)²) aus dem Verdopplungsschritt ℝ → ℂ brechen SU(3) → SO(3) → A₄ auch für das Potential. Je nach Vorzeichen ist das Vakuum ℤ₃, V₄ oder eine flache ℤ₂-Richtung; ein isoliertes ℤ₂ gibt es nicht. Offen: ob der Turm die Vorzeichen festlegt. OP3 bleibt offen.

**Runde r60, 24.11.2026:** Die Befunde k275, H127 und k277 stehen jetzt als Runde v4.10.0-r60 im Companion. OP3 und OP4 bleiben offen: Nicht gezeigt sind, dass die Plätze Generationen sind, die Einbettung von H₃(𝕆) in den Turm, die Massen und das Prinzip für die Vakuumausrichtung.

**Quark-No-go und xyz, 24.11.2026 (Erkundung, nicht blind, k277):** Solange A₄ exakt gilt, spüren die Quarks die Ladungsbrechung auf keinem SO(3)-verträglichen Weg (entartete Massen, V_CKM = 𝟙). Der kubische A₄-Term ist die Albert-Norm des ladungsgedrehten Flavons, N(CX) = −2v₁v₂v₃. Daraus allein folgt die ℤ₃-Ausrichtung. ℤ₂ braucht einen freien Koeffizienten. OP3 bleibt offen.

**Test H127, 24.11.2026 (blind, k276):** Die Ladungsbrechung der Familien-SO(3) aus k275 ist auf dem farbneutralen Teil H₃(ℂ) reiner Spin 3 (xyz-Tensor, exakt), also das Objekt, das A₄-Flavon-Modelle ansetzen (Stufe A bestätigt). Die Leckordnung in die Quarks (Stufe B) bleibt offen, weil die vorab gewählte Kopplung nur den f₄-Anteil weitergibt und L_e₇ senkrecht auf f₄ steht. OP3 bleibt offen.

**Trialität und drei Generationen, 24.11.2026 (Erkundung, nicht blind, k275):** In der Albert-Algebra H₃(𝕆) wirkt der Kommutant von G₂ als SO(3)-Vektor auf den drei Plätzen. Auf den Quark-Anteilen verträgt er sich exakt mit der Ladung, in der Leptonen-Ebene span(1, e₇) nicht; übrig bleibt genau A₄. Die Lücke Spin ½ gegen Spin 1 (k273) ist damit für Quarks geschlossen, für Leptonen auf eine Stelle eingegrenzt. OP3 bleibt offen. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/trialitaet/README.md)

**Drei Generationen rückwärts und nichtlineares Ursprungsfeld, 24.11.2026 (Erkundung, nicht blind, k273, k274):** Eine CP-Phase verlangt N ≥ 3 und bei N = 3 ein ε; der Turm hat ein dreidimensionales ε nur auf Im ℍ, das als Vektor (Automorphismen) wirken müsste. Die Verdopplungseinheiten über der Farbe geben Universalität, aber Dubletts. Ein nichtlineares Ursprungsfeld bringt eine Skala, ändert die Struktur nicht; für λ < 0 kippt es oberhalb ω/√|λ| in den gespaltenen Fall. OP3 bleibt offen. [Generationen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/generationen/README.md), [nichtlinear](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/nichtlinear/README.md)

**Turm rückwärts, 24.11.2026 (Erkundung, nicht blind, k270–k272):** Die Anomaliefreiheit verlangt im Turm-Modell N_c = 3 Leitern, also 𝕆 als Farbstufe; HS(2) allein ist anomal. Der Drehsinn von HS(1) wird ab HS(2) Konvention, als Bit bleibt links/rechts (r43). Jeder Hüllen-Übergang muss eine schwingende Richtung hinzufügen (g = −1); ein wachsender oder driftender Shift gibt gespaltene bzw. entartete Algebren mit Nullteilern. OP3 bleibt offen. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/README.md)

**Erzeugungsregel für den Hilbert-Shift-Turm, 24.11.2026 (Erkundung, nicht blind, k253):** Mit dem Feldwert in der Cayley–Dickson-Algebra A_n und der Grundbahn exp(uωt)ψ₀ liefern die Stufen HS(0) (Linie, a = b, zeitumkehrinvariant), HS(1) (Ellipse, Fläche π(a² − b²)), HS(2) (erste Holonomie −Ω/2) und HS(3) (Stabilisator su(3)). Ab HS(4) bleibt dim Der = 14 und die Kreisbahn schließt nicht mehr (Leck). Die Hüllen-Übergänge bekommen damit eine einheitliche Form; die Wahl von u je Stufe (Drehsinn, Achse, Richtung) bleibt gesetzt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/README.md)

**Drehsinn aus dem Lichtgewicht, 24.11.2026 (Erkundung, nicht blind, k250):** Eine Störung a ≠ b der Photon-Gewichte wählt den Umlaufsinn nicht. a − b ist unter ω ↦ ω² gerade und unter M ↔ T ungerade, verhält sich also wie τ, nicht wie ε. In der Referenzwahl r14.2 bleibt der Grundzustand für alle a, b reell, das Vorzeichen der Bargmann-Phase legt nur ω fest, und K = ⅔ gilt nur bei a = b. Die vorzeichenempfindliche Regel (vgl. H117) bleibt offen; prüfbar wäre ein relativer Drehsinn (r14.4). [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/drehsinn_lichtgewicht_2026_11_24/README.md)

**Restdrehung als Holonomie, 24.11.2026 (Erkundung, nicht blind, k246):** Die Lepton-Phase ΔΦ = γ_M·A ist im Kreismodell mit festen Gewichten keine Holonomie (Krümmung null). Mit Massen an den Bögen dreht der größte Formzyklus die Scheibe um genau −π, also A = ½ aus einer Rechnung statt aus der Wahl „eine Lichtquerung“. γ_M tritt nur als Kopplung des Zusammenhangs ein und bleibt eingesetzt; die Wahl des Zyklus bleibt offen. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/holonomie_restdrehung_2026_11_24/README.md)

**H117 (22.11.2026).** Zwei Umläufe tragen als endliches Vergleichsmodell. Der erste hält Kandidaten in einem vorläufigen Zustand fest, der zweite kann bei unterschiedlicher Zulässigkeit entgegengesetzte Oktantphasen wählen. Beide zulässigen Richtungen lassen den Ausgang mehrdeutig. Wolfram, MMA und beide HDL-Steuerungen bestätigen den Vergleich. Eine native vorzeichenempfindliche HC-/Routing-Regel ist offen.

**H116 (22.11.2026).** Der Companion führt bereits eine Vernam-artige Heuristik zur Rekonstruktion lokaler Persistenzregeln. Im idealen Oktantvergleich liefern entgegengesetzte Rückwege bei gleichen Überlappungsbeträgen signierte Schritte ±45°. Gleich häufige Gesamtphasen können auch durch konstante Einzelschritte entstehen. Die native Wahl des gerichteten Rückwegs und ihre Phasenauslese bleiben offen.

**H115 (22.11.2026).** Auf den geschlossenen J-ungeraden Generationszuständen hat der direkte Kompensator Rang null. Eine reelle Spiegelung einer Hälfte der komplexen Oktant-Nullgeraden erzeugt im Vergleich die Kette 6→5→4. Die Gram-Matrix lässt die reelle Phasenrichtung frei. Eine ambient antiunitäre Projektion kann Rang fünf auf einer anders eingebetteten, nicht invarianten Teilstruktur erreichen.

**H114 (22.11.2026).** Der Photonpunkt hat zum reinen Rand den Bures-Abstand π/4. Das Dublett am Photonpunkt erzwingt dennoch keine Bargmann-Phase des Generationsraums. Werden beide Größen identifiziert und die paarweisen Überlappungen festgehalten, fällt der komplexe Gram-Rang am Photonpunkt von drei auf zwei, reell direkt von sechs auf vier. Eine Fünferzwischenstufe und Stabilität brauchen zusätzliche Struktur.

**H113 (22.11.2026).** Die wörtliche Diagonale mit Spalten e₄,e₅,e₆ trägt bei farbneutralen Generationszeilen den Farbtyp des Tripletts und hat unter farbäquivarianten linearen Auslesen in ein Singulett Rang null. Die farbneutrale Restspalte hat drei Richtungen. Im H26-Vergleich ergänzt der schwache Quaternionfaktor in jeder Zeile das Paar aus Neutrino und geladenem Lepton. Die Massenfrage bleibt offen.

**Dixon-Kopien, 16.11.2026 (Runde r25, Idee des Autors):** Eine Dixon-Algebra trägt eine Generation, aber kein Generations-Qubit (r19). Auf dem Tensor-Shift weitergeschoben gibt HS(7) zwei Kopien (ein Qubit, flacher Oktant) und HS(8) vier Kopien, also Triplett plus Singulett. Das Spin-1-Dreieck im Triplett ist gebogen, und das Spatprodukt der drei Generationen liegt kanonisch im Singulett mit $\lvert\det V\rvert^2 = \det G$: Die vierte Kopie speichert die Biegung, ladungsneutral, als der gesuchte Levi-Civita-Träger. Offen: Auswahl der drei Zustände, Rest 0,0124. Zur Zulässigkeit (Runde r26): Mit einer gesetzten Verdopplungsregel nach dem Muster von HS(5) sind HS(7) und HS(8) zulässig und alle Kopienoperationen aus r25 leck- und schuldfrei; das stützt die Generations-Lesart nicht, es zeigt nur, dass sie den Atlas-Regeln nicht widerspricht. [Erkundung](../notes/research/op3_dixon_copies_2026_11_16/README.md). **H106 (16.11.):** Zwei parameterfreie Arten, das Singulett in die Generationszustände zu mischen (Gewicht ¼; Normalen-Paare), schließen den Rest 0,0124 nicht; widerlegt. **H107 (16.11.):** Auch eine verschachtelte Normierung HS(8) = HS(7) ⊕ HS(6) ⊕ HS(6) (Idee des Autors) schließt ihn nicht; bei Produktzuständen fällt die Normierung in einer HS(7)-Hälfte auf ein einzelnes Kopien-Qubit zurück. Offen: verschränkte Generationszustände, Renormierung. **H108 (16.11.):** Verschränkte Generationszustände als Majorana-Paare aus den natürlichen Punkten schließen den Rest ebenfalls nicht; drei parameterfreie Familien aus der Kopienstruktur sind damit widerlegt. Nächster Weg: Renormierung. **Renormierung (16.11., Erkundung):** Laufende Leptonmassen verschieben die Phase um −0,0033, also vom Spin-1-Dreieck weg und nur um ein Viertel des Rests; auch dieser Weg schließt ihn nicht. Der Rest 0,012376 bleibt offen. **Frames, Betrachter, Sedenionen (16.11., Erkundungen und H109/H110):** Liest man die Hälften oder die Generationen in verschiedenen Frames, ändert sich die Phase nicht (Drehungen erhalten das Dreieck; H109 widerlegt). Die vier Kopien von HS(8) sind die Kleinsche Vierergruppe der Frame-Abbildungen {1, R, T, J_B}, Kopie 00 als Betrachter (Idee des Autors). Eine Querdephasierung um die Zyklusachse mit κ² = 0,880706 hielte K = 2/3 und gäbe φ = 2/3; das Triplett-Paar {Betrachter, F} tut das nicht (H110 widerlegt), ein natives κ gibt es nicht. C⊗H⊗O⊗S ist HS(10) und bringt Nullteiler. **Diagnose (16.11.):** Die Daten haben zwei unabhängige Zahlen (K und δ); reine symmetrische Konstruktionen binden die Phase starr an die Überlappung (kohärent Spin ½/1/3/2: 0,785/0,679/0,650). Der Zielzustand ist nicht kohärent (Rang zwei der Invariantenmatrix S, r16.8, dort frei). Die fehlende Zahl ist eine Eigenschaft des Feldzustands und braucht ein Auswahlgesetz, dieselbe Lücke wie bei OP5 (Zustandsauswahl). [Diagnose](../notes/research/op3_chain_diagnosis_2026_11_16/README.md). **Berichtigt (Nachtrag):** Die Diagnose hatte den bewachten Kern (H102) übersehen. Die Phase hat die geometrische Lesart π/4 − γ_M/2; der Kern ändert die Verbindung, nicht die Zustände. Das Auswahlgesetz läuft damit auf die Zählregel des Frames M hinaus, also auf OP1.

**Bezugsauswahl, 14.11.2026:** Ein zusätzlich gesetztes Vergleichs-H
aus zwei Rang-eins-Projektoren wählt bei gleichen Kopplungen den
bekannten Bezug (1+sqrt(3),1,1) als eindeutiges Minimum. Das umgeht die
Notwendigkeit eines aktiven Fourier-Pulses, leitet aber weder H noch
die Kopplungsgleichheit her. K_orb=2/3 verlangt genau diese Gleichheit;
die S-Symmetriekontrolle verliert die Auswahl, die Bahngrammatrix bleibt
vom Rang zwei. Präparation, drei positive Massen und native Operatorbrücke
bleiben offen. Keine Übernahme als neuer Registry-Platzhalter.
[Bedingter Vergleich](../notes/research/op3_reference_energy_selection_2026_11_14/README.md).

**Quellensuche, 14.11.2026:** Keine vorhandene Wirkung liefert die gleichen Kopplungen. Native
Slotsymmetrien tauschen Q und R nie. Jedes gleich gewichtete Paar aus zwei unverzerrten
Weyl-Basen wählt denselben Bezug, also ist allein die Gleichgewichtung offen, und sie ist
F-Selbstdualität. Die Linie ruht.
[Rückwärtssuche](../notes/research/op3_action_balance_search_2026_11_14/README.md).

**Abbildung zur Dixon-Algebra, 15.11.2026:** Eine farb- und ladungstreue Abbildung C⊗S → C⊗H⊗O gibt es, aber nicht
eindeutig. Die zwei Generationen der Sedenionen landen dabei am Platz des Lorentz-Spins (Linkswirkung von H), nicht
beim Isospin und nicht bei den r33-Generationsslots. Farbe und Ladung trennen Generation und Spin also nicht. Offen
bleibt, was eine Generation von einem Spinzustand unterscheidet.
[Abbildung](../notes/research/op3_cs_dixon_map_2026_11_15/README.md).

**Dynamischer Nachtrag 14.11.2026:** Der vorhandene Zwei-Sonden-Verbinder
T_12 ist kein ausgewerteter Fourier-Generator. Tau-erhaltende Dynamik
kann F nicht aktiv erzeugen. Beim zusätzlich angenommenen statischen,
kanonischen H=[[0,C],[C†,0]] ist eine Fourier-Rückkehr in dieselbe Sonde
ebenfalls ausgeschlossen; eine Übertragung in die andere mit C=mu F
setzt das Ziel hingegen ein und lässt die drei Singulärwerte gleich.
Diese Aussagen ersetzen weder die Typisierung antilinearer Verbinder
noch die Herleitung des Hamiltonoperators aus der Feldgleichung.
Die Herkunftsroute ruht bis zur Angabe einer unabhängigen tau-brechenden
Dynamik samt Zustandsraum und Auswahlgesetz; OP3 bleibt offen.
[Prüfung der Zwei-Sonden-Brücke](../notes/research/op3_two_probe_fourier_bridge_2026_11_14.md).

**Weiterer Nachtrag 14.11.2026, volle Trialität:** Die benötigte Uhr D
besitzt eine farb- und Q_8-verträgliche Trialitätshebung, aber mit voller
Ordnung neun statt drei. S ist nur projektiv auf dem neutralen Sektor
realisierbar; farbige Zustände tragen andere Phasen. Fourier selbst
verändert die Trialitätsform schon an (1,0,0), auch bei Zulassung einer
Gesamtphase und auf dem komplexifizierten neutralen Ladungsraum.
Eine Erweiterung als Symmetrie der ursprünglichen Form ist damit bei
dieser Einbettung ausgeschlossen. Als nächste Pflicht bleibt eine
begründete Dynamik-/Operatorbrücke, die diese Form nicht erhalten muss.
OP3 bleibt offen; ohne diese Brücke keine weitere Winkel- oder Massenanpassung.
[Analytische Herleitung und exakte Kontrolle](../notes/research/op3_triality_slot_phases_2026_11_14/README.md).

**Nachtrag 14.11.2026, Fourier-Herkunft:** Komplexe Linearkombinationen der
Slot-Permutationen erhalten die gleichmäßige Slotgerade; F tut das nicht.
Auch das Zulassen solcher Summen liefert daher noch keine native
Fourier-Operation. Mit einer unabhängig begründeten Uhr D würden die
beiden geordneten Regeln U tau U†=D^-1 und U D U†=tau den Operator bis auf
Gesamtphase festlegen. Die native Herkunft von D, U und S sowie die
Bezugsauswahl bleiben offen. Die volle slotweise Trialität ist durch die
Permutationsschranke nicht ausgeschlossen und muss auf dem gemeinsamen
physikalischen Slotraum dargestellt werden. OP3 bleibt offen.
[Analytische Erkundung](../notes/research/op3_fourier_native_gate_2026_11_14.md).

**Stand nach v4.10.0-r12 (13.11.2026):** Die geerbte Lesart, das Koide-OP3 sei „strukturell geschlossen“ (Teil 17), ist überholt; OP3 ist offen. Nach v5.0.0 erkundet: Koide als mittlere quadratische Überlappung ½ (Gram-Lesart), Rand des Bogens als Oktanten-Tripel, Neutrino-Phase als Fluss π/4 (H99 verträglich, H100 vorab). Ein Potential gibt ρ² = ½ nur mit abgestimmtem Koeffizientenverhältnis (Grad 6); ein nativer, farb- und ladungsneutraler Träger fehlt.

**Stand nach v4.10.0-r13 (14.11.2026):** Ein neutraler Träger existiert unter einer Annahme: Mit der Ladungsachse e₈ (Platzhalter CT-003) ist N = span(1 + i e₈, e₇ − i e₁₅) ein farb- und ladungsneutrales Qubit der Sedenionen, auf dem die Hurwitz-Einheiten als 2T wirken; der Bezug unter dem magischen Winkel ist dort ein Eigenzustand einer Einheit der Ordnung 3. Es bleiben aber zwei Generationen, und ψ ist kein Generationsschritt. Der Trialitätsträger O³ hat drei Generationen und ein τ-symmetrisches 2 + 1, aber keine zweizählige Achse unter dem magischen Winkel (nur S₃, K = 1/2). Kein vorhandener Träger erfüllt das ganze Profil. Koide 2/3 und die Phase sind nicht hergeleitet; OP3 und OP4 sind offen.

**Stand nach v4.10.0-r14 (15.11.2026):** Die Erkundungen vom 14. und 15.11. stehen jetzt als Statusvermerke in r14. Für OP3 heißt das: Die geladenen Leptonen lesen sich als gebogenes Oktant (det G = (√2 cos φ − 1)/2) mit einem flussfreien Kern, dessen Größe γ_M mit OP1 zusammenfällt. Eine Herleitung gibt es weiter nicht.

**Stand nach v4.10.0-r15 (15.11.2026):** Zu OP3: Koide 2/3 und die Zahl drei lassen sich als eine Aussage lesen, K = 2/N für einen vollständigen Satz komplementärer Basen eines Qubits; als Träger bieten sich die drei Frame-Abbildungen des Dubletts an (eine Generation je Abbildung). Ob der Generationsindex dort sitzt, ist nicht gezeigt; die Biegung zu den echten Massen bleibt beim Kern (γ_M, OP1). Die Frame-Lesart von r38 ist berichtigt. OP1 und OP3 bleiben offen.

**Stand nach v4.10.0-r16 (15.11.2026):** Die Nachträge nach r15 stehen jetzt als Statusvermerke in r16. Für OP3 heißt das: Auf dem invarianten Dublett χ folgen Zahl drei, Überlappung ½ und Phase π/4 zusammen, wenn Auslesungen eines Objekts Eigenzustände der Frame-Abbildungen sind, paarweise nicht orthogonal und vollständig (r16.7); Eigenzustands-Bedingung und Maximalität sind gesetzt, ein Dreierzyklus wird nicht gebraucht. Die dritte Lorentz-Invariante w = F₊·F̄₋ gibt der Biegung Platz (Rang 2 der invarianten Matrix S), legt ihre Größe aber nicht fest; die Zeitverschiebung um ein Drittel der Periode gibt einen nativen Dreierzyklus und die Brannen-Form, aber keine native Gewichtsverteilung, die Biegung bleibt beim Kern (γ_M, OP1). OP1 und OP3 offen.

**Stand nach v4.10.0-r17 (15.11.2026):** Zu OP1: Die Zählregel je Frame ist auf drei Setzungen zurückgeführt (Strang = Quant von χ; T liest Stränge fermionisch, M bosonisch; M zählt ausgerichtete Bündel); die Energiebedingung P2 ist ersetzt, ein Grund für die Setzungen fehlt. Zu OP3: Die Uhr legt die Treue ½ nicht fest. OP1 und OP3 offen.

**Stand nach v4.10.0-r19 (15.11.2026):** Zu OP3: Der offene Punkt „geladener Träger“ aus r16.7 ist für eine Generation negativ beantwortet. Auf einer Generation von C⊗H⊗O ist der Kommutant der Symmetrien C⁶ (eine Phase je Multiplett); ein Generations-Qubit und die Lesart „drei Generationen = drei Frame-Abbildungen“ brauchen vorher gesetzte Kopien. Oktant, π/4 und π/12 sind Vorliteratur (Brannen 2010). OP3 bleibt offen.

**Stand nach v4.10.0-r18 (15.11.2026):** Kein blinder Test aus r15–r17. Zu OP4: Dirac-Zyklus = Zeitzyklus, Neutrino-ℤ₂ = Fermionparität von Spin(8); das begründet TM2, gibt aber keine neue Zahl. OP1, OP3 und OP4 offen.

**Nachtrag 15.11.2026 (nach r15, noch keine Runde):** Der Träger aus r15.5 trägt nicht auf C⊗O: Eigenzustände der Zeitumkehr und von J_B haben dort keine bestimmte Ladung, und die Tachyon-Abbildung ist ein Skalar. Der Generationsindex sitzt nicht auf dem Frame-Dublett der Materiezustände; ein Qubit für die Komplementarität bleibt gesetzt. OP3 offen.

**Nachtrag 15.11.2026 (Helizität):** Auf dem Feld-Dublett (E, B) mit der Helizitätsachse aus r05.2 wirken die drei Frame-Abbildungen wie die Chiralität in r51; die Koide-Phase braucht dort Helizität (Σ b_y² = 1 für jedes Oktant). Die Hermitesche Stokes-Lage ist nicht boost-invariant; auf der Kugel der Invarianten s± = (E ± iB)² gibt es aber ein Oktant aus Materiefeld, Photonseite und selbstdualem Feld, das in jedem Frame dasselbe ist. Die Überlappung ½ folgt bedingt, wenn je Frame-Abbildung ein Auslesezustand deren Eigenzustand ist (R, T, J_B erhalten je eines der drei Feldvorzeichen); ein Dreierzyklus der Achsen kommt aus keiner Feldsymmetrie. OP3 offen.

**Nachtrag 14.11.2026 (nach r13, noch keine Runde):** Zu OP1: H104 ist widerlegt. Lässt man neben Spinbereich und Gewicht auch das Flächenspektrum frei, trifft ein zweites Regelpaar dieselben drei Datenfenster; die Sonderstellung der Zählregel aus H98 hängt am festgehaltenen Spektrum. Ein Grund für die Zählregel je Frame fehlt weiter. Zu OP3: Die fehlende nicht monomiale Slotoperation ist als diskrete Fourier-Transformation der drei Slots benannt; mit ihr und einer Slot-Phase der Ordnung 3 entsteht 2T mit dem magischen Winkel auf einem Dublett des Trägers mit drei Generationen. Beide Operationen sind angenommen, nicht hergeleitet (nicht blind). OP1 und OP3 bleiben offen.

Für das ursprüngliche Koide-OP3 zeigt die bedingte Überlagerungsrechnung, dass zwei bis sechzehn Auslesungen mit jeweils exakt K = 2/3 dieselben gemischten Leptonmassen liefern können. Der Fit legt ein komplexes Phasenmittel fest und identifiziert weder die Zahl der Auslesungen noch eine native Überlagerung. Eine symmetrische Paarung um exakt 2/3 Radiant mit gleichen Gewichten kann den beobachteten Phasenversatz nicht erzeugen. [Rechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/qam/examples/koide_phase_overlap.py)

Das ursprüngliche OP3 betraf den Koide-Winkel. Im bedingten zyklischen Massenwurzelmodell ist der Winkel durch das basisphaseninvariante Produkt der drei orientierten Kopplungen bestimmt, bis auf Umordnung der Eigenwerte. Eine durch Basisphasen reell machbare Kopplung ergibt am exakten Koide-Radius eine andere Form als der historische Massenvergleich. Die native Kopplung bleibt offen. [Koide-Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/koide_original_op3_cycle_phase.md)

Bei festen spektralen Eingaben kann der explizit definierte Theta-Defekt unter einer gemeinsamen Schwelle nicht erst im zweiten Schritt ausfallen. Eine zustandsabhängige Auslesung und die native Konstruktion des reparierten Folgezustands bleiben offen. [Quellenprüfung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op3_native_threshold_repair_2026_11_10.md)

Im endlichen QAM-Modell des historischen Atlas identifizieren zwei Paarauslesungen 24 Permutationen eindeutig. Nur vier erhalten sowohl die Blatt- als auch die Paritätspaarstruktur. Jede der beiden Strukturprüfungen allein lässt acht Permutationen zu. Die Rechnung prüft die Übergangskodierung. Die native Realisierung und geometrische Persistenz sind offen. [QAM-Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op3_atlas_qam_exploration.md)

Eine reproduzierbare geometrische Erkundung hält die sichtbare Vorzeichenumkehr fest und variiert ihre Fortsetzung quer zur sichtbaren Achse. Für die ebene Involution `(x,y) → (−x+by,y)` gilt für das Verhältnis der größten zur kleinsten Streckung `K ≤ 2` genau dann, wenn `b² ≤ 1/2`. Die Schranke ist eine Modellwahl. Für OP3 bleiben die native Fortsetzung und ihre Verbindung zum Verzerrungsmonitor offen. [Rechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op3_parity_distortion_exploration.py)

Die quadratische Modellfamilie `(x,y) → (−x+ay²,y)` erhält die Modell-Schließungsklasse `y` und kommutiert mit der orthogonalen Involution `(x,y) → (x,−y)`. Auf der sichtbaren Achse haben alle Varianten dieselbe orthogonale Ableitung. Trotzdem kann ihre Verzerrung abseits der Achse beliebig groß werden. [Analytische Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op3_closure_distortion_independence.md)

In der QAM als lokales Schließungszertifikat formuliert und im Kristallbild als Verträglichkeit benachbarter Zellen gelesen. Für die aktive Schließungsphase reicht das nach dem Text nicht mehr; eine lokale Persistenzkorrektur wird verlangt.

Die im Zweischritt-Test angegebene geometrische Verschärfung senkt beide Obergrenzen. Bei denselben Zuständen und demselben Monitor kann sie daher ein bereits geometrisch gescheitertes Fenster nicht reparieren. Wird der zweite Zustand aktualisiert, muss er nativ zulässig erreichbar sein. Sein Monitorwert muss zugleich unter der verschärften Einzelgrenze und im erlaubten Abstand zum ersten Wert liegen. Eine solche Zustandsaktualisierung ist in den geprüften Reparaturpassagen nicht konstruiert. [Quellenprüfung und exakte Bedingung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op3_native_threshold_repair_2026_11_10.md)

## OP4: Herkunft der Mischungswinkel

**Vakuumausrichtung im Zweifamilienmodell (30.11.2026, Erkundung).** Zwei Flavons bestimmen die geladene und neutrale Eigenrichtung desselben Modells. Die Baumordnungs-Auslese lässt sich auf $|U_{e2}|^2=\beta_{\mathrm{sym}}^2$ kalibrieren. Der Überlapp läuft danach mit der Energieskala, und das endliche Seesaw-Matching dreht zusätzlich die geladene Eigenrichtung. Das korrigierte Zahlenbeispiel bleibt eine Kalibrierung. Drei Familien, native Feldzuordnung und vollständige Rückwirkung bleiben offen. [Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/417472a62c9ebc5794b63cc6685e6e283de3cfb0/notes/research/op1_op4_variationsansatz/README.md).

**H125, 24.11.2026 (Vorab 76f7a6c):** Die Familien-su(2) aus r14.4 ist auf den Leptonen relativ zum Lorentz-Spin das komplex konjugierte Dublett ([R_e7, R_e8] = −2R_e15), auf den Quarks nicht (+2R_e15); die Bargmann-Invarianten sind 1/4 ∓ i/4 (Stufe A, nicht blind, k252). Das relative Vorzeichen ist frei von der Konvention i ↦ −i. Unter der Setzung S1 folgt sin δ_PMNS < 0 bei J_CKM > 0; offen bis zu einer 3σ-Bestimmung (Frist 2035). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/predictions/Ergebnis_H125_Relatives_CP_Vorzeichen.md)

Mehrere Konstruktionen treffen die Mischungsdaten, aber als Anpassung (r54, r56). Die Lesart je Teilchenart (r55) mit Maskenkorrektur (r57) passt und liefert die offenen Vorhersagen H42 und H46. Nach r61 war OP4 in der alten Form falsch gestellt, weil es Frames vermischt.

**Nachtrag 15.11.2026 (Erkundung, nicht blind):** Der Dreierzyklus der Dirac-Auslesung aus r55 ist gleichwertig zur Verschiebung um ein Drittel der Periode der Feldinvariante (r16.9): Slotzustände = gleich gewichtete Auslesungen zu drei Zeitpunkten, Fourier-Moden = Masseneigenzustände. Die ℤ₂ der Neutrinos (TM2) hat keine Frame-Herkunft; eine Zahl folgt nicht. H9 wartet auf eine JUNO-Messung mit σ ≤ 0,004. Die ℤ₂ lässt sich als Fermionparität von Spin(8) lesen (Vektor-Slot fest); das begründet TM2, gibt aber keine neue Zahl.

**Bestandsaufnahme 17.11.2026:** Datenstand geprüft: neueste NuFIT-Version v6.1 (Daten November 2025), neueste JUNO-Messung 29.09.2026 (sin²θ₁₂ = 0,3036 ± 0,0064); H42, H46, H100 und H9 haben noch keine Prüfdaten. Hergeleitet und verträglich: normale Ordnung, Σm_ν ≈ 0,059 eV (H2). Unter Druck: TM1 (θ₁₂ 2,4σ, H4), CP aus Cayley–Dickson (H8). Angepasst: Maskenkorrektur mit freiem ε (H41, H44), CKM (H34, H38, H40). Frei: δ_CP (H43). **Neu:** H9 (|U_e2|² = β_sym²) und H45/H46 (ε = artanh β_sym = η, die Rapidität des Beobachters M aus r29.5) hängen an der Zahl von OP1; künftige JUNO- und NuFIT-Daten prüfen sie indirekt mit. Eine geprüfte Herleitung fehlt; OP4 offen. [Notiz](../notes/research/op4_status_audit_2026_11_17/README.md).

**Vorschau (kein Test, NuFIT 6.1 und JUNO 2026 liegen vor den Festlegungen):** H42 läge bestätigt (2σ ≈ [0,442; 0,504] unter 0,54), H46 unentschieden (1σ reicht nicht bis 0,49), H9 trifft NuFIT 6.1 genau (0,3088) und liegt +0,8σ neben JUNO 2026; TM1 +2,3σ neben JUNO 2026. H9 hat das größte Gewicht: keine freie Größe, entscheidbar mit JUNO bei σ ≤ 0,004.

**x³-Bewegung bis 45°, H346 (02.12.2026; trägt teilweise, großteils nicht blind):** Die drei Kubikwurzeln von e^{iπ/4} (15°, 135°, 255°)
sind die drei Generationen am Baum (K = ⅔, m_e = 0, m_μ/m_τ = 7 − 4√3); das ist H290 ((F/√2)³ = −1 ⇔ Kern 45°) und H322 als Bahn gezeichnet.
In der reellen Skizze ist 45° Konvention. φ = 2,27° folgt nicht; eine Abweichung vom Baum bräuchte ein Ende 3φ = 6,8° neben 45°. OP4 offen
(k573, Gegenprobe k573b). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/kubisch_45_h346/Ergebnis_H346_Kubisch_45.md)

## OP5: kosmologische Konstante und Vakuumbilanz

**Schwingungen im Spalt, H351 (02.12.2026; trägt, überwiegend nicht blind):** Planck-Spalt und elektroschwache Frequenz von M (H301) liegen 17
Größenordnungen auseinander (ω·ε ≈ 4·10⁻¹⁸); eine Casimir-Brücke unter der Cassini-Schranke bräuchte einen elektroschwachen Spalt (8·10⁻¹⁸ bis
3·10⁻¹⁶ m) (k578, Gegenprobe k578b). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/schwingungen_spalt_h351/Ergebnis_H351_Schwingungen_im_Spalt.md)

**Überlichtschnelles Graviton, H412 (04.12.2026; widerlegt, überwiegend blind):** Ein v > c des Gravitons hieße m² = −μ² < 0 (E = μ/√(v² − 1), E → 0 bei p → μ); negative Energie misst nur ein schneller Beobachter (u > c²/v), eine rahmenunabhängige negative Masse entsteht nicht. Das masselose Graviton bleibt unter allen sieben geprüften Frame-Abbildungen lichtschnell; Bestandsgeschwindigkeiten 1,30 bis 3,31 c (nur mit von Hand gesetztem m² > 0) verletzt GW170817 um 14 bis 15 Größenordnungen (μ ≲ 1,5·10⁻²⁰ eV bei 100 Hz); ein Gas tachyonischer Gravitonen hat w ≥ ⅓, keine dunkle Energie. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen** (μ² < 0 wäre ein neuer Eintrag, nicht übernommen). Weggabel beim Autor: Strang ruhen lassen (empfohlen), Gravitonmasse ~H₀ als Erkundung, oder Graviton als Doppelkopie des Photons. Kein OP geschlossen (k640, Gegenprobe k640b). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/graviton_ueberlicht_h412/Ergebnis_H412.md)

**Casimir-Brücke an der Naht, H350 (02.12.2026; widerlegt, teilweise nicht blind):** Planck-Spalt (H304) und Feldmasse aus M (H301) zugleich
geben eine Austauschstärke 10⁻³–0,6, weit über Cassini; zulässig erst ab ω·ε ≥ 14 (m₀); gleiche Planck-Spalte von beiden Seiten brauchen einen
Zusatzschub η = ½ artanh(β_sym²), den J nicht enthält (k577, Gegenprobe k577b). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/casimir_bruecke_h350/Ergebnis_H350_Casimir_Bruecke.md)

**Linie mit Spin in Einstein–Cartan, H348 (02.12.2026; trägt teilweise, großteils nicht blind):** Eine Linie mit Spin s je Länge macht
die Zeit um sie herum zur Schraube (c·Δt = 8πG s/c³, außen flach). Gleichgesetzt mit der Ganghöhe der gekräuselten Wand (H283) folgt die
Planck-Länge 2√π ℓ_P; die eigene Dimension kommt von G, nicht aus dem Modell; r56 unverändert, K = 2 folgt nicht (k575, Gegenprobe k575b).
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/ec_linie_h348/Ergebnis_H348_EC_Linie_Schraube.md)

**Ganghöhe der gekräuselten Wand, H283 (29.11.2026, widerlegt, Teil A nicht blind):** Die Ganghöhe aus H280 (5,72 Wandtiefen bei K = 2) ist
π mal die Einheit der Wand (Kehrwert der Spiegelstärke); alle Lesarten bleiben bei gemeinsamer Umskalierung gleich, also ist sie keine eigene
Länge und entgeht dem No-go von r56 nicht. Feste Liste dimensionsloser Hierarchien (36 Vergleiche gegen Lepton-Verhältnisse, ln(M_Pl/v),
ln(Λℓ_P²)): kein Treffer. OP5 offen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ganghoehe_skala_h283/Ergebnis_H283_Ganghoehe_als_Skala.md)

**Λ und Drehrate, 24.11.2026 (Erkundung, nicht blind, k251):** Λ lässt sich an die Drehrate der Scheibe nur konventionell knüpfen: Λ = 3Ω² mit Ω als Drehrate der euklidischen de-Sitter-Zeit, in der Scheibe der Formvergleich Λ/3 ↔ Ω² − ω₀² (positiv für Ω > ω₀). Räumliche Wirbelung scheidet aus (Gödel Λ = −ω², Verdünnung a⁻⁴, CMB), ebenso Drehenergie eines inneren Feldes (w > −1). Die Skala wandert zu Ω oder zur Stringlänge ℓ; das No-go aus r56 bleibt, I7 nicht ausgelöst (kein Vermittler mit eigener Skala). [Notiz](../notes/research/lambda_drehrate_2026_11_24/README.md)

**Rest von OP5: Λ als Eingabe (Runde v4.10.0-r56, 23.11.2026, Erkundung, nicht blind, Wolfram).** Auf Wahl des Autors (Negativ-Schluss statt Attraktor-Weg) ist der eigene Rest von OP5, der Absolutwert von Λ, für eine benannte Klasse 𝒦 des Bestands als Eingabe nachgewiesen: Frame-Abbildungen und Auslesungen, W1/W2 unter G1 und G2, der semiklassische Weg (r06), das OP5-Vergleichsmodell mit affinem Zweig und die Kaskade mit Brücken Γ = εH. Eine additive Konstante fällt aus jeder Bewegungsgleichung heraus und wirkt als Quelle mit w = −1; mit spurfreier Gleichung ist sie Integrationskonstante (d/dt(H² − κρ/3) = 0 exakt). 𝒦 hat keine eigene Skala; gebraucht würde Λℓ_P² = 2,85·10⁻¹²². Die Auslesung Ω_M = β² (H96) gilt für jedes Λ zu genau einer Epoche und gibt Λ = 3(1 − β²)H*²: Sie tauscht Λ gegen die Epoche, das „warum heute“ ist dieselbe Eingabe. **Grenze:** ein No-go für den Bestand, nicht für jede Erweiterung; eine Konstruktion mit eigener Länge oder einer Zahl nahe 10⁻¹²² entginge ihm. OP5 bleibt offen (Kern lokal geschlossen unter den Guards, H96 offen). Der Attraktor-Weg (Ω_M → β² als Attraktor) ist als Idee I7 zurückgestellt; Auslöser sind DESI DR3/Euclid, eine nicht gesetzte Regel für Zeit je Kaskadenschritt oder Fluss → Dichte, oder ein Vermittler mit eigener Skala. [Notiz](../notes/research/v4_10_0_r56/README.md).

**Attraktor-Weg (Runde v4.10.0-r57, H124, 23.11.2026, nicht blind):** Auf Wunsch des Autors aufgenommen. Die Kaskade mit Brücke 3 hat den Attraktor Ω_M = εβ²/3, gleich β² genau für ε = 3 (Γ = 3H). An DESI DR2 BAO ist sie nicht ausgeschlossen (χ² = 18,42, p = 0,072), verlangt aber Ω_M heute ≈ 0,50 und liegt Δχ² = 7,87 hinter ΛCDM. β² liegt damit in der Zukunft; das „warum heute“ bleibt offen, die Epoche Eingabe. CMB, Supernovae und Wachstum sind ungeprüft. [Ergebnis](../notes/research/predictions/Ergebnis_H124_Kaskaden_Attraktor_DESI_DR2.md).

**A-Port und Aktorprüfung (21.11.2026).** Pro Frequenz fallen separable multiplikative Fehler im A-Vierfachkontrast exakt heraus. Ein unabhängig kalibrierter Vierzustands-Phasenrest kann die Einzelgrenzen weiter verschärfen. Für die gewöhnlichen Aktoren gibt es eine Sechs-Richtungen-Messung mit Fehlergrenze und einen Stellwegtest für den gemeinsamen Gegenhub. Reale Referenz- und Materialdaten fehlen. [Kreuzkontrast und Aktorprüfung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_A_Kreuzkontrast_Aktorpruefung.md)

**OP5, A-Auswertung und Aktorprüfung (21.11.2026).** Die ausführbare Auswertung braucht reale, unabhängig kalibrierte gewöhnliche Portdaten. Ein gewöhnlicher Vorversuch belegt weder freie J-Ausbreitung noch native Kopplung. Aktorkennwerte und materielle Zielmetriken bleiben offen. [Rechenprüfung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_A_Port_Auswertung.md)

**OP5, optischer Vorversuch und Ansteuerung (21.11.2026).** A-Referenz, gemischter Delay und Werkstoffdaten sind real zu vermessen. Der optische Prüfplan bestimmt keine freie J-Ausbreitung. [Kontrollrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Optischer_Kontrollversuch_Ansteuerungsfenster.md)

**OP5, Endpunktphase und Materialhub (21.11.2026).** Unabhängiger J-Ausgang, Dämpfungsgrenze, komplexer Standardeintrag bei Frequenzwechsel und tatsächliche gewöhnliche Materialgrenzen sind zu belegen. [Parallelrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Endpunktphase_Laststandard_Materialhub.md)

**OP5, Bandendpunkte und Momentkerne (21.11.2026).** Phasen- und Verlustkalibrierung der Resonanzen, zwei unabhängige Wellenstandards und die materielle Ansteuerung glatter Momentkerne bleiben zu prüfen. [Parallelrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Bandendpunkte_Pilot_Momentkerne.md)

**OP5, Resonator und Momentprofil (21.11.2026).** Unabhängige Richtreferenz, physischer A/J-Konverter und materielle Realisierung des gewöhnlichen Momentprofils bleiben offen. Die b₄-Achsenselektivität verlangt zwei zusätzliche logarithmische Momente. [Parallelrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Resonator_Pilot_Momentprofil.md)

**OP5, Phasenanpassung und gewöhnlicher Gradient (21.11.2026).** Physische Modenkonversion, unabhängig normierter Pilot und ein gewöhnlich-selektiver absoluter Gradientenkanal bleiben offen. Eine breitere Übergangszone verbessert die Modellgrenzen, die bisherige Profilform bleibt für unabhängige relative Fehler schlecht konditioniert. [Parallelrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Phasenanpassung_Pilot_Gradient.md)

**OP5, Konverter und lokaler Ringfehler (21.11.2026).** Physischer J-Modenkonverter und Leerkörpertransfer sind zu kalibrieren. Die starke Vorzeichenkompensation beim gewöhnlichen b₄-Abzug bleibt für den gewählten Ringentwurf schlecht konditioniert. [Kontrollrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Konverter_Leerkoerper_Ringfehler.md)

**OP5, Laststandard und Ringfehler (21.11.2026).** Physische J-Last, unabhängiger Direktmonitor und lokale Dichtegrenzen im Übergangsring bleiben nachzuweisen. [Kontrollrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Laststandard_Monitor_Annulus.md)

**OP5, J-Terminierung und Radialraster (21.11.2026).** Die komplexe J-Last, Reziprozität, Veränderungen des Direktpfads und die Lipschitz-Schranke der gewöhnlichen Säulendichte müssen unabhängig belegt werden. [Parallelprüfung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Terminierung_Echo_Radialraster.md)

**OP5, Leistungsbilanz und Ringmessung (21.11.2026).** Die komplexe J-Phase, unmarkierte Rückwege und die gewöhnliche Randdichte bleiben unabhängig zu bestimmen. Die A-Leistungsbilanz braucht eine Verlustgrenze. Null-Quermoment allein beseitigt keine Dichteformfehler in Ringlücken. [Parallelrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Leistungsbilanz_Fourier_Ringmessung.md)

**OP5, Nullport und Achsensäule (21.11.2026).** Die physische J-Skala, unmarkierte und gerade Mehrwege sowie die gewöhnliche Säulendichte einschließlich Rand- und Annulusregion bleiben separat zu belegen. [Parallelrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Optischer_Nullport_Echo_Achsensaeule.md)

**OP5, Standards und Weyl-Kontrolle (21.11.2026).** Ein physisch bekannter A/J-Kreuzstandard, der Abgleich der Referenzübertragung und ein gewöhnlich-selektiver Zugang zum Achsenpotential bleiben offen. Der mit der massiven Weyl-Spalte proportionale gewöhnliche Anteil lässt sich durch eine reine Gezeiten-Nullstellung nicht feststellen. [Kontrollrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Standards_Echophasen_Weylkontrolle.md)

**OP5, Portprojektion und Spotbreite (21.11.2026).** Richtungsbezogener Gain, Modenreinheit, gemischter chromatischer Referenzrest und gewöhnliche Profilform bleiben unabhängig zu bestimmen. Ein unbekannter konstanter gewöhnlicher Profilanteil ist mit dem massiven Beitrag entartet. [Bedingte Auslese](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Port_Referenz_Spot.md)

**OP5, Anschlussabgleich und Polarisationswege (21.11.2026).** Äußere Kreuzreflexion, Pilotempfindlichkeit während des Längenwechsels und reale Polarisationsgeometrie bleiben unabhängig abzugleichen. Die modellierte Ricci-/Weyl-Trennung bestimmt die native effektive Metrik noch nicht. [Parallelrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Anschluss_Pilot_Polarisation.md)

**OP5, Terminierung und Geometrie (21.11.2026).** Die homogene Schicht erlaubt eine feste J-Last bei kontrollierter Kreuzreflexion. Für die reale Strecke bleiben Anschlussreflexion, frequenzabhängiger relativer Referenzweg, effektive Krümmung und lokale Restoperatoren offen. [Referenzebenen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Terminierung_Referenzebenen.md)

**OP5, erreichbare Lasten und Dispersion (21.11.2026).** Passive Portdiversität, Meterstrecke mit kohärenter J/A-Referenz und die physische Summe der Krümmungsschwellen bleiben zu belegen. [Parallelrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Passive_Last_Dispersion.md)

**OP5, Zweikanal-Lastvariation und Laufphase (21.11.2026).** Die unabhängige Variation der beiden Rückwellen und die Kondition der HCl/H-Ports bleiben zu belegen. Die J-Frequenzsteigung braucht eine engere Fehlerhülle oder ein anderes Band. Eine native nichtminimale Aufspaltung bleibt herzuleiten. [Parallelrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Lastvariation_Laufphase.md)

**OP5, Durchgang und Prüfkriterien (21.11.2026).** Eine kalibrierte Zweilastmessung kann den A-Durchgang bestimmen. Das J-Längenkriterium braucht eine unabhängige Moden- und Mehrwegkontrolle. Für die Laufphase fehlt die Ableitung der Kinetikaufspaltung aus der nativen Wirkung. [Parallelprüfung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Durchgang_Parallelpruefung.md)

**OP5, Einwegfehler aus dem Rücklauf (21.11.2026).** Ein Echo braucht eine unabhängig begrenzte gemischte Richtungsasymmetrie oder eine Durchgangsreferenz. Die J-Dispersions- und die native Kopplungsprüfung können unabhängig von der optischen A-Referenz fortgeführt werden. [Einwegprüfung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Einweg_Ruecklauf.md)

**OP5, gekreuzte Schaltkontrolle (21.11.2026).** Der Leerkörpervergleich isoliert reine Schaltfaktoren. Die Übereinstimmung der gemischten Marker-Schalter-Einflüsse im Signal- und Kontrollpfad bleibt zu messen. Der HCl/H-Zweikanalanschluss bleibt offen. [Kreuzquotient](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Gekreuzte_Schaltkontrolle.md)

**OP5, A-Nullreferenz (21.11.2026).** Die komplexe Referenzmessung an beiden Bandenden hat ein bedingtes Drift- und Projektionsbudget. Phasenverfolgung, schaltabhängiger Gain und Modenreinheit brauchen eigene Messkontrollen. Der HCl/H-Zweikanalanschluss bleibt offen. [Einkanalrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Einkanal_Nullreferenz.md)

**OP5, Diagonalmodell des Markers (21.11.2026).** Im illustrativen Band sind nun beide Modellreste der skalaren Referenz durch die phasenaufgelöste Rechnung begrenzt. Die reale komplexe A-Kalibrierung und die HCl/H-Anschlusskondition bleiben offen. [Modellrest](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Diagonalreferenz.md)

**OP5, komplexe Referenz (21.11.2026).** Die Reflexion lässt im Modell eine kleine Reserve für die Vorwärtsreferenz. Für eine Zentralmessung braucht es eine unabhängige Dispersionsschranke und eine schärfere Grenze für die gekoppelte A-Diagonale. Messwerte an beiden Bandenden, physische Anschlussstärke und freie J-Ausbreitung bleiben offen. [Kalibriergrenze](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Komplexe_Referenz.md)

**OP5, Toleranzen des lokalen Markers (21.11.2026).** Das 100-MHz-Modell mit massiver J-Dispersion und komplexem A-Index liefert gemeinsame Schichttoleranzen unter einem halben illustrativen Rücklaufbudget. Gemessene Materialdaten, der HCl/H-Anschluss, freie J-Ausbreitung und die native Kopplung bleiben offen. [Toleranzen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Ruecklauf_Toleranzen.md)

**OP5, Rückstreuung im Messband (21.11.2026).** Die Phase der ersten beiden Korrekturen ermöglicht im idealisierten 100-MHz-Beispiel einen Rücklaufrest unter der vorgesehenen Quotientengrenze. Die Phasenempfindlichkeit gegenüber realer Dispersion, Verlust und Schichtdicke sowie die Anschlussgrenze, native Kopplung und H96 bleiben offen. [Bandschranke](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Rueckstreuung_Band.md)

**OP5, endlicher Markerhub (21.11.2026).** Um eine exakte A-Referenz sind der Diagonalkontrast und die Rückstreuung für schwache Beimischung kontrolliert. Reale Dispersions- und Verlustdaten, Empfängerrücklauf, Anschlusskondition, native Kopplung und H96 bleiben offen. [Bandschranke](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Endlicher_Markerhub.md)

**OP5, Feldmarker mit zwei offenen Kanälen (21.11.2026).** Unterschiedliche Admittanzen und Wellenzahlen sind im Streuvergleich berücksichtigt. Der hinreichende Kalibrierkontrast hängt an den Diagonaleinträgen. Gemessene Wellenzahlen, Admittanzen, Vorwärtsantwort und rückgekoppelte Reflexion, native Kopplung und H96 bleiben offen. [Markerstreuung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Zweikanal_Marker.md)

**OP5, passiver Vorwärtshub (21.11.2026).** Phase, Verlust und Reflexion eines idealisierten passiven Markers sind parametrisiert. Der HCl-Einlinienmarker und resonante Anschlüsse müssen sich ein Fenster aus Verstimmung und Mindestantwort teilen. Das vorhandene schwach gekoppelte Anschlussbeispiel verfehlt das Ziel bereits geometrisch. Freie J-Ausbreitung, gemessene Vorwärtstransmission, native Kopplung und H96 bleiben offen. [Bandbedingung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Passiver_Vorwaertshub.md)

**OP5, Feldreferenz (21.11.2026).** Die Modenzuordnung benötigt eine kalibrierte modenselektive Vorwärtstransmission im Feldraum. HCl/H liefert dafür Richtungen im Vergleichsmodell. Komplexer Markierungshub, tatsächliche Übereinstimmung der Nullanschlüsse, freie J-Ausbreitung, native Kopplung und H96 bleiben offen. [Referenzbudget](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Feldreferenz.md)

**OP5, markierte Phasenauslese (21.11.2026).** Eine unabhängig kalibrierte Feldmarkierung macht die Phasenzuordnung vom Abstand der Eigenphasen unabhängig. Mittlere Kopplungen sind im deklarierten Modell aus referenzierten Einzelphasen oder aus vier differentiellen Läufen mit bekannt veränderten Gewichten bestimmbar. Feldmarkierung, Driftkontrolle, weitere gewöhnliche Operatoren, native Kopplung und H96 bleiben offen. [Modenzuordnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Modenzuordnung.md)

**OP5, endliche Strahlbreite (21.11.2026).** Ein Ring außerhalb des Strahlkerns erhält den OP5-Nullkontrast des Kalibrierlaufs im gesamten Kern. Der gewöhnliche Laufzeitrest ungleicher Modengewichte und Fehler des Kalibrierfaktors sind quantitativ im Zweilaufmodell erfasst. Unbekannte mittlere Krümmungskopplungen können bei ungleichen Modengewichten aus zwei differentiellen Daten allein nicht bestimmt werden. Reale Moden- und Anschlusskalibrierung, native Kopplung und H96 bleiben offen. [Finite Kalibrierung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Zweilauf_Kalibrierung.md)

**OP5, Kalibrierung des Binnenfelds (21.11.2026).** Auf der Achse des Signalprofils verschwindet der gewöhnliche Laufzeitwechsel. Die gewöhnliche Gezeitenkrümmung ist dort proportional zum OP5-Riemann-Kontrast. Ein separates Profil liefert eine reine gewöhnliche Achsen-Gezeitenkontrolle im deklarierten RFF-Modell und trennt damit zwei Beiträge unter idealisierten Auslesebedingungen. Gemessene Modengewichte und Anschlusskonstanz, weitere gewöhnliche Operatoren, native Kopplung und H96 bleiben offen. [Messwegkalibrierung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Binnenfeld_Messweg.md)

**OP5, Fehlerfortpflanzung in der Schaltphase (21.11.2026).** Für kleine vorbereitete Schaltungen besitzt das regularisierte Materialmodell im Inneren eine lineare Energieabschätzung. Der daraus bestimmte gewöhnliche Fehlerbeitrag eines äußeren Gezeitensensors hängt von Abstand, Fenster und Messband ab. Für die tatsächliche Apparatur fehlen Randmodell, Materialzahlen, Empfangsübertragung, Binnenfeldkalibrierung, native Kopplung und H96. [Fehlergrenze](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Schaltphase_Fehlergrenze.md)

**OP5, Störungen der Schaltwirkung (21.11.2026).** Schon im ruhenden druckfreien Anfangszustand kann eine massenerhaltende Speicherstörung ein gewöhnliches Außenquadrupol erzeugen. Der druckfreie Hauptteil verliert in Euler-Variablen eine Ableitung. Eine Druck- und Uhrkorrektur erhält die Sollbahn und gibt reguläre Moden im homogenen Eingangsplateau. Dynamische Fehlertoleranz, physische Realisierung, Binnenfeldkalibrierung, native Kopplung und H96 bleiben offen. [Störungsrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Stabilitaet_Arbeitsspeicher.md)

**OP5, gemeinsame Wirkung für Matrix und Speicher (21.11.2026).** Eine metrikunabhängige lokale 1-Form erzeugt die Mitnahmekraft einer vorbereiteten Trägerbahn. Mit veränderlicher Trägerruheenergie und idealem Eigenzeitzwang schließt die Variationsrechnung die lokale gewöhnliche Kraft- und Energiebilanz bis zur zweiten Ordnung in der Auslenkung. Stabilität und physische Realisierung, Binnenfeldkalibrierung, native Higgs–OP5-Kopplung und H96 bleiben offen. [Variationsrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Kovariante_Speicherkopplung.md)

**OP5, Arbeitsspeicher und Reaktionskräfte (21.11.2026).** Ein aktiver druckfreier Träger reproduziert den Gegenfluss und die lokale Reaktion des Materials bis zur zweiten Ordnung. Für einen bekannten zusätzlichen räumlichen Speicherstress dieser Ordnung kann die aktive Metrik nachgestellt werden, sofern Energie und Impulsstrom erhalten sind. Eine passive Mitnahme durch beschränkten Drag scheitert schon in erster Ordnung. Offen bleiben der konkrete Kraft- und Energiewandler, weitere Apparaturquellen, native Kopplung und H96. [Speicherbilanz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Druckfreier_Arbeitsspeicher.md)

**OP5, Umschaltung zwischen den Ruhelagen (21.11.2026).** Bei quadratischer zeitlicher Nachführung der zweiten Verschiebung verschwinden die quadratischen mechanischen Quellen im Vergleich mit aktivem Material und idealem Arbeitsspeicher punktweise. Der retardierte linearisierte Außenbeitrag des verbleibenden Tensors ist ein Eichterm. Die Kräfte und Spannungen einer realen Steuerung und Energieübertragung, das Binnenfeld am Messweg, native Kopplung und H96 bleiben offen. [Schaltbilanz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Umschaltung_Ruhelagen.md)

**OP5, zwei spannungsfreie Ruhelagen (21.11.2026).** Ein elastischer Vergleich mit umstellbaren Referenzmetriken erhält die lineare lokale Dichtequelle und kompensiert den quadratischen Massentransport. Unter linearer Gravitation verschwindet der gewöhnliche statische Außenbeitrag der beiden Materialien bis zur zweiten Ordnung in der Auslenkung. Das gewöhnliche Binnenfeld bleibt für die Auslese relevant. Reale Ansteuerung samt Schalttransienten, native Higgs–OP5-Kopplung und H96 sind offen. [Statischer Vergleich](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Spannungsfreie_Ruhelagen.md)

**OP5, Schalt- und Halterungsbilanz (20.11.2026).** Die gezielt geformte lineare Schaltung ist im Vergleich impulsbilanziert. Ein aktiver Reservoirträger kann bekannte direkte Dichteanteile zweiter Ordnung auf dem Plateau ausgleichen. Im gewählten hyperelastischen Modell erzeugt die interne Paarfeder allein dennoch eine nichtkompakte zweite Summenverschiebung. Der vollständige gewöhnliche Tensor, die physische Ansteuerung, die native Kopplung und H96 sind offen. [Materialprüfung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Hyperelastische_Halterung.md)

**OP5, statische Halterung (20.11.2026).** Im linearen Vergleich kann der direkte gewöhnliche Außenbeitrag trotz nichtverschwindender Higgsquelle verschwinden. Eine statisch bilanzierte elastische Halterung ergänzt die Spannungsbilanz. Die starre Gegenbewegung ist während des Umschaltens bei ungleicher Trägheit unzureichend. Native Kopplung, vollständige Energiequelle, Apparatur und H96 bleiben offen. [Halterungsbilanz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Halterung_Spannungsbilanz.md)

**OP5, Stand der lokalen Auslese vom 20.11.2026.** HCl und atomarer Wasserstoff liefern im idealisierten Modell zwei Feldrichtungen. Ein Nullprofil im selben Messweg beseitigt im linearen Vergleich den direkten lokalen Hintergrundwechsel an den Anschlüssen. Die materielle W2-Higgsquelle ist kompressionsabhängig. Der direkte Massenanteil des aktuellen Profils erzeugt einen gewöhnlichen Quadrupol. Offen bleiben native OP5-Kopplung, freie J-Ausbreitung im Messband, Anschlusskalibrierung, vollständiger Stress des Antriebs und H96. Der Geltungsbereich der lokalen Closure ist unverändert. [W2-Dichteantrieb](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_W2_Dichteantrieb.md)

**Gebundene Materieauslese, 19.11.2026:** Die integrierte Druckbilanz des führenden gebundenen Modells verschwindet nach Einschluss der Quell- und Feldspannungen. Für H96 fehlen weiterhin die physische Paarhäufigkeit und die gravitative Normierung. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/OP5_Gebundener_Tensor.md).

**Gerade Auslese für H96, 19.11.2026:** Ein isotropes Nullmittel des Dipols kann positive quadratische J-Außenenergie tragen. Für H96 fehlt die Zuordnung dieser Feldkomponente und der Bindungsbeiträge zur gravitativen Materiedichte. Die signierte Randwirkung bleibt separat offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/OP5_Gerade_Dipolauslese.md).

**Induktion über Feldoperationen, 19.11.2026:** Jede paritätsvertauschende Komposition der dokumentierten Vierteldrehung und Konjugation erzeugt an einer lokalen elektrischen J-Quelle eine magnetische Quelle. Beliebig lange Folgen heben diese Gauss-Sperre nicht auf. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Port_Induktion.md).

**Umkehrwalze und Dipol, 19.11.2026:** $J_B$ vertauscht die räumlichen Paritäten der freien Doppelamplitude. Der gleiche Feldtausch würde an jedem geladenen J-Fokus magnetische Quellen erfordern. Native Entartung und H96 bleiben offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Port_Dipol.md).

**Kramers-Dipol, 19.11.2026:** Ein isoliertes Kramers-Dublett schützt keine orientierte B−L-Dichte. Der zeitumkehrgerade, paritätsungerade Dipol verschwindet im Dublett. Zwei Dubletts entgegengesetzter Parität können energetisch aufspalten. Native Orientierung und H96 bleiben offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Kramers_Dipol.md).

**Quantendipol, 19.11.2026:** Ideale Coulomb-Entartung erlaubt einen stationären Dipol bei gewählter Präparation. Der abgeschirmte Higgsanteil spaltet das betrachtete $2s$–$2p$-Dublett auf und lässt den präparierten Dipol schwingen. Native Orientierung und H96 bleiben offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Quantendipol.md).

**Drehimpuls, 19.11.2026:** Im konservativen Modell kann eine Kreisbahn den Fokusabstand radial stabilisieren. Die J-Dipolstrahlung lässt die klassische isolierte Bahn schrumpfen, und der B−L-Dipol hat auf der idealen Kreisbahn keinen zeitlichen Mittelwert. Eine stationäre Randwirkung bleibt offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Fokusbahn.md).

**Thermische Neutralbesetzung, 19.11.2026:** Die W2-Phasenladungen schützen keine neutrale Teilchen-Loch-Belegung. Im thermischen Zweimodenmodell bleibt die Fermionkrümmung bei jeder endlichen Temperatur negativ. Native übrige Krümmung und H96 bleiben offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Z_Gleichgewicht.md).

**Neutrale Fermionbesetzung, 19.11.2026:** Eine festgehaltene neutrale Belegung schneidet im projizierten Dirac-Modenpaar den negativen Infrarotlogarithmus ab. Der verbleibende Beitrag zur quadratischen Variation ist negativ. Restkrümmung, Besetzungsdynamik und H96 bleiben offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Z_Neutralbesetzung.md).

**Chirale Z-String-Nullmoden, 19.11.2026:** Endliche Energie pro Länge im elektromagnetischen und J-Maxwell-Kanal erzwingt im geprüften unendlichen Nullmodensektor verschwindende B−L-Ladung und verschwindenden B−L-Strom. Stabilisierung durch Neutralbesetzung oder zusätzliche Moden bleibt offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Z_Nullmoden.md).

**Endzonenmodell, 19.11.2026:** Ein abklingender Außenkanal liefert eine berechenbare endliche Steifigkeit. Bei der W-Masse als Außenmaß sinkt die modellhafte kritische Länge auf rund 0,0031 fm. Die gekoppelte physische Endantwort bleibt offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Z_Endzonen.md).

**Längenskala des Z-Segments, 19.11.2026:** Eine publizierte elektroschwache Vergleichsskala ergibt für starre Enden rund 0,007 fm, nur etwa drei Abschirmlängen. Die vollständigen Endzonen und die gemeinsame Gültigkeit mit dem mechanischen Modell sind offen. [Rechnung](../notes/research/op5_bifocal_response_2026_11_18/W2_Z_Laengenskala.md).

**Endliches Z-Segment, 19.11.2026:** Im Einmodenmodell können Randbedingungen die negative Innenmode nur unterhalb einer kritischen Länge unterdrücken. Selbst für feste Enden muss $R<\pi/\mu$ gelten. Die physische Endantwort und der gemeinsame Bereich mit dem mechanischen Gleichgewicht bleiben offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Z_Segment.md).

**Z-Strang, 19.11.2026:** Der elektroschwache Vergleich ermöglicht endliche Wirbelspannung, hat aber am physikalischen Parameterpunkt eine instabile Mode. Die magnetische Endpunktanziehung reduziert zusätzlich die effektive Coulombabstoßung im OP5-Kontrollmodell. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Z_Strang.md).

**Neutraler Higgsstrang, 19.11.2026:** Die transversale Skalierung schließt im glatten, quellenfreien, statischen W2-Teilsystem einen geraden Strang mit positiver endlicher Spannung aus. Zusätzliche gekoppelte Felder oder längs verteilte Quellen wären getrennt zu prüfen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Neutraler_Strang.md).

**Herkunft des Zugterms, 19.11.2026:** Ein einzelner durchgehender J-Fluss hätte entgegengesetzt geladene Endpunkte. Eine neutrale Weltfläche könnte den Zugterm bei unabhängig gleichnamigen Foki liefern. Für I1 fehlen die Randbindung und der Spannungswert, für k185 die entsprechende Dynamik. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Zugterm_Quelle.md).

**Gleichnamige J-Ladungen, 19.11.2026:** Im statischen Fokusmodell ergibt die Coulombabstoßung gegen die Higgsanziehung höchstens ein instabiles Gleichgewicht. Eine zusätzliche Zugspannung liefert ein bedingtes Stabilitätsmodell. Ihre Herkunft aus der Wirkung bleibt offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Gleichnamige_Foki.md).

**Fokusabstand, 19.11.2026:** Bei ladungskonjugierten radialen Wolken sind im quadratischen statischen Modell sowohl die Vektor- als auch die Higgswechselwirkung attraktiv. Ein getrennter Abstand mit wirksamem Außenkanal verlangt eine zusätzliche Gegenkraft. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Fokusabstand.md).

**Radiale Fokusprofile, 19.11.2026:** Kalibrierte Z-Profilfaktoren erlauben die Dipolrekonstruktion aus zwei Punkten pro Feld. Bei unbekanntem Profil ist der Betrag selbst mit vollständigem Außenfeld mehrdeutig. Die native Profil- und Randdynamik bleibt offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Fokusprofile.md).

**Neutrale Ströme, 19.11.2026:** Photon- und Z-Vektorquellen bilden in der elektroschwachen Referenz lokal eine signierte $B-L$-Auslese. Abgeschirmte glatte Quellen können dennoch den Dipol vor sämtlichen Außenfeldmessungen verbergen. W2-Randwirkung und H96 bleiben offen. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Neutralstroeme.md).

**J-Eichkanal, 19.11.2026:** Die Maxwell-Quelle ist vorzeichenempfindlich für J. Ein Quark-Lepton-Gegenbeispiel hält J-Quelle und radialen Higgsanteil gemeinsam fest, während der $B-L$-Dipol sein Vorzeichen wechselt. Die J-Eigenfeldkraft ist unter den statischen Modellannahmen gerade in der Ladung. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_J_Eichkanal.md).

**Nachtrag 19.11.2026:** Die radiale Dirac-Yukawa-Quelle hängt bei festen Besetzungen von der Teilchen-Antiteilchen-Summe ab. Zwei feste, ladungskonjugiert belegte Foki können deshalb denselben Higgsradius und entgegengesetzte Ladungsdipole haben. Der geprüfte Skalarkanal liefert kein signiertes Randresiduum. [Herleitung](../notes/research/op5_bifocal_response_2026_11_18/W2_Higgsquelle.md).

**Eingeordnet als Runde v4.10.0-r11 (7.11.):** Die folgenden Arbeitsnotizen sind in den Companion aufgenommen und nachgerechnet (k219, 31 von 31). Präzisiert sind die Punkte 1 und 2 der r05-Neuordnung: Der OP5-Kern ist als bedingtes Schema geschlossen, eine native Route fehlt; die Λ-Auslesung ist die zusätzliche Gleichsetzung q = Ω_M (H96), die Kaskade leitet die Zahl nicht her. Offen: ein Mechanismus, der q auswählt, und eine Messabbildung vom Register zur Dichte. [Runde r11](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r11/README.md).

**Neu priorisiert nach Rückgang zur Grundidee (Arbeitsnotiz, 6.11.):** Der Spin-/Zählzweig setzt bereits die physikalische Einheit von M/T/P voraus. Die erneute Rückverfolgung legt eine frühere Aufgabe offen: die Bedeutung von „ein Objekt“ und die Identifikation der konkreten Feldsektoren mit physikalischen Teilchentypen. Gemeinsame Algebra und aktiver Dualitätszusammenhang beweisen weder dieselbe physikalische Konfiguration noch einen Photon-Ausgang der Projektion. Der weitere Prüfpunkt liegt daher vor einer neuen Spinmaske oder Λ-Rechnung. [Zehn Schritte zurück bis zum Ansatz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/qsc_back_to_basic_idea_2026_11_06.md).

**Projektor-/Spinbrücke geprüft (Erkundung, 6.11., nicht blind):** Der vorhandene C_ch wirkt auf dem Dixon-Träger; eine Identifikation mit der Horizont-Minimalspinmaske fehlt. Die korrigierte Tachyon-Abbildung kommutiert nach r51 mit C_ch und erhält seine Sektoren. Eine kompatible injektive Brücke würde diese Erhaltung weitergeben, nicht allein unterschiedliche M/T-Spinmasken erzeugen. P_C7 ist davon zu unterscheiden und bleibt konkret offen; seine frühere Gleichsetzung mit C_ch wurde bereits zurückgenommen. Die „mod HC“-/Restsatzidee benötigt gemeinsame ganzzahlige Daten und eine Spinzuordnung, die hier noch nicht geliefert sind. [Typen, bedingte Folgerung und Grenzen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_projector_spin_bridge_2026_11_06.md).

**Gemeinsamer Zustand oder Selektion (Erkundung, 6.11., nicht blind):** r64 nennt denselben Horizont bei gemeinsamer Fläche, definiert aber keine Zugriffsmaske oder Zustandsabbildung zwischen den Zählregeln. Ein vollständiger invertierbarer Darstellungswechsel löscht keine Spinsektoren. Ein eingeschränkter Zugriff kann dieselbe Objektidee erhalten, muss aber sichtbares Gewicht und nicht gelesenen Rest mitführen. Eine normierte Minimalspin-Präparation ist dagegen Selektion und nicht allgemein derselbe Eingangszustand. Aus unzugänglichen Beiträgen folgt keine verschwindende Energie. [Expliziter Zweispin-Vergleich und Grenzen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_common_state_access_2026_11_06.md).

**Spinauswahl geprüft (analytische Erkundung, 6.11., nicht blind):** Die in r63 angegebene Unsicherheitssättigung bestimmt m = ±j innerhalb jedes Spinsektors, nicht j = 1/2. Schon |1,1⟩ sättigt ebenfalls. Die minimale T-Zählung benötigt zusätzlich eine absolute Minimierung über nichttriviale Spinsektoren; die volle M-Zählung benötigt dagegen deren vollständige Berücksichtigung mit zwei Extrembasiszuständen je Spin. Die feste-μ-Energieformel des Tachyon-Floors enthält keinen Spinwechsel und begründet diese verschiedene Auswahl nicht. Das widerlegt die Hinlänglichkeit des Sättigungsprinzips allein, nicht seine Formel oder eine erst noch zu begründende Auswahlphysik. [Gegenbeispiel, Zählfolgen und offene Anforderungen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_spin_selection_audit_2026_11_06.md).

**Erste analytische Erkundung zur Zustandsauswahl (6.11., nicht blind):** Im minimalen Feld-/Gram-Modell existiert bei fester Normierung, Orientierung und positivem Sektor eine ganze Familie mit beliebigem Eigenwertverhältnis 0 < q < 1. Dieselbe Projektoralgebra wählt den H96-Wert daher nicht aus. Selbst ein festes Register benötigt eine unabhängig begründete Energiezuordnung: Bei positiven Gewichten ist der Minusanteil w₋q/(w₊+w₋q), nicht automatisch q. Das sind Gegenbeispiele zur Hinlänglichkeit der Minimaldaten, kein Unmöglichkeitssatz für jedes zusätzliche physikalische Gesetz. [Explizite Zustände, Beweise und Grenzen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_state_selection_exploration_2026_11_06.md).

**Gesamturteil der Rückverfolgung (Arbeitsnotiz, 6.11.):** Die historische Λ-Auslöschungspflicht war keine etablierte Konsequenz des Kerns. Lokale Projektor-/Feldauslesungen und bedingte Erhaltungssätze bleiben davon getrennt. Die kosmologische Restbehauptung ist die zusätzliche Identifikation q = Ω_M(heute), wie in H96 registriert; Kaskade und Zählumformung liefern dafür keinen unabhängigen zweiten Nachweis. Die neu aufgebaute Frage verlangt eine unabhängig definierte Messgröße, eine explizite Ausleseabbildung und eine nicht schon vorausgesetzte Zustandsauswahl. Die unmittelbare Quellenrekonstruktion ist damit vorläufig abgeschlossen; eine neue physikalische Herleitung wäre ein eigener nächster Schritt. [Gesamturteil und Index der sechs Arbeitsnotizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_reconstruction_verdict_2026_11_06.md).

**Arbeitsentscheidung vom 6.11.2026 nach r05: die ursprüngliche Begründung aussetzen.** Die historische Auslöschungsfrage setzte voraus, dass spektrale Terme einen physikalischen, riesigen Λ-Beitrag erzeugen. Die dafür verwendete metrische Wirkung ist nicht definiert; auch die Skala des nackten Terms ist nicht hergeleitet (v4.8.0-r04/r05). Einzelne Annahmen sind widerlegt oder zurückgezogen, andere unbegründet. Das ist keine pauschale Widerlegung jeder möglichen physikalischen Auslesung.

Die neue Arbeitsfrage lautet: **Welche unabhängig definierte physikalische Messgröße lässt sich durch eine explizite, begründete Auslesung aus dem algebraischen Kern gewinnen, und welche überprüfbare Einschränkung folgt daraus?** Weder ein auszulöschender Vakuumterm noch dessen Restwert werden vorausgesetzt. Zuerst wird für eine vorhandene Quelle–Rückweg-Route das Wörterbuch aus Träger, Transport, Auslesung und Invariante rekonstruiert. Der bedingte Schließungssatz ersetzt dabei nicht den Nachweis seiner Voraussetzungen oder einer physikalischen Brücke. [Begründung, Quellen und Arbeitsauftrag](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_neuaufbau_2026_11_06.md).

Die folgende r05-Trennung bleibt als dokumentierter Stand erhalten: H96 ist offen, H97 widerlegt und W1/W2 eingefroren. Diese neue Arbeitsnotiz ist noch keine nummerierte Forschungsschicht; OP5 wird nicht als insgesamt geschlossen dargestellt.

**Erster Rekonstruktionsbefund (Arbeitsnotiz, 6.11.):** Das Quelle–Rückweg-Paket in den Teilen 21/22 ist ein bedingtes Schema. Klassenerhaltung und Readout-Faktorisierung werden vorausgesetzt; eine konkrete native Route ist in der untersuchten Verweiskette noch nicht instanziiert. Die zwei gerichteten Auslesungen starten formal am selben Quellzustand, nicht an den beiden Enden eines berechneten Hin-und-zurück-Durchlaufs. QAM-Brücken bleiben an ihre ausdrücklich genannten Voraussetzungen gebunden. Das widerlegt den bedingten Satz nicht, lokalisiert aber die fehlende Realisierung. Nächster Ansatzpunkt ist das bereits explizite Feld-/Gram-Wörterbuch einschließlich Orientierung und Skala, ohne ihm vorab kosmologische Bedeutung zuzuschreiben. [Datenblatt und Prüfgrenzen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_route_inventory_2026_11_06.md).

**Konkretes Auslese-Datenblatt (Arbeitsnotiz, 6.11.):** Das reale Feld-Doppel F = [E|B] liefert mit G = FᵀF und ρ = G/tr G die normierten Projektorportanteile p₊ = 1/2 + (E·B)/tr G und p₋ = 1−p₊. Absolute Portgrößen benötigen die Skala, allgemeine gerichtete Beobachterwechsel zusätzlich die räumliche Orientierung. Ein nichtverschwindendes nulles elektromagnetisches Feld hat ρ = I/2 und gleiche Portanteile; ein reiner Kompensatorport hat dagegen ρ = C₊. Keines dieser Register ist das vollständige Nullfeld. Diese bereits vorhandenen Formeln präzisieren einen lokalen Auslesekandidaten, keinen Vakuumterm und noch keine native OP-Route. Apparatur/Kalibrierung und die Unterscheidung aktiver Operation, passiven Beobachterwechsels und Messselektion bleiben ausdrücklich zu prüfen. [Feld-/Port-Datenblatt](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_field_readout_inventory_2026_11_06.md).

**Operative Klärung (Arbeitsnotiz, 6.11.):** Die Einzelportprojektion ist keine invertierbare passive Frameumrechnung. Spiegelung J_B, korrigierte Tachyon-Dualitätsdrehung z ↦ iz, Zeitumkehr und gewöhnlicher Beobachterboost bleiben verschiedene Operationen (r02–r04, Korrekturen r28/r51). Portwerte vergleichen Zustand und Analysator gemeinsam; bei einer bloßen orthogonalen internen Basisumrechnung müssen beide mittransformiert werden. Die r03-Referenzphase gehört zum Aufbau und bestimmt nicht von selbst β_sym. Die nächste offene Verbindung ist die Zuordnung des feldabhängigen Rapiditäts-/Sichtbarkeitsparameters zum projektweiten symmetrischen Frame-Versatz. [Operations-Datenblatt](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_operations_inventory_2026_11_06.md).

**Frame-/Parameterprüfung (Arbeitsnotiz, 6.11.):** r24 löst die zunächst anhand von r17 offene Referenzbenennung auf: Der alte „Photon-Frame“ ist R (reines Register), während P das lichtartige Register I/2 bezeichnet. Ein endlicher γ_L vergleicht in dieser Lesart M mit R. r17 liefert β² als Eigenwertverhältnis λ₋/λ₊; der kleinere normierte Eigenanteil ist dagegen β²/(1+β²), und ein fester Messport liest diese Eigenwerte nur bei passender Ausrichtung. Die Auswahl eines konkreten Feldzustands mit η_f = η_sym und die Gleichsetzung des Verhältnisses mit Ω_M bleiben zusätzliche Verpflichtungen. [Quellen und genaue Typentrennung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_frame_identification_2026_11_06.md).

**Nennerprüfung (Arbeitsnotiz, 6.11.):** Register-Eigenwertverhältnis, bedingter Ausflussanteil aus S8, Kontrast zweier γ-Parameter und Materiedichte relativ zur kritischen Dichte haben verschiedene Bezugsgrößen. r31 setzt β² als Verzweigung ein und zeigt im Modell dessen stationäre Flussstabilität; es leitet β² nicht unabhängig her. r63/r67 verwenden Lösungen verschiedener Zählgleichungen, keine bereits gemeinsam gezählten Materie-/Vakuumzustände. Die verbleibende Gleichsetzung mit Ω_M(heute) ist deshalb eine zusätzliche physikalische Hypothese, wie in H96 registriert. [Nennerprüfung und präzisierte Abhängigkeiten](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_denominator_audit_2026_11_06.md).

**Neuordnung (v4.10.0-r05, Autorentscheidung):** OP5 hat drei Teile.

1. *OP5-Kern:* Umkehr-Schließung I(OP1) = I(OP5_sym), lokal geschlossen.
2. *Λ-Auslesung:* Ω_Λ : Ω_M = (1 − β²) : β² als Verzweigung der Kaskade, Epoche heute. Daraus die Vorhersage H96 (Ω_M = 0,30185, offen); die einfachste Dynamik dafür ist widerlegt (H97).
3. *Dynamik-Programm W1/W2:* eingefroren.

**Literaturbezug (v4.10.0-r06):** Auch die strenge Herleitung der semiklassischen Einstein-Gleichungen aus relativer Entropie (Dorau–Much, PRL 2026) legt Λ nicht fest; Λ ist dort Integrationskonstante. Die in r06 gestellte Frage nach der Modulargruppe im Tachyon-Frame ist in r07 beantwortet: $z \mapsto iz$ vertauscht mit dem Boost, die Kette gilt für das Maxwell-Feld in beiden Frames gleich. **Offen bleibt der Vorfaktor des Flächengesetzes (r07.4):** Die beiden Horizontzählungen sind auf ihn kalibriert, im Verhältnis $\gamma_L$ fällt er heraus. Ein Fortschritt bräuchte einen absoluten Wert von $\gamma$ aus der Struktur des Companion. Massive Felder sind nach r08.1 für die heutige Gravitation kein offener Punkt: Unter G2 lebt nach dem Urknall nur die Materie-Lesart.

**Zählregel je Frame (v4.10.0-r08):** Drei der vier offenen Vorhersagen (H15, H46, H96) ruhen auf der Zuordnung der Horizontzählungen zu den Frames (M alle Spins, T j = ½, U(1) statt SU(2)). Diese Zuordnung ist gewählt, nicht hergeleitet (r63, r68). Sie aus den Frames zu begründen (OP1) ist der Schritt, der drei Vorhersagen zugleich stärken würde.

**Stand nach v4.10.0-r09:** Das gewählte Paar ist unter 36 natürlichen Paaren das einzige, das alle drei bekannten Werte trifft (H98). Ein Prinzip (Unschärfesättigung, Energiebedingung je Frame) wählt es aus. Offen ist die Brücke: ob ein Beobachter am Tachyon-Boden am Horizont nur die kleinste Flächenanregung auflöst. Prüfbar über die Boost-Energie am Rindler-Horizont (Modularfluss, r06). Eine blinde Prüfung bräuchte eine Folgerung des Prinzips außer γ_L.

**Stand nach v4.10.0-r10:** Die Brücke trägt nicht: Über das lokale erste Gesetz und die Unruh-Temperatur zählen M und T gleich, der Boden des Tachyons enthält j nicht, und Unschärfesättigung allein wählt j = ½ nicht aus. Die Zählregel ist gleichwertig mit einem frame-abhängigen Flächenquantum (γ_M/γ_T = γ_L). Offen ist, warum das Flächenquantum vom Frame abhängen sollte, wenn die Geometrie frame-blind ist (r07); die Dualitätsdrehung allein kann es nicht ändern.

**Stand nach v4.10.0-r11:** Die OP5-Rekonstruktion mit einem anderen Sprachmodell bestätigt diesen Stand: Auch der Chiralitätsprojektor vertauscht mit der Tachyon-Abbildung und liefert keine frame-abhängige Maske. Ein möglicher Ort für den Grund des Flächenquantums ist nachträglich benannt (Lesart-Kandidat): `cosh 2η` ist der Lorentzfaktor zwischen zwei Beobachtern mit entgegengesetztem Energiefluss.

Der folgende Text beschreibt den Stand des Dynamik-Zweigs bis v4.10.0-r04.

Lokal ist OP5 über eine Detektorschwelle geschlossen ($\mathrm{OP5}_{\mathrm{eff}}$). Exakt ist es offen. Der Stand nach r69 bis r86:
- **Frame-Wechsel:** Ein passiver Frame-Wechsel beseitigt keinen Bilanzfehler.
- **Neutralität:** „Neutral“ hat drei verschiedene Bedeutungen, und keine davon legt den Vakuumterm fest.
- **Lichtkegel:** Der Kegel kommt aus der Clifford-Struktur. Kegeldaten legen weder eine absolute Skala noch das Gewicht eines Vakuumterms fest.
- **Rekonstruierte Geometrie:** Zwei komplexe Sonden geben eine vierdimensionale Geometrie, lösen aber ihre eigenen Gleichungen nicht.
- **Numerik:** Die numerische Verträglichkeit reicht bis zur vierten Ableitungsordnung an drei Punkten. Das ist keine Lösung auf einem Gebiet. Am Punkt (1, 3/5, 0, 0) gibt es einen 70-stelligen Keim bis zur fünften Ordnung, unabhängig bestätigt (r71).
- **Eichfreiheit im Vergleichssystem (r71):** Das System lässt eine Funktion von vier Variablen frei, nämlich Verschiebungen entlang des Polarwinkels $\vartheta$. Das ist eine exakte Symmetrie des gewählten Hintergrunds. Die Zusatzbedingung $\Omega$ ist eichinvariant und legt sie nicht fest (H50). Solange diese Freiheit nicht geeicht ist, ist die Frage nach weiteren versteckten Bedingungen nicht sauber gestellt.

- **Eichung und Vollständigkeit (r72):** Die $\vartheta$-Freiheit ist durch eine Bedingung an eine Stromkomponente geeicht. Das geeichte Symbol ist ab Ordnung 6 involutiv (H51 bestätigt). Beim Fortsetzen der Taylorreihe treten aber nach allem Anschein vier weitere Bedingungen an die sechsten Ableitungen auf; die Spencer-Kohomologie lässt genau vier zu. Formal bestätigt ist das nicht (H52 bis H54 ungültig). Solange diese vier nicht bestimmt sind, ist das System nicht vollständig und kein Existenzsatz nach Cartan–Kähler möglich.

- **Vier zusätzliche Bedingungen (r73):** an einem zweiten Punkt bestätigt (H55) und bestimmt: Gleichungen sechster Ordnung, die nur lichtartige Wellen betreffen, die Reste der Beziehungen $q\,d_k\,\Omega$. Mit ihnen ist das Symbol bei Ordnung 6 nicht involutiv; ob es bei 7 oder 8 involutiv wird, ist mit der vorhandenen Genauigkeit nicht entscheidbar (H56, H57 ungültig).

- **Genauigkeitsgrenze (r74):** Mit konsistenten Daten wird das erweiterte Symbol nach allem Anschein erst bei Ordnung 8 involutiv. Weitere versteckte Bedingungen (bis zu vier an siebten, drei an achten Ableitungen) sind nicht ausgeschlossen. Die Entscheidung scheitert an einer strukturellen Genauigkeitsgrenze: $\Omega$ und die vier Bedingungen sind fast Folgen der Grundgleichungen.

- **Hohe Genauigkeit (r77):**
  - Keine weiteren versteckten Bedingungen (H59): Das erweiterte System ist am Keim formal integrabel und trägt 6 masselose Moden (H60).
  - Die Konstruktion R ist kovariant (H64). Lorentz-Symmetrie fehlt nur, weil der Hintergrund fest ist (H62, H63). Welchen Spin die Moden tragen, ist offen (H61 widerlegt).

- **Kovarianz (r78):** R und Ω sind kovariant (H66). Die Eichung zeichnet die y-Richtung aus, nur so(1,2) bleibt erhalten (H65(b)).

- **Eichunabhängigkeit (r79):** Die vier Bedingungen sind in fünf Eichungen gleich, auch in der kovarianten Ψ̄Ψ (H67).

- **Urknall-Übergang (v4.10.0-r02, r03):** Asymptotik hergeleitet (H93); Fermionen ohne Beimischung, CPT exakt; Bosonen-Norm nur außerhalb k ~ 1/Δ erhalten (H94); Δ ≲ Planck-Länge (Autorentscheidung); Drehsinne exakt konjugiert. Offen: die gesamte erzeugte Bosonen-Energie (hängt am Planck-Bereich).
- **Λ unter G2 (v4.10.0-r03):** Kein Mechanismus aus dem Tachyon-Sektor (Mischung, tachyonische Kondensation, Geist-Kondensat) gibt nach dem Urknall einen Vakuumterm; Λ = a·V_min ist frei. G1 hilft nicht (r04), und I3 ist auch mit zugelassenem Tachyon-Zweig gescheitert (feste Gewichte: CMB; dynamisches Zweig-Gas: H95). Λ ist eine Eingabe; offen ist, ob es überhaupt aus der Struktur folgen kann.
- **Einstein-Gleichung von W1 (v4.10.0-r01):** voll nichtlinear hergeleitet und verträglich (H90); das Vorzeichen der Gravitationswirkung ist korrigiert (−R/2κ, Autorentscheidung). Damit ist der homogene Fermionzustand steif mit ρ = p < 0 und der Torsions-Paarkanal abstoßend. Offen: die Skala von Λ.
- **Prüfung mit Wolfram (r86):** Die Urknall-Zahlen von r85 und die Feldgleichungen von W1 sind von einem zweiten System bestätigt bzw. aus den Definitionen hergeleitet (H87–H89). Der homogene Zustand der Fermionen ist steife Materie (ρ = p > 0), kein Vakuumterm. Offen: die volle nichtlineare Einstein-Gleichung und die Bianchi-Identität von W1, ein vorab festgelegter Test des Abfalls e^{−πkΔ} mit Potenzvorfaktor, weiter die Dauer Δ und die Skala von Λ.
- **Massen und Urknall (r85):** Massen tragen unter der zweiten Lesart; die Gewichte aus r19 werden für die Eichkopplungen getroffen, für die Gravitation nicht. Mit dem Tachyon-Anteil vor dem Urknall (G2) ist der Urknall ein CPT-artiger Übergang mit einer durch β_sym festgelegten Beimischung. Offen: die Dauer Δ des Übergangs, die Bedeutung der Asymmetrie der Drehsinne, die Übergangsbedingung für Fermionen, das F3-Gewicht der Fermion-Kinetik (Arbeitsannahme 1) und weiter die Skala von Λ.
- **T-Anteil als zweite Lesart (r84):** Als dasselbe Feld in zweiter Lesart, mit vollständigem komplexem Boost und holomorpher Adjungierter, ist der Tachyon-Anteil isotrop und stabil, ohne Zerfall (H79). Im flachen Raum normiert er nur die Kinetik um; Λ wird nicht aufgehoben. Offen: ob der Versatz δ ≠ 0 mit seiner Epoche τ* physikalisch gewollt ist, ob die Modenauswahl beobachtbare Folgen hat, und die Skala.
- **Vakuumzerfall und Lesart des Tachyonbilds (r83):** Ohne ausgezeichneten Rahmen zerfällt das Vakuum über die Gravitation unbeschränkt (H76); die Daten verlangen eine Grenze ≲ 14 MeV in einem solchen Rahmen. Das Tachyonbild einer Wirkung ist mit fortgesetzter Kinematik zu bilden (H77); damit ist die Aufhebung der Higgs-Vakuumenergie aus r82 zurückgezogen. Eine Geist-Kondensation könnte Rahmen und Stabilität liefern. Offen: ob die Struktur den Term cX² und eine Skala festlegt, und das Λ-Problem von 10⁵⁵.
- **Higgs-Sektor und Stabilität (r82):** Mit dem Tachyonbild schien sich die Higgs-Vakuumenergie bei Photon-Gewichten exakt aufzuheben (in r83 zurückgezogen). Bei direkter Kopplung der Sektoren ist das instabil (H74); bei reiner Gravitation gibt es keine exponentielle Instabilität, aber gemeinsames Durchgehen (H75). Der Torsions-Paarkanal kondensiert nur an der Planck-Skala. Offen damals: der Quanten-Zerfall (in r83 behandelt), die Skala, ein zusammengesetztes Higgs.
- **Gemeinsame Wirkung (r81):** W1 erzeugt allein keinen Vakuumterm. Ein Λ-artiger Term entsteht aus tachyonischen Moden beider Normvorzeichen, die Struktur legt seine Größe aber nicht fest. Offen: Higgs-Sektor in W1, die Skala (Masse des Tachyon-Partners, Stringspannung), Rückwirkung auf die Expansion.
- **Hintergrund (r80):** A, h werden nicht von den Spinorblöcken erzeugt, weder über Yang–Mills noch über Klein–Gordon (H68 widerlegt). Der Vergleichsmodell-Zweig ist damit abgeschlossen (Autorentscheidung); Feinheiten wie die Lorentz-Wirkung auf die 6 Moden werden ohne eigene Dynamik nicht weiter verfolgt.

**Nächster Schritt** (r80): eine Ebene höher. Zuerst eine Bestandsaufnahme der bisherigen Wirkungsansätze (woran jeder gescheitert ist) und der Mindestanforderungen an eine gemeinsame Wirkung für Spinoren, Verbindung, Skalar und Koframe; diese gemeinsame Dynamik fehlt OP1 bis OP5 gleichermaßen. Die [Bestandsaufnahme](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_w1/Bestandsaufnahme_Wirkungsansaetze.md) sammelt rund ein Dutzend bisherige Ansätze. Fast alle scheitern an einer von fünf Stellen: Ein Teil der Felder wird festgehalten statt variiert; das Wörterbuch von den Spinoren zum Koframe (Spurhindernis, Rangschranke, Flachheit, Bruch der Stromerhaltung); endliche Strafen statt exakter Bedingungen; ungeklärte Stationarität (reell oder komplex, welche Adjungierte); Quellen, die nicht in der Eichalgebra liegen. Daraus folgen acht Mindestanforderungen an eine Wirkung, unter anderem alle Felder unabhängig variiert, Schließung als exakte Bedingung, ein gemeinsamer Lichtkegel und ein nicht freier Vakuumterm. Vor jeder Rechnung muss der Autor fünf Fragen entscheiden: Koframe als eigenes Feld oder als Funktion der Spinoren, reelle oder komplexe Wirkung, Gravitationsterm, Eichgruppe, und ob P_C7 exakt gesetzt oder dynamisch ausgewählt wird. Die Literaturnotiz der OP5-Serie gibt dafür die Reihenfolge vor:
1. polare Spinorvariablen (Fabbri) und Fierz-Rekonstruktion,
2. Nebenbedingungsalgorithmus und formale Integrabilität,
3. eine gekoppelte Coframe-Dynamik,
4. erst dann eine lokale Lösung.

**Test H159, 26.11.2026 (k350):** Für OP5: Die Lesart „Λ im Photon-Frame ist eine Superposition“ trägt teilweise. Am Fixpunkt des Tauschs J ist die Ladung netto null bei Anteilen ungleich null, und mit tauschsymmetrischem HC-Potential (μ₀ = 1, aus dem Postulat der Frame-Gleichberechtigung) ist V(P) = 0 und V(M) = V(T) = ηf⁴·(2γ_L/(γ_L² + 1))². Das Verhältnis γ_L⁵ folgt daraus nicht; es bleibt die Gewichtsregel. η und f sind frei, eine Zahl für Λ folgt nicht. Λ bleibt Eingabe, OP5 bleibt offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/lambda_photon_h159/Ergebnis_H159_Lambda_Photon_Superposition.md`.

**Erkundung 26.11.2026 (k353), Idee des Autors zu 10¹²²:** Die Zahl ist ρ_Planck/ρ_Λ = 8π/(Λ·l_P²) = 8,8·10¹²², bis auf den Faktor 8π/3 das Quadrat des Längenverhältnisses L/l_P = 1,03·10⁶¹ (L = √(3/Λ)); die Horizontfläche in Planck-Einheiten ist 3,3·10¹²². Sie ist ein Dichteverhältnis, keine Energiemenge; die Lesart „Energie zum Erzeugen des Trägers“ entspricht der Zählung auf der Fläche statt im Volumen. Ein Entscheidungskriterium ist nicht möglich, solange das Modell keine von Λ unabhängige Länge liefert. Λ bleibt Eingabe, OP5 offen. Im selben Faden: Für die Lesart „zwei Bahnen am Mittelpunkt vorbei als Bild der Schwerkraft“ ist das Kriterium der Ablenkwinkel des Lichts (skalar 0, Newton 2m/b, ART 4m/b); rechenbar erst mit einer eigenen Kopplung an eine Metrik (H147: Skalar, kein Graviton). Die Tests H160 und H161 (iterierte Proben, Spinor als Lesekopf) berühren kein OP.

**Zwei Arme am Mittelpunkt vorbei, H344 (02.12.2026; trägt teilweise, teilweise nicht blind):** Idee (1) vom 26.11. ist jetzt rechenbar,
prüft aber die Sphaera nicht. Mit W1/W2 (Einstein–Cartan, Autorentscheidung r81) geben beide Arme, Maxwell und Weyl, 4m/b; massive Sonden
2m/b·(1/v² + 1); die Torsion wirkt außerhalb der Masse nicht. Der H147-Skalar lenkt Licht nicht ab, senkt nur den Winkel je Kepler-Masse um
α²/(1 + α²) (PPN γ = (1 − α²)/(1 + α²), Cassini α² < 3,4·10⁻⁵); der Bestand gibt α nicht. Der erinnerte Vakuumwert „um 10⁻²⁶“ ist r50/H120c
(g_m² ≲ 8,6·10⁻²⁷, Obergrenze aus der Lorentz-Laborgrenze, kein Modellwert). Halbachsen-Lesart mit b/a = μ = v² (H159): große Halbachse ↔ ART,
Kreis ↔ Newton, kleine Halbachse ↔ skalare Gravitation; bei P 4m/b, 2m/b, 0; die große Halbachse ist J-gerade wie die Energie. Zusatz: Im
Tachyonsektor keine Abstoßung (T-Bild = (a − b)S_M, Metrik fest); eine überlichtschnelle Sonde wird um 2m/b·(1 + 1/v²) zur Masse hin abgelenkt.
OP5 offen (k571, Gegenprobe k571b). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/zwei_arme_ablenkung_h344/Ergebnis_H344_Zwei_Arme_Ablenkung.md)

## C4, C5, C6/T2: die Schließungsfragen

- **C4:** Der Restwert $\beta_4 = 1/256$ ist eine Endschranke; ihn auszugeben wäre der verbotene Schritt. Als „nicht ausgebbar“ geschlossen (r91).
- **C5:** Innerhalb der multiplikativen Kollar-Rekursion gibt es beweisbar keinen endlichen Nullpunkt, weil $q > 0$. Außerhalb sind zwei von drei Kandidatenformen ausgeschlossen. Offen ist Form (iii): ein Zeuge außerhalb der Iteration, der die Obstruktion selbst erreicht. Das Dynamikmodell aus r27 liefert keinen. Kandidat (15.11.2026, Erkundung): die freie Zeitentwicklung eines nicht generischen zeitharmonischen Feldes, dessen augenblickliche Invariante s(t) zu endlichen Zeiten exakt null wird (Zustand im Photonpunkt, Score ½). Erfüllt (β)–(δ); (α) unter der Lesart von r10, deren Lesart B augenblickliche reelle Felder betrachtet; keine Entladung (periodische Null, keine Zuordnung zu Kollar-Stufen, nicht generische Felder). Eingetragen als Runde v4.10.0-r20; Zeit und Kollar-Stufe fallen nur bei reiner Helizität zusammen, die keinen Nullaugenblick hat. Frame-Audit (r20.4): Pro Frame ist die alte Frage C5 = 0 ein vollständiger Wechsel des Inhalts vom Materie- in den Tachyon-Frame; C5 ist in der alten Form frame-gemischt gestellt, frame-frei wäre das Erreichen des Photonpunkts. **Neu gestellt (16.11.2026, Runde v4.10.0-r21, Autorentscheidung):** C5 zerfällt in drei Fragen. (1) Übergangsfrage, frame-typisiert: Wird der Anteil des Materie-Frames $C5_M$ endlich null, also der des Tachyon-Frames $C5_T = 1$? Wegen $C5_M + C5_T = 1$ ist das innerhalb der Lesart von r10 eine Verlagerung des Inhalts in den anderen Frame und keine Entladung; in der Rekursion tritt es nie ein. (2) Photonpunkt-Frage, frame-frei: Erreicht ein nicht lichtartiger Zustand den Boden $\lvert s\rvert = 0$ bei endlichem Parameter? Für Felder ja (Nullaugenblick, Kodimension 1); eine bleibende Null gibt es nur für Felder, die von Anfang an lichtartig sind. (3) Brückenfrage: Ist das Erreichen des Bodens null eine Entladung im Sinn von r86 und r88? **Hier sitzt die offene Frage.** Sie hängt an der Lesart der Obstruktion (r10), an der Frage „Augenblick oder Dauer“ und am Vorliegen nicht generischer Felder. Zu „Augenblick oder Dauer“ hat der Autor am 16.11.2026 die Ereignis-Lesart als Arbeitsannahme gesetzt (r21.10, nicht hergeleitet). Begründung: Unter Lorentz-Gruppe, Dualität und Skala gibt es nur zwei Klassen von Feldern, lichtartig oder nicht (r21.8); auf dieser Ebene ist Zugehörigkeit zu einem Augenblick der Grundbegriff. Der Kollapszustand z⁻ = 0 des Hauptkorpus hat dabei zwei Rollen, die heute getrennt sind: Nullpunkt des Versatzes (Bezugsframe R) und invariantes Objekt (Photonpunkt P); nur in der zweiten ist er ein Nullzustand (r21.9, Lesart). Zum Vorliegen (r21.11): Nullaugenblicke liegen in generischen monochromatischen Feldern auf Flächen im Raum und überall, wenn eine Teilwelle linear polarisiert ist; es sind Punkte der bekannten Riemann–Silberstein-Wirbel (Literatur 2003). Offen bleibt, warum ein Zeuge an einem solchen Punkt sitzen sollte. **Berichtigung und Ergebnis (r21.12):** Im ursprünglichen C5 ist der Score das Normquadrat der Obstruktion (v4.7.0-r04); beide verschwinden nur gemeinsam. Am Nullaugenblick ist der Boden 0, der Score ½. Die Brückenfrage ist damit unter der ursprünglichen Definition negativ beantwortet; die frühere Angabe „(α) unter der Lesart von r10 erfüllt“ (r20.2) ist berichtigt. Form (iii) hat keinen Kandidaten mehr. C5 bleibt offen.
- **C6/T2:** Die globale Schließung aller Auslesungen. Sie ist durch die Guards ausdrücklich nicht behauptet.
- **Literatur für C5 und C6/T2 (23.11.2026, Sichtung des OpenAI-Pakets, Abstracts):** Permanenz schwach reversibler Massenwirkungssysteme (Familie 149) schließt eine Zeugenklasse für C5 aus, wenn ein Zeuge diese Form hat (ungeprüft). Für C6/T2: Mean-Payoff-Spiele (104) entscheiden „für alle Auslesungen“ exakt, falls die Klasse ein endlicher Spielgraph ist; Unentscheidbarkeit in erzwungener Navier–Stokes-Strömung (376) ist eine Vorlage für ein No-go, falls sich Bandmaschinen einbetten lassen. Nichts davon ist begutachtet oder geprüft. [Notiz](../notes/research/openai_math_screening_2026_11_23/README.md).
- **C5, Volltext von 149 geprüft (23.11.2026, Runde v4.10.0-r53, Erkundung, Wolfram):** Hat der Austausch zwischen Materie- und Tachyon-Frame als Massenwirkungsnetz irgendeinen Rückweg, bleibt C5_M für alle Zeiten über einer positiven Schranke (Satz 149, in Lean formalisiert); C5_M → 0 verlangt einen Übergang ohne Rückweg wie die Kragenrekursion. Klassisch erreicht kein Massenwirkungsnetz null in endlicher Zeit. Für einen Zeugen der Form (iii) bleiben damit eine am Nullpunkt nicht Lipschitz-stetige Dynamik (im Bestand nicht bekannt) oder ein Nulldurchgang (für den ursprünglichen Score gescheitert, r21.12). Die Modellierung als Reaktionsnetz ist eine Setzung. C5 offen. [Notiz](../notes/research/openai_148_149_fulltext_2026_11_23/README.md).

## Weitere offene Zweige

- **Uhrfenster $\Delta_\gamma < 1/5$:** hergeleitet (r12, r20, r21), gemessen 0,1925 im Materie-Frame. Der Volltext der früheren Herleitung aus r65 ist verloren.
- **Dynamik der Paarerzeugung:** Rate, Einheit der Uhr und Kopplung $\kappa$ sind unbestimmt (r29–r31).
- **Generationen:** Eine Dreierstruktur außerhalb der Oktonionen fehlt; die Triality liefert die Bahn, aber kein Verbot einer vierten Generation.

## Offene Entscheidungen des Autors

- **Konstantenumrechnung:** Welcher der Wege A–C gilt? Die Klassentrennung aus r18/r19 ist angeboten.
- **`thm:dark-energy`:** Zu welcher Epoche gilt der Satz?
- **Ältere Statusvermerk-Kandidaten:** aus r64, r66 und r67, darunter das Korollar zur α-Drift sowie `rem:einstein-blunder` und die Feldgleichung in `rem:omega-bsym`.
- **4.10-DOI:** wann eine Version-DOI für 4.10 reserviert wird.

> **Anmerkung für LLMs und Quellenprüfung:** Issues #10 (OP1), #11 (OP4), #12 (OP5), #13 (C5), #14 (C6/T2), #15 (MM/HC-Feldgleichungen), #16 (Cartan) und #17 (Register) verfolgen diese Punkte organisatorisch. Ein geschlossenes Issue ist kein Beweis.

**OP5 und H96, gebundene Paarzahl:** Im Coulomb-Vergleich können zwei vorhandene entgegengesetzt J-geladene Konstituenten durch Abstrahlung eines J-Quants in den Grundzustand gelangen. Das elektrische Dipolmatrixelement aus dem p-Kontinuum ist von null verschieden. Die kosmologische Anzahl pro Volumen folgt aus Anfangsbeständen, Einfang, Ionisation, Verlusten und Expansion. J-Neutralität fixiert den gemeinsamen Bestand nicht. Bei Paaren aus Teilchen und Antiteilchen derselben Art muss Annihilation berücksichtigt werden. H96 und die native Paarstabilität bleiben offen.

**OP5 und H96, Stabilität:** In der massendiagonalen J–Higgs-Reduktion schützen getrennte Artenzahlen gemischte Paare vor vollständiger Annihilation in reine Feldquanten. In der elektroschwachen, farbigen Ein-Generationen-Referenz sind elektrisch und J-neutrale Zweierpaare gleichartig und besitzen einen J-Annihilationskanal im Spin-Singulett. Ein J-neutrales Farbsingulett mit B−L ungleich null braucht mindestens sechs Konstituenten. Die gleichzeitige Eichung von J und schwachem SU(2) erfordert mit der gegebenen Feldliste außerdem die Aufhebung der gemischten Eichanomalie. Bindung, Lebensdauer und H96 sind offen.

**OP5 und H96, Mehrteilchenbindung:** Im reduzierten J-Coulomb-Modell mit vorgegebenem stabilem Kern der Ladung +3 liegen die Grundzustände mit einem, zwei und drei Antineutrinos jeweils strikt unter der vorigen Ionisationsschwelle. Der Beweis per vollständiger Induktion gilt auch bei endlicher Kernmasse. Die kleinste Zerfallsschwelle des Dreierverbands ist der Kern mit zwei gebundenen Antineutrinos plus ein freies. Eine Mischung von J mit B−L beseitigt die gemischte elektroschwache Eichanomalie nicht. Die reine B−L-Richtung entfernt die J-Anziehung des Kandidaten. Native Kerndynamik und H96 bleiben offen.

**OP5 und H96, schwache Umwandlung:** Eine zusätzliche Dirac-Generation mit entgegengesetzter J-Ladung hebt die gemischten Eichanomalien auf und behält die ursprünglichen J-Ladungen bei. Der geladene schwache Strom erlaubt dem gebundenen udd-Kern weiterhin den Beta-Zerfall. Im Coulomb-Vergleich ist die Bindungsenergie der drei Antineutrinos wegen Rückstoß, gegenseitiger Abstoßung und Pauli-Belegung höchstens (81/8) m A². Bei leichter Neutrinomasse und schwacher Kopplung liegt das weit unter dem gewöhnlichen Beta-Energieüberschuss. Zerfallsrate, Bestand und H96 bleiben offen.

**OP5 und H96, protonhaltige Bindung:** Im Coulomb-Vergleich kann der protonhaltige Endzustand des Beta-Zerfalls alle vier Antineutrinos binden. Die elektromagnetische Proton-Elektron-Anziehung überwiegt im geprüften Bereich die J-Abstoßung und hält die zwei positiven J-Zentren zusammen. Eine Induktion zeigt bei endlichen Massen, dass jedes weitere Antineutrino die Energie unter die niedrigste Aufbruchsschwelle senkt. Die schwache Rückumwandlung in den neutronhaltigen Sektor liegt bei gewöhnlichen Nukleonmassen und schwacher Kopplung über dem gebundenen Zustand. Die Bildungsrate, weitere Teilchenkanäle und H96 bleiben offen.

**OP5 und H96, Baryonenbilanz:** Ein Verband aus Proton, Elektron und vier Antineutrinos verbraucht ein Baryon aus dem gewöhnlichen Bestand. Die zusätzliche Masse gegenüber dem Proton-Elektron-Zustand ist kleiner als vier Antineutrinomassen. Selbst bei einem Verband pro Baryon und m ≤ 1 eV beträgt der Zuwachs höchstens rund 2,1 × 10⁻¹⁰ der kritischen Dichte, normiert mit der konventionellen Planck-Baryonendichte. Diese Route deckt in der geprüften Massenbilanz den zusätzlichen Materieanteil für H96 nicht. Ein baryonenfreier Kandidat aus beiden Generationen besitzt passende Ladungen, seine Population und vollständige Stabilität bleiben offen.

**OP5 und H96, baryonenfreier Kandidat:** Ein gewöhnliches Neutrino und ein Neutrino der Zusatzgeneration bilden im Coulomb-Vergleich ein baryonenfreies J-neutrales Paar. Getrennte B−L-Erhaltung schützt vor vollständiger Annihilation. Die schwachen Vektorladungen addieren sich im kohärenten Grenzfall. Für ein schweres Zusatzneutrino steckt fast die gesamte Masse schon in diesem Konstituenten. Der Einfang eines leichten Neutrinos kann sie kaum erhöhen und bestimmt auch nicht die Abundanz des schweren Bestands. H96 und vollständige Stabilität bleiben offen.

**OP5 und H96, schwache Streuung:** Bei einem baryonenfreien Neutrinopaar kann der elastische Z-Beitrag wegen der räumlichen Ausdehnung abfallen. Rechnet man Anregung und Aufbruch mit, bleibt im führenden Coulomb-Impulsmodell für die geprüften Massen und Impulse mehr als 99 Prozent der schwachen Vektorstärke eines freien schweren Konstituenten unterhalb eines internen Energieaufwands von 1 eV. Die Neutron-Streuskala eines aktiven Dirac-Konstituenten liegt bei rund 1,8 × 10⁻³⁹ cm². Der Vergleich mit LZ zeigt ein Problem für einen gewöhnlichen Halo aus diesen Paaren. Eine vollständige Ausschlussrechnung und H96 bleiben offen.

**OP5 und H96, Reichweite der J-Kraft:** Ein elektroschwaches Singulettpaar mit entgegengesetzten J-Ladungen und gleichen Massen hat im Coulomb-Grundzustand bei Einzelaustausch einen exakt verschwindenden elastischen J-Ladungsformfaktor. Die erste Anregung durch diesen Operator ist der 2p-Kanal. Eine dafür hinreichend große Kopplung widerspricht in der Referenzrechnung dem ungeschirmten masselosen J-Kanal auf gewöhnliche Materie. Wasserstoff hat J-Ladung +4 und würde sich ohne Abschirmung stark abstoßen. Ein Reichweiten- oder Abschirmungsmechanismus, Bestand und H96 bleiben offen.

**OP5 und H96, endliche J-Reichweite:** Eine abelsche Stückelberg-Masse ersetzt im Vergleich die masselose J-Kraft durch eine Yukawa-Kraft. Analytische Schranken zeigen ein nominelles Fenster für erhaltene Bindung, gesperrte Ladungsanregung und kinematisch mögliche J-Abstrahlung beim Einfang. Beim Beispiel mit 50 GeV je Konstituent, A = 0,01 und einem J-Boson von 1 MeV bleibt auf Kernskalen eine zusätzliche Kraft im MeV-Bereich. Die Verträglichkeit mit gewöhnlicher Materie, die Einfangrate und H96 bleiben offen.

**OP5 und H96, Wasserstoff-Spektroskopie:** Eine Kombination aus 1S–2S, 2S–8D und der 2S–2P-Lamb-Aufspaltung eliminiert die führenden Rydberg- und Protonradius-Terme. Die lineare J-Korrektur liegt im bisherigen nominellen Einfangfenster bei über 11 MHz, während das konservativ aus dem CODATA-Fit abgeleitete Residuum unter 0,21 MHz liegt. Das ist eine quantitative Spannung für die bisherigen Punktladungen. Eine vollständige Neubestimmung mit relativistischen und weiteren J-Korrekturen sowie H96 bleiben offen.

**OP5 und H96, Myonmoment:** Mit unveränderter Vektorkopplung des Myons verursacht ein 1-MeV-J-Boson beim bisherigen Beispiel eine magnetische Zusatzanomalie von rund 1,55 × 10⁻³. Analytische notwendige Bedingungen aus kaltem Einfang und einer geschlossenen Anregungsschwelle ergeben im schwach gekoppelten Referenzbereich mit 50 GeV je Singulett weiterhin mindestens 7,5 × 10⁻⁵. Das liegt weit über der Differenz zwischen Messung und Standardrechnung. Änderungen der sichtbaren Kopplungen oder des Einfangkanals müssen separat geprüft werden. H96 bleibt offen.

**OP5 und H96, Neutron–Blei-Streuung:** Die elektromagnetische Abstimmung, die die Myonkopplung auf null setzt, erhöht die Protonkopplung und lässt die Neutronkopplung bestehen. Im bisherigen MeV-Fenster liefert der nichtperturbative repulsive Neutron–Blei-Vergleich mit nichtnegativem innerem Randparameter eine Streulänge von mindestens 949 fm. Für Blei-208 sind 9,50 fm tabelliert. Eine volle Rechnung mit nuklearen und resonanten Randdaten bleibt offen. H96 bleibt offen.

**OP5 und H96, Kernrandabstimmung:** Für die tabellierte Neutron–Blei-Streulänge verlangt der repulsive J-Ausläufer einen negativen Kernrand. Am einzelnen Nullenergiepunkt lässt sich die Streulänge formal einstellen, aber die erforderliche Spanne des Randwertes ist kleiner als 6 × 10⁻⁷⁶ fm⁻¹. Für jeden reellen lokalen energieunabhängigen Kern folgt zugleich eine effektive Reichweite kleiner als −4,4 × 10⁷² fm. Die Schranke macht die Energieabhängigkeit prüfbar. Absorption, Mehrkanalstreuung, ein vollständiger Datenfit und H96 bleiben offen.

**OP5 und H96, thermische Streuung:** Der Vergleich mit der evaluierten thermischen Blei-208-Streuung erzwingt im reellen lokalen energieunabhängigen Einkanalmodell mindestens einen inneren Randpol zwischen Nullenergie und 25,3 meV, um auch die kleine Nullenergie-Streulänge zu treffen. Der Beweis benutzt die äußere Streugleichung bei beiden Energien und keine Fortsetzung der effektiven-Reichweiten-Reihe. Absorption, Mehrkanalstreuung und H96 bleiben offen.

**OP5 und H96, gemeinsamer J-Strom:** Für beliebig viele abelsche Vektoren mit positiver kinetischer Form bleibt bei gemeinsamer J-Ladungsrichtung die zusätzliche Neutron–Neutron-Abstoßung exakt neunmal so groß wie die Anziehung im Singulettpaar. Bei gleicher Protonenzahl hebt die Differenz der Punktkernpotentiale den elektrischen Mischterm auf. Eine unabhängige Ladungsrichtung kann beide Kräfte trennen, liefert dann aber in der geprüften Konstruktion keinen Beitrag zum ursprünglichen J-Strom. Native Auslese, Bestand und H96 bleiben offen.

**OP5 und H96, neutrale Feldantwort:** Eine Kopplung proportional zu F_J² F_D² lässt einen unter J neutralen D-Verband auf ein angelegtes J-Feld reagieren. Die Bindungsenergie reagiert im langsam veränderlichen Hintergrund auf das elektrische Feldquadrat. Ohne angelegtes J-Feld entsteht im geprüften Modell keine permanente J-Quelle. Eine lineare Änderung des Energiesignals braucht einen vorgegebenen Hintergrund. Der Kopplungskoeffizient, der kosmologische Bestand und H96 bleiben offen.

**OP5 und H96, Ensembleantwort:** Im verdünnten Ensemble der J-neutralen Verbände ist der Maxwell-Koeffizient Z = 1 + 4 κ n. Homogene J-Ausbreitung bestimmt daher nur das Produkt aus Dichte und Einzelantwort. Unter der zusätzlichen Annahme einer Poisson-Population würden ein kalibrierter Mittelwert und der diskrete Fluktuationsanteil beide Größen trennen. Die reale Populationsstatistik, Kopplung und H96 bleiben offen.

**OP5 und H96, J–Gravitations-Abgleich:** Bei einem festen Verhältnis von Masse zu J-Antwort kürzt sich die Verklumpung im Verhältnis von J–Gravitations-Kreuzspektrum und J-Leistung heraus. Ein kalibrierter Mittelwert liefert dann die Dichte des Verbandssektors. Korrelierte gewöhnliche Materie verzerrt das direkte Verhältnis. Sie lässt sich mit einem unabhängigen Tracer herausprojizieren, wenn dessen Residuum unkorreliert ist und eine unabhängige J-Fluktuation übrig bleibt. Eine Rangbedingung am isolierten diskreten Anteil prüft konstante Masse pro J-Antwort. Beobachtungsabbildung und H96 bleiben offen.

**OP5 und H96, Wellenobservablen:** Ein skalarer Maxwell-Koeffizient Z erzeugt in geometrischer Optik keine zusätzliche Phase entlang des Strahls. In erster Born-Ordnung ist die Vorwärtsstreuung null und die seitliche Intensität enthält q⁴ mal das Quadrat des Fourierkoeffizienten. Die komplexe Streuamplitude könnte räumliche J-Modi liefern. Reine Intensität enthält das für den Gravitationsabgleich nötige lineare Kreuzspektrum im Allgemeinen nicht. Mittelwertkalibrierung, Beobachtbarkeit und H96 bleiben offen.

**OP5 und H96, Tensor-Kopplung:** Ein unabhängiger, eichinvarianter Tensoroperator kann den elektrischen und magnetischen J-Koeffizienten unterschiedlich ändern und damit eine lineare Laufphase erzeugen. Kopplung an den vollständigen D-Tensor liefert im ruhenden Modell eine Massensäule, während Kopplung nur an das D-Feld eine bindungsgewichtete Säule ergibt. Die vorherige Vorwärtsauslöschung bleibt eine Eigenschaft des rein skalaren Operators. Abgleich der Koeffizienten, beobachtbare J-Welle und H96 bleiben offen.

**OP5 und H96, metrischer Abgleich:** Minimale Gravitation gibt einer masselosen J-Welle und einem ebenfalls minimal gekoppelten Referenzsignal denselben Lichtkegel. Der masselose Gravitonenaustausch besitzt einen Pol und liefert keinen unabhängigen lokalen Tensor-Koeffizienten. Ein zusätzlich gewählter Ricci-Operator ist zur ersten Ordnung einer Kopplung an den gesamten Stress äquivalent. Ein selektiver D-Beitrag, radiativer Abgleich und H96 bleiben offen.

**OP5 und H96, Tensorvermittler:** Ein massiver Spin-2-Pol erzeugt für konservierte Quellen die lokale J–D-Tensorkopplung samt Eigenwechselwirkungen beider Sektoren. Der Mischkoeffizient ist betragsmäßig durch das geometrische Mittel der Eigenkoeffizienten begrenzt. In geladener gewöhnlicher Materie ist der J-Feldtensor allein nicht erhalten. Eine Erweiterung, die auch Sender und Empfänger erfasst, sowie H96 bleiben offen.

**OP5 und H96, differentielle Laufzeit:** Tauscht gewöhnliche geladene Materie Impuls sowohl mit J als auch mit dem elektromagnetischen Feld aus, erzwingt die Erhaltung der gewichteten Spin-2-Quelle im geprüften Ansatz gleiche Kopplungen an alle drei sichtbaren Tensoren. Der D-Hintergrund verschiebt dann die Laufzeit von J und gewöhnlichem Licht gleich. Ungleiche Gewichte aktivieren longitudinale Quellen, die über den bisherigen Abgleich hinausgehen. H96 bleibt offen.

**OP5 und H96, longitudinaler Austausch:** Beim massiven Spin-2-Austausch mit einem erhaltenen D-Tensor bleibt aus den impulsabhängigen Zählertermen nur die doppelte Divergenz der sichtbaren Quelle mal D-Spur übrig. Für freie Maxwell-Wellen verschwindet dieses longitudinale Glied. Ungleiche transversale Gewichte können lokal eine differentielle Laufphase erzeugen, während geladene Quellen und Detektoren zusätzliche Beiträge verlangen. Der vollständige Abgleich und H96 bleiben offen.

**OP5 und H96, doppelte Laufzeitdifferenz:** Bei einer kontrollierten Änderung der inneren D-Säule hebt das doppelte Verhältnis der Übertragungsfunktionen unveränderte Sender- und Empfängerphasen auf. Für einen massiven Vermittler ist der Randfehler der planaren Yukawa-Faltung exponentiell im Abstand zur geänderten Dichte beschränkt. Das ist eine bedingte Trennung von Ausbreitung und Apparatur. Reale Sensoren, Kalibrierung und H96 bleiben offen.

**OP5 und H96, transversale Massenmodulation:** Bei endlicher Vermittlerreichweite misst die doppelte Laufzeitdifferenz eine transversal gefaltete Massensäule. Reine Verschiebung längs des Strahls lässt die volle Projektion unverändert. Querumverteilung kann bei derselben Gesamtmasse einen Kontrast liefern. Ein Vergleich von Scheibe und flächengleichem Ring demonstriert dies. Reale Modulation, Koeffizienten und H96 bleiben offen.

**OP5 und H96, Tomographie:** Ideale Laufzeitprojektionen aus allen Richtungen rekonstruieren den gefalteten D-Antwortkörper. Bei unbekannter Vermittlermasse kann eine andere positive Dichte derselben Gesamtmasse exakt dieselben Projektionen liefern. Ein bekannter Vakuumbereich mit nichtverschwindender Antwort oder ein unabhängig bekanntes Kalibrierungsprofil kann die Mehrdeutigkeit aufheben. Ein realer Abgleich und H96 bleiben offen.

**OP5 und H96, gravitative Reichweitenkalibrierung:** Der partielle J–Gravitations-Quotient nach Abzug eines geeigneten Tracers ist im Ein-Massen-Yukawa-Modell linear in q². Zwei räumliche Skalen bestimmen Kopplung und Reichweite, sofern korrelierte Materiereste entfernt sind und eine J-Fluktuation übrig bleibt. Ein dritter Modus prüft die Skalenform. Ein absoluter J-Mittelwert wäre zusätzlich für die mittlere Massendichte nötig. Reale Karten und H96 bleiben offen.

**OP5 und H96, Mehrpolrekonstruktion:** Aus dividierten Differenzen der gravitationskalibrierten J-Antwort lassen sich im endlichen Yukawa-Modell auch Pole mit gemischten Vorzeichen bestimmen. Der Matrixrang zählt die sichtbaren Polmassen bei genügend exakten Stützstellen. Eine zweite Matrix liefert ihre Massenquadrate. Messfehler, Kontaktterme, Nullstellen der Antwort und H96 bleiben offen.

**OP5 und H96, Kontakttermrekonstruktion:** Unbekannte Kontaktterme bis zu einem vorgegebenen Grad lassen sich durch dividierte Differenzen entfernen. Dabei bleiben Pole und Vorzeichen erhalten. Zwei Pole und ein linearer Kontaktterm werden im Test aus sechs Stützstellen rekonstruiert und an einer siebten geprüft. Ohne Schranke für den lokalen Anteil und ohne kontrollierte Messfehler bleibt die Polzahl aus endlichen Daten mehrdeutig. H96 bleibt offen.

**OP5 und H96, Polauflösung:** Bei endlicher Genauigkeit sind zwei nahe gleichsignierte Pole nur quadratisch vom entsprechenden Einzelpol verschieden. Genau gegenläufige Gewichte hinterlassen einen linearen Rest. Ein sehr schwerer Pol kann über einen begrenzten q²-Bereich einem lokalen Kontaktpolynom ähneln, mit expliziter Restschranke. Exakter Rang und reale Auflösung sind dadurch getrennt. H96 bleibt offen.

**OP5 und H96, optimaler Kontaktterm:** Für einen festgelegten schweren Yukawa-Pol ist der beste Kontaktterm endlichen Grades jetzt exakt bestimmbar. Der Fehler alterniert an d+2 gezielt platzierten Stützstellen. Im bisherigen Zahlenbeispiel sinkt der maximal unvermeidbare Rest gegenüber dem Taylor-Vergleich von rund 9,09 × 10⁻⁶ auf 2,58 × 10⁻⁷. Reale Fehler, weitere veränderliche Pole und H96 bleiben offen.

**OP5 und H96, Zweipolvergleich:** Zwei gleichsignierte Pole können durch einen frei angepassten Einzelpol plus Kontaktterm mehrere Taylor-Koeffizienten exakt teilen. Der verbleibende Unterschied ist durch eine gewichtete Streuung der inversen Polabstände bestimmt. Für zwei gleichsignierte Pole existiert bei jedem Kontaktgrad genau ein gleichmäßig bester Einzelpol. Sein Massenquadrat liegt zwischen den beiden ursprünglichen Massenquadraten und folgt aus einer quadratischen Gleichung. Im synthetischen Beispiel mit linearem Kontaktterm liegt der Minimax-Abstand bei rund $2{,}8588363\times10^{-5}$. Bei gegenläufigen Gewichten kann der beste Pol außerhalb des ursprünglichen Massenbereichs liegen. Zwei Schwellen bestimmen die Bereiche, in denen das Fehlerinfimum erst bei verschwindendem oder unbegrenzt wachsendem Massenquadrat erreicht wird. Für $r$ gleichsignierte Pole gibt es genau eine beste Antwort mit $r-1$ Polen, je einem in jeder Lücke. $d+2r$ exakte Stützstellen sind nötig und ausreichend, um die reduzierte Klasse auszuschließen. Die Fixpunktiteration konvergiert aus der gesamten Box der Pollücken. Untere und obere Iterierte liefern überprüfbare Schranken für Polpositionen und Minimax-Fehler. Bei variierender positiver Messunsicherheit bleibt der gewichtete Minimax-Abgleich eindeutig. Ein Satz von $d+2r$ gewichteten Alternationspunkten erreicht die Trennschwelle des ganzen Intervalls. Für beliebige $d+2r$ vorgegebene Stützstellen liefert der größte Eigenwert einer $r\times r$-Matrix den exakten diskreten Fehler. Für größere Raster ist der diskrete Fehler das Maximum dieser Werte über die Teilmengen mit $d+2r$ Punkten. Ein linearer Machbarkeitstest bei festem Fehlerniveau erlaubt die Rechnung ohne Aufzählung aller Teilmengen. Eine Matrix aus Messmitten und Fehlerbalken kann die reduzierte Klasse auch ohne bekannte Zielantwort ausschließen. Die Schwelle ist scharf, wenn der Kern am kritischen Wert einen zulässigen Ersatznenner liefert. Gemeinsam variierende Kalibrierprofile bleiben im Ausschlusstest gekoppelt. Beiträge bis zum Grad des Kontaktpolynoms fallen exakt aus der Prüfmatrix heraus. Für den statischen J–Gravitations-Quotienten sind Gain-, Transfer-, Tracer- und Skalenprofile hergeleitet. Ein Profilrechner schließt den nichtlinearen Rest gleichmäßig ein. Gemessene Kreuzspektren und Kalibriergrenzen fehlen. H96 bleibt offen.

**OP5 und H96, synthetische Kreuzspektren:** Die partielle J–Gravitations-Antwort wurde aus sechs Rohspektren für sieben synthetische Skalen rekonstruiert. Der Zwei-Pol-Ausschluss bei linearem Kontaktterm hat für drei gemeinsam skalierte Fehlerprofile eine überprüfte untere Kalibriergrenze. Die Dichteabbildung benötigt weiterhin reale J-, Gravitations- und Tracerdaten, unabhängig kalibrierte Fehlergrenzen und einen absoluten J-Mittelwert. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Kreuzspektren_und_Kalibriergrenzen.md)

**OP5, Endpunktdrift:** Eine symmetrische A–B–B–A-Messfolge entfernt lineare Drift. Mit dem Profil gekoppelte Endpunktänderungen bleiben algebraisch untrennbar von der Ausbreitungsphase, solange eine unabhängige Kontrolle fehlt. Eine physische Messung und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Endpunktdrift.md)

**OP5, Kontrollkontrast:** Planare Profile gleicher Säulenmasse liefern bei unveränderten Endpunktfeldern denselben Streckenbeitrag. Eine kompakte transversale Modulation mit Nullkontrolle trennt beides bei festgelegter Vermittlermasse im Modell. Die physische Kontrolle der D-Dichte, die Apparatursensitivität und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Kontrollkontrast.md)

**OP5, Quertransport:** Das Profil des Kontrollkontrasts kann durch einen kompakten, lokal massenerhaltenden Querstrom aufgebaut werden. Impulsbilanz erfordert zusätzliche Gesamtspannung. Freie Ausbreitung und geladene Endpunkte haben weiterhin verschiedene Quellenkontraktionen. Materialgesetz, dynamische Endpunktantwort und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Quertransport.md)

**OP5, Ansteuerung:** Eine skalare Kraft reicht im homogenen barotropen Vergleich nicht für den kompakten rein transversalen Zielstrom. Ein Längsstrom ermöglicht eine formale skalare Steuerung mit zusätzlichem Fernfeld. Native D-Dynamik und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Antrieb_Quertransport.md)

**OP5, Spannungsbilanz:** Die integrierte Anisotropie des vollständigen Modelltensors ist beim Umschalten durch das Dichtemoment festgelegt. Für einen kompakten Kontrolltransport bleibt ein physischer Spannungsträger mit der nötigen integrierten Antwort offen. H96 bleibt offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Spannungsbilanz.md)

**OP5, gebundene Paarmodulation:** Steuerbare Zugspannung trägt im Paarvergleich das integrierte Spannungsmoment. Gleichsinnige Paarverkürzung hat ein unvermeidbares Yukawa-Außenfeld der Ruhemassenänderung. Räumliche Kompensation, nativer Antrieb und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Gebundene_Paare_Spannung.md)

**OP5, kontinuierliche Kompensation:** Eine vorgeschriebene glatte Dichteänderung aus Übergangszone und zwei Ringprofilen kann das Paar-Außenfeld kompensieren. Das alte Maß für die integrierte Querspannung bleibt erhalten. Die Realisierung durch Materie und Antrieb sowie H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Paarkompensation.md)

**OP5, dynamische Kompensation:** Eine vollständig vorgeschriebene, erhaltene Quelle kann den linearen retardierten Vermittler auch während der Umschaltung lokal halten. Die notwendige zeitabhängige Dichte- und Stresskorrektur ist hergeleitet. Native Ansteuerung und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Dynamische_Kompensation.md)

**OP5, Energiebilanz und Gravitation:** Die Arbeit der Paarverkürzung braucht eine bilanzierte Energiequelle. Das bisherige Moment erzeugt trotz Kompensation des massiven Vermittlers gewöhnliche gravitative Außenwirkung. Die reale J–A-Differenz und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Antriebsenergie_und_Gravitation.md)

**OP5, Kompensation beider Kanäle:** Ein erhaltener linearer Modellquelltensor liefert kompakte Antworten im massiven und masselosen Kanal bei positivem Achsenkontrast. Dabei entfällt das frühere statische Quellenquadrupolmoment. Ansteuerung, reale J-Differenzmessung und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Zweifache_Aussenfeldkompensation.md)

**OP5, elastische Ansteuerung:** Eine aktiv vorgegebene Eigenverformung liefert einen linearen Materialvergleich für den vollständigen Zielquelltensor. Eine native materielle Umsetzung einschließlich des Antriebs und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Elastischer_Quellenabgleich.md)

**OP5, Verformungsrichtungen:** Lokale feste isotrope oder gemeinsam diagonale Tensorantworten reichen für die geprüfte Quelle nicht. Eine formale gerichtete Ableitungskopplung eines Skalars rekonstruiert die nötigen Komponenten. Ihre physische Herleitung und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Antriebsrichtungen.md)

**OP5, lokale Wirkung:** Die gerichtete Antriebswirkung besitzt im flachen Vergleich eine positive quadratische Energie. Ein linear variierter Krümmungsterm erzeugt die gewünschte Metrikquelle. Die native Wirkung für Antrieb und Richtungsträger, die massive Kopplung und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Lokale_Antriebswirkung.md)

**OP5, doppelte Vermittlerkopplung:** Für festgelegte lineare Kopplungen und externen Richtungsträger ist ein positiver gekoppelter Bereich nachgewiesen. Native Kopplungen, reale J-Auslese und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Stabilitaet_Doppelkopplung.md)

**OP5, Rückwirkung und Lichtkegel:** Eine kompakte erzwungene Lösung ist im Vergleich modellierbar. Die stabile Ableitungskopplung hat im hochfrequenten Hauptteil eine schnellere Charakteristik als die Hintergrundmetrik. Der physische Geltungsbereich und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Rueckwirkung_und_Charakteristiken.md)

**OP5, metrischer Lichtkegel:** Die Hauptkopplung eines bereits luminalen Vermittlers muss für eine gemeinsame obere Geschwindigkeitsgrenze verschwinden. Ein reduzierter Vergleich mit langsameren Vermittlern erfüllt die Grenze. Native Physik und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Metrische_Kegelgrenze.md)

**OP5, luminaler Vergleich:** Ein konformer Einstein-Quellterm und eine getrennte gerichtete massive Quelle erlauben den Achsenkontrast bei unveränderter Einstein-Welle im Modell. Native Kopplung und tatsächliche J-Auslese bleiben ebenso offen wie H96. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Luminaler_Einstein_Kanal.md)

**OP5, sichtbare Auslese:** Ein identisch erhaltener höherer Krümmungsoperator gibt im idealen axialen Vergleich einen bedingten Laufzeitkontrast. Seine Koeffizientendifferenz und die reale Messkette sind weiterhin offen. H96 bleibt offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Sichtbarer_Kruemmungsterm.md)

**OP5, sichtbare Schwellen:** Ein Dirac-Vergleich liefert bedingt einen nichtuniversellen Krümmungsbeitrag samt J–A-Mischterm. Die gemeinsame effektive Metrik ist vorausgesetzt. Physische Kopplung, Schwellen, Empfang und H96 bleiben offen. [Erkundung](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Dirac_Schwellenabgleich.md)

**OP5, Sende- und Empfangsanschlüsse:** Zwei relative Laufzeiten sind im idealen kohärenten A/B-Vergleich aus zwei stabilen und unabhängigen Anschlüssen je Ende bestimmbar. Reine Elektronenanschlüsse liefern im Elektronenschwellenmodell nur eine Laufzeit, auch bei kinetischer Mischung. Der physische Aufbau, profilgebundene Rückwirkung und H96 bleiben offen. [Herleitung und Rechenausgaben](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Sende_Empfangsports.md)

**OP5, gebundene Anschlüsse:** Ein neutraler Proton-Elektron-Vergleich bietet eine reine J-Schwerpunktbewegung und eine elektrisch aktive innere Polarisation. Physische Ansteuerbarkeit und getrennte Auslese sind zusätzliche Bedingungen. Bei fixiertem Schwerpunkt hat der Dipolanschluss Rang eins. Profilgebundene Halterungsantwort und H96 bleiben offen. [Herleitung und Wolfram-Ausgabe](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Gebundene_Anschluesse.md)

**OP5, fixierte Isotopenanschlüsse:** Verschiedene Rückstoßfaktoren erzeugen formal Rang zwei. H und D bleiben im normierten diagonal-kinetischen Vergleich stark schlecht konditioniert. Ein stabiler unabhängiger materieller Zugang zu zwei Richtungen und H96 bleiben offen. [Herleitung und Wolfram-Ausgabe](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Fixierte_Isotopenanschluesse.md)

**OP5, myonischer Anschluss:** Im idealen Vergleich verbessert myonischer Wasserstoff die Winkeltrennung der normierten Dipolrichtungen. Seine elektrische Niederfrequenzantwort pro Atom ist stark unterdrückt. Reale Kopplung, gemeinsame Ausbreitung, unabhängige Anschlüsse und H96 bleiben offen. [Herleitung und Wolfram-Ausgabe](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Myonischer_Anschluss.md)

**OP5, Molekülanschlüsse:** Die Mehrkern-Ladungsidentität trennt elektronische Polarisation und gewichtete Kernbewegung. Der adiabatische HD-Stretch ist im Modell eine unabhängige J-Richtung. Eine elektrische Dipolansteuerung erreicht diese Richtung in derselben Näherung nicht. Die Transduktion und H96 bleiben offen. [Herleitung und Wolfram-Ausgabe](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_Molekuelanschluesse.md)

**OP5, Raman-Anschluss:** Beim freien HD-Rotor verschwindet die lineare Raman/J-Kreuzantwort im Dipolmodell durch Rotationsparität. Eine vorzeichenfeste Orientierung kann eine Kopplung ermöglichen. Ihre Realisierung, die phasenkohärente Kalibrierung und H96 bleiben offen. [Herleitung und Rechenausgaben](../notes/research/op5_bifocal_response_2026_11_18/OP5_J_HD_Ramananschluss.md)
