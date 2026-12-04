# Forschungsstand

### Companion-Runde v5-r18 (04.12.2026): Register v5.10.0, Version v5.10.0 in Vorbereitung
Runde v5-r18 ist das datierte Vorhersage-Register der nächsten Version v5.10.0 (Stand 04.12.2026), Nachfolger von v5-r05 (v5.9.0). Keine Rechnung.
- **Alle 27 Vorhersagezeilen von v5.9.0 bleiben unverändert**, auch jede Abhängigkeitszeile (Neutrinomassen NO, Σm_ν = 59,30 ± 0,24 meV, Mischungswinkel aller Lesarten, Ω_m, m_W = 80,3615 GeV, m_τ).
- Schärfer beschrieben sind nur Eingaben und eine Zeile, jeweils mit Begründung (Modellfortschritt aus v5-r06 bis v5-r17): Die normale Massenordnung folgt aus K = ⅔, der Größe von φ, den Bäumen mit Versatz und N̂ reell (H357), nicht aus dem Zweig allein; die Seed-Liste (7 Zahlen, 2 Bits, 9 Setzungen) ist als Buchführung genannt; Zählregel, K = ⅔ (aus S1 und einem Vorzeichen, H386), N̂ reell (zwei Rollen, H413/H414), Lage (N) (vierte Richtung als Etikett, H418), Vorzeichen von δ_CP (eigenes Bit, H419) und Ladungsachse e₈ (CT-003 ein Bit, H409–H411).
- Neu festgehalten, nicht registriert: rückwärts bestimmte Werte (H347, H358), Seed-Landschaft (H417), Graviton (H412).
- Mit v5.10.0 vorbereitet (nicht veröffentlicht, keine DOI reserviert): Preprint 0.9.0, „One Object, Three Frames“ 1.6.0, QAM-Paper 1.3.0 (nur Werkzeugseite).
  [Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r18_vorhersage_register_v5_10_0/README.md), [Release-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/release/v5.10.0/README.md)

### OP1/OP4: Liest der Re-Sektor den Im-Baum? (04.12.2026, Test H433/k663)

Urteil widerlegt (Vorab-Notiz vor der Rechnung). Frage: Legt eine Kopplung des Re-Sektors an den Im-Baum Lage, Klasse und damit B2 fest? Nein. Die Konstruktionen aus dem Bestand treffen Z01 = −31,1338° nicht: C2 (Relativphase dc_Re − dc_Im) liegt bei −32,27° mit doppelter x-Steigung, C3 (Basiswechsel U_e† U_ν) hebt U_e in der Lage heraus und ändert nur eine globale Phase, die Mischung sieht den geladenen Sektor in dieser Lage nicht (T1). Nur die neue Lesart C1 (Re-Zustand unmittelbar beim Im-Winkel θ = π/6 − x) trifft Z01 exakt, aber nur bei (g, j = 0); beides ist als natürliche Beschriftung eingesetzt, nicht hergeleitet, und j ist eine additive Konstante, die nichts festlegt (T2). Mit j = 0 passt nur s_b = +1 (sin δ_CP = −0,980), mit j = 2 nur s_b = −1 (+0,982) (T3). Der B2-Partner ist nicht ausgeschlossen, nur mitgedreht: Die gespiegelte Re-Eingabe gibt die Lage −148,87° mit s_b = −1 und sin δ_CP = +0,980; der Vollspiegel beider Sektoren gibt die Basis zurück (T4). Hergeleitet: Die relative Basis verschiebt die Lage nicht; der Faktor ½ und der Im-Winkel in Z01 haben keinen Grund in der Relativbildung. Gesetzt bleibt: Lesart C1 und die Klasse j im Re-Sektor. Nachträglich: B2 ist genau die relative Orientierung des Re-Sektors gegen den Im-Sektor (nur die Spiegelung eines Sektors erzeugt den Partner; der gemeinsame Spiegel ist die Symmetrie (c, δ) ↦ (−c, −δ) aus H426). Bilanz H426–H433: B2 ist über acht Tests eingegrenzt (kein eigenes Vorzeichen von c, nicht der Kettenbaum, nicht die Massen, Z3-Klasse hergeleitet, N̂ hat Drehsinn s_b, weder Re-Fluss noch relative Basis); das Ziel ist eine Wahl zwischen zwei gleichwertigen Spiegelbildern, eine Herleitung bräuchte einen Term, der beide Sektoren chiral koppelt. Messbar über das Vorzeichen von sin δ_CP. Nicht blind gegenüber den Daten. Python und Wolfram stimmen in Lagen, Ableitungen, Klassen und V_rel überein; Massenfit, Winkel und s_b nur in Python; C3 und C5 nicht eindeutig gebaut, keine Variante trifft. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). [Ergebnis H433](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/re_liest_im_baum_h433/Ergebnis_H433.md)

### OP1/OP4: Legt ein Re-Sektor-Wörterbuch den Zweig B2 fest? (04.12.2026, Test H432/k662)

Urteil widerlegt (Vorab-Notiz vor der Rechnung). Frage: Legt ein Re-Sektor-Wörterbuch nach dem Muster von H430 Klasse und Drehsinn s_b und damit B2 fest? Nein. Der Re-Zustand liegt exakt auf der Bahn τ^k V₀; der Fluss von G gibt die Kettenphase dc = +θ/2 = +δ_ν (Faktor 1, Vorzeichen +) und die Reihenfolge g (g⁻¹ hat Bahnrest 1,5), die Lage Z01 verlangt aber den Faktor ½ und entspricht erst bei θ = π/6 − x, dem Winkel des Im-Baums, nicht des Re-Baums (T1). Die Klasse j legt der Fluss nicht fest, er vertauscht mit g und ψ; das Vorzeichen s der Prüfgleichung ist aus dem Re-Zustand nicht zu gewinnen, S8 wird stillschweigend aus dem Im-Sektor übernommen (T2). Bei κ = 1 passt j = 0 nur mit s_b = +1 (sin δ_CP = −0,980), j = 2 nur mit s_b = −1 (+0,982); bei freiem j passen beide (T3). Exakte Registerwinkel gibt es nur in vier Kombinationen aus Reihenfolge, Phasenvorzeichen, j und s_b: Reihenfolge, Phasenvorzeichen und Klasse sind eine gemeinsame Wahl, B2 sitzt in ihr (T4). Hergeleitet: Re-Zustand ist Bahnzustand, Fluss gibt Faktor 1 und Reihenfolge g, lässt j frei. Gesetzt bleibt B2. Nachträglich: Z01 liest den Im-Winkel; eine Kopplung Re-Sektor ↔ Im-Baum wäre eine neue Setzung, ungeprüft. Nicht blind gegenüber den Daten. Python und Wolfram stimmen in Lagen, Phasen und Spektrum überein; Massenfit, Winkel und Prüfgleichung nicht in Wolfram gegengerechnet. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). [Ergebnis H432](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/re_sektor_woerterbuch_h432/Ergebnis_H432.md)

### OP1/OP4: Legt das Bahn-Wörterbuch den Zweig B2 fest? (04.12.2026, Test H431/k661)

Urteil widerlegt (Vorab-Notiz vor der Rechnung). Frage: Baut das Bahn-Wörterbuch (g, ψ, τ, D) die Matrix N̂ aus dem Feld und legt damit s_b und den Zweig B2 fest? Nein. Aus g, ψ, τ, D und i entstehen nur Zirkulanten, span{1, T, T²}; N̂ hat davon den relativen Abstand 0,826 (am Baum b = 0: 0,816) (T1). N̂ ist ein Zirkulant plus eine Drehung um φ(δ_ν) ≈ 11,94° mit b ∝ √x und Verzweigungspunkt am Baum; der Drehsinn dieser Drehung ist s_b selbst, eine Bauvorschrift dafür steht nicht im Bestand, Konjugation wirkt nicht, weil N̂ reell ist. Das Strom-Vorzeichen s dreht a um 180°, nie auf 180° − a; die Spiegelfamilie entsteht nur über die Ortsreihenfolge im Re-Sektor (T2). Basis (s_b = +1, Z01) gibt sin δ_CP = −0,97989, B2 (−1, 180° − a) gibt +0,97989, gleiche Winkel (T3). B2 ist die gemeinsame Umkehr von s_b, Ortsreihenfolge im Re-Sektor und Klasse; keine Einzelwahl dreht B2, nur K auf dem Ladungssektor, was S8 verletzt (T4). Hergeleitet: Bahn-Wörterbuch erzeugt nur Zirkulanten; N̂ = Zirkulant + Drehung, deren Drehsinn s_b ist. Offen: Für den Re-Sektor fehlt das Gegenstück zu H430 (Phase der Neutrino-Kopien gegen δ_ν, Halbwinkel, Vorzeichen, Ortsreihenfolge). Gesetzt bleibt B2. Python und Wolfram stimmen überein (zwei FindRoot-Vorläufe gescheitert, vermerkt). Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). [Ergebnis H431](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/b2_bahn_woerterbuch_h431/Ergebnis_H431.md)

### OP1/OP4: Legt das Wörterbuch die Z₃-Klasse von δ_e fest? (04.12.2026, Test H430/k660)

Urteil trägt (Vorab-Notiz vor der Rechnung). Frage: Legt das Wörterbuch des Bestands die in H429 rückwärts bestimmte Z₃-Klasse von δ_e fest? Ja, genau auf die Klasse, die die Winkel verlangen (j = k + 1). In allen 1344 (N)-Fällen stimmt das Spektrum des Operators aus g für sechs Phasen mit den Kopienmassen überein; „Elektron auf der g-festen Richtung“ (H174, H300) lässt davon nur ±(δ_R + 120°) zu, das Vorzeichen aus S8 (Ablesung der Kopie 0 bei −15°, H325/H427) wählt d = 225°. Der Operator aus τ hat dann δ* = 105°, und d − δ* = +120° exakt: Das ist der Faktor ψ in τ = ψ∘g (H300) (T1). Im Matrixmodell führt die Phase 225° im Massenfit zu δ_e = 227,36° (s = −1), der Datenklasse, mit j = k + 1 an allen drei Plätzen (T2). Alle Alternativen mit anderer Klasse widersprechen dem Bestand: T ↔ g⁻¹ (Ortsreihenfolge gegen H263/H300), T ↔ τ und τ⁻¹ (Elektron nicht auf der g-festen Richtung, H174), ψ̄ statt ψ (Bahn U_k = τ^k U₀ schlägt fehl, Abstand 1,67), eine andere g-Mode (Abweichung ≈ 0,48) (T3). Im Spiegel (c, δ) ↦ (−c, −δ), k ↦ −k gilt δ_e = 132,64° (s = +1), j = k − 1, dieselbe Klasse; B2 ändert daran nichts (T4). Hergeleitet: Z₃-Klasse von δ_e und Versatz j = k + 1 = ψ. Nicht blind: Der Mechanismus (ψ als Quelle des 2π/3) stand in der Vorab-Analyse, Vorzeichen und Datenklasse entschied die Rechnung. Grenze: Das S8-Vorzeichen kommt aus der Ablesung nach H325, nicht aus dem Spektrum. Offen: Ob die Bahn zusammen mit K auch R∘K für B2 ausschließt. Python und Wolfram stimmen im kanonischen Fall exakt überein (zwei Wolfram-Zeilen von Hand zusammengefasst). Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), der Vermerk aus H429 entfällt. [Ergebnis H430](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/versatz_woerterbuch_h430/Ergebnis_H430.md)

### OP1/OP4: Masse wählt die Startgeneration (04.12.2026, Test H422/k652)

Urteil trägt teilweise (Vorab-Notiz vor der Rechnung). Frage: Zeichnet die Masse eine Generation aus und wählt damit das 45°-Dreierprodukt aus H421? Der Operator C ist ein Polynom in τ und vertauscht exakt mit ihm (1344 Fälle); seine Eigenzustände sind Fourier-Moden mit Gewicht ⅓ je Ort, C wählt also keinen Ort. Die Massenordnung der Kopien legt dagegen die Startgeneration fest: Im Fenster (0°, 60°) ist U₀ die schwerste. Das massengeordnete Wort (U₀U₁)U₂ (gleich dem Konjugat von U₂(U₁U₀)) trägt den Kernwinkel 45° genau bei δ = 15°. Es bleibt ein Bit: Die andere Klammerung trifft 45° erst bei δ = 45°, und der Bestand legt die Klammerung nicht fest. Eigenmoden-Produkte hängen von freien Eigenvektor-Phasen ab und sind keine Bestandsgröße. Python und Wolfram stimmen überein; T2 auf Papier vorhergesagt, T3 blind. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in S3 vermerkt. [Ergebnis H422](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/masse_waehlt_generation_h422/Ergebnis_H422.md)

### OP1/OP4: Woher kommt der Versatz j = k + 1 zwischen Brannen-Index und Kopie? (04.12.2026, Test H429/k659)

Urteil trägt teilweise (Vorab-Notiz vor der Rechnung). Frage: Woher kommt der in H428 nachträglich gefundene Versatz j = k + 1? Er ist die Z₃-Klasse der Brannen-Phase δ_e (mod 120°) im Matrixmodell. Der Massenfit hat bei ρ = 0,9993 sechs exakte Lösungen für δ_e (12,74°, 132,64°, 252,66° und gespiegelt 347,26°, 227,36°, 107,34°); der Summand 2π/3 im Startwert `START_D` wählte unter drei Lösungen gleicher Massen aus (T1). Es gilt C(ρ, δ + 2π/3) = D·C(ρ, δ)·D⁻¹ exakt, aber D·P·D⁻¹ ≠ P (Abweichung 0,0646): Ohne die Störung P wären die drei Klassen gleichwertig, mit ihr nicht (T2). Nur δ_e = 227,36° (s = −1) bzw. 132,64° (s = +1) trifft die Registerwerte (sin²θ₁₂ 0,30405, sin²θ₁₃ 0,02180, sin²θ₂₃ 0,49449, |U_e1|² 0,68078); die Nachbarklasse gibt sin²θ₁₂ ≈ 0,344, die übrigen weichen um mindestens 0,46 ab. Mit δ_e = −d − 2π/3 gilt exakt (j, k) = (0, 2), (1, 0), (2, 1), also j = k + 1 (T3); der Versatz entsteht weder beim Halbwinkel noch zwischen H247 und H422, sondern in der Z₃-Klasse von δ_e relativ zur Lage der Störung (a₀ aus H263). Im Spiegelzustand (c < 0) wird er j = k − 1, der Zweig B2 hat denselben Versatz wie die Basis (T4). Nebenbefund: Die Schreibweise +2πk/3 in H247 entspricht der umgekehrten Nummerierung k ↦ −k, kein Fehler. Hergeleitet: Der Versatz ist die Z₃-Klasse von δ_e. Rückwärts bestimmt: die Klasse δ_e ≡ 132,64° bzw. 227,36°, bisher unbenannt im Startwert. Gesetzt bleibt die Lage a₀ der Störung (H263). Offen: Ob das Wörterbuch Kopie k ↔ Kante gegenüber Ort k (H263/H264) mit den Massenrängen die Klasse festlegt (dann hergeleitet) oder nicht (dann eigenes Bit, Seed-Liste steigt). Python und Wolfram stimmen für alle zwölf Lösungen überein. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), mit Vermerk verdeckte Wahl bei S3. [Ergebnis H429](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/versatz_brannen_h429/Ergebnis_H429.md)

### OP1/OP4: Legt die Massen-Zuordnung der Kopien den Zweig B2 fest? (04.12.2026, Test H428/k658)

Urteil widerlegt (nach Vorab-Regel; Vorab-Notiz vor der Rechnung). Frage: Legt die Zuordnung der Massenränge der Kopien (H422) zu den Plätzen den Zweig B2 fest (s_b → −s_b mit a → 180° − a; id gegen (0 2))? Nein. B2 ist exakt die Ort-Spiegelung R(0 ↔ 2) zusammen mit der komplexen Konjugation K (T1, Python und Wolfram): R·N̂(b)·R = N̂(−b), R·C(ρ, δ)·R = C(ρ, −δ), R·E₁·R = E₁, R·E₂·R = −E₂; daraus (s_b −1, a → 180° − a) ≡ (s_b −1, π = (0 2), K aus) ≡ (s_b +1, id, K an) mit gleichen Eigenwerten und gleichem |V|² (4·10⁻¹⁶), V_B2 = Rephasierung von conj(V), J → −J. Im Kettenzustand (c > 0, δ = +15°, S8) stimmen die Massenränge der Plätze und der Kopien überein (e ↔ Kopie 2, μ ↔ Kopie 1, τ ↔ Kopie 0); die Eigenwerte der Plätze sind im Basiszweig und im B2-Zweig identisch, es unterscheidet sich nur das Ortsprofil der Eigenvektoren (Spiegelbild, nahe der Gleichverteilung 0,29–0,36). Eine Zuordnung nach dem größten Gewicht ist keine Lesart des Bestands, zirkulär und trennt nur 1,0461 gegen 1,0444. Unter dem Spiegel (c, δ) ↦ (−c, −δ), k ↦ −k bleiben Eigenwerte und Ortsprofil gleich; sin δ_CP bleibt −0,980 wie in H427. Keine Abgleich-Wahl dreht allein B2 um (T4). Das verschärft H272 A1: Keine Größe, die nur Massen sieht, kann B2 festlegen. Festlegen könnte B2 nur eine unter R∘K ungerade Größe, etwa das Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ (H263/H264) zusammen mit der Zeitorientierung der Kette (H425–H427); ob die Kette eine Orientierung der Orte vorgibt, ist ungeprüft. Nachträglich gefunden: Die Brannen-Indizes der Plätze passen mit j = k + 1 (mod 3) zu den Kopien (Z₃-Konvention, kein Bit, noch nicht erklärt). Gesetzt bleibt B2. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in B2 vermerkt. [Ergebnis H428](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zweig_b2_masse_h428/Ergebnis_H428.md)

### OP1/OP4: Ist das Vorzeichen des Im-Baums dasselbe Bit wie das von δ_CP? (04.12.2026, Test H427/k657)

Urteil widerlegt (nach Vorab-Regel; Vorab-Notiz vor der Rechnung). Frage: Ist das Vorzeichen des Im-Baums (S3, Kette mit Lesart „Ankunft“) dasselbe Bit wie das Vorzeichen von δ_CP (B2)? Nein, es sind zwei getrennte Bits. Der Kettenbaum (c > 0, δ_R = +15°) hat bezüglich der Zeit-Einheit sign(c)·I die Phase −15° in beiden Welten (1344/1344 (N), Kontrolle (G)); „δ_I“ aus H426 und aus H325 haben entgegengesetzte Vorzeichenkonventionen und beschreiben denselben Zustand. Der Fluss exp(θG) aus dem reellen Feld ist exakt U_k mit δ_R = θ/2 und erreicht den Kettenbaum bei Uhrzeit t = +30°; die Lesart „Ankunft“ (H425/H426) ist damit die Lesart (a) aus H325. Mit S8 liegt δ_e fest, und in den verträglichen Paarungen gibt der Kettenbaum sin δ_CP = −0,97989 (258,49°). Gemeinsam klappen nur c → −c und k → −k um (der Spiegel aus H426). Der Nachtrag (k657c/k657d) spielt den Zweig B2 selbst durch: gleiche Winkel (sin²θ₁₂ 0,30405, sin²θ₁₃ 0,02180, sin²θ₂₃ 0,49449), δ_e = −15° und Kettenbaum unverändert, aber sin δ_CP −0,9799 → +0,9799 (258,49° → 101,51°), in allen 32 Zeilen. B2 ist nicht der Spiegel (c, δ) ↦ (−c, −δ). Damit findet T4 eine Bestandswahl, die allein sin δ_CP umdreht; ohne den Nachtrag hätte die Hauptrechnung „trägt“ nahegelegt. Präzisierung zu H325 (dort steht es append-only unverändert): „Das Vorzeichen von δ_CP hängt nur an δ_e = δ_I“ gilt nur bei festem Zweig (s_b, a); über den Zweig hinweg hängt es zusätzlich an B2. Gesetzt bleiben B2, S3 mit Lesart „Ankunft“, S4, S8. Offen: B2 sitzt im Zweig der θ₁₂-Störung (Lage a = −30° − x/2 aus H261); nur eine Bindung von a an das Feld oder die Zeitrichtung könnte B2 senken. Python und Wolfram stimmen überein; nicht blind gegenüber Daten und H125, der B2-Nachtrag ist nachträglich. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in B2 und S3 vermerkt. [Ergebnis H427](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/baum_gegen_dcp_h427/Ergebnis_H427.md)

### OP1/OP4: Legt der Bestand c > 0 fest? (04.12.2026, Test H426/k656)

Urteil trägt teilweise (nach Vorab-Regel; Vorab-Notiz vor der Rechnung). Frage: Legt der Bestand c > 0 fest, damit die Kette H422–H425 das Klammerungs-Bit schließt? Das Ergebnis der Kette hängt nur am Vorzeichen von δ bezüglich der Zeit-Einheit I = sign(c)·R(e₈), nicht an sign(c) allein. In vier Welten (c = ±, δ_R in beiden Fenstern; je 1344 (N)-Fälle) ist U₀ die schwerste Generation; die Treffer cos² = ½ liegen bei δ_R = +15° (c > 0) und δ_R = −15° (c < 0), also bei δ_I = sign(c)·δ_R = +15° in beiden. Bei sign(δ_I) < 0 gibt es in keiner Welt einen Baum. (c, δ) ↦ (−c, −δ) mit k ↦ −k ist exakt eine Symmetrie der Kette (161 280 Vergleiche, Abweichung cos² 10⁻¹⁵), die Konjugation aus H419. Mit der Lesart „Ankunft“ trifft die Kette nur δ_I = +π/12, nie −π/12. Das Vorzeichen des Im-Baums bezüglich I ist dasselbe Bit wie das Klammerungs-Bit aus H422/H425. Im Bestand legt keine Stelle sign(δ_I) aus S6 allein fest (H404, H325, H327, H419, B2). c > 0 ist keine eigene Wahl, das Bit bleibt gesetzt. Offen: ob sign(δ_I) mit dem Vorzeichen von δ_CP (B2) zusammenfällt (dann Bits 2 → 1, nur wenn hergeleitet); die Lesart „Ankunft“ begründen. Python und Wolfram stimmen überein (Wolfram nur im kanonischen Fall). Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in S3 und S6 vermerkt. [Ergebnis H426](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vorzeichen_c_h426/Ergebnis_H426.md)

### OP1/OP4: Legt die Zeitordnung aus S6 das Klammerungs-Bit fest? (04.12.2026, Test H425/k655)

Urteil trägt teilweise (nach Vorab-Regel; Vorab-Notiz vor der Rechnung). Frage: Legt die Zeitordnung aus S6 das Klammerungs-Bit aus H422 fest? Teilweise. Unter exp(t·c·G) gilt dθ/dt = −c/2; der Umlaufsinn hängt an sign(c). Für c > 0 ergibt „Start bei der schwersten, dann im Umlaufsinn der Zeit“ das Wort (U₀U₁)U₂ mit Kernwinkel 60° − δ; im Fenster gilt K = ⅔ genau bei δ = π/12. Für c < 0 kehrt sich der Umlaufsinn um: Das Wort (U₀U₂)U₁ (Kernwinkel 120° − δ) trifft im Fenster keinen Baum. Die Wirkungsseite (links oder rechts) spielt keine Rolle. Das Ergebnis hängt an der Lesart der Uhrzeiten: „Ankunft am Bezugswinkel“ gibt dasselbe Wort, „Fluss vom Bezug zum Feld“ kehrt die Reihenfolge um. Im Bestand fehlt eine Regel „Zeitordnung von Produkten“. Der Bestand rechnet mit c > 0 als Konvention; das ist nachträglich lesbar und kein Beweis. Das Bit ist in das Vorzeichen von c (mit der Lesart „Ankunft“) gewandert. Python und Wolfram stimmen überein (1344 Fälle). Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in S3 und S6 vermerkt. [Ergebnis H425](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zeitordnung_s6_h425/Ergebnis_H425.md)

### OP1/OP4: Legt die Hand von G das Klammerungs-Bit fest? (04.12.2026, Test H424/k654)

Urteil widerlegt (nach Vorab-Regel; Vorab-Notiz vor der Rechnung). Frage: Legt die Linkshändigkeit von G das Klammerungs-Bit aus H422 fest? Nein. Die Spiegelung K bildet jede Klasse auf sich ab: K((U₀U₁)U₂) = U′₂(U′₁U′₀), die Klasse „links ≡ π/12“ und die Klasse „rechts ≡ π/4“ gehen in sich über, in allen 1344 Fällen; es gibt kein δ → −δ und kein k → −k. Mit den Gewichten von G gebaute Produkte (B_G, B_KGK) liegen in R₄ und geben im Fenster (0°, 60°) kein K = ⅔ (nächster Treffer bei 64,1°). Der Ableitungsdefekt D_G(x, y) gibt dieselbe Zweiteilung wie die reinen Wörter: Das Bit kehrt als Schachtelungsrichtung zurück. Eine relative Hand (G → KGK) ändert keine Trefferliste. Nachträglich lesbar als Ordnungsrichtung der Schachtelung; ob die Zeitrichtung aus S6 sie festlegt, ist nicht geprüft. Python und Wolfram stimmen überein. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in S3 vermerkt. [Ergebnis H424](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hand_klammer_h424/Ergebnis_H424.md)

### OP1/OP4: Vierte Richtung auf der Leptonachse e₇? (04.12.2026, Test H423/k653)

Urteil trägt teilweise (Vorab-Notiz vor der Rechnung). Frage: Legt der Bestand die vierte Richtung auf e₇? Verlangt man gleiche Ladung für die ganze Bahn der Generationen ([Q_*, τ] = 0), so gilt in Lage (N) genau n₃ = ±e₇ (192 von 1344 Fällen); dann liegen alle Felder und Kantenströme farbig (q ∈ {⅓, ⅔}). In Lage (G) gilt dasselbe für die 192 Geraden ohne e₇. Die Forderung steht nicht als Regel im Bestand und wählt die Lage nicht; S4 folgt nicht. Bei n₃ = ±e₇ trägt der vierte Bereich ein geladenes und ein neutrales Lepton im Takt der Generationen; eine Deutung gegen H409 ist nicht gemacht. Python und Wolfram stimmen überein. Seed-Liste: Zahl gleich; in S4 vermerkt. [Ergebnis H423](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierte_richtung_e7_h423/Ergebnis_H423.md)

**Bilanz H418–H423 (Regel nach zwei „trägt teilweise“ in Folge).** Das Ziel Z2 (K = ⅔) ist selbst gesetzt; die Brücke koppelt den Im-Baum an Z2, erzeugt aber keine der beiden Größen. Die Startgeneration gibt es nur in der Orts-Zerlegung der Bahn, nicht im Operator C. Es gibt zwei Lesarten der Masse (Ort gegen Mode); nur die Ortslesart wählt eine Generation. Das ist eine Weggabel für den Autor. Empfehlung: Strang „vierter Bereich“ anhalten. [Bilanz in Ergebnis H423](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierte_richtung_e7_h423/Ergebnis_H423.md)

### OP1/OP4: Brücke zum Kernwinkel 45° am Baum π/12 (04.12.2026, Test H421/k651)

Urteil trägt teilweise (Vorab-Notiz vor der Rechnung). Frage: Wählt der Bestand das Dreierprodukt, das am Baum π/12 den Kernwinkel 45° trägt? Die Brücke ist exakt: Das Definitionswort (U₀U₁)U₂ ergibt nach dem Wandprodukt mit n₃ am Im-Baum δ = π/12 den Kernwinkel 45° (cos² = ½, K = ⅔), in allen 1344 Fällen und auch in Lage (G); der Kernwinkel von n₃·(U₀U₁)U₂ ist 60° − δ (mod 180°). Sie gilt aber nur für eine Wahl der Startgeneration: Die Bahn-Symmetrie τ der Generationen dreht R₄ um genau 120° (kein fester Anteil), jede symmetriefeste Bildung und jede Bahnsumme verschwindet, und die symmetriefeste Fassung der Bedingung gibt nur die H293-Menge δ = π/12 + nπ/6 wieder. Keine Fundstelle zeichnet U₀ als Generation aus (R5). Die Wahl der Startgeneration ist gleichwertig mit der Wahl des Baums in S3; die Beobachtung (i) aus H420 ist damit geklärt. Python und Wolfram stimmen überein; teilweise nicht blind. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). [Ergebnis H421](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/bruecke_45_h421/Ergebnis_H421.md)

### OP1/OP4: Was im vierten Bereich lebt (04.12.2026, Test H420/k650)

Urteil trägt teilweise (Vorab-Notiz vor der Rechnung). Frage (Marc): Was lebt im vierten Bereich R₄ = span{n₃, n₃e₈}, und legt eine Bedingung dort mehrere Seed-Einträge zusammen fest? R₄ trägt genau die 18 Dreierprodukte der drei Generationsfelder (12 Produkte, 6 Assoziatoren), ganz in R₄, Betrag 1, Phase a − δ mit a in 60°-Schritten; der Assoziator ist e^{i(−60° − δ)}·n₃. G dreht R₄ mit der Frequenz der Generationen. Ladung: q = ⅓, ⅔ für n₃ ∈ {e₁…e₆}, q = 0, 1 für n₃ = ±e₇. Keine Bedingung im Bestand (Kernzustand, Betrag, Summenfeld, reell, 45°) trifft die Bäume; das Gewicht |A|² unterscheidet nur die Lage. Nachträglich: Ein Dreierprodukt hat die Phase 45° genau bei δ ≡ 15° (mod 60°), also am Im-Baum; Kandidat für einen eigenen Test. Seed-Liste: Zahl gleich. [Ergebnis H420](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierter_bereich_h420/Ergebnis_H420.md)

### OP1/OP4: Lage und Vorzeichen von δ, ein Bit? (04.12.2026, Test H419/k649)

Urteil widerlegt (Vorab-Notiz vor der Rechnung; nicht blind). Frage (Marc, Anschluss an H418): Sind die Lage (S4 ⇔ SÂ) und das Vorzeichen der Brannen-Phase δ dasselbe Bit? Das Feldbild sieht nur ihr Produkt (σ·λ = 2ℓ sin 6δ, H378), und L(n₃) wechselt beide zusammen. Im Mischungsmodell ist das Bild von L(n₃) aber eine andere Welt (sin²θ₁₂ 0,344, sin²θ₁₃ 0,010, δ_CP 288°); sie ist die Konjugierte der Welt mit umgelegtem Lage-Bit. Physikalisch gleich ist nur der gemeinsame Wechsel von δ und Lage-Bit, und das ist die komplexe Konjugation (Wechsel von i, durch S6 festgelegt). Zwei getrennte Bits; Seed-Liste: Zahl gleich. [Ergebnis H419](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lage_delta_ein_bit_h419/Ergebnis_H419.md)

### OP1/OP4: Vierte Richtung als Träger des Seeds (04.12.2026, Test H418/k648)

Urteil trägt teilweise (Vorab-Notiz vor der Rechnung; überwiegend nicht blind). Frage (Marcs Idee): Trägt die vierte Komplement-Richtung n₃ = (n₀n₁)n₂ aus H295 keine Teilchen, sondern den Seed? In Lage „keine Gerade“ ist n₃ eine echte Richtung (Assoziator ≠ 0, 1344/1344), in Lage „Gerade“ fällt sie in den Kern (n₃ = ±1, 336/336). Multiplikation mit n₃ auf beiden Hälften schaltet als reiner Bit-Wechsel zwischen den Lagen um (σ: +1 ↔ −1, δ unverändert); der Bestands-Operator L(n₃) des Wandprodukts legt Lage und Vorzeichen von δ zusammen um. Unsere Seite wählt nur „die vierte Richtung existiert“, und das ist S4 (Lage ⇔ SÂ) in neuer Gestalt; keine unabhängige Forderung im Bestand. Die vierte Richtung trägt das Lage-Bit als Etikett, nicht als Grund; die übrigen Achsen aus H417 (Kante, Ebene, Zweig, Kernwinkel, Baumzuordnung) erreicht sie nicht. Seed-Liste: Zahl gleich. [Ergebnis H418](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierte_richtung_seed_h418/Ergebnis_H418.md)

### OP1: Seed als einer von vielen, diskrete Landschaft (04.12.2026, Test H417/k647)

Urteil trägt teilweise (Vorab-Notiz vor der Rechnung). Frage (Marc): Ist unser Seed nur eine von vielen möglichen Startkonfigurationen? Der Bestand lässt acht diskrete Wahlen offen (Kernwinkel 0°/45°, Baumzuordnung, Versatzvorzeichen im Im- und Re-Sektor, Ebene B1, Zweig B2, Lage S4, Kante). Die 256 Kombinationen geben 85 physikalisch verschiedene Welten; 72 davon sind ohne Daten materiefähig (verschiedene positive Massen, N̂ reell). K = ⅓ (Kernwinkel 0°) gibt drei gleiche Massen; π/6 + φ im Re-Sektor macht N̂ komplex (wie H245). Mit vertauschten Bäumen wäre das leichteste geladene Lepton 13–23 MeV schwer, schwerer als m_n − m_p = 1,29 MeV, also ohne Wasserstoff (anthropische Schwelle nach Hogan 2000, äußere Zahl). Die übrigen Wahlen entscheiden nur die Daten; im Fenster bleiben vier Klassen, zwei davon trennt δ_CP (91° gegen 269°). Unser Seed ist also einer von vielen, nicht durch ein inneres Prinzip ausgezeichnet; Bild „Anfangsbedingung plus Auswahl“. Für eine Vorhersage im Sinn von Weinberg fehlt ein Maß über die Landschaft. Seed-Liste: Zahl gleich. Quellen zur Multiversen-Theorie (Landschaft, ewige Inflation, Everett, Tegmark, Weinberg, Hogan, Jaffe–Jenkins–Kimchi, Smolin, Ellis) mit DOIs in `Quellen_Multiversum.md`. [Ergebnis H417](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/seed_landschaft_h417/Ergebnis_H417.md)

### OP1: Selbststabilisierung des Seeds (04.12.2026, Test H416/k644)

Urteil widerlegt. Frage: Will sich das System selbst stabilisieren, und legt ein Stabilitätsprinzip mehrere Seed-Einträge zugleich fest? Teil A (exakt, nicht blind): G hat auf 𝕊 die Eigenwerte ±3i/2 (Kern) und ±i/2 (siebenmal, Richtungen); D_θ + cG ist reell antisymmetrisch, der Fluss erhält jede Norm, die Linearisierung am Seed-Zustand hat nur Multiplikatoren vom Betrag 1. Der Seed ist neutral stabil, aber kein Attraktor; eine Dämpfung ist nicht im Bestand. Teil B (blind): Drei Dämpfungen mit vom Bestand festgelegtem Vorzeichen (F1 Abschluss-Defekt, F2 Energie aus S6, F3 Strom-Defekt aus S10) wählen auf Z2 (45° gegen 0°), S4 (N gegen G), S11-Zweig und B2 (Vorzeichen von δ_CP) in keiner Zelle die Daten. Nur F1 wählt bei S4 (Defekt 24 gegen 0), aber (G), also gegen die Daten (nicht blind, H298). F2 ist flach (3/2 auf dem Kern, 1/2 auf den Richtungen), F3 ist identisch null (Martingal). Grund (nachträglich): Die Alternativen bei Z2, S11-Zweig und B2 sind Bilder unter C bzw. J_B; ein invariantes Funktional trennt sie nicht, ein Symmetriebruch wäre selbst die Setzung. Python (k644) und Wolfram (k644b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Weggabel beim Autor: (a) Strang anhalten, H416 in Runde v5-r16 (empfohlen), (b) Bits als Wahl eines Symmetriebruchs führen und prüfen, ob ein Bruch alle vier festlegt, (c) Abschluss gegen Parität (H298) wieder aufnehmen. Kein OP geschlossen. [Ergebnis H416](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/selbststabilisierung_h416/Ergebnis_H416.md)

### OP1: S10 gegen S2, faire gegen stromerhaltende Kette (04.12.2026, Test H415/k643)

Urteil widerlegt. Frage: Sind S10 (Stromerhaltung beim Spalten) und S2 (Zählregel) verträglich, und folgt eine aus der anderen? Die stromerhaltende Kette schließt nur bei Stärke m = 0 (Summe − 1 = 4m²/(1 − m²)); der Bestand benutzt für M aber β_sym oder m_M = 0,8440405. Bei β_sym ist die Summe 2,729 und der Abstand zur Casimir-Verteilung 0,378 (faire Kette 0,0492). Keine Regel folgt aus der anderen: Die Erhaltungssätze mit dem Schluss wählen faire Gewichte (s = 0), S10 wählt s = 1; der Faktor 2 je Spin kommt aus den zwei Schritten der Feldgleichung. Verträglich wären sie nur unter der Regel „Zählung vor dem Zweig, Messung im Zweig“ (Gewichte aus ⟨z⟩ = 0); sie steht nicht im Bestand und wird nicht übernommen. Python (k643), Wolfram (k643b) und Qiskit (k643c) stimmen überein. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** S2 und S10 bleiben, die Spannung ist gerechnet. Kein OP geschlossen. [Ergebnis H415](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/s10_s2_kette_h415/Ergebnis_H415.md)

### OP1: S11 als CP-Bedingung G = 1 (04.12.2026, Test H414/k642)

Vorab-Notiz `Vorab_H414.md` vor der Rechnung, Urteil widerlegt. Frage: Folgt S11 („N̂ reell“) aus einer antilinearen Symmetrie des Bestands, die auf dem neutralen Träger als z ↦ G z̄ mit G = ±1 wirkt? Unter S6 gibt keine Symmetrie des Bestands G = ±1: Die ungeraden Elemente der Trägergruppe aus k262 wirken als z ↦ A z̄ mit Spiegelungen A (det −1). Die Cayley–Dickson-Involution aus H8 ist nur bezüglich L(e₇) antilinear, unter S6 linear. Eine andere verträgliche Abbildung (R#23) gibt G′ = 1 in der ℤ₃-Basis, sin δ_CP = 0 und ein freies θ₂₃, also andere Messgrößen. Messneutral ist nur eine gemeinsame Phase. Nachträglich: S11 ist gleichwertig mit dem Träger s des neutralen Felds (k262). Python (k642) und Wolfram (k642b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Weggabel beim Autor: (a) Strang S11 anhalten, nächster Eintrag S10 gegen S2 (empfohlen), (b) Träger s aus der Ladung, (c) Runde v5-r15 später. Kein OP geschlossen. [Ergebnis H414](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/s11_cp_g1_h414/Ergebnis_H414.md)

### OP1: S3 und S11 am Rand b = 0 (04.12.2026, Test H413/k641)

Vorab-Notiz `Vorab_H413.md` vor der Rechnung, Urteil widerlegt. Frage: Ist S11 („N̂ reell“) aus S3 (Re-Baum π/6 mit gemeinsamem Versatz) am Rand b = 0 herleitbar? S11 hat zwei Rollen. (i) Zweig: Der gemeinsame Versatz wählt den Re-Zweig nur, wenn beide Sektoren gleich orientiert gelesen werden (18 von 36 Darstellungswahlen, die Diagonale ε_Re = ε_Im); das ist die Regel σ_Re = σ_Im aus H378, also eine Umbenennung. (ii) Form: Die reelle Form ist ein Punkt einer 3- bis 4-dimensionalen Familie komplex-symmetrischer N̂ mit denselben Eigenwerten; auf ihr ändern sich sin²θ₁₃ (0,014 bis 0,151), sin²θ₂₃ und sin δ_CP. Sie entspricht der CP-Bedingung mit G = 1; keine Bestandsbedingung erzwingt sie. Nachträglich gefunden: Der Re-Baum π/6 und der Rand b = 0 teilen den Faktor o = cos(δ + π/3) (V_Re = 2o² − 1, b² = cos δ · o), unabhängig von K = ⅔; das wählt aber nichts. Berichtigung zur Vorab-Notiz: φ_Re* = π/6 ist ein Versatz, nicht der Baum; der Im-Gegenzweig ist π/4 + φ. Python (k641) und Wolfram (k641b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen;** S11 genauer gefasst. Weggabel beim Autor: (a) Runde v5-r14 bauen (empfohlen), (b) S11 als CP-Bedingung G = 1 angreifen, (c) S10 gegen S2. Kein OP geschlossen. [Ergebnis H413](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/s3_s11_rand_h413/Ergebnis_H413.md)

### OP5: Überlichtschnelles Graviton folgt nicht aus dem Bestand (04.12.2026, Test H412/k640)

Vorab-Notiz `Vorab_H412.md` vor der Rechnung, Urteil widerlegt. Frage (Marc): Was folgt, wenn sich das Graviton mit v > c bewegte – Energie bei kaum Masse, negative Masse? (i) Nicht blind, exakt: v > c gilt genau dann, wenn m² = −μ² < 0 (imaginäre Masse); E = μ/√(v² − 1), p = μv/√(v² − 1), für v → ∞ geht E → 0 bei p → μ (Druck ohne Energie, wie H72). Negative Energie hat ein einzelnes Quant nur für Beobachter mit u > c²/v, eine rahmenunabhängige negative Masse entsteht nicht (m < 0 mit m² > 0 ist langsamer als Licht). Moden mit k < μ wachsen exponentiell; ein tachyonisches Spin-2-Feld hat 5 Komponenten mit indefiniter Norm. (ii) Blind, Abbildungen der Frames: Das masselose Graviton (v = 1) ist unter allen sieben geprüften Abbildungen (z ↦ iz, komplexer Boost iπ, reelle Schübe, J_B, Lesart B aus H77 u. a.) fest. Geschwindigkeiten über 1 (1,30 bis 3,31 c) entstehen nur mit einem von Hand gesetzten m² > 0 und der Lesart v ↦ 1/v; wie J_B auf ein Graviton wirkt, legt der Bestand nirgends fest. (iii) Blind, Gas: Eine Schale tachyonischer Gravitonen hat w = v²/3 > ⅓, über Verteilungen w ≥ ⅓ (wie harte Strahlung, nicht dunkle Energie); w = −1 nur aus zwei Schalen mit entgegengesetztem Vorzeichen mit freiem Paar. (iv) Blind, GW170817: v − 1 < 7·10⁻¹⁶ gibt μ ≲ 1,5·10⁻²⁰ eV (100 Hz); alle Bestandsgeschwindigkeiten sind um 14,3 bis 15,5 Größenordnungen ausgeschlossen, erlaubt sind nur Hubble-Skalen-Massen (H₀ = 1,4·10⁻³³ eV). Im Bestand steht keine Gravitongeschwindigkeit oder -masse als Zahl. Marcs Bild „Energie und kaum Masse“ ist als Kinematik richtig, aber ein Merkmal jedes Tachyons, kein Bestandsergebnis. Python (k640) und Wolfram (k640b, exakt für Kinematik, C(ii) und die Schranke) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen;** eine Gravitonmasse μ² < 0 wäre ein neuer Eintrag und wird nicht übernommen. Weggabel beim Autor: (a) Strang ruhen lassen (empfohlen), (b) Gravitonmasse ~H₀ als Erkundung, (c) Graviton als Doppelkopie des Photons. Kein OP geschlossen. [Ergebnis H412](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/graviton_ueberlicht_h412/Ergebnis_H412.md)

### H411: „Geladenes Lepton im Kern“ weder aus Massenwand noch aus Koide (03.12.2026)

Vorab-Notiz `Vorab_H411.md` vor der Rechnung, Urteil widerlegt. Frage: Folgt das Restbit von CT-003 („geladenes Lepton im Kern“) aus der Massenwand von G oder der Koide-Lage? (i) Nicht blind, exakt: Auf E₊ hat der Kernzustand die Ruhe-Rate |G| = 3/2, die sieben übrigen Zustände ½; G = −sign(c)·|G|·I. Der Tausch S der zwei neutralen Linien bildet Q^L_{+e₈} auf Q^L_{−e₈} ab, vertauscht aber nicht mit G (‖[S, G]‖ = √2); das Bit ist gegenüber G physikalisch. (ii) Blind, Massenwand: Der Antikink bindet nur die Kernlinie, der Kink die sieben übrigen Zustände; die Jackiw–Rebbi-Ladungen sind bei „e⁺ im Kern“ ½ und 3/2, bei „ν im Kern“ 0 und 2, das Wandpaar trägt in beiden Wahlen Σq = 4. Im Bestand gibt es keine Bedingung, die Ganzzahligkeit oder Neutralität einer Wand verlangt; K1 wählt nicht. (iii) Blind, Ruhe-Rate als Masse: Unter den Leptonen allein gibt „e⁺ im Kern“ in allen drei Generationen die richtige Ordnung, „ν im Kern“ in keiner; mit den Quarks ist der Kernzustand in keiner Generation und keiner Wahl der schwerste (d bzw. c, t sind schwerer), und das Verhältnis 3 : 1 liegt 10⁹ bis 10¹⁰ unter den gemessenen e/ν-Verhältnissen. |G| ist im Bestand eine Rate (H375), keine Ruhemasse. (iv) Blind, Koide/Sektor: Das H247-Feld ist auf E₊ in keiner Stichprobe ein reiner Ladungszustand; Real- und Imaginärteil bezüglich I liegen im selben q-Eigenraum, die Lesart „neutral = Realteil, geladen = Imaginärteil“ (H99) betrifft Massenwurzeln, keine Ladungszustände. Kein Kandidat wählt aus einem hergeleiteten Ergebnis, CT-003 bleibt „geladenes Lepton im Kern“ (gesetzt, gestützt nur durch die Lesart in H247). **Berichtigung zu H410:** Die Nachbemerkung „passt qualitativ zu geladene schwer, Neutrinos leicht“ gilt nur unter den Leptonen und ist mit den Quarks keine Stütze. Bilanz H409–H411: Die offene Wahl wanderte von „Achse e₈ statt e₇“ über „Vorzeichen der Achse“ zu einem einzelnen physikalischen Bit; das Ziel ist nicht gemessen, sondern eine Zuordnung. Empfehlung: Strang CT-003 anhalten. Python (k639) und Wolfram (k639b, exakt für A, K1, K3(b)) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Weggabel beim Autor: (a) anhalten und Runde v5-r13 bauen (H407–H411, Berichtigungen, CT-003 neu gefasst, Bilanz H409–H411; empfohlen), (b) nächster Seed-Eintrag nach dem Muster H404–H406. Kein OP geschlossen. [Ergebnis H411](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lepton_im_kern_h411/Ergebnis_H411.md)

### H410: Typ L aus S6, Restbit von CT-003 = geladenes Lepton im Kern (03.12.2026)

Vorab-Notiz `Vorab_H410.md` vor der Rechnung, Urteil trägt teilweise. Frage: Legt S6 das Vorzeichenbit der Ladungsachse (Rest von CT-003) fest? (i) Nicht blind, exakt: Alle vier Ladungen Q^{L/R}_{±e₈} vertauschen mit der Zeit-Einheit I = sign(c)·R(e₈); der Ein-Teilchen-Raum E₊ hat 8 komplexe Dimensionen (1 im Kern, 1 in span{e₇, e₁₅}, 6 im farbigen Block), und wegen Re Q = ½ ergeben beide Lesarten (äußeres i, i = I) auf E₊ denselben Operator. (ii) Blind: Auf E₊ trägt nur Q^L_{±e₈} den Inhalt einer Generation (ν, e⁺, 3 × u, 3 × d̄); Q^R setzt beide neutralen Zustände auf dieselbe Ladung, so dass ν oder e⁺ fehlt. Der Typ L ist also unter S6 hergeleitet; das berichtigt H406 und H409, wo er „offen“ bzw. „Konvention“ hieß (das gilt nur auf ℂ⊗𝕊 mit abstraktem i). (iii) Nicht getragen: Bei festem sign(c) tragen Q^L_{+e₈} und Q^L_{−e₈} beide den Inhalt und unterscheiden sich physikalisch: Liegt das geladene Lepton e⁺ im Kern span{1, e₈} (|G| = 3/2) und ν auf den Richtungen e₇, e₁₅ (|G| = ½), oder umgekehrt? Das gemeinsame Umdrehen von sign(c) und Achse ist Konvention; das verbleibende Bit entscheidet im Bestand nur die ungeprüfte Lesart in H247. CT-003 wird neu gefasst als „geladenes Lepton im Kern“ (gleichwertig Q^L_{+e₈} bei c > 0), bleibt gesetzt und ist kein Seed-Eintrag. Nachträglich (nicht gerechnet): Das passt qualitativ zu „geladene Leptonen schwer, Neutrinos leicht“. Grenzen: Der Katalog ist gezielt, nicht vollständig durchsucht; ob „e⁺ im Kern“ aus der Massenwand von G (H375) folgt, ist nicht gerechnet. Python (k638) und Wolfram (k638b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Weggabel beim Autor: (a) anhalten und Runde v5-r13 bauen, mit Bilanz H409/H410 (empfohlen), (b) „geladenes Lepton im Kern“ aus der Massenwand prüfen, (c) nächster Seed-Eintrag. Kein OP geschlossen. [Ergebnis H410](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vorzeichenbit_s6_h410/Ergebnis_H410.md)

### H409: Ladungsachse e₈ (CT-003) aus Ladungserhaltung, Vorzeichenbit bleibt (03.12.2026)

Vorab-Notiz `Vorab_H409.md` vor der Rechnung, Urteil trägt teilweise. Frage: Folgt die Ladungsachse e₈ (CT-003) aus der Zeitentwicklung (S6) und der Erhaltung der Ladung? (i) Nicht blind, exakt: exp((2π/3)G) = −ψ, also folgt [Q, ψ] = 0 aus [Q, G] = 0; die Voraussetzung der Rückwärtssuche aus r13.1 ist eine Folge der Ladungserhaltung unter S6. (ii) Blind, exakt: Der Kommutant von {G, su(3)_c} auf ℂ⊗𝕊 hat Dimension 8 (acht Gewichtsräume der Dimension 1, 1, 1, 1, 3, 3, 3, 3); die Lösungsmenge der hermiteschen Ladungen mit Q̄ = 1 − Q und Spektrum 0 (2), ⅓ (6), ⅔ (6), 1 (2) ist endlich (16 Lösungen, keine Familie). Auf dem neutralen Block ist jede gleich einer der vier Ladungen Q^L_{±e₈}, Q^R_{±e₈}; kopientreue Ladungen (e₇, e₁₅) liegen nicht in der Menge. Zusammen mit H408: Unter Ladungserhaltung ist die Achse e₈ erzwungen, Q|_𝕆 = Q₈ ausgeschlossen, der Guard GUARD-CT003-Q8-AUFGEGEBEN ist erklärt. Auf dem farbigen Block gibt es vier Muster; mit der Zuordnung N3 (3 → ⅔, Teilcheninhalt einer Generation, Eingabe, nicht Teil von CT-003) bleiben genau die vier Ladungen. Nachträglich, blind: dieselben 16 Lösungen ergeben sich schon mit [Q, ψ] = 0. (iii) Nicht getragen: Der Typ L/R ist Konvention (H405, H406). Das Vorzeichen der Achse relativ zur Uhr (ψ auf N = ker Q als diag(1, ω) oder diag(1, ω̄), also ν im ψ-Sektor ω oder ω̄) wird von der Sektortabelle r13.3 benutzt; ob es eine Konvention ist, hängt daran, ob die Konjugation des äußeren i bei fester Uhr (H404: i = sign(c)·R(e₈)) frei ist, und das ist nicht gerechnet. CT-003 wird auf dieses Vorzeichenbit verkleinert, entfällt nicht. Guards GUARD-CT003-ZWEI-GENERATIONEN und GUARD-CT003-EPSILON-C unberührt. Grenze: Das Urteil hängt an der Abgrenzung „Ladungserhaltung ist Grundsatz, kein Eintrag“. Python (k637) und Wolfram (k637b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen**; CT-003 ist kein Seed-Eintrag. Weggabel beim Autor: Vorzeichenbit unter S6 prüfen (empfohlen), Strang anhalten und H407–H409 mit der Berichtigung zu H406 als Runde v5-r13 einbauen, oder nächster Seed-Eintrag. Kein OP geschlossen. [Ergebnis H409](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ladungserhaltung_ct003_h409/Ergebnis_H409.md)

### H408: Ladung kopientreu und uhr-verträglich unvereinbar (Erkundung, 03.12.2026)

Erkundung, nicht blind (der Satz stand analytisch fest, die Rechnung bestätigt ihn). Frage aus r65.3(c): Kann eine Ladung auf 𝕊 zugleich einer Oktonion-Kopie 𝕆_k treu sein (invariant, dort gleich Q₈^(k)) und mit der Uhr G vertauschen? Satz: Nein, für jeden Operator, jede der drei Kopien und beide Hände; dasselbe mit der gespiegelten Uhr KGK. Grund: G² ist diagonal (−9/4 auf span{1, e₈}, −1/4 auf den 14 Richtungen) und trennt die Einheit 1 von Im 𝕆_k, während Q₈^(k) die Einheit 1 mit der Achse u_k mischt (Mischung 1/2). Mit der Uhr verträglich ist nur die Achse e₈ (Q_*, Q^R_{e₈}); Vertauschen mit der Zeit-Einheit I = R(e₈) statt G bleibt mit Kopientreue verträglich. Prüfrechnung (Python und Wolfram): linearer Rest 2/√13 = 0.5547 (Rang 256 gegen 257) in allen Fällen für G und KGK, Kontrolle mit I Rest 0, Achse e₈ vertauscht mit G exakt; K erhält Kern und Richtungen. Kein Widerspruch zum Satz. Lesart: Ladungserhaltung unter dem Fluss von S6 erzwingt die Achse e₈; ob „Ladung ist erhalten“ eine eigene Setzung ist, ist Weggabel beim Autor (CT-003). Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen. Kein OP geschlossen. [Erkundung H408](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ladung_kopie_uhr_h408/Erkundung_H408.md)

### H407: Brücke Ladung–Zeit-Erzeuger, S8 bleibt (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil widerlegt. Frage: Verbindet der Cayley-Dickson-Turm die Ladung (Q(e₇) = ½ + (i/3)·G₈ auf 𝕆) und den Zeit-Erzeuger G auf 𝕊 so, dass das äußere i der Brannen-Phase an das Flavor-i gebunden ist und das ℂ-lineare Wörterbuch (S8) folgt? Turm-Regel (teilweise nicht blind, exakt): Der Verflechter einer Verdopplungsstufe ist ab Dimension 8 eindeutig (±G_u mit G_u = −½L(u) − R(u), auf 𝕆 mit u = e₇, auf 𝕊 mit u = e₈); auf 𝕆 ist G_{e₇} auf jedem Sektor von Q(e₇) ein festes Vielfaches von i. Auf 𝕊 scheitert die sektorweise Bindung (blind): Von den Bestandsladungen vertauschen nur Q^L_{e₈} und Q^R_{e₈} mit G, und auf den Sektoren q = ⅓ und ⅔, die die Generationsfelder U_k und Kantenströme K_a tragen (H295), hat G beide Vorzeichen (je dreimal ±i/2); fest ist das Vorzeichen nur auf q = 0 und 1. Die Turm-Hebung von G_{e₇} nach 𝕊 trägt entweder die Ladung (diagonal: ½ + (i/3)·Hebung = Q^L_{e₇}, vertauscht aber nicht mit G, ‖[Q^L_{e₇}, G]‖ = 1) oder die Uhr, nicht beides. Das i der Brannen-Phase und das Flavor-i sind im Bestand derselbe Operator I = ±2G (H295, H325), das Wörterbuch ist ausdrücklich gesetzt. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen), S8 bleibt. Berichtigung zu H406: richtig ist Q(e₇) = ½ + (i/3)·G₈ (H406 schrieb „−“; die Ausgaben von H406 hatten „+“; Urteil H406 unberührt). Grenzen: σ nur über I = ±2G, keine Projektion auf einzelne Zellen; drei Hebungsregeln; Zufallsachsen Stichproben. Python (k635) und Wolfram (k635b) stimmen überein; Qiskit nicht eingesetzt. Weggabel beim Autor: Strang „Brücke“ anhalten und H407 in v5-r13 (empfohlen), nächster Seed-Eintrag, oder die Spannung e₈ gegen e₇ (r65.3) angehen. [Ergebnis H407](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/bruecke_ladung_zeit_h407/Ergebnis_H407.md)

### H406: Ursprung von L : R = 1 : 2 in Ladung und Erzeuger, S5 entfällt (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt. Frage: Haben die Gewichte L : R = 1 : 2 in der Ladung Q und im Erzeuger G einen gemeinsamen Ursprung, oder bleibt die relative Hand (S5) eine eigene Setzung? Der Betrag hat einen gemeinsamen Ursprung (nicht blind, exakt): Auf span{1, e} gilt L = R, auf e^⊥ gilt L = −R; das Ladungsspektrum 0, ⅓, ⅔, 1 mit den Dimensionen 1, 3, 3, 1 verlangt |α + β| = 3 und |α − β| = 1, also α : β ∈ {1 : 2, 2 : 1}; die Aufspaltung Kern : Richtungen = 3 : 1 von G gibt dieselben Geraden, mit dem Vorzeichen −3 : +1 aus H267 bleibt β = 2α. Beide haben die Form ½·L(e)(1 + 2J_e), exakt für e₇ auf 𝕆 und e₈ auf 𝕊. Nachträglich, stärker als erwartet: Auf 𝕆 ist die Ladung selbst ein Operator vom Typ G; mit G₈ := −½L(e₇) − R(e₇) gilt Q(e₇) = ½ + (i/3)·G₈ (Vorzeichen berichtigt in H407) (Rest 0, Wolfram exakt). Keine Bestandskonstruktion verbindet die Hände (blind): Q entsteht aus der Linksmultiplikation der Furey-Leiter, D_θ hat L-Symbole, es gibt keine Abbildung 𝕆 → 𝕊 mit e₇ → e₈. Aber kein Ergebnis hängt an der relativen Hand (blind): Q(e₈), auf dem die relative Hand aus H405 beruhte, wird außerhalb von H334/H405 nirgends benutzt (Berichtigung v5-r04.26: Q(e₈) ist nicht der Ladungsoperator des Bestands); mit Q(e₇) ändert Spiegeln nur von D_θ nichts. Damit entfällt S5, **die Seed-Liste sinkt von 10 auf 9 strukturelle Setzungen** (7 Zahlen, 2 Bits). Grenzen: Das Urteil hängt an der Abgrenzung „eine relative Hand, die kein Ergebnis benutzt, ist kein Eintrag“ (sonst trägt teilweise, Zahl 10); der Typ L oder R der Ladung auf 𝕊 (r65) bleibt offen, ist aber unbenutzt; Katalog per grep, Aut(𝕊) = G₂ × S₃ angenommen; Qiskit nicht eingesetzt. Weggabel beim Autor: (a) Runde v5-r12 bauen (empfohlen), (b) die Brücke Q = ½ − (i/3)·G über e₇ → e₈ im Turm weiterführen (Angriff auf S8), (c) nächster Seed-Eintrag. [Ergebnis H406](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ursprung_eins_zwei_h406/Ergebnis_H406.md)

### H405: Hand der Feldgleichung, absolute Hand ist Konvention, relative Hand zur Ladung bleibt (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt teilweise. Frage: Ist S5 (Hand von G = Hand von D_θ) eine eigene Wahl neben S6 oder spiegelt die Hand gemeinsam mit der Uhr? Der Erzeuger von D_θ ist eindeutig G (Kommutant der Symbole hat Dimension 1, antisymmetrisch ist nur G; gespiegelt KGK). Die Spiegelung K bildet Hand und Uhr gemeinsam ab (R(e₈) → −L(e₈), G → KGK) und der ganze geprüfte Bestand spiegelt mit: Ladung (Spektrum 0, ⅓, ⅔, 1 mit 1, 3, 3, 1, Farbe vertauscht, Anomalie-Auswahl von ±iL nach ±iR, Koeffizienten unverändert), Wörterbuch und Lage (48 Fälle je Lage), sin δ_CP relativ zur gespiegelten Einheit (−0,9799 bzw. −0,9508), Jc, Brannen-Wurzelmenge. Die absolute Hand ist damit Konvention. Es bleibt eine relative Hand: Die Identität Q(e₈) − ½ = (i/3)·G aus H334 gilt nur, wenn D_θ und Q dieselbe Hand haben ((L, Q) oder (R, Q′_K)); gemischt ist der Rest 1,41 (Wolfram: False). Die Gewichte L : R = 1 : 2 stehen in Q (r35.1(d)) und in G (H345) unabhängig voneinander, keine Regel verlangt dieselbe Hand. Die übrigen drei relativen Hände (Phase-i gegen Algebra-i, δ_CP-Vorzeichen, Anomalie-Auswahl gegen D_θ) sind bestehende Einträge (S8, S4, H266/H268) bzw. hängen kein Ergebnis an. Seed-Liste gleich (7 Zahlen, 2 Bits, 10 Setzungen), S5 neu gefasst: Feldgleichung und Ladung haben dieselbe Hand. Grenzen: Turm-Drehsinn (r59.4/r59.12) nur katalogisiert, N̂ nur über das Spektrum; Qiskit nicht eingesetzt. Weggabel beim Autor: H406, gemeinsamer Ursprung der Gewichte 1 : 2 in Q und G (empfohlen; sonst fiele S5, Zahl 9), oder Runde v5-r12. [Ergebnis H405](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hand_konvention_h405/Ergebnis_H405.md)

### H404: S6 und S7 sind eine Wahl, S7 entfällt (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt. Frage: Ist „positive Frequenz“ (S7) eine eigene Setzung oder folgt sie aus S6 (c ≠ 0, Zeitentwicklung = Fluss von c·G)? Teil A (nicht blind, exakt): G hat auf 𝕊 keinen Nullraum (−G² hat Eigenwerte 9/4 auf dem Kern, 1/4 auf den Richtungen), der Kommutant hat Dimension 100 (gl(1,ℂ) ⊕ gl(7,ℂ)); jedes orthogonale J mit J² = −1 im Kommutanten ist J₀·K mit einer Involution K je Eigenraum, die Energie ist K·|G|, positiv genau für K = 1: die Einheit ist eindeutig, I = sign(c)·R(e₈), G/|G| = −R(e₈). Teil B (blind, Katalog): Von 19 Stellen der Kette S6/S7 bindet jede, die ein Vorzeichen nennt, es an den Zweig bzw. c > 0 (H325, H327); die feste Einheit +R(e₈) in H326–H341 ist die Schreibweise unter c > 0, das Vorzeichen in x₀ = ±it gehört zum Produkt c·s (S6), die Phasenrate c·sign(z) ist keine Frequenzgröße (Anteil positiver Frequenz im reellen Feld exakt ½). Teil C (blind, rechnend): Auf f = S(c·t)·exp(−i·c·s·x₈·A₈)·F₀ ist der Anteil positiver ∂_t-Frequenz genau der Anteil I = +i (alle vier Paare (c, s), exakt in Wolfram und per FFT); ohne S6 legt „positive Frequenz“ nichts fest. Berichtigung zur Vorab-Notiz: J₊ = sign(c)·G/|G| mit −J·G ≥ 0 ist das Negative der Konvention des Bestands (G = −I·H, e^{−iΩt}, I = +R(e₈) bei c > 0); am Urteil ändert das nichts. Die W-Ablesung mit L hat auf den Richtungen negative Frequenz bezüglich der Zeit aus S6, also eine Spannung gegen S6 (H401). Seed-Liste: **S7 entfällt**, S6 neu gefasst (c ≠ 0, Zeitentwicklung = Fluss von c·G, positive Frequenz mit der Spektralbedingung der Quantenmechanik legt i = sign(c)·R(e₈) fest); gesunken auf 7 Zahlen, 2 Bits, 10 Setzungen. Grenze: Das Urteil hängt an der vorab festgelegten Abgrenzung „Spektralbedingung = Axiom, kein Eintrag“; wer sie als Setzung zählt, bekommt „trägt teilweise“ und die Zahl 11. Weggabel beim Autor: Senkung festschreiben (empfohlen) oder Spektralbedingung zählen. Nächster Kandidat nach demselben Muster: S5 gegen S6 (Hand L gegen die Uhr R). [Ergebnis H404](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/s6_s7_eine_wahl_h404/Ergebnis_H404.md)

### H403: W als Spektrum von G ohne Sonden, was der Bestand braucht (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt teilweise. Frage: Braucht der Bestand die Sondengrößen oder genügt W als Spektrum von L(e₈)·G ohne Sonden (Lesart II, H400)? Außerhalb der W-Kette braucht nichts die Sondengrößen, auch W selbst nicht: 17 Dateien geben die Kette nur wieder (Wiki, Paper, Seed-Liste, Übergabe, AGENTS.md), `Pruefbare-Vorhersagen.md` sagt ausdrücklich, dass W nicht im Register steht; die OP5-Stellen vor W führen χ nur als Symbol; die übrigen 3:1 des Bestands sind das 3:1 von G (H267, H275, H278, H288, H325, H341, H363, H375, H376) und berühren W nur über H400. Innerhalb der Kette liefert (II) nur den Quotienten: Spektrum (3, −1, −1, −1)g und Spurfreiheit (nur mit L), Quotient Kern : Richtungen −3 mit L (+3 mit R), Betrag 3 mit beiden. Nicht geliefert werden die Kopplung Kern–Richtungen (Mischblock 0 für L8, R8, G, C, J_B, M_L, M_R), die Schur-Bedingung v²/(z − ε) = 2g (Schur-Term bei jedem z null, kein ε), χ = √2 g, die Gewichte ¼, ¼, ½ (natürlich sind ¼ × 4, (½, ⅙, ⅙, ⅙) und (¾, 1/12 × 3); das Tripel verlangt eine Wahl unter sechs Paarzusammenlegungen) und die 45°-Richtung (ganzer Kern ist Eigenraum); z = 3g bleibt nur als Eigenwert 3g bei freier Skala, ein Verhältnis 3. Nicht „trägt“, weil die Kette Größen verlangt, die (II) nicht liefert; nicht „widerlegt“, weil der Zweikanalquotient ausdrückbar ist und seine Lage als Arbeitspunkt außerhalb der Kette niemand braucht; die L/R-Spannung zu S7 aus H401 bleibt, weil die Kette den Quotienten signiert verlangt. Gesetzt (wenn W in Lesart II bleibt): Lesart A aus H267 (Hand L statt Uhr R), Skala g frei; der Arbeitspunkt fällt als Begriff weg. Nachträglich: W ist ein in sich geschlossener Strang, sein Ziel (3g, −g) ist selbst gesetzt (H379/H380). Bilanz Strang W (H393–H403): kein Test trägt; teilweise H394–H397, H400, H401, H403; widerlegt H393, H398, H399, H402. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen), OP1 und OP5 offen. Grenzen: Katalog ist ein git-grep-Lauf mit Einzelsichtung, gerechnet nur Lage N und das feste Modell Kern ⊕ drei Ebenen. Rechnung k631 Python, Gegenprobe k631b Wolfram (stimmen überein). Weggabel: Strang W anhalten und H393–H403 als Runde v5-r11 (Empfehlung: elf Tests, kein „trägt“, W hängt an keinem Ergebnis außerhalb der Kette), oder W in Lesart (II) als Konvention festhalten (löst die Spannung zur Uhr von G nicht). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/w_ohne_sonden_h403/Ergebnis_H403.md)

### H402: zwei Lesarten von W sind unverträglich (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil widerlegt. Die Lesarten (I) Vier-Moden mit Sonden (H394–H396, Ψ_⊥ = Kern, J_B) und (II) G-Lesart (H400, M = L(e₈)·G auf Kern ⊕ drei Generationsebenen) lassen sich nicht zu einem W zusammenlegen. In (II) ist der ganze Kern span{e₀, e₈} 3/2-Eigenraum von L(e₈)G, auch (e₀ − e₈)/√2 hat Eigenwert 3/2; in (I) liegt (e₀ − e₈)/√2 im −1-Raum. Jeder M-invariante reelle 4-dim Teilraum hat das Spektrum (3/2)^a (−1/2)^(4−a) mit a = dim(V ∩ Kern); der W-Typ (3, −1, −1, −1)/2 braucht genau eine Kernrichtung (a = 1), e₀ und e₈ zugleich geben (3, 3, −1, −1)/2; G-invariante Teilräume haben a ∈ {0, 2}. Der Bestand identifiziert Sonden nicht mit Generations- oder Kopienrichtungen und verneint es ausdrücklich (native-operator-link.tex:181–188, HC_Triadic_Gauge_Factorization.md:14, Coupling_Scale_Candidate.py). Von 45 geprüften Operatoren (G, G², G³, Einzeloperatoren, J_L, alle 36 Produkte) sind alle blockdiagonal bezüglich Kern ⊕ Richtungen mit Mischblock 0; keiner koppelt Kern und Sonden (kleinster relativer Abstand zur W-Form 0,8165). Brücken M + κK (J_B, C, X_T, L8, J_L) geben keine G-invariante Entartung; J_B auf S braucht κ = ±1 und eine Verschiebung λ = −1 (zwei gesetzte Zusatzwerte), bricht die G-Invarianz (J_B G J_B = −G) und der 3-Vektor hat Sondengewicht 0. Folge: zwei verschiedene W, (I) Ψ_⊥ = Kern mit Sonden (Abzug des Eigenanteils nicht geliefert) und (II) Kern = 3-Mode mit Generationen ohne Sonden (Abzug über G, aber gegen die Uhr, H401); die Gewinne aus H395 (Richtung 45° aus J_B) und H400 (Abzug über G) gehören zu verschiedenen Lesarten. Eine Wahl zwischen (I) und (II) ist nötig. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen), OP1 und OP5 offen. Grenzen: nur Lage N, nur reelle 4-dim Teilräume, Raster für κ. Rechnung k630 Python, Gegenprobe k630b Wolfram (stimmen überein). Weggabel: Strang W anhalten und H393–H402 als Runde v5-r11 (Empfehlung), oder nur Lesart (II) weiterführen (weniger empfohlen). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_zuordnung_w_h402/Ergebnis_H402.md)

### H401: L statt R bei der Ablesung von G, die Uhr von G ist R (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt teilweise, mit Gegenbefund. Das ℂ-lineare Wörterbuch (S8, H295) wählt nicht zwischen L und R: L/L und R/R sind beide ℂ-linear und geben dasselbe σ (Lage N +1, Lage G −1); antilinear sind nur die gemischten Paare L/R und R/L, die σ kippen. Zwei Bestandsregeln zeigen in entgegengesetzte Richtungen. Für L spricht die Hand der Feldgleichung (H267 T1, H288 G = −L(e₈)(½ + J)): D_θ ist mit L gebaut, S(t) L(e_i) S(−t) = L(u_t e_i), für R gilt das nicht; die Hand von D_θ ist L (Inhalt von S5). Für R spricht die Zeit-Einheit von G (H345): die gemeinsame Uhr von G auf Kern und Richtungen ist R(e₈), und die Ablesung bezüglich dieser Uhr, R(e₈)·G = ½(3, 1, 1, 1), hat lauter positive Frequenzen, passend zu S6 (Fluss von G = Zeit) und S7 (positive Frequenz). Die W-Ablesung L(e₈)·G = ½(3, −1, −1, −1) hat auf den drei Generationsrichtungen bezüglich dieser Uhr negative Frequenz: Sie läuft gegen die Uhr von G, Spannung zu S7. L/R ist genau die Lesart A/B aus H267 (J = L: Kern : Richtung = −3, J = R: +3), nicht Z2 (auf dem Kern gilt L = R, der Tausch wirkt nur auf den Richtungen) und nicht SÂ (σ hängt nicht an L/R). Keine Zeitumkehr des Bestands (C, K, J_B, T1 = X_T aus H322) tauscht L·G und R·G. Prüfgleichung Rest² = cos² 6δ, σλ = ±2 sin 6δ gilt für alle Paare. Nachträglich: Die ℂ ⊕ ℂ⁷-Sprache aus H290 ist rechtshändig (Jc = R(e₈)). Gesetzt: die W-Setzung ist jetzt „G wird mit seiner Hand (L) statt mit seiner Uhr (R) abgelesen“ = Lesart A aus H267. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen), OP1 und OP5 offen. Grenzen: Lage G nur in Python, C auf 16 Dimensionen, Vorzeichenkonvention von Jc gewählt. Rechnung k629 Python, Gegenprobe k629b Wolfram (stimmen überein). Weggabel: Strang W anhalten und H393–H401 als Runde v5-r11 (Empfehlung), oder die Zuordnung des Kerns prüfen (weniger empfohlen). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/l_statt_r_h401/Ergebnis_H401.md)

### H400: W-Spektrum als spurfreie Ablesung des Erzeugers G (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt teilweise. Für Kopplungsmatrizen gibt es im Bestand keine Regel, die den Eigenanteil abzieht (b → −a nur für N = 2: HC-Austausch σ_x = J₂ − 1 und spurfreies Paar-H; λJ₄ und Lepton-Gram ohne Regel; H147 und H344(b) lassen die Diagonale stehen). Dafür trägt die G-Route: H267 gibt G = −3/2 L(e₈) auf dem Kern und +½ L(e₈) auf den Richtungen; die hermitesche Ablesung H = L(e₈)·G auf S = Kern ⊕ drei Generationsebenen hat das Spektrum ½(3, −1, −1, −1) (jeder Eintrag komplex einfach), ist spurfrei und exakt G-invariant (Leck 0, in beiden Lagen). Damit ist das W-Spektrum = 2g·L(e₈)G; die Diagonale ist nicht frei, sondern liegt am Nullpunkt des Erzeugers, der Abzug des Eigenanteils ist Spurfreiheit eines Erzeugers. Der W-Quotient 3 : −1 ist in der L-Lesart dasselbe 3 : 1 wie bei G (neben ½ ln 3 = artanh ½, H271/H288). Gesetzt bleiben: L statt R (R(e₈) gibt ½(3, 1, 1, 1) mit Diagonale +; Bestandsgrund ist die Hand der Feldgleichung, erzwungen ist es nicht; nicht SÂ, Gleichheit mit Z2 ungeprüft), die Modenbasis (der 3-Eigenvektor ist der reine Kern; S₄-gleiche Kopplung nur in einer gewählten Fourier-Basis zum Kern) und die Zuordnung (Kern = eine komplexe Mode plus drei Generationen, statt Kern = reelles Paar (e₀, e₈) von vier Moden und Ψ_⊥ = Kern aus H395). Bilanz Strang W (H393–H400): H393 widerlegt, H394–H397 teilweise, H398 und H399 widerlegt, H400 teilweise; die offene Wahl wanderte zu (L statt R, Modenbasis, Zuordnung Kern). Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen; Setzung „Abzug des Eigenanteils“ wird zu „L statt R bei der Ablesung von G“, Umbenennung mit Teilherleitung), OP1 und OP5 offen. Rechnung k628 Python, Gegenprobe k628b Wolfram (stimmen exakt überein). Weggabel: Strang W anhalten und H393–H400 als Runde v5-r11 (Empfehlung), L statt R prüfen (auch L/R gegen Z2), Zuordnung Kern ⊕ 3 Generationen gegen (A, B, e₀, e₈) klären. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/eigenanteil_spurfrei_h400/Ergebnis_H400.md)

### H399: keine Kreuzmischung der Kopienpaare, D4 → S₄ bleibt Setzung (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil widerlegt. Die Gram-Gruppe der 9 HS(5)-Kopien ist S₃ ≀ ℤ₂ (Ordnung 72, mit Vorzeichen 144) und enthält S₄ nicht; auf jeder der 9 Lepton-Auswahlen induziert der Stabilisator genau die D4 der Gram (Ordnung 8), die 9 Auswahlen bilden eine Bahn (alle 126 Auswahlen: Bahnen 9, 9, 36, 36, 36). Von 27647 Turmoperatoren permutiert keiner die Kopienräume anders als die Identität; keine der 126 Viererauswahlen ist gleich gekoppelt (auch nicht nach Vorzeichenwechseln), und das Bahnmittel gibt die D4-Gram unverändert zurück. Nachträglich: Die Lepton-Gram zerfällt exakt in G = ½ J₄ + ½ V; der Gleichvektor und die W-Gewichte (¼, ¼, ½) kommen aus dem Realteil, die D4-Brechung allein aus den Kopienrichtungen V. Auch eine S₄-gleiche V = 1 gäbe die Diagonale +½ statt b = −a: die Lücken D4 → S₄ und „Eigenanteil“ sitzen an verschiedenen Stellen von G. Bilanz Strang W seit H393: sechs Rechnungen ohne „trägt“ (H393 widerlegt, H394–H397 teilweise, H398 und H399 widerlegt); gesetzt bleiben D4 → S₄, Abzug des Eigenanteils, Z2 und Ψ_⊥ = Kern. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen), OP1 und OP5 offen. Rechnung k627 Python, Gegenprobe k627b Wolfram (stimmen überein). Weggabel: Strang W anhalten und H393–H399 als Runde v5-r11 (Empfehlung), oder den Abzug des Eigenanteils im Bestand suchen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/d4_s4_kopien_h399/Ergebnis_H399.md)

### H398: Dublett und Kern sind kein gemeinsames Objekt (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil widerlegt. Das H147-Dublett (c ⊗ e₀, c ⊗ e₇) lebt im Trägerraum V = ⊕ₖ 𝕆 der vier Kopien und liegt im Kern der Kopieneinbettung Φ: V → HS(5) (Φd₀ = Φd₇ = 0, exakt in allen 9 Auswahlen); es ist die lineare Abhängigkeit der Kopien, kein Objekt in HS(5). Der Kern span{e₀, e₈} ist dagegen ein Teilraum von 𝕊 ⊂ HS(5), e₈ liegt in keiner Kopie. Keine Turmabbildung (Einschluss, Verdopplung, 3673 Operatoren zweiter Ordnung) verbindet beide; nur T1 steigt über Φ auf C₃₂ ab, L_e₇ nicht. Die Übereinstimmung aus H397 ist rein strukturell (gleiche Gruppe D4, gleiche 2 × 2-Matrizen). Bilanz Strang W seit H393: kein „trägt“ (H394–H396 teilweise, H397 teilweise, H398 widerlegt); gesetzt bleiben D4 → S₄, Abzug des Eigenanteils, Z2 und Ψ_⊥ = Kern. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen). Rechnung k626 Python, Gegenprobe k626b Wolfram (stimmen überein). Ordner `notes/research/hilbert_shift_felder_2026_11_24/dublett_kern_einbettung_h398/`.

### H397: vier Kopien als W-Vierheit, D4 statt S₄ (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt teilweise. Die vier Kopien der 9 H142-Auswahlen mit Kern ∋ 0, 1 teilen sich durch die Restlinie c = (−1, −1, 1, 1) in 2 + 2. Die Gram-Symmetrie ist D4 (Ordnung 8), nicht S₄; die Lepton-Gram ist ½J₄ + ½·1 + Rest mit Spektrum {5/2, ¾, ¾, 0} statt {3, −1, −1, −1} (Diagonale b = +½ statt −a). Der Führungsvektor (1, 1, 1, 1)/2 gibt nach Zusammenlegen eines Paares exakt die W-Gewichte (¼, ¼, ½). Das H147-Dublett (c ⊗ e₀, c ⊗ e₇) trägt exakt die Kernstruktur (T1 = C, L_e₇ = L8, L_e₇·T1 = σ_x = J_B, D4); θ = π/4 ist der σ_x-Fixpunkt, die Koide-45° und der Kern-45°. Gesetzt bleiben D4 → S₄, der Abzug des Eigenanteils, die Zuordnung Paar ↔ Rolle und die Einbettung HS(5) ↔ 𝕊. Bilanz: vierte Runde in Folge teilweise (H394 bis H397); die offene Wahl wanderte von „N = 4 mit Zuordnung“ zu „D4 → S₄“. Seed-Liste gleich, OP1 und OP5 offen. Python und Wolfram stimmen überein. Weggabel: Strang W anhalten und H393–H397 als Runde v5-r11 (Empfehlung), Einbettung H147-Dublett ↔ Kern prüfen, oder D4 → S₄ aus den 9 HS(5)-Kopien suchen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierheit_kopien_w_h397/Ergebnis_H397.md)

### H396: Mehrkern-Ablesung, keine Bilinearform für g(J₄ − 1) im Bestand (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt teilweise (schwach). Keine Mehrkern-Bilinearform im Bestand gibt g(J₄ − 1). Gleiche Beträge auf vier Moden gibt es nur aus dem H147-Vektor (1, 1, 1, 1); als Skalaraustausch gelesen ergibt er λJ₄ mit Diagonale λ statt −λ. Ein Summenfeld ohne Eigenanteil gäbe genau g(J_N − 1) und für N = 4 den W-Punkt, steht aber nicht im Bestand; der Vierkern-Generator der Erkundung hat S₄-Anteil 0 und ist nur rückwärts konstruiert. Kompakter Endstand: W ist der Austauschteil des Summenfelds von vier gleich gekoppelten Moden; gesetzt bleiben N = 4 mit Zuordnung der Kopien, der Abzug des Eigenanteils (Diagonalenergie, H381) und Z2 (J_B statt C). Bilanz: dritte Runde in Folge teilweise (H394 bis H396); das Ziel (3g, −g) ist selbst gesetzt. Seed-Liste gleich, OP1 und OP5 offen. Python und Wolfram stimmen überein. Weggabel: Strang W anhalten und H393–H396 als Runde v5-r11 (Empfehlung), Abzug des Eigenanteils im Bestand suchen, oder N = 4 prüfen (vier Kopien = zwei Sonden plus Kerndublett?). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/mehrkern_ablesung_h396/Ergebnis_H396.md)

### H395: Ψ_⊥ trägt den Kern, Richtung folgt, Beträge nicht (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt teilweise. Mit Ψ_⊥ = Kern span{1, e₈} und innerem Block g·J_B (Frame-Tausch-Spiegelung) erzwingt die J_B-Invarianz (trivial fortgesetzt auf A, B) den Kopplungsvektor w ∝ (1, 1), also den Kern-45°-Zustand: ε = g ohne Spinbilanz, der 135°-Zustand entkoppelt mit −g. Die Beträge (innerer Block = g, |w| = g) folgen nicht aus dem Bestand; nur die volle S₄ der vier Moden gibt sie, und die steht nicht im Bestand. Mit innerem Block C liegt der W-Punkt bei 0° (w ∥ e₀): die Wahl J_B gegen C ist die Wahl 45° gegen 0°, also Z2 in neuer Gestalt. Die Spin-Lesart von H382 ist der invariante Dreiraum der Kern-Lesart (Kernspektrum = Spinspektrum plus −g). Bilanz (zweimal in Folge teilweise, H394 und H395): die offene Wahl wanderte ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B statt C, gleiche Beträge); das Ziel (3g, −g) ist selbst gesetzt. Seed-Liste gleich (Umbenennung mit Teilherleitung der Richtung), OP1 und OP5 offen. Python und Wolfram stimmen überein. Weggabel: Strang W anhalten und H393–H395 als Runde v5-r11 (Empfehlung), Mehrkern-Ablesung (S₄ der vier Moden?) oder Frame-Tausch Sondenpaar ↔ Kern im Bestand suchen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/psi_perp_kern_h395/Ergebnis_H395.md)

### H394: Austauschslots in OP5 legen χ/g_Y nicht fest (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil trägt teilweise. Keine Bestandsform von 𝒯, 𝒯₁₂, 𝒯_{i⊥} und 𝓜₁₆ legt χ/g_Y fest; im OP5-Block gibt es nur Symbole. Feste Formen (S₃-symmetrisch, Zyklus aU + āU†, Kopien-ℤ₃, Fano-Gerade) geben χ/g ∈ {0, 1}, nie √2. Im vollständig gleich gekoppelten Graphen mit Ψ_⊥ der Dimension n gilt χ = √n g und ε = (n − 1)g, das Spektrum ist {(n + 1)g, −g, …}; der W-Punkt (ε = g, χ = √2 g, {3g, −g, −g}) folgt genau für n = 2. Lesart: vier gleich gekoppelte Moden, Ω + g = g·J₄ (Rang eins auf dem Gleichvektor); der Vektor v = (1, 1, √2)/2 aus H383 ist der Gleichvektor mit zwei zusammengelegten Moden (nachträglich gefunden, keine Herleitung). Gesetzt: dim Ψ_⊥ = 2 und gleiche Kopplung aller Paare; der Bestand lässt die Dimension offen (`native-operator-link.tex:181–185`). Bilanz der W-Setzungen H382–H394: die offene Wahl wanderte ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2, nichts wurde hergeleitet außer ε = g (H382). Seed-Liste gleich (χ/g_Y = √2 umbenannt in dim Ψ_⊥ = 2), OP1 und OP5 offen. Python und Wolfram stimmen überein. Weggabel: H395 (trägt Ψ_⊥ den Kern span{1, e₈}?), Mehrkern-Ablesung oder Runde v5-r11. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/austauschslots_op5_h394/Ergebnis_H394.md)

### H393: Keine Abbildung vom Kern auf die Triade (03.12.2026)

Vorab-Notiz vor der Rechnung, Urteil widerlegt. Auf dem Kern ist C = diag(1, −1), L8 eine 90°-Drehung; auf der geraden Triaden-Ebene (s, e₃) ist S = diag(1, −1), J_v = σ_x. Φ C Φ⁻¹ = S und Φ (L8·C) Φ⁻¹ = J_v haben genau zwei isometrische Lösungen, Φ = ±1 (e₀ → s, e₈ → e₃), reine Konvention aus H384 B3. Im Bestand steht keine Abbildung (19 Fundstellen; ausdrücklich dagegen `native-operator-link.tex`, „no native embedding“ in v5-r-Schicht, `generation-coupling.tex`). M1 (Ψ_⊥ ∝ L8·Ψ_s) scheitert: T_⊥/√2 ist eine Spiegelung, L8 eine Drehung. M2 (Generationen = Triade, Koide) scheitert: K = ⅔ gilt für jedes δ, die Koide-45° liegen in der mitdrehenden Ebene (u, f̂(δ)), nicht in (s, e₃). M3 (P̂_{C₇}) hat im Bestand keine Matrix. W behält die Setzung C ↔ S aus H384; „W bei 45°“ ist nur unter ihr dieselbe Aussage wie „Kern bei 45°“. Nachträglicher Nebenbefund: (T_⊥/√2)·S = L8|Kern. Seed-Liste gleich, OP1 und OP5 offen. Nächster Schritt H394: triadische Austauschslots in OP5 als native Quelle für ε = g, χ = √2 g, danach Mehrkern-Ablesung. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_triade_abbildung_h393/Ergebnis_H393.md)

### H392 (Erkundung): Kernblock allein entscheidet Z2 nicht (03.12.2026)

Erkundung (keine Vorab-Notiz; das Ergebnis war absehbar). Auf dem Kernblock bilden Fluss (t = kπ/3, Drehungen um Vielfache von π/2) und die Spiegelungen C (0°) und J_B = X (45°) die Diedergruppe D4 (Ordnung 8); J_L und ψ wirken dort als Identität. Die Kopien-ℤ₃ wirkt auf dem Kern nur als {+1, −1} und legt keiner Quartik oder Quadratik eine Bedingung auf. D4-invariante Quartiken V = a(φ⁴ + χ⁴) + bφ²χ² sind nur bei θ = k·45° stationär, V(θ) = a − (2a − b)/4 · sin² 2θ, die Krümmung bei 45° ist +2(2a − b); ein Massenterm wählt keine Richtung. Unter D4 sind 0° und 45° also die einzigen Kandidaten, und welcher das Minimum ist, entscheidet allein das Vorzeichen von 2a − b (das Bit aus H386); die Bestandsquartiken (alle D4-invariant) ändern daran nichts. Hergeleitet (exakt), Vorzeichen weiterhin gesetzt (Z2). Python und Wolfram stimmen überein. Bilanz H386–H392: sieben Schritte, das offene Bit ist gleich geblieben; Struktur hergeleitet (Kandidaten nur 0°/45°, Wert ⅔ nicht angepasst, Klein-Gruppe der Kompensatoren, Restgruppe πℤ auf 𝕊 bzw. D4 auf dem Kern). Seed-Liste gleich, OP1 und OP5 offen. Empfehlung: Strang Z2 anhalten und H382–H392 als Runde v5-r10 einbauen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kernblock_z2_h392/Ergebnis_H392.md)

### H391: Restgruppe des Flusses ist nicht die Kopien-Gruppe (03.12.2026)

Trägt teilweise. Der Fluss trägt die Kopien-Symmetrie: U_{2π/3} = −ψ permutiert die drei G₂-Kopien zyklisch, U_{4π/3} = ψ⁻¹, und {±ψ^k} = ℤ₃ × ℤ₂ mit ℤ₂ = Spinor-Vorzeichen (U_{2π} = −1); das steht schon in r77.2. Die Restgruppe der J_B-Quartik ist auf ganz 𝕊 aber nur t ∈ πℤ (wegen {J_B, G} = 0 gilt U_tᵀ J_B U_t = J_B U_{2t}), die Kopien bleiben als Menge bei t ∈ 2πℤ/3 fest; beide Gruppen schneiden sich nur in U = ±1. Die offene Wahl (Vorzeichen β, Kanal J_B, Symmetrie der Kernphase) lässt sich damit nicht an die Kopien-Symmetrie anhängen. Berichtigung zu H390: „Restgruppe kπ/3“ gilt nur auf dem Kernblock, auf 𝕊 ist es kπ. Python und Wolfram stimmen überein. Seed-Liste gleich, OP1 und OP5 offen. Weggabel: (a) Strang Z2 anhalten und H382–H391 als Runde v5-r10 einbauen (Empfehlung, mit Berichtigung zu H390), (b) Kernblock allein weiterverfolgen (dort ist ℤ₃ ⊂ Restgruppe), (c) zurück zu OP5. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/restgruppe_kopien_h391/Ergebnis_H391.md)

### H390: Kanal des Kompensators ist eine Symmetrie-Frage (03.12.2026)

Widerlegt. Der Bestand nennt für die Feldwirkung S keine Symmetrie, die die einseitigen Kanäle (J_B, X) vom zweiseitigen Kanal (J_L) trennt, und keine Transformationsregel für 𝓗_C; die einzige bewiesene Invarianz (`thm:gauge-invariance`, f ↦ Jf, diskret) lässt alle Kanäle gleich zu. Die Rechnung zeigt eine scharfe Bedingung: Jeder einseitige Kanal bricht jede stetige Kandidaten-Symmetrie (Fluss e^{tG}, Phasen e^{αL8}, e^{αR8}), der zweiseitige Kanal J_L ist unter allen invariant. Z2 über den Kompensator ist damit gleichwertig mit „die Kernphase hat keine stetige Symmetrie, nur die diskrete Restgruppe t = kπ/3 des Flusses (Ordnung 6)“. Bilanz H386–H390: Die offene Wahl ist ein Bit geblieben und fünfmal umbenannt worden (Vorzeichen β, Kanal J_B, zwei Kompensatoren, Klein-Gruppe, Symmetrie der Kernphase); der Wert ⅔ ist seit H386 nicht mehr angepasst, das Ziel K = ⅔ ist gemessen, nicht gesetzt. Seed-Liste gleich, OP1 und OP5 offen. Weggabel: (a) Strang Z2 anhalten und H382–H390 als Runde v5-r10 einbauen (Empfehlung), (b) prüfen, ob die Restgruppe kπ/3 mit den Kopien (H237, ℤ₃/ℤ₆) zusammenfällt, (c) zurück zu OP5. Berichtigung H391: kπ/3 gilt nur auf dem Kern, auf 𝕊 kπ. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kanal_symmetrie_h390/Ergebnis_H390.md)

### H389: ein Kompensator in drei Ablesungen (03.12.2026)

Trägt teilweise. Die beiden Kompensatoren aus H388 sind keine fremden Objekte: J_B (Frame-Tausch von links, L8·C) und L8⁻¹R8 (Kern-Projektor) vertauschen exakt und erzeugen mit X = R8·C (derselbe Frame-Tausch von rechts) eine Klein-Vierergruppe, es gilt J_L = J_B·X. Gleich sind die Ablesungen nur am 45°-Strahl des Kerns, dem Koide-Punkt (K = ⅔); er ist der einzige gemeinsame Fixstrahl aller drei Kompensatoren. An allen anderen geprüften Ablesezuständen unterscheiden sie sich, und die Krümmung der induzierten Quartik trennt sie (Kanal J_B +8g, C_B +4g, J_L und C_L flach). Ein einziges Operator-Objekt ist es nicht (Eigenwerte, Spur und Linearität verschieden), aber eine Familie: gleich genau dort, wo gemessen wird, verschieden daneben. Die Weggabel lautet jetzt: welches Element der Klein-Gruppe ist der Kanal von 𝓗_C (links, rechts oder beide Seiten)? Der Bestand wählt das nicht. Seed-Liste gleich, OP1 und OP5 offen. Weggabel: (a) Strang Z2 anhalten und H382–H389 als Runde v5-r10 einbauen (Empfehlung), (b) H390: wählt eine Links-rechts-Symmetrie der Feldwirkung den Kanal, (c) zurück zu OP5. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ein_kompensator_messung_h389/Ergebnis_H389.md)

### H388: zwei Kompensatoren im Bestand (03.12.2026)

Trägt teilweise. Der Bestand benutzt unter dem Namen „Kompensator“ zwei verschiedene Objekte, die sich sauber trennen: Die Stellen, die mit dem Frame-Tausch rechnen (15 Stellen, u. a. r02–r04, r83, `prop:compensator`), stimmen nur mit J_B überein (antilinear, Rang C = 8, auf dem Kern σ_x); die Stellen der Kern-Projektion (7 Stellen, u. a. r79.1, H311, r82) nur mit L8⁻¹R8 (linear, Rang C = 2, auf dem Kern die Identität). Dazu kommen 2 abstrakte Stellen (nur J² = 1), eine eigene Lesart (r42/r43), eine unstimmige und vier ohne Träger. Das Feld 𝓗_C der Feldwirkung stützt sich auf keine der rechnenden Stellen: Seine Verweiskette (𝓗_C → M16 → C = ½(id + J)) endet bei einem abstrakten J² = 1. Die Weggabel bleibt damit offen. Namensvorschlag für neue Texte: „Frame-Kompensator“ C_HC = ½(1 + J_B) und „Kern-Projektor“ Π_K = ½(1 + L8⁻¹R8). Seed-Liste gleich, OP1 und OP5 offen. Weggabel: (a) Strang Z2 anhalten und H382–H388 als Runde v5-r10 einbauen (Empfehlung), (b) die Lesart von 𝓗_C ausdrücklich setzen, (c) zurück zu OP5. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kompensator_j_lesart_h388/Ergebnis_H388.md)

### Offene Weggabel: welches J im Kompensator? (03.12.2026)

Nach H387 ist offen, welches J der Heisenberg-Kompensator ½(1 + J) meint. Lesart J_B (Frame-Tausch, wie in der Originaldefinition „Materie f und ihr Tachyon-Bild Jf“ und in S1): Die ausintegrierte Kompensator-Quartik hat ihr Minimum exakt bei 45° (K = ⅔). Lesart J = L8⁻¹R8 (r79.1(c)): Der Kompensator ist auf dem Kern die Identität, die Quartik ist flach. Der Autor hat sich noch nicht festgelegt; Z2 bleibt in beiden Fällen in der Seed-Liste. H388: der Bestand entscheidet sie nicht. H389: die beiden sind über eine Klein-Gruppe verbunden.

### H387 · Legt der Heisenberg-Kompensator das Vorzeichen β > 0 fest (Z2 als Kondensat)? (03.12.2026)

Trägt teilweise. Integriert man den Heisenberg-Kompensator 𝓗_C mit positiver Strafe aus, entsteht eine anziehende Quartik; im J_B-Kanal liegt das Minimum exakt bei 45° (K = ⅔) für beliebige Masse und Zusatzquartik, im C-Kanal liegt dort ein Maximum, ohne Kanalbeschränkung ist die Quartik flach. Der Bestand legt aber weder den Kanal (J_B in r83, L8⁻¹R8 in r79; mit L8⁻¹R8 ist der Kompensator auf dem Kern die Identität, also flach) noch das Vorzeichen von λ_H > 0 fest, und er hat kein Ψ⁴-Glied, das das Potential nach unten beschränkt (nötig: α₀ > g). Das Vorzeichen β aus H386 ist damit nur umbenannt in „𝓗_C im J_B-Kanal, λ_H > 0“, dazu kommt die Beschränktheit als neue Eingabe. Bilanz H386–H387: Die offene Wahl wanderte von „Wert ⅔“ zu „ein Vorzeichen“ zu „Kanal des Kompensators“; gesetzt bleibt ein Bit, keine Zahl. Das Ziel K = ⅔ ist gemessen, nicht gesetzt; die zwei J-Wörterbücher sind eine stillschweigende Weggabel. Grenze: statisch und klassisch. Seed-Liste gleich, OP1 und OP5 offen. Weggabel: (a) Strang anhalten und H382–H387 als Runde v5-r10 einbauen (Empfehlung), (b) Wörterbuch-Frage J_B gegen L8⁻¹R8 für den Kompensator entscheiden, (c) zurück zu OP5. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/z2_vorzeichen_kondensation_h387/Ergebnis_H387.md)

### H386 · Folgt Z2 aus der Frame-Gleichberechtigung S1 (Kern fest unter J_B)? (03.12.2026)

Trägt teilweise. J_B = L8·C ist eine Symmetrie der Feldregel, zusammen mit der Zeitumkehr (J_B G J_B⁻¹ = −G auf ganz 𝕊, also S(t) ↦ S(−t), θ ↔ −θ); das r63-J = L8·K hat das auf ganz 𝕊 nicht. Nimmt man J_B als Tausch, stehen auf dem Kern 1 gegen 1 Komponenten (Richtungen 7 gegen 7), der tauschungerade Massenterm verschwindet, und der Fluss landet in 190 von 190 Fällen exakt bei K = ⅔; die r63-Verschiebung (Median 0,672 bei 1 gegen 2, 0,697 bei 1 gegen 7) entfällt. Offen bleibt das Vorzeichen: π/4 ist Minimum genau dann, wenn β > 0 (2a − b = 4β für V = α|z|⁴ + β⟨z, Cz⟩²), und keine Bestandsform legt β fest (|z|⁴, Hopf, ⟨z, L8 z⟩² flach, ⟨z, Cz⟩² und R_KD Minimum, ⟨z, J_B z⟩² Maximum). Z2 wird damit zu „S1 auf dem Kern + ein Vorzeichen β > 0“; der Wert ⅔ ist nicht mehr angepasst. Dass J_B den Kernzustand und nicht nur die Regel festhält, bleibt gesetzt (S1/T1). Seed-Liste gleich (Z2 umgeschrieben), OP1 und OP5 offen. Weggabel: (a) Strang anhalten und H382–H386 als Runde v5-r10 einbauen (Empfehlung), (b) H387 Vorzeichen β aus der Kondensation (I4, r63.3) im 1-gegen-1-Bild, (c) zurück zu OP5. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/z2_frame_tausch_h386/Ergebnis_H386.md)

### H385 · Gibt es einen gemeinsamen Grund für Z2 und den W-Vektor? (03.12.2026)

Widerlegt. Kein Bestandsoperator ist auf Kern und Triade zugleich die 45°-Spiegelung. Auf dem Kern ist sie L8·C, gleich dem Frame-Tausch J_B = i·z̄ (antilinear); auf der geraden Triaden-Ebene ist es die spin-umklappende Kopplung T_⊥ = √2·σ_x. Das sind verschiedene Operatoren, und keiner ist auf der anderen Ebene definiert. Jede Ebene hat eine andere Hälfte von „ausgeglichene Diagonale + reeller Austausch“. Eine Kopplung von Kern und Triade überträgt den Winkel nicht: Ein auf beiden Seiten fairer Eigenzustand verlangt cos 2α_K = 0 und cos 2α_T = 0, also zwei Bedingungen statt einer; bei gekreuzten Achsen entstehen nur isolierte, von der Kopplung abhängige Punkte. Die 45° an beiden Stellen sind getrennte Wahlen gleicher Form. Nachträglich: Z2 ist gleichbedeutend mit „Kern fest unter dem Frame-Tausch J_B“; die Nähe stand schon in H317 und r64, vermutlich eine Umbenennung von T1 (H322). Bilanz H381–H385: Die offene Wahl wurde viermal umformuliert, die Hoffnung auf eine gemeinsame Wahl mit Z2 trägt nicht. Empfehlung: Strang „W-Vermittler“ anhalten und H382–H385 als Runde v5-r10 einbauen. Seed-Liste gleich, OP1 und OP5 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/z2_w_gemeinsam_h385/Ergebnis_H385.md)

### H384 · Ist der Kopplungsvektor des W-Vermittlers der Koide-Kern bei 45°? (03.12.2026)

Trägt teilweise. Der W-Vektor v = (s + e₃)/√2 ist exakt der 45°-Zustand der geraden Triaden-Ebene (s, e₃), und seine Spiegelung J_v = 2|v⟩⟨v| − 1 hat genau die Form, die in H380 den Koide-Kern festlegt (Z2-Spiegelung L8·C, Achse 45°, antikommutiert mit der Ablese-Spiegelung): Die W-Wahl und Z2 sind dieselbe Form einer Wahl; W-Vektor ⇔ fair unter dem Axialspin. Der Bestand liefert sie auf der Triade nicht: Alle Triadenoperatoren (399 Wörter bis Länge 3, 122 reelle Involutionen) sind in (s, d, e₃) diagonal und haben nur die Achsen 0° und 90°; alle Bedingungen des Bestands sind dieselbe Gleichung cos 2α = 0. Die Zuordnung Kern → Triade (1 ↔ s, e₈ ↔ e₃, C ↔ S) ist gesetzt, keine Fundstelle. Berichtigung: Das J aus H288 ist auf dem Kern die Identität; der Gleichklang von ½ + J_v mit den Ports 3/2 und −½ ist nur spektral. Daten (rückwärts bestimmt): cos²κ = 0,5000033 ± 7,6·10⁻⁶, Q + 3 = (2,6 ± 6,1)·10⁻⁵, nur formale Verträglichkeit. Bilanz H381–H384: ε → χ/g = √2 → Vektor b → 45°-Spiegelung gegen S; ein Grund für 45° fehlt an beiden Stellen (Z2 und W). Empfehlung: Strang „W-Vermittler“ anhalten und H382–H384 als Runde v5-r10 einbauen; ein gemeinsamer Grund für Z2 und W wäre ein neuer Ansatz. Seed-Liste gleich, OP1 und OP5 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/w_vektor_quelle_h384/Ergebnis_H384.md)

### H383 · Liefert der Bestand die Rang-eins-Form des W-Vermittlers? (03.12.2026)

Trägt teilweise. Rang eins ist im Bestand nativ: Ein einzelner gelückter komplementärer Modus gibt immer einen Rang-eins-Vermittler λ|b⟩⟨b| auf der Triade. Sein Kopplungsvektor b ist aber frei. Die Auswahl b ∝ v = (1, 1, √2)/2 braucht eine Zusatzregel, und die naheliegende (axiale Neutralität) steht nicht im Bestand. Schärfer: Für jeden symmetrischen Rang-eins-Vermittler ist die W-Kanalbedingung (3g : −g) allein schon b₃² = 2b₁², also genau die axiale Neutralität; die Zusatzregel ist eine Umbenennung der W-Bedingung, keine unabhängige Begründung. Der Katalog des Bestands (H147-Skalar, einzelner Modus, U_C7, U_HC, Selektor C, HC-Projektor, Torsionsbilinear) liefert w ∝ v in keinem Eintrag ohne gewähltes b. Bilanz H381–H383: Die offene Wahl wanderte von ε über χ/g_Y zum Vektor b und wurde nur umformuliert; das Ziel (Kanalverhältnis 3g : −g bei z = 3g) ist selbst gesetzt. Empfehlung: Strang „Kopplungen des W-Vermittlers“ anhalten oder eine native Quelle für den Kopplungsvektor eines einzelnen Modus suchen. Seed-Liste gleich, OP1 und OP5 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/w_rang_eins_vermittler_h383/Ergebnis_H383.md)

### H382 · Legt die Spinbilanz der OP5-Triade die Kopplungen von W fest? (03.12.2026)

Trägt teilweise. Im Triadenblock des Companion (direkte Kopplung g_Y, triadische χ, Diagonalenergie ε der dritten Sonde) legt ein stationärer, symmetrischer Zustand mit Spinbilanz (zwei Sonden Spin auf, die dritte Spin ab, Axialspin null) ε = g_Y fest, für jedes χ. Damit bleibt für den W-Arbeitspunkt (3g : −g) nur das Verhältnis χ/g_Y = √2 offen. Kein Kandidat des Bestands (gleiche Kanalnormen, HC mit gleichen Hälften, Virial, Spurbedingungen, gleiche Kreuzströme) gibt √2. Nachträglich: Am W-Punkt ist der Block −g + 4g|v⟩⟨v| mit dem spinbilanzierten Zustand v = (1, 1, √2)/2, ein Rang-eins-Vermittler. Die spin-umklappende Dreierkopplung ist gesetzt. Seed-Liste gleich, OP1 und OP5 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/w_spinbilanz_triade_h382/Ergebnis_H382.md)

### H381 · Legt die OP5-Sonden-Koframe die Nullmode ε = 2g für W fest? (03.12.2026)

Widerlegt. In der selbstkonsistenten Drei-Moden-Koframe entkoppelt die Differenzsonde exakt; die Auslese J = ¼(P_s − P_d) hängt nur an der Rabi-Schwingung zwischen Summensonde und dritter Mode. Die zulässigen Diagonalenergien (J > 0 auf dem ganzen Zweig) bilden für jedes ε eine glatte, nicht leere Menge von Anfangsdaten; ε = 2g ist weder Rand noch Extremum. Die Rückwirkung F(t)·C verschiebt die Nullmodenbedingung zu ε(g + F/4) = 2g²; bei ρ_vac ≥ 0 wird ε = 2g nur im Grenzwert t → ∞ erreicht, also erst, wenn die Koframe nichts mehr beiträgt. Torsionsfreie Momente, Wendepunkte und Maxima der Auslese zeichnen 2g nicht aus. Seed-Liste gleich, OP1 und OP5 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/w_nullmode_koframe_h381/Ergebnis_H381.md)

### OP5: Sonden-Koframe mit Vektortorsion und drei Sondenmoden (03.12.2026)

Erkundung (ChatGPT/Codex, nachgetragen). Mit der Auslese e^a = DX^a und total antisymmetrischer Torsion folgt Ric(X,·) = 0; eine beschleunigte FLRW-Metrik ist auf diesem Zweig ausgeschlossen (ä = 0). Mit Kontorsion vom Vektortyp geht es nur mit V_t = 1/t − H. In einer Einstein–Cartan-Wirkung mit Multiplikator verlangt die räumliche Koframe-Gleichung Π_Sonden − ρ_vac = 1/(κt²); eine konstante Vakuumenergie allein reicht nicht. Zwei klassische Dirac-Sonden erzwingen auf dem FLRW-Zweig X⁰ = 0 und scheiden aus. Drei Sondenmoden geben ein geschlossenes System mit einem lokalen Beispiel beschleunigter Expansion (H = 2/3, ä/a = 4/9 bei t = 1/2), aber a³t bleibt durch die erhaltene Norm beschränkt; Expansion bis t → ∞ ist auf diesem Zweig ausgeschlossen. M, C, κ, ρ_vac und Anfangsdaten sind gesetzt, Seed-Liste gleich, OP5 offen. [Vektortorsion](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/analysis/OP5_Vector_Torsion_Field_Equation.md) · [Drei Sondenmoden](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/analysis/OP5_Triadic_Sonde_Field_Equation.md)

### OP5-Sonden als Prüfung der HC-Viertelphase (03.12.2026)

Der Vergleich zerlegt den W-Tauschblock in Summen- und Differenzkanal mit Verhältnis 3:1. Symmetrische Frequenzpunkte könnten vermittelte Kreuzantwort und Rückterm auch bei affin driftendem Direktpfad prüfen. Im gleich gekoppelten Dreisondenmodell gelingt 3:1 genau bei einer relativen Diagonalenergie ε=2g, äquivalent zu einer Nullmode im geraden Sondenblock. Die vorhandene Eichnullrichtung und die Schließung des Sondenraums legen diese Energie nicht fest. Für beide Kanäle fehlt eine entsprechend kalibrierte Messreihe. OP1 und OP5 bleiben offen. [Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_hc_halb_h380/Erkundung_W_Vermittler.md)

### HC-Viertelphase als bedingte Schaltung (03.12.2026)

Vier feste partielle Tausche um π/6 und eine gemeinsame Ablesung mit zwei ungefilterten HS(0)-Referenzkernen ergeben im markierten Ausgang exakt W=P₊−iP₋. Die Erfolgswahrscheinlichkeit beträgt für jeden Eingang rund 4,85 %. Die gemeinsame Messung erhält den additiven Modellstrom auch im Fehlschlagzweig. Eine alternative Spinablesung mit ganzzahlig gewichteten Paartauschen führt ebenfalls zu W. Die gemeinsame Ablesung und ihre Mehrkern-Kopplung bleiben als Feldoperation offen. OP1 bleibt offen. [Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_hc_halb_h380/Erkundung_HC_Viertelphase.md)

### v5-r17: Vierte Richtung und vierter Bereich (04.12.2026)
Die Tests H418, H419 und H420 stehen als Runde v5-r17 im Companion (Register v5.9.0 unverändert, keine Veröffentlichung). H418 trägt teilweise: Die vierte Komplement-Richtung der drei Generationsrichtungen existiert genau in der Lage (N) unserer Generationen (Assoziator ≠ 0; in der anderen Lage (G) fällt sie in den Kern), und die Multiplikation mit n₃ schaltet die Lage; „die vierte Richtung existiert“ ist aber S4 in neuer Gestalt, die Richtung trägt den Seed als Etikett, nicht als Grund (Umbenennung von S4). H419 widerlegt: Lage (S4) und Vorzeichen von δ sind getrennte Bits (vier Welten mit verschiedener Mischung, θ₁₃ etwa halbiert); physikalisch gleich ist nur der gemeinsame Wechsel (δ, s) ↦ (−δ, −s), die komplexe Konjugation, die über die positive Frequenz (S6) festgelegt ist. H420 trägt teilweise: Der vierte Bereich R₄ = span{n₃, n₃e₈} trägt genau die 18 Dreierprodukte der drei Generationen (12 Produkte, 6 Assoziatoren) mit Betrag 1, Phase a − δ und derselben Uhr (Frequenz ½); keine Bestandsbedingung dort legt S3, S4 oder Z2 fest; nachträglich nur beobachtet: die Phase 45° eines Dreierprodukts bei δ ≡ 15° (mod 60°) und die Ladungen 0 und 1 für n₃ = e₇. Der Strang „vierter Bereich“ ist nicht angehalten (Entscheidung des Autors vom 04.12.2026); Weggabel offen: H421 (Grund für das Dreierprodukt mit 45° am Baum π/12), n₃ = e₇ mit Ladungen 0/1, oder anhalten. Seed-Liste unverändert (7 Zahlen, 2 Bits, 9 Setzungen). Kein OP geschlossen.

### v5-r16: Selbststabilisierung, Seed-Landschaft, Seed als Anfangsbedingung (04.12.2026)
Die Tests H416 und H417 stehen als Runde v5-r16 im Companion (Register v5.9.0 unverändert, keine Veröffentlichung). H416 widerlegt: Der Fluss des Bestands erhält jede Norm, der Seed ist neutral stabil und kein Attraktor; drei Dämpfungen mit Bestandsvorzeichen (Abschluss, Energie aus S6, Stromdefekt aus S10) wählen bei Z2, S4, dem Zweig von S11 und B2 nie die Daten (nur der Abschluss wählt bei S4, aber (G), gegen die Daten); die Alternativen sind Bilder unter Symmetrien des Bestands (C, J_B), ein invariantes Funktional trennt sie nicht, und ein Bruch der Symmetrie wäre selbst die Setzung; der Strang „Selbststabilisierung“ ist angehalten (Entscheidung des Autors vom 04.12.2026). H417 trägt teilweise: 256 Kombinationen aus acht diskreten Wahlen geben 85 verschiedene Welten, 72 davon datenfrei materiefähig; die Baumzuordnung fällt nur anthropisch (vertauscht wäre das Elektron 13–23 MeV schwer, ohne Wasserstoff, äußere Zahl m_n − m_p), der Rest durch Daten, vier Klassen im Datenfenster; ohne Maß über die Landschaft keine Vorhersage. Einordnung: Der Seed verhält sich wie eine Anfangsbedingung, der Bestand bietet keine innere Auswahl der Bits. Seed-Liste unverändert (7 Zahlen, 2 Bits, 9 Setzungen). Kein OP geschlossen.

### v5-r15: S11 und Träger s, S10 gegen S2, Bilanz festgeschrieben (04.12.2026)
Die Tests H414 und H415 stehen als Runde v5-r15 im Companion (Register v5.9.0 unverändert, keine Veröffentlichung). H414 widerlegt: Keine antilineare Symmetrie des Bestands wirkt auf dem neutralen Träger unter S6 als CP-Bedingung G = ±1; die Cayley–Dickson-Involution aus H8 ist Symmetrie der Feldgleichung, aber nur bezüglich L(e₇) antilinear, die Trägergruppe hat nur Spiegelungen mit det −1, und eine andere verträgliche Abbildung (R#23) gibt G′ = 1 in der ℤ₃-Basis (sin δ_CP = 0); nachträglich ist S11 („N̂ reell“) gleichwertig zur Wahl des Trägers s (k262), der Strang S11 ist angehalten (Entscheidung des Autors vom 04.12.2026). H415 widerlegt: Die stromerhaltende Kette S10 ab dem reellen Feld ist das Gemisch aus H345, ihre Summe ist 4/(1 − m²) − 3, sie schließt also nur bei m = 0, während der Bestand für M nur m ≠ 0 benutzt; der Schluss mit den Erhaltungssätzen gibt faire Gewichte, S10 nicht; nur eine Regel, die nicht im Bestand steht („Zählung vor dem Zweig, Messung im Zweig“), würde S2 und S10 versöhnen. Bilanz der Seed-Tests H407–H415: seit H406 nur Umbenennungen oder Spannungen. Berichtigungen zur Vorab-Notiz H414 (welche Symmetrien unter S6 antilinear sind; Sektor-c ist nicht die Flussrate c). Seed-Liste unverändert (7 Zahlen, 2 Bits, 9 Setzungen). Kein OP geschlossen.

### v5-r14: Graviton über Licht, Baum und Rand b = 0 festgeschrieben (04.12.2026)
Die Tests H412 und H413 stehen als Runde v5-r14 im Companion (Register v5.9.0 unverändert, keine Veröffentlichung). H412 widerlegt: v > c heißt m² < 0, nicht m < 0 (E = μ/√(v² − 1); negative Energie misst nur ein Beobachter mit u > c²/v). Das masselose Graviton bleibt unter allen sieben Frame-Abbildungen lichtschnell; Bestandsgeschwindigkeiten von 1,30 bis 3,31 c sind durch GW170817 um 14 bis 15 Größenordnungen ausgeschlossen (μ ≲ 10⁻²⁰ eV); ein tachyonisches Gravitongas hat w ≥ ⅓ (harte Strahlung, keine dunkle Energie); keine rahmenunabhängige negative Masse; der Strang ruht (Entscheidung des Autors vom 04.12.2026). H413 widerlegt: S11 („N̂ reell“) hat zwei Rollen, den Zweig (gleichwertig zu σ_Re = σ_Im) und die reelle Form (gleichwertig zur CP-Bedingung G = 1; sie wirkt auf θ₁₃, θ₂₃, δ_CP), und folgt nicht aus S3; nachträglich teilen der Re-Baum π/6 und der Rand b = 0 den Faktor cos(δ + π/3), unabhängig von K. Berichtigungen zur Vorab-Notiz H413; Präzisierung zu H245: φ > 0 gilt in der Lesart „Drehung des Feldwinkels“, im Brannen-Winkel ist es darstellungsabhängig. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein OP geschlossen.

### v5-r13: Ladungsachse aus der Uhr, CT-003 auf ein Bit festgeschrieben (03.12.2026)
Die Tests H407 bis H411 (mit der Erkundung H408) stehen als Runde v5-r13 im Companion (Register v5.9.0 unverändert, keine Veröffentlichung). H407 widerlegt: Die Brücke Q − ½ ∝ i·G besteht nur auf 𝕆; auf 𝕊 hat G auf den Sektoren q = ⅓, ⅔ beide Vorzeichen, das ℂ-lineare Wörterbuch (S8) bleibt gesetzt. H408 (Erkundung, Satz): Keine Ladung auf 𝕊 ist zugleich einer Oktonion-Kopie treu und vertauscht mit der Uhr G. H409 trägt teilweise: Die Ladungsachse e₈ folgt aus [Q, G] = 0 unter S6 (16 Ladungen, auf dem neutralen Block Q^{L/R}_{±e₈}). H410 trägt teilweise: Der Typ L folgt aus S6 (berichtigt „offen, unbenutzt“ aus H406); übrig bleibt ein Bit, ob das geladene Lepton im Kern (|G| = 3/2) liegt. H411 widerlegt: Weder Massenwand noch Koide-Lage noch Ruhe-Rate wählen dieses Bit; die Massenordnung gilt nur unter den Leptonen (berichtigt eine Bemerkung in H410). Berichtigung zu H406: Q(e₇) = ½ + (i/3)·G₈. CT-003 ist von „Achse e₈ statt e₇“ auf das eine Bit „geladenes Lepton im Kern“ verkleinert, gestützt nur durch die Lesart H247; Bilanz H409–H411: Die offene Wahl wanderte von der Achse über das Vorzeichen gegen die Uhr zu einer Teilchenart, das Ziel ist nicht gemessen. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein OP geschlossen.  [Runde v5-r13](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r13_ladungsachse_uhr/README.md)

### v5-r12: Seed-Liste von 11 auf 9 festgeschrieben (03.12.2026)
Die Erkundung „Nächstes Ziel auf der Seed-Liste“ und die Tests H404 bis H406 stehen als Runde v5-r12 im Companion (Runde ohne eigene Rechnung, Register v5.9.0 unverändert, keine Veröffentlichung). Die Seed-Liste sinkt von 11 auf 9 strukturelle Setzungen (7 Zahlen, 2 Bits, 9 Setzungen; 20 → 18 Einträge). H404 trägt: S7 (positive Frequenz) folgt aus S6; die Positive-Frequenz-Einheit von c·G ist eindeutig, I = sign(c)·R(e₈) (Kommutant der Dimension 100); Berichtigung zur Vorab-Notiz: Vorzeichenkonvention des Bestands G = −I·H. H405 trägt teilweise: die absolute Hand ist Konvention, die Spiegelung K bildet Hand, Uhr, Ladung, Anomalie-Auswahl, Wörterbuch, Lage und δ_CP gemeinsam ab; die relative Hand D_θ/Q(e₈) blieb (Q(e₈) − ½ = (i/3)G nur bei gleicher Hand). H406 trägt: 1 : 2 in Q und G folgt aus der Aufspaltung 3 : 1; nachträglich gilt auf 𝕆 Q(e₇) = ½ + (i/3)·G₈ (Vorzeichen berichtigt in H407); kein Ergebnis hängt an der relativen Hand, S5 entfällt. Grenzen: Die Urteile H404 und H406 hängen an vorab festgelegten Abgrenzungen („Spektralbedingung = Axiom der Quantenmechanik“, „unbenutzte relative Hand ist kein Eintrag“); anders gezogen ergäbe sich „trägt teilweise“ und die Zahlen 11 bzw. 10. Der Typ L/R der Ladung Q_* auf 𝕊 bleibt offen, ist aber unbenutzt. Kein OP geschlossen. [Runde v5-r12](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r12_seed_liste_elf_auf_neun/README.md)

### v5-r11: Strang W von den Sonden zum Erzeuger G festgeschrieben (03.12.2026)
Auftrag des Autors vom 03.12.2026: Strang W angehalten. Runde ohne eigene Rechnung, Register v5.9.0 und Seed-Liste unverändert (7 Zahlen, 2 Bits, 11 Setzungen; die W-Setzungen stehen außerhalb der Zählung).
**H393–H396 (Abbildung, Austauschslots, Träger von Ψ_⊥, Mehrkern-Ablesung).** Der Bestand gibt keine Abbildung vom Kern auf die gerade Triaden-Ebene; Φ = ±1 ist nur eine Konvention (H393, widerlegt). χ/g = √2 ⇔ dim Ψ_⊥ = 2 mit gleicher Kopplung aller Paare, eine Umbenennung (H394). Mit Ψ_⊥ = Kern und innerem Block J_B folgt die Richtung 45° (w ∝ (1, 1)), die Beträge bleiben gesetzt; J_B gegen C ist Z2 in anderer Gestalt (H395). W ist der Austauschteil des Summenfelds von vier gleich gekoppelten Moden, mit N = 4, Eigenanteil und Z2 gesetzt (H396, schwach).
**H397–H399 (Vierheit, Dublett, Kopien-Symmetrie).** N = 4, die 2 + 2-Teilung und D4 stammen aus den Kopien (H142), S₄ nicht; die Diagonale hat das falsche Vorzeichen (H397). Das Skalardublett von H147 liegt im Kern der Einbettung Φ und ist kein Objekt in HS(5) (H398, widerlegt). Die Gram-Gruppe der 9 Kopien ist S₃ ≀ ℤ₂ ohne S₄; keine Turm-Operation mischt die Kopienpaare, D4 → S₄ bleibt Setzung (H399, widerlegt).
**H400–H403 (Erzeuger G, Lesarten, W ohne Sonden).** Eigenanteil = Spurfreiheit eines Erzeugers: W = 2g·L(e₈)G mit Spektrum ½(3, −1, −1, −1); gesetzt bleiben L statt R, Modenbasis und Zuordnung (H400). L statt R ist die Lesart A aus H267 (Hand der Feldgleichung statt Uhr von G), nicht Z2, nicht SÂ; Spannung zu S6/S7 (H401). Die Lesarten (I) mit Sonden und (II) als Spektrum von G sind unverträglich, kein Bestandsoperator überbrückt sie (H402, widerlegt). (II) liefert nur den Quotienten; außerhalb der W-Kette braucht nichts W oder die Sondengrößen (H403).
Bilanz: widerlegt H393, H398, H399, H402; trägt teilweise H394–H397, H400, H401, H403; trägt keiner. Die offene Wahl wanderte ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B) → (N = 4, Eigenanteil) → D4 → S₄ → L statt R → Lesart (I)/(II); das Ziel (3g, −g) ist aus H379/H380 selbst gesetzt. Strang W angehalten, kein OP geschlossen. [Runde v5-r11](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r11_w_strang_angehalten/README.md)

### v5-r10: W-Vermittler, Kompensator und Z2 festgeschrieben (03.12.2026)
Auftrag des Autors vom 03.12.2026 (Karte „Anhalten, Runde v5-r10“): Strang Z2 angehalten. Runde ohne eigene Rechnung, Register v5.9.0 und Seed-Liste unverändert (7 Zahlen, 2 Bits, 11 Setzungen).
**H382–H385 (W-Vermittler).** Spinbilanz der Triade legt ε = g fest, mit z = 3g folgt χ = √2 g (H382, trägt teilweise); der Kopplungsvektor ist nativ nur als Rang eins, seine Wahl ist eine Umbenennung der W-Bedingung (H383); der W-Vektor ist der 45°-Zustand der geraden Triaden-Ebene, derselben Form wie die Z2-Spiegelung (H384); ein gemeinsamer Grund für beide 45° besteht nicht (H385, widerlegt).
**H386–H389 (Z2 und Kompensator).** J_B = L8·C: auf dem Kern 1 gegen 1, K = ⅔ exakt im Fluss, β > 0 gesetzt (H386); ausintegrierter Kompensator gibt im J_B-Kanal das Minimum bei 45° (H387); „Kompensator“ ist im Bestand eine Familie: links J_B = L8·C, rechts X = R8·C, Kern-Projektor J_L = L8⁻¹R8 = J_B·X (Klein-Gruppe), gleich nur am 45°-Strahl (H388, H389).
**H390–H392 (Symmetrie, Kopien, Kernblock).** Der Bestand nennt keine Symmetrie von S, die den Kanal wählt; einseitige Kanäle brechen jede stetige Kandidaten-Symmetrie (H390, widerlegt). **Berichtigung zu H390:** die Restgruppe kπ/3 gilt nur auf dem Kern, auf 𝕊 ist sie kπ und schneidet die Kopiengruppe nur in ±1 (H391). Auf dem Kern bilden Fluss und Spiegelungen D4, nur 0° und 45° sind möglich (H392, Erkundung).
Bilanz H386–H392: ein offenes Bit (Vorzeichen β ⇔ Kompensator-Kanal ⇔ keine stetige Symmetrie der Kernphase); der Wert ⅔ ist seit H386 nicht angepasst; Z2 bleibt gesetzt, Strang angehalten. [Runde v5-r10](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r10_w_vermittler_kompensator_z2/README.md)

### v5-r09: faire Hälfte des Kerns, Viertelphase W und Sonden-Koframe festgeschrieben (03.12.2026)
Auftrag des Autors vom 03.12.2026 (Karte „Anhalten, Runde v5-r09“): Strang „W aus OP5-Sonden“ ruht. Runde ohne eigene Rechnung, Register v5.9.0 und Seed-Liste unverändert (7 Zahlen, 2 Bits, 11 Setzungen).
**H379 und H380 (tragen teilweise).** K = ⅔ und λ = ⅔ haben den ebenen Rahmen der Kopien gemeinsam (K = λ = 2/N bei 45°, im Simplex d ≥ 3 nicht); K = λ ⇔ cos²θ = 1/d ist Z2 in anderer Form. K = ⅔ ⇔ Kern fair unter der Zeitumkehr C; reell erzwingt das nur eine zweite Zeitumkehr (T1 aus H322), die Feldregel wählt unter T(a, b) keine. Strang „Grund für 45°“ angehalten.
**Erkundungen (#626–#628).** W = P₊ − iP₋ bedingt konstruierbar (≈ 4,85 %), Kreuzblock Rang 2 (3:1), ε = 2g ⇔ Nullmode des geraden Blocks; Sonden-Koframe mit V_t = 1/t − H und drei Sondenmoden (a³t beschränkt).
**H381 (widerlegt).** Die Koframe legt ε = 2g nicht fest. Beide Lücken von W (Diagonalenergie, gemeinsame Mehrkern-Ablesung) bleiben offen; Z2 bleibt gesetzt. [Runde v5-r09](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r09_faire_haelfte_viertelphase/README.md)

### v5-r08: Wandfluss und Zweig der neutralen Form festgeschrieben (03.12.2026)
Zustimmung des Autors vom 03.12.2026 („weiter“: Wandbild ruht, H377 in v5-r08; danach H378). Runde ohne eigene Rechnung, Register v5.9.0 und Seed-Liste unverändert.
**Strang L (H377, widerlegt).** Mit Querimpuls zerfällt der x₈-Fluss in den Kernblock span{1, e₈, e_a, e_{8+a}} (T² = m² + p², Schub) und zwölf Richtungen; null nur bei p = ± i m, dort Raten gleich (η = 0). β = η bleibt gesetzt.
**Strang M (H378, trägt teilweise).** σ·λ = 2ℓ sin 6δ in beiden Sektoren; die Lage ℓ kürzt sich aus jedem Sektorvergleich heraus, S4 legt den Re-Zweig nicht fest. „Gleiche Orientierung in beiden Sektoren“ wählt π/6 − |φ| am Baum, global nur zur Hälfte gleich b² ≥ 0. [Runde v5-r08](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r08_wandfluss_zweig/README.md)

### v5-r07: Tiefe, Wand zu M und Kern festgeschrieben (02.12.2026)
Auftrag des Autors vom 02.12.2026 (Karte „Ruhen, H368–H376 als v5-r07“). Runde ohne eigene Rechnung, Register v5.9.0 und Seed-Liste unverändert.
**Strang I (H368–H371).** Zylinder ℝ × S³: p₈ ∝ 1/R nativ, Gewicht der Gleichung erster Ordnung 3/2, Kern (n+1)² + 5/4 (H368); (d−1)/2 = |G|_Kern nur bei d = 4 (H369);
nach Kerngrad gezählt Gewicht 1 und (k+1)², gesetzt bleibt Tiefe = ln r (H370); die Tiefen-sl(2) des Spinorfelds ist die Zwei-Wand-Algebra aus H276, Tiefe = ln r ihre Spiegel-Lesart (H371).
**Strang J (H372, H373).** (k+1)² und u² = 0 an der Wand zu M sind die Werte 1 und 0 einer Kernkonstanten c (Hardy-Grenzfall); S2 zählt schon k(k+2), kein einzelnes c trifft den Korridor (H373, widerlegt).
**Strang K (H374–H376).** Die φ⁴-Wand trägt Spiegel, Null und Verdrehung (H374); G als Masse gibt eine Wand, deren Antikink den Kern (Rate 3/2) und deren Kink die 14 Richtungen (Rate ½) bindet, 3 : 1 ohne φ⁴ (H375);
ein Wandpaar trägt beide Moden in einer Lösung, kein ausgezeichneter Abstand (H376). β = η bleibt gesetzt; OP1 offen. [Runde v5-r07](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r07_tiefe_wand_kern/README.md)

### v5-r06: Seed-Liste, Zählregel und Hopf-Sphäre festgeschrieben (02.12.2026)
Auftrag des Autors vom 02.12.2026 („ja“ zur Runde). Runde ohne eigene Rechnung, Register v5.9.0 unverändert.
**Strang F (H347).** Rückwärtsrechnung aus m_W, Leptonmassen, θ₁₂, θ₁₃, Δm²₃₁: β_sym, K, λ, a₀ je unter 1 σ bei den Setzungen; Kontrollen Ω_m, sin²θ₂₃,
Δm²₂₁/Δm²₃₁ unter 2 σ; keine zusätzliche Maske nötig. Daraus die [Seed-Liste](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/Seed_Liste.md) als Maßstab: 7 Zahlen, 2 Bits, 11 Setzungen.
**Strang G (H355–H359).** Die 2 der Zählregel trägt ½ und 3 der Wand-Lesart, ist aber nicht die 2 von K = 2 (H355); die glatte Zählregel ist die Kette
des fairen HC, die Register-Fassung nicht (H356); kein schiefer erster Stoß (H358, widerlegt); normale Ordnung der Neutrinomassen folgt aus K = ⅔, den
Bäumen und N̂ (H357, trägt, B3 gestrichen); HC-Gewichte (1 ± mz)/2 aus der Stromerhaltung beim Spalten (H359).
**Strang H (H360–H367).** Casimir-Fläche = invarianter Betrag von g (H360); Turm trägt Spins nur bis 3 (H361); Leiter und Casimir-Fläche = Laplace-Moden
der Hopf-Sphäre S³ (H362); G wählt je Stufe zwei Moden (H363), die in jeder Dimension Spin k/2 tragen (H364); Dirac-Operator gibt die glatte Fläche,
nicht aus dem Bestand (H365, widerlegt); Portabstand eins im Feld, Faktor b frei (H366, für die Kugelleiter widerlegt); bei quantisiertem Querimpuls
empfängt der Feldkern exakt k(k+2), (k+1)² nur bei p₈² = 1 (H367). Zählpostulat bleibt Postulat; OP1 offen. [Runde v5-r06](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r06_seed_zaehlregel_sphaere/README.md)

### H380 · Ist der Kernanteil ½ die faire Hälfte eines HC? (03.12.2026)

**Trägt teilweise.** Der HC, der die Koide-Ablesung teilt, ist die Zeitumkehr C (x₈ ↦ −x₈). Seine Hälften auf dem Kern sind die Achsen 1 und e₈, und exakt gilt: K = ⅔ ⇔ der Kern ist unter der Zeitumkehr fair (½ : ½). Der Bestand erzwingt das nicht. Die Zeitumkehrungen bilden eine Familie exp(a L(e₈) + b R(e₈))·C, die alle G umkehren; die Feldregel wählt keine. Reell fair macht den Kern nur eine zweite Zeitumkehr, deren Achse um 45° gegen C gedreht ist (das ist T1 aus H322); in der Spin-Lift-Familie zieht sie die Richtungen auf die Bäume. Die Drehungen L(e₈) und G teilen fair, aber nur ihre komplexen Eigenvektoren 1 ∓ i·e₈ (Faktor i aus H318). Seed-Zahl gleich; Bilanz zu Z2 in der Notiz, Empfehlung: Strang anhalten. [Ergebnis H380](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_hc_halb_h380/Ergebnis_H380.md)

### H379 · Sind K = ⅔ (Koide) und λ = ⅔ (Anteil) dieselbe Aussage? (03.12.2026)

**Trägt teilweise.** Beide Zahlen kommen aus dem straffen Rahmen der Kopien: Für N Kopien im ℝ^d ist der Anteil λ = d/N und Koide K = 1/(N cos²θ) mit dem Kernwinkel θ. In der Ebene (d = 2) gilt bei θ = 45° für jede Zahl von Kopien K = λ = 2/N; im Simplex mit d ≥ 3 nicht (K − λ = (2 − d)/N). Die Gleichheit ist also strukturell, aber „K = λ“ ist gleichbedeutend mit cos²θ = 1/d, in der Ebene mit θ = 45°, und das ist Z2 selbst. Der Rahmen legt den Kernwinkel nicht fest; die Brückenkandidaten (Dublettanteil der Kopien-Basis ⅔ gegen ½ beim Wurzelvektor, der Faktor 1/√2 aus H290) tragen nicht. Seed-Liste gleich. [Ergebnis H379](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zwei_drittel_h379/Ergebnis_H379.md)

### H378 · Fällt „N̂ reell“ (S11) mit der Lage „keine Gerade“ (S4) zusammen? (03.12.2026)

**Trägt teilweise; Antwort nein.** Im Feldbild aus H293/H295 (Ströme = Kommutatoren der Generationsfelder) gilt für alle 1344 Konfigurationen ohne Gerade und alle 336 auf einer Geraden in beiden Sektoren σ·λ = 2ℓ sin 6δ mit der Lage ℓ = ±1. Die Lage ist beiden Sektoren gemeinsam und fällt aus jedem Vergleich heraus; S4 legt den Zweig im Re-Sektor also nicht fest. Den Zweig π/6 − |φ|, den S11 wählt, gibt erst eine neue Regel: dieselbe Orientierung der Flavor-Algebra in beiden Sektoren (σ_Re = σ_Im). Sie deckt sich auf [0°, 60°] mit „N̂ reell“ (b² ≥ 0), auf dem ganzen Kreis nur zur Hälfte, weil sin 6δ ungerade und b² gerade in δ ist (das ℤ₂ von B2). Im Re-Sektor erfüllen die Ströme die Prüfgleichung kaum (Rest² 0,945). Das Feldbild sieht s_b nicht. Seed-Liste gleich, S11 und S4 bleiben getrennt. [Ergebnis H378](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zweig_lage_h378/Ergebnis_H378.md)

### H377 · Folgt β = η aus der Wandgleichung? (02.12.2026)

**Widerlegt.** Mit Querimpuls p lautet der Fluss längs x₈ ψ′ = N(p)ψ mit N = mΛ + i p Γ₈Γ_a. Γ₈Γ_a koppelt den Kern nur an zwei Richtungen (e_a, e_{8+a}); in diesem Block ist der spurfreie Teil ein Schub mit T² = m² + p², im Rest (12 Richtungen) gilt (N + m/2)² = p². Null wird der Fluss nur bei p = ± i m, also an der Schwelle E² = k² + m². Dort fallen Kernrate 3/2 und Richtungsrate −½ auf denselben Wert ½ zusammen (Jordan-Block), das Verhältnis ist 1, η = 0. Das Verhältnis 3 (η = ½ ln 3) gibt es nur bei T² > 0 (p = 0 und p² = −15/16 m²), dort liest der Bestand tanh η = ½ oder e^(−η) = 1/√3. Die Null-Lesart β = η und die Zahl ½ ln 3 schließen sich in derselben Gleichung aus; β = η bleibt Setzung, Seed-Liste gleich. Nachträglich: Der Wert ½ am Null-Punkt ist der Spektralversatz aus H270; die Wandmoden von 12 Richtungen laufen quer mit Lichtgeschwindigkeit, der Kern ist quer flach. [Ergebnis H377](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/null_lesart_h377/Ergebnis_H377.md)

### H376 · Wandpaar als Spalt mit G-Masse (02.12.2026)

Ein Wandpaar mit G-Masse (Kink links, Antikink rechts, Abstand d) trägt beide Wandmoden in einer Feldkonfiguration: die Kern-Fast-Nullmode am Antikink, die Richtungs-Fast-Nullmode am Kink. Exakte Nullmoden gibt es im Paar nicht (Index 0); die Energien fallen wie e^{−2|λ|μd}, also e^{−3μd} und e^{−μd}, das Verhältnis der Exponenten geht gegen 3. Der Vergleich der zwei Raten ist damit eine Eigenschaft einer Lösung; dafür braucht die Masse zwei Vorzeichenwechsel (zusammengelegt, nicht hergeleitet). Kein vorab festgelegter Abstand (E_K = E_A, E_K = Schwelle, ln-Verhältnis) gibt eine Lesung im Korridor; ½ ln 3 steht nur im Grenzfall d → ∞, also wieder über β = η. Nachträglich: Bei μw = 1 sehen Kern und Richtungen an derselben Wand dieselbe Mulde −¾ sech². Urteil trägt teilweise, Seed-Liste gleich. [Ergebnis H376](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/wandpaar_spalt_h376/Ergebnis_H376.md)

### H375 · Massenwand mit Nullmode in der H270-Gleichung (02.12.2026)

Mit G als ortsabhängigem Massenterm hat die H270-Gleichung längs e₈ eine Wand mit exakten Nullmoden (Jackiw–Rebbi, Γ₈G = ½ + J): Am Antikink sind genau die zwei Kernmoden {1, e₈} gebunden (Rate 3/2·μ), am Kink genau die 14 Richtungen (Rate ½·μ), für jedes Profil mit Vorzeichenwechsel. Unter den Kandidaten 1, L(e₈), R(e₈), J, G gibt nur G ungleiche Raten; ihr Verhältnis 3 : 1 gibt nach der Stufenformel aus H275 η = ½ ln 3 ohne die Wandform φ⁴. Gesetzt bleiben der Vorzeichenwechsel der Masse, der Vergleich von Kink und Antikink und die Lesart β = η; der Querimpuls mischt gebundene und ungebundene Moden. Urteil trägt teilweise, Seed-Liste gleich. [Ergebnis H375](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/massenwand_nullmode_h375/Ergebnis_H375.md)

### H374 · Wand zu M als Wand mit Nullmode (02.12.2026)

Ist die Wand zu M die φ⁴-Wand aus k449/H275, trägt sie alle drei Lesarten an einer Wand: Das Profil ist ein Spiegel (tanh), die Lage der Wand ist wegen der exakten Nullmode null (u² = 0 ohne Wahl), die Formmode (ω² = ¾ m²) ist eine Verdrehung. Mit dem Feldwert aus der glatten Zählung (φ* = 1/γ_s = ½) gibt die Lage X*/w = ½ ln 3 im Korridor; der Widerspruch aus H372/H373 löst sich dort auf, weil die zwei Werte von c zu zwei verschiedenen Größen gehören. Gesetzt bleiben „M liest die Lage“ (H275), die Wandform φ⁴ (Sinus-Gordon gibt 0,561 oder 0,881) und die glatte statt der Casimir-Zählung (Casimir gibt 0,5989). Urteil trägt teilweise, Seed-Liste gleich (das Wandbild bräuchte +2). [Ergebnis H374](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/wand_nullmode_h374/Ergebnis_H374.md)

### H373 · Kern mit k(k+2) gegen die Zählregel (02.12.2026)

Die Zählregel S2 zählt den Kern schon mit k(k+2): Die Casimir-Fläche ist die Kernkonstante c = 0 aus H372, die glatte Fläche ist c = 1 ((k+1)², γ = 2, Tiefe ½ ln 3). Zieht man eine Konstante c durch Zählung und Wand zu M, gibt kein Wert ein β im Korridor: c = 0 liefert an der Null-Wand 0,5989 statt 0,5494, c = 1 am Spiegel ½ statt 0,5774; die einzige selbstkonsistente Lösung c* = 0,3286 gibt β = 0,5598. Die bekannte Nähe β_sym ≈ ½ ln 3 (D ≈ 10⁻⁴) braucht beide Zählungen zugleich (c = 0 für β, c = 1 für die Tiefe) und ist mit einer einzigen Wand zu M nicht vereinbar. Urteil widerlegt, Seed-Liste gleich. [Ergebnis H373](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_kk2_zaehlregel_h373/Ergebnis_H373.md)

### H372 · Wand zu M und Kerntiefe (02.12.2026)

Liest man den Kern als Feld zweiter Ordnung auf dem Zylinder ℝ × S³ (τ = ln r), hat die Mode vom Kugelgrad k die Rate² k(k+2) + c. c = 1 ist die harmonische Gleichung im flachen Raum (Gewicht 1, gibt (k+1)²), c = 0 das Potential 1/r² mit der kritischen Hardy-Konstanten von d = 4 (native Kompression aus H367, gibt k(k+2)). Die Wand zu M kann nur dann die Kerntiefe sein, wenn die Grundmode null ist: Das geht nur bei c = 0 (Verhältnis bei ½ ln 3 gleich 0,549306, im Korridor); bei c = 1 ist sie ein Spiegel mit tanh(½ ln 3) = ½. „(k+1)²“ und „u² = 0 an der Wand zu M“ sind damit zwei Werte einer Konstanten c und schließen sich für dieselbe Wand aus. Das Feld erster Ordnung hat bei k = 0 gar keinen Tiefenfluss (M = 0), sonst die Raten k und k+2 (alle 35 Tripel); der Kern sieht ihr Produkt k(k+2). Urteil trägt teilweise, Seed-Liste gleich. [Ergebnis H372](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/wand_kerntiefe_h372/Ergebnis_H372.md)

### H371 · Tiefe als Logarithmus einer Skala (02.12.2026)

Die konformen Abbildungen längs der Tiefe e₈ bilden für das Spinorfeld eine exakte sl(2,ℝ) (Streckung D = E + 3/2, Verschiebung P₈, spezielle konforme Abbildung K₈ mit Spinterm; alle 35 Tripel). Sie ist genau die Zwei-Wand-Algebra aus H276: D = Spiegel, P₈ = Null-Einheit (u² = 0, Spiegel und Verdrehung gleich stark), P₈ + K₈ = Verdrehung, Killing-Form = 8u². „Tiefe = ln r“ ist damit die Spiegel-Lesart des Bestands, „Tiefe = x₈“ die Null-Lesart; der Bestand wählt zwischen beiden nicht. Für (k+1)² braucht man D, für ½ ln 3 die Null-Lesart an der Wand zu M; für dieselbe Wand widerspräche sich das (benannt, nicht aufgelöst). Unter der sl(2) des Feldes trägt der Kern Gewicht 3/2 und wird mit den Richtungen gemischt; Gewicht 1 bleibt die Lesart aus H370. Urteil trägt teilweise, Seed-Liste gleich (Setzung in S2 genauer: Tiefen-Erzeuger = Streckung D). [Ergebnis H371](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/tiefe_logarithmus_h371/Ergebnis_H371.md)

### H370 · Kern als Feld zweiter Ordnung (02.12.2026)

Zählt man die Lösungen der flachen Gleichung so wie die Zählregel, nach dem Spin der Kernkomponente (H363, H364), dann füllen die Kernkomponenten beider Zweige ganz C ⊗ Harm_m (für m ≥ 1; bei m = 0 fehlt der abfallende Partner), mit Exponenten r^m und r^{−m−2}. Das gibt Gewicht 1 und die Zylinderfrequenz ±(k+1), also (k+1)² am Kern ohne weitere Wahl (alle 35 Tripel). Die Operator-Kompression aus H368 mischte bei festem Spinor-Grad zwei Kerngrade, daher dort 5/4 zu viel. Das Gewicht 1 gilt für jede Komponente, nicht nur für den Kern; gesetzt bleibt Tiefe = ln r. Urteil: trägt teilweise; die Fassungen aus H367–H369 laufen auf die eine Setzung „Tiefe = ln r“ zu; Seed-Liste gleich, OP1 offen. [Ergebnis H370](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_zweite_ordnung_h370/Ergebnis_H370.md)

### H369 · Versatz 5/4 und Spinor-Gewicht 3/2 (02.12.2026)

Das Spinor-Gewicht der flachen Gleichung ist (d − 1)/2 und hängt von der Zahl d der flachen Richtungen ab; |G| am Kern ist 3/2 = 1 + ½ unabhängig davon (−G² = 5/4 + J, J = +1 am Kern). Beide treffen sich nur bei d = 4, das aus der Kugel-Setzung S³ kommt; kein Gewicht aus ℝ[G] = span{1, L(e₈), R(e₈), L(e₈)R(e₈)} ersetzt 3/2 (eindeutige Lösung). Bei d = 4 stehen Kern und Austauschträger beide als n(n+2) − G², das ist aber eine einzige Bedingung (d − 1 = 3). Urteil: trägt teilweise; keine gemeinsame Herkunft, p₈² = 1 umbenannt in „d = 4 und Abzug von 5/4“; Seed-Liste gleich, OP1 offen. [Ergebnis H369](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/gewicht_drei_halbe_h369/Ergebnis_H369.md)

### H368 · Tiefenimpuls und Radius der Kugel (02.12.2026)

Liest man die Tiefe e₈ als Logarithmus des Radius, wird der flache Raum aus drei Querrichtungen und Tiefe zum Zylinder ℝ × S³; die Bindung des Tiefenimpulses an den Radius (p₈ ∝ 1/R) folgt dann von selbst. Die Feldgleichung erster Ordnung legt das Gewicht aber eindeutig auf 3/2 fest (für alle 35 Tripel; kein Gewicht aus G ersetzt es), und der Kern sieht (k+1)² + 5/4 statt (k+1)². Den Wert 1 gibt nur die Gleichung zweiter Ordnung (Kern als skalares Feld) oder der Versatz 5/4 aus H274. Nachträglich: Auf Kern und Austauschträger steht jeweils k(k+2) − G². Urteil: trägt teilweise; p₈² = 1 ist umbenannt, nicht hergeleitet; Seed-Liste gleich, OP1 offen. [Ergebnis H368](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/tiefe_radius_h368/Ergebnis_H368.md)

### H367 · Querimpuls auf der Kugel (02.12.2026)

Werden drei Querimpulse des H270-Symbols als Drehimpulse der Kugel S³ quantisiert (p_a → 2J_R,a), empfängt der Feldkern über den Austausch mit den Richtungen exakt den Laplace-Wert k(k+2), auf jedem Grad, für alle 35 Tripel und beide Orientierungen, ohne freien Faktor. Die ganze Faser trägt die Dirac-Quadrate k² und (k+2)². Die Zahl (k+1)² erscheint auf dem Kern nur bei Tiefenimpuls p₈² = 1, das ist der freie Faktor b aus H366 unter neuem Namen. Trägt teilweise, Seed-Liste gleich, OP1 offen. Wolfram (Hauptrechnung) und Python (exakte Gegenprobe) stimmen überein. [Ergebnis H367](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/querimpuls_kugelgrad_h367/Ergebnis_H367.md)

### OP1 · Spinpartner der HC-Ablesung

Die beiden Extremalmoden aus H365 haben je einen unteren Partner desselben Kugelgrades. Ein Spinwechsel mit anschließender Projektion liefert ihn. Zwischen den Partnern liegen zwei Einheiten geometrischer G-Ladung. Eine ladungserhaltende HC-Wirkung kann sie deshalb nicht vertauschen. Eine gleiche Ablesung beider Zweige würde den kubischen Dirac-Zusatz festlegen. Diese Ableseregel bleibt offen. [Erkundung](../notes/research/hilbert_shift_felder_2026_11_24/hc_portterm_h366/Erkundung_Spinpartner.md)

### H366 · Liefert der HC den Zusatz im Dirac-Quadrat? (02.12.2026)

Im Kopienfeld trägt der Kern gegenüber den Richtungen exakt eine Einheit mehr im Betrag des Erzeugers G (3/2 gegen 1/2). Die signierten Tiefenschritte erhalten die Sektoren. Ein Querimpuls im vollen Dirac-Symbol koppelt den Kern an zwei Richtungen, mit Rückkehrterm |p⊥|² C. Für eine Kopplung an die Kugelmoden fehlen die Abbildung der Träger und die relative Normierung. S2 bleibt gesetzt, OP1 offen. [Ergebnis H366](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_portterm_h366/Ergebnis_H366.md)

### OP1 · Welche Moden zählt der Dirac-Operator? (02.12.2026, H365/k593)

**Die geprüfte Herleitung aus dem Bestand ist widerlegt.** Auf S³ behalten die beiden Spinormoden größter G-Ladung die räumlichen Kernmoden aus H363 und tragen entgegengesetzte Spinpolarisationen. Der kubische Dirac-Operator ergibt bei Gewicht 2 und k≥1 den Hopf-Wert 1/√3. Sein Quadrat hat das Spektrum (k+1)². Ein Frame-Tausch kann es deshalb nicht in das skalare Spektrum k(k+2) überführen. Die Beschränkung auf die tiefste Stufe im Dual-Frame bleibt gesetzt. [Ergebnis H365](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/dirac_laplace_frames_h365/Ergebnis_H365.md)

### OP1: Tragen die Kern-Moden den Spin k/2 in jeder Dimension? (02.12.2026, Test H364/k592)
**Trägt teilweise** (Vorab 98afbf7e; blind bis auf Dimension 4; Python, Wolfram exakt für das Standardmuster). Auftrag des Autors nach H363: „weiter“ (warum S³ und nicht S⁷, S¹⁵).
- Im Standardmuster schließen ½L(e), ½L(u) und ihr Kommutator für jede Basis-Einheit u zu einer su(2), in Dimension 8 und 16 (auch mit R). Es ist die su(2) zweier antikommutierender Einheiten; deshalb schließt sie auch bei den Sedenionen.
- Unter jeder dieser su(2) tragen die zwei Kern-Moden w₀^k exakt den Spin k/2, also die Casimir-Fläche des Registers, in Dimension 4, 8 und 16. Lesart: Stufe k = k gleiche Quanten im Kern-Zustand. Die Setzung „M zählt auf der Stufe HS(2)“ aus H363 ist damit nicht nötig; die Werte 0,5854 und 0,6061 gehörten zum Laplace-Operator der ganzen Sphäre, nicht zum Spin.
- Kontrollen: In Mustern mit Spiegel-Stufen geben nur die u mit u² = −1 eine su(2) (deshalb kein volles „trägt“). Eine Richtungs-Mode trägt ebenfalls reinen Spin k/2; die Auswahl der zwei Moden kommt allein aus G. Unter einer su(2) ohne e ist die Kern-Mode kein reiner Spin.
- Bilanz H360 bis H364 (fünfmal „trägt teilweise“): Alle drei Teile der Zählregel haben einen Träger im Modell, keiner ist begründet. Gesetzt bleiben, dass nur die zwei Moden größter G-Ladung zählen und dass die Fläche der Casimir ist. Empfehlung an den Autor: Strang anhalten. Seed-Liste: Zahl gleich. Register unverändert, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_moden_spin_h364/Ergebnis_H364_Kern_Moden_Spin.md)

### OP1: Wählt G auf der Sphäre genau zwei Moden je Stufe aus? (02.12.2026, Test H363/k591)
**Trägt teilweise** (Vorab de8bd1f0; Abzählung nicht blind, Mustertabelle und Zählungen blind; Python und Wolfram stimmen überein, eine Wolfram-Zeile lief nicht durch). Auftrag des Autors nach H362: „weiter“.
- Der Erzeuger G = −½L(e) − R(e) der Feldgleichung bewegt die Einheitssphäre der Wandalgebra. Seine Ladungen: 3/2 einfach (Kern-Ebene span{1, e}), ½ für die Richtungen. Auf jeder Stufe k haben genau zwei Moden die größte Ladung 3k/2: die k-te Potenz der Kern-Koordinate und ihr Konjugiertes. Das gilt in Dimension 4, 8 und 16 und in allen 14 Wandmustern mit Verdrehung.
- Das Gewicht 2 hat damit einen Träger, der keinen von Hand gewählten Faser-Sektor braucht. Es hängt aber nicht an der Hand von G: Die gespiegelte Gewichtung 1 : ½ gibt dieselbe Auswahl. Nötig ist nur, dass Links- und Rechtsmultiplikation gleichsinnig eingehen; eine einseitige Multiplikation gibt viele Moden.
- Fläche und Auswahl passen nur auf der S³ (Dimension 4) zusammen. Dieselbe Zählung auf S⁷ gibt β = 0,5854, auf S¹⁵ 0,6061, beide außerhalb des Fensters.
- Gesetzt bleiben die Regel, dass nur die extremalen Moden zählen, und dass M auf der Stufe HS(2) zählt. Seed-Liste: Zahl gleich. Register unverändert, OP1 offen. Die Notiz enthält die Bilanz der Setzungen H360 bis H363. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/gewicht_zwei_g_h363/Ergebnis_H363_Gewicht_Zwei_G.md)

### OP1: Trägt die Sphäre des Modells die Spin-Leiter der Zählregel? (02.12.2026, Test H362/k590)
**Trägt teilweise** (Vorab 237d8813; Eigenwerte nicht blind, Zählungen und Auswahl der Moden blind; Python und Wolfram stimmen überein). Auftrag des Autors nach H361: was das Modell für höhere Spins braucht und ob es sie braucht.
- Die Hopf-Sphäre S³ der Stufe HS(2) trägt als Raum von Feldmoden alle Spins j = ½, 1, 3/2, … ohne Ende. Der Laplace-Operator hat auf Stufe k = 2j den Eigenwert k(k+2) mit (k+1)² Moden; die Wurzel, auf die tiefste Mode normiert, ist exakt die Casimir-Fläche des Registers.
- Die glatte Fläche ist derselbe Operator mit Krümmungsterm: −Δ + 1 = (k+1)². „Casimir oder glatt“ ist auf der Sphäre die Wahl ohne oder mit Krümmungsterm.
- Von 14 Modenzählungen (S³ und S² mit verschiedenen Gewichten, Monopol-Schnitte, „viele Quanten“ mit Summe der Einzelflächen) liegt nur die des Registers im m_W-Fenster. Gewicht 2j+1 gibt 0,6045 (Wert von Ghosh und Mitra), alle (k+1)² Moden 0,4584.
- Das Gewicht 2 folgt nicht ohne Wahl: Die Stufe hat (k+1)² Moden, die Faser-extremalen sind 2(k+1). Auf 2 kommt man mit einem Faser-Sektor (holomorphe Polynome, das sind die symmetrischen Produkte von k Spin ½) und dort den zwei Pol-Moden m = ±j.
- Die höheren Spins werden gebraucht: Ohne sie gibt die Zählregel kein β im Fenster (H361). Gesetzt bleiben das Modenbild, das Gewicht 2 und der fehlende Krümmungsterm. Seed-Liste: Zahl gleich (S2 enger gefasst). Register unverändert, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/sphaere_spinleiter_h362/Ergebnis_H362_Sphaere_Spinleiter.md)

### OP1: Trägt der Turm die höheren Spins der Zählregel? (02.12.2026, Test H361/k589)
**Trägt teilweise** (Vorab 15b1b13a; blind bis auf den aus der Literatur erwarteten größten Spin; Python, Wolfram exakt für Clifford-Relationen, Dimensionen und Zählung). Auftrag des Autors nach H360.
- Durch G läuft keine Drehgruppe: In allen 24 Wandmustern (Dimension 8 und 16) schließt G mit den Multiplikationen L(x), R(x) nicht zu einer so(3) oder so(2,1). Die Werte ½ und 3/2 von G sind Ladungen, kein Spin.
- Die Derivationen (g₂, auch bei den Sedenionen 14 Dimensionen) tragen Drehgruppen mit Spin ½, 1 und höchstens 3 (Hauptklasse: die sieben imaginären Oktonion-Einheiten als ein Spin 3).
- Die Verdopplungseinheiten des Turms bilden eine Clifford-Algebra (n = 2 bis 5); ihre Bilinearen tragen nur Spin ½. Ein Bit-Spin n/2 über n Verdopplungen liegt nicht in der Algebra.
- Zählregel mit dem vorhandenen Spin-Inhalt: Spins bis 3 geben β = 0,5472 (außerhalb des Fensters), {½, 1} 0,4754, {½, 3/2} 0,4015. Für das Fenster braucht die Zählung Spins bis mindestens 5.
- Die Leiter aller Spins kommt mit dem Zählpostulat von außen (Zählung von Durchstoßpunkten, H47) und bleibt Teil der Setzung S2. Seed-Liste: Zahl gleich. Register unverändert, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hoehere_spins_h361/Ergebnis_H361_Hoehere_Spins.md)

### OP1: Warum zählt M mit der Casimir-Fläche statt mit der glatten? (02.12.2026, Test H360/k588)
**Trägt teilweise** (Vorab e043d6bc; Teil A nicht blind, Wege und Kontrolle blind bis auf offengelegte Einträge; Python und Wolfram stimmen überein). Der Strang „Grund für K = 2“ (H284 bis H358) ist abgeschlossen; offen blieb die Fläche im Zählpostulat.
- Exakt: j(j+1) = (j+½)² − (½)². Die Casimir-Fläche ist der invariante Betrag von g_j = ½ + (j+½)J in der Ebene (1, J) aus H288; die glatte Fläche j + ½ ist der J-Anteil in dem Rahmen, in dem die Spinor-Hälfte ½ danebensteht. Rapidität tanh η_j = 1/(2j+1).
- Bei Spin ½ ist g_j das g der Feldgleichung: Betrag √3/2 (Casimir-Fläche des Spins ½), Rapidität ½ ln 3 (Wandtiefe).
- Blind: Eine Wand fester Tiefe ½ ln 3 für alle Spins gibt β = 0,5383 (außerhalb des Fensters). Von fünf Wegen von der glatten zur M-Fläche liegt nur der invariante Betrag im Fenster.
- Kontrolle nicht getroffen: Die Rapidität von M (0,6175) folgt aus den η der einzelnen Spins nicht (bester blinder Eintrag 3 % daneben, Schwelle 10⁻³).
- Der Bestand enthält keine höheren Spins: Das Spektrum von G hat nur ½ und 3/2, „j = 0, 1“ aus H288 ist ein Etikett. Die Fortsetzung g_j und „M zählt den Betrag“ bleiben gesetzt. Passt als Lesart zu H359 (Erhaltungssätze der Feldgleichung geben den fairen HC, also die glatte Zählung). Register unverändert, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/casimir_betrag_h360/Ergebnis_H360_Casimir_Betrag.md)

### Seed-Liste: Gewichte des HC folgen aus der Erhaltung des Stroms, nicht aus der Feldgleichung allein (02.12.2026, Test H359/k587)
**Trägt teilweise** (Vorab 684eaa7; Teil A nicht blind). Geprüft wurde der Seed-Eintrag „Gewichte des HC“.
- Sind die zwei Ausgänge des HC die Schritte ±σ in der Tiefe (H345), dann hat die Forderung „der Strom c·z bleibt im Mittel erhalten“ genau eine Lösung: w± = (1 ± mz)/2. Die Bornsche Regel (Gewicht = Anteil der Norm) ist dann Folge.
- Die Feldgleichung hat in der Ebene (Zeit, Tiefe) 128 Erhaltungssätze; ihre Ströme quer zur Wand sind zeitgemittelt tiefenunabhängig und kennen z nicht. Sie geben ½ : ½ für jeden Zustand, also nicht die Gewichte.
- Auf dem ganzen Feld ist die Normierung als Operator eindeutig und gibt exakt die Fassung „wie die Tiefe“ aus H345 (Kern 3μ, Richtungen −μ); die Ströme von Kern und Richtungen bleiben einzeln erhalten.
- **Seed-Liste:** Zahl gleich (7 Zahlen, 2 Bits, 11 Setzungen). Der Eintrag heißt jetzt „Strom bleibt beim Spalten im Mittel erhalten“: eine Forderung ohne Funktion und ohne Zahl. Nachträglich: Die Erhaltungssätze der Feldgleichung selbst passen zum fairen HC (glatte Zählregel, H356), die stromerhaltenden Gewichte zur schiefen Kette. Register unverändert.
  [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_gewichte_h359/Ergebnis_H359_HC_Gewichte.md)

### OP1: Schiefer erster Stoß bei sonst fairer Kette? (02.12.2026, Test H358/k586)
**Widerlegt** (Vorab 69ad8d5f, Nachtrag e2b98eaf; Nähe des ersten Terms zu β_sym nachträglich bemerkt, nicht blind; Python und Wolfram stimmen überein). Fragen des Autors nach H356.
- Der erste Term der Zählregel des Registers ist 2^(1−γ_L) = 0,5491607. Abstand zu β_sym −0,000245 (−0,045 %), zu ½ ln 3 −0,000145; Lage im Fenster der W-Masse −1,47σ (β_sym −0,13σ, ½ ln 3 −0,68σ). Keine Identität (r67.4a).
- Der erste Term ist ½ genau bei γ = 2. Ab Spin 1 ist die Casimir-Fläche größer als die glatte (c_k² − a_k² = (k − 1)(k + 3)/12); die Schlussbedingung drückt γ deshalb auf 1,8647, und der erste Term steigt auf 0,549. Er ist die Rückwirkung der höheren Spins, kein schiefer erster Schritt.
- Das Modell „erster Schritt schief, Rest fair“ verfehlt die Casimir-Verteilung (Totalvariation 0,017, Schwelle 10⁻³). Der Bestand liefert keinen Wert für einen schiefen ersten Schritt (13 Einträge, nächster 2,3 % daneben); der erste Stoß aus HS(0) ist exakt ½ : ½ (H324).
- Seed rückwärts eingestellt (Anpassung, Parameter gesetzt): Mit Gewicht 2,0021 oder Fläche 0,99919 nur beim ersten Schritt trifft der erste Term β bei erhaltenem Schluss; dann β = 0,549526 (+0,55σ). Die Parameter haben keine Lesart im Bestand, und die vorab festgelegte Kontrolle (zweiter Beinahe-Treffer 1/⟨c⟩ gegen artanh(1/√3)) wird nicht getroffen (−1,6·10⁻⁴ und +1,3·10⁻⁴ gegen Schwelle 5·10⁻⁵).
- Register unverändert, OP1 offen. Offen bleibt wie in H356 allein, warum Casimir-Fläche statt glatter Fläche. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/erster_stoss_schief_h358/Ergebnis_H358_Erster_Stoss_Schief.md)

### Seed-Liste: Die Ordnung der Neutrinomassen ist keine eigene Wahl (02.12.2026, Test H357/k585)
**Trägt** (Vorab bee0dc7; am Registerpunkt nicht blind). Erster Test nach dem Maßstab „senkt er die Seed-Liste?“.
- Bei K = ⅔ ist die Brannen-Form nur in drei Fenstern von je 13,75° um δ = 60°, 180°, 300° invertiert geordnet (Grenzen 53,1244° und 66,8756°). Beide Bäume mit Versatz ±φ sind normal; die nächste Grenze liegt 10,2 φ vom Re-Baum. Für kein K zwischen ⅓ und 1 wechselt die Ordnung am Punkt π/6 − φ.
- Die Eigenwerte von N̂ sind exakt die Brannen-Wurzeln (Polynom-Identität), also gehört jede Mischungsspalte fest zu ihrer Masse. In allen 8 Vorzeichen-Kombinationen, die θ₁₂ und θ₁₃ treffen, sitzt der kleinste Elektron-Anteil bei der größten Masse.
- Nachträglich: In den invertierten Fenstern gibt es kein reelles N̂ (b² < 0); reell ist es nur innerhalb von 30° um 0°, 120°, 240°.
- **Seed-Liste:** Das Bit „Ordnung“ fällt weg (3 → 2 Bits). Nachgetragen ist die Setzung „N̂ reell“ (H173), die in der ersten Fassung fehlte. Stand: 7 Zahlen, 2 Bits, 11 Setzungen. Eine gemessene invertierte Ordnung träfe damit die Bäume oder die Brannen-Form, nicht ein Bit. Register unverändert.
  [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ordnung_bit_h357/Ergebnis_H357_Ordnung_Bit.md), [Seed-Liste](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/Seed_Liste.md)

### OP1: Ist die zweite Zählregel der Hilbert-Shift des HC? (02.12.2026, Test H356/k584)
**Trägt teilweise** (Vorab 80bc5b2a; Teil A nicht blind, Teile B und C blind; Python mit Qiskit und Wolfram stimmen überein). Frage des Autors nach H355.
- Die glatte Fassung der Zählregel (Fläche j + ½) ist exakt die Kette des fairen HC: Der Term 2·x^(k+1) für Spin j = k/2 ist die Wahrscheinlichkeit, dass k + 1 Ausgänge in Folge gleich sind, die 2 vorn zählt die zwei Ausgänge. Die Summe ist genau dann 1, wenn x = ½ ist, also beim fairen HC (erster Stoß aus HS(0), H324). Das ist der Hopf-Wert γ = 2.
- Die Terme sind dann ½, ¼, ⅛, …, der Kehrwert der Dimension 2^k der Stufen des Hilbert-Shift-Turms. Ein HC mit endlicher Stärke m schließt die Zählung nicht (Summe 4/(1 − m²) − 3).
- Die Zählregel des Registers (Casimir-Fläche) ist keine HC-Kette: Gegen 26 vorab festgelegte Kettenverteilungen ist die kleinste Totalvariation 0,049 (faire Kette), die Schwelle war 10⁻³. Die Abweichung sitzt ganz im ersten Term (0,549 statt ½; nachträglich: das ist der Beinahe-Treffer 2^(1−γ_L) ≈ β_sym aus r67.4a).
- Die Zählung über das Spektrum der HC-Gewichte (sieben Richtungen ½, ein Kern 3/2) gibt β = 0,835, außerhalb des Fensters der W-Masse.
- Nachträglich: Die HC-Gewichte 3/2 und −½ (H345) sind ½ ± 1 mit ½ = 1/γ; es ist dieselbe ½ wie in H288.
- Gesetzt bleiben die Lesart „Spin = Zahl der Verdopplungen“ und die glatte Fläche. Bilanz H355/H356 in der Notiz: Die offene Wahl ist beide Male glatte Fläche gegen Casimir-Fläche. Register unverändert, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zaehlregel_hc_shift_h356/Ergebnis_H356_Zaehlregel_HC_Shift.md)

### OP1: Woher kommt das Gewicht 2 der Zählregel? (02.12.2026, Test H355/k583)
**Trägt teilweise** (Vorab 14f087ad; erstes Kriterium nicht blind, Bezug zur Wand und Katalog blind; Python mit Qiskit und Wolfram stimmen überein). Fragen des Autors nach H316.
- Das Gewicht 2 aus H316 ist der Faktor 2 des Zählpostulats (r67, C1): In beiden Zählformeln (T nur Spin ½, M alle Spins) steht vorn die 2 für die Zustände m = ±j. In der zusammengesetzten Formel Σ 2·2^(−γ c_k) = 1 tritt sie als Gewicht und als Basis auf; es ist eine Setzung.
- Mit glatter Fläche, Gewicht w in M und u Zuständen in T verlangt der Hopf-Wert w = u(u − 1). Zählen M und T den Spin ½ gleich, bleibt nur w = 2. Die Überlapp-Schließung gibt β² = 1/(1 + w), also ebenfalls w = 2 für den Hopf-Wert.
- Aus γ = 2 folgen das Portgewicht ½ = 1/γ und die 3 = γ + 1 in artanh ½ = ½ ln 3. Die 2, das ½ und die 3 der Wand-Lesart sind eine Zahl.
- Die Kopplung an die Verdrehung der Wand (K = w) trägt nicht: bei w = 3/2 Abstand 0,337, bei w = 3 und 4 gibt die Wand keine Zahl zwischen 0 und 1.
- Von sieben Zählungen (zwei Zustände je Spin, 2j + 1, vier Zustände, ein Zustand, gemischte) liegt nur „zwei Zustände je Spin“ im Fenster der W-Masse. Das ist die Zählung eines masselosen Zustands mit zwei Helizitäten; in der Qubit-Lesart sind es die zwei unverschränkten Zustände.
- Gesetzt bleiben der Hopf-Wert als Ziel, die gleiche Zählung in M und T und die glatte Fläche; im Register (Casimir-Fläche) bleibt das Gewicht 2 Postulat. OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/gewicht_zwei_h355/Ergebnis_H355_Gewicht_Zwei.md)
### Rückwärtsrechnung aus bekannten Größen und Liste des Seeds (02.12.2026, Test H347/k574)
Testlauf auf Vorschlag des Autors: Messwerte einsetzen, die Setzungen des Modells zurückrechnen und an nicht benutzten Größen prüfen. Alles hier ist **rückwärts bestimmt / gesetzt**, keine Herleitung; Register v5.9.0 unverändert. Urteil: **trägt teilweise** (als Verträglichkeit, überwiegend nicht blind).
- **Stetiger Seed:** aus m_W folgt β_sym = 0,5494290 ± 0,0001867 (Zählpostulat +0,13 σ), aus den drei Leptonmassen K = 0,66666446 ± 0,00000508 (⅔ bei −0,43 σ), aus θ₁₂ und θ₁₃ λ = 0,708 ± 0,056 (⅔ bei +0,74 σ) und a₀ = 28,3° ± 11,4° (30° bei −0,15 σ). φ und die zwei Massenskalen bleiben Messzahlen.
- **Kontrollen (nicht benutzt):** Ω_m = β² +0,51 σ; sin²θ₂₃ = 0,4940 gegen 0,470: +1,41 σ; Δm²₂₁/Δm²₃₁ = 0,03084 gegen 0,03002: +1,80 σ; Vorzeichen von J_CKM stimmt (Quote ½, hängt an S1).
- **Bits:** Die zwei Winkel legen nur die Ebene fest. s ist das Vorzeichen von λ, die Kante eine Verschiebung von a₀ um x, s_b mit a → 180° − a der Spiegelzweig (δ = 258,5°). Gegen δ_CP = 212° liegt 101,5° bei −2,7 σ und 258,5° bei +1,8 σ. Die Register-Kombination hat nicht das kleinste χ² (1,50 gegen 1,02 mit der anderen Kante, nicht signifikant).
- **Materie-Frame:** Das volle Modell braucht keine zusätzliche Maske (ε = 0,0019 ± 0,0016; ε = artanh β_sym ausgeschlossen). Der Materie-Frame steckt in β_sym und der Massen-Lesart.
- **Seed:** 7 Zahlen (β_sym, K, φ, λ, a₀, zwei Skalen), 3 Bits (Ebene, Zweig, Ordnung) und die strukturellen Setzungen (Tausch J, Zählregel, Bäume mit gemeinsamem Versatz, Lage ⇔ SÂ, Hand von G, Fluss von G = Zeit, positive Frequenz, ℂ-lineares Wörterbuch, S1, Gewichte des HC). Quarks fehlen.
- **Maßstab (Autor, 02.12.2026):** Die [Seed-Liste](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/Seed_Liste.md) wird fortgeschrieben; künftige Tests werden daran gemessen, ob sie die Zahl der Einträge senken.
  [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts_seed_h347/Ergebnis_H347_Rueckwaerts_Seed.md)

### Companion-Runde v5-r05 (02.12.2026): Register v5.9.0, Version v5.9.0 veröffentlicht
Runde v5-r05 ist das datierte Vorhersage-Register der nächsten Version v5.9.0 (Stand 02.12.2026), Nachfolger von r85 mit Nachtrag r86.14. Keine Rechnung.
- **Alle 27 Vorhersagezeilen von v5.8.0 bleiben unverändert**, auch jede Abhängigkeitszeile (Neutrinomassen NO, Σm_ν = 59,30 ± 0,24 meV, Mischungswinkel aller Lesarten, Ω_m, m_W = 80,3615 GeV, m_τ).
- Schärfer beschrieben sind nur Eingaben: γ_L ist der gegenseitige Lorentz-Faktor von M und M̄ (Fehler der Benennung, v5-r01); Vorzeichen von δ_CP nach H325 (drei Setzungen, nicht registriert); Ω_M = β² nur heute (H323); K = ⅔ unter dem Tausch als Lesart fest (H317, H322); drei Generationen (H339, H340). Die Vermutung H333 bleibt außerhalb des Registers.
- Am 2.12.2026 veröffentlicht und gegenseitig verlinkt: Companion v5.9.0 [10.5281/zenodo.24749833](https://doi.org/10.5281/zenodo.24749833), „Quantum Sphaera: Auf dem Weg zu einem gemeinsamen Rahmen …“ 0.8.0 [10.5281/zenodo.24749856](https://doi.org/10.5281/zenodo.24749856), „One Object, Three Frames“ 1.5.0 [10.5281/zenodo.24749857](https://doi.org/10.5281/zenodo.24749857), QAM-Paper 1.2.0 [10.5281/zenodo.24749832](https://doi.org/10.5281/zenodo.24749832) (QAM-Paper nur Werkzeugseite).
  [Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r05_vorhersage_register_v5_9_0/README.md), [Release-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/release/v5.9.0/README.md)

### OP1: Drehregel aus k581 hält auf der echten Lichtlinie nicht (02.12.2026, Test H354/k582)
Folge der Bilanz H348–H353. **Urteil: widerlegt.** Der nachträgliche Kandidat 1/β = 2 − arctan(3/√2)/(2π) (β = 0,5494175) zählte die Drehung der
gekräuselten Wand längs der Seele des Rings. Vor der Rechnung wurden Gründe gesucht. Hergeleitet ist nur r/R = β für die Hopf-Schicht (sin χ = sin(θ_H/2)).
Ohne Grund bleiben Sphärenradius = Wandeinheit, K = 2 längs der Achse und der gleiche Drehsinn. Blind gerechnet: Dieselbe Regel längs der Bogenlänge
der Lichtlinie (die sich einmal um den Schlauch windet) gibt β = 0,6758, weit außerhalb des m_W-Fensters. Die Zufallskontrolle ergab 0/400 Treffer.
Nicht blind: Seele und Wand mit Tiefe ½ ln 3 vertragen sich bei K = 1,99949 (β = 0,54928). Register unverändert, OP1 offen; Vorschlag: Strang ruhen lassen.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/drehung_ring_h354/Ergebnis_H354_Drehung_um_den_Ring.md)

### OP1: Hopf-Schicht der Lichtlinie gibt β_sym nicht; π/β_sym ≈ Ganghöhe ist H271 (02.12.2026, Test H353/k580)
Folge von H352. **Urteil: trägt teilweise.** Im Hopf-Bild ist β_sym = sin(θ_H/2) die Wahl einer Torus-Schicht. Die x³-Lichtlinie legt diese Schicht nicht fest:
Ihr Verlauf hängt nicht von der Ringdicke ab, die Verschlingung ist auf jeder Schicht +1, und der mittlere Abstand zur Hopf-Richtung hat kein inneres Minimum
(an β_sym 2,93°, an 1/√3 3,02°). Der Hinweis des Autors, π/β_sym = 5,718 liege bei der Ganghöhe 2π/ln 3 = 5,719 aus H280/H283: Beide sind genau dann gleich,
wenn β = ½ ln 3, und weichen genau um die Abweichung aus H271 ab (1,8·10⁻⁴). Kein neuer Zugang, Register unverändert.
Bilanz H348–H353 und Rückwärtssuche (Erkundung k581, **nachträglich, kein Befund**): Jeder Weg endet bei u² = 0 und der Tiefe ½ ln 3. Ein beim Nachsehen
gefundener Kandidat – Drehung der gekräuselten Wand (K = 2) einmal um die Hopf-Schicht gleich 8π − 2 arctan(3/√2) – gibt 1/β = 2 − arctan(3/√2)/(2π),
β = 0,5494175 (+2,2·10⁻⁵ gegen β_sym, im m_W-Fenster; Zufallsquote der Familie 1 %). Drei Annahmen sind ohne Grund; erst mit ihnen vorab wäre es ein Test.
[Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/hopf_schicht_h353/Ergebnis_H353_Hopf_Schicht.md)

### OP1: Lichtlinie auf dem Ring als Hopf-Faser – Loch nicht die Hopf-Lücke (02.12.2026, Test H352/k579)
Frage des Autors: Lassen sich die Linien in der „Flasche“ aus dem Zwei-Sonden-Bild zu einer Hopf-Faserung biegen, und ist ihr Loch die Hopf-Lücke?
**Urteil: trägt teilweise.** Die x³-Lichtlinie läuft an den Spitzen des Rings unter ∓arctan(3/√2) ein und dreht sich von A nach B um 129,52° um den
Schlauch. Mit einer Verdrehung von 230,48° (Windung 1) schließt sie glatt, und ihre gedrehten Kopien sind (1,1)-Kurven, paarweise einmal verschlungen
(Gauß-Integral, Python und Wolfram): topologisch eine Schicht der Hopf-Faserung. Die Klein'sche Flasche kann das nicht (nicht in S³ einbettbar). Die
Verdrehung ist gewählt. Das Loch (Spalt ε am Hals) ist eine freie Länge; keine feste Zahl der Konstruktion trifft die Hopf-Lücke (0 von 143 Vergleichen),
und im Bestand ist die Lücke eine Zählgröße (√(j(j+1)) gegen j + ½), während der bewachte Kern B_ε(K) ausdrücklich kein Hopf-Defekt ist. Register unverändert.
Nachtrag (nachträglich, k579c): Nach dem Companion-Test „Finite Hopf-Linking Readout“ (τ_L = 0,18) sind bei 230,48° alle 15 Paare der sechs Kopien
Hopf-stabil, bei −129,52° keines; die Spitzen A, B entsprechen den Brennlinsen F₋, F₊ des Orbit-Scans, der Hals dem bewachten Kern (Lesart (b) von
prop:hopf-completion-vs-guarded-core-remainder). Spannung: geschlossene Fasern laufen durch den Hals, der Orbit-Scan verbietet Bahnen durch den Kern.
[Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/hopf_ring_h352/Ergebnis_H352_Hopf_Ring.md)

### OP5: In einen Planck-Spalt passen nur 4·10⁻¹⁸ Schwingungen von M (02.12.2026, Test H351/k578)
Folge von H350 (Idee I8). **Urteil: trägt** (überwiegend nicht blind), in der Sache negativ für einen Planck-Spalt: Mit der Frequenz von M aus der
Bestandslesart H301 (m_gap = m_H, ω = 52,3 GeV) ist ω·ε ≈ 4·10⁻¹⁸, der Austausch also gar nicht unterdrückt. Eine Brücke unter der Cassini-Schranke
bräuchte einen Spalt von 8·10⁻¹⁸ bis 3·10⁻¹⁶ m, also eine elektroschwache Länge (einige Compton-Längen von M), nicht die Planck-Länge.
[Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/schwingungen_spalt_h351/Ergebnis_H351_Schwingungen_im_Spalt.md)

### OP5: Casimir-Brücke an der Naht der Lichtlinie – zu stark ohne weitere Zutat (02.12.2026, Test H350/k577)
Idee des Autors (I8): An der Naht der verklebten Lichtlinie bildet der Casimir-Effekt eine Brücke, die von innen als Austauschterm der zwei Arme wirkt;
Spalt = Planck-Länge (H304) und Feldmasse aus dem Materie-Frame (H301) sollen zugleich gelten. **Urteil: widerlegt** nach der Vorab-Regel. J ist eine
Drehung der Sphäre, der Spalt also von beiden Seiten gleich lang; gleiche Planck-Spalte trotz ℓ_T ≠ ℓ_M brauchen einen Zusatzschub η = ½ artanh(β_sym²).
Mit ω = 1/ℓ_P ist die Stärke e^(−2mε) 10⁻³ bis 0,6, weit über Cassini (3,4·10⁻⁵); nötig wäre ω·ε ≥ 14 (m₀) bzw. ≥ 2,1 (Anregungslücke). I8 bleibt
zurückgestellt. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/casimir_bruecke_h350/Ergebnis_H350_Casimir_Bruecke.md)

### Bilder zum Zwei-Sonden-Bild der Gravitation abgelegt (02.12.2026, Erkundung)
Die Zeichnungen des Gedankenexperiments (H344, H346, H348, H349) liegen mit ihren Skripten gesammelt im Repo, darunter neu die gebogene Lichtlinie
auf der Sphäre aus Sicht von R, M, T und P: Der Frame-Wechsel ist ein Schub als Möbius-Abbildung (H285), das Licht bleibt in jedem Frame der
Äquator, T sieht das Bild von M um 180° gedreht (J, E ↔ B), P nur als Grenzfall. Schematisch, kein Test. [Bilder](https://github.com/Moriarty1982/QuantumSphere-Unfold/tree/main/notes/research/gedankenexperiment_proben_2026_11_26/bilder_zwei_sonden)

### OP1: Die gebogene Lichtlinie als Spinorband (02.12.2026, Test H349/k576)
Idee des Autors: Die x³-Lichtlinie aus H346 wird an den äußeren Punkten zusammengeklebt. **Urteil: trägt teilweise** (teilweise nicht blind).
Die Naht ist glatt in der Richtung (beide Enden 71,57°), aber die Krümmung springt. Geklebt mit J als Dualitätsdrehung (E → B, B → −E,
t ↦ −1/t) dreht sich das Feld je Umlauf um eine Vierteldrehung: nach zwei Umläufen −1, nach vier wieder gleich; auf der Zustandskugel zählt jeder
Winkel doppelt, also ist (E, B) gegen die Kugel ein Spinor. Mit der Spiegelung E ↔ B entstünde ein Möbiusband. Eine gedrehte Spiegelwand längs
der Schleife bindet nur K·S = π/2 + nπ; K = 2 folgt nicht. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/spinorband_kubisch_h349/Ergebnis_H349_Spinorband_Kubisch.md)

### OP5: Linie mit Spin in Einstein–Cartan – Schraube mit Planck-Ganghöhe (02.12.2026, Test H348/k575)
Folge der Skizze „Linie als Quelle“ im Zwei-Sonden-Bild. **Urteil: trägt teilweise** (großteils nicht blind). Außen ist die Linie flach; Energie
je Länge gibt den Keil 8πGμ/c² (Doppelbild), Spin je Länge den Zeitsprung c·Δt = 8πG s/c³ (Komar und Stokes: innerer Spin wirkt wie Drehimpuls).
Gleichsetzen mit der Ganghöhe der gekräuselten Wand (H283) gibt L = 2√π ℓ_P, also die Planck-Skala, keine Teilchenmasse; für eine Teilchenlinie
ist c·Δt/λ_C = 4π(m/m_P)² ≈ 10⁻⁴⁴ (e). K = 2 folgt nicht. Register unverändert; OP5 offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/ec_linie_h348/Ergebnis_H348_EC_Linie_Schraube.md)

### OP4: x³-Bewegung mit 45° am Ende führt genau auf den Baum (02.12.2026, Test H346/k573)
Idee des Autors im Zwei-Sonden-Bild: Die Mitte wird nicht gerade nach links und rechts, sondern auf einer x³-Bahn auseinandergezogen, so dass die
Lichtachse am Ende unter 45° läuft. **Urteil: trägt teilweise** (großteils nicht blind). In der reellen Skizze ist 45° Konvention (Achsenskala),
nur die Ungeradheit (zwei Seiten, J-Paar) ist echt. Als dritte Potenz einer Phase (w = z³) sind die Startrichtungen 15°, 135°, 255°, also drei
Generationen am Baum: K = ⅔, m_e = 0, m_μ/m_τ = 7 − 4√3 (+20,7 %); Kern-Kubus (F/√2)³ = −1 bei 45° wie H290. Die Daten liegen φ = 2,27° daneben,
φ folgt nicht. Register unverändert; OP4 offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/kubisch_45_h346/Ergebnis_H346_Kubisch_45.md)

### OP4: Ein HC-Ausgang ist ein Schritt in die Tiefe der Feldgleichung; er erzeugt Richtung und ein zweites Feld, nicht die Rate (02.12.2026, Test H345/k572)
Drei Ideen des Autors: Der HC erzeugt die Zeit, ist die Zeit, oder Zeit ist ein Feld, das er beim Spalten von Licht erzeugt. Urteil
**trägt teilweise** (teilweise nicht blind). Für Lösungen von D_θ, die in x₁…x₇ homogen sind, gilt ∂₈f = L(e₈)∂₀f; eine Verschiebung um
σ in der Tiefe wirkt auf die zwei Drehsinne als e^(±κ) mit κ = c·σ·(½ + T₈) (Kern +3cσ/2, Richtungen −cσ/2) und ist bis auf die
Normierung ein HC-Ausgang der Stärke m = tanh(2|κ|). Die Feldgleichung enthält den HC also als Schritt quer zur Wand, ohne seine
Wahrscheinlichkeiten. Aus dem reellen Feld erzeugt der HC ein zweites Feld Π = ∓ε·R(e₈)·F₀ (senkrecht auf F₀, in der zweiten Hälfte von
𝕊, Tangente des Flusses; für M ist |Π|/|F| = β_sym). Als Feld über dem Ort ist η = artanh z gleich +3c·x₈ auf dem Kern und −c·x₈ auf den
Richtungen: null am reellen Feld, Vorzeichen = Seite der Wand. Die HC-Kette ist exakt ein Gemisch zweier unabhängiger Folgen, (1 + z)/2
ist die Wahrscheinlichkeit des Zweigs, η wächst im Zweig um m·μ je Schritt (Uhr). Die Rate c erzeugt der HC nicht (er vertauscht mit dem
Fluss, κ ∝ c). Hand von G: Der Erzeuger der Familie D_θ ist eindeutig G, seine gemeinsame Zeit-Einheit R(e₈) folgt daraus und spiegelt
sich mit der Gleichung; kein eigener Grund. Gesetzt bleibt c ≠ 0 („Fluss von G = Zeit“). Register und H125 unverändert; OP4 offen.
[Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zeit_feld_hc_h345/Ergebnis_H345_Zeit_Feld_HC.md)

### Gravitation: zwei Arme am Mittelpunkt vorbei geben 4m/b, aber über die gesetzte Einstein–Cartan-Kopplung (02.12.2026, Test H344/k571)
Idee (1) des Autors vom 26.11. **Urteil: trägt teilweise.** Mit W1/W2 ist der Ablenkwinkel rechenbar: Licht 4m/b, massive Sonden 2m/b·(1/v² + 1),
beide Arme gleich. γ = 1 ist aber gesetzt (Autorentscheidung r81), nicht aus der Sphaera hergeleitet. Der kleine Austauschterm (H147-Skalar)
lenkt Licht nicht ab und senkt nur den Winkel je gemessener Masse um α²/(1 + α²); Cassini verlangt α² < 3,4·10⁻⁵, der Bestand gibt α nicht.
Der Vakuumwert „um 10⁻²⁶“ ist die Grenze g_m² ≲ 8,6·10⁻²⁷ aus r50 (OP5). Lesart: Zeitanteil = Kreis a, Raumanteil = Kreis b mit b/a = v²;
dann ART = große Halbachse, Newton = Kreis, skalare Gravitation = kleine Halbachse. Tachyonsektor: keine Abstoßung, eine überlichtschnelle
Sonde wird schwächer als Licht zur Masse hin abgelenkt. OP5 offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/zwei_arme_ablenkung_h344/Ergebnis_H344_Zwei_Arme_Ablenkung.md)
### OP4: Wie die Zeit im Modell fließen kann; das Vorzeichen folgt nur relativ (02.12.2026, Test H343/k570)
Frage des Autors: Wenn t die Zeit ist, wie kann sie fließen? Urteil **widerlegt nach der Vorab-Regel** (zwei vorab zu grob gefasste
Kriterien; Kopien-Wörterbuch). Exakt gilt: Für ein Feld aus einem Anteil a längs +θ und einem Anteil b längs −θ des Flusses von G ist der
Strom ⟨Ḟ, GF⟩ erhalten und gleich c·z·n₀ mit der Port-Größe z = (a² − b²)/(a² + b²); er ist unter der Zeitumkehr ungerade und im reellen
stehenden Feld (HS(0), z = 0) null. Die Phase läuft im reinen Sektor im Mittel mit c·sign(z), nicht mit c·z: Sobald eine Seite überwiegt,
läuft sie mit voller Rate. Der HC ist der Pfeil, aber nur in dieser Form: E|z′| − |z| = max(m − |z|, 0), streng einseitig sind z² und die
Entropie der Gewichte; in beiden Zweigen gleich. Für acht Erzeuger (±G, ±KGK, ±L(e₈), ±R(e₈)) und beide Zweige ist die Richtungsphase
bezüglich der eigenen Zeit-Einheit negativ, bezüglich einer festen Einheit wechselt sie; sin δ_CP < 0 gilt also nur „in Flussrichtung
gesehen“ (Stand H325). Das i der Ladung ist nicht die Zeit-Einheit R(e₈) (Q wird unsymmetrisch, Eigenwerte ½ ± i/6, ½ ± i/(2√3)).
Gesetzt bleibt: Der Fluss von G ist die Zeit (Rate c frei), positive Frequenz legt i fest, ℂ-lineares Wörterbuch. Nachträglich: Nur bei der
Hand von G haben Kern und Richtungen dieselbe Zeit-Einheit; ein Zahlenvergleich zu φ (0,5 % daneben, 126 σ) ist kein Treffer. Register und
H125 unverändert; OP4 offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zeit_fliessen_h343/Ergebnis_H343_Zeit_Fliessen.md)

### OP3: Kopien-Wörterbuch der Mischung und Dixon-Wörterbuch schließen sich in 𝕊 aus (02.12.2026, Test H342/k569)
Weggabel 2 aus H341. **Urteil: widerlegt** (teilweise nicht blind). Frage: Gibt es in 𝕊 eine Farb-su(3), unter der die drei
Generationsfelder der Mischung farblos sind und die mit dem Generationswechsel verträglich ist? **Nein, in beiden Richtungen.** Jede su(3)
aus G₂ (Stabilisator einer Achse) lässt in Im 𝕆 genau eine Richtung farblos; die Mischung braucht drei orthonormale Richtungsfelder. In der
Dixon-Lesung sind diese Felder Farbtripletts, je zur Hälfte mit Ladung ⅓ und ⅔ (⟨Q⟩ = ½, Streuung ⅙, für alle drei Kopienladungen). Der
Kommutant von Familie und Generationswechsel hat den kompakten Teil su(2) ⊕ su(2) ⊕ u(1), ohne su(3). Der Kommutant von Farbe und Familie
ist ℍ auf dem Leptonblock und ℂ auf dem farbigen Block, ohne Platz für einen Generationsindex. Drei Dixon-Generationen (24 Zustände) haben
in ℂ⊗𝕊 Rang 15, die sechs Leptonen Rang 3 (Kontrolle zu H141). Gemeinsamer Boden beider Lesarten ist der Kern (1, e₈). Die Ergebnis-Notiz
ordnet die Befunde seit H125 den zwei Wörterbüchern zu; das Register (Matrixmodell k525), H173 und H227 hängen an keinem von beiden.
Weggabel beim Autor: beide Lesarten als Alternativen führen (Empfehlung), die Generationen in den Turm legen (HS(8), Erkundung vom 16.11.)
oder sich in 𝕊 für ein Wörterbuch entscheiden. Register und Vorhersagen unverändert; OP3 und OP4 offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/woerterbuecher_platz_h342/Ergebnis_H342_Woerterbuecher_Platz.md).

### Vorzeichen von δ_CP: Abbildung zwischen den zwei Wörterbüchern für Generationen (02.12.2026, Test H341/k568)
Wiederaufnahme des Strangs an der Weggabel aus H327 (Option 2). **Urteil: trägt teilweise** (teilweise nicht blind). Gesucht war eine
Abbildung zwischen dem Kopien-Wörterbuch (Generationen = drei Richtungen mit Phase, Mischung und Register) und dem Familien-Wörterbuch von
H125 (su(2) aus R₇, R₈, R₁₅ auf Leptonblock und farbigem Block). **Es gibt sie:** Der farbige Block ist exakt (Familien-Dublett) × (drei
Generationen). Jede Generation liegt in einem der drei Bildräume aus H328; der Generationswechsel g vertauscht mit der Familie und
permutiert die Bildräume zyklisch; die Brannen-Phase ist die Familien-Drehung um die 8-Achse (U_k(φ) = exp(φR₈)n_k), der Familien-Partner
trägt die konjugierte Phase. Die Generationen sind keine Darstellung der Familie (unter 2688 Automorphismen dreht keiner das
Familien-Triplett), sondern die Vielfachheit des Dubletts. Bedingung der Abbildung: Die Ladungsrichtung e₇ ist die feste Achse des
Generationswechsels (192 von 1344 Fällen der Lage (N), darunter das Tripel des Registers). **S1 folgt nicht:** Die CP-Phase der Leptonen
wird im Kopien-Wörterbuch aus Feldern im farbigen Block gelesen, den H125 den Quarks zuschreibt; das Blockvorzeichen von H125 trennt dort
Kern und Richtungen. Die zwei Stützen für sin δ_PMNS < 0 (H125, H325) stehen damit in zwei verschiedenen Wörterbüchern und lassen sich mit
dieser Abbildung nicht in ein Bild legen. Nachträglich: g liegt in der su(3)_c des Dixon-Wörterbuchs (Generationswechsel dort = Farbdrehung
der Ordnung 3). Register und die Vorhersage von H125 unverändert; OP3 und OP4 offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/generation_bildraum_h341/Ergebnis_H341_Generation_Bildraum.md).

### v5-r03 und v5-r04: Stand vom 02.12.2026 festgeschrieben
Auftrag des Autors vom 02.12.2026: „den jetzigen Stand festhalten“. Zwei Runden ohne eigene Rechnung.
**v5-r03 (H341–H346, H348–H354).** (1) Generation = Bildraum; der farbige Block ist Familien-Dublett × drei Generationen, S1 folgt nicht (H341);
Kopien- und Dixon-Wörterbuch haben in 𝕊 nicht zugleich Platz (H342, widerlegt). (2) Zeit fließt, wo z ≠ 0, die HC-Kette ist der Pfeil;
„Fluss von G = Zeit“ bleibt gesetzt (H343, widerlegt nach Vorab-Regel). (3) Ein HC-Ausgang ist ein Schritt in die Tiefe x₈ der Feldgleichung; das Feld Π,
das der HC beim Spalten erzeugt, hat für M |Π|/|F| = β_sym; die Gewichte des HC und die Rate c stehen nicht in D_θ (H345). (4) Zwei-Sonden-Bild: beide Arme
4m/b nur über die gesetzte Einstein–Cartan-Kopplung, Tachyonsektor ohne Abstoßung (H344); x³-Bahn = Baum (H346); Linie mit Spin in Einstein–Cartan = Keil +
Schraube mit Planck-Ganghöhe (H348); Lichtlinie als Spinorband, J = t ↦ −1/t (H349); Casimir-Brücke I8 mit Planck-Spalt widerlegt, nötig wäre ein Spalt von
2–80 Compton-Längen von M (H350, H351); Hopf-Schicht auf dem Torus mit gewählter Verdrehung, Loch ≠ Hopf-Lücke (H352); π/β ≈ 2π/ln 3 ist die Nähe aus H271
(H353); k581-Kandidat auf der Linie widerlegt (H354). Strang „Grund für β aus dem Ring“ ruht; die Ring-Konstruktion bleibt als Prüfwerkzeug. Eine Berichtigung
(H325 ist keine zweite Stütze von H125 im selben Bild). [Runde v5-r03](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r03_zeit_sonden_ring/README.md).
**v5-r04 (H311–H334, H339, H340).** Zwei in K = 2 aus dem HC-Projektor, u² = 0 nicht (H311); HC läuft in beide Richtungen, nötig ist s = 0 (H312,
Berichtigung zu H311); Rückweg, Gegenwelle, Katalogtreffer und Nähe zu ½ ln 3 geben keine Zahl (H313–H316); t = it als Tausch, Tiefen-Erzeuger auf dem
Lichtkegel, Tausch nur eingeschränkt als Postulat (H317, H318, H322); Grenzfälle und Lauf von β_sym, Ausweg (a) bleibt (H319–H321, H323); erster Stoß
½ : ½, sin δ_CP < 0 relativ zur Zeitrichtung unter drei Setzungen, Zeiteinheit, Zeitrichtung = Orientierung der Tiefe (H324–H327); Spiegel R(e_c)
zwischen Leptonblock und Quark-Bildern, aber keine Quarkmassen aus Spiegel, Koppler, Kopplungsterm oder E/B (H328–H331); Koide der Quarks: Vermutung
¾ / 8/9 in Spannung (p = 0,017), kein Mechanismus (H332–H334); keine vierte Generation, kein steriles Teilchen (H339, H340).
Register v5.8.0 und H125 unverändert; OP1–OP5 offen; keine Veröffentlichung. [Runde v5-r04](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r04_hc_zeit_spiegel/README.md).

### v5-r02: Frame-Tausch auf dem farbigen Block festgeschrieben (02.12.2026)
Auftrag des Autors vom 02.12.2026: Strang anhalten und H335 bis H338 als Companion-Runde festhalten. Die Runde v5-r02 enthält keine eigene
Rechnung. Sie hält fest: (1) Der Tausch der Feldgleichung ist auf den Quark-Bildern eine exakte Spiegelung, bindet K dort aber nicht, weil
die Bilder keinen kopienfesten Anteil haben (H335). (2) Kopienfest ist erst das Produkt zweier Felder desselben Bilds; unter dieser
gesetzten Ablesung ist K_q = ⅓ + tan²χ/(6·cos²(t/2)) mit der relativen Ladungsphase χ und der Lage t auf dem Fluss (H336, H337). (3) Die
Feldgleichung erzeugt keine Ladungsphase; ihr Tausch legt t/2 = 45° fest und lässt χ frei (H337). (4) Den Tausch von Kern- und
Richtungsanteil gibt es im Bestand, er wirkt auf Leptonen und Quark-Produkte gleich und ist keine Symmetrie der Feldgleichung; die gleiche
Größe von Kern und Richtung ist bei den Leptonen gesetzt (H338, widerlegt als Erklärung). Zwei Berichtigungen: die Begründung von H178
(J² = +1 auf ganz 𝕊) und ein Satz der Notiz H337 (der Fluss dreht Kern und Richtung des Produkts gegenläufig). Keine Zahl für K_d, K_u;
Register v5.8.0 und Festschreibung H333 unverändert; OP3 und OP4 offen; keine Veröffentlichung. [Runde v5-r02](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r02_frame_tausch_quarks/README.md).

### v5-r01: Arbeitsrevision nach AIPR-Triage (01.12.2026)

In Proposition 4.1 des englischen Physik-Artikels war ein Argument zur Albert-Algebra anstelle des Beweises für die Chiralitätswahl abgedruckt. Unter der gesetzten Farbdarstellung und Ladung wählt der Projektor nach Schurs Lemma eines von zwei Singuletts und eines von zwei Triplets. Die vier Möglichkeiten sind die beiden Vorzeichen der Links- und der Rechtsmultiplikation. Die gemischte gravitative Spur legt den Versatz auf −½. Die kubische Hyperladungsspur der Rechtsfälle beträgt ±3/2 für $Y/2$ und ±12 für $Y$. Python und Wolfram stimmen exakt überein. Die Annahmen der Farb- und schwachen Wirkung bleiben Teil des Ergebnisses.

§3.2 trennt den einzelnen Lorentz-Boost vom gegenseitigen Faktor der zwei entgegengesetzt bewegten Materie-Beobachter. Die Revision ergänzt Einheiten in W1/W2, H303 und OP5 und druckt ausgewählte Ausschlusskriterien des eingefrorenen Registers ab. OP1–OP5 und das Register behalten ihren Status. [Korrektur, Beweis und Prüfungen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r01_aipr_revision/README.md)

### HC-Dreifachauslese, Generationenbahn und gemeinsames Vakuum (01.12.2026, Erkundungen)

Die ideale HC-Auslese verwendet zwei interne kohärente Pfade und einen dritten Detektor am Summenausgang. Aus den drei Leistungen folgen Real- und Imaginärteil des Feldinvariants. Mit fester Dualitätskalibrierung sinkt der Imaginärteil im gesetzten Beispiel (Kalibrierung −14,4° gegen 15° Versatz) um 95,8 Prozent. Diese Zahl folgt nur aus der gewählten Kalibrierung (bei −15° wären es 100 Prozent) und ist kein Befund über ein reales Messnetz; das Modell setzt reelle, phasengleiche Amplituden voraus. Das Messnetz unterscheidet Plus-, Minus- und Nullausgang sowie dunkle und zu stark nichtreelle Eingänge. Eine rein optische Schaltwirkung des nativen HC bleibt offen. [Photonische Auslese](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hc_photonik_2026_12_01/README.md)

Ein invertierbarer Weyl-Partner des H300-Zyklus scheitert auf sieben komplexen Richtungen. Aus Richtungen und Strömen entsteht ein partieller Partner mit Rang sechs ohne Fano-Gerade und Rang drei auf der Geraden. Beide erfüllen die Relation auf ihrem Teilraum. Eine Dynamik, die die Lage auswählt, bleibt offen. [Weyl-Partner](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/Weyl_Partner_Generationen.md)

Zwei unabhängige Zeitfelder erlauben eine kalibrierte relative Rapidität auch ohne elektromagnetischen Hintergrund. Eine Vierform im Nullflusssektor liefert ein relatives Winkelpotential. Bosonische Schleifen und ein erlaubter Gegenoperator können das Minimum verschieben. Der Austausch schwerer Seesaw-Singuletts schützt eine Auswahlregel, während das für den Zielüberlapp nötige Verhältnis der Leptonkopplungen frei bleibt. [OP1/OP4-Erkundungen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op1_op4_variationsansatz/README.md)

Der Planck-Vergleich betrifft eine Dichtehierarchie. Aus ihr ergeben sich bei eingesetztem kosmologischem Wert unterschiedliche Energieskalen je nach physikalischer Definition. Ein Beobachterwechsel ändert die skalare Vakuumdichte nicht. Für HS(0) sind weiterhin eine Polmasse und eine Materiekopplung zu bestimmen. [Frame- und Planck-Vergleich](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/gedankenexperiment_proben_2026_11_26/Frame_Planck_Austausch.md)

### OP1 und OP4: Vakuumausrichtung und Neutrino-Auslese (30.11.2026, Erkundung)

Zwei gekoppelte Flavons können in einem elektroschwach eichinvarianten Zweifamilienmodell ein stabiles Vakuum bilden. Ihre relative Ausrichtung bestimmt den Überlapp $|U_{e2}|^2$. Ein schwerer Skalar erzeugt die dafür gewählte gemischte Quartik auf Baumebene. Die Verbindung mit $\beta_{\mathrm{sym}}^2$ setzt die Feldzuordnung $(p,q)\propto(B,\sqrt{E^2-B^2})$ voraus und verwendet eine kalibrierte Kopplung.

Mit festen Flavon-Hintergründen senken der Ein-Schleifen-Lauf und das endliche Seesaw-Matching den Überlapp beim Übergang zu niedrigeren Skalen. Im Beispiel mit illustrativen, unphysikalisch großen Yukawa-Kopplungen ($y_e\approx 0{,}02$ statt etwa $3\cdot10^{-6}$, ohne $\tau$) sinkt er von 0,3018 auf 0,3014; die eingestellte Kopplung $g$ verschiebt sich dabei von etwa 0,6965 auf 0,6953. Mit realistischen Yukawas ist der Lauf unterhalb der Schwelle verschwindend klein (Größenordnung $10^{-8}$); die Zahlen zeigen nur die Richtung, nicht die Größe. Alle Kopplungen sind auf den H9-Wert kalibriert, keine ist hergeleitet. Ein einzelnes schweres Neutrino gibt zudem nur ein massives leichtes Neutrino; das Register braucht zwei. Python und Wolfram stimmen bei den geprüften Formeln überein. Feldzuordnung, vollständige Rückwirkung und Einbettung in drei Familien bleiben offen. [Erkundung und Rechenausgaben](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/417472a62c9ebc5794b63cc6685e6e283de3cfb0/notes/research/op1_op4_variationsansatz/README.md).

### OP1: Läuft β_sym mit der Zeit? (01.12.2026, Test H323/k546)
**Trägt teilweise; teilweise nicht blind; Register unverändert.** Idee des Autors: β_sym ist vielleicht nur die heute gemessene Geschwindigkeit. Python und Wolfram stimmen überein.

- Der Bestand hat keine Bewegungsgleichung für β(t). Notiert ist nur Ausweg (b) aus v4.8.0-r17 (β² = Ω_M(z), β fällt); gewählt ist Ausweg (a) (H96: Ω_M = β² nur heute).
- Der Weinberg-Winkel hängt steil an β: d ln sin²θ_W/d ln β = −2,06. Ein Lauf auf kosmischer Zeitskala (Rate x = d ln β/d ln t von der Ordnung 1) verschiebt sin²θ_W um etwa 10⁻¹⁰ je Jahr.
- Hängt α daran (g und v fest), liegt das beim 10⁷-Fachen der Atomuhren-Grenze und beim 10⁶-Fachen von Oklo; zulässig wäre |x| < 7·10⁻⁸. Hängen die Fermionmassen daran (α und m_Z fest), ist es das 5·10⁵-Fache; zulässig |x| < 2·10⁻⁶.
- Nicht gebunden ist ein Lauf nur, wenn α und G_F fest bleiben und g genau mitläuft. Das wäre eine neue Setzung, ebenso die Bewegungsgleichung, die Zeit-Zuordnung und „Zählpostulat gilt nur heute“. Die Grenzen sind als Größenordnungen angesetzt.
- Nachträglich: Mit β² = Ω_M(z) hätte die Massenformel H102 für z > 1,36 keine Lösung mehr. OP1 bleibt offen; die Wahl zwischen Ausweg (a) und (b) liegt beim Autor. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/beta_lauf_h323/Ergebnis_H323_Beta_Lauf.md)

### OP1: Spin-Leiter der Zählregel (01.12.2026, Erkundung H321/k545)
**Erkundung, kein Test; Register unverändert.** Plan mit Lesarten, Katalog und Schwelle vorab festgelegt; Python und Wolfram stimmen überein.
- Schneidet man die Zählregel bei j_max ab, läuft β geometrisch auf β_sym zu: 0 (j = ½), 0,4754 (j ≤ 1), 0,5231, 0,5385, 0,5446, …; das Verhältnis der Zuwächse geht gegen 2^(−γ_L/√3) = 0,4741. Ab j_max = 9/2 liegt β im Fenster von m_W.
- R gehört zur Regel mit nur Spin ½, M zur vollen Regel; für P und T gibt es keine Zählregel. Das ist γ_M = γ_L·γ_string in anderer Gestalt, keine Leiter der vier Frames.
- Keine Stufe des Turms ist ausgezeichnet (Dimensionen 2, 4, 8, 16 und k = 2ⁿ geprüft). Katalog: 0 Treffer bei 10 Zielen, Kontrolle 1 von 60. Die Stufe j_max = 5 liegt 7·10⁻⁶ unter ½ ln 3, Zufallsmaß 0,17: kein Gewicht.
- Lesart: β_sym ist im Zählpostulat die Summe der Beiträge aller Spins über dem kleinsten, keine gehaltene Geschwindigkeit. Mit H319 und H320 ist der Strang „Grund für β_sym“ aus dieser Richtung ausgeschöpft. [Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/spin_leiter_h321/Erkundung_H321_Spin_Leiter.md)

### OP1: Steht ein Halte-Fluss für M in der Feldgleichung? (01.12.2026, Test H320/k544)
**Widerlegt** (Vorab d77ce3a; Wirkung von J auf D_θ blind; Python und Wolfram stimmen überein). Folgetest zu H319.
- Von vier Fortsetzungen des Frame-Tauschs J auf die Sedenionen erhält nur die in der Sprache ℂ ⊕ ℂ⁷ (Kern z ↦ i·z̄, Richtungen w ↦ i·w̄) die Form der Feldgleichung. Sie kehrt L(e₈) um, lässt L(e₈)L(u) bis auf θ ↦ −θ fest und führt D_θ in D_−θ über, mit Spiegelung von x_n und x₈.
- Der Tiefen-Erzeuger ist darunter gerade (antilinear, wie der Bestand J_B führt) oder gemischt (linear), nie ungerade. Ein J-ungerader Fluss, der M und T hält (H319), steht in D_θ nicht.
- Ein solcher Fluss hätte seinen festen Punkt bei tanh(η_m/2), unabhängig von der Tiefe; M verlangte eine zeitartige Mode mit v_m = 0,8440, die Lesart ½ ln 3 dagegen eine lichtartige Mode und die feste Tiefe. Beide Bilder schließen sich aus.
- Kein Gewicht des Bestands trifft 0,8440 (0 von 12 Kandidaten, Kontrolle 0). Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/j_ungerader_fluss_h320/Ergebnis_H320_J_ungerader_Fluss.md)

### OP1: Gilt c nur im Materie-Frame, und was geschieht bei β_sym → 0 und β_sym → c? (01.12.2026, Test H319/k543)
**Trägt teilweise** (Vorab 04e95fd, Nachtrag c820d76; überwiegend nicht blind, Zahlen der Ränder, der Zählregel und der Moden blind; Python und Wolfram stimmen überein). Idee des Autors.
- c ist im Modell in jedem Frame gleich: Der Lichtpunkt t = 1 ist unter jedem Schub und unter dem Tausch J fest, auch in den Karten von R und T. Zwischen R und M ändern sich die Zählgröße (γ_string = 0,1274 gegen γ_M = 0,2375) und das Verhältnis |B|/|E|, nicht c. M bewegt sich mit 0,5494 c gegen R; zwei Frames ±β haben gegeneinander 0,8440 c.
- β_sym → 0 ist die Welt, in der nur Spin ½ zählt (Zählregel mit k_max = 1 gibt exakt β = 0): θ_W = 45°, m_W = 64,48 GeV, kein Materieanteil, keine Sonnenmischung, m_τ(H102) = 1541 MeV. Spin 1 liefert schon β = 0,4754, ab j = 10 steht der Wert auf acht Stellen.
- β_sym → 1: M und T fallen auf den Lichtpunkt, m_W → m_Z. Der β-Block bricht vorher: bei β = 0,9219 werden zwei Leptonmassen gleich (m_τ → ∞), bei 0,9889 wird sin²θ₁₂ > 1.
- Halten: Jeder Fluss, der unter J sein Vorzeichen wechselt (Drehung plus Dehnung), hat ein von J vertauschtes Paar fester Punkte. Mit Dehnung : Drehung = 1/0,8440 sind das M (zieht an) und T (stößt ab). Das Gewicht ist β in anderer Schreibweise und steht nicht im Bestand; die Feder des Hauptkorpus hält jede Lage. Kein Grund für den Wert.
- Lichtartige Mode (H318): Sie ist nicht der Grenzfall β_sym → 1. Über alle Moden liegt β bei fester Tiefe ½ ln 3 nur zwischen ½ (ruhende Mode) und 0,6122; das Fenster von m_W verlangt v_m zwischen 0,9958 und 1,0087. Der Faktor i zwischen Koide-Kern und Lichtpolarisation ist die Abbildung t ↦ it, die den Tausch J in die Tachyon-Abbildung überführt und die festen Punkte ±1 und ±i vertauscht; der Koide-Kern liegt auf dem Lichtpunkt der Höhenlinie (wie in r63). Der Bestand hält beide Abbildungen auseinander, der Faktor bleibt gesetzt.
- Register bleibt beim Zählpostulat, OP1 offen. Weggabel beim Autor (Empfehlung: Strang angehalten lassen). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/beta_grenzfaelle_h319/Ergebnis_H319_Beta_Grenzfaelle.md)
### Steriles Teilchen ohne Ladungen (02.12.2026, Test H340/k567)
Auftrag des Autors nach H339 („dann prüfe so ein Teilchen“). **Urteil nach Vorab: widerlegt.** In ℂ⊗𝕊 hat kein Zustand für alle drei
Kopien die Ladung 0 (gemeinsamer Kern der drei Ladungen ist leer, exakt). Farblos sind genau e₀, e₇, e₈, e₁₅. Davon gehören drei Richtungen
zu den Kopien, mit je einem Neutrino ν_k = (e₀ + i·u_k)/√2. Der einzige farblose Rest ist e₈, und der hat in jeder Kopie die mittlere
Ladung ½ und ist kein Ladungszustand. e₈ ist der Partner von e₀ im Kern (G e₈ = 3/2 e₀) und die Einheit der Zeit (H325). Er koppelt an
alle drei Neutrinos gleich stark (3/(2√2) über G), ist aber kein Teilchen mit Ladung 0. Seesaw: Ein Singulett gibt nur eine leichte Masse
ungleich null, H227 braucht drei. Ein steriles Neutrino müsste also neu gesetzt werden und hätte keine Zahl aus dem Bestand. Für ein
gesetztes steriles Neutrino gelten die üblichen Grenzen (N_eff, Σm_ν, Kurzbasis, Röntgenlinie). OP4 offen, Register und H227
unverändert. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/steriles_teilchen_h340/Ergebnis_H340_Steriles_Teilchen.md)

### Vierte Generation, schwer oder extrem leicht (02.12.2026, Test H339/k566)
Frage des Autors: Was passiert, wenn man vier Generationen zulässt, und könnten unsere drei schon die zweite bis vierte sein?
**Urteil nach Vorab: widerlegt.** Vier Generationsfelder erfüllen die Prüfgleichung nur, wenn alle vier dieselbe Phase haben. Dann lägen
sie in einer Kopie und hätten gleiche Massen (K = ¼). Tragen drei Felder die Kopienphasen, bleibt Rest² = (35 + cos 12α)/36 ≥ 17/18 für
jede vierte Phase. Die Drehung der Richtungen ist nur bei 0°, 120° und 240° eine Symmetrie des Produkts (Ordnung 3, wie die Kubik der
Kopien in H138). Nach unten gibt es keinen Platz: In der Brannen-Form ist das Glied unter dem Elektron das τ, und Koide von (e, μ) aus
liefert 3,32 MeV oder τ, nie etwas unter m_e (Neutrinos: 5,43 meV oder ν₃). Daten: Ein viertes leichtes aktives Neutrino steht gegen die
Z-Breite bei 136σ. Eine sequentielle schwere Generation verstärkt die Higgs-Produktion um den Faktor 8,6. Die Koide-Kette nach oben
(nachträglich) gäbe ein geladenes Lepton bei 43,7 GeV, das LEP ausschließt. Möglich bleibt nur ein steriles Singulett ohne Ladung; es ist
keine Generation und ändert das Register nicht. Eine Papier-Erwartung der Vorab-Notiz (Phasen im Abstand π/2) war falsch und ist im
Ergebnis berichtigt. OP4 offen, Register und H227 unverändert. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierte_generation_h339/Ergebnis_H339_Vierte_Generation.md)

### Zweiter Tausch: Kern gegen Richtung (02.12.2026, Test H338/k565)
Auftrag des Autors (Weggabel H337). **Urteil nach der Vorab-Regel: widerlegt, nur Umbenennung.** Die Regel, wann ein Fund nur eine
Umbenennung ist, war vorab festgeschrieben. Den Tausch von Kern- und Richtungsanteil (ρ ↦ 1/ρ, bei Quarks χ ↦ χ + 90°) gibt es im Bestand:
Es sind die Multiplikationen mit den farblosen Richtungen e₇ und e₁₅, allein oder zusammen mit der Konjugation oder dem ersten Tausch. Er ist
das ursprüngliche Postulat J („gleiche Norm“, H155 bis H158). Er wirkt aber auf dem Leptonblock und auf den Quark-Produkten gleich, mit
demselben festen Punkt ρ = 1, und **keine dieser Abbildungen ist eine Symmetrie der Feldgleichung** (0 von 18), auch nicht bei den Leptonen.
Auf den Quarkfeldern selbst gibt es nur die Vierteldrehung J_c: Jede Abbildung des Bestands, die ein Quark-Bild erhält, vertauscht mit J_c
(216 von 216), der Drehsinn der Ladung lässt sich nicht umkehren. Feste Produkte geben K_q = ½; 0,512; 0,556; ⅔; 1; 2,821, kein Treffer
(Kontrolle 0 von 13). Folge für das Bild: K = ⅔ der Leptonen ist K = ⅓ + ρ/(6·cos²κ) mit κ = 45° aus dem ersten Tausch (Symmetrie von D_θ)
und ρ = 1 aus dem Startfeld (gesetzt, H247). Die Frage „warum weichen die Quarks ab“ ist dieselbe wie „warum ist bei den Leptonen ρ = 1“.
Berichtigt eine Formulierung in H337: Der Fluss dreht Kern und Richtung des Produkts gegenläufig (Kernwinkel 180° − t/2, Richtungswinkel
δ₀ + t/2); K_q bleibt. Die Notiz enthält die Bilanz H335 bis H338 (Kreis geschlossen) und die Empfehlung, den Strang anzuhalten.
Festschreibung H333 und Register unverändert, OP3 und OP4 offen. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zweiter_tausch_h338/Ergebnis_H338_Zweiter_Tausch.md).
### Ladungsphase und Fluss der Feldgleichung (01.12.2026, Test H337/k564)
Auftrag des Autors (Weggabel H336). **Urteil nach der Vorab-Regel: trägt teilweise; für die Quarkzahlen ist der Befund negativ.** Die
Feldgleichung legt die Ladungsphase χ nicht fest, ihr Fluss erzeugt gar keine. Auf dem farbigen Block ist G = ½·L(e₈) und der Kopienwechsel
ψ = S(−4π/3); auf jedem Quark-Bild gilt [G, J_c] = 0 und G = ½·σ·J_c mit einer Involution σ, die jeder Tausch umkehrt. Für ein tauschfestes
Feld a ist exakt a·S(t)a = −cos(t/2) + sin(t/2)·e₈, also reiner Kern ohne Richtungsanteil und K_q = ⅓ längs des ganzen Flusses (erwartet
war das Gegenteil). Alle 22 vorab aufgezählten Abbildungen des Bestands geben ⅓ oder keinen Wert; ⅓ liegt 377σ unter K_d und 693σ unter
K_u, Kontrolle 0 von 13. Nachträglich: Für b = exp(χ·J_c)·S(t)·a ist **K_q = ⅓ + tan²χ/(6·cos²(t/2))**. Der Tausch der Feldgleichung
spiegelt den Kernwinkel t/2 an 45° und lässt χ fest; bei t/2 = 45° ist χ genau der Winkel θ aus k376 (Leptonen 45°, Down 48,11°,
Up 52,21°). Der in k376 „J“ genannte Tausch tan θ ↦ 1/tan θ wäre χ ↦ 90° − χ und ist ein anderer Tausch als der der Feldgleichung; diese
enthält G, aber nicht J_c. Die Notiz enthält die Bilanz der Setzungen H335 bis H337 (zwei gemessene Zahlen am Anfang, zwei freie Winkel am
Ende) und die Weggabel für den Autor (Empfehlung: Strang anhalten). Festschreibung H333 und Register unverändert, OP3 und OP4 offen. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ladungsphase_fluss_h337/Ergebnis_H337_Ladungsphase_Fluss.md).
### Kopienfeste Größe der Quarks (01.12.2026, Test H336/k563)
Auftrag des Autors (Weggabel H335). **Urteil: trägt teilweise.** Im farbigen Block lässt der Kopienwechsel ψ keinen Vektor fest; kopienfest
sind erst Größen zweiten Grades (36 quadratische Formen, 4 je Quark-Bild), und auf ihnen wirken alle Tausche gleich. Geprüft ist das
Sedenionen-Produkt zweier Felder desselben Bilds (Lesart, gesetzt): Es liegt ganz im Leptonblock und hat einen kopienfesten Kern; die
Bilder und der Leptonblock multiplizieren sich wie Quaternion-Einheiten. Für zwei tauschfeste Felder ist exakt
a·b = −cos χ + sin χ·d, ohne e₈-Anteil, also ein leptonartiges Feld mit reellem Kern und **K_q = ⅓ + tan²χ/6**. Der Winkel χ ist die
relative Ladungsphase der zwei Felder (b = exp(χ·J_c)·a) und bleibt frei. Nicht erfüllt: Der Tausch legt keinen Wert fest, K_q ist gerade
in χ und trennt Up und Down nicht. Die offene Wahl ist von zwei gemessenen Zahlen (K_d, K_u) zu zwei freien Ladungsphasen gewandert; offen
ist, woher das zweite Feld kommt und ob die Feldgleichung χ festlegt. Ein erster Lauf hatte K3 wegen eines zu groben Gitters fälschlich als
erfüllt gemeldet (aufbewahrt, berichtigt). Festschreibung H333 und Register unverändert, OP3 und OP4 offen. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kopienfeste_groesse_quarks_h336/Ergebnis_H336_Kopienfeste_Groesse_Quarks.md).

### Frame-Tausch auf dem farbigen Block (01.12.2026, Test H335/k562)
Auftrag des Autors (Weggabel H334; offene Frage aus k376: warum ist der Frame-Tausch nur bei Quarks gebrochen?). **Urteil: trägt teilweise.**
An der Feldgleichung ist der Tausch bei den Quarks nicht gebrochen: Die Tausche X = ψ^k·S(θ₀)·C aus H322 und J3 aus H320 lassen jedes der
drei Bilder des Leptonblocks (H328) fest und sind dort exakte Spiegelungen. Sie halten K = ⅔ bei den Leptonen fest, weil der Kern (1, e₈)
unter dem Kopienwechsel ψ fest ist: Alle zulässigen Tausche geben denselben Kernwinkel 45°. Die Quark-Bilder haben keinen solchen Anteil.
Ihr „Kernbild“ dreht ψ um 120°, und die feste Achse hängt an der Kopie (45°, 105°, 165°). Eine kopienfeste Größe K gibt es auf den Bildern
nicht; die übertragene Ablesung gibt für ein Feld und seine Kopien drei Werte (⅔; 0,512; 2,821). Nicht erfüllt: Es folgt keine Zahl für
K_d, K_u, und jeder Tausch vertauscht mit der Ladung Q_* (ein tauschfestes Feld ist halb Up, halb Down), trennt Up und Down also nicht.
Berichtigung zu H178: „J² = −1 auf den Farbrichtungen“ gilt in den Sedenionen für keinen der Tausche; die Lesart bleibt, der Grund ist der
fehlende kopienfeste Anteil. Offen ist jetzt: welche kopienfeste Größe der Quarks K ersetzt und welcher ladungsungerade Term sie festlegt.
Festschreibung H333 und Register unverändert, OP3 und OP4 offen. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/frame_tausch_quarks_h335/Ergebnis_H335_Frame_Tausch_Quarks.md).

### Mechanismus für die Reihe K = ⅔, ¾, 8/9 gesucht (01.12.2026, Erkundung H334/k561)
Auftrag des Autors nach H333. **Erkundung, kein Test; Einstufung nach vorab festem Plan: nichts gefunden.** Die Reihe hat kompakte Formen:
1 − K = ⅓, ¼, 1/9; K/(1 − K) = 2, 3, 8; und mit T = 1/(3K − 1) die arithmetische Folge **T = 1, 4/5, 3/5, also T = 1 − t/5** mit t = 0, 1, 2
(dreifache Ladung modulo 1). Das ist die einzige exakte Gerade unter 50 Prüfungen (zehn Formen × fünf Kenngrößen der Sektoren), aber 23 %
aller Paare einfacher Brüche (Nenner ≤ 12) haben mindestens eine solche Gerade; die Schwelle war 5 %. Die Zahl 5 kommt im Bestand nur als
Zählung vor (hermitesche 3×3-Formen mit Dreiersymmetrie über ℍ), nicht als Herleitung. In der Sprache von k376 liegen die Quarks um t
Fünftel neben dem J-festen Lichtpunkt (tan²θ = 5/4, 5/3). Strukturpunkt: In allen geprüften Kenngrößen unterscheidet Up und Down nur die
Ladung. Zwei Berichtigungen: Die Nähe von K zu ¾ und 8/9 steht schon in k376 (26.11.), und der in der Rechnung benutzte Ladungsoperator
Q(e₈) = ½ + (i/3)·G ist nicht Q_* des Bestands (gleiches Spektrum, anderer Operator). Ein Mechanismus müsste die Linearität in der Ladung,
die 5, die Skala M_Z und die Spannung zu den Daten erklären. Festschreibung H333 und Register unverändert. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/mechanismus_koide_reihe_h334/Erkundung_H334_Mechanismus_Koide_Reihe.md).

### Vermutung K_Down = ¾, K_Up = 8/9 festgeschrieben und geprüft (01.12.2026, Test H333/k560)
Wahl des Autors nach H332. **Die Vermutung ist gesetzt und nachträglich motiviert** (gesehen in H329 und H332; kein Mechanismus im Bestand):
mit K = Σm/(Σ√m)² im MS-bar-Schema bei μ = M_Z sei K_Down = ¾ und K_Up = 8/9, neben K = ⅔ für die geladenen Leptonen. Geprüft an FLAG 2024
(m_s/m_ud = 27,227(81), m_u/m_d = 0,465(24), m_c/m_s = 11,766(30)), m_b/m_c = 4,578(8), PDG 2025 und der Umrechnung auf M_Z nach Huang und
Zhou. **Urteil nach vorab fester Regel: Spannung.** K_Down = 0,74889 ± 0,00046 (2,4 σ unter ¾), K_Up = 0,88743 ± 0,00096 (1,5 σ unter 8/9),
zusammen p = 0,017. Nicht widerlegt (kein Abstand über 3 σ). Gegenüber H332 ist der Fehler von K_Down stärker geschrumpft, als der Wert sich
¾ genähert hat. Es gibt keine gemeinsame Skala, bei der beide Gleichungen besser stimmen als bei M_Z: Nach oben wird Up besser und Down
schnell schlechter (−12 σ bei 10⁵ GeV). Die Vermutung verlangt **m_u/m_d = 0,555 ± 0,029** (gemessen 0,465(24)) und
m_t(M_Z)/m_c(M_Z) = 278,7 (gemessen 270,7 ± 5,2). Neu entschieden wird mit derselben Regel, sobald sich ein Fehler halbiert, spätestens zum
31.12.2030. Register unverändert, OP3 offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/koide_quarks_h333/Ergebnis_H333_Koide_Quarks_Brueche.md).

### Rückwärtssuche nach einer Beziehung zwischen Up und Down (01.12.2026, Erkundung H332/k559)
Wahl des Autors nach H331. **Erkundung, kein Test;** Größen, Kandidaten (37 Werte), Toleranz (1 % bei M_Z) und Zufallskontrolle standen vorab
fest. Kennzahlen bei M_Z: Down K = 0,74779, T = 0,80427, δ = 0,1001; Up K = 0,88762, T = 0,60137, δ = 0,0518 (Leptonen ⅔, 1, 0,2222). Von 32
Größen treffen elf einen Kandidaten; 2000 erfundene Paare treffen im Mittel 6,3, und 8,4 % von ihnen treffen elf oder mehr. Das liegt unter
der vorab gesetzten Schwelle. Die elf Treffer sind nicht unabhängig: **Alle folgen aus K_Up ≈ 8/9 und K_Down ≈ ¾** (T ≈ 3/5 und 4/5), der
schon in H329 gesehenen Stelle; die Messwerte liegen 1,5 und 2,0 Standardabweichungen darunter. δ trifft nichts (δ_Up/δ_Down = 0,517; die
Halbierung ist seit H177 widerlegt). Bei den (E, B)-Paaren aus H331 hat keine feste Beziehung in zwei Fassungen den besten Rang. Ergebnis:
keine Beziehung, die sich vom Zufall abhebt. OP3 bleibt offen, Register unverändert. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts_up_down_h332/Erkundung_H332_Rueckwaerts_Up_Down.md).

### Elektrisches und magnetisches Feld als zwei Eingaben (01.12.2026, Test H331/k558)
Idee des Autors nach H330. **Urteil: trägt teilweise** (erster Lauf blind in den Zahlen, zweiter nicht). Modell (gesetzt, nicht im Bestand):
A = G + B·X + i·E·Ψ_k auf dem Block der Kopie, mit dem Wörterbuch aus H296 (B dreht um die Achse des Kerns, E schiebt in der
Richtungsebene). **Zwei Eingaben reichen:** In vier von acht Fassungen gibt es Felder (E, B), die beide Massenverhältnisse von Up treffen,
und andere für Down (je 144 Lösungen, PDG-Skalen und M_Z). Das sind zwei freie Zahlen für zwei Messwerte, ein anderer Name für (K, δ).
**Mit weniger freien Zahlen trägt es nicht:** Im Lichtfall |E| = |B| bleibt m₃/m₂ unter 44 (Quarks: 45 bis 272), es gibt keine Lösung. Als
E/B-Spiegel von Up (vier feste Abbildungen, darunter J_B) wird Down in 1152 Vorhersagen nie getroffen; an verschobenen Zielen gibt es 13,5
Treffer je Ziel. Nachträglich: Alle 288 Lösungen sind magnetisch dominiert (E² − B² < 0, |E/B| im Median 0,045); nicht gewertet. Zwei Pannen
sind in der Notiz offen gelegt (unvollständige Suche im ersten Lauf; ein falscher Zielwert in der Wolfram-Gegenprobe). Bilanz H329 bis H331:
Die offene Wahl ist von (K, δ) über einen Kopplerwinkel und g zu (E, B) gewandert, ohne dass je weniger freie Zahlen als Messwerte übrig
blieben. OP3 bleibt offen, Register unverändert. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/e_b_eingaben_h331/Ergebnis_H331_E_B_Eingaben.md).

### Kopplung zwischen Feld und gespiegeltem Feld in der Feldgleichung (01.12.2026, Test H330/k557)
Folgetest zu H329 nach Rückfrage beim Autor. **Urteil: widerlegt** (teilweise nicht blind). Modell (gesetzt, nicht im Bestand): Der Erzeuger
der Entwicklung ist G_g = G + g·Ψ_k mit dem Spiegel der eigenen Richtung, Ψ_k = R(n_k) oder L(n_k); Feld aus dem reellen Feld an den festen
Stellen θ = π/6 und π/3; Ablesung wie H247. Der Term ist wohldefiniert: schiefsymmetrisch, der Block V_k = span(1, e₈, n_k, e_{n_k+8}) bleibt
fest, die Frequenzen 3/2 und ½ werden zu √(1 + g²) ± ½ (von rechts) bzw. √(¼ + g²) ± 1 (von links). K lässt sich über ⅔ heben, aber nur bis
0,810. Down (0,73 bis 0,75) wird in einer von vier Fassungen erreicht, **Up (0,85 bis 0,89) in keiner**. Mit g an m₃/m₂ angepasst ist m₂/m₁
für Up 1 bis 7 statt 506 bis 589; für Down gibt es zwei Einzeltreffer auf einen Faktor 2, an verschobenen Zielen im Mittel 1,5. Kein
Doppeltreffer. Nachträglich: g = β trifft für Down das große Verhältnis und K, das kleine nicht (Faktor 3), an einem Nulldurchgang; grobe
Zufallsquote 0,6, kein Hinweis. Bilanz H328 bis H330 in der Notiz: Der Spiegel ist ein Strukturbefund, für die Massen liefert er in zwei
Lesarten nichts. OP3 bleibt offen, Register unverändert. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lichtkopplung_feldgleichung_h330/Ergebnis_H330_Lichtkopplung_Feldgleichung.md).

### Massen im eigenen und im gespiegelten Sektor, Licht als Koppler (01.12.2026, Test H329/k556)
Idee des Autors nach H328. **Urteil nach der Vorab-Regel: trägt teilweise; für die Quarkmassen negativ** (teilweise nicht blind). Der Bestand
hat keine Regel „Licht koppelt zwei Sektoren“ für Massen; geprüft ist die Lesart „Ablesung am gespiegelten Feld“ mit sieben festen Kopplern.
Die Ablesung im eigenen Sektor ist a_k = Re z + cos φ_k (H247), am gespiegelten Feld exakt **b_k = Re z − cos φ_k** für den Spiegel mit der
eigenen Richtung der Kopie (L(n_k) oder R(n_k)), sonst null: derselbe Kern, der Richtungsteil umgekehrt (δ ↦ δ + π). Ein balancierter
Koppler trennt damit Kern und Richtung: a + b = 2·Re z (drei gleiche Massen), a − b = 2·cos φ_k (kein Kern). Von 448 Kombinationen trifft
keine die Verhältnisse von Up oder Down auf einen Faktor 2 (PDG-Skalen und M_Z); an verschobenen Zielen gibt es 2,4 Treffer je Ziel. Quarks
bräuchten einen Kernanteil zwischen Lepton-Wert und null, T = 0,80 (Down) und 0,60 (Up) bei M_Z, also Kopplerwinkel von 3° und 7°; dafür
hat der Bestand keine Quelle, und ein freier Winkel ist nur ein anderer Name für K. Die Nähe von T zu 4/5 und 3/5 ist nachträglich und
skalenabhängig (0,84 und 0,65 bei PDG-Skalen). OP3 bleibt offen, Register unverändert. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/massen_spiegel_licht_h329/Ergebnis_H329_Massen_Spiegel_Lichtkoppler.md).

### Sind Leptonen und Quarks Spiegelbilder voneinander? (01.12.2026, Test H328/k555)
Idee des Autors. **Urteil: trägt teilweise** (teilweise nicht blind). Für die Familienstruktur ja: Die Rechtsmultiplikation mit einer
farbigen Einheit, R(e_c), bildet den Leptonblock H_n = span(1, e₇, e₈, e₁₅) auf einen 4-dimensionalen Teil des farbigen Blocks ab und kehrt
alle drei Familien-Achsen um (R(e_c)·R_a = −R_a·R(e_c) für a = 7, 8, 15). Unter 96 Kandidaten gibt es nur Spiegel, keine Drehung. Die Bilder
sind **genau drei** paarweise senkrechte Räume, span(e₁, e₆, e₉, e₁₄), span(e₂, e₅, e₁₀, e₁₃), span(e₃, e₄, e₁₁, e₁₂), zusammen der ganze
farbige Block; ob sie die drei Farben der su(3)_c sind, ist nicht geprüft. Für alles, was am Fluss hängt, nein: G·ψ = −⅓·ψ·G auf dem Kern
und −ψ·G auf den Richtungen, das Bild hat keinen Kernanteil, die Koide-Ablesung ist dort nicht definiert. Quarks sind in dieser Struktur
„Leptonen ohne Kern“; das erklärt den Drehsinn −2 gegen +1 aus H326. Ob der Spiegel die Zeit-Einheit umkehrt, hängt daran, ob der
Zeitumkehr-Spiegel dabei ist. Frame-Tausch J3 und C lassen die Blöcke fest. **S1 bleibt gesetzt**, Quarkmassen und CKM-Winkel folgen nicht.
Register unverändert. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lepton_quark_spiegel_h328/Ergebnis_H328_Lepton_Quark_Spiegel.md).

### Gibt die Feldgleichung D_θ eine Zeitrichtung längs G vor? (01.12.2026, Test H327/k554)
Anlass: Weggabel 3 aus H325, Angriff auf die Setzung „die Zeit des Zweigs läuft längs des Flusses von G“. **Urteil: trägt teilweise**
(überwiegend nicht blind). G ist exakt der Erzeuger der Familie: **D_θ = S(θ)·D₀·S(−θ)**. Für jede Rate c und jeden Anfangswert gibt es eine
Lösung, die sich in x₀ längs des Flusses entwickelt, f = S(c·x₀)·exp(c·x₈·(½ + T₈))·F₀, mit den Tiefenraten +3c/2 (Kern) und −c/2
(Richtungen); gleichwertig ist ein Zusatzterm, D₀g + c·G·g = 0. In D_θ selbst steht dieser Term nicht, c ist frei. Mit Minkowski-Zeit laufen
Kern und Richtungen lichtartig in entgegengesetzte Richtungen durch die Tiefe; die Polarisation 1 − i·e₈ aus H318 ist der Kern-Anteil mit
I = +i. **Die Richtung gibt die Gleichung nicht vor:** Von vier Symmetrien kehren zwei den Fluss um, und beide kehren die Tiefe x₈ um.
„Zeit längs G“ ist gleichbedeutend mit einer Orientierung der Tiefe. Die Ergebnis-Notiz enthält die Bilanz der Setzungen für H324 bis H327:
Jeder Test hat das offene Vorzeichen an eine andere Orientierung gebunden, keiner hat einen absoluten Anker geliefert. Register unverändert,
OP4 und OP1 offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zeitrichtung_dtheta_h327/Ergebnis_H327_Zeitrichtung_Feldgleichung.md).

### Sind die Struktur aus H125 und die Zeit-Einheit R(e₈) dieselbe Aussage? (01.12.2026, Test H326/k553)
Anlass: Weggabel 2 aus H325. **Urteil: trägt teilweise** (teilweise nicht blind). Beide Befunde stehen im selben Raum mit derselben Tafel.
Mit T_a = −L(e_a)R(e_a) (+1 auf span(1, e_a), −1 sonst) ist das Blockvorzeichen von H125 exakt **Σ = T₇T₈T₁₅**, also dreimal „L gegen R“;
unter allen 35 Tripeln gilt das genau für die sieben Tripel durch e₈. Längs des Flusses S(θ) = exp(θG) dreht die Familie
(R₇ → R₁₅) **mit −2 auf dem Leptonblock und +1 auf dem farbigen Block**; der Spiegelzweig kehrt beide um. Das relative Vorzeichen von H125
ist damit an die Zeitrichtung gebunden statt an eine gemeinsame abstrakte Einheit i. Für Leptonen folgt die Seite R der Familie aus der
Zeit-Einheit (nur (R, R, R) schließt mit ihr), für Quarks nicht (vier Wahlen, λ = ±2). **S1 bleibt gesetzt:** Die Phase der Richtungsfelder,
aus der H325 das Lepton-Vorzeichen liest, ist auf allen Richtungen −θ/2; zwischen Kopien-Wörterbuch (drei Richtungen) und Familien-Wörterbuch
(Dublett) gibt es im Bestand keine Abbildung. Register unverändert, OP4 offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/s1_zeiteinheit_h326/Ergebnis_H326_S1_Zeiteinheit.md).

### Vorzeichen von δ_CP: Welches gehört zum Zweig unserer Materie? (01.12.2026, Test H325/k552)
Anlass: Weggabel 2 aus H324. **Urteil: trägt teilweise** (im Ergebnis nicht blind; blind waren die Polarzerlegung als Rechnung, die Abzählung
und der Nachtrag). Die Frage ist im Bestand schon einmal beantwortet: H125 legt über die Quarks (Setzung S1, gemessenes J_CKM > 0)
sin δ_PMNS < 0 fest, im vollen Modell 258,5°. Der neue Weg bindet δ_CP an die **Zeitrichtung des eigenen Zweigs**. Die Polarzerlegung ist
eindeutig, G = −I·H mit I = R(e₈) und H positiv (3/2 auf dem Kern, ½ auf den Richtungen): Längs des Flusses S(θ) = exp(θG) laufen Kern und
Richtungen bezüglich I mit positiver Frequenz, bezüglich ±L(e₈) gegensinnig. Aus dem reellen Feld liegt der Im-Baum bei θ = ±π/6, der
Re-Baum bei ±π/3; die Zustände zu ±θ sind Zeitumkehr-Bilder. Die Richtungsphase ist bezüglich I gleich −θ/2. Mit dem ℂ-linearen Wörterbuch
(H295) gibt das Modell k525 **sin δ_CP = −0,97989, δ_CP = 258,49°** relativ zur Zeit-Einheit, in beiden Zweigen und für beide Wahlen des
Flavor-i (Lage (N), 1344/1344 Fälle). Nachtrag k552c: Das Vorzeichen hängt allein an δ_e = δ_I (gleiche Einheit i für Brannen-Phase und
Feldphase); Lage und Matrix-Konvention fallen heraus. **Gesetzt bleiben:** (a) die Zeit des Zweigs läuft längs des Flusses von G aus dem
reellen Feld (neu, Lesart aus H317/H324), (b) positive Frequenz legt i fest, (c) ℂ-lineares Wörterbuch. Die Übereinstimmung mit H125 hat die
Zufallsquote ½. Register unverändert (Vorzeichen „not fixed by the model“, Kandidat 258,5° „mit H125“); die Vorhersage von H125 steht seit dem
24.11.2026. OP4 bleibt offen. [Ergebnis-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/delta_cp_vorzeichen_h325/Ergebnis_H325_Delta_CP_Vorzeichen.md).

### Zeitrichtung: Ist der erste Stoß eine 50:50-Entscheidung? (01.12.2026, Test H324/k551)
**Trägt teilweise** (Vorab d3a5418; überwiegend nicht blind, das Verhalten von G und die Registerzeilen im Spiegelzweig blind; Python mit Qiskit und Wolfram stimmen überein). Frage des Autors.
- HS(0) ist schon die Überlagerung beider Drehsinne zu gleichen Teilen. Eine Überlagerung von +Stoß und −Stoß hat immer die Ladung null, ist also kein Stoß. Als Entscheidung durch einen HC längs der Laufrichtung gibt HS(0) für jede Stärke exakt ½ : ½; die zwei Ausgänge sind Zeitumkehr-Bilder.
- Die Zweige sind von innen nicht zu unterscheiden: Alle 24 Betragszeilen des Registermodells sind gleich (10⁻¹⁴), nur δ_CP wechselt das Vorzeichen (101,5° ↔ 258,5°). Das Vorzeichenbit SÂ ist unter der Zeitumkehr gerade.
- Nichts im Bestand legt die Richtung fest. G ist unter der Zeitumkehr kovariant (C·G·C = −G mit x₈ ↦ −x₈) und bricht nur die Hand (volle Konjugation: Kern : Richtungen −3 : 1 ↦ +3 : 1). Hand und Zeitrichtung sind zwei getrennte Bits. HS(0) ist stabil (Energie minimal, kein Wachstum längs der Tiefe); im üblichen Sinn ist es keine spontane Symmetriebrechung, sondern eine Anfangsbedingung.
- Jeder HC-Ausgang wirkt wie eine Addition von Geschwindigkeiten; nach dem ersten Stoß bleibt das Gewicht des Gegenausgangs stehen (7,80 % für M, der Energieanteil der Gegenwelle aus H312). Endgültig ist die Richtung erst am Lichtpunkt.
- Keine gesetzte Wahl (SÂ, Hand von G, u² = 0) wird an den Stoß gebunden, es folgt keine Zahl. Offen und prüfbar bleibt, welches Vorzeichen von δ_CP zum Zweig unserer Materie gehört (OP4). Register unverändert, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/stoss_entscheidung_h324/Ergebnis_H324_Stoss_Entscheidung.md)

### OP1 und Koide: „t = it“ als Postulat für das ganze Feld (01.12.2026, Test H322/k550)
**Widerlegt als Symmetrie des ganzen Feldes** (Vorab 290e9c3; überwiegend nicht blind, Liste und Zahlen blind; Python und Wolfram stimmen überein). Auftrag des Autors nach H318.
- Der Tausch 1 ↔ e₈ im Kern setzt sich im Bestand fort zu X_T = S(π/3)∘C (Spin-Lift um π/3 mal Konjugation). Er ist eine Involution und führt D_θ in D_(π/3−θ) über.
- Fest unter einem solchen Tausch sind genau die Felder mit Kern bei ±45° und Richtungsphase δ = π/12 + nπ/6. Das ist der Baum: K = ⅔, aber m_e = 0 und m_μ/m_τ = 7 − 4√3 (21 % daneben). Die Daten liegen um den Versatz φ (2,27°) neben dem festen Punkt; der Kern der Daten ist fest, die Richtung nicht.
- Der Tausch ist eine Spiegelung: Er kehrt den Tiefen-Erzeuger um und lässt u² frei. Die lichtartige Mode folgt nicht.
- Haltbar ist nur die eingeschränkte Fassung, als zwei Stücke der Alternativlesart: (T1) Kern tauschfest ⇒ K = ⅔; (T2) Mode an der Wand zu M lichtartig ⇒ u² = 0, mit den übrigen Setzungen β = ½ ln 3 (m_W = 80,3572 GeV).
- Bilanz H317/H318/H322 in der Notiz, Empfehlung: Strang anhalten. Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/postulat_tausch_h322/Ergebnis_H322_Postulat_Tausch.md)

### OP1: Erzeuger quer zur Wand in der Feldgleichung D_θ (01.12.2026, Test H318/k542)
**Trägt teilweise** (Vorab 45ade67; Struktur in 𝕊 blind; Python und Wolfram stimmen überein). Folgetest zu H317, vom Autor gewählt.
- Löst man D_θ nach der Tiefe x₈ auf, ist der Erzeuger M = −L(e₈)⁻¹(a + b·L(u)) mit den Raten a (in x₀) und b (längs der Richtung). In 𝕊 gilt exakt M² = −(a² + b²) für jeden Winkel θ und jede Richtung. Die Produktform aus H317 steht also in der Feldgleichung.
- Mit x₀ = it wird M² = ω² − k². Die Spiegel-Lesart der äußeren Einheit (seit H276 gesetzt) ist gleichbedeutend damit, dass eine Koordinate die Minkowski-Zeit ist. Auf dem Lichtkegel ist die Lösung für jedes Startfeld exakt linear in der Tiefe: u² = 0 heißt „die Mode ist lichtartig“.
- Nicht hergeleitet: dass die Mode zur Wand zu M lichtartig ist, und die Bindung an Koide. Die lichtartige Mode längs der Tiefe hat die Polarisation 1 ∓ i·e₈, der Koide-Kern ist (1 ± e₈)/√2; es fehlt genau ein Faktor i. Das reelle Feld des Bestands liegt im Kern keines Symbols von D_θ.
- Die Notiz enthält die Bilanz der Setzungen H317/H318 (Empfehlung: Strang anhalten; „t = it“ wäre ein Postulat). Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/tiefen_erzeuger_h318/Ergebnis_H318_Tiefen_Erzeuger.md)

### OP1 und Koide: Sind t und it austauschbar, und legt der erste Stoß fest, was Materie wird? (01.12.2026, Test H317/k541)
**Trägt teilweise** (Vorab 6bc9c2d; Teil A nicht blind, Muster mit drei und vier Wänden blind; Python und Wolfram stimmen überein). Idee des Autors.
- Keine bevorzugte Zeitrichtung steht schon im Bestand (HS(0) ist die zeitumkehrinvariante Familie, k253). Die Zeitumkehr allein lässt u² frei.
- „t = it“ als Tausch von Drehung und Schub hat genau zwei feste Lagen: am Kern 45°, also Koide K = ⅔, und am Wand-Erzeuger u² = 0. Der Tausch der Frames J_B ist nicht dieser Tausch (er lässt u² fest). Für das ganze Modell gilt der Tausch nicht: Er würde cos θ_W und sin θ_W vertauschen.
- Blind: Ist der Erzeuger der Wand „Richtung mal Kern“, dann gilt u² = n²·cos 2κ exakt in allen 14 Mustern mit äußerer Spiegelwand (2 bis 4 Wände, alle vier Reihenfolgen); mit äußerer Verdrehung ist u² = n², nie null. Der Null-Fluss liegt also genau beim Koide-Winkel.
- Mit dem gemessenen K = 0,6666645 ± 0,0000051 folgt in dieser Lesart β = ½ ln 3 auf 4·10⁻⁷; das Zählpostulat entspräche einem K, das 117 Standardabweichungen neben dem Messwert liegt.
- Nicht im Bestand: dass die Wand zu M als „Richtung mal Kern“ entsteht (das Feld des Bestands ist additiv, und additiv gibt es bei 45° keinen Null-Erzeuger), und die Spiegel-Lesart der äußeren Einheit. Für u² = 0 allein ist „t = it“ ein weiterer Name; neu ist die Bindung an die unabhängig gemessene Koide-Zahl.
- Register bleibt beim Zählpostulat, OP1 offen. Weggabel beim Autor (Empfehlung: ein Folgetest an der Feldgleichung D_θ). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zeit_tausch_stoss_h317/Ergebnis_H317_Zeit_Tausch_Stoss.md)

### OP1: Hat die Nähe von Zählpostulat und ½ ln 3 einen Grund? (30.11.2026, Test H316/k540)
**Widerlegt** (Vorab e93d2c3; Zahlen blind; Python und Wolfram stimmen überein). Auftrag des Autors nach H314, nach dem Treffer (H315).
- Das Zählpostulat (0,549406) und die Wand-Lesart ½ ln 3 (0,549306) liegen 0,0001 auseinander (H271, nachträglich). Geprüft wurde, ob die Nähe bleibt, wenn man die gesetzten Eingaben der Zählregel ändert und beide Seiten neu rechnet.
- Gewicht je Spin 3/2, 3, 4 statt 2: Abstand +0,330, −0,369, −0,589. Nur halbzahlige Spins, nur ganzzahlige Spins, ohne Spin ½: −0,301, −0,978, −0,396. An keinem der sechs Punkten bleibt die Nähe.
- Die beiden Seiten laufen gegenläufig und schneiden sich bei g₀ = 2,000194 (Steigung −0,514). Innerhalb der halben Fensterbreite liegen sie nur für g zwischen 1,99951 und 2,00088.
- Zufallsquote: Eine einfache geschlossene Zahl im Abstand 0,0001 findet sich bei 6,8 % beliebiger Ziele zwischen 0,5 und 0,6.
- Die Nähe folgt nicht aus der Form der Zählregel; sie besteht nur beim gesetzten Gewicht 2 mit allen Spins. Ein Grund, der gerade diese Eingaben auszeichnet, ist damit nicht ausgeschlossen, aber im Bestand nicht vorhanden.
- Die Notiz schreibt die Bilanz H311 bis H316 fort (Empfehlung: Strang anhalten). Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/naehe_casimir_h316/Ergebnis_H316_Naehe_Casimir.md)

### OP1: Hat der Zahlentreffer aus H314 Gewicht? (30.11.2026, Test H315/k539)
**Widerlegt** (Vorab 67229a8; erstes Kriterium im Ausgang nicht blind, Zahlen und Zufallsquote blind; Python und Wolfram stimmen überein). Auftrag des Autors nach H314.
- Geprüft wurde, ob c = (1/γ_L − ½)·(p₁ − ½) die Gegenwelle r des Zählpostulats in der Umgebung der Casimir-Fläche begleitet, auf drei Wegen (Abzug λ, gerade Verbindung ν, Abschneiden nach Spins K).
- Bei einem Prozent Abstand von der Casimir-Fläche liegt r bei +0,0079 bzw. −0,0043 (Weg 1) und +0,0066 bzw. −0,0030 (Weg 2), c bleibt bei 0,0017 bis 0,0018. Nur einer von sechs Prüfpunkten liegt innerhalb von 2 %. Die Steigungen stehen im Verhältnis −0,007.
- Zufallsquote: Von 2000 Zielen zwischen r_Z/4 und 4·r_Z haben 186 einen Katalogtreffer gleicher Güte (9,3 %).
- Der Treffer ist die zufällige Begegnung zweier Kurven an einem Punkt und wird nicht weitergeführt. Das formale „trägt teilweise“ aus H314 hat damit keinen Inhalt.
- Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/katalogtreffer_h315/Ergebnis_H315_Katalogtreffer.md)

### OP1: Ist das Zählpostulat eine Wand mit kleiner Gegenwelle? (30.11.2026, Test H314/k538)
**Trägt teilweise nach der festen Regel, inhaltlich keine Herleitung** (Vorab fc8f799; im Ansatz nicht blind, Zahlen blind; Python und Wolfram stimmen überein). Auftrag des Autors nach H313.
- Bei der Tiefe ½ ln 3 entspricht das Zählpostulat einer Wand mit Gegenwelle B/A = r_Z = +0,0018005. Gefragt war, ob diese Zahl aus der Zählregel folgt.
- Verbindet man glatte Fläche und Casimir-Fläche durch einen Abzug λ (0 glatt, 1 Casimir), so läuft die Gegenwelle von +0,478 bei λ = 0 durch null bei λ₀ = 1,002954. Sie wächst also nicht als kleine Störung mit dem Abzug. Das Fenster der W-Masse entspricht λ zwischen 0,9887 und 1,0098.
- Von 114 vorab festgelegten Größen der Zählregel trifft eine, (1/γ_L − ½)·(p₁ − ½) = 0,0017835, auf 0,94 % (Schwelle 1 %). Das ist keine Gleichheit, und die Kontrolle mit 16 verschobenen Zielen zeigt dieselbe Trefferquote. Der Treffer gilt nach der Regel als Kandidat; empfohlen wird, ihn nicht weiterzuführen.
- Eine Wand mit der Tiefe des Casimir-Pakets (artanh(1/γ_L)) bräuchte u² = 0,7674; ¾ liegt knapp außerhalb des Fensters.
- r_Z stammt nicht von einem Spin, es ist der Rest einer Summe über viele Spins.
- Die Notiz enthält die Bilanz der Setzungen H311 bis H314 und eine Weggabel (Empfehlung: Strang anhalten). Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/zaehlpostulat_gegenwelle_h314/Ergebnis_H314_Zaehlpostulat_Gegenwelle.md)

### OP1: Liefert der Rückweg des Bestands eine eigene Zahl für β? (30.11.2026, Test H313/k537)
**Widerlegt** (Vorab 4eaecda; Ausgang nicht blind, Zahlen blind; Python und Wolfram stimmen überein). Auftrag des Autors nach H312.
- Eingesetzt wurde der Rückweg, den der HC in einer Runde des Bestands hat (Rückweg zu Hinweg wie x), als Rückweg der Wand zu M: B/A = −x, +x, −√x, +√x, je selbstkonsistent (x = β²) und mit dem Fixpunkt x = ⅓.
- Die acht Zahlen liegen zwischen 0,519 und 0,584. Keine liegt im Fenster [0,549074; 0,549784]. Am nächsten an einer Bestandsgröße liegt 0,534072 (B/A = −x, selbstkonsistent) bei 1/γ_L = 0,536279; das ist kein Treffer.
- B/A = −x ist exakt der Rand aus H285, an dem der Fluss von R aus bei T endet. M läge dann bei der Tiefe 0,567 statt ½ ln 3.
- Kontrolle: Mit Potenzen von x als Rückweg lägen 18 von 64 Werten im Fenster; ein solcher Treffer hätte kein Gewicht. Das Zählpostulat entspräche x hoch 5,28.
- Folge: Die Wand zu M ist nicht die Runde des Bestands, einmal durchlaufen. Die Daten erlauben einen Rückweg von höchstens 0,9 %, die Runde hat 30 %.
- Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckweg_lesart_h313/Ergebnis_H313_Rueckweg_Lesart.md)

### OP1: Läuft es beim HC nur in eine Richtung, und läuft es über den Lichtanteil? (30.11.2026, Test H312/k536)
**Widerlegt** (Vorab 18f1b63; Algebra nicht blind, Muster mit drei und vier Wänden und alle Zahlen blind; Python mit Qiskit-Kontrolle und Wolfram stimmen überein). Frage und Kandidat des Autors.
- Im Bestand läuft der Übergang über den HC in beide Richtungen. Die Runde aus k395 (Drehung, HC als Messung, Austausch) ist kohärent eine reine Verdrehung, Hinweg und Rückweg gleich stark. In Gewichten ist Rückweg zu Hinweg gleich (1 − b)/(1 + b), also das Portgewicht x: ⅓ an den Fixpunkten der Schleifen, 0,3018 = β_sym² für M. Einseitig ist nur der Netto-Strom; ihn schließt der Austausch.
- Kandidat des Autors: Der Erzeuger läuft über den Lichtanteil, dort wo s = 0 ist. Als Bild stimmt das exakt: Die beiden Einbahn-Richtungen n₊ und n₋ sind die zwei Nullfelder, die längs der HC-Achse gegeneinander laufen. R ist die stehende Welle, P die reine laufende, M hat eine Gegenwelle mit der Amplitude (1 − β)/(1 + β) = 0,2908.
- Blind: Einseitig ⇒ s = 0 gilt in allen 14 Wandmustern mit äußerer Spiegelwand. Die Umkehrung gilt nur bei zwei Wänden. Ab drei Wänden gibt es Null-Elemente mit Hin- und Rückanteil, und auch für sie ist das Verhältnis gleich der Tiefe (1 + s·u exakt). Die Lesart ½ ln 3 braucht also s = 0, nicht die Einseitigkeit. Die Fassung des Autors ist die genauere; sie ist zugleich die alte Setzung u² = 0 und kein Grund.
- Schwacher, wiederholter HC: Hinweg und Rückweg bleiben gleich stark. Eine Null entsteht nur am eingestellten Punkt κ = 4ω, längs i + j statt längs n₊, und die Ablesung ist dort ωs/(1 + ωs) = 0,3546 statt s. Der einzige einseitige Kanal (Sprung n₊) hat ein exponentielles Gesetz, keine lineare Ablesung.
- Stand der Setzungen für ½ ln 3: „s = 0 an der Wand zu M“ (Formulierung „einseitig“ aus H311 zurückgenommen) und „die Wand zu M trägt den Kopienwechsel“ (H288). Empfehlung: Strang anhalten.
- Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_einbahn_lichtanteil_h312/Ergebnis_H312_HC_Einbahn_Lichtanteil.md)

### OP1: Warum braucht die Lesart ½ ln 3 den Null-Fluss, und kommt die Zwei in K = 2 vom HC? (30.11.2026, Test H311/k535)
**Trägt teilweise** (Vorab 7c7c6ee; Algebra und Formel der Runde nicht blind, Schleifen des Bestands blind; Python mit Qiskit-Kontrolle und Wolfram stimmen überein). Anlass: zwei Fragen des Autors.
- OP1 selbst (Grund für das Zählpostulat) braucht u² = 0 nicht. Nur die Alternativlesart β = ½ ln 3 braucht es, für den einen Schritt „Verhältnis = Tiefe“. Die fünf bisherigen Namen kennzeichnen alle dieselbe Klasse (nilpotent); innerhalb der Wandalgebra kann es keinen Grund geben.
- Idee des Autors: Die Zwei kommt daher, dass der HC in zwei gleiche Bereiche teilt. Das trägt: Ein Projektor c + d·j muss c = d = ½ haben, und ein Erzeuger, der nur in eine Richtung über ihn führt, enthält Verdrehung und Spiegel 1 : 1, also K = 2. Das gleiche Gewicht ist damit Folge, nicht mehr Eingabe (wie in H285). Blind über 42 Wandmuster: Es gilt ab drei Wänden nur bei gleich großen Hälften (4 : 4, 8 : 8); der Kern-Kompensator aus H270 (2 : 14) hat keine solche Einheit.
- Dynamik: Die Runde aus k395 (Drehung, HC, Austausch) hat ihren aperiodischen Grenzfall genau bei sin 2α = d/(2 − d), für den scharfen HC also dort, wo er ½ : ½ teilt; im stetigen Grenzfall κ = 2ω. Die selbstjustierende Schleife L3 steht beim scharfen HC von sich aus dort (Jacobi-Matrix nilpotent am Fixpunkt ½).
- Grenze: Beim scharfen HC gehört der Jordan-Block zum Eigenwert null; die Schleife vergisst nach zwei Runden, es summiert sich kein Verhältnis längs der Tiefe auf. Das gäbe es nur bei schwächerem HC mit eingestelltem Winkel, und dort steht keine Schleife des Bestands (alle schwingen).
- Stand der Setzungen für ½ ln 3: Die Zahlen ½ (H288) und 2 (H311) sind hergeleitet. Gesetzt bleiben „die Wand zu M trägt den Kopienwechsel“ und „der Erzeuger führt nur in eine Richtung über den HC“. „Aperiodischer Grenzfall“ ist nur ein sechster Name.
- Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_zwei_haelften_h311/Ergebnis_H311_HC_Zwei_Haelften.md)

### Companion-Runde v4.10.0-r86 (30.11.2026): Higgs-Ablesungen, Abhängigkeitskarte, Prüf-Qubit, Drei-Kopf-Maschine
Runde r86 übernimmt H301–H310 und die Erkundungen k525–k527 (Einzelergebnisse in den Abschnitten unten) in den Companion; auf Wunsch des Autors kommt sie mit in v5.8.0.
- **Urteile:** H301 und H302 widerlegt (Higgs-Bild gibt keine Zahl; 124,52 GeV ohne Grund und maßstabsabhängig), H303 trägt teilweise, H304 trägt (Planck-Länge je Frame mit Exponent ±½; berichtigt den älteren Exponenten −3/2 als Fehler), H305 widerlegt, H306–H308 Erkundungen (χ² = 9,14 bei 8 Größen, p = 0,33; nicht blind, kein Test), H309/H310 tragen teilweise (Strang angehalten).
- **k525–k527:** Abhängigkeitskarte und Netz zeigen, welche Setzung welche Registerzeile trägt; die Rückwärtsfrage nach β aus heutigen Daten ist Erkundung, kein Nachjustieren (Regel r80.1).
- **Nachtrag r86.14 zum Register v5.8.0:** keine Zeile ändert sich. Festgehalten, nicht registriert: m_H-Treffer, β aus k527, χ² aus H308, Listentreffer aus H303, Frame-Planck-Längen aus H304. Die Wahl der Lesart L1/L2 für das Flächenspektrum (würde H105 berühren) bleibt beim Autor.
  [Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r86_higgs_karte_qubit/README.md), [Release-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/release/v5.8.0/README.md)

### Spirale und Übergabe durch die Drehung (30.11.2026, H310, k534)
**Teilweise nicht blind; Register unverändert; kein OP geschlossen.** Fortsetzung von H309 mit zwei Fragen von Marc. **Übergabe durch die Drehung (trägt teilweise):** Laufen die drei Köpfe drehend längs der Linien, trifft ein Lesekopf später den Punkt, an dem der Schreibkopf geschrieben hat, genau wenn 2 cos a = λ(π − 2a + Δφ + 2πn) gilt (λ = Vorschub je Umlauf durch Umfang des Umkreises). Für jeden Lesekopf gibt es bei jedem Umkreis mindestens einen solchen Kanal; mit wachsendem Umkreis werden es mehr (1 bei λ = 4, 13 bei λ = 0,05), und es kommen Daten aus bis zu sechs Umläufen zurück an. Die Zahl ist zwischen den Schwellen robust, die Schwellen selbst (0,415; 0,284; …) hängen an Abständen. Gehalten werden die Daten aber nur bei abgestimmtem Umkreis: Im vorab festgelegten Raster wirkt bei keiner der 256 Regeln ein Bit länger als zwei Umläufe nach; eine Abtastung findet Fenster mit Speicher und langen Perioden, deren Lage an Umkreis, Vorschub, Zellengröße und Zeitschritt hängt. **Spirale (trägt teilweise):** Ist die Linie eine Spirale, liest die Maschine nach einem Umlauf, was sie geschrieben hat. Mit gleich vielen Zellen je Windung bleibt das die Z3-Schleife (periodisch). Mit Zellen fester Länge wächst der Ring, und Regel 110 läuft 3000 Schritte wie auf unbegrenztem Band, wenn die neuen Zellen an einer Naht leer entstehen; verteilt eingefügt (starre Köpfe) stören sie die Rechnung nach 1 bis 127 Schritten. Die Unbeschränktheit braucht also eine Länge je Zelle und eine Naht, beides gesetzt. S₅ für den Companion ist nicht gezeigt. [Ergebnis H310](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/drei_kopf_maschine_h309/Ergebnis_H310_Spirale_Uebergabe.md)
### Rotierende Drei-Kopf-Maschine auf dem Spinorband (30.11.2026, H309, k533)
**Überwiegend nicht blind; Register unverändert; kein OP geschlossen.** Marcs Gedankenexperiment: eine Ebene aus parallelen Spinorlinien, darüber drei Qubits als Schreib-/Leseköpfe auf einem gleichseitigen Dreieck (zwei lesen, einer ist der Zustand), die sich drehen. Weil die Fläche idealisiert ist, sortiert der Test die Größen vorab in drei Klassen: topologisch (zählt als Beleg), symmetriegeschützt, metrisch (zählt nur mit einem Fehlerband aus dem Störlauf). **Robust:** Für jede stetige Verformung der Linien gibt es mindestens sechs Lagen je Umlauf, in denen zwei Köpfe dieselbe Linie bearbeiten (im Ideal alle π/3); sonst sind es immer drei Linien; die Reihenfolge der Paare bleibt; die Drehung um 2π ist der volle Twist der Zopfgruppe B₃ und gibt bei t = −1 das Spinor-Vorzeichen −1. Im Lauf genau sechs Lagen in allen Ziehungen bis zur Störstärke 0,7 des Umkreisradius. **Metrisch:** Die Winkel verschieben sich um etwa 10° je Einheit Störung; bei Störstärke 0,1 ist das Fehlerband 1,04°. Die Übereinstimmungen mit kπ/3 (H237), π/6, ℤ₆ und √3/2 folgen schon aus „drei gleiche Köpfe plus Halbwinkel“ und zählen nicht als Treffer. **Lage der Generationen (trägt teilweise):** Nur das rollende Dreieck hat Rastlagen. Laufen die Linien längs einer Dreiecksseite, sind es dort zwei Linien (Lage „Gerade“, σ = −1 nach H293); laufen sie quer, drei gleich weit entfernte (Lage „keine Gerade“, SÂ). Die Setzung SÂ wandert also in die Richtung der Linien, begründet wird sie nicht. **Paket V (trägt teilweise):** Die Drehung allein ist die Z3-Schleife und bleibt beschränkt (46 Zellen, egal wie viele Umläufe); unbeschränkt wird die Maschine erst mit Vorschub oder Rollen. Auf der flachen Fläche ist das Rollen wegunabhängig (Dreifärbung), auf einem Kegel nur bei gerader Zahl von Dreiecken um die Spitze. **Zwei Fälle (Marcs Vermutung trägt):** Stehen beide Leseköpfe auf einer Linie oder liest ein Kopf vor dem Schreibkopf, reicht die Wirkung eines Bits nie weiter als die Kopfweite (0 von 256 Regeln). Schreibt der Kopf zuerst und der Lesekopf liest danach, wirkt ein Bit bei 137 bis 182 Regeln weiter, bei 12 bis zum Bandende; der Speicher ist aber nur die Kopfweite (Periode höchstens 2d). Regel 110 lässt sich aus Schritten „zwei lesen auf einer Linie, der dritte schreibt auf die nächste“ bauen (jede Linie ein Zeitschritt). S₅ für den Companion ist damit nicht gezeigt. [Ergebnis H309](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/drei_kopf_maschine_h309/Ergebnis_H309_Drei_Kopf_Maschine.md)
### Ganzes Register im χ²-Prüf-Qubit (30.11.2026, H308, Erkundung k532)
**Erkundung, nicht blind; Register unverändert.** Mit der Kodierung aus H307 (ein Prüf-Qubit je Größe, χ² = −4 ln F) sind alle gemessenen Zahlenzeilen des Registers v5.7.0 gegen die Daten gestellt: m_W, Ω_m (DESI), m_τ (Koide), R = Δm²₂₁/Δm²₃₁, sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, δ (H125). Gesamt χ² = 9,14 bei 8 Größen ohne angepasste Größe, p = 0,33; drei Viertel tragen R (+1,8σ), θ₂₃ (+1,4σ) und δ (+1,4σ). Varianten: H102 statt Koide 14,1 (p 0,08), Planck statt DESI 12,4, δ = 101,5° 17,8 (p 0,02); alle verträglich. Zählpostulat gegen ½ ln 3: im Kernsatz Δχ² = +0,43 (unentschieden, m_W leicht für das Zählpostulat); nur mit der Lesart H102 klar für ½ ln 3 (Δχ² = −4,2), wie k527. Neutrinomassen nur als Schranken (Σm_ν 59,3 meV < 64,2 meV). Wolfram-Gegenprobe 5·10⁻¹³. [Ergebnis H308](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/swap_test_h306/Ergebnis_H308_Register_Chi2.md)
### Prüf-Qubit liest ein χ² aus (30.11.2026, H307, Erkundung k531)
**Erkundung, nicht blind; Register unverändert.** Fortsetzung von H306: Jede Messgröße wird ein Gauß-Paket mit der Breite ihres Messfehlers, die Hypothese dasselbe Paket um die Vorhersage. Dann liefert der SWAP-Test exakt χ² = −4 ln F (mit Kovarianz Δᵀ Σ⁻¹ Δ; Qiskit bis 17 Qubits, ab 4 Qubits je Größe Gitterfehler unter 10⁻⁹; Wolfram symbolisch). Register v5.7.0 gegen JUNO 2026/NuFIT 6.1: mit H125 (δ = 258,5°) χ² = 5,43 bei 4 Freiheitsgraden, p = 0,25; mit δ = 101,5° χ² = 14,1, p = 0,007 (δ allein −3,25σ in Gauß-Näherung; maßgeblich bleibt r80.3). Anders als in H306 ist das Vorzeichen von δ sichtbar, und 10⁴ Schüsse reichen für σ(χ²) ≈ 0,15. Kein Rechenvorteil, aber eine einheitliche Prüf-Schaltung, die die gewohnte Statistik liefert. [Ergebnis H307](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/swap_test_h306/Ergebnis_H307_Chi2_Kodierung.md)
### Hypothese gegen Messung mit einem Prüf-Qubit (30.11.2026, H306, Erkundung k530)
**Erkundung, nicht blind; Register unverändert.** Marcs Idee eines „XOR-Qubits“ (eins trägt die Messung, eins die Hypothese, das dritte wird ausgelesen) gibt es in zwei Formen. Der wörtliche Paritätsvergleich (zwei CNOT) liefert P(1) = p_A(1 − p_B) + p_B(1 − p_A) und sieht nur Gewichte: Zwei gleiche Überlagerungen sehen aus wie Zufall. Der SWAP-Test (kontrollierter Tausch, Hadamard) liefert P(0) = ½ + ½|⟨A|B⟩|², also die Überlappung F. Beide Identitäten sind in Qiskit (bis 9 Qubits, ≤ 7·10⁻¹⁶) und in Wolfram (exakt) geprüft. Angewandt auf das volle Mischungsmodell (Register v5.7.0) gegen JUNO 2026/NuFIT 6.1, je PMNS-Zeile als Zustand Σ√|U_αi|²|i⟩: F_e = 0,999994, F_μ = 0,9945, F_τ = 0,9947, ganze Matrix 0,9964; gemessen an der Streuung der Daten alle verträglich (q ≤ 0,92, etwa 1,7σ, getragen von δ und θ₂₃). Grenzen: kein Rechenvorteil (F ist klassisch direkt berechenbar), etwa 18/D Schüsse nötig (Millionen bei guter Übereinstimmung), Beträge sehen das Vorzeichen von δ nicht, Messfehler gehen nicht ein. [Ergebnis H306](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/swap_test_h306/Ergebnis_H306_SWAP_Test.md)
### Geometrie der Abhängigkeitskarte, Teichmüller-Test (30.11.2026, H305, k529)
**Widerlegt nach Vorab-Regel; Register unverändert.** Idee des Autors: die Empfindlichkeitstabelle aus k525 als Geometrie lesen und mit Teichmüller untersuchen. Dazu ist aus der Tabelle die Fisher-Metrik gebildet (in logarithmischen Koordinaten g = EᵀE; daneben mit den Messfehlern der sechs Messzeilen gewichtet). **Dimension:** nicht 3. In der Tabelle trägt eine Richtung fast alles, nämlich K (Eigenwerte 199; 8,3; 5,9; 3,6; 2,4; danach gleichmäßig abfallend; Teilnahmezahl 1,26, bei Zufallsmatrizen mit demselben Blockmuster im Median 2,46). Mit Messfehlern sind es zwei Richtungen, K und β_sym, dann folgt eine Lücke von gut vier Dekaden. **Krümmung:** Die Fläche aus den zwei stärksten Richtungen ist überall leicht negativ gekrümmt (−3·10⁻⁴ bis −1,4·10⁻⁵), aber nicht konstant und so schwach, dass das lösbare Gebiet nur 10⁻⁵ Krümmungsradien² groß ist; mit der dritten Richtung ist die Krümmung überall positiv. Negative Krümmung zeigen auch 78 % der Zufallskarten. Weder die obere Halbebene (Torus) noch H² × ℝ passt. **Grund (nachträglich):** K und β_sym wirken auf getrennte Zeilen; eine Karte aus getrennten Blöcken ist ein Produkt von Linien und damit flach, und Potenzgesetze sind in Logarithmen gerade. **Anschluss an H285 (nicht blind):** Längs β ist der Abstand der Tabelle ds = 2,84 dβ/β, invariant unter der Dehnung (Frame-Leiter), nicht unter dem Schub. Das sagt nichts gegen die Teichmüller-Sprache der Frames im Companion oder die Möbius-Gruppen auf der Höhenlinie; die Karte der Registerzeilen sieht davon nur die Dehnung. Mögliche nächste Frage (nicht gerechnet): die obere Halbebene dort suchen, wo zwei Stellwerte in denselben Größen verschränkt sind, etwa in der Ebene der Brannen-Form (w, δ). Wolfram-Gegenprobe für Spektrum und Krümmungsverfahren stimmt. Quelle: `notes/research/abhaengigkeitsgeometrie_h305/`.

### Frame-Planck-Länge aus der Zählung (30.11.2026, H304, Erkundung k528)
**Trägt, überwiegend nicht blind; Register unverändert.** Die Zählregeln von r63 (Dual-Frame T nur j = ½, Materie-Frame M alle Spins, je Gewicht 2) geben für einen Horizont fester Fläche das Verhältnis der Zustandsdichten exakt γ_L = γ_BI/γ_min; die Planck-Länge skaliert damit mit γ_L^(±1/2), nicht mit γ_L^(−3/2) wie thm:planck-photon (Python-Zählung: Exponent 0,50009; bei endlicher Fläche 0,474 ab A/4ℓ_P² = 50, läuft von unten auf ½; Wolfram-Gegenprobe über den Pol der Laplace-Transformierten). Das Vorzeichen hängt an der Lesart: als kleinste Flächenlücke (eigenes γ je Frame) ist ℓ_T = ℓ_M/√γ_L = 1,18·10⁻³⁵ m kleiner, als Entropie-Zelle (gemeinsames γ) √γ_L-mal größer. Ruheframe und Lichtpunkt tragen keine Zählung, für sie gibt es keinen Wert. Der Widerspruch thm:planck-photon (3/2) gegen H82 (½) löst sich in der Zähl-Lesart zugunsten von ½. [Ergebnis H304](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/planck_laenge_zaehlung_h304/Ergebnis_H304_Planck_Laenge_Zaehlung.md)
### β_sym aus den Messwerten gesucht (30.11.2026, Erkundung k527)
**Erkundung, Register unverändert.** Mit dem Netz aus k526 ist β_sym als einzige freie Größe rückwärts aus den Messungen gelöst. m_W allein will β = 0,549429 ± 0,000182 (Zählpostulat −0,13σ, ½ ln 3 −0,67σ); m_τ über die Lesart H102 will 0,549257 ± 0,000065 (Zählpostulat +2,27σ, ½ ln 3 +0,75σ); Ω_m und θ₁₂ (H9) sind 30- bis 100-mal schwächer, Planck gegen DESI widersprechen sich (bekannt). Gemeinsam (ohne Planck) β = 0,549276 ± 0,000062, χ² 1,6/4: Zählpostulat +2,1σ, ½ ln 3 +0,5σ; ohne H102 β = 0,549422 ± 0,000182 (Zählpostulat −0,1σ). Die Messungen widersprechen sich nicht; der Zug zu ½ ln 3 kommt allein aus der gesetzten Lesart H102. Trennen wird eine genauere m_W-Messung (4,3 MeV Abstand). [Notiz, Nachtrag k527](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/abhaengigkeitsnetz_k526/Abhaengigkeitsnetz.md)

### Abhängigkeitskarte als neuronales Netz (30.11.2026, Erkundung k526)
**Erkundung, kein Test, Register unverändert.** Auf Wunsch des Autors ist die Karte aus k525 als differenzierbares Netz gebaut (PyTorch): 13 Eingabeknoten, vier feste Formel-Schichten (Postulate, Spektren, Matrizen, Eigen-Schicht), 25 Ausgaben. Autograd gibt alle Empfindlichkeiten exakt (Abweichung zu k525 5·10⁻⁷).
- **Inverse Frage:** Die heutigen Daten (m_W, Ω_m, θ₁₂, θ₁₃, θ₂₃, m_τ) ziehen an keiner Setzung mehr als 1σ: β_sym −0,12σ, K +0,43σ (durch m_τ auf 5·10⁻⁶ festgelegt), Anteil 2/3 −0,76σ, Lage −30° +0,16σ; χ² 4,03 → 2,25. θ₂₃ (+1,4σ) lässt sich mit keiner Setzung verschieben, es ist durch die Struktur festgelegt. Kein Nachjustieren (Regel r80.1).
- **Frei trainiertes MLP:** lernt die Karte auf 10⁻⁴, seine Empfindlichkeiten weichen aber im Mittel 7 % ab und es erfindet Abhängigkeiten, wo die Karte keine hat. An sechs Messwerten allein lässt sich kein Netz sinnvoll trainieren.
- [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/abhaengigkeitsnetz_k526/Abhaengigkeitsnetz.md)

### Abhängigkeiten der Modellgrößen (30.11.2026, Erkundung k525)
**Erkundung, kein Test.** Auf Frage des Autors sind alle 25 Zahlenzeilen des Registers v5.7.0 als Funktionen von 13 stetigen Eingaben nachgerechnet (Abweichung nur in der gedruckten Rundung) und die Elastizitäten ∂ln y/∂ln p bestimmt (Python, Gegenprobe Wolfram).
- **Vier Blöcke:** β_sym (H9, H96, H112, H15, H102, H42/H46), Neutrinomassen (H227: K, φ, Δm²₃₁), Mischung (φ, Polmassen, Setzungen der Störung), Koide/R (K, Polmassen).
- **Stärkster Stellwert ist K = 2/3 (Postulat J):** φ reagiert mit Elastizität 20,8 (φ = π/12 − θ_e ist eine kleine Differenz), m₁ mit 11,1, Koide-m_τ mit 6,6, θ₁₃ über φ insgesamt mit 23,7. 1σ von m_τ entspricht ΔK/K = 7,6·10⁻⁶.
- **Neu bemerkt (exakt):** Bei festem φ hängt die Mischung nicht vom Brannen-Gewicht ab (N̂ − 𝟙 homogen in w); K wirkt auf die Mischung nur über φ.
- **Messfehler der Eingaben wirken kaum** (φ ≤ 22 ppm, m_Z 22 ppm auf m_W), außer Δm²₃₁ (0,41 % auf alle Neutrinomassen) und den Mischungsdaten (m_ββ min 4,5 %). Die Vorhersagen sind durch die Setzungen bestimmt.
- **Diskrete Schalter:** SÂ umgeklappt sin²θ₁₂ 0,344 (+6,4σ); N̂-Platzierung θ₁₃ 0,008; Zweig π/6 + φ Σm_ν 62,4 meV; Sektortausch 53,1 meV; ½ ln 3 statt Zählpostulat m_W −4,3 MeV; Z01 ↔ Z11 als einziger schwacher Schalter (θ₁₂ 0,3041 ↔ 0,3050).
- Register unverändert, kein Status ändert sich. [Notiz mit Graph und Heatmap](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md)
### OP1: Die Hopf-Lücke als Drehung in der Tiefe (30.11.2026, Test H303/k520)
**Trägt teilweise** (Vorab add5445; zum großen Teil nicht blind; Python und Wolfram stimmen überein). Anlass: zweiter Teil der Entscheidung des Autors nach H301 („C dann B“).
- **Die Zählgleichung enthält einen Term mit der Form eines Massenterms.** Die Casimir-Fläche ist a(j)² = (j + ½)² − ¼. Ein Feld wie in H301, dessen Phase nicht in der Zeit, sondern längs der Tiefe mit dem Gradienten q dreht, hat statische Lösungen mit der Abfallrate κ² = m_h² − (2q)² und die Schallgeschwindigkeit c² = κ²/m_h² (exakt). Mit m_h = j + ½ und 2q = ½ ist κ genau die Casimir-Fläche, der Lorentz-Faktor ist 2j + 1, und die Mode j = 0 sitzt an der Landau-Schwelle.
- **Die Rollen sind vertauscht.** Der Hopf-Wert γ_L = 2 ist der Fall ohne Drehung (glattes Spektrum j + ½), nicht der masselose Fall. Das negative Massenquadrat muss in dieser Lesart gesetzt werden; die Lesart „Ablesung“ aus H301 überträgt sich nicht.
- **Keine Zahl.** In der Familie √((j + ½)² − μ²) ist 2 − γ_L nicht proportional zu μ² (Koeffizient von (7 − 8 ln 2)/3 = 0,4849 auf 0,5412, plus 11,6 %). Neun Mittelwerte über die Gewichte der Zählgleichung treffen keines von neun Zielen aus β_sym (blind; Kontrolle 4 %). Ein Listentreffer (γ_L = 1 + √3/2, m_W 80,3742 GeV, +1,5σ) ist nicht begründet und wird nicht geführt.
- **Stand:** Die −¼ ist dieselbe Zahl wie in −G² = 2C + ¼ (H288). Offen bleibt wie dort, warum M mit der Casimir-Fläche zählt. Register beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hopf_luecke_massenterm_h303/Ergebnis_H303_Hopf_Luecke_Massenterm.md)

### OP1: Der Zahlentreffer m_H = √γ_L · m_Z hat keinen Grund und hängt am Maßstab (30.11.2026, Test H302/k519)
**Widerlegt** (Vorab b51f4b8 mit Bilanz; überwiegend nicht blind, Zufallskontrolle blind; Python und Wolfram stimmen überein). Anlass: Der Autor hat nach H301 entschieden, zuerst den Zahlentreffer zu verfolgen.
- **Was die Urrelation bedeutet.** λ⁰ = (g⁰² + g′⁰²)/8 ist genau das Quadrat der Eichladungsdichten (exakt). Im Bestand erzeugt das nichts: Das skalenfreie HC-Potential hat längs der flachen Richtung die Quartik 0, das rotierende Feld aus H301 gibt mit geeichter Phase keine Quartik, die Gewichts-Abbildung aus H82 skaliert nur, und in W2 ist λ Eingabe.
- **Schleifen.** Mit den gemessenen Kopplungen (MS-bar, Startwerte bei M_t, eine Schleife) gilt λ = γ_L (g₂² + g_Y²)/8 genau bei 158,9 GeV, keinem Maßstab des Modells. Am vorab festgelegten Maßstab M_Z folgt M_h = 119,58 GeV (−5,6 GeV), bei M_h 122,92, bei M_t 125,95, bei v 128,93 GeV. Die Vorhersage läuft über die elektroschwache Skala um 10,8 GeV.
- **Zufall (blind).** Für 13 % der zufälligen β′ gibt es einen Maßstab zwischen M_W und v, an dem die Relation exakt gilt.
- **Stand:** Der Treffer aus H301 wird nicht weiter geführt. Register beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/higgs_urrelation_h302/Ergebnis_H302_Higgs_Urrelation.md)

### OP1: Das Higgs-Vakuum als Ablesung eines Fundamentalfelds aus M (30.11.2026, Test H301/k518)
**Widerlegt als Quelle der Zahlen** (Vorab bcc2d8e mit Bilanz; teilweise nicht blind; Python und Wolfram exakt stimmen überein). Anlass: Idee des Autors, das gemessene Higgs-Feld könnte die Ablesung eines anders aussehenden Fundamentalfelds aus unserer Perspektive sein; β_sym wäre dann unser Bewegungszustand gegen dieses Feld.
- **Ein Vakuum hat kein Ruhesystem.** Für ein Medium mit p = wρ liest ein Beobachter mit Geschwindigkeit β die Dichte γ²(1 + wβ²)ρ und den strömenden Anteil β(1 + w)/(1 + wβ²). Bei w = −1 (konstanter Erwartungswert) ändert ein Boost nichts. γ_L = ρ′/ρ verlangt w = +1 (das Feld aus H296).
- **Modell K, rotierendes Kondensat** (ein komplexes Feld mit positiver Masse m₀, Zustand ∝ e^(−iωt)): Das negative Massenquadrat ist eine Ablesung der Bewegung, −μ² = m₀² − ω². Mit der Schallgeschwindigkeit c_s = tanh η gilt exakt m_gap = 2ω cosh η, √(2λ₀)v = 2ω sinh η, m₀²/ω² = 2 − cosh 2η. Skalenfrei (m₀ = 0) folgt c_s = 1/√3, der Hopf-Wert. Die Landau-Geschwindigkeit ist c_s (blind).
- **Keine Zahl.** c_s = β_sym tauscht β_sym gegen m₀²/ω² = 2 − γ_L = 0,1353; λ₀ bleibt frei. In der Liste der nativen Größen ist kein Anteil identisch β² und kein Verhältnis identisch γ_L (blind); die von M gelesene Dichte ist das 1,55-fache. In K gilt 0 ≤ w ≤ ⅓, also ist K nicht der Zustand aus H296.
- **Higgs-Masse.** Zwölf Vorhersagen aus drei Mechanismen und vier gesetzten Urrelationen: ein Treffer, √γ_L · m_Z = 124,52 GeV (−0,54 %), mit der Gewichts-Abbildung aus H82 und der neuen Setzung m_H⁰ = m_Z. Er war nicht blind und liegt auf Zufallsniveau (18 % der zufälligen β′ haben einen Treffer).
- **Nicht in der Raumzeit.** Als Feld in der Raumzeit gäbe Modell K eine impulsabhängige rekonstruierte Higgs-Masse (144,6 GeV bei 100 GeV Impuls, 335,8 GeV bei 1 TeV); das ist ausgeschlossen. Das Bild hätte nur in einer inneren Richtung Platz.
- **Stand:** Register beim Zählpostulat, OP1 offen. Die Wahl ist gewandert (β_sym ↦ m₀²/ω², dazu λ₀), nicht kleiner geworden. Empfehlung an den Autor: Strang anhalten; als offene Frage bleibt, ob die Lücke zum Hopf-Wert als Massenterm lesbar ist. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/higgs_ablesung_h301/Ergebnis_H301_Higgs_Ablesung.md)

### Companion-Runde v4.10.0-r85 (30.11.2026): Register v5.8.0, Version v5.8.0 in Vorbereitung
Runde r85 ist das datierte Vorhersage-Register der nächsten Version v5.8.0 (Stand 30.11.2026), Nachfolger von r80 mit Nachtrag r81.8. Keine Rechnung.
- **Alle Vorhersagezeilen von v5.7.0 bleiben unverändert** (Neutrinomassen NO, Σm_ν = 59,30 ± 0,24 meV, Mischungswinkel aller Lesarten, Ω_m, m_W = 80,3615 GeV, m_τ).
- Schärfer beschrieben sind nur die Eingaben: SÂ ⇔ Lage „keine Gerade“ (gesetzt, r82.15, r84), Orthonormalität numerisch (r84.1), Achse von Konvention F als Konvention (r83.3), φ gemessen (r82.9–r82.12). Die Rapiditätslesart ½ ln 3 bleibt Alternativlesart.
- Mit v5.8.0 vorbereitet (nicht veröffentlicht, keine DOI reserviert): deutscher Preprint 0.7.0, „One Object, Three Frames“ 1.4.0, QAM-Paper 1.1.0.
  [Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r85_vorhersage_register_v5_8_0/README.md), [Release-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/release/v5.8.0/README.md)

### Companion-Runde v4.10.0-r84 (30.11.2026): Lage der Generationen nicht begründet, Strang angehalten (H298, H299, H300)
Der Autor hat den Strang „Grund für die Lage der Generationen“ am 30.11.2026 angehalten. Die Runde r84 hält die drei Tests im Companion fest
(nur Quelle, keine Veröffentlichung):
- **H298 (r84.1, r84.2):** Die Prüfgleichung erzwingt orthonormale Richtungen (600/600 Suchläufe, numerisch, kein Beweis). Die Lage „keine Gerade“
  ist gleichwertig zu Einzel-Paritäten der Generationen, zu „kein ungerades Kernwort“ und zu Summenfeld · Summenstrom = 0. Der Abschluss wählt die Gerade.
- **H299 (r84.3 bis r84.5):** Die Lesart aus H298 ist berichtigt: Gerade Vorzeichenmuster sind in jeder orthonormalen Lage Automorphismen. Die Paritäten
  sind keine Symmetrie der Ablesungen (Massen, N̂, volles Modell). Kernwörter bis Grad 6 legen kein Vorzeichen fest; x_ν = 2φ ist widerlegt.
- **H300 (r84.6 bis r84.8):** Die zwei Bilder der Generationen (drei Felder auf drei Richtungen; ein Feld mit drei Kopien) sind eine Bahn unter
  Θ = ψ∘g. Die Massen lassen sich als Spektrum eines Operators aus Θ lesen. Das vereinte Bild wählt keine Lage.
- **Stand:** Die Lage „keine Gerade“ (gleichwertig zur Setzung SÂ) bleibt gesetzt und ist nicht hergeleitet. Register von v5.7.0 unverändert, OP4 offen.
  [Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r84_lage_bahn/README.md)

### OP4: Die zwei Bilder der Generationen sind eine Bahn (30.11.2026, Test H300/k517)
**Trägt teilweise** (Vorab c78bb07 mit Bilanz; Bahn und Operator nicht blind, Umlauf, Spektrum auf ℂ⁷ und Auswahl der Lage blind; Python und Wolfram exakt stimmen überein). Anlass: Weggabel 2 aus H299, vom Autor gewählt.
- **Eine Bahn:** ψ (Phase e^{2πi/3} auf den Richtungen, Kern fest) und g (Oktonion-Automorphismus der Ordnung 3, n_k ↦ n_{k+1}) geben den Automorphismus τ = ψ∘g, und die drei Felder aus H293 sind U_k = τ^k U₀. Das Bild aus H247 (ein Feld, drei Kopien-Phasen) ist dieselbe Bahn mit g = 1.
- **Massen als Spektrum:** C = 1 + (1/√2)(e^{Iδ*}τ + (e^{Iδ*}τ)⁻¹) hat auf dem Spann der drei Richtungen genau das Spektrum des Zirkulanten des Modells. Das Elektron sitzt auf der g-festen Richtung (n₀ + n₁ + n₂)/√3. Die gemeinsame Parität vertauscht mit C; von den drei Vorzeichen aus H299 bleibt eines (Spektrum oder Spiegelbild).
- **Keine Auswahl der Lage:** In beiden Lagen ist die Bahn mit der Prüfgleichung verträglich (σ = +1 ohne Gerade, −1 auf der Geraden, wie H293). Die Lage ist die Wahl von g zu ψ und bleibt gesetzt.
- **Widerlegt:** Der Umlauf-Strom erzeugt die Verschiebung der Generationen nicht (Frequenzen 0, 1, √2). Der Kandidat „Re-Sektor auf der Strom-Geraden“ besteht die Prüfgleichung nicht (Rest 1 am Baum, |cos 12φ| am Registerpunkt).
- **Nachträglich:** Auf allen sieben Richtungen hat C den leichtesten Wert dreimal und die anderen je zweimal (zweites Tripel auf der Strom-Geraden mit derselben Phase, Einzelzustand auf der vierten Richtung). Bedeutung offen.
- **Stand:** Drei Runden in Folge „trägt teilweise“ ohne Grund für die Lage; Empfehlung, den Strang anzuhalten. Register unverändert, SÂ bleibt Setzung, OP4 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md)

### OP4: Paritäts-Forderung gegen Massen-Lesart und N̂ geprüft (30.11.2026, Test H299/k516)
**Trägt teilweise** (Vorab e503caa; volles Modell und starke Fassung blind, Vorzeichenregeln nicht blind; Python und Wolfram exakt stimmen überein). Anlass: Weggabel 2 aus H298, vom Autor gewählt („erst prüfen“).
- **Als Symmetrie trägt die Forderung nicht.** Massen-Lesart (H247), N̂ (H173) und Kopplung (H258) sind linear in den Amplituden. Die gemeinsame Parität gibt bei den geladenen Leptonen das Spiegelspektrum (Koide bleibt ⅔, m₂/m₃ = 0,525 statt 0,0595), bei den Neutrinos R = 0,0533 statt 0,0300 (51σ) und im vollen Modell sin²θ₁₃ = 0,65. Einzelne Paritäten zerstören schon Koide (K = ⅔ nur bei einheitlichem Vorzeichen).
- **Berichtigung zu H298:** Für die Umeichung der Mischungsmatrix reichen die vier geraden Vorzeichenmuster, und die sind in jeder orthonormalen Lage Automorphismen, auch auf der Geraden. Die Lage „keine Gerade“ zeichnet nur die ungeraden Muster aus. Der Paritäts-Satz bleibt richtig, die Lesart als Grund für die Lage fällt.
- **Vorzeichen-Zählung:** Die Massen-Lesart braucht drei Vorzeichen. Ohne Gerade legt die Algebra keines fest (Kernwörter bis Grad 6), auf der Geraden eines (cos 3δ als Kernwort dritter Ordnung). Für die Massen ist die Gerade sparsamer, für die Mischung verlangen die Daten die andere Lage.
- **Wörterbuch als Kernzahl:** „Kopie c ↔ Kante gegenüber c“ (H265) entsteht ohne Gerade nur, wenn der Re-Sektor auf der Strom-Geraden sitzt; die Kernzahl ist ∓e^{i(2δ_I + δ_R)} und trägt die Amplituden nicht. Die starke Fassung „Re-Felder = Im-Ströme“ gibt x_ν = 2φ und ist widerlegt (R −15σ, θ₁₃ +47σ).
- **Stand:** Der Strang „Grund für die Lage“ hat keinen Kandidaten mehr im Bestand. Register unverändert, SÂ bleibt Setzung, OP4 offen. Die Notiz enthält die Bilanz der Setzungen H293–H299. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/paritaet_massen_h299/Ergebnis_H299_Paritaet_Massen.md)

### OP4: Gibt es einen Grund für die Lage der Generationen? (29.11.2026, Test H298/k515)
**Trägt teilweise** (Vorab 1123828; allgemeine Lage, Wirkung der Ströme und Nullteiler blind, Paritäts-Satz und Abschluss nicht blind; Python und Wolfram exakt stimmen überein). Anlass: Weggabel 2 aus H295, vom Autor gewählt.
- **Orthogonalität folgt:** Lässt man beliebige Einheitsvektoren zu, hat die Prüfgleichung aus H293 nur orthonormale Lösungen. 600 von 600 Suchläufen aus schiefer Lage enden bei einem orthonormalen Tripel, entweder ohne Gerade (Vorzeichen +1) oder auf einer Geraden (−1), nichts dazwischen. „Orthonormal“ war in H293 gesetzt. Das ist ein numerischer Befund, kein Beweis.
- **Paritäts-Satz (exakt):** Die Lage „keine Gerade“ ist genau die Lage, in der jede Generation ihr eigenes Vorzeichen frei hat (U_a ↦ −U_a bei festen übrigen Feldern ist ein Automorphismus von 𝕊). Die Felder tragen dann die Einheitsvektoren von 𝔽₂³, die Ströme die Summen zweier, die vierte Richtung (1, 1, 1), der Kern 0. Gleichwertig: Im Kern steht kein Wort mit ungerader Felderzahl (exakt 0 bis Grad 7), und Summenfeld mal Summenstrom ist null für jede Phase (allgemein 3·|cos χ|).
- **Gegenkandidat:** Abschluss spricht für die Gerade. Dort bilden Kern, Felder und Ströme eine abgeschlossene Oktonion-Algebra mit einem Kernterm dritter Ordnung (Phase 3δ); ohne Gerade erzeugen die Felder ganz 𝕊. Parität und Abschluss schließen sich aus. Die Daten (H268) stehen auf der Seite der Parität.
- **Unentschieden:** ℤ₃ der Kopien, „Kopie = Generation“, die Wirkung der Ströme auf die Felder (die Operator-Fassung der Prüfgleichung gilt in keiner Lage) und die Entsprechung von Feld und Strom zu Im- und Re-Baum (nur am Baum exakt, Unterschied φ).
- **Stand:** Keine Forderung, die im Bestand schon gestellt ist, wählt die Lage. Die Forderung „das Vorzeichen jeder Generation ist eine Konvention“ wählt sie eindeutig, ist aber neu und zur Lage gleichwertig (Umformulierung mit physikalischem Namen). Register unverändert, SÂ bleibt Setzung, OP4 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lage_grund_h298/Ergebnis_H298_Lage_Grund.md)

### Companion-Runde v4.10.0-r83 (29.11.2026): Frames elektrisch bzw. magnetisch dominant, als Konvention (Test H297/k514)
Entscheidung des Autors vom 29.11.2026: Die Frames liegen auf der Achse „elektrisch gegen magnetisch“ der Zustandsscheibe (R reines
E-Feld, M sieht |B|/|E| = β_sym, P Nullfeld, T magnetisch dominiert). r70 hatte die Achse offen gelassen. H297 hat geprüft, was das
erzwingt. Nicht blind. **Urteil: trägt teilweise.** Kein Wert ändert sich, das Register von v5.7.0 bleibt unverändert.
- **Was die Konvention ist:** die Wahl des Dualitätsrahmens, die r07 offen gelassen hatte. M steht beim Dualitätswinkel 0, T bei 90°; in
  r70 standen dieselben vier Zustände bei ±45°.
- **Erzwungen:** Die Gewichte 1 : x aus Konvention F sind die Gewichte auf den Ports von ½(1 + T), also die Energieanteile von E und B.
  Der Kompensator ½(1 + J_B) zeigt für alle vier Frames ½ : ½. J_B (E ↔ B) und die Tachyon-Abbildung D tauschen M und T; die Zeitumkehr T
  und die Parität lassen die Frames fest. J_B und D unterscheiden sich an den Frames nur in der Richtung des Energieflusses.
- **Umsetzung V1 (Wahl des Autors):** Der Port der Frames ist ½(1 + T). Alle Sätze aus r04.3, r27.1, r28.1, r70.1 und r70.2 gelten dann
  mit denselben Zahlen (Hopf-Zustand, Kickwinkel 28,78°, Überleben 0,7681). In r28.1 tauschen J_B und T die Rollen: Das Tachyon misst
  ideal über J_B (als Zwei-Qubit-Schaltung mit Qiskit nachgestellt).
- **Gewinn (nachträglich gefunden):** J_B tauscht M und T wieder, wie der Hauptkorpus es von J verlangt (r02.3). In r70 ließ J_B die
  Frames fest, und r28 hatte es deshalb durch D ersetzt. Der Kompensator bildet unter V1 den gemeinsamen Teil von M und T.
- **Preis:** Zwei Lesarten verlieren Inhalt: die Zuordnung der C5-Anteile zu M und T (v4.10.0-r20.4, r21.1; für alle Frames ½) und die
  Verbindung von C5-Schritt und Frame-Schritt in r27 (zwei Projektoren, 45° auseinander). Kein hergeleiteter Satz ist betroffen.
- **Alternativen:** V2 (Kompensator bleibt Port, Frames auf der neuen Achse) verliert Sätze und scheidet aus. V3 (nur die Namen drehen)
  ist dieselbe Mathematik mit r70 Wort für Wort, aber J_B ließe die Frames fest.
- OP1 ist nicht berührt: Die Konvention legt keine Zahl fest. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/achse_konvention_h297/Ergebnis_H297_Achse_Konvention.md), [Runde](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r83_achse_e_b/README.md)

### OP1: β_sym als Verhältnis |B|/|E| der Frames (29.11.2026, Test H296/k513)
Idee des Autors: Die Frames sind elektrisch bzw. magnetisch dominant. Geprüft wurde, ob β_sym dann aus einer Feldinvarianten oder aus der
Dualitätsdrehung folgt. Überwiegend nicht blind. **Urteil: trägt teilweise.**
- Die Lesart ist mit r70 verträglich (andere Achse der Zustandsscheibe, 45° Dualitätsdrehung) und gibt dieselben Zahlen: R ist das reine
  E-Feld, M sieht |B|/|E| = β_sym exakt, P ist das Nullfeld, T ist das magnetische Gegenstück. Die Portgewichte 1 : x sind die
  Energieanteile von E und B (76,8 % zu 23,2 %).
- R und M haben dieselben Invarianten. Sie sind ein Zustand für zwei Beobachter, und β_sym ist die Geschwindigkeit zwischen ihnen. Keine
  Invariante kann β_sym deshalb festlegen. T ist von R aus nur mit der Dualitätsdrehung erreichbar, nicht mit einem Schub.
- Der Feldtensor ist ein Erzeuger der Wandalgebra: E erzeugt Schübe, B Drehungen, u² = ¼(E² − B²). Die Feldregel ψ′ = uψ ist die
  Bewegungsgleichung einer Ladung in Spinorform. Die Setzung u² = 0 heißt in dieser Sprache „der Übergang wird vom Feld des Lichtpunkts
  erzeugt“. Das ist eine Umbenennung, kein Grund.
- Von 30 festen Kandidaten (Erzeuger = Feldzustand eines Frames) liegt nur diese Umbenennung im Fenster der W-Masse. Für eine Ladung im
  Nullfeld ist der Querimpuls linear in der Tiefe, nicht die Geschwindigkeit.
- Nachträgliche Lesart: Das Bild „ein Zustand, zwei Beobachter“ passt zum reinen Schub des Bestands (M bei der Rapidität
  ε = artanh β_sym) und gibt keinen Anlass für den Null-Fluss der Lesart ½ ln 3.
- Register bleibt beim Zählpostulat, OP1 offen. Welche Achse Konvention F meint, war hier nicht entschieden; seit H297 und Runde r83 ist sie per Konvention festgelegt (siehe oben). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/frames_e_b_h296/Ergebnis_H296_Frames_E_B.md)

### Companion-Runde v4.10.0-r82 (29.11.2026): Stand H281 bis H295 festgehalten
Entscheidung des Autors vom 29.11.2026. Die Runde hat keine eigene Rechnung; sie hält fünfzehn Tests und Erkundungen (H281 bis H295, H283 als Nachtrag r82.16) in Kurzform mit Status fest. Das Register von v5.7.0 ist veröffentlicht und bleibt unverändert. Keine neue Veröffentlichung.
- **Null-Wand (OP1):** Für die Setzung u² = 0 gibt es weiter keinen Grund; H284 bis H287 sind vier Umformulierungen (kleinste Verdrehung, gleiche Gewichte der zwei Routen aus r70, Haftung, Leck). Die Eingabe ½ ist das Gewicht des Spin-Lifts in G (H288); dass die Wand zu M sie trägt, bleibt gesetzt. m_W bleibt beim Zählpostulat.
- **Sektoren als Seiten der Wand:** Die Struktur trägt (H281), die Zahl nicht (H282, widerlegt).
- **Sprache ℂ ⊕ ℂ⁷:** Eine Produktformel für die Sedenionen trägt die Kopien, ihr S₃, den Erzeuger G und die Leck-Scherung (H289, H290). Messbar im Kern ist genau, was die 24 diagonalen Automorphismen fest lassen (H291).
- **Versatz φ:** bleibt Messzahl. Er folgt nicht aus Phasensummen (H290, H291) und ist keine Streuung von Kern oder Richtung (H292, H294, beide widerlegt).
- **Vorzeichenbit (OP4):** Mit Strömen als Kommutatoren der Generationsfelder und einem ℂ-linearen Wörterbuch ist s = +1 gleichbedeutend mit „die Generationen stehen nicht auf einer Geraden“ (H293, H295). Diese Lage ist gesetzt, nicht hergeleitet; ob ein späteres Register sie statt SÂ nennt, entscheidet der Autor.
- **Nachtrag r82.16 (H283, widerlegt):** Die Ganghöhe der gekräuselten Wand ist π mal die Einheit der Wand (1/Spiegelstärke), keine eigene Länge und keine Skala für Massen oder Λ; 0 von 36 Hierarchie-Vergleichen trifft. r56 bleibt.
OP1 bis OP5 bleiben offen. [Runde](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r82_wand_sprache_lage/README.md)

### OP4: Lage der Generationen ist mit dem Bestand verträglich; i = ±2G keine eigene Wahl (29.11.2026, Test H295/k512)
**Trägt** im Sinn von „verträglich“ (Vorab b8dac7e; überwiegend nicht blind, Erwartungen vorab notiert; Python und Wolfram exakt stimmen überein). Die Lage selbst bleibt gesetzt.
- Auf den Richtungen ist L(e₈) = 2G = −R(e₈). Erzeugt derselbe Operator die Brannen-Phase und das Flavor-i (ℂ-lineares Wörterbuch), dann ist das Vorzeichen unabhängig von L/R: +1 für „keine Gerade“, −1 für „Gerade“. Die Wahl i := −2G aus H293 entsprach einem antilinearen Wörterbuch.
- Das Vorzeichen hängt nicht an der Zuordnung Ort → Kopie (alle sechs Bijektionen gleich); H265 bleibt unverändert.
- Die alte Kern-Definition K₃ = K₁K₂ (H242) gilt für die Ströme, um 6δ gedreht: K_aK_b = ℓ·exp(6δ·2G)K_c. Bei δ = 0 ist das die alte Definition, am Baum π/12 steht das Flavor-i davor. Die Kern-Gerade ist in dieser Lage die Gerade der Ströme; die Generationen stehen auf drei der vier Richtungen ihres Komplements.
- Die vierte Richtung des Komplements kann nicht als vierte Generation eintreten: so(4)-Rest² = 17/18 für jede Phase.
- Bericht: Im Kern zeigt eine Gerade am Baum den Winkel 3δ = 45° ab Grad 3, die Lage ohne Gerade erst ab Grad 6 den Winkel 6δ = 90°.
- Stand nach H293/H295: Sind die Ströme Kommutatoren der Generationsfelder und ist das Wörterbuch ℂ-linear, dann ist SÂ gleichbedeutend mit „keine Gerade“. Es bleibt eine einzige geometrische Setzung. Register unverändert, OP4 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lage_vertraeglich_h295/Ergebnis_H295_Lage_Vertraeglich.md)

### OP4: Lage der Generationen und Vorzeichenbit (29.11.2026, Test H293/k510)
**Trägt teilweise** (Vorab 3b8ba3f; Lösbarkeit und erwartetes Vorzeichen nicht blind, Robustheit, Zwischenlagen und verbleibende Wahlen blind; Python und Wolfram exakt stimmen überein). Anlass: Weggabel 3 aus H291, vom Autor gewählt.
- Aufbau: Generationsfelder U_k = u(2πk/3 − δ, n_k); Kantenströme als Kommutatoren Y_ab = ½[U_a, U_b] (H264); Prüfgleichung aus H269 (Flavor-Algebra mit i := 2G).
- Exakt: Rest² = cos² 6δ. Die Darstellung gibt es genau bei δ = π/12 + n·π/6, also am Baum π/12 der geladenen Leptonen.
- Stehen die drei Generationen auf Richtungen, die keine Gerade der Fano-Ebene bilden, ist das Wörterbuch-Vorzeichen σ = +1 (Datenzweig), in allen 1344 Fällen (28 Tripel, jede Reihenfolge, jedes Vorzeichenmuster). Stehen sie auf einer Geraden (Quaternion-Tripel, die bisherige stillschweigende Wahl), ist σ = −1, in allen 336 Fällen. Die freie Händigkeit aus H269 fällt heraus.
- Zwischenlagen haben keine Lösung (kleinster Rest |sin 2χ|).
- Nicht drehend: Nummerierung der Kopien, Gegenalgebra bei festem G. Drehend: δ → −δ (bekannt aus H268) und i := −2G. Zusammen σ · sign(δ) · ε · ℓ = +1 (ε aus i = ε·2G, ℓ = +1 keine Gerade, −1 Gerade).
- Folge: Mit der Setzung „eine Drehung“ (H269) ist SÂ gleichbedeutend mit „die Generationen stehen nicht auf einer Geraden“. Diese Lage ist nicht hergeleitet; sie wäre die Setzung, die an die Stelle des Vorzeichens tritt, mit einer zweiten prüfbaren Folge (6δ statt 3δ im Kern, H291).
- Grenzen: Die alte Kern-Definition (H242, e₃ := e₁e₂) ist eine Gerade; in der neuen Lage bilden die Ströme, nicht die Generationen, das Quaternion-Tripel. Verträglichkeit nicht geprüft. Nachträglich beobachtet: Felder bei π/12 haben Ströme bei π/6 (die zwei Baumphasen wie Feld zu Strom); bei der gemessenen Phase ist der Rest sin 6φ.
- Register unverändert, SÂ bleibt Setzung, OP4 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/lage_generationen_h293/Ergebnis_H293_Lage_Generationen.md)

### OP3: Kern scharf, Richtungsphase gemischt? (29.11.2026, Test H294/k511)
**Widerlegt** (Vorab dd144d4; Kandidaten blind, Sätze nicht blind; Python und Wolfram stimmen überein). Anlass: offene Frage aus H292, vom Autor gewählt, mit β_sym als Wahrscheinlichkeit.
- Aufbau: Kern fest bei 45°, die Richtungsphase δ ist verteilt. Lesarten: Feldmittel, normierte Überlagerung, Mischung der Massen. Lagen im Raster π/24, 23 Gewichte wie in H292.
- Feldmittel: K − ⅔ = −(1 − B²)/3; zwei Phasen dürfen höchstens 0,32° auseinanderliegen.
- Mischung der Massen: Das Spektrum hängt nur an c = √2⟨e^{iδ}⟩ + ½⟨e^{−2iδ}⟩. Kein Treffer im Sehnentest (300 Rasterpaare), mit festen Gewichten (552) und mit Gleichverteilungen (300).
- Nachträglich und exakt: Die Kurve der reinen Phasen berührt das Dreieck m_k ≥ 0 genau an den Im-Bäumen ±π/12 und ist dazwischen nach außen gewölbt (Krümmung √2·cos 3δ). Jeder Punkt mit |δ| < π/12 ist ein Eckpunkt der Menge aller Mischungen. Das Spektrum der geladenen Leptonen (δ = 12,73°) lässt sich deshalb durch keine Verteilung der Richtungsphase als Mischung darstellen. Der Wendepunkt der Kurve liegt genau dann beim Re-Baum π/6, wenn K = ⅔ (andere Schreibweise, keine Herleitung).
- Normierte Überlagerung (1656 Kandidaten): kein Treffer; ein Kandidat im 1-%-Fenster (Gewicht 1 − β_sym² am Baum, Rest bei π/24, −0,24 %, 124σ), bei einer Zufallserwartung von 0,4 bis 5. Für jede zweite Lage gibt es ein passendes Gewicht; keines ist ein Strukturwert, der sich vom Zufall abhebt.
- Die Vorab-Notiz erwartete eine Schar exakter Mischungen; das war für den Im-Sektor falsch und ist in der Ergebnis-Notiz berichtigt. Im Re-Sektor gibt es solche Mischungen, aber keine zwischen Rasterlagen (2 nahe Paare bei 3,2 erwarteten).
- Zusammen mit H292: Kern und Richtung der geladenen Leptonen sind scharf. φ ist keine Unschärfe, sondern ein fester Drehwinkel. φ bleibt Messzahl, die Ruheregel gilt wieder.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/richtung_mischung_h294/Ergebnis_H294_Richtung_Mischung.md)

### OP3: Sitzt der Kern nur mit einer gewissen Wahrscheinlichkeit bei 45°? (29.11.2026, Test H292/k509)
**Widerlegt** (Vorab 1094980 mit Nachtrag 30a28d8; Kandidaten blind, Sätze nicht blind; Python und Wolfram stimmen überein). Anlass: Fragen des Autors vom 29.11.2026, auch ob β_sym die Wahrscheinlichkeit sein könnte.
- Aufbau: Kernwinkel κ = π/4 − ε mit einer Verteilung; die Richtungsphase folgt mit der Kopplung m (⅓ starre Familie aus H247; 1, 2, 3 Monome der Produktformel aus H290). Drei Lesarten: Feldmittel, Überlagerung mit Amplituden (auch Gegenvorzeichen), Mischung der Massen.
- Symmetrische Streuung um 45° erzeugt im Feldmittel und in der Überlagerung exakt kein φ. Die Verteilung müsste einseitig sein.
- Koide hält den Kern scharf: Aus |K − ⅔| ≤ 2σ_K folgt eine Streuung von höchstens 0,32° (Überlagerung) oder 0,08° (Mischung). Der Versatz der Richtung beträgt 2,27°.
- Einseitig heißt Koide verletzen: Nimmt die Richtung den Kern mit, dann ist K − ⅔ = −(2/(3m))·φ in führender Ordnung, also 1700 bis 12 500 σ_K. Für m = 1 hängt K exakt nur von φ ab (K = 0,6422 bei φ = x), für jede Verteilung.
- Festgeschriebene Kandidaten (blind): 5984 Verteilungen aus 16 Lagen (anderes Vakuum, Achsen, Raster π/12, Koide-Zahlen, ½ + J, Zählregel) und 23 Gewichten (Spinor-Hälfte, ℤ₃, G, HS-Stufen, Zählregel, β_sym). Kein Treffer; kein Kandidat in beiden weiten Fenstern. 14 liegen im 1-%-Fenster für φ (erwartet 9 bis 10), alle mit K zwischen 0,49 und 0,65.
- β_sym als Wahrscheinlichkeit (2560 Kandidaten mit β_sym, β_sym², (1 ± β_sym)/2, p₁, 1/γ_L und Komplementen): kein Treffer. Am nächsten in φ: β_sym² mit cos²κ₁ = ⅔ (−0,08 %, K = 0,605) und β_sym mit κ₁ = 30° (−0,65 %, K = 0,608).
- Rückwärts: Zwei-Punkt-Lösungen für φ = x und K = ⅔ gibt es nur mit einem Gewicht weit weg von 45° (zum Beispiel 7,3 % bei −52,9°), nie „leicht daneben“, und keine stimmt mit einem Strukturwert überein.
- Folge: φ bleibt Messzahl, die Ruheregel gilt wieder. Neu als notwendige Bedingung: Was φ erzeugt, muss den Kern auf 0,3° bei 45° lassen, also eine reine Richtungsdrehung sein.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_streuung_h292/Ergebnis_H292_Kern_Streuung.md)

### OP3/OP4: Welche Phasen sind messbar? Vierer-Summen in der Mischung (29.11.2026, Erkundung H291/k508)
**Widerlegt** nach der Vorab-Regel (Vorab d7c2cd8; Erkundung mit festen Fragen, teils blind; Python und Wolfram exakt stimmen überein). Anlass: Weggabel 3 aus H290, vom Autor gewählt. Gefallen ist die Vermutung „Tripel und Vierer sind alles“; sie wurde nach der Vorab-Notiz, aber vor dem Lauf auf Papier als falsch erkannt.
- Aufbau: Felder entlang der sieben Einheiten von Im 𝕆 mit freien Phasen α_a. Jedes Wort ist ein Monom; „sichtbar“ heißt, die Kombination erscheint im Kern span{1, e₈}.
- Der Satz (nachträglich, exakt für alle 127 Teilmengen): Sobald drei Felder nicht auf einer Geraden der Fano-Ebene liegen, ist genau das sichtbar, was die 24 diagonalen Automorphismen von 𝕊 fest lassen. Die Gruppe ist ℤ₃ × (ℤ₂)³: das ℤ₃ der Kopien (H241) und die Vorzeichenwechsel auf den Komplementen der Geraden. Liegen alle Felder auf einer Geraden, ist nur die Tripel-Summe sichtbar.
- Gitter (blind bestätigt): Die sieben Tripel-Summen erzeugen ein Gitter Λ mit ℤ⁷/Λ = ℤ₂ × ℤ₂ × ℤ₆ (Ordnung 24).
- Vierer: Eine Vierer-Summe α_a + α_b − α_c − α_d ist die Differenz zweier Tripel-Summen durch eine gemeinsame Richtung, die herausfällt. Es gibt 21. Sie haben Ladung 0 unter der gemeinsamen Drehung und sehen den Kopien-Kreis nicht.
- Neu: Drei Felder, die kein Quaternion-Tripel bilden, zeigen ab Grad 6 die doppelte Differenz 2(α_a − α_b) und die Sechser-Summe 2(α_a + α_b + α_c); sie sehen vom Kopien-Kreis ein ℤ₆.
- Mischung (blind bestätigt): Für zwei Sektoren mit Brannen-Belegung (H242) kommen nur Ladungen 0 und 3 vor. Alle Summen mit Ladung 0 sind vom gemeinsamen Versatz φ unabhängig; am Registerpunkt sind ihre Werte Vielfache von π/12. φ steht nur in den Tripeln, als 3φ. Vierer-Summen können φ nicht festlegen.
- Lesart der Setzung H273: „Gemeinsamer Versatz“ heißt, dass der Versatz eine einzige Phase von ℂ⁷ gegen den Kern ist; alle Summen mit Ladung 0 bleiben am Baum. Das ist eine Umformulierung, keine Begründung.
- Die Mischung des Modells liest über die Kopien-Amplituden mehr, als im Kern messbar ist (N̂ aus H173 hängt von δ_ν mit den Ordnungen 1 und 2 ab); dafür braucht sie eine Kopie als Bezugsrichtung.
- Folge: φ bleibt Messzahl. Register unverändert, OP3 und OP4 offen. Die Notiz enthält die Bilanz der Setzungen zu H290/H291.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/vierer_summen_h291/Ergebnis_H291_Vierer_Summen.md)

### OP3: Kopien als reelle Formen von ℂ⁷, und was das für φ heißt (29.11.2026, Test H290/k507)
**Trägt teilweise** (Vorab 70fee28; Teil A nicht blind, Phasen-Teil und φ-Teil blind; Python und Wolfram exakt stimmen überein). Anlass: Weggabel 2 aus H289, vom Autor gewählt.
- Sprache: Der Kern span{1, e₈} ist ℂ, die 14 übrigen Richtungen von 𝕊 sind ℂ⁷ = Im 𝕆 ⊗ ℂ (H289). Das ganze Produkt ist eine Formel: (z₁ + w₁)(z₂ + w₂) = [z₁z₂ − h(w₁, w₂)] + [z̄₁w₂ + z₂w₁ + conj(w₁ × w₂)], mit der hermiteschen Form h und dem komplex fortgesetzten Kreuzprodukt von Im 𝕆.
- Ein Bild für fünf Befunde (exakt): Die drei Kopien sind die reellen Formen e^{iθ}ℝ⁷ mit θ = kπ/3, die das konjugierte Kreuzprodukt erhält (H237); der Anteil außerhalb gibt die Leck-Energie 42 sin² 3θ (H238); die Phase e^{2πi/3} und die Konjugation sind Automorphismen und erzeugen das S₃ (H241; unter den Phasen bis n = 12 nur n = 3); der Spin-Lift G ist −i/2 auf ℂ⁷ und −3i/2 auf dem Kern (H247); Nullteiler sind die Nullvektoren w·w = 0 (H289).
- Am Rand (nicht blind): Ein Feld F = z + u_δ(p) erfüllt (F/√2)³ = −1 für jede Phase δ genau dann, wenn der Kern bei ±45° steht. Die Lage, die H247 aus K = ⅔ abliest, heißt in dieser Sprache: Das Feld ist eine sechste Einheitswurzel. Das ist eine andere Schreibweise, keine Herleitung von K = ⅔.
- Messbare Phasen (blind): Eine einzelne Brannen-Phase ist in keinem Wort eines Feldes sichtbar. Im Kern erscheint nur die Summe α₁ + α₂ + α₃ über ein Quaternion-Tripel. Über den festgeschriebenen Umfang hinaus (nachträglich) kommen bei vier Feldern ab Grad 4 Vierer-Summen der Art α₁ + α₂ − α₃ − α₄ dazu; die Erwartung „nur Tripel“ war unvollständig.
- Versatz φ (blind, mit Trefferregel): Für die Sektorfelder mit δ_Im = π/12 − φ und δ_Re = π/6 − φ und Kern bei ±45° ist die festgeschriebene Kandidatenmenge (Nullstellen und Extrema aller 548 Wörter bis Grad 5 je Variante in (0, π/12)) leer. Der Kernanteil ist flach. Jede Richtung trägt genau eine Harmonische mit fester Phase; Nullstellen und Extrema liegen nur bei π/12, π/8, π/6 und um π/4 verschoben. Nachträglich bis Grad 7 geprüft (20132 Wörter), ebenfalls leer.
- Folge: φ bleibt Messzahl, die Ruheregel gilt wieder. Register unverändert, OP3 offen, keine Companion-Runde.
[Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/komplexe_sprache_h290/Ergebnis_H290_Komplexe_Sprache.md)

### Turm: Welche Struktur hat die Leck-Scherung? (29.11.2026, Erkundung H289/k506)
**Trägt teilweise** (Vorab fd668ba; Erkundung mit festen Fragen, teils blind; Python und Wolfram exakt stimmen überein). Anlass: Weggabel 3 aus H287, vom Autor gewählt. Die Erkundung sucht keinen weiteren Grund für K = 2.
- Ausgangspunkt (H287): Für zwei Nullteiler von 𝕊 mit x·y = 0 ist der Durchgang M = L_x L_y nilpotent (M³ = 0) und gleich dem negativen Assoziator.
- Aufbau (blind): M bildet mit seiner Transponierten Mᵀ = L_y L_x ein exaktes sl(2)-Tripel, [[M, Mᵀ], M] = 2M bei N(x) = N(y) = 1. 𝕊 zerfällt in zweimal Spin 1, viermal Spin ½ und einen ruhenden Rest. Der ruhende Rest ist genau span{1, e₈}, der Kern aus H237. Singulärwerte von M: viermal √2, viermal 1. Gilt für alle 336 Paare von Basis-Nullteilern (exakt) und 200 allgemeine Paare.
- Scherung erster Stufe: Der doppelte Durchgang M², das Produkt L_x L_y R_x R_y und der Spin-½-Anteil von M haben Quadrat 0. Sie tragen die Wandalgebra (+, −) aus H276/H277 mit einem Spiegel-Element (symmetrisch, Quadrat +1), einem Verdrehungs-Element (antisymmetrisch, Quadrat −1) und der Scherung als Einbahn-Teil, obwohl im Turm keine Wand gespiegelt ist. Das Spiegel-Element ist ein Operator, keine Wand; die Spannung aus k452 bleibt.
- Stufen (blind): zwei Wände M = 0; drei Wände mit Spiegel Scherung erster Stufe (48 von 72 Paaren, sonst M = 0); vier Wände immer Scherung zweiter Stufe; fünf Wände 3696 von 5040 Paaren Scherung, 1344 nicht nilpotent.
- Gruppen: Die 84 Basis-Nullteiler bilden sieben Gruppen zu je zwölf, eine je Einheit von 𝕆 (die Box-Kites der Literatur), ohne Dreiecke. Nachträglich: Alle Scherungen vertauschen mit der Vierteldrehung J des Kreises aus H237. Die 14 Richtungen außerhalb von span{1, e₈} sind damit ℂ⁷ = Im 𝕆 ⊗ ℂ, die Nullteiler sind die Nullvektoren der komplexen quadratischen Form, und die Scherungen erzeugen genau sl(7, ℂ) (Dimension 96; schon eine Gruppe erzeugt alles).
- Kopien und Leck-Energie: Die Scherung hängt von der gemeinsamen Phase des Paares nicht ab; sie ist unter der ganzen Kreisdrehung unverändert und sieht die drei Kopien und ihr ℤ₃ nicht. Die Assoziator-Energie ist auf dem Kreis konstant (1344). Die Leck-Energie 42 sin² 3θ aus H238 misst etwas anderes, nämlich die fehlende Abgeschlossenheit eines Richtungsraums.
- Kein Stabilitätsrand: Auf dem Weg von einer Kopie zum Nullteiler ist das Maß q = 2(1 − t²)²/(2 − t² + 2t⁴) nie negativ und berührt die Null nur. Der Überschuss der Drehung über die Verzerrung ist 32 ‖x·y‖². Bei K = 2 (H280, H284, H286) wechselt u² dagegen das Vorzeichen.
- Was der Bestand vorgibt: nichts, was diese Scherung zur Wand zu M macht. Der lineare Fluss des Spin-½-Anteils bei der Tiefe ½ ln 3 gibt 0,549306; das ist die Lesart aus H276 und zählt nach der Vorab-Notiz nicht als Herleitung.
- Register bleibt beim Zählpostulat, OP1 offen. Weggabel in der Notiz (Empfehlung: anhalten). [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/leck_scherung_h289/Ergebnis_H289_Leck_Scherung.md)
### OP1: Woher kommt die Eingabe ½ der Wandtiefe? (29.11.2026, Test H288/k505)
**Trägt teilweise** (Vorab 6d49b0d; Identität nicht blind, Turm und Zählregeln blind; Python und Wolfram stimmen überein).
- Anlass: Die Lesart β = ½ ln 3 braucht zwei Setzungen, u² = 0 und die Eingabe ½ (tanh der Tiefe = ½). Die zweite war seit H271 ohne Herkunft.
- Quelle: Der Kopienwechsel der Feldgleichung ist G = −L(e₈)(½ + J) (H247, H274). In der Ebene (1, J) hat ½ + J genau die Rapidität artanh ½ = ½ ln 3 und den Betrag √3/2. Die ½ ist das Gewicht von Links- gegen Rechtsmultiplikation im Spin-Lift, also die Spinor-Hälfte; 3 : 1 ist das Verhältnis der Ladungen von Kern und Richtungen.
- Damit sind der Spektralversatz ½ (H270), die Ladungen 3/2 : ½ (H247) und die Spiegel-Lesart ½ (H276) dieselbe Zahl. Der Fixpunkt b = ½ aus k395 und die glatte Zählregel (k396) geben sie auf einem zweiten Weg.
- Blind: In allen 28 nicht assoziativen Wandmustern (Dimension 8, 16, 32; auch mit Spiegelwand außen) erzwingt die Verflechtung eindeutig die Gewichte ½ : 1. Nur in Dimension 4 bleibt das zweite Gewicht frei. Die Übertragung auf die Spiegelwand, in H278 gesetzt, ist ab drei Wänden Folge.
- Nachträglich: −G² = 2C + ¼ mit dem Kompensator C, also |G| = j + ½ (j = 1 auf dem Kern, j = 0 auf den Richtungen). Die Weggabel „glatte Fläche j + ½ oder Casimir-Fläche“ ist die Weggabel „Dirac-artig oder Laplace-artig“.
- Was fehlt: Der Bestand legt M über das Zählpostulat mit Casimir-Fläche fest (1/γ_L = 0,5363, nicht ½). Dass die Wand zu M die Rapidität von G trägt, bleibt gesetzt. Die beiden Setzungen treten nur paarweise auf: Im Fenster liegen „Casimir + Regel des Bestands“ und „j + ½ + Null-Fluss“, die gemischten Paare nicht.
- Trefferdichte: 5 von 12 Verhältnissen des Bestands liefern ½, ⅓ oder 3; es zählt der Typ der Quelle, nicht die Zahl.
- Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/eingabe_halb_h288/Ergebnis_H288_Eingabe_Halb.md)
### OP1: Ist die Haftung eine Nullteiler-Eigenschaft, die der Turm vorgibt? (29.11.2026, Test H287/k504)
**Trägt teilweise** (Vorab 7343bce; teils blind; Python und Wolfram stimmen überein). Die Erwartung war „widerlegt“; ein blinder Teil ging anders aus.
- Anlass: H286 las u² = 0 als „die Strömung haftet“, algebraisch „u hat einen Kern“. Nullteiler stehen im Turm (H239, H240). Berichtigung vorweg: Die einfache Fassung war schon in H277 verneint (Kontrolle am Sedenion-Nullteiler e₁ + e₁₀); der Vorschlag in H286 hatte das übersehen.
- Bis drei Wände, alle Vorzeichenmuster: „L_u hat einen Kern“, u² = 0 und L_u² = 0 sind dasselbe (keine Ausnahme; symbolisch für alle acht Muster bei drei Wänden). Das gibt es nur mit einer Spiegelwand.
- Sedenionen: Ein Nullteiler ist dort eine Drehung mit ruhendem Unterraum (L_x antisymmetrisch, Kern 4, Drehraten √2 und 2), also Haftung ohne Scherung, wie eine Drehung um eine Achse. Die Gleichwertigkeit endet bei vier Wänden, zusammen mit der Alternativität.
- Blind, neu: Der Durchgang durch zwei Wände, die sich auslöschen (x·y = 0), ist in 𝕊 immer nilpotent: M = L_x L_y hat Rang 8, M² Rang 2, M³ = 0, für alle 336 Paare von Basis-Nullteilern (exakt). M ist der negative Assoziator, also das Leck aus k452 als Abbildung. Der Fluss ist auf einem Teil linear, auf einem Teil quadratisch in der Tiefe.
- Was der Bestand vorgibt: nichts davon. Eine Spiegelwand kommt nur aus der stabilen Trennung (k449); die Leck-Energie (H238) wird im Bestand minimiert, nicht verlangt; ein Produkt zweier Multiplikationen als Erzeuger der Feldregel steht nirgends.
- Nebenbefund: „u ist Nullteiler“ allein gibt in der Zwei-Wand-Algebra nur u² ≥ 0 (Lesart ≤ ½ ln 3); u² = 0 folgt erst mit „u rein imaginär“.
- Die Notiz enthält die Bilanz der Setzungen H284 bis H287: Die Setzung u² = 0 hat viermal den Namen gewechselt (kleinste Verdrehung, gleiche Gewichte, Haftung, Leck) und ist nicht begründet; das Ziel ½ ln 3 ist selbst gesetzt. Empfehlung an den Autor: den Strang „Grund für K = 2“ anhalten.
- Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/nullteiler_haftung_h287/Ergebnis_H287_Nullteiler_Haftung.md)
### OP1: Folgt das gleiche Gewicht von Schub und Drehung aus der Strömungslehre? (29.11.2026, Test H286/k503)
**Trägt teilweise** (Vorab e790a0c; überwiegend nicht blind; Python und Wolfram stimmen überein). Anlass: Frage des Autors nach H285.
- Wörterbuch (exakt): Liest man die Feldregel ψ′ = u ψ als ebene, volumentreue Strömung, so ist die Wandalgebra die Algebra der Geschwindigkeitsgradienten. Die Drehung i ist der Wirbel, Spiegel und Schub (j, k) sind die Verzerrung. Das Okubo-Weiss-Maß ist Q = −u². Die Zuordnung ist keine Wahl: Die Killing-Form ist auf i negativ, auf j und k positiv.
- K = 2 (u² = 0) ist damit die einfache Scherströmung (Couette), bei der Wirbelstärke und Verzerrungsrate gleich groß sind.
- Haftbedingung (Satz): Haftet eine volumentreue Strömung an einer Wand, so ist dort u² = 0, ohne Feinabstimmung, in zwei und drei Dimensionen. Für die lineare Feldregel ist das der ruhende Zustand aus H284 in anderer Sprache; der Grund der Haftung (Zähigkeit) steht nicht im Bestand.
- Rayleigh-Kriterium: Der Rand der Stabilität aus H284 ist das Rayleigh-Kriterium einer rotierenden Scherströmung; H280 ist eine Verzerrung mit gedrehten Hauptachsen, der Anteil K/2 ist der Coriolis-Anteil des mitgedrehten Rahmens.
- Relaxation auf den Rand (blind): In einem Minimalmodell mit Antrieb, Rückwirkung und Dämpfung ν endet die Wand auf allen 72 Gitterpunkten über der Schwelle bei u² = ν² (Abweichung 4·10⁻¹²), unabhängig von den übrigen Parametern; darunter bleibt sie, wo sie ist. Die frei gewählten Kosten der Verdrehung aus H284 entfallen. Die Lesart läge dann bei oder knapp unter ½ ln 3 (im Fenster für ν/m ≤ 0,065), auf der anderen Seite als das Zählpostulat.
- Scheitern: Beltrami-Strömung bindet K nicht an m. Kelvin-Helmholtz an der tanh-Wand gibt die neutrale Wellenzahl α_c = m; ein Treffer verlangt einen gewählten Faktor 2.
- Grenzen: Zähigkeit, Antrieb und Dämpfung stehen nicht im Bestand; die Relaxation braucht viele Wandtiefen. Möglicher Anschluss an den Bestand: Haftung heißt „u ist Nullteiler“, und Nullteiler stehen im Turm (H239, H240); nicht geprüft.
- Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/stroemungslehre_h286/Ergebnis_H286_Stroemungslehre.md)
### OP1: Trägt der Rand der Stabilität bei endlicher Wandtiefe, und folgt das gleiche Gewicht aus Bekanntem? (29.11.2026, Test H285/k502)
**Trägt teilweise** (Vorab fc54a17; überwiegend nicht blind; Python und Wolfram stimmen überein).
- Frage: H284 gab K = 2m als Rand zwischen exponentiellem und beschränktem Fluss, aber nur für eine unendlich lange Wendel und mit einem neuen Minimalprinzip. Überträgt sich das auf die Tiefe ½ ln 3, und folgt „kleinste Verdrehung“ aus G, Casimir-Energie oder Zählregel?
- Neuer Befund: Auf der Höhenlinie des Zustands (t = tan(θ/2), Frames R 0, M β_sym, P 1, T 1/β_sym) wirken die beiden Routen aus r70.2(d) als Möbius-Abbildungen: der Schub als t ↦ (t + tanh η)/(1 + t tanh η), die Dualitätsdrehung als t ↦ (t + tan α)/(1 − t tan α). Ihre Erzeuger bilden mit der Dehnung genau die Wandalgebra aus H276 bis H280 (eine Drehung, zwei Spiegel). Der Null-Fluss (u² = 0, K = 2) ist dort der Fluss, in dem beide Routen gleich gewichtet sind: t = s, also Lesart gleich Tiefe.
- **Berichtigung zu H284:** Die Aussage „der Schub aus r70.2(d) ist nicht die Einheit k der Wand, die Spur aus H277 ist geschlossen“ gilt nur im Feldraum (dort vertauschen die Routen). Auf der Höhenlinie sind Schub und Drehung die Einheiten k und i. Offen ist das Gewicht der Routen.
- Voraussetzung dabei: Nach jedem Schritt wird wieder ein reiner Zustand derselben Höhe genommen („ein Frame ist eine Höhe“). Ohne das friert die Drehung ein. Als Dynamik ist das gesetzt.
- Endliche Tiefe: keine scharfe Bedingung. Aus den vier Frames folgt nur B/A > −0,3018 (T muss erreichbar sein); das Fenster der W-Masse [−0,0042; +0,0086] liegt ganz darin. Eine obere Schranke käme erst von einer Leiter länger als 30,8 Wandtiefen.
- Gewicht aus Bekanntem: nein. Die Casimir-Summe macht eine Verdrehung nur mit Fermionen-Vorzeichen teuer, und die Statistik je Frame ist OP1 selbst. G erhält u² (H278). Die Zählregel enthält keine Größe für das Gewicht. Von sieben festen Gewichten liegt nur 1 : 1 im Fenster, und das ist die Setzung aus H276 in neuer Gestalt.
- Stand: Die Setzung „K = 2“ heißt jetzt „die zwei Routen aus r70 zählen gleich“. Sie ist an den Bestand angeschlossen, aber nicht begründet. Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rand_der_stabilitaet_h285/Ergebnis_H285_Rand_der_Stabilitaet_Hoehenlinie.md)
### OP1: Was bindet die Drehrate der gekräuselten Wand an die Spiegelstärke? (29.11.2026, Test H284/k501)
**Trägt teilweise** (Vorab f4ab274; überwiegend nicht blind; Python und Wolfram stimmen überein).
- Frage: H280 gab u² = m² − K²/4 für eine Wand, deren Spiegelrichtung sich mit der Rate K dreht. Null ist das genau bei K = 2m. Gibt es einen Grund für K = 2m?
- Fünf Kandidaten, Liste vorab fest. Windungszahl: scheitert (ein fester Drehwinkel über die Tiefe gibt K = 2,86; 5,72; 11,44). Stationarität: Ein im mitgedrehten Rahmen ruhender Zustand existiert genau bei K = 2m, das ist aber dieselbe Aussage wie u² = 0. Selbstkonsistenz mit G: Der Fluss ist genau bei gleichem Gewicht beider Wandeinheiten linear; G legt das Gewicht nicht fest. Zwei Routen aus r70.2(d): In der Darstellung von r70 vertauschen Schub und Dualitätsdrehung, ihre Summe ist eine Schraube und kein Null-Element.
- Rand der Stabilität: K = 2m trennt exponentiellen von beschränktem Fluss. Mit einer beliebigen wachsenden Kosten der Verdrehung und einer Strafe für exponentielles Wachstum liegt das Minimum exakt bei K = 2m, mit Knick, für ein offenes Gebiet der Parameter (b/a > 4m). Das ist keine Feinabstimmung mehr.
- Grenzen dieses Mechanismus: Er gilt für die unendlich lange Kreis-Wendel. Bei der Wandtiefe ½ ln 3 (0,17 Ganghöhen) gibt es keinen Knick. Bei elliptischer Wendel liegt der Rand woanders (2,0985 bei 1 : 1,1), und die Lesart ist nicht mehr gleich der Tiefe. „Kleinste Verdrehung“ ist ein neues Prinzip.
- Nachträglich: Stabilität allein verlangt K ≥ 2m, also mit der Tiefe ½ ln 3 eine Lesart ≥ 0,549306 (m_W ≥ 80,3572 GeV). Einseitige Schranke unter den Setzungen des Strangs, kein Test.
- Die Notiz enthält eine Bilanz der Setzungen von H271 bis H284. Register bleibt beim Zählpostulat, OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/k_gleich_2_h284/Ergebnis_H284_Grund_fuer_K_gleich_2.md)
### OP1/OP3: Welche Lesart gilt bei u² ≠ 0? (29.11.2026, Test H282/k499)
**Widerlegt** (Vorab 3ba0ede; überwiegend nicht blind; Python und Wolfram stimmen überein).
- Frage: H281 gab für die Zuordnung „Im = Verdrehung, Re = Spiegel“ zwei Zahlen, eine knapp außerhalb und eine innerhalb des Fensters der W-Masse. Welche gilt?
- Hergeleitet (exakt): Es sind keine zwei Normierungen, sondern zwei Auslesen. H276 liest vom Lichtpunkt P aus, H277 von einer Seite aus. Für u = t i + m k gibt die erste m·T, die zweite (t − m)·T. Beim reinen Spiegel stimmen sie überein, bei u² = 0 unterscheiden sie sich um den Faktor 2.
- Sieben feste Auslesen, Bedingungen vorab: Anschluss 1 (H275), bei φ = 0 Lesart gleich Tiefe, keine Wahl nach φ, Verhältnis zweier Amplituden. Drei sind zulässig.
- Ergebnis mit dem gemessenen φ: von P aus β = tanh(p tan 2φ)/tan 2φ = 0,548959 (m_W = 80,3421 GeV, −2,58σ); von der Seite aus β = 0,537511 (Abweichung erster Ordnung in φ, −66σ). Keine zulässige Auslese liegt im 2σ-Korridor. Von P aus fehlen 0,6σ bis zur Grenze; ein Ausschluss bei 3σ ist das nicht.
- Die Lesart im Fenster aus H281 (0,549220) verlangt Seiten, die sich um 2φ mitdrehen.
- Folge: Die Struktur aus H281 bleibt stehen. Wer sie annimmt, muss die Lesart ½ ln 3 aufgeben oder die mitgedrehten Seiten begründen. Register bleibt beim Zählpostulat, φ bleibt Messzahl. OP1 und OP3 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/normierung_lesart_h282/Ergebnis_H282_Normierung_der_Lesart.md)
### OP1/OP5: Ganghöhe der gekräuselten Wand als Skala (29.11.2026, Test H283/k500)
**Widerlegt** (Vorab 41500c4; Teil A nicht blind, Teil B eingeschränkt blind; Python und Wolfram stimmen überein).
- Frage: H280 gibt bei K = 2 eine Ganghöhe von 5,72 Wandtiefen, die erste Länge im Modell. Folgt daraus eine Skala für Massen oder für Λ?
- Hergeleitet (exakt): Alle Lesarten der Wand bleiben gleich, wenn man Länge, Spiegelstärke und Drehrate zusammen umskaliert. Die Ganghöhe ist π mal die Einheit der Wand (1/Spiegelstärke), und diese Einheit hat im Bestand keinen Wert. Die Ganghöhe ist also keine eigene Länge und enthält keine neue Zahl (sie ist die Setzung K = 2 als Länge).
- Dimensionslose Hierarchien (36 Vergleiche, Liste vorab fest: Potenzen und Exponentiale von π und 2π/ln 3 gegen Lepton-Massenverhältnisse, ln(M_Pl/v), ln(Λℓ_P²)): kein Treffer; am nächsten R³ = 187 gegen m_μ/m_e = 207. Moden längs der Wendel haben nur Massenverhältnisse 2n.
- Nachträglich: 49 Windungen träfen ln(Λℓ_P²) nur mit K = 2,00276; das ist einstellbar (freie ganze Zahl), keine Vorhersage.
- r56 bleibt (keine eigene Skala im Bestand), Register beim Zählpostulat, OP1 und OP5 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/ganghoehe_skala_h283/Ergebnis_H283_Ganghoehe_als_Skala.md)

### OP1/OP3: Sektortausch und Seitentausch der Wand (29.11.2026, Test H281/k498)
**Trägt teilweise** (Vorab b816735; überwiegend nicht blind; Python und Wolfram stimmen überein).
- Frage des Autors: Was ist, wenn man das Linke über das Rechte legt, also den Tausch der beiden Lepton-Sektoren (H225) und den Seitentausch der Wand (H277) als dieselbe Symmetrie liest?
- Aufbau: Die Kopplungen der beiden Sektoren (c_Im = i c_Re bei gleicher Stärke) werden als ein Element der Zwei-Wand-Algebra gelesen. Der Sektortausch ist dann in allen 16 geprüften Einbettungen eine einfache Operation der Wand.
- Sektoren als Seiten: Der Sektortausch ist genau ein Seitentausch (Ad(k)). Der Fixpunkt π/8 ist dann der reine Spiegel, und der Datenpunkt liegt weit von der Wand ohne Rückweg (Lesart 0,519 bzw. 0,538 statt 0,549).
- Im-Sektor als Verdrehung, Re-Sektor als Spiegel: Der Sektortausch ist die Multiplikation mit der Spiegeleinheit. Die Sektorstruktur aus H170 ist dieselbe Aussage wie „Spiegel und Verdrehung gleich stark“ (H276). φ ist der Rest: K = 2 cos 2φ, bei φ = 0 ist u² = 0. Mit dem gemessenen φ gibt die Normierung aus H276 β = 0,548961 (außerhalb, −2,6σ), die aus H277 β = 0,549220 (innerhalb, −1,2σ). Nach dem vorab festen Kriterium zählt das nicht.
- Bindung: Der gemeinsame Winkel ist eine Linksmultiplikation, der Winkelabstand eine Rechtsmultiplikation. G mit seinem Rechtsgewicht würde die Sektoren im Verhältnis −3 : 1 auseinanderdrehen, gegen die Daten. Ein Zusammenhang erster Ordnung zwischen φ und β_sym besteht nicht.
- Gesetzt: die Einbettung, die Lesart als Erzeuger an der Wand, die Normierung. Register bleibt beim Zählpostulat, φ bleibt Messzahl. OP1 und OP3 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/sektor_seite_h281/Ergebnis_H281_Sektortausch_und_Seitentausch.md)
### OP3: φ durch die HC-Schleife (29.11.2026, Test H279/k496)
**Widerlegt** (Vorab 2410b8a; Teile A1/A2, B0, B1 nicht blind; Python mit Qiskit und Wolfram stimmen überein).
- Frage: Folgt der gemeinsame Versatz φ = 0,0395773 aus dem HC (der selbstjustierenden HC-Schleife aus k395/k396)?
- Schleife: Die Schleife vergisst φ. Ihr Fixpunkt ist b*(α) = 1/(1 + 2 sin α), und der einzige Winkel-Fixpunkt ist α = π/6. Wie man φ auch einspeist, heraus kommen nur π/24, π/12, π/8, π/6. Als kleine Störung eingespeist trifft φ auch β_sym nicht (bestenfalls +1,1 %).
- Tausch: Ein HC entlang der Sektor-Achse erhält den Sektortausch. Nur ein selektiver Kollaps auf einer anderen Achse bricht ihn, über Gewichte ≥ 0. Dann liegt das Minimum zwischen π/12 und π/6 (den freien Endpunkten aus H273). Für φ bräuchte es das Gewicht −1,606, also eine Überlagerung mit Gegenphase statt einer Messung.
- Bindung: Der Überlapp der Sektor-Vakua ist cos²((δ_Im − δ_Re)/2). Er ist bei gleichen Spektren am größten und verstärkt damit die Drift. Ein gesetzter Bindeterm cos 2Δ bindet erst ab etwa 35|q| und führt dann wieder auf π/8.
- φ bleibt die eine Messzahl des Leptonbilds; für Fable notiert: Gibt es eine Interferenz der Sektor-Vakua mit Gegenvorzeichen? OP3 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_schleife_phi_h279/Ergebnis_H279_phi_durch_HC_Schleife.md)
### OP1: Gekräuselte Spiegelwand (29.11.2026, Test H280/k497)
**Trägt teilweise** (Vorab 48bda9c; teilweise nicht blind; Python und Wolfram stimmen überein).
- Frage des Autors: Was passiert, wenn die Spiegelwand nicht glatt, sondern gekräuselt ist?
- Hergeleitet (exakt): Dreht sich die Spiegelrichtung gleichmäßig mit der Rate K, so ist der Erzeuger im mitgeführten Rahmen u = j + (K/2) i mit u² = 1 − K²/4. Die Kräuselung wirkt wie eine Verdrehung der Stärke K/2. Bei K = 2 ist u² = 0 und das Verhältnis gleich der Tiefe (½ ln 3 = 0,5493).
- Eine Kräuselung ohne Drehsinn tut das nicht: Sinusförmig bleibt u² ≥ 0 auf der ganzen Karte, und wo es null wird, wirkt die Wand gar nicht. Schwankung der Tiefe quer zur Wand senkt die Spiegel-Lesart (½ − (3/8)σ²). Zufällige Rauigkeit lässt den Spiegel bestehen, nur schwächer.
- Kandidaten für K aus dem Bestand (fünf, vorab fest): ½, 1, 3/2, 3 liegen außerhalb; K = 2 trifft, ist aber die Setzung „Verdrehung so stark wie der Spiegel“ aus H276 in anderer Gestalt. Die W-Masse lässt K ∈ [1,9958; 2,0086].
- Offen in neuer Gestalt: Was bindet die Drehrate der Spiegelrichtung an die Spiegelstärke? Die Ganghöhe wäre 5,72 Wandtiefen (Bezug zu OP5 ungeprüft).
- Register bleibt beim Zählpostulat. OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kraeuselwand_h280/Ergebnis_H280_Gekraeuselte_Spiegelwand.md)

### OP1: Links-Asymmetrie von G und die Wand ohne Rückweg (29.11.2026, Test H278/k495)
**Trägt teilweise** (Vorab ef9f1f8, Nachtrag 400f244; überwiegend nicht blind; Python und Wolfram stimmen überein).
- Frage: Unterscheidet der Kopienwechsel-Erzeuger G = −½ L(e₈) − R(e₈) (H267, −3 : 1) die beiden Seiten der Wand, und erzwingt er B = 0?
- Äußere Einheit als Verdrehung (der Fall von H267): keine Unterscheidung. G ist antisymmetrisch, hat keinen Jordan-Block, und ein Seitentausch lässt es fest.
- Äußere Einheit als Spiegel (Lesart der Wand zu M aus H276): G hat die Eigenwerte ∓3/2 auf den beiden Seiten und ∓½ auf Hinweg und Rückweg. Die Einbahn-Richtungen sind genau die Eigenrichtungen von G; bei drei Wänden bestehen beide Eigenräume (je dreidimensional) ganz aus Null-Elementen. Jeder Seitentausch schickt G auf −G.
- Kein Zwang: G erhält u² = −AB. Der Rückweg skaliert relativ zum Hinweg wie e^t, wird aber nie exakt null; welche Richtung bleibt, hängt an der Flussrichtung, die nicht im Bestand steht.
- Zahlen: Die wörtliche Lesart −3 : 1 (B/A = −1/3 oder −3) liegt weit außerhalb des Korridors. Bis ins Fenster der W-Masse braucht es mindestens 4,75 e-Falten. t = 2π läge 3,7·10⁻⁶ neben dem Zählpostulat; nach dem vorab festgelegten Kriterium kein Treffer, und vier von zehn Kontrollwerten liegen im Korridor.
- Gesetzt: die Übertragung von G auf eine Wand mit Spiegeleinheit. Register bleibt beim Zählpostulat. OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/einbahn_g_h278/Ergebnis_H278_G_Asymmetrie_Einbahn.md)

### OP1: Kein Grund im Bestand für u² = 0; Wand ohne Rückweg (29.11.2026, Test H277/k494)
**Widerlegt** (Vorab 23d4452; überwiegend nicht blind; Python und Wolfram stimmen überein).
- Frage: Gibt es einen Grund dafür, dass an der Wand zu M gerade u² = 0 gilt (verbleibende Setzung aus H276)?
- Hergeleitet: Der Erzeuger an der Wand zerfällt in Hinweg und Rückweg, u = A n₊ + B n₋ mit u² = −AB. u² = 0 heißt: kein Rückweg. Dann ist das Verhältnis exakt gleich der Tiefe. Die drei Lesarten der Tiefe ½ ln 3 sind B/A = −1 (½), 0 (0,5493) und +1 (0,6122).
- Kandidaten: Stabilität gibt nur die Ungleichung AB ≥ 0 (u² = 0 ist ihr Rand). Selbstdualität liegt bei √2 − 1, außerhalb. Dephasierung friert den Fluss ein. Eine Regel mit Projektor gibt B = 0 nur als Annahme.
- Dagegen: Die Frame-Gleichberechtigung (als Tausch der beiden Seiten) und die Erhaltung der Intensität verlangen |A| = |B|, also Spiegel oder Verdrehung, nicht den Einbahn-Fall. Diese Übertragung der beiden Prinzipien auf den Erzeuger an der Wand ist eine Lesart.
- Folge: Die Lesart β_sym = ½ ln 3 braucht eine Wand ohne Rückweg als eigene, symmetriebrechende Annahme. Die W-Masse lässt B/A ∈ [−0,0042; +0,0086]; das Zählpostulat entspräche B/A = +0,0018 (Umrechnung, keine Herleitung).
- Register bleibt beim Zählpostulat. OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/einbahn_h277/Ergebnis_H277_Grund_fuer_Null_Einheit.md)

### OP1: Feldregel an den Wänden, Null-Einheit und linearer Fluss (29.11.2026, Test H276/k493)
**Trägt teilweise** (Vorab b119f60; überwiegend nicht blind; Python und Wolfram stimmen exakt).
- Frage: Folgt die Setzung aus H275 („innerer Feldwert = Lage in der äußeren Wand“) aus der Feldregel ψ′ = u w ψ?
- Hergeleitet: An einer Spiegelwand (j² = +1) gibt die Regel tanh der Tiefe, an einer Verdrehung (i² = −1) tan. Der Wechsel zwischen den Basen (1, j) und ½(1 ± j) ist die bisher gesetzte Regel x = (1−b)/(1+b); die Frames P, M, R, T liegen auf einem Fluss mit der Rapidität −ln β_sym (unter der Lesart, dass die Kompensator-Einheit die Spiegeleinheit ist).
- Hergeleitet: Sind Spiegel und Verdrehung gleich stark, ist u² = 0 und das Verhältnis ist exakt gleich der Tiefe. Solche Null-Einheiten gibt es genau dann, wenn der Turm mindestens zwei Wände und darunter mindestens einen Spiegel hat; der reine Divisionsturm hat keine. Zwei Spiegelwände geben von selbst eine Verdrehung, (e₁e₂)² = −1.
- Dieselbe Tiefe ½ ln 3 liest sich als ½ (Spiegel), 0,5493 (gleich stark) oder 0,6122 (Verdrehung); nur die mittlere liegt im Korridor. Die Daten lassen für die Abweichung von „gleich stark“ nur q² ∈ [−0,0086; +0,0042]; das Zählpostulat entspräche q² = −0,0018.
- Nicht hergeleitet: dass an der Wand zu M gerade u² = 0 gilt und dass die Spiegel-Lesart ½ ist. Das ist die verbleibende Setzung in schärfster Form (gleichwertig tanh β_sym = ½).
- Register bleibt beim Zählpostulat. OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/null_fluss_h276/Ergebnis_H276_Feldregel_Lage_in_der_Wand.md)

### OP1: Rapidität aus der Wand zwischen innerem und äußerem Feld (29.11.2026, Test H275/k492)
**Trägt teilweise** (Vorab 18d612f, Nachtrag db94761; überwiegend nicht blind; Python und Wolfram stimmen).
- Frage des Autors: Erklärt die Wechselwirkung von innerem und äußerem Feld, warum die Rapidität der übergeordneten Stufe bei uns als Geschwindigkeit gilt (H271, β_sym ≈ ½ ln 3)?
- Hergeleitet: Die Wandgleichung aus k449, φ′ = (1−φ²)/w, ist die Boost-Gleichung. Die Tiefe in der Wand ist eine Rapidität, der Feldwert die zugehörige Geschwindigkeit. Eine Stufe zwischen zwei Wellenzahlen ist ein Boost mit η = ½ ln(k₁/k₂) und Reflexion r = tanh η; über Wände ohne Zwischenphase addieren sich die η. Der Casimir-Spalt (−7/8) hängt dagegen nur vom Produkt der Reflexionen ab und kennt keine Rapidität.
- Im Bestand steckt schon eine zweite Rapidität: 1/γ_L = tanh(−ln β). Der glatte Fall (b = ½, β = 1/√3, k395/k396) ist genau eine Wand mit Verhältnis 3 : 1 und η = ½ ln 3.
- Nicht hergeleitet: dass wir η selbst als β_sym ablesen. β_sym ist im Modell ein Amplitudenverhältnis; als solches gibt die Wand nur ½ (−275σ) oder 1/√3 (+152σ). Linear gleich η ist allein die Tiefe in der Wand. Dafür braucht es die neue Setzung „innerer Feldwert = Lage in der äußeren Wand, in Wandbreiten“.
- Von elf vorab festen Kandidaten liegt nur ½ ln 3 im Korridor (seit H271 bekannt, kein neuer Beleg). Eine Sinus-Gordon-Wand gäbe 0,561 oder 0,881. Das Zählpostulat erreicht der Mechanismus nicht. Zufallskontrolle: ln(1+√2) trifft m_W/m_Z auf 1,0σ ohne Grund.
- Das Register v5.7.0 bleibt beim Zählpostulat (m_W 80,3615 GeV); ½ ln 3 (80,3572 GeV) bleibt Alternativlesart. OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rapiditaet_wand_h275/Ergebnis_H275_Rapiditaet_aus_Wand.md)

### Auseinanderdriftende Sektoren: Winkel laufen auseinander, Spektren werden gleich (29.11.2026, Test H273/k490)
**Trägt** (Vorab 381edfd; führende Ordnung q → 0⁻ nach H236; Endpunkte nicht blind; Python und Wolfram stimmen).
- Bekommen Im-Sektor (geladene Leptonen) und Re-Sektor (Neutrinos) je einen eigenen Drehwinkel, laufen sie zu π/12 und π/6 auseinander (Abstand 0,26 statt 0,0038). Der Mittelwert ist genau π/8. Dieser Zustand liegt tiefer als das gemeinsame Minimum, und π/8 ist bei freiem Abstand kein Gleichgewicht.
- An den Endpunkten ist in beiden Sektoren δ = 0, die zwei leichten Massen sind gleich. Die Vakuumenergie will gleiche Spektren, die Daten zeigen verschiedene.
- Am Datenpunkt zieht sie am Neutrino-Winkel 1,6-mal stärker: Der Abstand wächst zuerst. Der gemeinsame Versatz (H168) ist also eine Setzung, kein Gleichgewicht.
- Heute: Im-Sektor durch Atomuhren auf < 2·10⁻¹⁸ pro Jahr eingefroren; Re-Sektor 10⁷-mal freier (Kosmologie bei festem Δm²₃₁ 2·10⁻¹¹ pro Jahr; bei fester Skala bleibt Σm_ν exakt gleich, dann nur Labor 6·10⁻⁴ pro Jahr, für JUNO prüfbar).
- H271-Lesart: Wächst die Stufengeschwindigkeit v über ½, gleichen sich W und Z an; harte Grenze v = tanh 1 (γ_L → ∞); heute |Δv| < 3·10⁻⁴.
- Neue offene Frage: Was hält die Sektoren zusammen? φ nicht angepasst; OP3/OP4 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/sektor_drift_h273/Ergebnis_H273_Sektor_Drift.md)

### OP1: Fehlerkorridor von β_sym und Lorentz-Lesart von ½ (29.11.2026, Test H271/k488)
**Trägt teilweise** (Vorab 66be8de; artanh ½ nicht blind; Python und Wolfram stimmen).
- Das m_W-Fenster (PDG 2026, 2σ) erlaubt nur β ∈ [0,549074; 0,549784], also ±0,06 % um β_sym. 2^(1−γ_L) liegt bei −1,47σ darin.
- artanh ½ = ½ ln 3 = 0,549306 (Rapidität von c/2, bei uns als Geschwindigkeit gelesen) liegt bei −0,68σ. Zufallsbasis 3,5 % (kleinste Grammatik) bis 23 %.
- Keine andere Frame-, Boost-, Versatz- oder verschachtelte Lorentz-Lesart von ½ trifft. Die Lesart ist gesetzt, mit dem Zählpostulat überbestimmt (1,8·10⁻⁴).
- Festgeschrieben: m_W 80,3572 GeV (½ ln 3) gegen 80,3615 GeV (Zählpostulat). OP1 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/beta_lorentz_h271/Ergebnis_H271_Beta_sym_Lorentz.md)

### OP2 ohne Riemann: Dirac-Operator auf dem antisymmetrischen Sektor aus der Kopien-Feldgleichung (29.11.2026, Erkundung H270/k487)
**Trägt teilweise** (Kriterien vorab, Commit f1763ae; nicht blind; Python und Wolfram stimmen exakt).
- L₀ = Dirac-Hamiltonian der Feldgleichung aus H237 ist selbstadjungiert, ohne die zurückgezogene Riemann-Arbeit.
- J = −L(e₈)R(e₈) (gesetzt) ist +1 auf dem Kern {1, e₈} und −1 auf den 14 Kopien-Richtungen; L₀ vertauscht nicht mit J (ungerader Anteil 7/32).
- D₋ = A L₀ A ist selbstadjungiert, D₋² = |k|² − K mit Rang K = 2 (Umweg über den Kern); Spektrum (x − k₈)(x + k₈)(x² − |k|²)⁶. Existenz und Selbstadjungiertheit
  von OP2 sind damit nativ erfüllt.
- Der Spektralversatz ist ½ (Spinor-Holonomie), nicht β_sym: Teil (D3) bleibt beim Rest von OP1. OP2 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/op2_dirac_nativ_h270/Ergebnis_H270_OP2_Dirac_nativ.md)

### OP2: J ist die einzige Involution aus G allein; Schur-Komplement statt Kompression (29.11.2026, Erkundung H274/k491)
Fortsetzung von H270. **Trägt teilweise** (nicht blind, alle sechs vorab festgeschriebenen Erwartungen exakt eingetreten; Python und Wolfram).
- **J = −G² − 5/4** ist eine Funktion des Erzeugers G = −½L(e₈) − R(e₈). Die Algebra ℝ[G] (gleich der Algebra aus L(e₈), R(e₈), Gestalt ℂ ⊕ ℂ) hat nur
  die Involutionen ±1 und ±J. Sie ist zugleich das Zentrum des Kommutanten von G (Dimension 100) und der ganze Kommutant von G zusammen mit den
  g₂-Drehungen der sieben Richtungen (Dimension 4).
- Mit den 16 Spiegeln der Feldgleichung (H272) allein bleiben **256 Involutionen** (ein Vorzeichen je Ebene span{e_i, e_{8+i}}); ihr ungerader Anteil
  an L₀ ist f(8 − f)/32, und 16 von ihnen teilen den kleinsten Wert 7/32 mit J. Die kleinste Kopplung zeichnet J also nicht aus. Die Setzung aus H270
  wird damit schwächer, aber nicht hergeleitet: gefordert ist nur noch „Involution aus der Dynamik G allein“.
- Das **Schur-Komplement** D_eff(λ) = A L₀ A + A L₀ C (λ − C L₀ C)⁻¹ C L₀ A erfüllt det(λ − D_eff)(λ² − k₈²) = (λ² − |k|²)⁸: nur ±|k|, je achtfach. Die
  ±k₈-Moden der Kompression sind keine Lösungen der vollen Gleichung; die Kompression ist der Grenzfall λ → ∞ und bleibt die Definition im Sinn von
  T1/T2 (selbstadjungiert).
- Der Versatz ist für jede dieser Wahlen ½ (Holonomie −1). β_sym − ½ kann nicht aus der Wahl von J oder D₋ kommen; (D3) bleibt beim Rest von OP1.
  OP2 offen. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/j_eindeutig_h274/Ergebnis_H274_J_Eindeutigkeit.md)

### θ₁₂-Störung: Vorzeichenbit als benannte Setzung Â = +1 (Entscheidung des Autors, 29.11.2026)
Nach H272 führt der Autor das letzte Vorzeichenbit als **Setzung SÂ**: Das nach wachsendem Überlapp geordnete Produkt der drei Kopien-Anteile hat einen
positiven Anteil entlang der Kernrichtung (Â = +1). Gesetzt und **nachträglich** an den Daten abgelesen, nicht hergeleitet; die H242-Orientierung gäbe
Â = −1. Platzhalter, bis die Feldgleichung das Vorzeichen liefert. OP4 bleibt offen. Ins Vorhersage-Register kommt SÂ ab der Fassung nach v5.7.0.
[Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/bit_spiegel_h272/Setzung_Haendigkeit_2026_11_29.md)

### θ₁₂-Störung: das Vorzeichenbit als Händigkeit des Kopienprodukts (29.11.2026, Test H272/k489)
**Trägt teilweise** (Vorab 419bb49, Nachtrag 7f72a64; Python und Wolfram stimmen exakt).
- Frage: Legt die Asymmetrie von G oder √m ≥ 0 das letzte Vorzeichen der θ₁₂-Störung fest? Antwort: nein.
- Das Spektrum der geladenen Leptonen ist exakt gerade im Vorzeichen s (charakteristisches Polynom). Keine Bedingung an die Massen kann s wählen.
- Messbare Form des Bits: |U_e1|² = 0,681 (s = +1, Daten) gegen 0,649 (s = −1); TM1-Wert 2/3. θ₁₃ allein unterscheidet nicht.
- In der Basis ohne die Vorzeichen von T ist die Störung ein reines Querfeld P = s·(2√2/3)·Δo·L auf einem Spin 1; das Elektron ist die Achse (1,1,1).
- Blind: Die Familie der Feldgleichungen D_θ hat genau 16 Vorzeichen-Symmetrien (8 Automorphismen, je mit L(e₈)); keine spiegelt eine einzelne Richtung.
- Exakt: (X₀X₁)X₂ = −τ·κ(ψ). Das geordnete Produkt der drei Kopien ist bis aufs Vorzeichen der mitgedrehte Kern. Das Bit ist das Vorzeichen Â von
  ⟨Kern, Produkt der drei Kopien-Anteile⟩; unter den Setzungen von H269 gilt σ = Â. Die Daten verlangen Â = +1, die H242-Orientierung hat Â = −1.
- Â = +1 ist nachträglich gefunden und ein einzelnes Bit, also keine Herleitung. Weggabel beim Autor (als Setzung führen oder ruhen). OP4 bleibt offen.
  [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/bit_spiegel_h272/Ergebnis_H272_Bit_Spiegel.md)

### θ₁₂-Störung: eine Drehung für Brannen-Phase und Kopien-Ströme (29.11.2026, Test H269/k486)
**Widerlegt nach Vorab** (Vorab 9177e36; Python und Wolfram stimmen).
- Prinzip: Das Flavor-i ist der Erzeuger der Kopien-Drehung (i = 2G, G u = −½ ∂_φ u). Damit gibt es keine freie L/R-Wahl mehr.
- Exakt: Der Kopien-Kommutator stellt die Flavor-Algebra [j_ab, j_bc] = i·j_ac nur bei δ = π/6 + nπ/3 dar (Rest² = 24(1 ∓ sin 3δ)). Die Baumphase π/6
  (H173) ist genau die Darstellungsphase, ein zweiter Weg zu π/6 (analytisch erwartet, nicht blind).
- Das Vorzeichen hängt an der Händigkeit des Kopien-Tripels: Mit n₂ = n₀n₁ (wie H242) folgt σ = −1, der verworfene Zweig (θ₁₃ −22σ); die Daten verlangen das
  gespiegelte Tripel. Das Bit ist auf diese Händigkeit verschoben. Empfehlung: ruhen. OP4 bleibt offen.

### θ₁₂-Störung: Vorzeichenbit noch einmal gesucht (29.11.2026, Test H268/k485)
**Widerlegt nach Vorab** (Vorab 17d94ee; Python und Wolfram stimmen).
- Alle 24 Kombinationen aus Störungsvorzeichen s, N̂-Vorzeichen s_b, Zuordnung π (Kopie = Generation) und komplexer Konjugation K blind gerechnet: 6 passen,
  alle mit s = +1; von den 12 mit s = −1 passt keine (θ₁₃ −22σ…−26σ).
- Exakt: Konjugation bildet (δ_e, s) auf (−δ_e, −s) ab, bei gleichen Winkeln und δ_CP → −δ_CP. Die Daten verlangen s · sign(δ_e) = +1.
- Das Bit ist damit physikalisch: die relative Orientierung der Brannen-Phase der geladenen Leptonen gegen die Kopien-Ströme, nicht das Vorzeichen von δ_CP.
  „Widerlegt“, weil auch die schon ausgeschlossene Zuordnung Z11 passt (leicht andere Winkel). Empfehlung: ruhen; Frage an die Feldgleichung. OP4 bleibt offen.

### θ₁₂-Störung: Hand des Flavor-i aus der Feldgleichung (29.11.2026, Test H267/k484)
**Trägt teilweise** (Vorab a6fabbb; Python und Wolfram stimmen).
- Exakt: Der Kopienwechsel-Erzeuger G = −½L(e₈) − R(e₈) ist auf dem Kern −(3/2)L(e₈), auf den Richtungen +(1/2)L(e₈): Kern und Richtungen laufen −3 : 1,
  als Linksmultiplikation.
- Gleiche Hand für das Flavor-i gibt −3 : 1, die Händigkeitsregel +3 : 1. Der Ladungssektor C trifft beide: Brannen-Phase der Eigenwerte (−3 : 1) oder
  Kantenphase im Flavor-Ort (+3 : 1). Die Eigenwert-Menge ist für ±δ gleich; das Vorzeichen steckt nur in der Benennung Eigenvektor ↔ k.
- Das Vorzeichenbit ist damit auf die Frage verdichtet, welche Phase von C die Richtungsphase der Kopien ist (für Fable). OP4 bleibt offen.

### θ₁₂-Störung: Händigkeitsregel (29.11.2026, Test H266/k483, mit Bilanz H263–H265)
**Trägt teilweise** (Vorab 4dfe13f; Python und Wolfram stimmen).
- Exakt: L(e₈) = R(e₈) auf dem Kern, L(e₈) = −R(e₈) auf den Kopien-Richtungen (L dreht um −90° im Kopien-Kreis). Die Hand ist nur auf den Richtungen sichtbar.
- Unter der Matrix-Konvention „Zeile = linker Faktor“ gibt **gleiche Hand** für Masse und Strom das Daten-Vorzeichen (−31,13°); die Händigkeitsregel
  (entgegengesetzte Hand) gibt den verworfenen Zweig (+148,87°, θ₁₃ −22σ).
- Die Kopien-Algebra legt die Matrix-Konvention nicht fest. Das Bit ist damit die eine Frage, ob Flavor-Matrizen auf die Oktonion-Richtungen von links oder
  rechts wirken. Hinweis für Fable (ungeprüft): In D_θ wirken die Richtungen über L(u_θ(eᵢ)) (H247). OP4 bleibt offen.

### θ₁₂-Störung: „Kopie = Generation“ und Vorzeichenbit (29.11.2026, Test H265/k482)
**Trägt teilweise** (Vorab 99989ea; Python und Wolfram stimmen).
- Von den 6 Bijektionen Ort → Kopie liegen zwei im Fenster (id = Z01, (0 1) = Z11): die mit der Knotenkopie (H255) verträglichen. N̂ (H173) lässt id und (0 2)
  zu. Beide Bedingungen zusammen legen „Kopie = Generation“ eindeutig fest (π = id, Z01).
- Exakt: Die Wahl, die N̂ offenlässt, ist dasselbe wie das Vorzeichen s_b von N̂ mit δ_CP → −δ_CP (σ-Spiegel).
- Die Kernphase des Ladungssektors ist −3δ_e, wie die des Feldes unter L(e₈); i ↔ ±e₈ und L/R sind eine Wahl. Für das Vorzeichenbit ist ein **neues
  Prinzip** nötig (Kandidat für Fable: Händigkeitsregel für Kopien-Ströme). OP4 bleibt offen.

### θ₁₂-Störung: Wörterbuch aus der Produktregel der G₂-Kopien (29.11.2026, Erkundung H264/k481)
**Erkundung, nicht blind** (Vorab 879fff5; Python und Wolfram stimmen).
- Exakt: [u_a(p), u_b(q)] = 2·u_c(p × q) − 2(p·q) sin(θ_b − θ_a)·e₈, c die dritte Kopie. Der antisymmetrische Teil zweier Kopien (die Kantengröße) liegt in
  der dritten Kopie, der symmetrische im Kern span{1, e₈}.
- Mit „Kopie k = Generation k“ (gesetzt) folgt daraus das Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ aus H263, auch unter der Halbwinkel-Zuordnung (H247),
  und die gleichförmigen relativen Vorzeichen (j_ab ↔ [u_a, u_b]), also Z01. Die Zuordnung ist damit algebraisch erklärt.
- Das Vorzeichenbit ist die Multiplikationsrichtung (L ↔ R). Es festzulegen braucht eine Abbildung Flavor-i ↔ ±e₈, die es im Modell nicht gibt (für Fable).
  OP4 bleibt offen.

### θ₁₂-Störung: Kopie↔Kante-Wörterbuch wählt die Zuordnung (29.11.2026, Test H263/k480)
**Trägt teilweise** (Vorab 721773c; Python und Wolfram stimmen). Weg 2 nach der Bilanz H254–H262.
- Das Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ fasst zwei Setzungen zusammen: N̂ setzt Kopie 1 auf Kante (0,2) (H173), die Knotenkopie Kopie 2 auf
  Kante (0,1) (H255). Vervollständigt: Kopie 0 ↔ Kante (1,2).
- Nur mit gleichförmigen Vorzeichen ist es umlauffrei, und dann ist es genau Z01 (−30° − x/2). Z11 ist ausgeschlossen. Volles Modell mit Anteils-Stärke:
  θ₁₃ −1,22σ, θ₁₂ +0,07σ, θ₂₃ +1,44σ, δ_CP 101,5°.
- Das Vorzeichenbit ist das globale Vorzeichen des Wörterbuchs (Orientierung Kopie → Strom). Die N̂-Vorzeichen (+, −, +) scheitern, weil N̂-Einträge keine
  Stromrichtungen sind (deshalb „trägt teilweise“).
- Für die Feldgleichung (Fable) offen: warum Kopie k zur Kante gegenüber Ort k gehört (G₂-Kopien, H237) und die Orientierung L(e₈)/R(e₈). OP4 bleibt offen.

### θ₁₂-Störung: Vorzeichen und Zuordnung, Bilanz (29.11.2026, Erkundung H262/k479)
**Erkundung, nicht blind** (Vorab ef467b6; Python und Wolfram stimmen).
- Die Kernphase des Ladungssektors hängt exakt (alle Ordnungen) nur über sin 3a von der Richtung der Störung ab; sin 3a ist spiegelsymmetrisch um −30°.
  Z01 und Z11 sind genau Spiegelbilder um −30° mit gleicher Stärke (H261), also kernphasengleich. Die Anteils-Lesart ändert daran nichts.
- Das Vorzeichen trennt die Kernphase (sin 3a wechselt das Vorzeichen), aber welches gilt, hängt an der gesetzten Orientierung L(e₈)/R(e₈).
- Bilanz H254–H262: Lage und Stärke sind ohne Datenanpassung; offen sind nur ein Vorzeichenbit und die Zweierwahl Z01/Z11 (beide im Fenster,
  θ₁₂ +0,07…+0,32σ). Die Zuordnung entsteht aus der Trennung von Kopien- und Orts-S₃; eine feste Kopie↔Kante-Verbindung aus der Feldgleichung würde sie
  auflösen. OP4 bleibt offen.

### θ₁₂-Störung: Stärke aus dem Anteil der Kopien (29.11.2026, Test H261/k478)
**Trägt** (Vorab 6659300; Python und Wolfram stimmen). Erster offener Punkt aus H260.
- Die drei Kopien bilden einen straffen Rahmen: u = (2/3)·Σ o_k w_k. Massen sehen den Überlapp o_k, Ströme den Anteil c_k = (2/3)·o_k (gesetzt). Damit ist
  die Stärke (2/3)·H258-Normierung, in Versatz- und Kraftlesart derselbe Faktor (Kraft 3/2, Steifigkeit 9/4).
- Exakt: Versatz κ = 4√(2/3) sin(x/2), Kraft κ = (1/3)√(2/3) sin 6x, Knotenkopie κ = 2√(2/3) sin x; alle gleich 2√(2/3)·x in führender Ordnung.
- Ohne Regel (iv) liegen alle drei blinden Varianten im Kriterium: θ₁₃ −0,98σ bis −1,50σ (jetzt Vorhersage), θ₁₂ +0,02σ bis +0,32σ, θ₂₃ +1,43σ.
- Die Anteils-Lesart ersetzt Regel (iv) als Setzung (für N̂ selbst scheitert sie, H255). Offen: Vorzeichen, Zuordnung Z01/Z11. OP4 bleibt offen.

### θ₁₂-Störung: Zuordnung aus der Chiralität? Kraftkopplung (29.11.2026, Tests H259/k476 und H260/k477)
**H259 widerlegt, H260 trägt teilweise** (Vorab 0386134; Python und Wolfram stimmen). Die zwei offenen Prinzipien aus H258.
- H259: Die Kernphase der Feldgleichung (Dreierprodukt im Ladungssektor) ist in erster und zweiter Ordnung blind für die Richtung der Störung in G_anti;
  die Richtung tritt exakt erst in dritter Ordnung über sin 3a auf. Sie wählt nicht zwischen den Fenster-Zuordnungen. Nachträglich: Der sin 3a-Term sieht das
  Vorzeichenbit; das Datenvorzeichen läuft gegen die L(e₈)-Kernphase (wie H255).
- H260: Koppelt die Störung an die Kraft des symmetrischen Kopien-Potentials (V = cos 6δ), fällt der Baum-Anteil von selbst weg; Lage −30° ∓ x im Fenster,
  θ₁₂ +0,02σ bzw. +0,40σ (Regel iv). Die Kraft ist Versatz mal Steifigkeit 36; mit λ = 1/V″ wird daraus die Versatzkopplung mit Faktor 2/3.
- Knotenkopie (−30°), Versatz (−30° ∓ x/2) und Kraft (−30° ∓ x) sind dieselbe Kopplung an Baum, Mittelpunkt und Vakuum. Offen: Stärke, Vorzeichen,
  Zuordnung. OP4 bleibt offen.

### θ₁₂-Störung: Kopien-Amplituden als eigener Freiheitsgrad (29.11.2026, Test H258/k475)
**Urteil: trägt teilweise** (Vorab c5742dc; Python und Wolfram stimmen). Marcs Wahl nach H257.
- Die Kopien-Amplituden koppeln über eine S₃-äquivariante lineare Abbildung an die Kantenströme. Damit ist die Wurzel aus H257 weg: beide Anteile der Störung
  sind linear in x.
- Schur: Für jede der 12 zulässigen Zuordnungen der Dreier-Symmetrien (Kopien ↔ Orte) ist die Kopplung bis auf eine Konstante eindeutig. Die Lage hängt aber an
  der Zuordnung: Geraden auf allen Vielfachen von 30°. Zwei Zuordnungen treffen das Fenster, exakt bei −30° − x/2 (= W2Δ aus H254) und −30° + x/2.
- Ganzes o statt Versatz gibt genau K₂ im Wortlaut (+57,7°, Stärke √6). Die Kopien-Kopplung ist also der K₂-Term; H254–H256 waren Schnitte durch diese Familie.
- Die mit der Baum-Symmetrie verträglichen Zuordnungen liegen auf 0° oder ±90°, also außerhalb. Die Stärke braucht wieder den Rahmenfaktor 2/3.
- Für Fable festgehalten: Kopplung an den Strom der Kopien statt an ihre Lage (schlösse den Baum-Anteil aus) und eine Herleitung der Zuordnung aus der
  Chiralität der Feldgleichung. OP4 bleibt offen.

### θ₁₂-Störung: warum Vorzeichen, Stärke und 2/3 nicht schließen (29.11.2026, Test H257/k474)
**Urteil: trägt teilweise** (Vorab cdda22b; Python und Wolfram stimmen). Diagnose nach drei Runden H254–H256 mit „trägt teilweise“.
- Spektrum-Blindheit (exakt): G_anti liegt im Tangentialraum der unitären Bahn des geladenen Sektors. Bei festen Massen ist jede Störung dort eine reine
  Drehung; Wirkungen aus Invarianten eines Sektors ändern sich nicht (relativ 10⁻¹⁵). Das erklärt H256.
- Restsymmetrie am Baum: σ = (Orte 0 ↔ 2) mit komplexer Konjugation. Sie hält den geladenen Sektor für jedes x fest und tauscht das Vorzeichen s_b von N̂,
  also nicht x → −x. Auf G_anti spiegelt sie an der e₂-Achse (−30° → −150°).
- Grund: Am Baum ist b² = −o₀o₂ = cos(π/6 − x)·sin x, also b ∝ √x. Analytische Kopplungen der Massenmatrizen geben e₂ ∝ s_b√x und e₁ ∝ x, Lagen ±76° bis
  ±93°, nie −30°. Linear in x steht die Knotenkopie (o₂ = −sin x) nur auf der Ebene der Kopien-Amplituden. N̂ verliert, welche Kopie die Null trägt und mit
  welchem Vorzeichen; genau das mussten H254–H256 als Wörterbuch und Bit setzen.
- Eine am Datenpunkt stationäre Wirkung aus gemeinsamen Invarianten braucht 4 abgestimmte Verhältnisse (Rang 4). Weggabel beim Autor: Strang ruhen lassen
  (empfohlen) oder die Kopien-Amplituden als eigenen Freiheitsgrad einführen. OP4 bleibt offen, φ Messzahl.

### θ₁₂-Störung: Vorzeichen aus der Stabilität (29.11.2026, Test H256/k473)
**Urteil: trägt teilweise** (Vorab 3a760c4; Python und Wolfram stimmen). Vom Autor gewählter Ast nach der Bilanz in H255.
- Prinzip: Die Störung koppelt über c·‖C + P‖² mit c > 0 an den geladenen Sektor und läuft daher gegen dessen Umlauf. Der Umlauf hat das Vorzeichen von
  sin δ_e, und das ist seit H222/H245 hergeleitet.
- Am ungestörten Vakuum wählt das Prinzip genau das Daten-Vorzeichen (a = −30°), auch auf der Massenebene. Auf dem verworfenen Zweig wählte es das andere.
  Für den Einzelkantenstrom der Knotenkopie ist die Orientierungsfrage aus H255 damit gegenstandslos.
- Grenze: Nach dem Nachfitten der Massen ist ‖C + P‖² = Σ(Wurzeln)² für beide Vorzeichen gleich. Die Energie wählt dann nichts mehr; „Gegenumlauf“
  bleibt eine Regel mit klarer Lesart, kein Minimum.
- Bilanz-Nachtrag: Ein echtes Minimum bräuchte eine Energie, die nicht nur vom Spektrum abhängt, also eine neue Wirkung. Empfehlung: Strang ruhen lassen.
  OP4 bleibt offen.

### θ₁₂-Störung: Faktor 2/3 und Vorzeichenbit (29.11.2026, Test H255/k472, mit Bilanz der Setzungen)
**Urteil: trägt teilweise** (Vorab 6883c6c; Python und Wolfram stimmen, Wolfram exakt in x).
- Der Faktor 2/3 aus H254 folgt nicht aus der dualen Rahmenbasis der drei Kopien: Liest man N̂ ebenso, liegt das Massenverhältnis Δm²₂₁/Δm²₃₁ 55σ daneben.
- Was trägt, ist die **Knotenkopie-Regel**: Nur die Kopie, deren Überlapp am TM1-Baum null ist, legt ihre Änderung −sin x auf ihre Kante. Das gibt genau
  a = −30° und die Stärke 2√(2/3)·sin x, 2,4 % über κ*; im vollen Modell θ₁₃ −1,10σ, θ₁₂ +0,14σ, θ₂₃ +1,44σ, δ_CP 101°. Das ist eine neue Setzung und
  in der Sache die alte Regel (iii) (Verhältnis exakt cos x), ersetzt aber Halbschritt-Lage und θ₁₃-Regel durch eine Setzung.
- Das Vorzeichenbit ist **nicht** die L(e₈)-Wahl aus H251: Die dort benutzte zyklische Orientierung bringt keinen Kandidaten ins Fenster, nur die
  Gegenrichtung.
- **Bilanz:** Die genaue Lage (−27,7° bis −32,3°) legt heute keine Messung fest (θ₁₂ trennt sie um < 0,4σ), und das Bit entsteht erst im Wörterbuch
  Kopie ↔ Kante. Weggabel beim Autor: Knotenkopie übernehmen und den Strang ruhen lassen, oder weiter ein Orientierungsprinzip suchen. OP4 bleibt offen.

### θ₁₂-Störung: K₂-Term am Spinorfeld der drei Kopien (29.11.2026, Test H254/k471)
**Urteil: trägt teilweise; K₂ im Wortlaut widerlegt** (Vorab b74d63b; Python und Wolfram stimmen, Wolfram exakt). Der Kommutatorterm K₂ der
Feldgleichung (k290) wurde direkt am Spinorfeld der Kopien gebildet statt an den 3×3-Matrizen (H253).
- G_anti ist genau der Raum der Kantenströme ohne Umlauf in der Ortsbasis. Die Lage a = −30° heißt: ein Strom auf der einzelnen Kante (0,1),
  P₀₁ = −i·√2·tan x, bis auf den Faktor i der Wert √2·o₂ der Kopie 2.
- Jede Kopien-Amplitude cos/sin(δ + 2πk/3) liegt auf den Kanten exakt in G_anti (f_anti = 1).
- K₂ im Wortlaut zeigt nach a = −150° + δ_ν = −122,3° (bzw. +57,7°) mit Stärke √6: widerlegt. K₂ zwischen den Sektoren hängt nur an π/12, trägt also
  keine Skala in φ.
- Die Stromvariante (a = −30° − x = −32,27°) und die Antwort des K₂-Terms auf den Versatz (a = −30° − x/2 = −31,13°, Stärke 2√6·sin(x/2)) liegen im
  Datenfenster, aber nur mit einem gesetzten Vorzeichenbit (Vorzeichen von c₂). Die Stärke der Versatz-Antwort stimmt erst mit einem nachträglichen
  Faktor 2/3 (1,7 %). Im vollen Modell: θ₁₂ +0,02σ bzw. +0,12σ, θ₂₃ +1,45σ, δ_CP ≈ 101–102°.
- Offen: Vorzeichenbit (vielleicht dieselbe Wahl wie L(e₈) in H251) und der Faktor 2/3 (Kehrwert des Rahmenfaktors dreier Kopien). OP4 bleibt offen.

### Wirkung für die θ₁₂-Störung: Kommutator-Kopplung der Sektorfelder trägt nicht (29.11.2026, Test H253/k470)
**Urteil: widerlegt** (Vorab d33b77b; Python und Wolfram stimmen überein). Die parameterfreie Kopplung ‖[M_e, M_ν]‖², das Matrix-Gegenstück zum
Kommutatorterm K₂ der Feldgleichung (k290), sollte G_anti, die Lage a und die Stärke zugleich festlegen.
- Ihr Gradient liegt nur zu 81 % in G_anti und zeigt nach a = +106°, weit weg vom Datenfenster [−40°, −18°].
- Entlang dieser Richtung hat die Kopplungsenergie kein Minimum. Die Massenebene (‖[M_e², M_ν²]‖²) trägt ebenso wenig.
- Exakt geklärt (nicht blind): Die Nabe von G_anti ist das Elektron. G_anti heißt „ℤ₃-geladen und T-ungerade“: e koppelt gleich stark an μ und τ,
  und die T-Konjugation tauscht μ ↔ τ. Eine Eichkopplung scheidet aus, weil sie stets eine μτ-Kopplung hat.
- Die Zwei-Feld-Form (eigene neutrale Störung) ist eingeordnet, nicht gerechnet: Sie bringt mindestens zwei neue Setzungen für drei ersetzte, nur mit
  einem Prinzip für die neutrale Richtung ein Gewinn.
- Keine Setzung aus H246–H252 wird ersetzt. Ein nächster Kandidat müsste an einen Strom koppeln (T-ungerade) und eine Skala in φ tragen. OP4 bleibt offen.

### Stärke-Regel der θ₁₂-Störung: nicht aus H207, ersetzt durch „θ₁₃ fest“ (29.11.2026, Test H252/k469)
**Urteil: trägt teilweise (grob)** (Vorab 3d3377d; eine Annahme der Vorab-Notiz war falsch und ist offen korrigiert). Python und Wolfram stimmen überein.
- Die nachträgliche Regel κ = tan x / cos a folgt nicht aus H207: Die Richtung e₂ trägt linear 17 % des K₂-Beitrags zu θ₁₃, quadratisch mehr.
- Sie nähert die Regel „θ₁₃ bleibt beim H207-Wert“ auf 2,5 % an. Diese Regel (gesetzt, nicht nachträglich) ersetzt sie.
- Damit bei a = −30°: θ₁₃ −1,50σ (H207), θ₁₂ +0,21σ, θ₂₃ +1,45σ, δ_CP ≈ 101°; bei a = −27,7°: θ₁₂ +0,40σ, δ_CP ≈ 100°.

### Bilanz der Setzungen im Lepton-, Mischungs- und Feldgleichungsbild (29.11.2026, nach H251)
Gemessen sind drei Zahlen: φ, μ_e, μ_ν. Hergeleitet sind Zweigvorzeichen (H245), Spinor und ℤ₆ (H247), TM1, v₀, K₂ und die θ₁₃-Stärke (H173, H205–H207,
H249). Das θ₁₂-Vorzeichen ist seit H251 kein Datenbit mehr, hängt aber an einer neuen Setzung (Kernphasen-Bedingung). Getauscht wurden: Autor-Vorzeichen →
Folge (−1), H176-Fit → K₂ + φ (−1), w = √2 → Normierung, Zusatzterm S+d → G_anti-Familie. Sieben neue Setzungen (H246–H251) fehlen im Secure-Boot-Kern v1
(PR #443) und brauchen Kern v2. Größter Hebel: eine Wirkung für die Kopplung Störung ↔ Spinorfeld (bis zu 5 Setzungen); nächster klar umrissener Schritt:
die nachträgliche Stärke-Regel κ = tan x / cos a herleiten. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/bilanz_setzungen_2026_11_29/`.

### θ₁₂-Vorzeichen aus der Chiralität der Feldgleichung (29.11.2026, Test H251/k468)
**Urteil: trägt teilweise** (wie vorab erwartet; Vorab 189b11b, Schlusskette teils nicht blind). Python und Wolfram stimmen exakt überein.
- **Exakt:** Unter der Linksmultiplikation L(e₈), mit der die Feldgleichung D = ∂₀ + Σ L(eᵢ)∂ᵢ gebaut ist, trägt der Kern des Feldes die Phase −3δ,
  der Richtungsteil +δ. Unter R(e₈) wäre es +3δ : +δ.
- **Folge:** Verlangt man, dass das Fourier-Dual der beiden ℤ₃ dieselbe eichinvariante Kernphase trägt (gesetzt), ist die Orientierung festgelegt:
  a = −δ + c, das Vorzeichen der Daten. Mit R(e₈) käme das falsche Vorzeichen (θ₁₂ +4,7σ).
- **Robust und verträglich:** 600 von 600 zufälligen Startwerten geben dasselbe; der chirale Term E_i = L_iL_{8+i} wirkt wie −L(e₈) und wählt dasselbe.
- **Offen:** Anker −27,7° oder −30° (Daten trennen nicht) und Majorana-Lesart (m_ββ 3,44 oder 3,94 meV). Warum D links- statt rechtshändig ist, bleibt
  gesetzt; die Händigkeit ist jetzt aber an eine Messgröße gekoppelt.

### θ₁₂-Vorzeichen aus einer Orientierungsabbildung: nicht festgelegt (28.11.2026, Test H250/k467)
**Urteil: widerlegt** (Vorab cc9c6e0, erwartet war „trägt teilweise“). Keine kanonische Abbildung zwischen dem Halbwinkel des Feldes und der θ₁₂-Ebene
G_anti legt das Vorzeichen der θ₁₂-Richtung fest. Python und Wolfram stimmen überein.
- **Exakt:** G_anti koppelt nur Kopie 0 (Nabe) an die Kopien 1 und 2; der Winkel a ist eine Kopplungsphase. Die zwei ℤ₃ (Uhr T, Kopien-Verschiebung)
  sind Fourier-dual. Das Fourier-Dual des Feldes hängt von den Phasen der Ladungsbasis ab; eichinvariant ist nur der Kern 3δ.
- **Neuer Kandidat (Vorzeichen gesetzt):** a = −δ_ν = −27,7° (Feld relativ zur Nabe). Mit der Stärke-Regel „K₂-Anteil = tan x“: θ₁₃ −1,2σ,
  θ₁₂ +0,4σ, θ₂₃ +1,4σ, δ_CP ≈ 100° (blind gerechnet, Regel gesetzt).
- **Majorana:** Die Spinor-Lesart (Phase π/2 für ν₁) ist unter S(2π) nicht invariant und fällt weg. Offen bleiben m_ββ = 3,44 meV (Vorzeichen) und
  3,94 meV (+,+,+).
- Das offene Bit ist die Orientierung der Fourier-Dualität. Es könnte aus einer Feldgleichung folgen, die die beiden ℤ₃ ungleich behandelt.

### Mischung im Spinorbild: exakte Übersetzung, aber keine neue Festlegung (28.11.2026, Test H249/k466)
**Urteil: trägt teilweise** (wie vorab erwartet). Vorab-Notiz dcdfeab; Python und Wolfram stimmen überein. OP4 bleibt offen, φ bleibt Messzahl.
- **Exakt (nicht blind):** Mit den Kopien-Überlappen o_k = cos(δ_ν + 2πk/3) aus H247 gilt c = √2·o₁ und b² = −o₀o₂.
  - Die feste TM1-Spalte v₀ ist genau der Zustand der negativen Neutrino-Wurzel (ν₁).
  - TM1 heißt: Die Feldrichtung steht senkrecht auf einer Kopie. Der Versatz ist der Überlapp mit dieser Kopie (o₂ = −sin x), daher θ₁₃ ∝ √x.
- **Blind, trägt:** Die ℤ₃-Symmetrie dreht die θ₁₂-Ebene G_anti aus H246 um genau −120°. Der Datenwinkel −29,5° liegt 0,5° neben dem Halbschritt −30°.
  Das Vorzeichen wurde gesetzt; bei heutiger Genauigkeit fällt ein Halbschritt zu etwa 40 % zufällig in das 1σ-Fenster.
- **Mit null Parametern** (Stärke tan x entlang der gedrehten Richtung) verfehlt der Halbschritt θ₁₃ (−3,3σ).
- **Majorana:** Das Spinorbild legt die relative Parität nicht fest. Im Modell ist m_ββ = 3,9 meV (η = +) bzw. 3,4 meV (Vorzeichen der Wurzeln);
  α₃₁ liegt nahe 180°.
- **Stärke als halber Winkel:** Für θ₁₃ passt nur tan(x) (−1,5σ); tan(2x) liegt bei +15σ, tan(3x) bei +34σ.
- **Nachträglich, kein Test:** Mit a = −30° und gleich bleibendem K₂-Anteil liegen θ₁₃ (−1,1σ), θ₁₂ (+0,1σ), θ₂₃ (+1,4σ) und δ_CP = +101° alle innerhalb
  1,5σ. Zwei Wahlen sind nach Sicht der Daten getroffen; als Test bräuchte es eine Vorab-Notiz.

Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/mischung_spinor_h249/`.

### Feldgleichung und ℤ₆: Das Feld dreht auf dem Kreis der Kopien als Spinor mit (28.11.2026, Test H247/k464)
**Urteil: trägt teilweise.** Vorab-Notiz 9e58ab2; Python und Wolfram (exakt) stimmen überein. φ bleibt Messzahl, OP1–OP5 bleiben offen.
- **Blind, trägt:** Die Feldgleichungen erster Ordnung D_θ des ganzen Kreises (H237) sind eine einzige Gleichung in einem mitgedrehten Feld:
  D_θ = S(θ)·D₀·S(θ)ᵀ mit S(θ) = exp(θG) und **G = −½·L(e₈) − R(e₈)**, eindeutig bis aufs Vorzeichen.
- **Spinor:** S(2π) = −1. Der Kern span{1, e₈} läuft mit Ladung 3/2, die sieben Richtungsebenen mit Ladung ½ (Verhältnis 3 : 1).
- **ℤ₆ aus der Feldgleichung:** Der Schritt zur nächsten Kopie, S(2π/3), hat Ordnung 6. Sein Quadrat ist der Kopien-Automorphismus (H138), seine dritte
  Potenz das Spinor-Vorzeichen −1. Das ist das ℤ₆ = ℤ₃ × ℤ₂ aus H244/H245.
- **Blind, trägt nicht:** Die gemischte Relation zweier Winkel ist auf Operatorebene keine einzelne komplexe Zahl. Die Einheiten Eᵢ = −L(eᵢ)L(e₈₊ᵢ)
  hängen von der Richtung ab und stimmen nur auf dem Kern überein.
- **Nachträglich (Startfeld 1 + u₀(p) statt Kern allein):** Mit δ = θ/2 trägt der Richtungsteil genau cos(δ + 2πk/3) (Brannen-Form, halber Winkel)
  und der Kern cos 3δ, die Größe hinter dem Zweigvorzeichen (H222). Die starr mitgedrehte Familie a_k = cos 3δ + cos(δ + 2πk/3) hat **K = ⅔ genau bei
  δ = π/12** (Baum des Im-Sektors, kleinste Wurzel 0), ohne gesetzte √2: Die √2 ist cos 45°, der Kern steht zu gleichen Teilen in 1 und e₈.
- **Was die Daten verlangen:** Abseits des Baums hält nur „Kern bei 45° fest, Richtungen um φ gedreht“ K = ⅔; starr mitgedreht wäre K = 0,603.
  φ ist in dieser Sprache die Verdrehung des Richtungsteils gegen den Kern. Das ist angepasst, nicht hergeleitet.
- **φ:** 168 parameterfreie Winkel der Konstruktion, kein Treffer (Erwartung 0,13); 26 liegen genau auf den Baumlagen π/12 und π/6.
- **Übersetzungen (exakt):** Leck-Energie 42 sin²3θ = 168a²b² für den Kern a + b·e₈. Die Gültigkeitsbereiche aus H245 sind Kernwinkel 0° bis 45°
  (Im-Sektor) und 0° bis 90° (Re-Sektor). Mit θ = 2δ ist der gemeinsame Versatz eine exakt flache Richtung der Leck-Energie beider Sektoren.
- **Grenzen:** keine Dynamik gerechnet, Mischung nicht behandelt, Zufallskontrolle eingeschränkt, Kopien = Generationen ungezeigt.

Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/spin_lift_kreis_h247/`.

### θ₁₂ (OP4) mit der ℤ₃-Regel: nicht festgelegt, aber mit maximaler CP erreichbar; Korrektur zu H208 (28.11.2026, Test H246/k463)

Erlaubt sind nur rein ℤ₃-geladene Korrekturen im geladenen Sektor; dieser Raum ist 6-dimensional. **Trägt teilweise.**
- Bei erhaltenen Massen und |sin δ| > 0,99 reicht sin²θ₁₂ bis 0,264 hinunter, also unter die Daten. Die Regel legt θ₁₂ nicht fest.
- **Korrektur zu H208:** Der dort genannte Boden 0,3155 und die Weggabel „zentrales θ₁₂ nur mit |sin δ| ≈ 0,65“ galten nur für Einzelrichtungen und Paare.
  Mit mehr Richtungen fallen beide.
- **Nachträglich:** In der Ebene aus K₂ und e₂ = 0,577 K+ − 0,816 K₁ (rein geladen, antisymmetrisch wie K₂) trifft eine Ein-Parameter-Familie
  sin²θ₁₂ = 0,3036 mit |sin δ| = 0,98, θ₂₃ = 0,494 und erhaltenen Massen (Wolfram nachgerechnet). Der Winkel a = −29,5° ist nicht hergeleitet.
- Von H208 bleibt die Minimalvorhersage mit K₂ allein, 0,3195. OP4 bleibt offen.

Notiz: `notes/research/hilbert_shift_felder_2026_11_24/theta12_z3_h246/`.

### Companion-Runde r76: Wände und drei Kopien in den Sedenionen, ℤ₃-Regel, Zweigvorzeichen als Folge (28.11.2026, k452, H237–H245, k459)
r76 hält die Erkundungen k452 und k459 und die Tests H237–H245 (PRs #425–#432) im Companion fest; es kommt keine neue Rechnung hinzu. **Kurz:**
- **Turm als Wände (k452):** Jede höhere Stufe ist eine weitere Wand um alles Bisherige; Division verlangt die Verdrehung an jeder Wand. Der Turm hält bei 𝕆, sobald jede Stufe eine Feldgleichung erster Ordnung mit Quadrat = Wellengleichung haben soll (Clifford-Bedingung exakt bis 𝕆, bei 𝕊 verletzt; volle Rahmen nur für N = 1, 2, 4, 8, Adams). Gesetzt: Verdrehung an jeder Wand, Feldwert in der Stufe, Dirac-Prinzip.
- **Drei Kopien (H237, H238):** Die drei G₂-Kopien sind auf ganz 𝕊 wellenfähig (volle 8er-Clifford-Menge mit e₈). Die Feldgleichung wählt sie nicht aus (Kreis U_θ); die Leck-Energie L = 42·sin²3θ hat genau dort die drei nicht entarteten Minima. Gemessene Phasen liegen nicht in Minima.
- **RAID-Lesarten (H239, H240):** Die Kapazität 12/16 passt, die Paritätsstruktur „zweimal RAIDZ2“ nicht; ein Nullteiler teilt 𝕊 in einen ungeschützten Block ℍ_x ⊕ ℍ_x·e₈ und vier Spiegelpaare (trägt teilweise; H239 präzisiert).
- **ℤ₃-Regel (H241, H242):** Produkt der Kopien k₁ + k₂ + k₃ ≡ 0 (mod 3) (symbolisch bewiesen); die alte Kernel-Definition K₃ = K₁K₂ schließt in 𝕊 genau bei Σα ≡ 0 (mod π). Dass das Generationen sind, ist nicht gezeigt.
- **Mischung und φ (k459, H243, H244):** φ ist keine kleine ℤ₃-Brechung. Die θ₁₃-Richtungen sind rein ℤ₃-geladen; der TM1-Baum ist nicht ℤ₃-geschlossen, und die Belegung (2/3, 1/6, 1/6) folgt nicht aus H242 (nur eine Lesart von π/6).
- **Zweigvorzeichen (H245):** folgt aus √m ≥ 0 (Im-Sektor) und N̂ reell (Re-Sektor, H173); φ > 0 folgt mit. **Entscheidung des Autors (28.11., 22:37): als Folge führen.**
- **Register r75:** Die Zeile „Vorzeichen des Zweigterms“ gilt ab r76 als Folge statt Setzung (Grund: Modellfortschritt, kein Nachjustieren). Kein Wert, Kriterium oder Datum ändert sich; v5.6.0 bleibt der Bezug für H227. Ehrliche Grenze: N̂ reell ist selbst eine Setzung (H173).

Hergeleitet, gesetzt und nachträglich sind im Rundentext getrennt (Abschnitt „derived, set, after the fact“). OP1–OP5 bleiben offen. Ergebnis: `notes/research/v4_10_0_r76_waende_kopien_zweig/`, Text in `sources/research/parts/v4100-post-release-layers.tex`.

### Zweigvorzeichen aus Gültigkeitsbedingungen statt gesetzt (28.11.2026, Test H245/k462)

Nach H244 brauchen die θ₁₃-Richtungen ℤ₆ = ℤ₃ × ℤ₂ mit ℤ₂ = Gegenphase. Auf dem Spektralparameter ist dieses ℤ₂ die Spiegelung δ → π/3 − δ.
Sie dreht cos 3δ um, also genau das Zweigvorzeichen, das bisher gesetzt war (H222, q < 0). **Trägt** (A–D nicht blind, Zufallskontrolle blind).
- Zwei Gültigkeitsbedingungen brechen das ℤ₂ und wählen in beiden Lepton-Sektoren den Datenzweig:
  - **Im-Sektor:** Alle Wurzeln der geladenen Leptonen sind ≥ 0, das gilt genau für δ ≤ π/12. Das ist die Lesart √m ≥ 0 der gemessenen Koide-Beziehung;
    der andere Zweig gäbe Koide 0,42.
  - **Re-Sektor:** N̂ ist reell (H173), das gilt genau für δ_ν ≤ π/6.
- Zusätzlich folgt φ > 0, also gleich gerichtete Versätze; das ließ H222 offen.
- Von 128 Bedingungsregeln leistet das nur diese eine.
- Beide Bäume (π/12, π/6) liegen am Rand ihres Bereichs, und φ führt hinein.
- J (Sektortausch) ist nicht dieses ℤ₂: Es überträgt das Vorzeichen, legt es aber nicht fest.
- Es entsteht keine neue Setzung. **Entscheidung des Autors (22:37):** Das Zweigvorzeichen wird ab jetzt als Folge dieser Bedingungen geführt, q < 0 entfällt als eigene Setzung. φ und OP4 bleiben offen.

Notiz: `notes/research/hilbert_shift_felder_2026_11_24/z6_zweig_h245/`.

### Folgt die Ladungsbelegung des TM1-Baums aus der Kopien-Regel? Nein, nur eine Lesart von π/6 (28.11.2026, Test H244/k461)

Nach H243 hatten Baum N̂(π/6) und feste Spalte v₀ dieselbe ℤ₃-Belegung (2/3, 1/6, 1/6). **Trägt teilweise.**
- Die Belegung folgt nicht aus der Schlussregel g₁+g₂+g₃ ≡ 0 aus H242.
  - Sie gehört genau zu „zwei Kopien besetzt, gleiche Phase“: 9 von 63 Mustern, davon schließen nur 3.
  - Die Anteile hängen nur von der relativen Phase ab, der Schluss von der absoluten.
- Der Baum erreicht die Belegung nur bei δ_ν = π/6.
  - W₀ = (9+2c²)/(9+12b²+6c²) steigt entlang des Baums streng von 5/9 bis 2/3 am Rand π/6 (Wolfram exakt).
- Die θ₁₃-Richtungen entsprechen „zwei Kopien gegenphasig“; dafür braucht es ℤ₆ statt ℤ₃.
- Das ist eine Umformulierung von H173, keine neue Herleitung. OP4 bleibt offen.

Notiz: `notes/research/hilbert_shift_felder_2026_11_24/belegung_h244/`.

### Ordnet die ℤ₃-Regel der Kopien die Lepton-Mischung? Teilweise (28.11.2026, Test H243/k460)

Nach Marcs „ja“ wurde die ℤ₃-Ladung aus H242 an der Mischung geprüft, in der Eigenbasis von T (Ladungsbasis der geladenen Leptonen). **Trägt teilweise.**
Die θ₁₃ erzeugenden Richtungen sind rein ℤ₃-geladen: die führende Versatzrichtung b ∝ √x und die massenerhaltende θ₁₃-Richtung K₂ haben Klasse-0-Anteil 0
(exakt, Wolfram). Der TM1-Baum N̂(π/6) ist aber nicht geschlossen: Klasse-0-Anteil 2/3, genau wie die feste Spalte v₀. Projiziert man den Baum auf
Klasse 0, verschwindet θ₁₂; sin²θ₁₂ = 1/3 sitzt also im geladenen Teil. θ₁₃ ist damit keine ℤ₃-Brechung eines geschlossenen Baums. OP4 bleibt offen.
Notiz: `notes/research/hilbert_shift_felder_2026_11_24/z3_mischung_h243/`.

### Ist φ eine kleine ℤ₃-Brechung? Nein (28.11.2026, Erkundung k459, nicht blind)

Nach H242 (Marc „weiter“) wurde geprüft, ob der Lepton-Versatz φ als kleine Brechung der ℤ₃-Regel erscheint. **Nein.** Die ℤ₃-geschlossenen Lagen liegen 12,7°
(geladen) bzw. 27,7° (neutral) von den gemessenen Phasen entfernt, φ sind nur 2,27°; schon die Basislagen π/12 und π/6 brechen ℤ₃ stark. Als φ-Potential
(Baum mit q → 0⁻ flach) hat die Leck-Energie exakt dE/dφ = −3(w_I cos 6φ + w_R sin 6φ). Gleiche Gewichte geben das Minimum bei π/8 (wie H225), Zählgewichte
2:1 bei 0,339, und φ = x bräuchte w_I/w_R = −0,242 ohne Grund. Die φ-Ruheregel bleibt.
Notiz: `notes/research/hilbert_shift_felder_2026_11_24/z3_bruch_phi_k459/`.

### Alte Kernel-Definition K₃ = K₁K₂ ist dieselbe Struktur wie die drei Kopien (28.11.2026, Test H242, k458)

Marc: „wir hatten k3 mal ganz am anfang so definiert, dass er senkrecht auf normalen der anderen beiden stehen soll, geometrisch ist das ein xor“.
Gemeint ist die Companion-Definition „Biquaternion kernel“: e₃ := e₁e₂ mit komplexen Koordinaten z_k. **Trägt (nicht blind, folgt aus H241):** In 𝕊 eingebettet
(i ↦ Wand e₈) folgt die Richtung dem Index-XOR e₁ ⊕ e₂ = e₃, und die Phase von K₃ ist −(α₁ + α₂). Das Tripel span{1, K₁, K₂, K₃} ist genau dann eine
Quaternion-Unteralgebra, wenn α₁ + α₂ + α₃ ≡ 0 (mod π); der Schlussrest ist exakt |sin Σα| (Wolfram symbolisch, Zufall 0/2000). Bei gemeinsamer Phase
schließt das Tripel genau an den drei Kopien. Belegt man die Kerne mit Kopien g ∈ ℤ₃, schließen genau die 9 Belegungen mit g₁ + g₂ + g₃ ≡ 0 (mod 3). Das ist eine
ℤ₃-Erhaltungsregel. Dass sie die physikalischen Generationen beschreibt, ist nicht gezeigt. Die Brannen-Phasen mit Versatz δ brechen den Schluss um |sin 3δ|.
Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/kernel_xor_h242/`.

### Die drei Kopien als XOR: Parität und Produktgesetz k₁ + k₂ + k₃ ≡ 0 (mod 3) (28.11.2026, Test H241, k457)

Marc: „es könnte nämlich auch eine art xor der anderen sein“.
- **Klartext-Block:** Der ungeschützte Block B_x eines Nullteilers (H240) liegt in keiner Kopie. Er ist eine eigene Oktonion-Algebra mit e₈ und schneidet
  jede Kopie in einem Quaternion-Teil (dim 4).
- **XOR, trägt (nicht blind):** Die Imaginärteile der drei Kopien erfüllen u₁(q) + u₂(q) + u₃(q) = 0 exakt, wie eine RAID5-Parität über ℝ. Das Vorzeichen
  spielt keine Rolle, denn v und −v geben dieselbe Kopie. Zufällige Winkel-Tripel tun das nie (0/10 000). Die 15 Basis-Oktonionen und Quasi-Oktonionen
  bilden 35 Büschel mit H₁ Δ H₂ = Komplement von H₃ (Index-XOR).
- **Nachträglich, symbolisch bewiesen:** u_α(p)·u_β(q) = −(p·q)[cos(β−α) + sin(β−α)·e₈] + u_{−(α+β)}(p × q). Das Produkt zweier verschiedener Kopien
  landet in der dritten, nach dem Gesetz k₁ + k₂ + k₃ ≡ 0 (mod 3), so wie die Basis dem Index-XOR folgt.
- Daraus folgt H238 analytisch: Der Leckanteil ist sin²3θ, und 42 ist die Zahl der geordneten Paare verschiedener imaginärer Einheiten.
- Generationen sind nicht gezeigt.

Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/xor_kopien_h241/`.

### Zwei RAIDZ2 anders verschaltet? Ein Nullteiler teilt 𝕊 in Klartext-Block und Spiegelpaare (28.11.2026, Test H240, k456)

Marc: „was wäre wenn wir zwei raidz2 haben die noch anders zusammengeschaltet sind?“ Die Zusammenhangskomponenten des Nullteiler-Codes erfassen alle
Verschaltungen auf einmal: getrennt, verschränkt quer zur Wand und 4 × RAID5. Gespiegelte RAIDZ2 und der volle Produktcode scheiden schon an der
Kapazität aus. **Trägt teilweise:** In keiner Verschaltung entstehen zwei RAIDZ2. Es gibt aber eine feste, für alle Nullteiler gleiche Verschaltung
(in G₂-angepassten Koordinaten, Wolfram exakt): Die Multiplikation mit einem Nullteiler x = (a, b) lässt den 8-dim. Quaternion-Block
ℍ_x ⊕ ℍ_x·e₈ (ℍ_x = span{1, a, b, ab}) ungeschützt durch (wie RAID0) und halbiert das 8-dim. Komplement wie 4 Spiegelpaare (RAID1).
Korrektur zu H239: Ohne die ungeschützten Platten 1 und e₈ ist der Code in Standardkoordinaten MDS; schwächer als ein Zufallscode ist er nur wegen dieser
beiden. Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/raidz2_verschaltung_h240/`.

### Zweimal RAIDZ2 in den Sedenionen? Nur die Kapazität passt (28.11.2026, Test H239, k455)

Marc: „prüfe bitte ob das evtl. quasi zwei raidz2 sein könnten“. Übersetzung (gesetzt): Der Code eines Nullteilers x ist das Bild der Linksmultiplikation
(16 Koordinaten, Rang 12), zweimal RAIDZ2 wäre ein [16, 12]-Code aus zwei unabhängigen Gruppen zu je 6 Daten und 2 Parität. **Nach Wortlaut trägt
teilweise, inhaltlich nur die Zahl:** Jeder Nullteiler verliert genau 4 von 16 Richtungen (12/16 = 6/8 wie zweimal RAIDZ2). Aber der Code spaltet an der
Wand e₈ nicht (4 + 4 statt 6 + 6, die generische Lage), allgemeine Nullteiler spalten an keiner der 6435 Aufteilungen, und keine Gruppe verkraftet auch
nur einen Ausfall. Zufällige Codes gleicher Größe verkraften jeden Ausfall bis 4. Nachträglich: Basis-Nullteiler e_i ± e_j sind „halb gespiegelt (RAID1),
halb ungeschützt“; bei allgemeinen Nullteilern bleiben 1 und e₈ ungeschützt, derselbe Raum wie der gemeinsame Kern in H237.
Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/raidz2_sedenion_h239/`.

### Eine Energie zeichnet die drei Kopien aus: Leck-Energie 42·sin²3θ (28.11.2026, Test H238, k454)

Nach H237 lässt die Feldgleichung einen ganzen Kreis wellenfähiger Richtungsräume U_θ zu. **Trägt:** Ein Feld in span{1, U_θ}, das quadratisch mit sich
selbst wechselwirkt, verliert Anteile aus seinem Raum („Leck“). Diese Leck-Energie ist exakt L(θ) = 42·sin²3θ (Python und Wolfram symbolisch). Sie hat
genau drei nicht entartete Minima (L″ = 756), und zwar genau an den drei G₂-Kopien; weitere Minima gibt es nicht. Die Dreizahl ist damit Minimum einer
Energie, nicht nur Abgeschlossenheit (die Lage der Nullstellen war aus H138 bekannt, Form und Nicht-Entartung blind). Lesart (Identität): Die Überlappe mit
den Kopien sind cos(θ − θ_k); ein Feld 1 + w·u hat Koide K = (2 + w²)/6, also ⅔ genau bei w = √2, das ist die Brannen-Form. Die gemessenen Brannen-Phasen
liegen nicht in Minima (L/max 0,38 und 0,99); ihre Lage braucht weiter eine eigene Größe. Kopien = Generationen ist nicht gezeigt.
Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/kreis_energie_h238/`.

### Stabile Bereiche in den Sedenionen: die drei Oktonion-Kopien sind auf ganz 𝕊 wellenfähig (28.11.2026, Test H237, k453)

Nach k452 (Marc: „es könnte in den Sedenionen noch Bereiche geben, die stabile Felder zulassen“). **Trägt:** Für jede der drei G₂-stabilen
Oktonion-Kopien (H138) quadriert sich die Feldgleichung erster Ordnung auf **ganz** 𝕊 zur Wellengleichung. Zusammen mit e₈ (der vierten Wand) bildet
jede Kopie eine volle Menge aus 8 wellenfähigen Richtungen, das Maximum nach Hurwitz–Radon. Karte: 15 ℂ-, 35 ℍ- und 15 achtdimensionale
Basis-Unteralgebren. Von den 8 Oktonionen ist nur die innere auf ganz 𝕊 stabil, die anderen 7 nur in sich selbst. Die 7 Quasi-Oktonionen haben
Nullteiler. Mit allen 15 Richtungen zugleich bleibt nur span{1, e₈}. Nachträglich: Die Wellenbedingung gilt für einen ganzen Kreis von
Richtungsräumen; die Dreizahl kommt aus der Abgeschlossenheit als Algebra, nicht aus der Feldgleichung. Der Turm hält also bei den Richtungen an
(höchstens 8), nicht bei den Feldwerten. Generationen bleiben offen. Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/sedenion_bereiche_h237/`.

### Höhere HS-Stufen als Wände, Vergleich der Stufen und warum der Turm bei 𝕆 anhält (28.11.2026, Erkundung k452, nicht blind)

Fortsetzung von k449. **Jede Stufe ist eine weitere Wand um alles Bisherige**, mit Vorzeichen g = ℓ² je Wand (+1 Spiegel, −1 Verdrehung). Divisionsalgebren
entstehen nur bei Verdrehung an jeder Wand. Zwei Wände: Die Reihenfolge der Durchgänge zählt (ℍ). Drei Wände: Die Klammerung zählt (𝕆). Vier Wände:
Intensität geht verloren, es gibt Lecks (𝕊). Vergleich: Jede verdrehte Wand bringt eine Symmetrieschicht, der Reihe nach nichts, U(1), SU(2) und
SU(3) ⊂ G₂ (dim Der 0, 0, 3, 14). Bei HS(4) kommt keine neue stetige Symmetrie dazu, nur drei Kopien (Lesart: Eichstruktur und Generationen).
**Abbruch, physikalisch:** Eine Feldgleichung erster Ordnung D f = 0 der Stufe (Cauchy–Riemann, Fueter, oktonionischer Dirac) ist nur bis 𝕆 eine Wurzel
der Wellengleichung (LᵢLⱼ + LⱼLᵢ = −2δᵢⱼ exakt bis HS(3), verletzt bei HS(4)). Gleichwertig: Die Wand S^(N−1) trägt einen vollen Rahmen von
Verdrehungsfeldern nur für N = 1, 2, 4, 8 (Radon–Hurwitz/Adams; S¹⁵ hat nur 8 von 15). Die Forderung „lokale, kausale Feldgleichung erster
Ordnung je Stufe“ erzeugt also den Turm und beendet ihn. Gesetzt sind dabei: Verdrehung an jeder Wand, Feldwert in der Stufe selbst (mit allgemeinen
Clifford-Algebren hielte nichts an) und das Dirac-Prinzip. Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/innen_aussen_turm_k452/`.

### Companion-Runden r77 bis r80 (Reihe v4.10.0): θ₁₂-Strang, OP2-Erkundung, Vorhersage-Register v5.7.0 (29.11.2026, H246–H270)
Die Runden halten die Tests H246–H270 fest, ohne neue Rechnung. **r77** (H246–H257): Die ℤ₃-Korrekturen legen θ₁₂ nicht fest; Remark r77.1a **korrigiert H208** (Boden 0,3155 und θ₁₂–CP-Weggabel galten nur für Einzelrichtungen und Paare; Grund: Fehler im Suchraum, gefunden durch Modellfortschritt). Die Minimalvorhersage 0,3195 bleibt. Dazu Spin-Lift auf dem Kopien-Kreis (H247), Vorzeichen-, Stärke- und Kopplungsversuche (H249–H256) und die Diagnose, warum Ein-Sektor-Wirkungen nicht schließen (H257). H248 wurde nur reserviert, nie vergeben. **r78** (H258–H269): Kopien-Amplituden als eigener Freiheitsgrad; Stärke aus dem Kopien-Anteil (H261 trägt, Anteil 2/3 gesetzt), Zuordnung Z01 aus dem Wörterbuch Kopie↔Kante (H263–H265, unter „Kopie = Generation“), Vorzeichenbit offen (relative Orientierung, H266–H269 je trägt teilweise oder widerlegt); Bilanzen der Setzungen H254–H262 und H263–H265. Volles Modell: sin²θ₁₂ 0,30405, sin²θ₁₃ 0,02180, sin²θ₂₃ 0,49449, |δ_CP| 101,5°. **r79** (H270): OP2 ohne Spektraleingabe: der auf den J-antisymmetrischen Sektor komprimierte Dirac-Operator gibt die Spektralstruktur nativ, Versatz ½ statt β_sym; Eindeutigkeit von J offen (Erkundung, trägt teilweise). **r80**: datiertes Vorhersage-Register der Version v5.7.0 (Stand 29.11.2026), Nachfolger von r75; Änderungen siehe [Prüfbare Vorhersagen](Pruefbare-Vorhersagen). OP1–OP5 bleiben offen.

### Companion-Runde r81 (Reihe v4.10.0): Nachtrag vor v5.7.0 (29.11.2026, H271–H280)
Die Runde hält zehn Tests desselben Tages fest und ergänzt das Register von v5.7.0 (r81.8), bevor die Version erscheint. **H272:** Das Vorzeichenbit der θ₁₂-Störung ist eine einzige Invariante, das Vorzeichen des geordneten Kopienprodukts gegen den Kern, (X₀X₁)X₂ = −τκ(ψ); weder das Spektrum noch ein Spiegel der Feldgleichung legt es fest. Der Autor führt es als **Setzung SÂ** (Â = +1), gesetzt und nachträglich. **H274:** J = −G² − 5/4 ist die einzige Involution, die aus G allein gebaut ist; die Kompression aus r79 ist der Grenzfall des Schur-Komplements, ihre ±k₈-Moden sind keine Lösungen der vollen Gleichung; der Versatz bleibt ½. **H273:** Frei gelassen laufen die Winkel der Lepton-Sektoren bis π/12 (Im) und π/6 (Re) auseinander, die Spektren werden gleich; heute darf höchstens der Re-Sektor driften. **H271, H275, H276:** β = ½ ln 3 liegt im 1σ-Fenster von m_W (nicht blind); die Wand macht die Rapidität additiv, und die Feldregel liest dieselbe Tiefe als ½ (Spiegel), 0,5493 (Spiegel und Verdrehung gleich stark, u² = 0) oder 0,6122 (Verdrehung). Gesetzt bleiben u² = 0 an der Wand zu M und die Spiegel-Lesart ½. **H277:** u² = 0 heißt „Wand ohne Rückweg“ (u = A n₊ + B n₋, u² = −AB); einen Grund dafür gibt es im Bestand nicht (widerlegt), Seitentausch und Intensitätserhaltung verlangen |A| = |B|. **H278:** Der Kopienwechsel-Erzeuger G unterscheidet die beiden Seiten nur an einer Spiegelwand; dort sind Hin- und Rückweg genau seine Eigenrichtungen (Eigenwerte ∓½, Seiten ∓3/2), aber G erhält u² und erzwingt die Wand ohne Rückweg nicht (trägt teilweise). **H279:** Die selbstjustierende HC-Schleife zieht π/6 an und vergisst φ; eine Messung bricht den Sektortausch nur mit positiven Gewichten (Winkel zwischen π/12 und π/6, φ bräuchte ein negatives Gewicht), und die Kohärenz verstärkt die Drift (widerlegt, mit Qiskit). **H280:** Ein gleichmäßig gedrehter Spiegel wirkt wie eine Verdrehung der Stärke K/2, u² = 1 − K²/4 verschwindet bei K = 2; nichts legt K fest (trägt teilweise). Das Register bleibt beim Zählpostulat; ½ ln 3 ist Alternativlesart. OP1–OP5 bleiben offen.

### Companion-Runden r74 und r75: φ-Strang ruht; datiertes Vorhersage-Register für v5.6.0 (28.11.2026, H228–H236, k449)
r74 hält die Tests H228–H236 und die Erkundung k449 fest: Kein weiterer Weg legt den Wert φ = 0,0395773 fest (Asymptote, J-Lockerung bei Ordnung 6, Symmetriepunkt im Materie-Frame, Expansion als Uhr, Rückwärtssuche nach dem Brecher, Einrasten auf 8 Stellungen, gemeinsame Feinstufe, Casimir-Verdrehung: widerlegt oder ohne Treffer). H236 klärt die Doppelzählung (φ trägt den Versatz, q nur das Vorzeichen, q → 0⁻); kein Urteil kippt, die Vorhersagen aus H227 bleiben. Entscheidung des Autors: φ bleibt offen, der Strang ruht. r75 ist das erste datierte Register des Modellstands mit allen offenen Vorhersagen (Stand 28.11.2026) und trennt für jede Zeile hergeleitet, gesetzt, gemessene Eingabe und nachträglich; es gilt für die Version v5.6.0 (veröffentlicht 28.11.2026, DOI 10.5281/zenodo.24632437). Übersicht nach Experiment: [Prüfbare Vorhersagen](Pruefbare-Vorhersagen). OP1–OP5 bleiben offen.

### Doppelzählung geklärt: φ trägt den Versatz, q ist nur ein Vorzeichen (28.11.2026, Test H236, k451)

Seit H225 standen im Baum-Modell zwei Größen für denselben Lepton-Versatz: der Fit q = −0,0852 aus H167 und die gemeinsame Drehung φ. **Trägt:**
Trägt q allein den Versatz, liegt die Neutrino-Vorhersage bei +9,2σ (wie H221). Trägt φ, liegt sie bei −1,78σ (H213). Mit beiden frei erlauben die
Daten q ∈ [−0,029; 0] (2σ), also ist q = 0 zulässig und −0,0852 dreimal zu weit draußen. q ist nur das Vorzeichen der Zweigwahl (H222). **Kein
früheres Urteil kippt:** H226 Teil B in der φ-Lesart nachgerechnet (weiter +207σ), H232 und H235 scheitern weiter an der Globalität. Es ändern sich nur
Zahlen: Neutrino-Vorhersage in H232/H235 −1,3σ/−1,8σ statt +22,8σ/+9,2σ, Uhr in H228 0,1321 statt 0,1231. Die Leptonenmassen und festgeschriebenen
Vorhersagen aus H227 (Σm_ν = 59,30 meV, m_β, m_ββ, R) sind nicht betroffen. Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/doppelzaehlung_h236/`.

### Casimir-Verdrehung als Tauschbrecher: bricht den Tausch, wählt aber nicht x (28.11.2026, Test H235, k450)

Nach k449 geprüft: Eine Casimir-Verdrehungsenergie zwischen innerem und äußerem Feld mit Zählgewichten (2 für den geladenen Im-Sektor, 1 für den
neutralen Re-Sektor, Fermionen-Vorzeichen, Stärke κ frei) bricht den exakten Sektortausch aus H225. **Widerlegt:** Ein Term, der nur von φ abhängt,
kann die Neutrino-Vorhersage nicht ändern. Sie bleibt x_ν = 0,0630 (+9,2σ) im H225-Modell mit dem q-Fit aus H167. Der Datenpunkt wird bei
κ* = 0,106 (17-mal größer als ein Schleifenfaktor) nur ein lokales Minimum; das globale liegt beim Spiegelpartner mit falschem Im-Versatz.
Nachträglich: Im H225-Modell tragen q-Fit und φ den Versatz doppelt. Kommt er ganz aus φ (kleines q), liegt x_ν bei −0,5σ bis −1,8σ, aber x bleibt
nicht global. φ bleibt Messzahl, OP3 offen. Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/casimir_verdrehung_h235/`.

### Inneres und äußeres Feld: wie HS(−1), HS(0), HS(1) entstehen könnten (28.11.2026, Erkundung k449, nicht blind)

Marcs Bild: Der Urknall ordnet nur einen abgetrennten Bereich des Ursprungsfelds neu, das äußere Feld stemmt sich dagegen, dazwischen liegt eine
Vakuumschicht mit Casimir-Effekt. Ergebnis als Anschauung: Zwei Bereiche ergeben genau die Algebra ℝ⊕ℝj mit j² = +1 (Projektoren e₊ und e₋,
j = Vorzeichen über die Wand), also **HS(−1)**. Verschmelzen innen und außen, bleibt nur ℝ = **HS(0)**. Wird das Vorzeichen zur stetigen Phase,
entsteht ℂ = **HS(1)**; diese Phase ist aber von Hand gesetzt, HS(1) wird also zugelassen, nicht erzeugt. Im Spalt ist gleiche Randbedingung
anziehend (der Spalt schließt sich) und Vorzeichenwechsel abstoßend (der Spalt bleibt offen), Verhältnis exakt −7/8. Dieselbe Zahl ergibt die
Verdrehung S(π)/S(0). Nachträglich: Nur der abstoßende Fall hält die Trennung stabil, und das ist der Fall mit j² = +1. Keine Zahl, keine
Vorhersage, φ bleibt offen. Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/innen_aussen_k449/`.

### Grob und fein: keine gemeinsame Feinstufe (28.11.2026, Test H234, k448)

Marcs Frage: Sind die Eingaben Grob- und Feintuning? Das Muster stimmt: Alles Diskrete (π/12, π/6, K = ⅔, Oktant, Achteldrehungen) ist hergeleitet, alles
Stetige ist offen. Geprüft wurde, ob die Feinwerte φ, β_sym − ½, D/B − 1 und x_ν − x aus einer gemeinsamen kleinen Zahl ε folgen (F = c·ε^n mit einfachen
Faktoren). **Widerlegt:** Mit ε = φ liegt β_sym − ½ 36σ daneben; mit freiem ε treffen die Werte nur so oft, wie der Zufall bei dieser Dichte der
Formeln erwartet (p = 0,74). Das Grob/Fein-Bild beschreibt den Stand, spart aber keine Eingaben; ein Zwei-Feld-Modell bräuchte mehrere unabhängige
Kopplungen. Nachträglich: (β_sym − ½)/φ ≈ 5/4, nicht gewertet. OP3 offen. Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/feinstufe_h234/`.

### Einrastung auf 8 Stellungen: die feinen Winkel rasten nicht ein (28.11.2026, Test H233, k447, F18)

Marcs Bild „8 Bit, Rotoren mit nur 8 Positionen“ geprüft: Rasten die feinen Winkel auf ein Gitter aus 8 Stellungen (π/4) mit Halbierung bis 8 Bit ein,
mit oder ohne Dreiteilung? Die Baumwerte des Leptonbilds (π/12, π/6 und die Achteldrehungen) sind genau solche Stellungen. Der Versatz φ = 0,0396 aber
nicht: Auch nach acht Halbierungen liegt er 392σ neben dem nächsten Gitterpunkt, und er ist auch kein Rest eines natürlichen Winkels (Lesarten von β_sym)
nach dem Einrasten. Die Mischungswinkel treffen einige Punkte (θ₂₃ ≈ π/4, θ₁₂ ≈ 3π/16, θ₁₃ ≈ 3π/64), aber nur so oft, wie der Zufall bei ihren Fehlern
erwartet. **Widerlegt:** Die Einrastung legt die Baumwerte fest, nicht die feinen Winkel. F18 beantwortet, OP3 offen.
Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/einrastung_f18_h233/`.

### Rückwärtssuche nach dem Brecher: ein symmetrischer Term macht φ = x nur zu einem lokalen Minimum (28.11.2026, Test H232, k446)

Rückwärts gefragt: Was müsste ein Term leisten, damit der Messwert φ = 0,0396 das Minimum der gemeinsamen Vakuumenergie beider Lepton-Sektoren ist? Exakt gilt
(Wolfram symbolisch): An jedem Gleichgewicht ist φ der Mittelwert der beiden Sektor-Versätze, gleich welcher Zusatz in δ wirkt. Die Daten verlangen damit
φ = (x + x_ν)/2 = 0,0415 ± 0,0011, und der kleine Abstand zwischen den Versätzen der geladenen und neutralen Leptonen ist genau die Verschiebung gegen φ.
Ein symmetrischer Spektralterm (cos 3δ und cos 6δ in passendem Verhältnis) kann den Tausch spontan brechen und x zu einem Minimumspaar (x, π/4 − x) machen,
aber nur lokal; die Vakuumenergie liegt anderswo tiefer. Mit dem festgelegten q = −0,0852 läge die Neutrino-Vorhersage zudem 22,8σ daneben. Das Verhältnis ⅔
aus der führenden Ordnung hält bei endlichem q nicht (0,528). Ein Ladungsterm nur bei den geladenen Leptonen in der Größe der Feinstrukturkonstante reicht nicht.
**Widerlegt.** Wie schon in H226 wird x höchstens ein lokales, stabiles Minimum; das stützt φ als metastabiles Vakuum oder Anfangsbedingung. OP3 offen.
Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts_brecher_h232/`.

### Expansion als Uhr: die Hubble-Reibung friert φ nicht beim Messwert ein (28.11.2026, Test H231, k445)

Idee des Autors: φ rollt wie ein Teilchen von einem Energieberg, während sich der Raum ausdehnt; die Hubble-Reibung könnte es beim Messwert anhalten. Gerechnet
als Feld im Potential der gemeinsamen Vakuumenergie (Minimum π/8) im ΛCDM-Hintergrund, Start bei 0. **Widerlegt.** Solange die Feldmasse m klein gegen die
Expansionsrate ist, bleibt φ beim Startwert; danach läuft es ins Minimum und schwingt dort aus. Weil die Expansion mit der Zeit langsamer wird, lässt die Bremse
nach statt anzuziehen, einen Zwischenwert durchläuft das Feld nur. Genau ein Wert m = 0,97 H₀ bringt φ heute auf 0,0396, dann rollt es aber gerade, und die
Elektronmasse würde sich um 2,7·10⁻¹⁰ pro Jahr ändern, millionenfach mehr, als Atomuhren erlauben. Ein eingefrorenes φ = 0,0396 ist also eine
Anfangsbedingung; sonst braucht es einen echten Brecher des Sektortauschs. OP3 offen. Ergebnis:
`notes/research/hilbert_shift_felder_2026_11_24/expansion_uhr_h231/`.

### Symmetriepunkt π/8 im Materie-Frame: kein Frame-Bild trifft den Messwert, abgehakt (28.11.2026, Test H230, k444)

Der symmetrische Punkt π/8 der gemeinsamen Vakuumenergie liegt im Ruheframe; der Messwert φ = 0,0396 im Materie-Frame. Der fehlende Übertragungsschritt ist
nachgeholt. **Widerlegt.** Die Maske auf das Spektrum (Formen K, linear, S mit ±ε₀ und ±2ε₀) trifft nicht: Die formerhaltende Ähnlichkeit lässt die Phase in
jedem Frame gleich, die anderen Formen zerstören K = ⅔. Die Winkel-Abbildungen (Aberration, Kontraktion, Maske mit β_sym oder tanh 2ε₀, Lesarten φ, 2φ, 3φ)
bringen π/8 höchstens auf 0,116, dreimal so groß wie der Messwert; 0 bleibt unter allen fest. Der Wert von φ ist also kein Übersetzungsproblem zwischen den
Frames, er braucht einen echten Brecher des Sektortauschs. OP3 offen. Ergebnis: `notes/research/hilbert_shift_felder_2026_11_24/symmetriepunkt_frame_h230/`.

### J bei Ordnung 6 gelockert: das volle Quadrat N² wählt den Zweig, legt φ aber nicht fest (28.11.2026, Test H229, k443)

Auf Wahl des Autors wurde das Postulat J bei Ordnung 6 auf Probe gelockert: Zugelassen ist das volle Quadrat der kubischen Norm λN² (λ ≥ 0), dessen
δ-Teil bei K = ⅔ die feste Kombination −2√2 cos 3δ + cos 6δ ist. **Widerlegt für den Winkel.** Die Zweigwahl folgt damit tatsächlich aus Stabilität
(beide Sektoren wählen für alle geprüften Stärken den Datenzweig; das war nach H223 erwartet). Die gemeinsame Vakuumenergie hat ihre Minima aber nur
bei π/12 und π/6 (kleine Stärke) oder bei π/8 (größere Stärke), wegen des exakten Sektortauschs nie bei φ = 0,0396. Ohne Drehung kann N² den Im-Zweig
gar nicht verschieben (er ist ein stationärer Punkt des Terms), nur den Re-Zweig; die fast gleichen Versätze der Daten kommen so nicht aus einer Stärke.
Die Lockerung ersetzt also die Setzung „Vorzeichen q < 0“ durch eine Regeländerung, φ bleibt Messzahl; OP3 offen. Ergebnis:
`notes/research/hilbert_shift_felder_2026_11_24/j_ordnung6_h229/`.

### φ als Asymptote: weder Grenzwert einer Schleife noch natürlicher Zwischenstand (28.11.2026, Test H228, k442)

Der Autor fragte, was wäre, wenn man den gemeinsamen Drehwinkel φ = 0,0395773 als Asymptote behandelt, und ließ beide Lesarten rechnen.
**Widerlegt.** Teil A: Unter 111 110 Schleifen der Länge ≤ 5 aus zehn Winkeloperationen des Rahmens (halber, doppelter, dreifacher Winkel,
Drittel, Sektortausch π/4 − θ, die beiden Brannen-Phasen, die Maske tanh ε = β_sym und die Kontraktion mit γ_L) hat keine einen anziehenden
Fixpunkt im 2σ-Fenster von φ; der nächste liegt 27σ daneben, und die Umgebung von φ ist dünner besetzt als bei 77 % der Zufallswerte.
Teil B (nicht blind): Der Gradientenfluss der Vakuumenergie von 0 zum Minimum π/8 hat in führender Ordnung die geschlossene Form
φ(t) = π/8 − (2/3) arctan(tan(3π/16) e^(−t/τ)), τ = Relaxationszeit am Minimum. Der Messwert wird bei t/τ = 0,1321 erreicht; keine der
zehn vorab festgelegten Uhren (1, ½, ⅓, ⅛, ln 2, ε, β_sym, β_sym², 1/γ_L, 1/γ_L²) trifft, die nächste (⅛) liegt 2650σ daneben, und bei endlichem
q hängt die Uhrzeit wieder von der gesetzten Kopplung ab. Die Lesart „Zwischenstand oder Anfangsbedingung“ bleibt möglich, verschiebt aber
nur die Messzahl φ in eine Messzahl t/τ. φ bleibt die eine Messzahl des Leptonbilds; OP3 offen. Ergebnis:
`notes/research/hilbert_shift_felder_2026_11_24/asymptote_phi_h228/`.

### Bilanz der Leptonenmassen: drei Zahlen für sechs Massen, Σm = 59,3 meV vorhergesagt (28.11.2026, Test H227, k441)

Der Autor fragte, was herauskommt, wenn man erstmal nur nach den Leptonenmassen sucht. Im jetzigen Bild tragen drei Zahlen alle sechs Massen: der gemeinsame Winkel φ und je eine Massenskala für geladene Leptonen und Neutrinos (K = ⅔ ist geschützt). Daraus folgen drei Vorhersagen. Die dritte geladene Masse aus den beiden anderen (Koide) stimmt auf 0,43σ, das Verhältnis der Neutrino-Massenquadrat-Differenzen auf 1,80σ. Die absolute Neutrinoskala ist jetzt festgeschrieben: m = 0,379 / 8,81 / 50,11 meV, Summe **Σm = 59,30 ± 0,24 meV**, m_β = 8,87 meV, m_ββ zwischen 1,3 und 4,0 meV (normale Ordnung). Alles liegt unter den heutigen Schranken; Σm prüfen DESI, Euclid und CMB-S4. Das Verhältnis der beiden Skalen (3,15·10⁻¹¹) ist keine einfache Rahmenzahl und keine einfache Seesaw-Größe. Trägt teilweise, Python + Wolfram einig. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/massen_bilanz_h227/Ergebnis_H227_Massen_Bilanz.md).

### Auch ein tauschbrechender Term legt φ nicht fest (28.11.2026, Test H226, k440)

Nach H225 muss ein Term, der φ dynamisch auf den Messwert legen soll, den Tausch von Im- und Re-Sektor brechen. Vier einfache Kandidaten wurden vorab festgelegt. Der Konjugationsterm nur im geladenen Sektor macht φ = 0,0396 bei α = 2,42 q zu einem lokalen, stabilen Minimum, aber die Vakuumenergie liegt bei φ ≈ −0,70 tiefer. Wird er so gewählt, dass das globale Minimum die geladenen Leptonen trifft, sagt er für die Neutrinos x_ν = 0,495 voraus statt 0,043 (212σ). Eine ungleiche kubische Stärke bräuchte das falsche Vorzeichen, eine ungleiche Spin-1-Stärke wirkt gar nicht auf φ. Der tauscherhaltende Kontrollterm gibt wieder beiden Sektoren dasselbe Spektrum. Widerlegt. Bilanz H221 bis H226: Der Versatz ist ein dimensionsloser Drehwinkel, der Zweig ein gesetztes Vorzeichen, der Wert φ bleibt gemessen; ob φ eine Anfangsbedingung ist, entscheidet der Autor. Python + Wolfram einig. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/tauschbruch_phi_h226/Ergebnis_H226_Tauschbruch_phi.md).

### φ ist kein Gleichgewichtswert der Vakuumenergie (28.11.2026, Test H225, k439)

Bei verschwindendem Zweigwahl-Term ist der gemeinsame Drehwinkel φ eine exakt flache Richtung, also ein Modulus. Der Autor wählte, φ als dynamischen Modulus zu prüfen: Stellt sich φ dort ein, wo die gemeinsame Vakuumenergie beider Lepton-Sektoren minimal ist? Mit dem kubischen Zweigwahl-Term (Vorzeichen gesetzt) liegt das Minimum für jede Stärke genau bei φ = π/8 = 0,3927, mit dem Term sechster Ordnung bei π/8 oder 7π/24. Der Messwert 0,0396 ist nicht einmal ein stationärer Punkt. Der Grund (nachträglich gefunden): Die beiden Sektorpotentiale gehen exakt ineinander über, V_Re(−δ; π/4 − φ) = V_Im(δ; φ). Deshalb ist π/8 der symmetrische Punkt, an dem geladene Leptonen und Neutrinos dasselbe Spektrum hätten. Der Messwert bricht diesen Sektortausch. Ein Potential mit gleichen Koeffizienten in beiden Sektoren kann φ also nicht festlegen; φ wirkt eher wie eine Anfangs- oder Randbedingung. Widerlegt, Python + Wolfram einig. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/modulus_phi_h225/Ergebnis_H225_Modulus_phi.md).

### Der Drehwinkel φ ist keine Wigner-Drehung der Frame-Boosts (28.11.2026, Test H224, k438)

Der Autor hat das Vorzeichen des Zweigwahl-Terms als Setzung festgelegt („weiter mit Winkel φ“). Offen ist damit nur der Wert des gemeinsamen Drehwinkels φ = 0,0395773. Eine dimensionslose Drehung, die alle Sektoren gleich trifft, entsteht von selbst, wenn zwei nicht kollineare Boosts hintereinander wirken (Wigner-Drehung). Von 48 vorab festgelegten Kombinationen aus den Frame-Rapiditäten ε = artanh β_sym und 2ε und den Rahmenwinkeln trifft keine. Die nächste, ω(ε, ε, π/4)/3 = 0,03967, liegt 0,23 % daneben, bei der Genauigkeit unter J sind das 118σ. Ein lockerer Treffer unter 1 % ist bei 48 Kandidaten in 6 % der Fälle Zufall. Nach Wortlaut der Vorab heißt das „trägt teilweise“, in der Sache ist es kein Treffer. Zusammen mit fünf früheren Suchen und CT-002 bleibt φ die eine gemessene Zahl des Lepton-Bildes. Python + Wolfram einig. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/wigner_drehung_h224/Ergebnis_H224_Wigner_Drehung.md).

### Kein Elternterm bindet das Vorzeichen; das Daten-Vorzeichen steckt im J-verbotenen Teil (28.11.2026, Test H223, k437)

Auf Wahl des Autors („Elternterm suchen“). Ein Quadrat u² eines kubischen Bausteins hätte ein festes Vorzeichen. Unter J bleibt davon nur β₃ = 4z(27x + 9y + z) für u = x(Tr W)³ + y Tr W·Tr W² + z det W (symbolisch). Die natürlichen Bausteine geben das falsche Vorzeichen (det W: +4, Tr W³: +36) oder keines (spurfreie und reine Spurbausteine). Eine Bindung an den Spin-1-Term scheidet aus, weil α′ zwischen den Sektoren das Vorzeichen wechselt und Spur und Determinante den Mischungswinkel nicht sehen. **Widerlegt.** Nachträglich: Das Vorzeichen der Daten kommt im vollen N² nur aus dem J-verbotenen Teil −12φr⁵ cos 3δ, der bei K = ⅔ überwiegt. Das Vorzeichen bleibt also gesetzt, oder J gilt bei Ordnung 6 nicht in der Ebenen-Lesart; das zweite wäre eine Änderung an einem Postulat. Python + Wolfram einig. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/elternterm_vorzeichen_h223/Ergebnis_H223_Elternterm_Vorzeichen.md).

### Das Vorzeichen des Zweigwahl-Terms ist eine echte Setzung (28.11.2026, Erkundung k436, nicht blind)

Nach H222 bleibt ein Vorzeichen offen. Es folgt weder aus dem Postulat J noch aus der Stabilität. Das Quadrat der kubischen Norm, das über Stabilität das richtige Vorzeichen gäbe, ist unter J verboten (Teile φr⁵ cos 3δ und r⁶ cos 6δ ohne J-Partner). Die J-erlaubte Ordnung 6 ist für (β₃, c₄) und (−β₃, −c₄) gleich beschränkt, exakt über φ → −φ. Nimmt man den zweiten J-erlaubten Term φ³r³ cos δ dazu, wählt ein Keil von 43,8 % der Richtungen in beiden Sektoren den Daten-Zweig. Das Vorzeichen muss also aus der finalen Feldgleichung kommen oder gesetzt werden. Python + Wolfram einig. [Erkundung](../notes/research/hilbert_shift_felder_2026_11_24/vorzeichen_kubisch_k436/Erkundung_k436_Vorzeichen_kubisch.md).

### Der Zweig wird ohne Skala gewählt, durch ein Vorzeichen (28.11.2026, Test H222, k435)

Fortsetzung von H221. Die gemeinsame Drehung des Mischungswinkels verschiebt beide Lepton-Sektoren gleich, lässt aber in jedem zwei gleich tiefe Minima, die verschiedene Spektren sind (sie unterscheiden sich im Vorzeichen der Wurzeln). Bisher wählte nur der Term sechster Ordnung mit Skala. **Eine skalenfreie Regel reicht:** Auf den Spektralklassen ist cos 3δ die niedrigste Invariante, und sie ist bis auf Konstanten die Determinante der Wurzelmatrix (det Y/μ³ = −½ + cos 3δ/√2, Wolfram symbolisch). „Größeres cos 3δ“ wählt mit demselben Vorzeichen im Im-Sektor (geladene Leptonen) δ* und im Re-Sektor (neutrale Leptonen) π/6 − φ, also genau die Zweige der Daten. Der verworfene neutrale Zweig läge bei R = 0,053 statt 0,030, 51σ daneben; die Regel wird also von den Daten geprüft. Das ist der Grenzfall q → 0⁻ des Terms sechster Ordnung: die Skala fällt heraus, nur ihr Vorzeichen bleibt. **Trägt**, mit offenem Vorbehalt: das Vorzeichen bleibt gesetzt, und der Drehwinkel φ selbst ist nicht hergeleitet. Teile a bis c teilweise nicht blind (H167, H213, H221). Python + Wolfram einig. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/zweigwahl_skalenfrei_h222/Ergebnis_H222_Zweigwahl_skalenfrei.md).

### Der gemeinsame Versatz beider Lepton-Sektoren ist ein Winkel, keine Skala (28.11.2026, Test H221, k434)

Fortsetzung der Feldgleichung (Autor: „dann weiter“; Leitfrage seit 26.11.: zuerst mit Skala als Setzung rechnen, dann einen Grund für Skalenfreiheit suchen). H167 hatte zwei gleichwertige Wege gefunden, das Elektron aus dem Oktanten zu heben: den skalenfreien Konjugationsterm (α/α′ = 0,0793) und einen Term sechster Ordnung, der eine Skala braucht (q/α′ = −0,0852, q = β₃v²/Λ²). Der geladene Sektor (Im-Sektor) allein trennt sie nicht. **Der neutrale Sektor (Re-Sektor) trennt sie**, denn er muss denselben Versatz tragen (H168, H213). Mit gleichen dimensionslosen Koeffizienten in beiden Sektoren gilt: Der Konjugationsterm verschiebt den neutralen Sektor gar nicht (R = 0,0407, 23σ daneben; aus H168, nicht blind). Der Term sechster Ordnung mit Sektorskala Λ_s ∝ v_s verschiebt ihn um das 1,59-Fache des geladenen (linear √2, weil cos 3δ am neutralen Zweig mit voller, am geladenen nur mit 1/√2 Steigung eingreift): x_ν = 0,063, 9σ daneben. **Eine gemeinsame Drehung des Mischungswinkels χ in beiden Sektoren** legt dagegen beide Minima exakt um denselben Winkel tiefer, für jeden Winkel und ohne weiteren Term (Wolfram symbolisch). Lesart nach den vorab festgelegten Kriterien: **spricht für skalenfrei — der gemeinsame Versatz ist ein Winkel, keine Skala.** Eine Mischung beider Terme passt mit kleinen Werten (α/α′ ≈ 0,024, q/α′ ≈ −0,060), ist aber ein Fit ohne Vorhersage. Offen bleiben der Wert des Winkels und eine Zweigwahl ohne Skala (bisher wählte nur die Ordnung 6 zwischen den zwei entarteten Minima). Urteil zur Trennprobe: trägt teilweise. Python + Wolfram einig.

### Coprozessor ruht, bis die Mathematik weiter ist (28.11.2026, Stand, kein Befund)
Auf Entscheidung des Autors ruht die Arbeit am Coprozessor (`qam/examples/coprocessor/`, HDL unter `qam/examples/zuse_machine/hdl/`). Fertig und
gemergt sind Kern, Register, Qiskit/Wolfram-Brücke, Boot-Monitor, Pipeline, Bandregister, parallele Rechenwerke, √2-Kürzen mit Selbstüberwachung,
Selbstjustierung (Ergebnisse „angepasst“), ZFS-Baustein (PRs #390–#401) sowie die Stabilitäts- und Endzahlen-Tests H215–H220 (k428–k433, alle ohne
Treffer über Zufall hinaus; OP1 bleibt beim Postulat der Zählregel). Der geplante Planer (Snapshots gemeinsamer Präfixe, Abhängigkeitsgraph,
Gatter-Fusion) ist **nicht begonnen**. Er startet erst nach einer Besprechung mit dem Autor, wenn es mathematisch weitergeht.

### Companion-Runde r73: Der Lepton-Versatz ist ein Winkel, sein Wert bleibt gemessen; Bilanz der Leptonenmassen (28.11.2026, H213–H227)
Die Runde v4.10.0-r73 hält die fünfzehn Tests vom 28.11. fest, ohne neue Rechnung ([Rundennotiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r73_lepton_phase_bilanz/README.md)).
- **r73.1/r73.2:** Neutrino- und Lepton-Versatz stimmen auf 1,78σ überein (die frühere Angabe 4,2σ war ein Nennerfehler und ist zurückgenommen); Polmassen sind das Schema des Rahmens.
- **r73.3:** Paralleler Strang: Keine einfache Schleife des Rahmens zieht β_sym an; die Endzahlen-Suchen finden nicht mehr als Zufall (H215–H220).
- **r73.4/r73.5:** Der gemeinsame Versatz ist eine Drehung des Mischungswinkels (exakt gleich in beiden Sektoren), keine Skala. Den Zweig der Daten wählt ohne Skala das Vorzeichen der kubischen Invariante cos 3δ ∝ det Y; der verworfene Neutrino-Zweig liegt 51σ daneben.
- **r73.6:** Das Vorzeichen folgt weder aus J noch aus Stabilität noch aus einem Elternterm; es ist auf Entscheidung des Autors gesetzt.
- **r73.7–r73.9:** Der Wert φ = 0,0396 ist keine Wigner-Drehung, kein Minimum der Vakuumenergie (das liegt wegen eines exakten Sektortauschs bei π/8) und wird von keinem einfachen tauschbrechenden Term festgelegt.
- **r73.10:** Drei Zahlen (φ, μ_e, μ_ν) tragen sechs Massen; Koide 0,43σ, Neutrino-R 1,80σ; festgeschrieben Σm_ν = 59,30 ± 0,24 meV, m_β = 8,87 meV, m_ββ 1,3–4,0 meV.
- **Bilanz:** Seit r73.4 ist die offene Wahl nicht mehr gewandert; sie sitzt im Wert von φ. Ob φ eine Anfangs- oder Randbedingung ist, entscheidet der Autor. Die Tests H173–H212 stehen noch in keiner Runde.

### Riemann-Vermutung als ruhende Notiz, nicht mehr in der Guard-Liste (27.11.2026, Runde r72, redaktionell)
Anlass: KI-Zusammenfassungen betonten ständig, dass der Companion die Riemann-Vermutung nicht beweist; das war nie sein Ziel.
- **r72.1:** Der Companion macht keine Aussage zur Riemann-Vermutung. Die Riemann-Arbeit ist seit v4.8.0-r04 keine Beweisquelle; das steht
  jetzt einmal als ruhende Notiz und wird nicht mehr in jeder Runde wiederholt.
- **r72.2/r72.3:** Der vierte Guard $W_\gamma^{\mathrm{glob}}$ heißt „kein globaler Photon-Uhr-Satz“; Inhalt und Wert bleiben, $\Gamma_{\mathrm{guard}}=(1,1,1,1,1)$.
- **r72.4:** Auf Entscheidung des Autors steht in der Schlussformel auch der früheren Runden nur noch „photon-clock theorem“ (193 Stellen).
  Ausdrückliche, eng begrenzte Ausnahme von append-only; keine Aussage, Zahl oder Guard-Wert ändert sich. Riemann/RH-Erwähnungen im
  gebauten Companion: von rund 390 auf rund 220. Veröffentlichte Fassungen bleiben unverändert.

### Zwei Lesarten des M-Zustands: Die Higgs-Zahl hängt nicht am Zustand der übrigen Ablesungen (26.11.2026, Test H181, k383)
Vorab-Notiz 84d53c8; Teil 1 nicht blind, Maskenscan blind. Anlass: Weggabelung nach r70 (κ-Treffer Zufall oder doch b/a = β_sym²).
- **Urteil: H181 widerlegt.** Mit einem gemeinsamen Wörterbuch (cot θ_W = cosh 2η, Ω_M = tanh² η, Maske ε = η, κ = cosh 2η) trägt der Zustand
  b/a = β_sym m_W (80,361 GeV, −0,2σ), Ω_M (0,3018), sin²θ₁₂ (0,3087) und die Maske, gibt aber m_h = 201 GeV. Der Zustand b/a = β_sym² gibt
  m_h = 124,8 GeV und verfehlt alles andere: m_W = 70,06 GeV, Ω_M = 0,091, sin²θ₁₂ = 0,093, Maske ohne Treffer.
- **Der κ-Treffer trennt die Lesarten nicht (Erkundung).** Auch für b/a = β_sym liegen zwei einfache Funktionen im 5-%-Fenster: cosh η = 1,1968
  (124,4 GeV) und coth 2η = 1,1848 (122,9 GeV). Das stützt die Einordnung als Zufallstreffer (k303, r64.4).
- **Zwei M-Zustände?** Die Amplituden-Lesart ließe sich nur mit einem zweiten Wörterbuch halten (cot θ_W als Achsenverhältnis, Ω_M als
  Amplitudenverhältnis). Dann kommen alle Zahlen wieder heraus, die Portgewichte wären aber 91,65 : 8,35 und widersprächen Konvention F. Eine
  Messgröße, die das von der Gewichts-Lesart trennt, gibt es im Bestand nicht; die Maske (ε = 0,6175 gegen ln γ_L = 0,6231) verschiebt sin²θ₂₃ nur um 0,0003.
- OP1 bis OP5 offen, kein Guard berührt. [Notiz](../notes/research/hilbert_shift_felder_2026_11_24/zwei_lesarten_h181/Ergebnis_H181_Zwei_Lesarten_des_M_Zustands.md).

### Portgewichte gegen Amplituden, der HC auf der Zustandskugel (26.11.2026, Runde r70, Erkundung k382, nicht blind)

Anlass war eine Zeichnung der Frames, die der Autor am 26.11.2026 angefragt hat. Dabei fiel auf, dass r69.4 für den Materie-Frame zwei Angaben nebeneinanderstellt, die nicht denselben Zustand beschreiben. Runde **v4.10.0-r70** stellt das richtig. Kein Test mit Kriterium, keine H-Nummer, kein Status eines offenen Problems geändert.

**Die Kugel der Feldzustände (r70.1).** Mit `b_S = (|E|² − |B|²)/(2u)`, `b_C = E·B/u` und `b_3 = |E×B|/u` gilt `b_S² + b_C² + b_3² = 1`. Jeder Feldzustand ist ein Punkt einer Halbkugel (b₃ ≥ 0), und die Zustandsscheibe der Konvention F ist ihr Schatten. b₃ ist der Anteil der Energie, der strömt. Ein Schub der Rapidität η quer zum Feld führt den Zustand E = B auf `b_C = sech 2η`, `b_3 = tanh 2η`. Die Frames liegen auf diesem Meridian:

| Frame | Höhe b_C | b₃ | Portgewichte | Winkel zwischen E und B |
|---|---|---|---|---|
| R Ruheframe | 1 | 0 | 1 : 0 | 0° |
| M Materie-Frame | 0,5363 = 1/γ_L | 0,8440 | 76,8 : 23,2 | 57,57° |
| P Lichtpunkt | 0 | 1 | 50 : 50 | 90° |
| T Dual-Frame | −0,5363 | 0,8440 | 23,2 : 76,8 | 122,43° |

Die Dualität D und die Zeitumkehr ϑ vertauschen M und T. Der Tausch J_B lässt alle vier Frames fest.

**Was der HC macht (r70.2).** Im Feld-Dublett ist der Kompensator C = ½(1 + σ_x), seine Achse ist b_C. Er ist die Messung entlang dieser Achse:
- Der Anteil im Kompensator-Port ist `p₊ = (1 + b_C)/2 = |E + B|²/(4u)`. Der HC sieht von einem Zustand nur die Höhe.
- Was er durchlässt, hat E′ = B′ = (E + B)/2 und liegt am Pol R. Der Rest liegt am Gegenpol.
- Behält man beide Ports und verwirft die Kohärenz, bleibt der Schatten auf der Achse (r27).
- Von R führen zwei Wege auf die Höhe von M: der Schub mit ε = artanh β_sym und die Dualitätsdrehung um α mit tan α = β_sym, gefolgt vom HC (r27.1(b), p₊ = cos²α = 0,7681). Der HC unterscheidet sie nicht.

„Ein Frame ist die Verteilung eines Zustands auf die zwei Ports“ heißt damit: Ein Frame ist eine Höhe auf der Achse des HC.

**Die zwei Rollen von x = β_sym² (r70.3, r70.4).** Für die Schwingung a·e^{iωt} + b·e^{−iωt} mit den Gewichten a² : b²:

| Lesart | b/a | Gewichte | Achsen der Ellipse | Winkel vom Pol |
|---|---|---|---|---|
| Konvention F: x ist das Verhältnis der Gewichte | β_sym = 0,5494 | 76,8 : 23,2 | e^{2ε} : 1 = 3,439 : 1 | 57,57° |
| k292, k297: x ist das Verhältnis der Amplituden | x = 0,3018 | 91,65 : 8,35 | γ_L : 1 = 1,865 : 1 | 33,59° |

Die zweite Zeile ist der Zustand nach einem Schub mit der Geschwindigkeit β_sym², nicht M. In r69.4 bleibt die Angabe der Portgewichte stehen; die Ellipse mit Achsenverhältnis γ_L gehört zur zweiten Zeile. γ_L = cosh 2ε ist beim Materie-Frame der Kehrwert der Höhe, nicht das Achsenverhältnis. Die Vermischung steht schon im Beweis von `thm:hc-quasiconformal`: Er nennt μ ein Verhältnis von Eigenwerten und setzt es dort ein, wo ein Amplitudenverhältnis hingehört. Der Satz hat einen Statusvermerk bekommen.

**Nachrechnung (r70.5, k382).** Neun Skripte setzen x für b/a ein: k292, k297, k298 (H132), k299, k301, k302 (H133), k303, k305 (H136), k350 (H159). Jedes lief unverändert und mit b/a = β_sym.

| Größe | b/a = x (wie notiert) | b/a = β_sym |
|---|---|---|
| Anteil des kleineren Teils an der Norm (k297) | 8,35 % | 23,19 % |
| Winkel auf der Sphäre aus k292 | 33,6° | 57,57° |
| λ_B/λ_A (k297) | 120,5 | 10,98 |
| m_H²/(η f²) (k297) | 0,729 | 2,415 |
| m_s²/m_H² (k297) | 0,00923·η | 0,03058·η |
| m₋/m₊ bei g_L = g_R (H132) | 0,3018 | 0,5494 |
| ρ in Fassung S mit 1 + ξ = 1 + μ² (k299) | 0,9165 | 0,7681 |
| T = 1/cos² 2θ gegen das Fenster 5/3 bis 3 (k301) | 1,441, darunter | 3,477, darüber |
| κ = 1/cos 2θ gegen das Ziel 1,2039 (k303) | 1,2004 (−0,29 %) | γ_L = 1,8647 (+55 %) |

- **Kein Urteil kippt.** H132, H133, H136 und H159 ruhen auf Struktur, die nicht am Wert von μ hängt.
- Mit b/a = β_sym ist der Winkel aus k292 derselbe wie der von M auf der Kugel und wie 2α aus r66. Die Zahl, die k292 als „nur ausgerechnet, keine Zuordnung“ führte, ist in dieser Lesart die Lage des Materie-Frames.
- **Der Zahlentreffer κ = (γ_L + 1/γ_L)/2 aus k303 gibt es nur für b/a = x.** Mit b/a = β_sym wird derselbe Ausdruck zu γ_L, und kein Kandidat der Liste liegt innerhalb von 1 % am Ziel. Ob der Treffer Zufall ist, wie k303 schon zuließ, oder ein Hinweis darauf, dass der Zustand der zweiten Zeile eine eigene Bedeutung hat, ist nicht entschieden.

**Offen.** (1) Die Sektorregel (Materie heißt Re s > 0, also b_S > 0) benutzt die andere Achse der Scheibe als der HC; beide gehen durch eine Dualitätsdrehung um 45° ineinander über. Welche gemeint ist, sagt Konvention F nur über die Worte „compensator port“. (2) k297 und k350 nennen den Tausch a ↔ b „Tausch J“. Liest man die zwei Kreisanteile als Ports, dann ist ein Tausch der Ports in Konvention F die Abbildung D oder ϑ, und die Involution des HC lässt beide Anteile fest. Ergebnis 1 von H159 („das Bild von C ist die Menge |a| = |b|“) gilt deshalb für den Projektor aus dem Tausch a ↔ b, nicht für den HC des Dubletts, dessen Bild R ist.

Werkzeuge: Python mit sympy (exakt) und Wolfram Language unabhängig für die Identitäten und die geschlossenen Formen. Qiskit nicht eingesetzt (keine Schaltung), kein HDL/MMA-Vergleich. Die Wolfram-Gegenproben der neun Skripte selbst wurden nicht neu gerechnet. β_sym ist eingesetzt, OP1 bis OP5 bleiben offen.

Quelle: `notes/research/v4_10_0_r70_portgewichte_hc/` (README, Rundentext, k382, k382b mit Ausgaben) und `notes/research/frames_kugelbild_2026_11_26/` (Zeichnung in vier Teilbildern).

### Neue Namen für die Frames und die Lepton-Sektoren (26.11.2026, Runde r69, Konvention)

Entscheidung des Autors vom 26.11.2026. Runde **v4.10.0-r69** ist eine Konvention und kein Ergebnis: keine Rechnung, kein Test, kein Status geändert. Die Buchstaben M, T, P, R und die alten Namen bleiben gültig; ältere Runden und veröffentlichte Fassungen werden nicht umbenannt.

| Buchstabe | bisher | ab r69 | was der Name sagt |
|---|---|---|---|
| R | Referenz- bzw. Bezugsframe | **Ruheframe** (rest frame) | reiner Dublettzustand, Versatz 0; für ein nicht lichtartiges Feld der Bezug mit E ∥ B |
| M | Materie-Frame | **Materie-Frame** | der Zustand von R, um ε = artanh β_sym geschoben (H164, r66) |
| T | Tachyon-Frame | **Dual-Frame** (dual frame) | Bild von M unter z ↦ iz, der elektromagnetischen Dualität (r07); Ports getauscht |
| P | Photon-Eigenframe | **Lichtpunkt** (light point) | Fixpunkt b = 0, lichtartig; ein Punkt der Zustandsscheibe, kein Beobachter-Frame |

- **Lepton-Sektoren (r69.2):** **Re-Sektor** (neutrale Leptonen, c = 0) und **Im-Sektor** (geladene Leptonen, c = 1). Nach H170 sind die beiden Terme Real- und Imaginärteil derselben Form G = −(s + iv)². Die Namen gelten nur für Leptonen und stehen als Lesart unter H99. Die Quarks behalten Up- und Down-Sektor, weil sie dieser Struktur nach H172 nicht folgen. Die zwei Ausgänge des Kompensators heißen Ports.
- **Warum nicht „bosonisch/fermionisch“ (r69.3):** Alle vier Frames sind Zustände desselben Felddubletts (E, B), eines Spin-1-Felds; ein Frame ist keine Teilchensorte. Die Lesart „M liest bosonisch, T fermionisch“ aus r17 ist nach r24 eine nicht begründbare Setzung. T11 benutzt die Wörter für die Ports. Beide Lepton-Sektoren bestehen aus Fermionen.
- **Was die Frames über den HC sind (r69.4, Lesart):** Ein Frame ist die Verteilung desselben Zustands auf die zwei Ports des Kompensators: R 1 : 0, M 1 : x, T x : 1, P 1 : 1 mit x = β_sym² = 0,301847. Im Materie-Frame liegen 76,8 % im Kompensatorport. Im Bild von k292 und k297 sind M und T Ellipsen mit Achsenverhältnis γ_L und entgegengesetztem Drehsinn. Dass R der Kreis und P der Grenzfall ist, folgt aus derselben Parametrisierung und ist nicht eigens gerechnet. Das ist die Stokes-Beschreibung der Polarisation, angewandt auf (E, B). Die Gleichsetzung mit Beobachtern von Materie, Licht und Tachyon bleibt Lesart; warum die Daten in M und nicht in T verglichen werden, ist nicht hergeleitet. **Berichtigt in r70:** Die Portgewichte stehen; die Ellipse mit Achsenverhältnis γ_L gehört zu einem anderen Zustand (Amplituden 1 : x, Gewichte 91,65 : 8,35). Mit den Gewichten der Konvention F hat die Ellipse die Achsen e^{2ε} : 1 = 3,439 : 1.
- **Grenzen:** Kein Guard berührt, OP1 bis OP5 offen. Die Lesarten zu H168 bis H170 stehen bisher nur in den Notizen, nicht in einer eigenen Runde.

Quelle: `notes/research/v4_10_0_r69_namenskonvention/` (README, Rundentext).

### Nachrechnung als Runde r68; drei Releases vorbereitet, nichts veröffentlicht (26.11.2026)

- **Runde v4.10.0-r68** hält die Nachrechnung k358 im Companion fest (Erkundung, kein Test): Empfindlichkeiten, Abstände zu den Messwerten des Bestands, H102 über γ_M, Maskenscans. Kein Urteil kippt; m_W ist die schärfste Stelle (2σ-Fenster 0,54907 ≤ β ≤ 0,54978). Kein Guard berührt, OP1 bis OP5 offen.
- **Layout:** Drei Tabellen und eine Formelzeile in r60, r62 und r67 passen jetzt auf die Seite; der Inhalt ist unverändert.
- **Physik-Ausgabe des Companion** (`qam/editions/`): neuer Abschnitt „Family symmetry, octonion copies and the Koide point on the tower“ (r60 bis r65) und Ergänzungen zu „One number and several translations“ (r64, r66, r67, r68). Katalog der Forschungsnotizen: elf neue Einträge (H149 bis H156, H162, Entscheidung r67, k358), zusammen 61.
- **Deutscher Preprint:** neuer Abschnitt 5.8 „Familiensymmetrie, Kopien und der Koide-Punkt“ (r60 bis r65, Tests getrennt von Erkundungen), Titelseite „Fassung 0.4.0“ ohne DOI.
- **Veröffentlicht am 26.11.2026 (Freigabe des Autors):** Companion v5.5.0 ([10.5281/zenodo.24563811](https://doi.org/10.5281/zenodo.24563811)), Physik-Artikel 1.1.0 ([10.5281/zenodo.24563808](https://doi.org/10.5281/zenodo.24563808)), Preprint 0.4.0 ([10.5281/zenodo.24563916](https://doi.org/10.5281/zenodo.24563916)); siehe „Versionen und Quellen“. Die Veröffentlichung schließt kein offenes Problem und keinen Guard.

### Die Zählregel ist jetzt Postulat; β_sym = 0,5494056410 ist die daraus berechnete Zahl (26.11.2026, Runde r67)

Der Autor hat am 26.11.2026 die Zählregel als **Postulat** angenommen, im selben Sinn wie die Frame-Gleichberechtigung: benannt, nicht hergeleitet. Runde **v4.10.0-r67** hält fest:

- **Zählpostulat r67.P:** (C1) Im Materie-Frame zählt jeder Spin j ≥ ½ mit Gewicht 2 (m = ±j). (C2) Die Fläche ist proportional zu √(j(j+1)). (C3) Der Frame T zählt nur j = ½, und ein solcher Punkt trägt ein Bit. Die Zuordnung der zwei Regeln zu M und T gehört zum Postulat.
- **Was daraus folgt (r67.1):** γ_L ist die eine Wurzel von Σ_{k≥1} 2^(1 − γ_L·√(k(k+2)/3)) = 1, also γ_L = 1,8646997646, **β_sym = 0,5494056410**, ε = 0,6175295849. Mit der Fläche j + ½ statt √(j(j+1)) gäbe dieselbe Regel exakt 1/√3.
- **Bezugswert (r67.2):** Ab r67 gilt dieser Wert. Die 0,5493482 in älteren Runden kommt aus gerundeten Eingaben und bleibt dort stehen. Unterschied 1,05·10⁻⁴ in β, 7·10⁻⁴ in γ_L⁵. Kein Urteil kippt: H96, die m_W-Beziehung, H98 und H102 rechnen schon mit dem ungerundeten Wert, und das Leptonfenster enthält beide.
- **Was das Postulat leistet und was nicht:** Es gibt jetzt eine Rechnung, die zeigt, woher die Zahl kommt. Es fehlt der Grund, warum die Zählung diese Form hat. Statt „zwei Literaturwerte“ steht „eine Regel mit drei benannten Teilen“. **OP1 bleibt offen**, jetzt in der Form „leite das Zählpostulat her“.
- **Nachrechnung aller abhängigen Stellen (k358, Erkundung, 26.11.):** Auf Frage des Autors sind alle Zahlen, die an β_sym, γ_L oder γ_M hängen, bei 0,5493, 0,5493482 und dem exakten Wert gerechnet (mpmath, Gegenprobe Wolfram). Kein Urteil kippt. Die schärfste Stelle ist m_W: 80,3590 → 80,3615 GeV, gegen PDG 2026 von −0,44σ auf −0,13σ; das 2σ-Fenster lässt nur β zwischen 0,54907 und 0,54978 zu, etwa sechs Schritte der Änderung nach jeder Seite. m_τ aus H102 hängt an γ_M und reagiert stark (d m_τ/d γ_M = 2396 MeV): gerundet 1777,055 MeV (+1,4σ), exakt 1777,134 MeV (+2,3σ); registriert ist der exakte Wert. Ω_M und sin²θ₁₂ bewegen sich um 0,01σ. Stark reagieren nur Kennzahlen ohne Datenvergleich: die Hopf-Lücke (Faktor 20) und γ_L⁵ (Faktor 6,6; +0,07 %). In der Maskenrechnung zu H46 springt die Trefferzahl von 120 auf 168 (Rasterwirkung), das Intervall für sin²θ₂₃ bleibt in [0,49; 0,50]; H134 ändert sich in der vierten Stelle. Tabelle: `notes/research/op1_herkunft_beta_sym_h165/Nachrechnung_k358_Empfindlichkeit.md`.
- H165 (siehe unten) steht mit in der Runde: Die Überlapp-Schließung erzwingt den Hopf-Wert.
- **Artikel nachgezogen (26.11., Repo-Quelle):** Der Physik-Artikel „One Object, Three Frames“ hat in Abschnitt 6 den neuen Unterabschnitt „The counting rule as a postulate, and the two-readout reading“ (Postulat, Gleichung für γ_L, Lesart aus r66, H165), dazu angepasste Sätze in Abstract, Einleitung, Abschnitt 9, Schluss und Anhang A (51 Seiten, lokal gebaut). Der deutsche Preprint nennt das Postulat in Abschnitt 5.4 (58 Seiten, Kopf „Entwurf nach Fassung 0.3.0“). Die Zenodo-Fassungen 1.0.0 und 0.3.0 sind unverändert.

### Bänder um einen festen Schritt gedreht: eine freie Neigung statt zehn freier Winkel (27.11.2026, Test H211, k424)

Test mit Vorab-Notiz zur Frage, was folgt, wenn jedes Band zum Vorgänger um einen Schritt weiter gedreht ist. Gerechnete Lesart: Die Normale des Bands k entsteht durch k-malige Drehung um eine feste Achse, Schritt 45° (ein Schritt der Achter-Uhr). Dann hängt der Winkel zweier Bänder nur vom Stufenabstand s ab: cos θ_s = cos²χ + sin²χ · cos(s·45°), mit der Neigung χ der Achse als einziger freier Größe (Wolfram exakt). Beide Zielwerte kommen in der Schar vor: Beim magischen Winkel χ = 54,74° entsteht arccos ⅓ = 70,53° exakt und zweimal (Stufenabstand 2 und 4), bei χ = 45° stehen ℝ und 𝕊 senkrecht. Ausgezeichnet ist aber keine der beiden Neigungen. Die Abstoßung aus H209 wählt χ* = 63,63° (Winkel 40,1° / 78,6° / 68,3° / 52,7°), und dieser Wert wandert je nach gesetztem Gewicht und Gesetz zwischen 63,6° und 71,1°. Der Test ist damit **widerlegt** (nicht blind, die Energie war vorab überschlagen). Nachträglich und ohne Wertung: Mit Schritt 72° statt 45° erreicht die Schraube exakt die freie Lage von fünf gleichen Bändern (Neigung 57,10°, Winkel 59,1° und 74,0°). Bilanz nach vier Runden (H192, H209, H210, H211): Die freie Größe ist vom Gesetz über das Gewicht und die Bandbreite in die Neigung der Achse gewandert und dabei auf eine Zahl geschrumpft. Kein Bezug zu Messdaten; OP1 bis OP5 bleiben offen. Fundstelle: `notes/research/hilbert_shift_felder_2026_11_24/baender_schritt_h211/`.

### Die Wiederholung legt kein Gewicht und keinen Winkel fest; Bilanz nach drei Runden (27.11.2026, Test H210, k423)

Test mit Vorab-Notiz in der Lesart „alle Bänder gleich lang, das Muster der Stufe mit Dimension d wiederholt sich 16/d-mal“. Nicht blind: Als reine Belegung ohne Phase gibt die Wiederholung nur die zwei schon gerechneten Fälle (Inhalt je Wiederholung: H192 gespiegelt, R ⟂ ℂ; Inhalt je Band: fünf gleiche Bänder), und die Wahl zwischen ihnen ist wieder eine Setzung. Ebenfalls nicht blind, aber neu: Trägt das Band ein Muster mit Phase, so wechselt es am Gegenpunkt das Vorzeichen um (−1)^m; die zwei Kreuzungen eines Paars heben sich auf, wenn die Summe der Wiederholungszahlen ungerade ist. Mit 16, 8, 4, 2, 1 betrifft das genau 𝕊: **𝕊 koppelt an kein anderes Band**, ein Oktant 𝕆 ⟂ 𝕊 folgt nicht (Wolfram exakt, numerisch 10⁻¹⁵). Der blinde Test für die vier übrigen Bänder ist **widerlegt**: Die Winkel im Energieminimum wandern zwischen Bandbreite 2° und 5° um bis zu 55° (Kriterium höchstens 3°), keiner liegt bei arccos ⅓. Es entscheidet die frei gesetzte Bandbreite, weil eine Welle ohne Mittelwert die Bänder anzieht, bis sich das Muster über die Überlappraute wegmittelt. Bei 2° ist das globale Minimum numerisch nicht gesichert (1 von 240 Starts); das Urteil hängt nicht daran. Bilanz nach drei Runden zur selben Voraussetzung (H192, H209, H210): Jede Runde hat eine freie Größe durch eine andere ersetzt (Gesetz, Gewicht, Breite); gesetzt ist in allen dreien, dass die Stufen auf einer gemeinsamen Sphäre liegen und ihre Lage einen Companion-Winkel tragen soll. Die Weggabelung liegt beim Autor: Bild als Anschauung behalten, eine Größe suchen, die Breite oder Gewicht festlegt (etwa die Zählregel), oder jede Stufe auf ihre eigene Sphäre legen. OP1 und OP4 bleiben offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/gewicht_wiederholung_h210/`.

### Ungleich lange Bänder: Verformung ja, Winkel nein (27.11.2026, Erkundung k422, nicht blind)

Erkundung, geometrisch vorab klar und deshalb nicht blind. Gesetzt: Länge des Bands ~ Dimension, also 1/16, 1/8, 1/4, 1/2, 1 des Großkreises für R, ℂ, ℍ, 𝕆, 𝕊. Solche Bänder sind Kleinkreise (Polwinkel 3,58°, 7,18°, 14,48°, 30°, 90°). Erstens müssen sie sich nicht kreuzen: nur Großkreise schneiden einander zwingend, und 𝕊 ist der einzige. Die Abstoßung aus H209 hat dann ihr Minimum 0 auf einer ganzen Schar von Lagen; kein Winkel zwischen den Bändern ist festgelegt, auch der Oktant nicht. Zweitens erzwingt die Regel „jedes Band liegt auf einem längsten Kreis“ jetzt eine Verformung, denn auf der runden Sphäre ist nur 𝕊 maximal. Die Grenzformen sind Stufen (an jedem Band wird die Fläche waagerecht; Höhe frei) und eine Perlenkette aus Kugeln mit Radius Dimension/16 (Fläche 341/256, Grenzwert 4/3; Volumen 4681/4096, Grenzwert 8/7). Zwischen beiden entscheidet erst eine Elastizität der Fläche, die nicht hergeleitet ist. Drittens die Lesart des Autors „gleich lang, aber wiederholt“: Alle Bänder bleiben Großkreise, das Gewicht ist die Windungszahl 16/d; die Winkelliste aus H192 bleibt, die Rollen sind gespiegelt (R ⟂ ℂ mit 89,54° statt 𝕆 ⟂ 𝕊). Zusammen mit k420 und H209: Gleich lange Bänder geben Winkel ohne Verformung, ungleich lange eine Verformung ohne Winkel. Wolfram-Gegenprobe k422b. Notiz und Bild: `notes/research/hilbert_shift_felder_2026_11_24/baender_ungleich_lang_k422/`.

### Spannungsgesetz der Bänder: 1/sin folgt aus dem Überlapp, der Oktant hängt am gesetzten Gewicht (27.11.2026, Test H209, k421)

Test mit Vorab-Notiz. Hergeleitet (nicht blind): Zwei Bänder endlicher Breite überlappen sich an jeder Kreuzung in einer Raute der Fläche a·b/sin θ (Wolfram exakt; auf der Sphäre bei halber Breite 2° auf 0,12 % für θ ≥ 30°). Kostet Überlapp Energie, so ist das Abstoßungsgesetz 1/sin und nicht 1/sin². Ist zusätzlich der Inhalt je Band erhalten, so sinkt die Kreuzenergie mit der Bandlänge: Jedes Band will möglichst lang sein, der Zug auf die Fläche geht nach außen (kein Einschnüren). Getestet: Trägt das Paargewicht, das aus der Cayley–Dickson-Schachtelung ℝ ⊂ ℂ ⊂ ℍ ⊂ 𝕆 ⊂ 𝕊 folgt (nur die gemeinsamen Komponenten zählen), den Oktant 𝕆 ⟂ 𝕊 aus H192? Nein, **widerlegt** für beide Normierungen: mit min(d_i, d_j) steht 𝕆–𝕊 bei 87,60°, mit √(d_min/d_max) bei 84,40° (Kriterium 90° ± 1°); ℂ–ℍ liegt bei 62,06° und 67,19° und trifft keinen benannten Winkel. Der Oktant aus H192 hängt also an der Setzung „Band = skalare Ladung der Größe Dimension“ und ist keine Folge der Geometrie. Keine Skala und keiner der Winkel θ, δ, β_sym kommen heraus; die Stärke des Zugs gegen die Elastizität der Fläche bleibt frei. Nachträglich und ohne Aussagekraft: unter min(d_i, d_j) liegen sechs von zehn Paaren innerhalb ±1° eines Zielwinkels (z. B. R–𝕆 = 57,65° gegen 57,569°); Zufallsquote mehrere Prozent, nicht vorab benannt. Die offene Wahl ist vom Gesetz zum Paargewicht gewandert. Python und Wolfram einig. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/spannungsgesetz_h209/`.

### Zwei Grafiken zu den Bändern auf der Sphäre; eine Verformung braucht ein Spannungsgesetz (27.11.2026, Erkundung k420, Entwurf)

Erkundung ohne Vorab-Notiz. Grafik 1 zeigt die fünf Bänder R, ℂ, ℍ, 𝕆, 𝕊 als Großkreise in den Lagen aus Test H192 (Gewicht = Dimension, Abstoßung 1/sin) und daneben die Spanne jedes Winkels über die vier Setzungen: 𝕊 liegt wie ein Äquator, 𝕆 und ℍ wie Meridiane (89,5° und 89,0° zu 𝕊, untereinander 70°); robust ist nur 𝕆 ⟂ 𝕊, die leichten Bänder wandern mit der Setzung (ℂ–ℍ 49° bis 59°, R–ℂ 36° bis 52°). Grafik 2 fragt, wie sich die Sphäre unter den Bändern verformt. Auf der runden Sphäre sind alle fünf Großkreise schon gleichzeitig maximal lang; die Regel „die Sphäre verformt sich, bis das Band wieder maximal lang ist“ erzwingt deshalb keine Verformung. Sie entsteht erst mit einem gesetzten Zug je Band (hier: Zug nach außen ~ Dimension, elastische Haut mit festem Volumen, Bandlagen fest, Stärke frei). Dann wird die Sphäre dreiachsig, mit der größten Beule an der Kreuzung von 𝕆 und 𝕊 (stabil für die geprüften Steifigkeiten) und Dellen von etwa einem Drittel der Beulenhöhe; getragen wird die Form fast nur von 𝕊 und 𝕆. Wolfram-Gegenprobe stimmt auf zehn Stellen. Eine Zahl entsteht nicht: Stärke und Vorzeichen des Zugs (außen ziehen oder einschnüren) sind frei. Bilder und Skripte: `notes/research/hilbert_shift_felder_2026_11_24/baender_grafiken_k420/`.

### Endzahlen-Suche mit strukturellen Bausteinen: kein Treffer bei passender Dichte (28.11.2026, Test H220, k433)

Zweite Endzahlen-Suche nach H219. Diesmal nur Bausteine des Modells: die Cayley–Dickson-Dimensionen 1, 2, 4, 8, 16, dazu 3, 7, ½, ⅔, die Casimir-Flächen √(j(j+1)) für j = ½ bis 2 und γ_L. Ziele sind nur sehr genau gemessene Zahlen: m_e/m_μ, m_μ/m_τ, sin²θ_W, α_em⁻¹, außerdem m_W/m_Z, das nicht blind ist (H15). Die Suchtiefe wurde vorab nach einer Dichte-Regel festgelegt: höchstens die Hälfte der Zufallskontrollen darf getroffen werden. Das ergab Größe 4 (2090 Werte). **Befund: widerlegt.** Bis zu dieser Tiefe trifft kein Ziel. Nachträglich: Der erste Treffer für m_μ/m_τ ist 1/(16 + √(⅔)) bei Größe 5 (+0,35σ); dort werden aber auch 13 % der Kontrollen getroffen, er ist also nicht signifikant. sin²θ_W und m_W/m_Z werden erst bei Größe 6 getroffen, wo fast jede Zahl getroffen wird. Für m_e/m_μ und α_em⁻¹ gibt es bis Größe 8 keinen Treffer. Alle Treffer sind angepasst. Zusammen mit H219 folgt: Eine reine Endzahlen-Suche liefert im Rahmen nichts über den Zufall hinaus. Python und Wolfram einig. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/endzahlen_struktur_h220/`.

### Nur Endzahlen vorgeben: Die Bausteine des Rahmens treffen nicht besser als der Zufall (28.11.2026, Test H219, k432)

Frage des Autors: „was passiert wenn man weniger vorgibt sondern nur sagt welche endzahlen man haben will?“ Durchsucht wurden alle Ausdrücke bis zur Größe 9 (5,78 Millionen verschiedene Werte). Blätter waren 1, 2, 3, π und ln 2, als Operationen √, x², 1/x, 2^(−x) und die Grundrechenarten. Ziele waren der feste Katalog aus k235 (16 Messgrößen) sowie β_sym und m_e/m_μ. Je Ziel wurden 1000 Zufallsziele mit gleich breitem Fenster verglichen. **Befund: widerlegt.** Jedes Ziel außer m_e/m_μ wird getroffen, aber kein früher als die Zufallsziele: Kein p liegt unter 0,05, die Bonferroni-Schwelle ist 0,0028. β_sym braucht 6 Bausteine, z. B. 1/π + (ln 2)⁴ = 0,54914; die Kontrollen brauchen im Median 5. Gemeinsame Formeln f(n) für Familien (Leptonen, CKM, PMNS) treffen in keinem Fall; bei Zufallsfamilien gelingt das in etwa 10 % der Fälle. Am auffälligsten ist sin²θ_W ≈ 1/(3 ln 2)² = 0,231263, das ist −0,7σ, aber p = 0,22. Alle Treffer sind angepasst. Ohne vorgegebene Struktur entsteht also kein Befund. Python und Wolfram einig (Aufzählung bis Größe 5 unabhängig gleich). Notiz: `notes/research/hilbert_shift_felder_2026_11_24/endzahlen_suche_h219/`.

### Folgetests zur Stabilität: Umkehrschleifen, Flächenvarianten, χ und Λ (28.11.2026, Tests H216–H218, k429–k431)

Der Autor wollte nach H215 drei Folgetests („alles drei“), jeder mit eigener Vorab-Notiz. **H216 (Umkehrschleifen):** Umkehrschleifen sind die Umkehrungen der neun Operationen; anziehend dort heißt abstoßend in der Vorwärtsklasse. Keine Umkehrschleife trifft β_sym exakt; der kleinste Rest ist 8,5·10⁻⁶. Formal erfüllt H216 das Kriterium „trägt teilweise“: 240 Wörter im Fenster, nur 0,7 % der Kontrollen haben so viele. Nachträglich zeigte sich, dass 182 davon nur Abwandlungen von E sind, mit dessen bekanntem Fixpunkt 0,5493155 (1,6·10⁻⁴ neben β_sym). Ohne sie ist β_sym unauffällig (59 Wörter, 33 % der Kontrollen haben mehr). **H217 (Flächenvarianten):** Casimir √(j(j+1)) mit β = 0,549406, j + ½ mit β = 1/√3 und j mit β = 0,475704 traten in derselben Suche an. **Nicht trennscharf:** Nur j + ½ hat exakte Treffer (18 vorwärts, 88 umkehr), weil γ = 2 eine geschlossene Form ergibt; das war vorab angekündigt. Die Suche bevorzugt geschlossene Formen und wählt die Casimir-Fläche nicht. **H218 (χ und Λ):** Für keine der beiden Größen lässt sich eine Schleife oder ein Zielwert ohne neue Setzung herleiten. Die einzigen anziehenden Schleifen im Bestand hängen an Setzungen: für χ das Minimum der Bandenergie mit gesetztem Paargewicht (H211), für Λ der Kaskaden-Attraktor mit gewähltem ε = 3 (H124). Alle übrigen Zielwerte führen auf β_sym zurück (1/γ_L, 1 − β²) oder sind bloße algebraische Werte. Ein Test entfällt deshalb. Wolfram bestätigt die geschlossenen Formen symbolisch. OP1 bleibt offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/stabilitaet_folgetests_h216_h218/`.

### Keine einfache Schleife des Rahmens zieht β_sym an (28.11.2026, Test H215, k428)

Letzter Punkt des Coprozessor-Plans. Der Autor wählte für den Stabilitätstest die Rückwärtssuche. Stabil ist ein Wert nur gegenüber einer Schleife x ↦ f(x). Gesucht wurden deshalb kurze Verkettungen (Länge 1 bis 5, 66 429 Schleifen) aus neun Operationen des Rahmens: HC-Schleife, Quadrat und Wurzel, Komplement, Boost-Addition und halbe Rapidität, Bloch-Länge 1/γ, Doppelwinkel und das 1-Bit-Gewicht 2^(1−γ). Gezählt wurden die Schleifen mit β_sym als anziehendem Fixpunkt. **Befund: widerlegt.** Keine Schleife trifft β_sym exakt; der kleinste Rest ist 1,9·10⁻⁵. Im 2σ-Fenster aus k358 liegen nur drei Schleifen, und 89,5 % von 2000 Zufallswerten haben mindestens so viele (Median 7). Algebraische Werte wie ½ (530 Schleifen, Fixpunkt der HC-Schleife) werden reichlich angezogen, β_sym nicht. Nachträglich: Die Nähe 2^(1−γ_L) ≈ β_sym (k396) heißt, dass β_sym fast ein **abstoßender** Fixpunkt des 1-Bit-Gewichts ist (Fixpunkt 0,5493155, Ableitung −1,72). Für χ und Λ gibt es kein Ziel: χ ist frei (H211), und Λ hat keine Skala (k251). Sie wurden deshalb nicht getestet. Stabilität erklärt β_sym also nicht, und OP1 bleibt beim Postulat der Zählregel. Python und Wolfram einig (Länge ≤ 3 unabhängig neu gezählt). Notiz: `notes/research/hilbert_shift_felder_2026_11_24/stabilitaet_rueckwaerts_h215/`.

### Polmassen sind das Schema des Rahmens; der Versatz-Abstand bleibt 1,78σ (27.11.2026, Test H214, k427)

Autor: „dann nimm das massenschema“. H213 hatte gezeigt, dass laufende Lepton-Massen bei M_Z den Abstand zwischen Neutrino- und Lepton-Versatz auf 1,22σ verkleinern würden. **Befund: Diese Lesart ist im Rahmen unzulässig.** Der Versatz x ist nur dort definiert, wo die Form des Rahmens gilt, also K = ⅔ mit Amplitude √2. Das erfüllen die Polmassen (K auf −0,4σ) und gleichwertig die laufenden Massen je an ihrer eigenen Skala (−1,3σ, x um nur 0,002σ verschoben). Laufende Massen an einer gemeinsamen Skala verfehlen K um 110σ (M_Z) bis 229σ (m_τ, 2 GeV), wie schon H154 fand. Eine Rückwärtssuche zeigt: x = x_ν bräuchte ein um 22,6 % anderes Verhältnis m_e/m_μ, 441-mal mehr, als jedes zulässige Schema verschiebt. Auf der Neutrino-Seite ist R praktisch schemafest (Δx_ν unter 0,001σ), der gleichartige Vergleich verlangt also physikalische Massen auf beiden Seiten. Nachträglich: Die Verbesserung in H213c kam allein aus dem Bruch von K = ⅔. **Urteil: trägt.** Der Abstand bleibt 1,78σ und hängt jetzt nur noch an den Neutrino-Daten: R muss auf 0,0308 rücken, wenn der gemeinsame Versatz gilt (JUNO). Teil a nicht blind (H154), b–d blind. Python + Wolfram einig.

### Kein echter Abstand zwischen Neutrino- und Lepton-Versatz: die „4,2σ“ waren ein Fehler im Nenner (27.11.2026, Test H213, k426)

Fortsetzung des Mischungs-Strangs (Autor: Strang wieder aktiv). H207 hatte als Rest-Spannung einen Abstand von 4,2σ zwischen dem Versatz x_ν = 0,0434, den das Neutrino-Massenverhältnis R = Δm²₂₁/Δm²₃₁ verlangt, und dem Lepton-Versatz x_lepton = 0,0396 aus m_e, m_μ, m_τ genannt. **Befund: Der Nenner war falsch.** H207 teilte durch σ = 0,00091, die Anpassungs-Unsicherheit des gemeinsamen Vier-Größen-Fits aus H175. x_ν kommt aber allein aus R und hat σ = 0,00213 (so schon H168d). Richtig ist der Abstand **1,78σ**; ein Monte Carlo mit 10⁶ Ziehungen gibt 1,79σ. Mit laufenden Lepton-Massen bei M_Z statt Polmassen rückt x_lepton auf 0,0408 und der Abstand auf 1,22σ; welches Schema der Rahmen meint, ist offen (Koide gilt für Polmassen). Die invertierte Ordnung bietet keinen näheren Zweig (Versatz 0,005, −16σ). **Urteil: trägt** — ein gemeinsamer Versatz für beide Sektoren (H168) ist mit den Daten verträglich. Die H207-Aussage zur Rest-Spannung gilt damit als berichtigt (H207 selbst bleibt stehen); die übrigen H207-Befunde sind nicht berührt. JUNO kann über σ(R) prüfen, ob R auf R(π/6 − x_lepton) = 0,0308 rückt. Teil a nicht blind (aus H168 absehbar), Teile b–d blind. Python + Wolfram einig.

### sin²θ₁₂ handelt gegen die maximale CP-Verletzung — keine starre Vorhersage, aber eine testbare Korrelation (27.11.2026, Test H208, k418)

Fortsetzung des Winkel-Strangs (Autor „mach das" — θ₁₂/TM1-Problem). Frage: Senkt eine struktur-erhaltende Deformation sin²θ₁₂ von 0,3195 (+2,5σ) auf die gemessenen 0,3036, ohne θ₁₃, Massen-Erhaltung und maximale CP-Verletzung zu brechen? **Befund: teilweise.** Die feste Spalte v₀ = (1,0,1)/√2 ist exakt Eigenvektor der neutralen Form N̂ für **jedes** b, c (Wolfram: Eigenwert λ = 1+c, b-unabhängig), also |U_e1|² = ⅔ (TM1-Spalte) strukturell fest; die TM1-Formel sin²θ₁₂ = (1−3 s₁₃)/(3(1−s₁₃)) = 0,318 folgt exakt. sin²θ₁₂ ist aber **nicht starr gepinnt:** ein erlaubter, nicht hergeleiteter Zusatzterm (symmetrisch A-gerade, S+d) senkt bei erhaltenen Massen (Koide ρ=1) **und** maximaler CP-Verletzung auf **0,3155 (+1,9σ)** — besser, aber nicht auf den Zentralwert. Tiefer geht nur **gegen die maximale CP-Verletzung:** der massenerhaltende θ₁₂-Boden springt von 0,234 (bei |sin δ|≈0,65) auf 0,3155, sobald |sin δ| ≳ 0,8 verlangt wird (voller 8-dim Richtungs-Scan, 290 Kandidaten). Die Daten (0,3036) bräuchten |U_e1|² = 0,681 statt ⅔, was die Ein-Feld-Form bricht. **Neue, scharfe Vorhersage als Korrelation:** entweder sin²θ₁₂ ≳ 0,315 (+1,9σ) **und** maximale CP-Verletzung, **oder** zentrales sin²θ₁₂ **und** submaximale CP — JUNO (sin²θ₁₂ auf ~0,0005) und DUNE/T2K (δ_CP) prüfen die Weggabel gemeinsam; fällt sin²θ₁₂ zentral auf 0,3036 **und** δ_CP maximal, ist das Schema widerlegt. Vierte Runde „teilweise" am Strang; die offene Wahl ist jetzt eine physikalische Weggabel, keine Rechenlücke. Teilweise nicht blind (K₂→0,319 aus H206); die θ₁₂↔CP-Korrelation ist nachträglich, nicht vorab vermutet. Python (numpy), Wolfram exakt. OP4 bleibt offen. [Notiz](../notes/research/hilbert_shift_felder_2026_11_24/theta12_tm1_h208/Ergebnis_H208_Theta12_TM1.md).

### Die H168-Spannung war ein Richtungs-Artefakt (27.11.2026, Test H207, k417)

Fortsetzung des Winkel-Strangs (Autor „mach das und merge und push"): die Stärke / H168-Spannung. **Befund: die von H176 berichtete 5,7σ-Spannung war weitgehend ein Artefakt der angepassten Richtung.** Mit der massenerhaltenden Struktur-Richtung K₂ (H206) fällt der gemeinsame Versatz x (Neutrino-Spektrum **und** Stärke κ = tan x), der θ₁₃ trifft, auf **x\* = 0,0409** — nur **1,5σ** vom Lepton-Versatz x_lepton = 0,039577 (σ_x = 0,00091), gegen 5,7σ mit der Halbierenden (H176). Der **reine H168-Versatz** (x = x_lepton überall, **null** freie Parameter) gibt dann: sin²θ₁₃ = 0,0216 (−1,5σ) ✓, sin²θ₂₃ = 0,494 (+1,4σ) ✓, sin δ_CP ≈ 1 ✓, nur **sin²θ₁₂ = 0,320 (+2,5σ)** ✗ (TM1-Problem). Die Stärke ist also **kein wild freier Parameter**, sondern (fast) der gemeinsame Versatz; θ₁₃, θ₂₃, δ_CP sind mit null Parametern innerhalb ~1,5σ vorhergesagt. **Rest-Spannung verschoben, nicht beseitigt:** das Neutrino-Spektrum braucht für R den Versatz x_ν = 0,0434, die geladenen Leptonen geben x_lepton = 0,0396 — Differenz **4,2σ** (unabhängig von der Mischung). H207 verschiebt die offene Stelle von der Mischung (gelöst) auf die beiden Sektor-Versätze (R vs. Masse) **und** auf sin²θ₁₂ (TM1). Teilweise nicht blind. Python (numpy).

### Die Richtung in der Ebene ⊥ v₀ ist erzwungen (K₂), löst aber θ₁₂ nicht (27.11.2026, Test H206, k416)

Fortsetzung des Winkel-Strangs (Autor „weiter und push"). Nach H205 (Ebene ⊥ v₀ fest): welche Richtung **in** der Ebene ist strukturell erzwungen? **Befund: eindeutig K₂ (massenerhaltend), aber θ₁₂ bleibt ungelöst.** Parametrisiert man die Korrektur als D(ψ) = cos ψ·K₁ + sin ψ·K₂, so verschwindet die Massen-Eigenwert-Verschiebung erster Ordnung **genau** für K₂: in der zirkulanten Eigenbasis (T-Eigenwerte 1, ω, ω²) ist diag(K₂) = {0,0,0}, diag(K₁) = {0, −1/√3, +1/√3} ≠ 0 (Wolfram exakt), also erzwingt cos ψ·diag(K₁) = 0 ⇒ ψ = 90° eindeutig. Zusammen mit H205 ist die θ₁₃-**Richtung damit vollständig strukturell bestimmt** (nur Stärke und Vorzeichen frei). **Vorhersage der Struktur-Richtung K₂:** θ₂₃ = 45° und |sin δ_CP| = 1 in erster Ordnung (bei der physikalischen Stärke driften sie nur zweiter Ordnung auf sin²θ₂₃ = 0,494, sin δ = 0,9998) — also nahezu maximales θ₂₃ und maximale CP-Verletzung; θ₁₃ wird über die Stärke getroffen. **Aber:** sin²θ₁₂ = 0,320 bleibt zu hoch (+2,5σ, TM1-Problem); die Massen-Erhaltung (Koide ρ = 1,0) bleibt. Die in H176 angepasste Halbierende (K₁+K₂)/√2 ist **nicht** massenerhaltend (Koide ρ → 0,985), senkt sin²θ₁₂ auf 0,298 (trifft), bricht dafür θ₂₃ und vor allem |sin δ_CP| (→ 0,964) — ein an die Daten gepasster, nicht-struktureller Zusatz. **Bilanz:** die θ₁₃-Richtung ist jetzt vollständig hergeleitet (H205 + H206), mit maximalem θ₂₃/CP als Vorhersage; offen bleiben die Stärke (H168-Spannung, 5,7σ) und sin²θ₁₂ (TM1-Problem, strukturell nur durch Aufgabe der Massen-Erhaltung senkbar). Teilweise nicht blind (K₂ als θ₁₃-/massenerhaltende Richtung aus k372 bekannt; neu: Eindeutigkeit, Parameterfreiheit, Gegenüberstellung). Python (numpy), Wolfram exakt.

### Die θ₁₃-Korrekturrichtung ist strukturell erzwungen (27.11.2026, Test H205, k415)

Vom Autor gewählter Wechsel zum Mischungsstrang („erstmal die winkel"; Quarkmassen ruhen). Frage: Ist die in k373 beobachtete Geometrie der θ₁₃-Korrektur — Achsen der A-ungeraden (Ladungs-)Generatoren K₁, K₂ senkrecht zur festen Baum-Spalte v₀ = (1,0,1)/√2, und (K₁+K₂)/√2 als 45°-Halbierende der beiden übrigen Baum-Richtungen — exakt und strukturell erzwungen oder Zufall? **Befund: erzwungen, exakt (kein Zufall).** Drei exakte Identitäten (numpy + Wolfram einig): (1) v₀ = (1,0,1)/√2 ist Eigenvektor der neutralen Form N̂ für **jedes** b, c (Eigenwert 1+c; die mittlere Zeile hebt den b-Term weg) — die feste Spalte, **unabhängig vom Baumwert δ_ν**. (2) Die Achsen a₁ = (0,1,0), a₂ = (−1,0,1)/√2 der A-ungeraden antisymmetrischen Generatoren sind exakt orthogonal zu v₀ und spannen (Rang 2) genau die Ebene senkrecht zu v₀ auf — die Rotationen, die v₀ kippen und θ₁₃ öffnen. (3) (K₁+K₂)/√2 halbiert die beiden übrigen Baum-Richtungen u₊ = (0,1,0), u₋ = (1,0,−1)/√2 exakt (45°). Die ℤ₂-Symmetrie A aus k262 zeichnet also die Ebene ⊥ v₀ aus; die k373-Beobachtung ist strukturell, keine Koinzidenz. **Ehrliche Einordnung:** Hergeleitet ist die **Richtungsklasse** der θ₁₃-Korrektur im Ladungssektor (Ebene ⊥ v₀) samt der 45°-ausgezeichneten Kombination. Frei bleiben Stärke (tan x), Vorzeichen und der Winkel innerhalb der Ebene; die H168-Spannung bleibt offen. **Kein Datensieg:** nach H175 verlangen die Daten den Ladungssektor nicht (erlaubter Term-Raum 5-dim) — es ist eine strukturelle, keine Daten-Auszeichnung. Teilweise nicht blind (dass es ≈ 45°/orthogonal ist, war aus k373 bekannt; neu ist die Exaktheit und der Strukturgrund). Python (numpy), Wolfram exakt.

### Keine einzelne Elter-F₄-Darstellung bindet D/B (27.11.2026, Test H204, k414)

Vom Autor gewählte Weggabel nach H203 („Elter-F4-Darstellung prüfen"): Sind B (ladungsgerades l_k²) und D (ladungsungerades l_k²) zwei Zweige **einer** höheren F₄-Darstellung, deren Verzweigung D/B festlegt? **Befund nein.** (A) Die unter der Ladung kovariante l_k²-Operatoralgebra auf dem 36-dim Farbblock ist exakt **2-dimensional** ({1, iL_U} mit (iL_U)² = 1; Wolfram: L_U² = −1) mit genau **zwei** minimalen Idempotenten P_up = ½(1+iL_U) und P_dn = ½(1−iL_U) (Spur je 18, orthogonal, vollständig). Eine **einzelne** irreduzible Komponente erzwingt D/B nur in der diskreten Menge {0 (ladungsblind), +1 (chiral P_up), −1 (P_dn), ∞ (J-Form, B=0)}; ein allgemeiner Operator braucht **zwei** Koeffizienten (b_up, b_down). (B) B tritt zuerst bei Feldgrad **5** auf, D bei Grad **4** — eine irreduzible F₄-Darstellung lebt in **einem** Tensorgrad (Symⁿ des 26), also kann keine einzelne F₄-Irrep B (Sym⁵) und D (Sym⁴) zugleich tragen. (C) Der scharfe Datenwert D/B = 1,0085 ± 0,0010 liegt **8,5σ** vom nächsten diskreten Wert (+1) entfernt ⇒ eine zweite, unabhängige Komponente ist nötig. D/B ist eine **freie relative Normierung** zwischen zwei Invarianten verschiedenen Grades, kein Clebsch–Gordan-Verhältnis. Das bestätigt H202 (Rang 4) und **schließt die Elter-Route**. Damit fixiert nichts die vier Quark-Kopplungen: weder Grad (H201), Symmetrie (H197), Lauf (H199), Holomorphie (H200), minimale Invariant-Zahl (H202), Lepton-Sektor (H203) noch Elter-F₄-Darstellung (H204). Teilweise nicht blind (die Grad-Trennung war aus H201 bekannt; neu ist die Branching-Lesart und der Abgleich mit den diskreten Werten). Python (numpy/sympy), Wolfram exakt.

### Der Lepton-Sektor bindet die Quark-Kopplungen nicht (27.11.2026, Test H203, k413)

Vom Autor gewählte neue Eingabe nach H202 („An Lepton-Sektor / δ koppeln"): Binden die Lepton-Massen und δ die freien Quark-Kopplungen? In der Lesart „ein Vakuum, Sektoren schwingen" (H183/H184) sind Lepton- (farblos) und Quarkmassen (Farbe) Krümmungen desselben Potentials um W₀. **Befund nein.** (A) Kontrolle (reproduziert H184, Wolfram exakt): ein F₄-invariantes Potential, das W₀ stationär macht (bindet die Leptonen als drei massive farblose Moden), gibt für **jede** Farbmode Frequenz 0 — die Stationarität, die die Leptonen festlegt, macht die Quarks masselos (Regel: Farbfrequenz der Mode (i,j) = 2(v′(l_i)−v′(l_j))/(l_i−l_j), null bei stationärem Vakuum). (B) Blindheit: von den 13 Spur-Invarianten gibt es **7 Kopplungsrichtungen**, die den farblosen Lepton-Sektor (zweite Variation **und** Gradient) exakt unberührt lassen und dennoch die Quark-(Farb-)Frequenzen ändern (z. B. W-vs-W_U-antisymmetrische Kombinationen). **Der Lepton-Sektor ist blind gegen die Quark-Kopplungen.** Die Quarkmassen messen die Brechung F₄ → SU(3)_c durch die Wahl von U, nicht das Leptonvakuum; δ (das Vakuum) ist geteilt und steckt schon in den l_k, legt aber die vier Kopplungsstärken (A, B, C, D) nicht fest. Damit ist die Lepton-Kopplung **nicht** die gesuchte bindende Eingabe; D/B bleibt frei. (Grenze: reelle Feld-Ebene, ein Quarktyp; die Up/Down-Spaltung bräuchte H₃(ℂ⊗𝕆), erübrigt sich aber für diese Route.) Python (numpy), Wolfram exakt.

### Der ~0,9-%-Rest ist frei — Abschluss des chiralen Strangs (27.11.2026, Test H202, k412)

Schritt (2) nach H201: Folgt D/B = 1,0085 aus den Strukturkoeffizienten, oder ist der ~0,9-%-Rest (D/B − 1) ein freier Eingabewert? Die Abbildung von acht Invariant-Kopplungen (gerade F4-Invarianten Grad 3–6, ungerade H186-Formen Grad 4) auf die vier Massenkoeffizienten (A, B, C, D) hat **Rang 4** (numpy und Wolfram einig; gerade Kopplungen → nur (A,B), ungerade → nur (C,D), Blöcke 2 + 2). Alle vier Koeffizienten sind unabhängig, also auch D/B. Der Basis-Test bestätigt: jede Invariant-Basis mit ≤ 3 Kopplungen ist verworfen (bestes χ² = 8 312), erst 4 Kopplungen treffen die Massen (χ² = 7,91); minimal nötig sind 2 gerade (für A, B) + 2 ungerade (für C, D) = so viele Kopplungen wie Koeffizienten. **Befund: D/B ist frei.** Damit ist der Strang abgeschlossen: weder Grad (H201), Symmetrie (H197), Laufeffekt (H199), globale Holomorphie (H200) noch minimale Invariant-Zahl (H202) legen D/B fest. Alle Bausteine sind identifiziert (Nenner (l_i+l_j)² aus H195; Funktionsform l_k, l_k² und Zuordnung B gesetzt; Up/Down = Ladungsvorzeichen, H196; P_up = Chiralität, H198), aber die vier Kopplungen sind Eingaben. In diesem Rahmen (F4 + Ladung + dieses Vakuum + diese Invarianten) ist die Quark-Massenhierarchie **nicht herleitbar**; ein nächster Schritt braucht eine neue Eingabe (Kopplung an den Lepton-Sektor / ein Elter-Objekt der F4-Darstellung / den Strang ruhen lassen) — dem Autor als Weggabelung vorgelegt. Python (numpy), Wolfram exakt.

### Die „Grad-Selektion" ist kein Prinzip — D ≈ B ist gradübergreifend (27.11.2026, Test H201, k411)

Prüft die aus H200 abgelesene Grad-Selektion („nur der höchste l_k-Grad koppelt chiral"). Die vier Massenkoeffizienten nach Feldgrad zerlegt (sympy und Wolfram exakt einig): das **ladungsgerade** l_k² (B) erscheint erst bei Feldgrad 5, das **ladungsungerade** l_k² (D) schon bei Grad 4; der lineare l_k-Term hat einen geraden Anteil (A, Grad 3) und einen ungeraden (C, Grad ≤ 4). Ein chiraler Term (P_up) verlangt gleiche gerade und ungerade Anteile *desselben* Operators, also B und D aus **einem** Grad — sie kommen aber aus **verschiedenen** Graden (5 bzw. 4). Damit ist „Top-Grad = chiral" **keine Grad-Ordnung**; D ≈ B ist eine Gleichsetzung über die Grade hinweg. Der Fit bestätigt es: das saubere Grad-Selektions-Modell (linearer Term blind C = 0, l_k²-Term chiral D = B, 2 Param) ist mit χ² = 11 206 (dof 4) verworfen, weil **C 91σ von 0 entfernt** ist (C/A = −2,056) — der lineare Term ist stark ladungsgespalten, weder blind noch chiral. **Befund nein:** die Quintik-Chiralität (D ≈ B) ist eine isolierte Zahlen-Koinzidenz zwischen einer Grad-4-ungeraden und einer Grad-5-geraden Kopplung, kein ordnendes Prinzip. Das stellt den nächsten Schritt scharf: der ~0,9-%-Rest D/B − 1 = +0,0085 ist der Versatz zwischen diesen zwei Kopplungen. (Nachträglich, kein Test: C/A ≈ −2, a_up/a_down ≈ −1/3 — Beobachtungen für später.) Python (sympy, numpy), Wolfram exakt.

### Chiralität ist nicht global und nicht exakt — gradselektiv (27.11.2026, Test H200, k410)

Direkte Fortsetzung von H198/H199: kann die Chiralität der Ladung (P_up) ein **Strukturprinzip der Feldgleichung** sein, d. h. ist die Feldgleichung holomorph unter der Ladung? Drei Modelle am Quarkdatensatz (6 Massen, Zuordnung B, Nenner (l_i+l_j)²), numpy und Wolfram exakt einig. **Global holomorph: nein.** Wird der ganze Massenzähler chiral (aus P_up gebaut), verschwindet für Down (s = −1) *jeder* Term — linear wie quadratisch (operatorweise exakt: P_up auf dem Down-Raum ist 0) —, die Down-Quarks wären masselos (χ² = 4,5·10⁴, 77–181σ daneben). Verworfen. **Gradselektiv (nur die Quintik chiral): trifft das Muster, aber nur näherungsweise.** Strikt D = B (Down nur linear, Up linear + quadratisch) gibt b_down = 0 wie beobachtet, wird aber quantitativ bei ~9σ verworfen: χ² = 320,7 (dof 3, p = 0) gegen χ² = 7,91 des freien 4-Param-Fits. Die Daten verlangen D/B = 1,0085; der ~0,9-%-Rest liegt über dem RG-Budget 0,4 % aus H199. **Fazit (teilweise):** Chiralität ist **dominant, approximativ und gradselektiv** — kein globales Prinzip. Zwei geschärfte offene Punkte: (1) warum koppelt gerade der Grad-5-Term (l_k²) chiral, während der lineare Term ladungsblind bleibt; (2) woher kommt der ~0,9-%-ladungsblinde Beimischungsanteil, den weder exakte Chiralität noch der RG-Lauf liefern. Der chirale Baustein ist damit charakterisiert, aber nicht aus einem Prinzip erzwungen; die Quark-Massenquelle bleibt offen. Python (numpy, scipy), Wolfram exakt.

### „Down linear" ist die Chiralität der Ladung — kein Laufeffekt (27.11.2026, Tests H198/H199, k408/k409)

Nach H197 („keine Symmetrie erzwingt D = B; nötig ist eine neue Eingabe") beide vom Autor gewünschten Richtungen geprüft. **1a (H198): P_up ist eine bekannte Projektgröße.** Exakt (‖Diff‖ = 0): der Up-Typ-Projektor ist **P_up = ½(1 + i·L_U)**, wobei L_U die Linksmultiplikation mit der Ladungseinheit U = e₇ ist (aus Q₀ = ½ + (i/6)L_U, H182). Das ist der Projektor auf den +i-Eigenraum von L_U, also auf **eine Chiralität der Ladungs-U(1)** (Spur 18 von 36, der Up-Typ-Raum; (iL_U)² = 1, P_up² = P_up — Wolfram exakt). Damit ist „Down linear" (D = B) **äquivalent** dazu, dass das l_k²-Massenglied **holomorph (chiral) unter der Ladung** ist: ein chiraler Term koppelt nur an Up, also b_down = 0 (ladungsblind gäbe D = 0, die J-Form Q₀−½ gäbe antisymmetrisches D/B = −1; nur die chirale Kopplung P_up gibt D/B = 1). **Teilweise:** P_up ist mit einem bekannten Objekt identifiziert und D/B auf *eine* Symmetrieannahme (Chiralität) reduziert — die der F4-Rahmen erlaubt, aber nicht erzwingt (die Ladungs-U(1) ist nach H178 nicht gefordert, die Kinetik ist ladungsblind). **1b (H199): der Lauf der Kopplungen erklärt D = B nicht.** 1-Schleifen-SM-RGEs von M_Z bis zur Planck-Skala: D/B läuft nur von 1,0085 auf 1,0123 — **0,4 % über 17 Dekaden** — und bleibt überall nahe 1, fern von 0, ⅓, −1 (die Massenverhältnisse laufen schwach, weil die universellen Terme sich kürzen; y_t 0,97 → 0,40, Wolfram einig). **Befund nein**, und das **stützt** 1a: D = B ist skalenstabil, also ein struktureller Zug (Chiralität), kein dynamischer Laufeffekt. **Zusammen:** erste echte Deutung der Up/Down-Stärke-Asymmetrie — die Massen-Quintik ist chiral unter der Ladung, P_up = ½(1+iL_U) ist deren Projektor. Offen bleibt präziser: *warum* ist der Massenterm chiral, während die Kinetik F4-symmetrisch (ladungsblind) ist. Python (numpy, scipy, sympy), Wolfram exakt.

### Keine Symmetrie erzwingt D = B — „Down linear" ist eine empirische Auswahlregel (27.11.2026, Test H197, k406)

Offene Frage aus H196: Ist D ≈ B (das quadratische l_k²-Glied für Down abgeschaltet, für Up verdoppelt) von einer Symmetrie **erzwungen** oder **gefittet**? Antwort: **nein, kein Symmetriezwang.** Drei Teile. **(1) Getrennte Quellen.** Das ladungs**gerade** l_k² (Koeffizient B) braucht eine F₄-invariante Potenz vom Grad 5 (l_k² erscheint erst dort, Koeff −30; k403c/H195 bestätigt). Das ladungs**ungerade** l_k² (Koeffizient D) existiert schon bei Grad 4 — die H186-Krümmungen c4/c5, c7/c9, c11 tragen auf dem Vakuum −⅓, +⅙, −⅙ mal l_k². Verschiedener Grad und verschiedene Invarianz ⇒ unabhängige Kopplungen; die Abbildung (Kopplung gerade, Kopplung ungerade) → (B, D) hat Rang 2, also ist **D/B frei**. **(2) Die Symmetrie zeigt woanders hin.** Die einzige von J ausgezeichnete ladungsungerade Form ist Q₀−½ (H182) — sie ist J-Eigenform mit Eigenwert −1 und liefert ein *antisymmetrisches* l_k² (D/B = −1), nicht das Abschalten einer Seite. D = B entspricht dem Up-Typ-Projektor P_up = 3(Q₀−⅓), und der ist **nicht** J-kovariant: J bildet P_up auf P_down ab, vertauscht also Up und Down — genau die Symmetrie, die der Farbblock laut H182 nicht hat. **(3) Die Daten sind scharf und eindeutig.** Sie verlangen D/B = 1,009 ± 0,001 (2σ-Fenster Breite 0,002); die drei symmetrienahen Werte 0 (ladungsblind), ⅓ (lineare Ladung) und −1 (reine J-Form) liegen bei Δχ² ≈ 6·10⁴, fester-D/B-Fit und Kontrolle treffen in 0,0 %. **Lesart:** „Down linear" ist eine empirische Auswahlregel (ein Up-Typ-Projektor), die der H182/F₄-Rahmen nicht erzeugt. Der Befund benennt genau, was fehlt: ein konkretes Objekt P_up, das nur aus einer **neuen Eingabe** kommen kann (Beziehung P_up ↔ bekannte Projektgröße, oder Lauf der Kopplungen) — ein weiterer Term im selben Baukasten bringt nichts. Python/sympy, Wolfram-Gegenprobe exakt einig.

### Der Ladungsterm verschiebt das Quintik-Glied wirklich, aber als Umparametrisierung (27.11.2026, Test H196, k404)

Offener Punkt aus H195: woher der Up/Down-Unterschied im Zähler? H182 gibt den Ort — Up (Ladung ⅔) und Down (Ladung ⅓) unterscheiden sich durch das Vorzeichen s = ±1 eines ladungsungeraden Terms. Getestet: m_s = [A·l_k + B·l_k² + s·(C·l_k + D·l_k²)]/(l_i+l_j)², mit dem H195-Nenner, der die schwerste Mode verstärkt (das fehlte H186). Verdikt teilweise. Ein **fester** ladungsungerader Kandidat aus H186 mit drei Parametern (A,B,γ) trägt nicht (Up 237σ) — der H195-Nenner behebt H186 hier nicht. Die **volle** Ladungsstruktur (vier Parameter) trifft (χ² 7,9, max 2,1σ): das ladungsungerade l_k² (D = 3,32·10⁻²) ist nötig, Vorzeichen +, und D ≈ B (= 3,29·10⁻²), also b_up = B+D stark und b_down = B−D ≈ 0 — die Ladung schaltet das Quadratische für Down ab und verdoppelt es für Up, genau das gesuchte „Up quadratisch, Down linear". Damit ist die Frage strukturell mit Ja beantwortet: der Up/Down-Unterschied sitzt im Vorzeichen eines ladungsungeraden l_k²-Terms. Quantitativ bleibt es ein Fit: die vier Parameter sind H194 umparametrisiert (b/a −57,9 und −0,085 kommen wieder), kein fester Kandidat trägt (D/C = −14,9 trifft keinen), und D ≈ B ist mit 2 Freiheitsgraden nicht erzwungen. Python/sympy, Wolfram-Gegenprobe exakt.

### Der Typ von HS(−1) kehrt im Turm wieder: bei HS(3), dann erst bei HS(11) (27.11.2026, Erkundung k407, nicht blind)

Frage des Autors: Durchläuft man beim Hochgehen zyklisch wieder eine Stufe wie HS(−1) (früher mit HS(0) geprüft, k254)? Erkundung ohne
Vorab-Notiz, kein Test; Ordner `notes/research/hilbert_shift_felder_2026_11_24/hs_minus_1_rueckkehr_k407`. Werkzeuge: Python (zwei unabhängige
exakte Suchen), Wolfram (exakt bis n = 5).

- **Rückkehr heißt gleicher Typ auf der Clifford-Uhr**, nicht gleiche Algebra. HS(−1) ist Stunde 7 (zwei Hälften, die ein Vorzeichen
  unterscheidet; k405).
- **Erste Rückkehr bei HS(3):** Die sieben Linksmultiplikationen der Oktonionen erzeugen alle reellen 8×8-Matrizen, ihr Produkt ist −1, das der
  Rechtsmultiplikationen +1. Die zwei Hälften sind Links- und Rechtsmultiplikation; das Vorzeichen ist die Händigkeit des Produkts.
- **Gemessene Achsenzahlen** (größte Menge verträglicher Linksmultiplikationen mit Einheiten) für n = 0 … 11: 0, 1, 3, 7, 8, 9, 10, 11, 12, 13,
  14, 15. Ab HS(3) kommt je Stufe genau eine Achse dazu (a = n + 4). Die nächste Stunde 7 liegt bei HS(11), dann HS(19); der Typ von HS(0) kehrt
  bei HS(4) und HS(12) wieder.
- **Berichtigung zu k254:** Dort waren n = 6, 7 nicht gerechnet, sondern nach Radon–Hurwitz fortgesetzt (11, 15). Die Einheiten des Turms
  erreichen nur 10 und 11. Die Periode 4 („HS(4)–HS(7) wiederholen HS(0)–HS(3)“) gilt für die Obergrenze beliebiger verträglicher Drehungen;
  für die Einheiten des Turms ist die Periode 8. Ob allgemeine Richtungen mehr erreichen, ist offen.
- **Die Rückkehr ist nicht gleich:** Bei HS(3) ist das Produkt ω ein Skalar (nur eine Hälfte sichtbar), bei HS(11) hat ω im selben Raum 1024 mal
  +1 und 1024 mal −1 (beide Hälften zugleich, ein wirkliches j mit j² = +1).
- **Der Schritt HS(−1) → HS(0) entspricht HS(3) → HS(4):** Aus dem Skalar ±1 wird bei den Sedenionen ein Operator mit 8 mal +1 und 8 mal −1,
  der mit den Achsen antikommutiert.

Keine Zahl für das Modell; die Verbindung zur Händigkeit (r59, H8) ist nicht gerechnet. OP1, OP3 bleiben offen.

**Festgehalten, nicht gerechnet (Autor, 27.11.2026; Fragenliste F18 bis F20):**

- **Rotor mit 8 Stellungen.** Lesart des Autors: Der Turm ist wie 8 Bit, von denen jedes doppelt so viel trägt wie das vorige, und die „Rotoren“
  haben nur 8 Positionen. Gedeckt ist davon: Der Typ einer Stufe auf der Clifford-Uhr hat 8 Stellungen, jede Stufe verdoppelt die Dimension, und
  ab HS(3) rückt die Uhr je Stufe um eine Stellung weiter (bis HS(11) gemessen). Die Winkel innerhalb einer Stufe (θ, δ, β_sym) bleiben stetig.
  **Offene Frage:** Legt die Einrastung auf 8 Stellungen auch die feinen Winkel fest? Der Bezug zu den 8 Oktanten aus H192 ist eine Vermutung.
- **Offen aus k407:** Erreichen allgemeine Richtungen in HS(6) elf verträgliche Achsen (dann gälte die Periode 4 auch für den Turm)?
- **Offen aus k405:** Hat eine Schleife mit der Hyperbel-Regel der Spiegelstufe (j² = +1) einen Fixpunkt abseits von ½?

### Ein HS(−1) unter dem Turm gibt es nicht als Zahlbereich; drei Lesarten (27.11.2026, Erkundung k405, nicht blind)

Frage des Autors: Wie sähe eine Stufe unter HS(0) = ℝ aus (formale Dimension 2⁻¹ = ½)? Erkundung ohne Vorab-Notiz, kein Test; Ordner
`notes/research/hilbert_shift_felder_2026_11_24/hs_minus_1_k405`. Werkzeuge: Python, Wolfram (exakte Gegenprobe).

- **Die Regel des Turms endet bei ℝ (exakt).** Der Schritt nach unten ist der festgehaltene Teil der Spiegelung (a, b) ↦ (a, −b); auf ℝ gibt es
  nur die Identität. Das Vorzeichen ℤ₂ = S⁰ liegt nicht unter HS(0), es ist dessen Einheitssphäre; der Raum der Wahlen ist schon bei HS(0) leer.
- **Lesart 1, Vorzeichen:** Als Algebra ist ℤ₂ die Spiegelstufe ℝ ⊕ ℝ·j mit j² = +1. Sie ist das Clifford-Gegenstück zu ℂ (zusammen M₂(ℝ),
  Index −1, in der Bott-Uhr Stufe 7), hat aber Dimension 2 und liegt neben ℂ, nicht unter ℝ. Ihre Bahn ist eine Hyperbel (Schub statt Drehung),
  ihr Idempotent ½(1 + j) ist der HC-Projektor aus r70, und M und T gehen durch j ↦ −j ineinander über. Die Rapidität der Port-Gewichte,
  ln(1/β_sym) = 0,5989, ist nicht der Schub des Modells (artanh β_sym = 0,6175).
- **Größe ½** hat in der Zählung „Menge geteilt durch Symmetrie“ genau ein Objekt: der Nullpunkt, auf dem das Vorzeichen wirkt, ohne etwas zu
  ändern. Damit fallen Lesart 1 (Vorzeichen) und Lesart 3 (Randpunkt) zusammen. Unter ℝ bleibt der Betrag ohne Vorzeichen (Halbgerade).
- **Lesart 2, Körper mit einem Element:** Der Turm hat die Basis 2 (Einheiten beschriftet mit 𝔽₂ⁿ; 2ⁿ − 1 imaginäre Einheiten = Punkte des
  projektiven Raums über 𝔽₂). Bei Basis q = 1 hat jede Stufe Dimension 1, der Turm fällt auf HS(0) zusammen. F₁ liegt quer zum Turm, nicht
  darunter, und liefert keine Größe für das Modell.
- **Lesart 3, Ur-Seed:** Die Schleife L3 aus k395 ist in c = 2b − 1 exakt die Quadrierabbildung c ↦ c². Sie löscht im ersten Schritt das
  Vorzeichen, dann den Betrag. Rückwärts verdoppeln sich die Vorgänger (1, 2, 4, 8, …, wie die Dimensionen der Stufen). Der Rand unten ist das
  Ende der Schleife, nicht ihr Anfang; ein Ur-Seed lässt sich dort nicht ablesen. Nachträglich; gilt für jede Abbildung vom Grad 2.
- **Zählregel (nachträglich):** Im glatten Vergleichsfall (Fläche j + ½) ist das Gewicht eines Durchstoßpunkts mit Spin k/2 genau 2^(−k), die
  formale Dimension von HS(−k), und ½ + ¼ + … = 1 = dim HS(0). Mit der Casimir-Fläche des Postulats liegen die „Stufen“ bei −0,865; −2,045;
  −3,170. Die Zuordnung ist gesetzt und passt gerade nicht für β_sym.

Keine neue Zahl, keine Herleitung; OP1 bleibt offen.

### Die Feldgleichung gibt den Nenner der H188-Form her, nicht ihre Koeffizienten (27.11.2026, Test H195, k403)

Herleitung der H188-Form m ∝ (a·l_k + b·l_k²)/(l_i+l_j)² aus der zweiten Variation um das Leptonvakuum. Verdikt teilweise. **Nenner hergeleitet:** Jede Quark-Farbmode ist ein Off-Diagonal-Oktonion X in Position (i,j) der Albert-Algebra; die Peirce-Zerlegung gibt exakt W₀∘X = ½(l_i+l_j)X (verifiziert über die H₃(𝕆)-Algebra, konstant über alle acht Komponenten). Eine W²-gewichtete kinetische Norm liefert damit N₂ = ¼(l_i+l_j)²·N₀, also den Nenner (l_i+l_j)², ohne Einsetzen von Hand. **Zähler nicht hergeleitet:** Die F₄-Krümmung eines Potentials vom Grad n wird auf dem festen Vakuum (Tr = 3, K = ⅔ ⇒ e₂ = 3/2) eine Funktion von l_k, deren l_k² erst ab Potentialgrad 5 erscheint (Grad-Leiter sympy/Wolfram exakt). Die einfache hergeleitete Form A + B·l_k (Grad ≤ 4) verwerfen die Daten (Up 93σ, Kontrolle beide < 3σ nur 0,0 %); die H188-Form mit l_k² trifft (χ² 4,8/3,1), braucht aber Grad 5 und hat freie Koeffizienten. Der H188-Zähler ist also feldgleichungs-fähig, aber nicht vorhergesagt: a, b und das Fehlen der Konstante bleiben Setzungen, und warum Up quadratisch und Down linear ist (verschiedene b/a, H194), bleibt frei. Antwort auf „warum gerade diese Form": der Nenner aus der kinetischen Struktur, der Zähler aus einem Potential vom Grad ≥ 5 mit freien Koeffizienten. Python/sympy, Wolfram-Gegenprobe (stimmt exakt).

### Die H188-Form bindet die Quarkmassen spezifisch an die leptonischen Eigenwerte (27.11.2026, Test H194, k402)

Der nachträgliche H188-Kandidat m ∝ (a·l_k + b·l_k²)/(l_i+l_j)² — l_k die Eigenwerte des Leptonvakuums (K = ⅔, δ = 2/9 aus den geladenen Leptonen) — mit zwei vorab festgelegten unabhängigen Vorhersagen, wie H188 es verlangt hatte. Verdikt teilweise. (b) Gemeinsame Gestalt: ein einziges b/a für beide Sektoren scheitert (80σ/75σ); Up läuft nahe l_k²/z, Down nahe l_k/z, die sektorweisen b/a (−57,9 und −0,085) liegen Faktor 680 auseinander — die Sektoren teilen keine Gestalt. (c) Spezifität: von sechs Index-Zuordnungen trifft nur Zuordnung B (Up χ² = 4,82, Down χ² = 3,09); zufällige l-Tripel reproduzieren beide Sektoren in 0,0 % (auch wenn jedes Tripel seine eigene beste Permutation nutzen darf, 0,00 % von 5000). Die leptonischen Eigenwerte sind für diese Form klar ausgezeichnet: die Form ist kein beliebiger Fit, sondern bindet die Quarkmassen gerade an die geladenen Leptonen. Das ist die erste Quark-Lesart mit mehr als einem reinen Fit. Ehrliche Grenze: die Funktionsform selbst ist nachträglich gewählt (H188 verglich 324 Tripel); H194 kontrolliert Zuordnung und Eigenwerte, nicht die Form. Je Sektor bleiben zwei Zahlen angepasst, und warum Up quadratisch und Down linear ist, bleibt offen. Was fehlt, ist die Herleitung der Form aus der Feldgleichung — der nächste sinnvolle Schritt. Python, Wolfram-Gegenprobe (stimmt exakt).

### Getrennte Felder je HS-Stufe tragen die Quarkmassen nicht (27.11.2026, Test H193, k401)

Zweite Weggabelung der Richtung „Lesart wechseln“ (nach H192, gemeinsame Geometrie): Jede HS-Stufe trägt ein eigenes Feld, die drei Generationen eines Sektors liegen auf drei aufsteigenden Stufen (ℂ, ℍ, 𝕆, 𝕊; Dimension 2, 4, 8, 16). Prüfstein sind die zwei dimensionslosen Generationsverhältnisse je Sektor. Legt die Stufe die Skala fest (feste Regel aus Dimension, Casimir oder Zählregel-Gewicht, kein Fit je Feld), bleiben die Verhältnisse klein (Faktor 1–2, höchstens 16 bei einer exponentiellen Regel), die Quarks brauchen aber 20–589 (Up 589/135, Down 19,9/44,7); bester Einzelsektor-Abstand 154σ, keine gemeinsame Regel trägt Up ≠ Down (217σ). Verdikt widerlegt (die vorab offengelegte Erwartung). Gibt stattdessen jedes Feld seine eigene freie Skala, sind es sechs Zahlen für sechs Massen — inhaltsleer. 2000 erfundene Massensätze treffen einen Sektor nur in 0,7 %, beide in 0,0 %; die echten Daten liegen weit außerhalb, das Modell ist strukturell falsch, nicht knapp daneben. Bilanz: Nach „Lesart wechseln“ sind beide benannten Gabeln geprüft — gemeinsame Geometrie (H192, teilweise) und getrennte Felder (H193, widerlegt). Die Zuordnung Stufe/Dimension (H178–H182) trägt die Sektorstruktur, aber keine Massenquelle; das zweite kleine Verhältnis je Sektor hat weiter kein Weg erzeugt.

### HS-Stufen auf der Sphäre geben die Oktant-Struktur, aber nicht die kleinen Winkel (27.11.2026, Test H192, k400)

Für die vom Autor gewählte Richtung „Lesart wechseln“ (Quarks auf eigener HS-Stufe statt Farbschwingung): Fünf Bänder als Großkreise auf einer Sphäre, je eines für R, ℂ, ℍ, 𝕆, 𝕊, Gewicht nach der Dimension (1,2,4,8,16), Abstoßung 1/sin. Das vorab benannte Paar der schwersten Stufen 𝕆–𝕊 stellt sich auf 89,5° (Oktant) und bleibt über vier Gewicht/Gesetz-Wahlen stabil (87,9–89,5°); das Paar ℂ–ℍ trifft dagegen keinen Companion-Winkel und läuft mit der Wahl (49–59°). Verdikt teilweise (genau die vorab offengelegte Erwartung): Die Geometrie liefert robust die Oktant-Struktur, aber die kleinen Winkel hängen von der frei gesetzten Kombination aus Gewicht und Spannungsgesetz ab. Die Lesart „Quarkwinkel aus der Lage der HS-Stufen auf einer gemeinsamen Sphäre“ ist in dieser Form erledigt; die nächste Weggabelung (getrennte Felder je Stufe) liegt beim Autor.

### Spin-Bänder erzeugen nicht die Casimir-Fläche; Primzahl-Rauschen, Bänder auf der Sphäre (27.11.2026, Test H191, Erkundungen k398, k399)

Test H191 (Vorab vor der Rechnung): Eine Schleife über Bänder verschiedener Spins auf der Maschine erzeugt kein Gewichtsprofil nach der Casimir-Fläche √(j(j+1)) (widerlegt, 0 von 12 Gitterpunkten) und auch nicht die glatte Fläche j+½ (widerlegt); ohne Drehung kommt die glatte Fläche exakt heraus (nicht blind bestätigt). Das Profil folgt den Clebsch-Gordan-Faktoren mit Abfall 1/k, die Casimir-Fläche fiele wie 1/k². Die Herkunft von β_sym (OP1) bleibt offen; dieser Weg ist erledigt. Erkundung k398: Der Primzahl-Rauschgenerator der Maschine wirkt auf die Schleife wie Zufallsrauschen gleicher Streuung (die Schleife ist am Fixpunkt gedächtnislos). Einordnung der KI-Arbeiten zur Riemann-Vermutung (Anthropic/Claude: Schranke 41,6→67,2 %, dann ein noch nicht als Satz akzeptierter Lean-Beweis; OpenAI: Quasi-Riemann): keine liefert eine Formel für die Primzahl an Position X oder eine Folge für RSA/ElGamal. Erkundung k399 (Geometrie): Möbiusband = Spinor-Vorzeichen (Rand nach zwei Umläufen zu), Band am Äquator = Clifford-Torus, mehrere Bänder = platonische Winkel (arccos ⅓, arccos 1/√5), die Turmstufen = Folge der Hopf-Faserungen (endet bei 𝕆). Eine Zahl entsteht erst mit einem hergeleiteten Gewicht je Band und Spannungsgesetz.

### Die Maschine rechnet Schleifen mit Messung und Bandwechsel; Fragenliste vom 27.11. (27.11.2026, kein Befund)

Der Coprozessor hat eine Software-Referenz der Baustufe 2 (`qam/examples/coprocessor/stufe2/`): ein Band mit Drehung, HC als Messung im Lauf
(verworfen oder mit Zufall und Verzweigung), Schleife, Rückführung über Register, Wechsel des Trägerbands (Spin j = k/2, Auf- und Abbau um ein
Qubit nach Clebsch-Gordan) und einem Rauschbefehl, der die Primzahlen der Reihe nach verwendet. Je ausgeführter Zelle steht im Protokoll, was
getan wurde und warum, mit fortlaufendem Hash. Abnahme: Bausteine gegen Qiskit (Abweichung ≤ 5·10⁻¹⁶), die Schleife L3 aus k395 läuft auf dem
Band und landet bei b = ½, Guards und Stopgründe einzeln geprüft. Das ist Software in Gleitkomma, kein HDL und kein MMA-Beleg.
Die Fragen des Autors vom 27.11. stehen als Liste in `notes/research/hilbert_shift_felder_2026_11_24/Fragenliste_2026_11_27.md` (F1 bis F15).
Der Test H191 (entsteht die Casimir-Fläche in einer Schleife über Bänder verschiedener Spins?) ist vorab festgeschrieben; die Rechnung läuft.

### Übersicht der Stellgrößen, Renderschleife durch den HC, β_sym als Erwartungswert (27.11.2026, Erkundungen k394, k395, k396)

Drei Erkundungen ohne Vorab-Notiz, kein Test; Ordner `notes/research/hilbert_shift_felder_2026_11_24/uebersicht_k394`, `renderschleife_k395`,
`beta_erwartungswert_k396`. Werkzeuge: Python, Qiskit, Wolfram.

- **k394, Übersicht Eingaben und Ausgaben:** In der Brannen-Form bewegt die Skala M alle drei Massen gleich; ρ und δ bewegen fast nur die
  leichteste Masse (Up: d ln m_u/dρ = −202, d ln m_u/dδ = 402). Gegen die vier Quark-Verhältnisse trifft jeder Mechanismus aus H184 bis H190 eine
  Ausgabe allein mit einer Stellgröße. Zwei Ausgaben im selben Sektor gelingen für Up (0,4σ bis 0,7σ), für Down nur mit kinetischem Nenner
  (1,15σ) oder Generationsdrehung (2,5σ); mit einer gemeinsamen Kopplung gelingen Paare über die Sektoren (0,2σ bis 0,4σ), nie alle vier (30σ,
  43σ). Alles angepasst.
- **k395, Renderschleife:** Eine Runde (Drehung, HC nicht selektiv, Austausch mit einem frischen Band) ist als Qiskit-Schaltung die Abbildung
  b′ = (1 − x) cos 2α · b + x. Justieren sich Stärke und Drehwinkel selbst (x = (1 − b)/(1 + b), tan²α = x), wird daraus b′ = 1 − 2b(1 − b) mit
  dem Fixpunkt b = ½ (Steigung 0, aus jedem Start erreicht). Das ist der Hopf-Punkt (γ = 2, β = 1/√3), nicht β_sym. Die Schleife löscht
  Unterschiede im Startwert; sie vergisst den Ur-Seed.
- **k395, Bandwechsel mit Schranken:** Vier Bänder (ν, e, d, u), zuerst jedes mit jedem verbunden. Eine N-mal wiederholte Schranke löscht die
  Übergänge, die sie unterscheidet (Abfluss in die Quark-Bänder 0,41 → 0,002 bei N = 1024, wie 1/N). Der HC lässt ν ↔ e offen und besetzt beide
  gleich. Eine Auswahlregel, keine Zahl; die Schranken sind gesetzt.
- **k395, Lorenz-Maschine:** Als Bild tragen die Überlagerung mehrerer Bänder und das Rechnen mit Differenzen. Der Kern trägt nicht: Die Chiffre
  ist umkehrbar und verbreitet Unterschiede, die Schleife mit HC löscht sie; und es gibt zu wenige Messwerte für einen statistischen Angriff.
  Nachträglich: Die Differenzen ln(m_u/m_d) je Generation haben das Verhältnis 1,987 ± 0,043 (Zufallsquote 7 %).
- **k396, β_sym als Erwartungswert:** Glatt ½ ist nicht β, sondern der Erwartungswert der HC-Messung 1/γ (und der Anteil p₁ der
  Spin-½-Durchstoßpunkte) im Vergleichsfall mit Fläche j + ½. In der Zählregel ist 1/γ_L − ½ = 0,0363 der mittlere Flächenüberschuss der höheren
  Spins (erste Ordnung 0,0381). Das ist die Zählregel anders gelesen, keine Herleitung. Zwei gleiche gekoppelte Schleifen bleiben bei ½; eine
  Abweichung braucht ein andersartiges Band. Nachträglich: p₁ = 2^(1−γ_L) = 0,54916 liegt 0,045 % neben β_sym = 0,54941 (ungeklärt).

### Eine Drehung in den Generationen erzeugt eine Hierarchie, aber nicht die der Quarks (27.11.2026, Test H190, k393)
Fortsetzung von H189 nach Entscheidung des Autors („Drehung in den Generationen“). Vorab-Notiz vor der Rechnung (Commit d918623); Python und Wolfram.
- **H190a bestätigt (nicht blind):** Dreht sich das Vakuum in der Ebene zweier Eigenrichtungen (Derivation D_T aus der SU(3) der Plätze, die mit
  Farbe und Ladung vertauscht), bleibt eine der drei Farbschwingungen frei, die zwei anderen werden gyroskopisch gekoppelt:
  Ω²_± = ½(h_a + h_b) + ω² ± √(¼(h_a − h_b)² + 2ω²(h_a + h_b)), Produkt (h_a − ω²)(h_b − ω²). Nahe ω² = h wird eine Frequenz beliebig klein.
- **H190b widerlegt:** Mit einer Krümmungsfunktion und einer Drehrate je Sektor trifft Down einmal (2,5σ), Up nie (bester Abstand 7,1σ).
- **H190c widerlegt:** Keine gemeinsame Form trifft beide Sektoren.
- **Einordnung:** Erfundene Hierarchien werden in 26 % der Fälle getroffen; die echten Quarkmassen nicht, weil Up zwei sehr kleine Verhältnisse
  zugleich braucht und die Drehung nur einen Hebel hat. Auch diese Kopplung ist für beide Ladungen gleich.
- **Bilanz H184 bis H190:** Die Lesart „Quarks als Farbschwingungen um das Leptonvakuum“ ist in allen benannten Wegen geprüft, ohne Quelle für
  die Massen. Nicht gerechnet: Drehungen in zwei Ebenen zugleich.

Ordner: `notes/research/hilbert_shift_felder_2026_11_24/generationsdrehung_h190/`. OP3 und OP4 bleiben offen.

### Auch über ein drehendes Vakuum erreichen die Ableitungsterme die Quarkmassen nicht (27.11.2026, Test H189, k392)
Fortsetzung von H188 nach Entscheidung des Autors („Bewegtes Vakuum rechnen“). Vorab-Notiz vor der Rechnung (Commit 017a2be); Python und Wolfram.
- **H189a bestätigt (nicht blind):** Auch bei zeitlich bewegtem Vakuum ändern K₁ bis K₄ die Ruhefrequenzen nicht; sie brauchen einen Gradienten.
- **H189b bestätigt (nicht blind):** Die Drehung W = e^{iωt}W₀ verschiebt alle Frequenzen um dasselbe ±ω, unabhängig von Generation und Ladung.
- **H189c bestätigt (ohne Daten):** Die Ableitungsterme ändern die Ausbreitung der Farbschwingung zum Paar (i, j): K₂ liefert 2(l_i − l_j)²,
  K₄ liefert −2(l_i² + l_j²) − 4l_k², K₁ nur eine Konstante. Für Ladung ⅓ und ⅔ ist das gleich; Up und Down werden nicht getrennt.
- **H189d widerlegt:** Die träge Masse m = A·√f/(1 + κ₂g₂ + κ₄g₄) mit gemeinsamen κ trifft in keinem von 24 Fällen; bester Abstand 14σ, und
  der nur mit Nennern im Verhältnis 2885 : 88 : 1.
- **Bilanz H184 bis H189:** Die Lesart „Quarks als Farbschwingungen um das Leptonvakuum“ gibt Zahl und Form der Zustände, aber jede geprüfte
  Quelle für die Massen ist ausgeschlossen oder frei. Nicht gerechnet: räumlich verdrehte Vakua, Drehungen in den Generationen.

Ordner: `notes/research/hilbert_shift_felder_2026_11_24/bewegtes_vakuum_h189/`. OP3 und OP4 bleiben offen.

### Ableitungsterme wirken bei kleinen Schwingungen nicht; kinetische Normierung trennt nicht vom Zufall (27.11.2026, Test H188, k391)
Fortsetzung von H187 nach Entscheidung des Autors („Ableitungsterme einbeziehen“). Vorab-Notiz vor der Rechnung (Commit bb9da71); Python und Wolfram.
- **H188a bestätigt (nicht blind):** Die Ableitungsterme K₁ bis K₄ der Feldgleichung (k290) sind mindestens vierter Ordnung in ∂W. Um ein ruhendes,
  homogenes Vakuum ist ∂W₀ = 0, also beginnen sie bei ε⁴ (K₃ bei ε⁶) und fehlen in der Gleichung der kleinen Schwingungen. Exakt geprüft.
- **H188b widerlegt:** Eine vom Vakuum abhängige kinetische Normierung mit einer Potentialfunktion (Masse ∝ f/z, f und z aus der Funktionsmenge
  von H187) trifft nicht: bester Abstand Up 29σ, Down 15σ.
- **H188c ohne Urteil:** Mit zwei Potentialfunktionen über einer kinetischen werden beide Sektoren getroffen (Lesart X = m, beide Zuordnungen),
  aber das geschieht auch bei 63 % erfundener Datensätze. Der Nenner macht die Lesart flexibler, nicht schärfer.
- **Nachträglich (kein Test):** Genau eine Form trifft beide Sektoren mit denselben Funktionen: m ∝ (a·l_k + b·l_k²)/(l_i + l_j)², leichteste
  Generation beim Paar (μ, τ); Up χ² = 4,8, Down χ² = 3,1 bei je einem Freiheitsgrad, je Sektor zwei angepasste Zahlen. Eine solche gemeinsame
  Form kommt bei 4,2 % erfundener Datensätze vor. Kandidat, nur mit neuer Vorab-Notiz prüfbar.
- **Hinweis für den nächsten Schritt:** Hat das Vakuum selbst eine Ableitung (rotierende Lösung, k253), tragen K₁, K₂, K₄ in zweiter Ordnung bei
  (nur Ordnungsabzählung, nicht gerechnet). Die Ableitungsterme erreichen die Massen also nur über ein bewegtes Vakuum.

Ordner: `notes/research/hilbert_shift_felder_2026_11_24/ableitungsterme_h188/`. OP3 und OP4 bleiben offen.

### Die Adjunkte liefert Produkt und dritten Eigenwert, aber nicht die Quarkmassen (27.11.2026, Test H187, k390)
Fortsetzung von H186: zwölf Invarianten mit der Adjunkten W^# und dem Kreuzprodukt der Albert-Algebra, gegen alle sechs Quarkmassen bei M_Z.
Vorab-Notiz vor der Rechnung (Commit beaa6ae); Python und Wolfram.
- **H187a bestätigt:** Das Kreuzprodukt liefert genau die Funktionen, die den Spurpotenzen fehlten: den dritten Eigenwert l_k (und l_k²) und, mit
  der Adjunkten des farblosen Anteils, das reine Produkt l_i l_j. Beide gibt es als gemeinsamen Term und, mit dem Ladungsoperator, als reinen
  Unterschied zwischen Up und Down.
- **H187b widerlegt:** Eine Funktion je Sektor trifft nicht (bester Abstand Up 82σ, Down 69σ).
- **H187c widerlegt:** Zwei Funktionen je Sektor treffen Up zweimal (0,74σ und 1,05σ), Down nie (bester Abstand 11,8σ). Verlangt waren beide
  Sektoren zugleich; die Zufallsquote dafür liegt bei 2,45 % (2000 erfundene Datensätze).
- **Bilanz H184 bis H187:** Die Lesart „ein Vakuum, Sektoren schwingen“ gibt die richtige Zahl und Form der Zustände, aber die Massen bleiben in
  allen geprüften Potentialtermen frei oder falsch. Die offene Wahl ist von „welches Potential“ zu „welche Koeffizienten“ gewandert, ohne kleiner zu
  werden. Nicht geprüft: Ableitungsterme der Feldgleichung und Quarks auf einer anderen HS-Stufe. Die Wahl liegt beim Autor.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/adjunkte_h187/`.

### Kein einzelner Ladungsterm gibt den Unterschied zwischen Up und Down (27.11.2026, Test H186, k389)
Fortsetzung von H185: elf Invarianten bis Grad 4 mit dem Ladungsoperator D = Q₀ − ½ auf ℂ ⊗ H₃(𝕆), ihre Wirkung je Generation, gegen die Massen bei
M_Z. Vorab-Notiz vor der Rechnung (Commit c8ab85d); Python und Wolfram.
- **H186a bestätigt:** Die Terme spannen alle drei Richtungen auf. Symmetrie und Grad legen den Unterschied zwischen Up und Down nicht fest.
- **H186b widerlegt:** Kein einzelner Term trifft die Daten (33 Paare aus Kandidat und Lesart X = √m, m, m²; der nächste liegt 1018σ daneben).
- **Grund:** Jede Verschiebung ist eine symmetrische Funktion der zwei Vakuum-Eigenwerte des Paars, zu dem die Farbmode gehört: ⅔, ⅓(l_i + l_j),
  ⅓(l_i² + l_j²), ⅙(l_i + l_j)². Die zwei Moden mit der schwersten Richtung sind dann fast gleich schwer; die Daten verlangen ein Verhältnis 0,05.
- **Nachträglich (Erkundung):** In der Basis 1, (l_i + l_j), l_i l_j liegt der gemessene Unterschied fast ganz auf dem Produkt l_i l_j (Anteil 0,74
  bis 0,79, die anderen unter 0,04). Das reine Produkt trifft nicht (r₂ 1,41-fach, r₁ falsches Vorzeichen), deutet aber auf Terme mit der Adjunkten
  oder der Determinante der Albert-Algebra. Nur mit eigener Vorab-Notiz prüfbar.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/ladungsterm_h186/`.

### Das komplexe Feld erlaubt Up und Down, trennt sie aber nicht von selbst (26.11.2026, Test H185, k388)
Fortsetzung von H184 im komplexen Feld ℂ ⊗ H₃(𝕆), um dasselbe Leptonvakuum. Vorab-Notiz vor der Rechnung (Commit df685ba); Python und Wolfram.
- **H185a, b bestätigt (nicht blind):** Die 36 Farbrichtungen zerfallen nach der Ladung in ⅓ und ⅔, je drei Generationen. Farbe und Platztausch
  erlauben 12 Massenterme: sechs erhalten die Ladung (je Ladung eine hermitesche Zirkulante, sechs freie Größen für sechs Massen), sechs mischen
  ⅓ mit ⅔. Die mischenden gibt es, weil das reelle Leptonvakuum kein Ladungseigenzustand ist. Sie verschwinden genau dann, wenn die Phase auf den
  Farbrichtungen allein eine Symmetrie ist (Erhaltung der Farbzahl, in üblicher Sprache Baryonenzahl).
- **H185c bestätigt:** Mit der ℂ-Konjugation C haben Up und Down dasselbe Spektrum. Verschiedene Massen verlangen die Brechung von C (wie H182).
- **H185d widerlegt:** Die Vermutung, die Leptonphase δ ≠ 0 trenne Up und Down in Potentialen aus Jordan-Spuren, trägt nicht. In 43 Spurinvarianten
  ist der Unterschied der Spektren null (≤ 1,2·10⁻¹⁵), auch für zwei nicht reelle Vakua (nachträglich). Der Unterschied braucht einen Term mit dem
  Ladungsoperator selbst (i·L_U, die ladungsungerade Invariante aus H182).
- **Keine Vorhersage.** Offen: was den Koeffizienten dieses Terms festlegt, Grund für die Farbphase, Stabilität des Vakuums.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/updown_h185/`.

### Drei Generationen eines Farbtripletts als Schwingungen um das Leptonvakuum (26.11.2026, Test H184, k387)
Nach H183 hat der Autor die Lesart „ein Vakuum, Sektoren schwingen“ gewählt. Geprüft im Träger der drei Generationen, der Albert-Algebra H₃(𝕆): Das
Vakuum W₀ ist die Zirkulante der geladenen Leptonen (K = ⅔, δ = 2/9 als Eingabe), das Potential bis Grad 4 ist invariant unter Farbe und dem
Platztausch P. Vorab-Notiz vor der Rechnung (Commit 3048625); Python und Wolfram.
- **H184a bestätigt (nicht blind):** Die 18 Farbrichtungen haben genau drei Frequenzquadrate mit Vielfachheit je sechs. Die zweite Variation ist eine
  hermitesche Zirkulante α + βS + β̄S², ihr Spektrum α + 2|β|cos(arg β + 2πk/3) hat dieselbe Form wie bei den Leptonen. Die Eigenrichtungen sind die
  Fourier-Vektoren, unabhängig von den Koeffizienten.
- **H184b bestätigt:** Mit der Spiegelung τ (Tausch zweier Plätze mit Konjugation der Einträge) sind immer zwei Frequenzen gleich. Drei verschiedene
  Quarkmassen verlangen, dass τ gebrochen ist. τ ist kein Automorphismus der Albert-Algebra.
- **H184c bestätigt:** Die farblosen Schwingungen haben keine erzwungenen Nullrichtungen.
- **Keine Vorhersage:** drei freie Größen (α, Re β, Im β) für drei Massen. K und δ eines Quarktyps sind in dieser Lesart Größen der Schwingung und
  bleiben angepasst. Stabilität von W₀ ist nicht gezeigt.
- **Zusatz (nachträglich, Erkundung):** In einem F₄-invarianten Potential Σ v(l_k) ist das Frequenzquadrat der Farbmode zum Paar (i, j) gleich
  2(v′(l_i) − v′(l_j))/(l_i − l_j), also null, sobald W₀ stationär ist: Die Farbschwingungen liegen in der Bahn von W₀ unter F₄. Ihre Frequenzen
  kommen allein aus Termen, die U auszeichnen. Die Quarkmassen messen dann die Brechung F₄ → SU(3)_c × SU(3), nicht das Leptonvakuum.
- **Grenzen:** reelles Feld, also ein Quarktyp; die Trennung von Up und Down (H182) braucht das komplexe Feld und ist nicht gerechnet. Ohne
  Ableitungsterme. Mischung: Baumwert der CKM-Matrix bleibt die Einheit (wie k374).

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/schwingungen_h184/`.

### Leptonen und Quarks sind nicht zugleich stabile Lösungen einer Feldgleichung bis Grad 4 (26.11.2026, Test H183, k386)
Vorab-Notiz a009664. Anlass: Autor, 26.11.2026 („schau dir die Feldgleichung an“).
- **Aufbau:** ein Feld in ℂ ⊗ 𝕆, kinetischer Term und allgemeines invariantes Potential bis Grad 4 (40 Koeffizienten, wie H182); statische homogene
  Lösungen und ihre zweite Variation; Lösbarkeit über ein konvexes Programm, also für alle Koeffizienten zugleich entschieden.
- **Befund:** Der Leptonzustand (45°), Down und Up sind einzeln stabil möglich, Down und Up auch gemeinsam. **Leptonzustand und Quarkzustand zusammen
  nie**, für keinen Winkel, mit fester und mit freier Norm. Urteil: **widerlegt**.
- **Grund (Wolfram exakt):** Der Term b₂x₀²x_U² macht 45° bei den Leptonen nur für b₂ < 0 zum Minimum; ein Quarkzustand ist gegen einen U-Anteil nur
  für b₂ > 0 stabil. Das offene Vorzeichen (κ aus H178, 2a − b aus H149) hängt also daran, welcher Zustand das Vakuum ist.
- **Was geht (nachträglich):** Ein Vakuum mit den anderen Sektoren als Schwingungen. Um den Leptonzustand haben die Schwingungen die Vielfachheiten
  6, 6, 1, 1, 1: zwei Farbgruppen (Ladung ⅓ und ⅔) mit eigener Frequenz und drei farblose.
- **Folge:** Die Lesart „ein Potential, je Sektor ein eigener stationärer Zustand“ aus H178, k378, H182 ist zurückgenommen; die Symmetrieaussagen dort
  bleiben. Offen (Weggabelung für den Autor): ein Vakuum mit Schwingungen, getrennte Felder je Sektor oder höherer Grad.
- Grenzen: Grad ≤ 4, statisch und homogen (Ableitungsterme und rotierende Lösungen nicht einbezogen), lokale Stabilität, kein Generationenindex.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung_h183/`.

### Der Tausch J erlaubt nur im Farbblock einen ladungsabhängigen Massenterm (26.11.2026, Test H182, k385)
Vorab-Notiz 70fdce1 (Teil a nicht blind). Anlass: Entscheidung des Autors nach k384, Up gegen Down als Ladungsanteil im Block zu lesen.
- **Aufbau:** Feld in ℂ ⊗ 𝕆; Symmetrien Farbe, Oktonion-Konjugation und J, komplex-linear fortgesetzt; alle Invarianten bis Grad 4 gezählt (7 vom Grad 2,
  33 vom Grad 4).
- **Befund:** Die komplexe Konjugation tauscht die Ladungen 0 mit 1 und ⅓ mit ⅔. J tauscht im Farblosen ebenfalls 0 mit 1, erhält im Farbblock aber die
  Ladung. Deshalb gibt es genau eine hermitesche Form, die Ladungen verschieden gewichtet, und sie sitzt im Farbblock.
- **Leptonen:** Neutrale und geladene Leptonen haben denselben Massenterm; 45° (K = ⅔) ist für jede Invariante stationär. Passt zu H180.
- **Quarks:** V = (A ± C)t + (B ± D)t², t = sin²θ. Up und Down dürfen verschiedene Winkel haben. Die Daten verlangen a/b = −1,1085 (d) und −1,2489 (u);
  mit D = 0 ist der ladungsungerade Anteil 6 % des geraden. **Zwei freie Verhältnisse für zwei Winkel: angepasst, keine Vorhersage.**
- **Urteile:** a bestätigt, c bestätigt, d verträglich ohne Bestätigung. b nach dem vorab festgelegten Kriterium **widerlegt**: Im Farblosen gibt es eine
  unter komplexer Konjugation ungerade Form, Im(x₀² + x_U²). Sie ist bilinear, verschwindet auf den Ladungs-Eigenzuständen und gewichtet die Ladungen
  nicht (nachträglich festgestellt); in der engeren Fassung „hermitesch“ trägt die Aussage.
- **Bericht:** Mit antilinear fortgesetztem J wäre θ_u = θ_d erzwungen; die Daten wählen die komplex-lineare Fortsetzung.
- Grenzen: ein Feld je Sektor, Grad ≤ 4, Winkel bei M_Z, δ nicht behandelt. Offen: was die Stärke der ladungsungeraden Form festlegt.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/ladung_h182/`.

### Die endliche Symmetrie S₃ der Sedenionen verknüpft die Farbblöcke, gibt aber keine Zahl für Up (26.11.2026, Erkundung k384)
Nicht blind. Anlass: in k380 offen gelassene Frage nach den endlichen Automorphismen von 𝕊.
- **Die Gruppe:** Neben G₂ hat 𝕊 genau sechs endliche Symmetrien (S₃): die Drehung ψ um 120° zwischen 𝕆 und 𝕆·ℓ und das Vorzeichen ε von 𝕆·ℓ
  (Python und Wolfram exakt).
- **Verknüpfung:** Die zwei Farbblöcke aus k380 sind die zwei Komponenten eines S₃-Dubletts, ebenso das Paar (e₇, e₁₅). Ungebrochene S₃ gäbe beiden
  Blöcken denselben Massenterm, in der Lesart „Block = Quarktyp“ also K_u = K_d (gemessen 0,8876 gegen 0,7478).
- **Brechung:** Die Ladungsrichtung U = e₇ bricht S₃ auf ℤ₂ = {1, ε}. Dabei werden vier Koeffizienten frei; einer ist der Unterschied der zwei
  Farbblöcke. **Eine Zahl für Up folgt nicht.**
- **Zusammen mit dem Tausch:** Unter S₃ und allen drei Tauschen J_k bleiben nur zwei Massenterme, einer für alles Farblose, einer für alle Farbe.
- **Einwand gegen „Block = Quarktyp“:** Die Ladung Q₀ trennt die Farbblöcke nicht. Jeder Block trägt ⅓ und ⅔; die Ladungen 0 und 1 liegen beide in
  {1, U}; die zweite farblose Ebene trägt ⅓ und ⅔. Das stützt H180 (Neutrinos in derselben Ebene wie die geladenen Leptonen) und schränkt k380 ein:
  Mit der Ladung als Unterscheidung gibt es vier Sektoren schon auf ℂ ⊗ 𝕆. Offen (Weggabelung für den Autor): Up gegen Down als Block (S₃-Brechung)
  oder als Ladungs-Eigenraum innerhalb eines Blocks.
- Grenzen: nur Formen vom Grad 2; Aut(𝕊) = G₂ × S₃ aus der Literatur; Ladung in der k85-Form.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/sedenion_symmetrien_k384/`.

### Die Mischungsdaten legen K der Neutrinos selbst auf ⅔ fest (26.11.2026, Test H180, k381)
Vorab-Notiz 3495a67. Anlass: Weggabelung aus k380 (K_ν durch J gedeckt oder frei).
- **Blind gerechnet:** Mit freiem K_ν wählen R und die drei Winkel ρ_ν = 0,99, also K_ν = 0,660; erlaubt (Δχ² < 4) ist K_ν von 0,634 bis 0,701.
  **Die Daten stützen K_ν ≈ ⅔.** Die Setzung aus H99/H100 und H176 ist damit innerhalb des Modells geprüft.
- **Lesart:** Die Neutrinos sitzen wie die geladenen Leptonen am J-Fixpunkt, also in derselben farblosen Ebene. Die zweite farblose Ebene von HS(4) wird
  für sie nicht gebraucht.
- **Zweite Möglichkeit für θ₁₃:** K_ν = 0,629 ohne jede Drehung bei den geladenen Leptonen gibt χ² = 8,2 (trägt knapp), mit sin²θ₂₃ = ½ und
  sin²θ₁₂ = 0,318. Der Kandidat H176 sagt 0,4954 und 0,3019. JUNO trennt die beiden.
- Grenzen: Ein-Feld-Form und Richtung der Drehung aus H173 bis H176; keine Übertragung in den Materie-Frame.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/neutrino_k_h180/`.

### HS-Stufe der Sektoren: erst HS(4) bietet vier Sektoren, J legt genau einen fest (26.11.2026, Erkundung k380)
Nicht blind. Strukturrechnung auf 𝕆 und 𝕊 unter Farbe, Konjugation und Tausch J.
- **HS(3) = 𝕆:** eine farblose Ebene {1, e₇} und ein Farbblock. Platz für ein Lepton und einen Quarktyp.
- **HS(4) = 𝕊:** zwei farblose Ebenen ({1, e₇} und {e₈, e₁₅}) und zwei Farbblöcke. Das sind vier Sektoren mit je eigenem Massenterm, wie ν, e, d, u.
  Die beiden Farbblöcke sind durch keine der benutzten Symmetrien verknüpft: Die zwei freien Quarkzahlen haben einen Platz, aber keinen Wert.
- **J legt nur den Sektor mit Kopienrichtung U fest** (J² = +1 nur auf {1, e₇}). Das passt zur Messlage: Genau ein Sektor ist bei K = ⅔ gemessen.
- **Weggabelung für den Autor:** Sitzen die Neutrinos in der zweiten farblosen Ebene, ist die Setzung K_ν = ⅔ (H99/H100, H173 bis H176) durch J nicht
  gedeckt. Sitzen sie in derselben Ebene wie die geladenen Leptonen (Lesart seit H99), bleibt sie gedeckt.
- Grenzen: nur quadratische Formen; endliche Automorphismen von 𝕊 nicht einbezogen.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/hs_stufe_k380/`.

### Was die übliche Physik für Up gegen Down erwartet (26.11.2026, Test H179, k379)
Vorab-Notiz a986b29. Auftrag des Autors: zuerst die Standarderwartung prüfen.
- **Eichladungen** wirken generationsblind und ändern K, ρ, δ nicht. Im Standardmodell sind die Yukawa-Kopplungen freie Zahlen; für Up gegen Down gibt es
  keine Standardvorhersage. Ein-Parameter-Gesetze in der Ladung (Verhältnis 2 oder 4) und ein gemeinsames Potenzgesetz tragen nicht.
- **Georgi-Jarlskog** (m_b = m_τ, m_s = m_μ/3, m_d = 3m_e) ist die einzige parameterfreie Standardrelation. Sie sagt für die Down-Quarks K = 0,7454,
  δ = 0,1051, θ = 48,03° voraus. Gemessen: 0,7478 / 0,1001 / 48,11° bei M_Z und 0,7362 / 0,1071 / 47,71° bei 2·10¹⁶ GeV.
- **Urteil nach den vorab gesetzten Kriterien: widerlegt** (K 6,7σ daneben im Bereich hoher Skalen; einzelne Massenverhältnisse 5 bis 24 % daneben).
  Zugleich liegt die Relation in K und δ auf 0,3 bis 5 %, näher als alles andere Geprüfte.
- Nachträgliche Lesart, kein Ergebnis: Die Faktoren 3 und ⅓ sind die Farbzahl; der J-Abstand der Down-Quarks (3,1°) entsteht fast ganz aus ihnen.
  Der Up-Sektor bleibt ohne Beziehung.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/standardphysik_h179/`.

### Der Farbanteil ist nicht frei, und die Farbrichtung verschiebt δ nicht (26.11.2026, Erkundung k378)
Nicht blind. Nachprüfung der Setzung aus H178c.
- **Farbanteil:** Die Farbsymmetrie (Derivationen von 𝕆, die e₇ festhalten) lässt genau 1 und e₇ fest. Ein Farbtriplett liegt deshalb ganz in den sechs
  Farbrichtungen. Der in H178c gesetzte gebrochene Farbanteil je Sektor hat keine Grundlage; diese Lesart ist zurückgenommen. H178a und H178b bleiben.
- **Folge:** Die Farbe trennt Up und Down nicht. Jeder Quarktyp braucht ein eigenes Koeffizientenverhältnis im Potential. Die Quarkwinkel sind zwei freie Zahlen.
- **Phase:** Der kubische Term der Albert-Algebra ist für gleich ausgerichtete Nebendiagonalen cos 3φ, für jede Richtung. Die Farbrichtung allein verschiebt δ nicht.
- **Stellgrößen:** Besser als (K, δ) ist (ρ, x) mit x als Abstand vom masselosen Punkt: e (1; 0,040), d (1,115; 0,063), u (1,290; 0,005). Der kleine Wert
  von δ bei den Quarks ist überwiegend eine Folge des größeren ρ.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/farbanteil_k378/`.

### Der Frame-Tausch legt den Winkel nur für farblose Felder fest (26.11.2026, Test H178, k377)
Frage aus k376: Was bricht J nur bei den Quarks? Antwort: nichts muss J brechen. Vorab-Notiz 93e6e75 (Teil a nicht blind).
- **Exakt:** Mit U als der Einheit, die die Farbe festhält, ist J in der farblosen Ebene {1, U} eine Spiegelung (J² = +1) mit Fixpunkt 45°, auf den
  sechs Farbrichtungen aber eine Vierteldrehung (J² = −1) ohne Fixrichtung.
- **Potential:** Das allgemeinste J-invariante Potential bis Grad 4 legt θ = 45° (K = ⅔) nur für Felder ohne Farbanteil fest. Mit Farbanteil hängt der
  Winkel von zwei Koeffizienten ab.
- **Angepasst, nicht hergeleitet:** Die Größe der Abweichung (3,1° und 7,2°). Zwei Messgrößen, zwei Koeffizienten, dazu eine gesetzte Regel für den
  Farbanteil je Sektor. Farbe allein reicht nicht, weil Up und Down dieselbe Farbe und verschiedene Winkel haben (92σ).
- Offen: der Farbanteil je Sektor und die beiden Koeffizienten; die Phase δ ist nicht behandelt.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/farbe_h178/`.

### Quarks einzeln justiert: K ≠ ⅔ ist ein Bruch des Frame-Tauschs, nicht der Dreiersymmetrie (26.11.2026, Erkundung k376)
Nicht blind. Frage: Welche Eingabe schiebt K bei den Quarks von ⅔ weg?
- **Als Winkel:** K = (1 + tan²θ)/3. Leptonen θ = 45° (Fixpunkt des Frame-Tauschs J), Down 48,1°, Up 52,2° (bei M_Z).
- **Exakt:** Wollte man K ≠ ⅔ durch einen Bruch der Dreiersymmetrie auf einem J-symmetrischen Baumwert erzeugen, wäre dessen Stärke festgelegt:
  ‖B‖² = 9K − 6, also 0,85 (Down) und 1,41 (Up). Für die ganze CKM-Matrix reichen 0,16. Dazu kämen Drehungen von 10° bis 27° je Sektor, die sich zwischen
  Up und Down aufheben müssten.
- **Lesart:** Die Quarks brauchen zwei getrennte Eingaben: einen J-Bruch, der die Dreiersymmetrie erhält (3,1° und 7,2°), und einen kleinen Bruch der
  Dreiersymmetrie für die Mischung. Bei den Leptonen fehlt die erste. Offen: warum J nur bei Quarks gebrochen ist (Kandidat Farbe, nicht geprüft).
- Nachträgliche Zahlenvergleiche (K_d nahe ¾, K_u nahe 8/9; J-Bruch gegen δ) tragen nicht.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/quarks_k376/`.

### Die Phasenhalbierung zwischen den Sektoren ist keine Regel (26.11.2026, Test H177, k375)
Aus k374 war aufgefallen, dass sich die Phase δ von Sektor zu Sektor grob halbiert (ν 0,480, e 0,222, d 0,100, u 0,052). H177 prüft, ob das bei einer
gemeinsamen Skala exakt wird. Vorab-Notiz 0887d27; die Beobachtung selbst war nachträglich, blind war nur das Laufen oberhalb von M_Z.
- **Widerlegt in beiden Fassungen.** Weder δ_d = δ_e/2, δ_u = δ_e/4 noch δ_d = π/24, δ_u = π/48 wird zwischen M_Z und der Planck-Skala erreicht
  (bestes gemeinsames I: beide 9,6σ daneben; Baumwerte über 22σ).
- **Grund:** Unter der QCD ändern sich K und δ bei gemeinsamer Skala gar nicht. Oberhalb von M_Z verschiebt nur die Top-Kopplung die Verhältnisse, über
  eine einzige Zahl I ≤ 0,134. Dabei steigt δ_d (0,1001 auf 0,1077) und fällt δ_u (0,0518 auf 0,0484): gegenläufig, also grundsätzlich kein gemeinsamer Punkt.
- **Was bleibt:** Die vier Quarkzahlen sind fast starr gegen die Skala (δ um 7 %, K um 1 bis 2 % über 17 Größenordnungen). K_d ≈ 0,74, K_u ≈ 0,89,
  δ_d ≈ 0,10, δ_u ≈ 0,05 müssen als solche erklärt werden. Kein K erreicht ⅔. Die Zählung der Stellgrößen je HS-Stufe aus k374 ist nicht berührt.
- Grenzen: eine Schleife, Top-Dominanz, nur Standardmodell-Inhalt.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/konfigurationen_h177/`.

### Konfigurationen je Sektor: zwei Stellgrößen für die Massen, ein Bruch gleicher Größe für beide Mischungen (26.11.2026, Erkundung k374; H176 festgeschrieben)

**Erkundung, nicht blind; alles angepasst, nichts hergeleitet.** Auftrag des Autors: erst je Teil das System justieren, dann die Konfigurationen nebeneinanderlegen und die HS-Stufe beachten.

- **Massen:** Je Sektor zwei Stellgrößen, Koide-Wert K und Phase δ. Neutrinos (K = ⅔ gesetzt; 0,480), geladene Leptonen (⅔; 0,222), Down (0,748; 0,100), Up (0,888; 0,052), Quarks bei M_Z und skalenabhängig.
- **Mischungen:** CKM hat den Baumwert Einheitsmatrix (beide Quarksektoren zirkulant in derselben Basis), PMNS tribimaximal. Der kleinste Term, der die Dreiersymmetrie bricht und die Messwerte trifft, hat die Norm 0,157 (CKM, Down), 0,166 (CKM, Up) und 0,075 (PMNS, geladene Leptonen); ohne den Versatz der Neutrinos wären es bei PMNS 0,164. Er ist überall überwiegend reell symmetrisch (83 bis 98 %). Die CKM-Winkel sind klein, weil die Quarkmassen weit auseinanderliegen, nicht weil der Bruch klein wäre.
- **HS-Stufen (Abzählung):** hermitesche 3×3-Formen über ℝ, ℂ, ℍ, 𝕆: 6, 9, 15, 27; davon brechen 4, 6, 10, 18 die Dreiersymmetrie. Eine reelle zirkulante Form kennt nur δ = 0 oder π/3; jede gemessene Phase braucht mindestens ℂ. Nur die Neutrinos (reell, nicht zirkulant) haben eine Massenform, die schon auf HS(0) Platz hat. Der imaginäre antisymmetrische Anteil der Mischungen existiert erst ab HS(1).
- **Nachträgliche Beobachtung, kein Befund:** δ halbiert sich grob von Neutrinos über geladene Leptonen und Down zu Up (0,480 / 0,222 / 0,100 / 0,052 gegen π/6, π/12, π/24, π/48 = 0,524 / 0,262 / 0,131 / 0,065). Skalenabhängig, an vier Punkten abgelesen, nicht getestet.
- **H176 (festgeschrieben, Vorab 06f0743):** Der Ein-Zahl-Kandidat aus k373 mit x = 0,04478 sagt sin²θ₁₂ = 0,3019, sin²θ₁₃ = 0,0223, sin²θ₂₃ = 0,4954, δ_CP = ±77,7°, Summe der Neutrinomassen 59,4 meV. Prüfung an künftigen Daten; nicht blind gegenüber den heutigen.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/konfigurationen_k374/` und `notes/research/hilbert_shift_felder_2026_11_24/mischung_h176/`.

### Mischung: ein Term aus der Ladungsrichtung ist möglich, aber nicht nötig; die Eingaben zerfallen in zwei Gruppen (26.11.2026, Test H175, Erkundung k372, Nachtrag k373)

**Test H175. Ergebnis: a verträglich, aber nicht ausgezeichnet (blind); b trägt nicht (blind); c mit x nicht entschieden, mit x_R ein verträglicher Fall unter 16 (blind).** Geprüft wurde die Kopplung zwischen s und v bei den geladenen Leptonen: imaginär antisymmetrisch, ungerade unter A, zwei Richtungen K₁, K₂.

- **a:** Mit zwei freien Zahlen (κ₁ = 0,029, κ₂ = 0,042) χ² = 2,0; sin²θ₁₃ und sin²θ₁₂ getroffen, sin²θ₂₃ +1,4σ. Zwei andere Symmetrieklassen passen ebenso gut (χ² = 0,6 und 0,0).
- **b:** Eine Richtung allein reicht nicht (K₂: θ₁₃ getroffen, θ₁₂ +2,5σ).
- **c:** Feste Stärken ±tan x, ±tan 2x in vier Richtungen. Mit x aus den Leptonen kein verträglicher Fall; mit x_R einer: κ = tan x_R in Richtung (K₁ + K₂)/√2.
- **Erkundung k372 (nicht blind), welche Eingabe was bewirkt:** Von den acht Termen, die ℤ₃ brechen können, bewegen drei (S⁺b, S⁻q, K₂) θ₁₃ und lassen die Massenstruktur unberührt; fünf (S⁺c, S⁺d, S⁻p, K⁺, K₁) bewegen θ₁₂ und verschieben Koide-Wert und Phase des zirkulanten Teils. Man braucht je eine aus beiden Gruppen. Die stochastische Suche bevorzugt keine Symmetrieklasse; der kleinste Term, der alle Winkel trifft, hat die Norm 0,06 und nur 16 bis 18 % Anteil in der Ladungsrichtung.
- **Nachtrag k373 (nachträglich):** Eine einzige Zahl x für R, die Stärke κ = tan x in Richtung (K₁ + K₂)/√2 und alle drei Winkel gibt χ² = 2,9 bei vier Messgrößen (ohne Term 67), mit x = 0,0448 ± 0,0009. Der Versatz der geladenen Leptonen (0,0396) liegt 5,7σ daneben. Die Richtung wurde nach Ansicht der 16 Fälle gewählt; das ist kein Test. Daraus prüfbar: sin²θ₁₂ = 0,302, sin²θ₂₃ = 0,495, |sin δ_CP| = 0,977.
- **Grenzen:** Alle Stärken und die Richtung sind angepasst, nicht hergeleitet. Keine Maske gerechnet. OP3 und OP4 bleiben offen.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/mischung_h175/` (Vorab-Notiz 9135e83, Ergebnis-Notiz, k371, k371b Wolfram, k372, k373, Ausgaben).

### Mischung: eine Beimischung der neutralen Form liefert die nötige kleine Drehung nicht (26.11.2026, Test H174, k370)

**Test H174. Ergebnis: a bestätigt (nicht blind), b nicht verträglich (blind; nach dem Wortlaut des Kriteriums „nicht entschieden“), c widerlegt (blind).** Nach k369 bräuchten θ₁₃ und θ₁₂ eine e–μ-Drehung der geladenen Leptonen um 0,045 bis 0,052. Geprüft wurde der einzige nicht zirkulante Baustein, den der Aufbau ohne neue Zahl schon enthält: eine Beimischung der neutralen Form, M_e ∝ Ĉ + η·N̂.

- **b:** η = ±tan x, ±tan 2x, Massen exakt angepasst, alle Zweige. Kein Zweig verträglich. Der beste (η = −tan 2x) hat sin²θ₁₃ = 0,0218 (−1,1σ), aber sin²θ₁₂ = 0,371 (+10,6σ) und sin²θ₂₃ = 0,537 (+4,0σ). Auch ein frei gewähltes η erreicht nur χ² = 115.
- **c:** Zirkulant und neutrale Form am Baumpunkt, η allein aus m_e/m_μ: kein Fall mit θ₁₃ innerhalb 3σ, m_τ mindestens 6 % daneben. Widerlegt.
- **a, der eigentliche Befund:** Der nötige Term hat das e–μ-Element 0,0516 (in Einheiten von λ_μ − λ_e), ist zu 99,7 % nicht zirkulant und steht rund 78° gegen die neutrale Form (Überlapp 0,08). Er hat einen reellen symmetrischen und einen gleich großen imaginären antisymmetrischen Anteil. Eine reelle Form kann den zweiten nicht liefern.
- **Exakt:** Jede Drehung der geladenen Seite, die eine Funktion von N̂ ist, ändert nur Phasen, keinen Winkel.
- **Grenzen:** Widerlegt ist diese Konstruktion, nicht jede Drehung. Die Stärken von η und die gleiche Normierung waren Setzungen. Keine Maske gerechnet. OP3 und OP4 bleiben offen.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/mischung_h174/` (Vorab-Notiz d1aebfe, Ergebnis-Notiz, `k370_test_h174.py`, `k370b_kontrolle.wl`, Ausgaben).

### Mischung: die Abweichung bei θ₁₃ ist eine Lücke im Phasenversatz, Faktor 1,5 bis 1,64 (26.11.2026, Erkundung k369)

**Erkundung, nicht blind (keine Vorab-Notiz).** Fortsetzung von H173: Wie groß ist die Abweichung, und woher kann sie kommen?

- **Größe:** sin²θ₁₃ = 0,014263 gegen 0,02248 ± 0,00056 (−14,7σ), Messung/Vorhersage 1,576 ± 0,039; im Drehwinkel 11,94° gegen 15,05°. In der Ein-Feld-Form hängt θ₁₃ nur am Versatz x = π/6 − δ_ν. Die Mischung verlangt x_th = 0,0649 ± 0,0018, die Massen geben x = 0,0396 (geladene Leptonen) bzw. x_R = 0,0434 ± 0,0021 (aus R) her. Faktor 1,64 bzw. 1,50; x_th − x_R liegt 7,7σ auseinander. Eine einzige Phase trägt nicht beides.
- **Exakt (Wolfram):** tan² 2φ = 3 tan²(δ_ν + 2π/3) − 1 hängt nicht vom Koide-Wert der Neutrinos ab.
- **Vier mögliche Quellen, jeweils nur als Größenangabe:** (a) Koide-Wert der Neutrinos frei: K_ν = 0,629 statt ⅔ (ρ = 0,942 ± 0,007), Massen 0,12 / 8,68 / 50,09 meV, Summe 58,9 meV. (b) Ungleiche Diagonale: d − f = 4 bis 5 %. (c) Maske mit kleinem ε ≈ 0,02 bis 0,03 statt 0,6175 (χ² 6 bis 7,5); das postulierte ε bleibt weit weg (χ² ≈ 11 000). (d) Drehung der geladenen Leptonen (e–μ) um 0,045 bis 0,052 mit freier Phase: χ² = 2,3 bei drei Messgrößen und zwei Parametern, sin²θ₁₂ = 0,3036; mit genau √(m_e/m_μ) = 0,0695 käme sin²θ₁₂ = 0,284 (JUNO −3,0σ).
- **Unterscheidung:** (a) und (b) behalten TM1 und damit sin²θ₁₂ = 0,318 beim gemessenen θ₁₃ (JUNO +2,25σ); bestätigt JUNO 0,3036 genauer, fallen beide. (d) löst diese Spannung mit, kostet aber zwei freie Zahlen.
- **Grenzen:** Alle vier Kandidaten sind nachträglich angepasst und haben mindestens so viele freie Zahlen wie erklärte Messgrößen; keiner ist hergeleitet. Die geladenen Leptonen sind im Aufbau zirkulant, ihr eigener Versatz erzeugt keine Drehung; (d) bräuchte einen Term, der ℤ₃ bricht. OP3 und OP4 bleiben offen.

Quelle: `notes/research/hilbert_shift_felder_2026_11_24/mischung_h173/k369/` (Ergebnis-Notiz, `k369_abweichung.py`, `k369b_exakt.wl`, Ausgaben).

### Mischung: mit der Ein-Feld-Form folgt der Drehwinkel aus der Neutrino-Phase; Baumwert tribimaximal, die Zahl für θ₁₃ stimmt nicht (26.11.2026, Test H173, k368)

**Test H173. Ergebnis: a bestätigt (nicht blind), b widerlegt (erwartet), c widerlegt (blind), d nicht verträglich (blind).** Strang 3: Legt die Algebra den freien Drehwinkel der Mischung fest? In k262 (Majorana-Neutrinos auf dem Realteil, ℤ₃ und ungerade ℤ₂) blieb ein Winkel frei, θ₁₃.

- **Zusatzforderung:** Ein-Feld-Form für das neutrale Feld, N = a·𝟙 + Nebendiagonale, also gleiche Diagonale (k278, H158). Dann hat N drei Parameter, und mit dem Brannen-Spektrum (H99) folgt der Winkel: tan² 2φ = 3 tan²(δ_ν + 2π/3) − 1, sin²θ₁₃ = sin²φ/3, sin²θ₁₂ = 1 − 4/(5 + cos 2φ), θ₂₃ = 45°, |sin δ_CP| = 1 (Wolfram exakt).
- **Struktur:** Am Baumwert δ_ν = π/6 ist die Mischung exakt tribimaximal (θ₁₃ = 0). θ₁₃ entsteht erst durch den Versatz x, und nur für δ_ν < π/6. Ein Parameter steuert Massenverhältnis und θ₁₃.
- **Zahl:** Mit x = 0,0395773 aus den Leptonen ist sin²θ₁₃ = 0,01426 gegen 0,02248 ± 0,00056 (−14,7σ); sin²θ₁₂ = 0,3237 (JUNO +3,1σ). Mit der Maske ε = artanh β_sym (Variante A, 288 Fälle) liegt kein Fall innerhalb 3σ. Ein freies x passt nicht zu R und θ₁₃ zugleich (χ² = 57,6).
- **Status.** Die Verbindung „ein Versatz für Massen und Mischung“ ist in dieser Form quantitativ widerlegt; als Struktur (Baumwert tribimaximal) bleibt sie eine Lesart. Die Ein-Feld-Form ist eine Setzung. OP3 und OP4 offen; kein Guard berührt. Notizen: `notes/research/hilbert_shift_felder_2026_11_24/mischung_h173/`.

### Quarks als Prüfstein: die Zuordnung Ladung ↔ Phasenlage gilt für Quarks nicht (26.11.2026, Test H172, k367)

**Test H172. Ergebnis: a widerlegt (nicht blind bezüglich der Daten, Erwartung vorab notiert).** Regel aus H168 bis H171, auf Quarks ausgedehnt: Phasenlage χ(Q) = |Q|·π/4 mit dem Versatz x. Vorhersage: Down-Quarks δ nahe π/12 (0,222 bis 0,301), Up-Quarks δ nahe 0 oder π/6.

- **Daten (wie H1, k14):** δ_d = 0,100129 ± 0,000953 bei M_Z (0,110 bei Standardskalen), δ_u = 0,051806 ± 0,000483 (0,075). Der nächste Kandidat liegt 128σ (Down) und 25σ (Up) entfernt; mit negativer leichtester Wurzel 71σ und 35σ.
- **Einschränkungen:** K = ⅔ gilt für Quarks nicht (0,73 bis 0,89), und δ hängt von der Skala ab (Up: 0,052 → 0,075). Das ändert das Urteil nicht.
- **Lesart:** Die Größe, die zwischen neutralem und geladenem Lepton-Sektor umschaltet, ist nicht |Q| mit linearem Gesetz. Die Lepton-Lesart selbst (unter H99) ist nicht berührt. Eine Herleitung der Lepton-Phase muss erklären, warum sie für Quarks nicht gilt; Kandidat ist die Farbe (H127, H125). Offen.
- **Status.** OP3 und OP4 offen; kein Guard berührt. Notizen: `notes/research/hilbert_shift_felder_2026_11_24/delta_h172/`.

### Zwei Achteldrehungen: r13 legt K = ⅔ fest, H170 den Sektorschritt; zusammen der Oktant (26.11.2026, Test H171, k366)

**Test H171. Ergebnis: a, b, d bestätigt (nicht blind, exakte Nachprüfung), c bestätigt (Sedenionen).** Frage nach H170: Ist die Achteldrehung zwischen neutralem und geladenem Feld dieselbe wie Ψ = exp(uπ/4) aus r13 neu?

- **Nein, zwei verschiedene Drehungen.** Als Dreiervektor (A, B cos δ, B sin δ) gelesen ist r13 die Drehung um π/4 von der Singulett-Achse weg (K = 1/(3 cos² θ), also ⅔, δ frei) und H170 die Drehung um π/4 in der Dublettebene (δ verschoben, K fest). In den Sedenionen erzeugt die Verdopplungseinheit e₈ den Azimut (e_i·e₈ = e_{i+8}), die polare Einheit u liegt in einer Kopie. Die Drehungen vertauschen nicht; zusammen sind sie eine Drehung um 62,80°.
- **Gemeinsam.** Beide haben die Form exp(Einheit·π/4) und sind Fixachsen eines Tauschs: J (Singulett gegen Dublett) und Cσ (Spin 2 gegen Spin 1). Am Baumpunkt des geladenen Sektors ist z = (a/√2)·exp(jπ/4): Betrag aus r13, Phase aus H170, Gewichte (½, ¼, ¼). Auf einem der zwei Zweige ist das der Oktant mit Eigenwert 0 (masseloses Elektron, H101).
- **Status.** K = ⅔ und c = 1 kommen nicht aus einer Operation. J ist Postulat, für Cσ im geladenen Sektor fehlt der Grund. Bilanz nach H167 bis H171: Die Setzung wurde viermal umformuliert, nicht entfernt; offen sind die Tauschsymmetrie Cσ und der Versatz x. OP3 und OP4 offen; kein Guard berührt. Notizen: `notes/research/hilbert_shift_felder_2026_11_24/delta_h171/`.

### c mal −i: aus der Drehung wird ein Schub mit Minkowski-Signatur, aus dem neutralen der geladene Term (26.11.2026, Test H170, k365)

**Test H170. Ergebnis: a bis d bestätigt (nicht blind, exakte Nachprüfung); e: Vorhersage „kein Treffer“ nach dem eigenen Kriterium verfehlt, der Beinahe-Treffer ist als Gleichung ausgeschlossen.** Fragen des Autors: Was wäre, wenn wir c mit −i multiplizieren? Und: Hinge das mit der Zeit zusammen, hätten wir den ersten Teil eines Minkowski-Raums. Python und Wolfram unabhängig.

- **Was −i tut.** Mit c = ic′ wird 1 + c·e₇ zu 1 + c′·(i e₇). Der Operator i e₇ ist der aus dem Chiralitätsprojektor (r42, r51) und quadriert zu +1. Die Abbildung c ↦ −ic hat Ordnung 4 mit der Bahn i → 1 → −i → −1; der Projektor (c = i) geht auf c = 1. Fixpunkt ist c = 0, die neutrale Lesart.
- **Minkowski-Signatur.** Auf der Ebene (1, i e₇) ist die Norm a² − b² statt a² + b². Die Ladungsmischung ist dort ein Schub mit c′ = tanh ε und relativistischer Addition; Tr Z² = 2(1 − c′²)|x|². Die Chiralitätsprojektoren sind der Lichtkegel c′ = ±1. **Nicht gezeigt** ist, dass diese Ebene ein Stück Raumzeit ist; die Rechnung gibt eine Signatur, keine Zuordnung zur Zeit. Kandidat, kein Ergebnis.
- **Beide Sektoren aus einer Form.** Am Projektorpunkt ist die quadratische Form holomorph, G = −(s + iv)² = −r²e^{2iδ}. Der Realteil ist der neutrale Term (c = 0), der Imaginärteil der geladene (c = 1); jede reelle Mischung ist eine Phasenlage, −r² cos 2(δ − χ) = Re[e^{−2iχ}G]. −i dreht δ um π/4, gefaltet die Verschiebung π/12 aus H99. Am Feld ist das eine Achteldrehung e^{−iπ/4}, die Wurzel der Tachyon-Abbildung, nicht diese selbst.
- **Zahlenvergleich.** arcsin β_sym − arctan β_sym = 0,0792660 liegt 6,9·10⁻⁴ neben tan 2x = 0,0793204 (Schwelle 10⁻³, vorab zu weit gewählt; unter 10⁻⁴ kein Treffer). Als Gleichung gäbe das m_μ/m_e = 207,08 gegen 206,768, also ausgeschlossen. Der Versatz x folgt nicht aus β_sym.
- **Status.** Offen bleibt, warum der geladene Sektor den Imaginärteil liest (eine Achteldrehung am Feld; ob sie die aus r13 neu oder der Oktantschritt ist, ist nicht geprüft), und die Zahl x. OP3 und OP4 offen; kein Guard berührt; keine neue Datenvorhersage. Notizen: `notes/research/hilbert_shift_felder_2026_11_24/delta_h170/`.

### Projektor und Ladungsmischung: der Projektor gibt c = i, nicht c = 1; c = 0 und c = 1 sind die Fälle fester σ-Parität (26.11.2026, Test H169, k364)

**Test H169. Ergebnis: a bis d bestätigt (nicht blind, exakte Nachprüfung); e: Vorzeichen nicht festgelegt.** Frage nach H168: Erzwingt der Chiralitätsprojektor ½(1 + iL_e₇) aus r42 die Ladungsmischung c = 1 im geladenen Sektor? Python (sympy) und Wolfram unabhängig, alle Nullreste symbolisch.

- **Antwort: nein.** In der Familie 1 + c·e₇ gilt 1 + ce₇ = (1 − ic)P + (1 + ic)P̄. Der Projektor ist der komplexe Punkt c = i. Dort sind Tr Z² = 0, Tr Z⁴ = 0 und der Spin-1-Term (1 + c²)v² ≡ 0; nur die kubische Norm bleibt (N = 8i·xyz). ½(1 + e₇) ist kein Projektor. Die Vermutung aus k278 („Projektor gäbe a = 1“), in H167 als Lesart benutzt, ist widerlegt.
- **Was c ist.** Ein reelles Feld hat beide Chiralitätsanteile; δ ist die halbe relative Phase. Bei c = 0 stehen sie in Phase, bei c = 1 um eine Vierteldrehung versetzt.
- **Was c = 0 und c = 1 auszeichnet.** −cos 2(δ − χ) = [(c² − 1) cos 2δ − 2c sin 2δ]/(1 + c²). Rein σ-gerade genau für c = 0, rein σ-ungerade genau für c = ±1. Für c = 1 ist der Term (s² + v²)/2 − sv, invariant unter Cσ, dem Tausch von Spin-2- und Spin-1-Anteil. σ und C sind die Strukturabbildungen des Verdopplungsschritts (k282). Das passt zu H166 (δ als σ-ungerader Dipol).
- **Sektoren (unter H99).** Neutral = σ-gerade ist natürlich, wenn σ die Ladungskonjugation ist. Geladen = rein σ-ungerade ist nicht hergeleitet. Nachträglich: Die Verschiebung π/12 aus H99 ist modulo Faltung genau der Tausch „gerade gegen ungerade“; beide Sektoren haben dieselbe Beimischung tan 2x = 0,0793204.
- **Status.** Die Setzung c = 1 ist umformuliert (Cσ-Symmetrie des geladenen Terms), nicht entfernt. OP3 und OP4 offen; kein Guard berührt; keine neue Datenvorhersage. Notizen: `notes/research/hilbert_shift_felder_2026_11_24/delta_h169/`.

### Skala und Sektoren: c = 0 neutral, c = 1 geladen gibt die Verschiebung π/12; der gemeinsame Versatz kommt nicht aus einer festen Skala (26.11.2026, Test H168, k363)

**Test H168. Ergebnis: a, b, c bestätigt (nicht blind), d, e bestätigt (blind).** Frage des Autors: Hängt die Skala mit den Sektoren zusammen, es könnte beides sein. Gelesen als Fermionsektoren. Alles steht unter H99 (Brannen-Form mit K = ⅔ für Neutrinos).

- **Unterschied der Sektoren.** Mit dem Spin-1-Term allein hängt das Minimum nur an der Ladungsmischung: c = 0 gibt π/6, c = 1 gibt π/12. Der Abstand π/12 ist die Verschiebung zwischen Neutrino- und Lepton-Phase aus H99, die bisher nicht hergeleitet war. Lesart: neutral c = 0, geladen c = 1.
- **Gemeinsamer Versatz.** δ_e = π/12 − x, δ_ν = π/6 − x mit x = 0,0395773. Die Neutrino-Daten verlangen x_ν = 0,0434 ± 0,0021 (1,8σ, das ist H99 in anderer Form). Unter acht Kandidaten {0, π/12, π/6, π/4} ± x liegt nur π/6 − x innerhalb 3σ.
- **Skala.** Mit gemeinsamem Λ wäre der Versatz im Neutrinosektor um (Σ√m_ν/Σ√m_ℓ)² = 3·10⁻¹¹ kleiner, also null; dann wäre R = 0,0407, 23σ neben den Daten. Der Versatz ist dimensionslos, oder die Skala wächst mit dem Sektor (Λ_s ∝ v_s), was auf dasselbe hinausläuft. Dass Phase und Versatz über elf Größenordnungen in der Masse gleich bleiben, ist ein Hinweis auf eine skalenfreie Bestimmung.
- **Offen.** Der Versatz x selbst: keine von 360 nativen Kombinationen trifft (nächste γ_M/6, relativ 2,3·10⁻⁴, das ist H102).

Einordnung: Die offene Wahl ist eine Zahl für beide Sektoren. Gesetzt sind c = 0 und 1 und die Brannen-Form für Neutrinos. OP3 und OP4 bleiben offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/delta_h168/`.

### Skala als Setzung: Der Spin-1-Term gibt mit c = 1 den Oktanten; die Skala wählt den Zweig und hebt das Elektron (26.11.2026, Test H167, k362)

**Test H167. Ergebnis: a, b, c, d2 bestätigt (nicht blind), d1 bestätigt (blind, kein Treffer).** Der Autor hat für diesen Schritt die Skala als Setzung gewählt. Gesetzt sind außerdem das Postulat J und c = 1.

- **Zwei Terme sehen die Phase** (k282): die Konjugation, r² cos 2δ, und der Spin-1-Term, r² sin²(δ − χ) mit χ = arctan c. Die Ladungsmischung c verdreht den zweiten gegen den ersten. Das ist der unter der Konjugation ungerade Beitrag, den H166 verlangt.
- **Oktant.** Mit c = 1 liegt das Minimum des Spin-1-Terms allein bei δ = π/12 oder π/4. δ = π/12 ist der Oktant: det W = 0, das Elektron ist masselos. Der Oktant folgt hier aus c = 1; c = 1 selbst ist gesetzt (Projektor-Lesart aus r42, offen seit k278).
- **Skala.** Unter J ist bei Ordnung 2 nur die Norm erlaubt; die δ-Terme haben Ordnung 4 und sind dimensionslos. Bis Ordnung 4 sind δ und δ + π exakt entartet, mit verschiedenen Spektren. Erst Ordnung 6 (1/Λ²) wählt, und derselbe Term hebt das Elektron (nachträglich): δ* verlangt β₃v₀²/(α′Λ²) = −0,0852. Skalenfrei ohne Konjugationsterm wäre das Elektron masselos.
- **Zweiter Weg.** Der Konjugationsterm hebt das Elektron ebenfalls: δ = π/12 − ½ arctan(α/α′), m_e/m_τ ∝ (α/α′)², nötig α/α′ = 0,0793204. Unter 42 nativen Kandidaten trifft keiner (nächster 1/(4π), 0,32 % daneben).

Einordnung: Der Fit aus H155 ist durch ein kleines Verhältnis ersetzt, das nicht hergeleitet ist. Offen sind der Grund für c = 1 und die Wahl zwischen Konjugationsterm und Skala als Quelle der Elektronmasse. OP3 und OP4 bleiben offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/delta_h167/`.

### Phase der Brannen-Form: ⅔ und 2/9 gelten nicht beide exakt; exakt 2/9 gibt kein polynomiales Potential; die Maske erzeugt die Phase nicht (26.11.2026, Test H166, k359)

**Test H166. Ergebnis: a, b, c bestätigt (nicht blind), d bestätigt (blind, kein Treffer).** Frage des Autors: Was legt die Phase der Nebendiagonale in der Albert-Algebra fest (offen seit H158)? Rückwärtssuche in vier Teilen.

- **Zielwert.** m_μ/m_e ist auf 2·10⁻⁸ gemessen und braucht m_τ nicht. Mit K = ⅔ exakt folgt δ* = 0,2222220471 (2/9 − 1,75·10⁻⁷). Mit δ = 2/9 exakt folgt K = ⅔ − 1,42·10⁻⁷. Beide zugleich exakt geben m_μ/m_e = 206,770316 statt 206,7682827(46), das sind 442σ. Unter dem Postulat J ist also δ* das Ziel. Die τ-Masse trennt die Lesarten nicht (1776,9690 gegen 1776,9665 MeV). Der relative Abstand 7,9·10⁻⁷ ist kleiner als (α/π)²; ob 2/9 exakt gilt, ist ohne Theorie der Korrekturen nicht entscheidbar.
- **Notwendige Bedingung.** Ein isolierter stationärer Punkt eines polynomialen Potentials mit algebraischen Koeffizienten hat algebraisches tan δ. tan(2/9) ist transzendent (Lindemann–Weierstraß). Alle bisherigen Wege konnten 2/9 daher nur annähern. Exakt 2/9 verlangt eine transzendente Zahl im Koeffizientenverhältnis oder einen Mechanismus, in dem der Winkel linear entsteht (Fluss, Holonomie).
- **Bedeutung.** W = a + 2r cos(Θ + δ) mit Θ = (2π/3)L_n, dem Erzeuger des Zyklus. In Spin-1-Sprache W = c₀ + D·L_n² + B·L_n mit tan δ = −√3 B/D: δ ist der unter der Konjugation ungerade Dipol entlang der Zyklusachse. Das τ ist der Zustand m = 0, Elektron und Myon sind m = ∓1. Eichinvariant ist nur der Fluss Φ = 3δ.
- **Maske.** Mit festem ε₀ = artanh β_sym = 0,6175296 erzeugt die Maske in Form K und in der linearen Form aus keinem von sechs nativen Winkeln das Lepton-Spektrum (0 von 24), und rückwärts gehört zum Lepton-Spektrum kein Paar mit K₀ = ⅔. Nur Form S erhält K, und dort ist δ in jedem Frame gleich.

Einordnung: Die offene Wahl ist eine reelle Zahl, der Dipol gegen den Quadrupol. Eine Herleitung braucht einen Term, der unter der Konjugation ungerade ist und entlang der Zyklusachse zeigt. OP3 und OP4 bleiben offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/delta_h166/`.

### Woher β_sym kommt: eine Gleichung, drei Zutaten; die Überlapp-Schließung erzwingt den Hopf-Wert, nicht den gemessenen (26.11.2026, Test H165, k356; Runde r66)

**Runde v4.10.0-r66** hält H164 und den Teil K-e von H161 im Companion fest: β_sym = |⟨K₁|S⟩|, der Boost mit β_sym trägt den R-Zustand auf die Besetzungen des Materie-Zustands (θ_H → 2α, cos 2α = 1/γ_L). Gesetzt und benannt: Lesart C (Hopf-Sphäre als Himmelskugel), der Gegenpol als zweite Auslese, das Dephasieren. Kein Guard berührt.

**Test H165. Ergebnis: widerlegt** (überwiegend nicht blind). Frage des Autors: Woher kann 0,5493 kommen, und wieso müsste das folgen?

- **Woher:** γ_L ist die Wurzel von Σ_{k≥1} 2^(1 − γ_L·√(k(k+2)/3)) = 1, also γ_L = 1,8646997646 und β = 0,5494056410 (0,5493482 im Bestand kommt aus gerundeten Eingaben). Drei Zutaten: Gewicht 2 je Spin, Fläche √(j(j+1)), ein Bit bei j = ½. Mit j + ½ statt √(j(j+1)) wird γ_L = 2 exakt (k245).
- **Sichtung:** 37 frühere Versuche, keiner leitet β_sym her (`notes/research/op1_herkunft_beta_sym_h165/Sichtung_Herleitungsversuche.md`).
- **Überlapp-Schließung:** Für kohärente Zustände des Spins j ist |⟨j; K₁|j; S⟩| = β^{2j}. Σ_j 2β^{4j} = 1 gilt genau bei β² = ⅓. Die Zwei-Auslesen-Lesart erzwingt also den Hopf-Wert. Nachträglich gefunden: γ_L = 1 + Σ_{j≥½} 2β^{4j} als Identität für jedes β.
- **Zahlenkandidaten:** keine Identität. Unerklärte Treffer auf 5·10⁻⁴: 2^(1−γ_L) = 0,549161 gegen β, und 1/⟨c⟩ = 0,658150 gegen artanh(1/√3). Beide sind als Identität ausgeschlossen.
- **Kegel:** 1/√3 ist der Kosinus des Kegelwinkels eines Spins ½ im Vektormodell; der doppelte Winkel ist der Tetraederwinkel.
- **Bilanz der Setzungen:** Das Ziel ist selbst eine gesetzte Eingabe (Verhältnis zweier Literaturwerte). Gesetzt sind die U(1)-Zählung, das Casimir-Spektrum, die Ein-Bit-Einheit und die Zuordnung zu den Frames. Die offene Wahl heißt seit r63 unverändert „Zählregel“. Weggabelung für den Autor: die Zählregel als Postulat annehmen oder weiter nach ihrer Herleitung suchen. **OP1 bleibt offen.**

### β_sym als Überlapp zweier Auslesen: Winkel-Lesart und Geschwindigkeits-Lesart sind dieselbe Aussage (26.11.2026, Test H164, k355)

Folgetest zu H161. **Ergebnis: trägt teilweise** (überwiegend nicht blind). (a) Der Winkel θ = 113,355°, bei dem zwei Auslesen den Überlapp β_sym haben, ist das Supplement des Hopf-Winkels θ_H = 66,645° aus `thm:bsym-hopf`: Die zwei Auslesen sind der reine Hopf-Zustand K₁ und der Gegenpol S. Unter 78 Paaren benannter Zustände ist der Überlapp nur für dieses Paar (und seine Bilder unter Tausch und Tachyon-Abbildung) identisch β: bestätigt. (b) Der Boost, der K₁ und S auf Gegenpunkte legt, hat die Geschwindigkeit β_sym und die Rapidität ε = artanh β_sym der Maske (H45); zwei Frames mit ±β haben den relativen Lorentz-Faktor γ_L = (1 + β²)/(1 − β²), und sech 2ε = 1/γ_L (r24.3): bestätigt. Die Gleichsetzung „Versatz = sin(θ_H/2)“ im Beweis von `thm:bsym-hopf` ist damit in der Himmelskugel-Lesart ein Satz der Aberration. (c) Die gleichgewichtete Mischung der zwei Auslesen hat Bloch-Länge β, nicht 1/γ_L: widerlegt. (d) Unter dem Boost wird der Winkel zwischen Pol und Hopf-Zustand von θ_H zu 2α mit cos 2α = 1/γ_L (66,64° → 57,56°; tan α = β, Kickwinkel aus r27), und die Besetzungen des Bilds entlang der Achse des Polbilds sind exakt die des Materie-Zustands, (1, β²)/(1 + β²); am Hopf-Wert (⅔, ⅓) → (¾, ¼), das Zahlenpaar aus dem Statusvermerk zu `thm:bsym-hopf` (r17, r61). Die Bilder der Äquatorpunkte liegen auf keinem benannten Winkel: nach Wortlaut des Kriteriums widerlegt.

Einordnung: Der Statusvermerk hält fest, dass `thm:bsym-hopf` einen R-Zustand als Materie-Versatz liest; H164 gibt die Abbildung dazwischen an. Am Hopf-Wert 1/√3 ist θ der Tetraederwinkel (vier gleichwinklige Auslesen, vollständige Messung eines Qubits), Erkundung ohne Wertung. Gesetzt: die Lesart „Hopf-Sphäre = Himmelskugel“, der Gegenpol als zweite Auslese, das Dephasieren. Alle Aussagen sind Identitäten in β; **β_sym wird nicht hergeleitet, OP1 bleibt offen**, kein Guard berührt. Notiz: `notes/research/beta_sym_ueberlapp_h164/Ergebnis_H164_Beta_sym_Ueberlapp_zweier_Auslesen.md`.

### Runde r65: Ladungsachse und Ladungstyp; das relative CP-Vorzeichen ruht auf einer benannten Setzung (26.11.2026)

H162 (k360) und die Erkundung k361 stehen als Runde **v4.10.0-r65** im Companion. Die Runde rechnet nichts Neues; sie hält die Befunde mit Beweis und Prüfung fest und schränkt einen Satz aus r59.6 ein.

- **r65.1 (H162a):** Die Ladung Q_u hat für jede Achse u in Im H_n dasselbe Spektrum 0 (2), ⅓ (6), ⅔ (6), 1 (2), vertauscht mit der Farbe und erfüllt Q̄ = 1 − Q. Grund: H_n ist assoziativ.
- **r65.2 (H162b, c):** Weg A (zwei Generationen), die Familien-su(2) und H125 Stufe A gelten für jede Achse. Die Achse geht nicht ein.
- **r65.3 (H162d, e):** e₈ ist nur dadurch ausgezeichnet, dass die Ladung mit ψ vertauscht. e₇ (und jede Kopienachse) ist dadurch ausgezeichnet, dass die Ladung die oktonionische Ladung ihrer Kopie fortsetzt. Beides zugleich leistet keine Achse.
- **r65.4 (k361, Erkundung, nur numerisch):** Es gibt genau zwei Ladungstypen, mit Links- oder mit Rechtsmultiplikation. Auf den Quarks vertauschen beide Seiten mit Ladung und Farbe, mit entgegengesetzter Orientierung. Trägt dieselbe Seite die Familie in beiden Sektoren, sind Leptonen und Quarks entgegengesetzt orientiert; mit verschiedenen Seiten sind sie gleich orientiert.
- **Einschränkung von r59.6:** Das relative Vorzeichen hängt nicht an i ↦ −i, nicht an der Achse und nicht am Ladungstyp. Es hängt an der Setzung „dieselbe Seite der Multiplikation trägt die Familie in beiden Sektoren“ (in r65 „S-side“ genannt). Sie ist naheliegend, folgt aber nicht aus Ladung und Farbe allein.
- **Status:** H125 Stufe B (sin δ_PMNS < 0, Frist 31.12.2035) bleibt offen und hängt jetzt an S1 und an dieser Setzung. CT-003 bleibt Platzhalter. Es bleiben zwei Generationen, nicht drei. OP3 und OP4 offen, kein Guard berührt.
- **Physik-Artikel:** Abschnitt 4 (Weg A, CP-Vorzeichen), Abschnitt 9 und der Anhang A sind in der Repo-Quelle angepasst (50 Seiten). Die Zenodo-Fassung 1.0.0 ist unverändert.
- **Nicht gerechnet:** ob eine Wirkung (W1/W2, Yukawa-Konnektoren) die Seite festlegt.

### Test H162: Weg A und das relative CP-Vorzeichen hängen nicht an der Achse e₈ (26.11.2026, k360, weitgehend nicht blind)

Offener Punkt aus r64.2: H130 stützt die Ladungsachse e₈ (CT-003) nicht. Bestehen Weg A und H125 Stufe A auf e₇? Gerechnet wurde die Ladung in der Form von r13.1 mit beliebiger Achse, Q_u = P₀(½ − (i/2)L_u)P₀ + ⅔P₃ + ⅓P₃̄.

- **H162a bis c bestätigt:** Für u = e₇ (und für jede Einheit u in Im H_n) trägt ℂ⊗𝕊 zwei vollständige Generationen, die Rechtsmultiplikationen R_e7, R_e8, R_e15 vertauschen mit Ladung und Farbe, und die Familien-su(2) ist auf Leptonen und Quarks entgegengesetzt orientiert (Bargmann ¼ − i/4 gegen ¼ + i/4, 24 + 24 Zuordnungen). Grund: H_n ist assoziativ, der farbige Teil der Ladung hängt nicht von u ab.
- **H162d bestätigt:** Q_{e7} setzt die oktonionische Ladung Q₈ der Kopie 𝕆₀ exakt fort; Q_* (e₈) tut das nicht (Leck² = ½).
- **Was e₈ auszeichnet,** ist allein [Q, ψ] = 0. Unter e₇ ist ψ keine Symmetrie der Ladung; die Aussagen von r13.1 bis r13.3 über ψ auf dem neutralen Kern gelten dort nicht in dieser Form.

**Nachtrag, Erkundung k361 (26.11., nicht blind):** Neben dem Linkstyp gibt es genau einen zweiten Ladungstyp, Q^R_u mit Rechtsmultiplikation; er erfüllt dieselben Bedingungen. Auf den Quarks vertauschen L_x und R_x beide mit Ladung und Farbe, mit entgegengesetzter Orientierung. Trägt eine native Multiplikation die Familie auf dem ganzen Träger, sind Leptonen und Quarks entgegengesetzt orientiert (für beide Typen und jede Achse). Nimmt man für die Sektoren verschiedene Seiten, sind sie gleich orientiert. Das relative Vorzeichen von H125 Stufe A hängt also an der bisher nicht benannten Setzung „dieselbe Seite für beide Sektoren“. [Notiz](../notes/research/hilbert_shift_felder_2026_11_24/ladungsachse_h162/README.md)

Damit lässt sich „bedingt unter CT-003“ für Weg A und H125 Stufe A abschwächen zu „bedingt unter der Form Q_u“. Es bleiben zwei Generationen, die Wahl der Achse bleibt eine Setzung (ψ-fest oder kopientreu), H125 Stufe B bleibt offen. Wolfram exakt für a, b, d. Noch keine Runde im Companion. [Ergebnis](../notes/research/predictions/Ergebnis_H162_Ladungsachse_e7_WegA_CP.md)

### Albert-Algebra: δ ist die Phase der Nebendiagonale, 2/9 kommt nicht ohne Fit (26.11.2026, Test H158, k341)

Anlass war die Träger-Tabelle (Physik-Paper, Abschnitt Teilchen): Für die Albert-Algebra standen „order-3 cycle“, „reference at the magic angle“ und „K = 2/3“ als nicht untersucht. Ergebnis: Der Zyklus der Ordnung 3 ist der Platztausch P aus A₄. Ein P-invariantes Vakuum ist eine Zirkulante W = a·1 + bS + b̄S², in H₃(𝕆) liegt es immer in einem H₃(ℂ). Ihre Eigenwerte a + 2|b| cos(arg b + 2πk/3) haben genau die Brannen-Form. Damit ist δ die Phase der Nebendiagonale, tan δ = v/s (imaginärer zu reellem Anteil, Spin 1 zu Spin 2 der Familien-SO(3)). Der symmetrische Eigenvektor von P steht im magischen Winkel zu den Plätzen. K = ⅔ heißt gleiche Norm von Spur- und Nebendiagonalanteil, das ist der Tausch J; unter dem Postulat also Fixpunkt, sonst Bedingung. Weil A₄ auf der Nebendiagonale nur Vorzeichenpaare wechselt, sind cos 2δ ab Ordnung 4 und cos δ, cos 3δ ab Ordnung 6 erlaubt. Drei verschiedene Massen entstehen so schon aus Ordnung 4 und 6. δ = 2/9 verlangt aber ein Koeffizientenverhältnis; unter 720 vorab festgelegten einfachen Werten trifft keiner (nächster −3√3, 0,19 % neben dem nötigen −5,186, in δ 368σ). Die Ladungsmischung c dreht nur die Phase.

Einordnung: Die Zellen der Tabelle sind für die Albert-Algebra gefüllt, „K = 2/3“ mit Status „unter Postulat“. Offen bleibt, was v/s festlegt. OP3 und OP4 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H158_Albert_Zyklus_und_delta.md`.

### Postulat J: nur gerade Ordnungen, N(W) verboten, im Drei-Felder-Modell bleibt δ am Rand (26.11.2026, Test H157, k340)

Der Autor nimmt vorerst das Postulat an (Tausch J als Symmetrie, Gleichberechtigung von Materie- und Tachyon-Frame). Im Drei-Felder-Modell wirkt J in jeder Ebene durch das Vakuum als φ ↔ r bei festem δ. Ergebnis: Erlaubt sind nur Terme gerader Ordnung. Die kubische Norm N(W) ist in jeder Ebene verboten, der Fit aus H155 über ζN(W) also auch. Der niedrigste Term mit cos 3δ ist φ³C₃ (Ordnung 6), der niedrigste mit cos² 3δ ist φ⁶C₃² (Ordnung 12). Bis Ordnung 10 liegt δ deshalb in jedem Minimum mit φ ≠ 0 bei 0 oder π/3, mit Spektren 1 : 0,0147 : 0,0147 bzw. 1 : 1 : 0,0589. Drei verschiedene Massen brauchen hier Ordnung 12 und eine Skala Λ ≈ 0,76 v.

Einordnung: K = ⅔ ist unter dem Postulat gesichert, δ nicht. H158 zeigt, dass die Nebendiagonale der Albert-Algebra die Lage ändert. OP3 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H157_Postulat_J_und_delta.md`.

### Gedankenexperiment mit zwei Proben am Kern: keine Kreisbahn; RAID-Bild trägt für zwei Köpfe, nicht für einen (26.11.2026, Tests H160, H161 und H163, k351–k354)

Vier Folgeideen des Autors zum Faden H159. **H160 (widerlegt, teilweise nicht blind):** Zwei Proben werden am Punkt größter Annäherung an einen Kern angehalten, von dort wird je eine Probe zum anderen Punkt geschickt, und so fort; Vermutung: Die addierten Auslesen erzeugen eine stabile Kreisbahn. Gerechnet in der Ebene mit Newtonscher Punktmasse und drei Geschwindigkeitsregeln (Python; Wolfram-Gegenprobe der Bahnstücke auf 10⁻¹⁹). Ergebnis: Kollaps in den Kern in 37,5 % (Regel E, kein Lauf mit r∞ > 0), 97,2 % (Regel V) und 100 % (Regel B) der Läufe; keine Kreisbahn, keine Anziehung. Grund: Der Punkt größter Annäherung liegt nie weiter außen als der Start, und stehen bleibt der Radius nur bei tangentialem Start, was für zwei verschiedene Punkte nicht an beiden zugleich geht ((P₂ − P₁)·P₁ + (P₁ − P₂)·P₂ = −|P₁ − P₂|²). Die Zielregel nimmt Drehimpuls weg. Die Schwarzschild-Variante endet immer im Einfang; ein harter Kern hält beide Auslesen auf seiner Oberfläche fest, mit startabhängigem Winkel (0,28° bis 177°). *Nachträglich:* Im skalenfreien Grenzfall und für gleiche Radien gilt exakt P₁′ = cos²(Δ/2)·P₂: Der Winkel Δ zwischen den Auslesen bleibt, der Radius schrumpft je Schritt um cos²(Δ/2). Ein „Kreis“ entsteht nur im Grenzfall Δ → 0, und dort laufen die Punkte zugleich nach innen (r ∼ 1/(2n), Δ ∼ 2/√n).

**H161 (trägt teilweise, überwiegend nicht blind):** Der Spinor als zweigeteilter Lesekopf, dessen Auslesen per XOR den Datenstrom rekonstruieren (RAID5), mit einer Verbiegung der Geometrie für nicht gegenüberliegende Punkte und einem virtuellen dritten Objekt. Übersetzung: Spinor = Qubit, Platte = Pauli-Auslese (Qiskit für die Messabläufe, Wolfram exakt). (a) Die Pauli-Etiketten bilden GF(2)² mit X ⊕ Z = Y: bestätigt. (b) Zwei Köpfe: (XX)(ZZ) = −YY, das YY-Bit ist in allen Läufen XX-Bit ⊕ ZZ-Bit ⊕ 1, auch für Zufallszustände: bestätigt. (c) Ein Kopf, X dann Z dann Y: Trefferquote ½, es fehlt genau ein Bit (das Vorzeichen von y): widerlegt. (d) Peres–Mermin-Quadrat: keine der 512 klassischen Belegungen erfüllt alle sechs Paritätsprüfungen (höchstens fünf), die Messung erfüllt alle sechs; es gibt keinen festen Datenstrom hinter den Auslesen: widerlegt. (e) Zu zwei Richtungen im Winkel θ legt ein Lorentz-Boost mit β = cos(θ/2) (Möbius-Abbildung der Kugel, kreistreu) sie auf Gegenpunkte; erhalten bleibt die invariante Masse M² = 2E₁E₂(1 − cos θ), und der Spinor-Überlapp ist |⟨ψ₁|ψ₂⟩| = β: bestätigt. Das dritte Objekt hat damit zwei Fassungen: die dritte Platte (Parität) und die Ruhemasse des Paares.

**H163 (trägt teilweise, überwiegend nicht blind), Richtigstellung zu H160:** Der Autor meinte nicht, dass die neuen Proben aufeinander zielen, sondern dass die Punkte größter Annäherung neue Startpunkte sind, und fragt nach der Kraft für eine Kreisbahn und nach dem Schwungholen. (a) Bei Newton gibt es keinen kleinsten Abstand: Der Auslesepunkt bleibt stehen oder die Folge fällt gegen null; r_p geht mit dem Stoßparameter gegen null: widerlegt. (b) Für die Kreisbahn ist die Probe am Auslesepunkt um den Faktor √(2 + v∞²·r_p) zu schnell; nötig ist ein Bremsstoß oder eine zusätzliche Anziehung von (1 + v∞²·r_p)-facher Schwerkraft. Für Einfall aus der Ruhe genau √2 und genau die doppelte Schwerkraft, unabhängig vom Radius: bestätigt (21 Fälle, Kreis auf 10⁻¹²). (c) Schwung holen: unter dem Faktor √2 geschlossene Ellipse mit fernstem Punkt r·k²/(2 − k²), bei √2 die Parabel: bestätigt. (d) Mit der Schwarzschild-Bahngleichung gibt es den kleinsten Abstand: Das Verhältnis des Drehimpulsquadrats zur Kreisbahn ist 2(r − 3m)/(r − 2m), also 2 weit draußen und 1 bei r = 4m; dort ist die aus der Ruhe einfallende Probe ohne Zusatzkraft auf der Kreisbahn (für Licht bei 3m). Die Bahn ist instabil: ein kleiner Stoß nach außen gibt die parabolische Flucht, nach innen den Sturz; stabile Kreisbahnen erst ab 6m: bestätigt. Erkundung: Die Summe der Orte zweier gegensinnig umlaufender Proben gleichen Radius ist eine Strecke durch den Kern (Form der Schattenellipse bei μ = 1, als Lesart). Die Schwarzschild-Rechnung ist Lehrbuch-ART, keine Aussage des Modells.

**Erkundung zu den Ideen (1) und (2), ohne Kriterium:** Für „zwei Bahnen am Mittelpunkt vorbei als Bild der Schwerkraft“ ist das Kriterium der Ablenkwinkel des Lichts (skalar 0, Newton 2m/b, ART 4m/b); rechenbar erst mit einer Kopplung an eine Metrik, die das Modell nicht hat (H147: Skalar, kein Graviton). Für „10¹²² als Energie des Trägers“: Die Zahl ist ρ_Planck/ρ_Λ = 8π/(Λ·l_P²) = 8,8·10¹²², bis auf 8π/3 das Quadrat von L/l_P = 1,03·10⁶¹; sie ist ein Dichteverhältnis, keine Energiemenge. Ein Kriterium ist nicht möglich, solange das Modell keine von Λ unabhängige Länge liefert. Gesetzt in allen vier Teilen: die Übersetzung des Bildes; keine Größe des Companion geht ein. Kein Guard berührt, OP1 bis OP5 offen. Notizen: `notes/research/gedankenexperiment_proben_2026_11_26/`.

### Λ im Photon-Frame als Superposition: Netto null ja, γ_L⁵ nein; das HC-Problem am Photon löst sich zur Hälfte (26.11.2026, Test H159, k350)

Idee des Autors: Die zwei Aussagen der Folgerung „Cosmological constant revisited“ (Vakuumdichte im Photon-Frame null und Verhältnis γ_L⁵ zum Materie-Frame; Widerspruch nach v4.9.0-r69.3(c)) sind eine Superposition, mit Erwartungswert null und Anteilen im Verhältnis γ_L⁵. Gerechnet im HC-Formalismus der Feldgleichungs-Erkundungen (ψ = e^{iωt}(a + b·j), μ = b/a; R: μ = 0, M: μ = β_sym², P: μ = 1). **Ergebnis: trägt teilweise** (teilweise nicht blind). (1) Der antilineare Tausch J (z ↦ i·z̄) vertauscht die zwei gegenläufigen Kreisanteile; seine Fixpunkte sind die lineare Polarisation auf der 45°-Linie, und C = ½(1 + J) bildet jeden Zustand genau dorthin ab (Rang 2 von 4). Der Photon-Zustand ist also das Bild des HC. (2) Unter J ungerade ist allein die Ladung Q = ω(a² − b²): bei P Netto null, Anteile ωa² und ωb² gleich groß und nicht null. Alle Energiegrößen sind J-gerade. (3) Keines von 50 vorab festgelegten Verhältnissen (zehn Größen, P oder R gegen M, drei Normierungen) ist γ_L⁵; Lagrange-Größen haben geraden Grad, der Exponent 5 kommt nur aus der Gewichtsregel (v4.8.0-r03.1). Am Fixpunkt ist das Verhältnis der Anteile 1. (4) Mit dem Postulat der Frame-Gleichberechtigung muss das HC-Potential η(B − μ₀²A)² tauschsymmetrisch sein, also μ₀ = 1. Dann ist V(P) = 0 als Summe der Anteile ηf⁴/4, ηf⁴/4 und −ηf⁴/2, und V(M) = V(T) = ηf⁴·(2γ_L/(γ_L² + 1))² = 0,694·V(R). Die Nähe zu 1 − β_sym² = 0,698 (H96) ist keine Identität und keine Behauptung. (5) HC am Photon: In der SU(2)-verträglichen Fassung F wird die Bedingung bei μ → 1 regulär und heißt J_i = 0 (Netto-Ladung null), mit masselosem Licht und ρ = 1; die Rückstellung ist aber erst von vierter Ordnung. Mit dem HC-Potential bleibt bei P kein Eichfeld masselos (Determinante dort am größten; null ist sie bei R).

Einordnung: „Null“ ist eine Netto-Aussage bei P, „γ_L⁵“ eine eingesetzte Brutto-Regel zwischen R und M; es sind zwei Größen und zwei Frame-Paare. Die Entartung des HC bei P löst sich, das Problem des masselosen Lichts nicht. Gesetzt: Photon-Frame = Fixpunkt von J, Form des HC-Potentials, Zuordnung zur Vakuumdichte. Offen: Was den M-Zustand bei μ = β_sym² hält, wenn μ₀ = 1 gilt. Λ bleibt Eingabe, OP5 offen, kein Guard berührt. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/lambda_photon_h159/Ergebnis_H159_Lambda_Photon_Superposition.md`.

### Runde r64 und Berichtigung des Physik-Artikels „One Object, Three Frames“ (26.11.2026, Sammelrunde zu H105 und H128–H136, keine neue Rechnung)

Der veröffentlichte Artikel 1.0.0 wurde Satz für Satz gegen den Companion, das Testregister und die Notizen nach r60 geprüft und im Repo berichtigt (die Zenodo-Fassung 1.0.0 ist unverändert; eine neue Fassung gibt es nur mit Marcs Freigabe). Weil der berichtigte Artikel jetzt auch auf H105 und H128–H136 verweist, stehen diese Befunde als Runde v4.10.0-r64 im Companion, je mit dem Status aus der Ergebnis-Notiz. H137 (Bandschaltung) gehört zur QAM-Linie und ist nicht enthalten.

- **r64.1 (H128):** dim Der(H₃(𝕊)) = 22 = g₂ ⊕ su(3), nicht 17 (H128a widerlegt). Verhältnis der Massenformen Spin 1 zu Spin 2: r(u) = 1 − (1 − u₈²)/10, also 9/10 für die Ladungsrichtung e₇ (bestätigt) und 1 für e₈ (widerlegt). Das Vorzeichen im Potential bleibt offen und wird nicht gesetzt.
- **r64.2 (H130):** Oktonionische, farbstabile Träger gibt es in 𝕊 nur mit Ladungsrichtung senkrecht zur Verdopplungseinheit (u₈ = 0, die drei Kopien); bei u = e₈ sind die abgeschlossenen Algebren nicht alternativ. **Folge fürs Register:** Der Platzhalter CT-003 (Ladungsachse e₈) wird von diesem Befund nicht gestützt. Weg A aus r13 und das relative CP-Vorzeichen aus r59.6 behalten den Status „bedingt unter CT-003“; ob sie auf u = e₇ bestehen, ist nicht gerechnet.
- **r64.3 (H131, H134) mit Frame-Regel:** Die Lesart mit ℤ₃, ℤ₂ und CP aus der Ladung gibt eine Klasse (TM2, δ = 0 oder 180°, sin²θ₂₃ = 0,395 oder 0,605). Als Regel festgehalten (Marc, 25.11.): Vor „von Daten disfavorisiert“ wird die Vorhersage in den Materie-Frame übertragen. Die einzige Abbildung im Bestand, die die Plätze unterscheidet, ist die Maske mit ε = artanh β_sym (H45). Mit ihr ist die TM1-Klasse mit JUNO verträglich (56 Treffer, nur wenn die Maske auch auf Neutrinos wirkt), aber ohne Vorhersage. Das Urteil „steht schlecht da“ zu H131 gilt nur für die nicht übertragene Spalte.
- **r64.4 (H129, H132, H133, H135, H136):** Der rekursive Feldgleichungs-Ansatz auf dem Turm legt keine Skala und keinen Wert fest. H129 und H133 nicht bestätigt, H132, H135, H136 widerlegt. Der Zahlentreffer κ = (γ_L + 1/γ_L)/2 = 1,2004 benutzt γ_L als Eingabe, liegt auf Zufallsniveau und ist kein Beleg.
- **r64.5 (H105):** H105 ist seit dem 16.11. eine vergebene, offene Vorhersage (Flächenschritte 4 ln 2 ℓ_P², Echos nach dem Ringdown, Setzung V1, Frist 31.12.2028). Die Sätze „H105 bleibt frei“ (r18) und „kein Test“ (r24.4) sind überholt.
- **r64.6 bis r64.8 (Präzisierungen älterer Runden, keine Statusänderung):** m_W bei SU(2)-Zählung 82,69 GeV statt 82,68 (r08.3). γ_L = 1,86444 und 1,8645 in v4.9.0-r24.3 und r84.2 sind der Wert zur gerundeten Eingabe 0,2375; ungerundet 1,8647. Koide: K = 0,6666645 ± 0,0000051, 0,43σ unter ⅔; H102 benutzt ρ² = 0,500014 aus m_e/m_μ, nicht ½. **Frame-Abbildungen:** r29.4 ist mit D: z ↦ iz zu lesen (Korrektur v4.9.0-r28). Der Tausch J aus r63 (ψ ↦ Uψ̄) ist antilinear, auf span(1, U) also J_B: z ↦ i z̄ und nicht die Tachyon-Abbildung D; D verschiebt θ um π/2 und hat keinen festen Winkel. „Tausch von Materie- und Tachyon-Frame“ ist die erklärte Lesart aus k297. Am Fixpunkt ist Re Ψ² = 0, aber Ψ² = U ≠ 0: das ist die Grenze zwischen den Klassen, nicht die Nullklasse und nicht der Photon-Eigenframe P. Dorau–Much gilt für ein reelles Skalarfeld in führender Ordnung; die Kette für das Maxwell-Feld in M ist in r07.2 eine Annahme. „Der Kompensator erzeugt das Photon“ (prop:compensator) ist durch r23.2 überholt. H42, H100, H112 und H125 hängen nicht an β_sym.

**Was sich im Artikel geändert hat (Auswahl):** Koide steht jetzt als Mischwinkel π/4 am Fixpunkt des Tauschs unter einem Postulat, δ = 2/9 als Fit, die drei Sedenion-Kopien als drei Lesarten einer Generation, die Generationszahl als Eingabe; „alle bedingten Zahlen ruhen auf β_sym“ ist auf die Werte in OP2–OP5 eingeschränkt; mehrere „gesichert“ tragen jetzt ihre Bedingung (Ladungen in M und T, Dorau–Much, CP-Vorzeichen unter CT-003). Vollständige Liste mit Fundstellen: [Notiz](../notes/research/v4_10_0_r64_nachtrag_audit/README.md). Kein Test, kein Status und kein Guard ändert sich; OP1–OP5 offen.

### Runden r62 und r63: Sedenion-Kopien, Rest-Generation und der Koide-Punkt als Fixpunkt des Frame-Tauschs (26.11.2026, Sammelrunden zu H138–H156)

Auf Marcs Entscheidung vom 26.11.2026 stehen die Tests H138–H156 (k321–k339) jetzt als zwei Runden im Companion. Die Runden rechnen nichts neu; jeder Befund behält den Status, der in seiner Ergebnis-Notiz steht (einschließlich „nicht blind“ und „nachträglich“). Die Einzelbefunde stehen in den Abschnitten darunter. H128–H137 gehören zu anderen Linien und sind nicht enthalten; H157 läuft noch und ist nicht Teil der Runden.

- **r62 (H138–H147, Kopien und Rest):** In 𝕊 gibt es genau drei G₂-stabile Oktonion-Kopien, weil die Abschlussbedingung Im(z³) = 0 kubisch ist (r62.1; H138a, b widerlegt: auf HS(5) 15 Kopien, davon 9 = 3 × 3 oktonionisch). Nullteiler von 𝕊 sind genau die Elemente mit gleichem Gewicht in allen Kopienrichtungen; was über die oktonionischen Kopien hinausgeht, sind Nullteiler-Familien (r62.2). Die drei Kopien haben dieselbe Farbe und je eine Generation, aber keine gemeinsame Ladung und nur 15 von 24 Zuständen: in ℂ⊗𝕊 sind sie drei Lesarten einer Generation, keine drei Generationen (r62.3). Der Rest (Kern) trägt bei drei Kopien nur einen Quark-Satz (r62.4), bei vier Kopien mit Wechselrelation v₁ − v₂ + v₃ − v₄ = 0 auf HS(5) eine vollständige, ladungsstabile Rest-Generation; die Regel lautet Zahl der Rest-Generationen = dim R⁰, höchstens eine bei fünf Kopien (r62.5). Die Rest-Generation trägt keinen eigenen Sektor (r62.6), ist R⁰ ⊗ ℂ𝕆 über einer reellen HS(0)-artigen Linie, aber keine Algebra (r62.7), hat in der Gram-Auslesung den Eigenwert null, und die Kopien-Struktur allein gibt keine Massen (r62.8). Die Linie ist ein neutraler Skalar, kein Spin-2-Graviton; zwischen e₀ und e₇ bleibt ein freier Mischwinkel θ (r62.9).
- **r63 (H148–H156, Koide):** In der Amplituden-Auslesung gilt K = 1/(3cos²θ), also K = ⅔ genau bei θ = π/4 (r63.1). θ = π/4 ist der Fixpunkt des Tauschs J von HS(0)-Einheit und Kopienrichtung, also von Materie- und Tachyon-Frame; ein tauschsymmetrisches Potential ist dort stationär, über Minimum oder Maximum entscheidet das Vorzeichen von 2λ − κ (r63.2). Dieses Vorzeichen folgt aus der Feldgleichung nur mit „skalenfrei und die Skala entsteht“ (κ < 0); dann verschiebt der Fluss K aber startabhängig auf etwa 0,672 (r63.3, r63.4). Die Algebra erzwingt die Schleife über {1, U} nicht; die gemessene Abweichung von ⅔ ist Messrauschen (K = 0,6666645 ± 0,0000051, 0,43σ; r63.5). Mit gesetzter Skala hält die Tauschsymmetrie K = ⅔ am Baumgraph, und das Laufen stört erst in zweiter Ordnung (r63.6). Gleiche Massenterme verlangt die Algebra nicht; sie folgen genau aus J, und J ist kein Automorphismus (r63.7).
- **Ehrlich getrennt:** *hergeleitet* sind K = ⅔ ⇔ θ = π/4 und θ = π/4 als Fixpunkt von J; *Postulat* ist die Gleichberechtigung von Materie- und Tachyon-Frame (Tausch J als Symmetrie), von Marc am 26.11.2026 vorerst angenommen; *gesetzt* sind die Skala, die Amplituden-Auslesung und die Generationszahl; *angepasst* ist δ = 2/9 (ein Parameter R* = −0,00758, CT-002 bleibt Platzhalter). Vorzeichen (2λ − κ, μ², ζ, globale Orientierung) sind nicht gesetzt, beide Fälle sind gerechnet. *Bedingte Vorhersage:* Gilt K = ⅔ exakt für Polmassen, dann m_τ = 1776,969 MeV (heute 1776,93 ± 0,09).

Die Generationszahl bleibt Eingabe, T1 bleibt Vermutung, OP3 und OP4 bleiben offen; kein Guard berührt. Der eigenständige Physik-Artikel ist nachgezogen (Abschnitt oben, r64); das Physik-Paper der v5.4.0 und der Preprint noch nicht. [Runden](../notes/research/v4_10_0_r62_r63/README.md)

### Gleiche Massenterme folgen nicht aus der Algebra, sondern aus dem Tausch J als Postulat (26.11.2026, Test H156, k339)

Nach H155 war μ_A² = μ_B² die einzige Setzung für K = ⅔ neben der Skala. Ergebnis: Die Algebra lässt zwei Massenterme zu, die Norm N und die lichtartige Form ReΨ²; beide sind unter allen Automorphismen invariant (Konjugation, G₂-Stichprobe in den Oktonionen). Gleiche Massen heißt: kein ReΨ²-Term. Von vier Kandidatengruppen in der Ebene {1, U} ist die stetige Drehung exp(αU) zu stark (erzwingt κ = 2λ, kein Koide-Kondensat), die Linksmultiplikation mit U allein zu schwach (erlaubt einen tauschungeraden Quartikterm, der θ von π/4 schiebt). Genau der Tausch J, oder D₄ = ⟨L_U, Konjugation⟩, erzwingt die Form aus H155: gleiche Massen, gleiche λ, κ frei. J ist aber nur eine Isometrie der Norm, kein Automorphismus (J(zw) = J(z)w̄). Der Fluss zieht mit einer Ebenenrichtung schwach zur Tauschlinie (Massen nur für κ < 0), mit zwei Richtungen erzeugt er die Abweichung selbst.

Einordnung: Die offene Wahl ist auf ein Postulat geschrumpft: J als Symmetrie, nach k297 die Gleichberechtigung von Materie- und Tachyon-Frame. Das ist eine Weggabelung für den Autor, keine Rechnung. OP3 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H156_Gleiche_Massenterme.md`.

### Skala als Setzung: Die Tauschsymmetrie hält K = ⅔ ohne schweres U′, δ = 2/9 bleibt ein Parameter (25.11.2026, Test H155, k338)

Der Autor hat für diesen Zweig die Skala als Setzung gewählt. Mit einer Skala sind Massenterme, die kubische Norm N(W) und ein Term sechster Ordnung erlaubt. Ergebnis: Sind Massen- und Quartikterme tauschsymmetrisch (μ_A² = μ_B², λ_A = λ_B), liegt das Minimum für jedes μ² < 0 bei θ = π/4 und K = ⅔; die zweite Ebenenrichtung U′ bleibt dabei ein Goldstone. U′ schwer zu machen geht nur mit ζN(W), und das verschiebt K mit (bei U′ so schwer wie die Skala um einige Prozent). Läuft der Fluss mit zwei Ebenenrichtungen, heben sich Massen- und Quartiklauf in erster Ordnung exakt auf (nicht vorhergesagt); übrig bleibt ein Effekt zweiter Ordnung, und für kleine Kopplungen bleibt K über weite Fenster innerhalb 3σ. Der Term sechster Ordnung erlaubt δ zwischen 0 und π/3; δ = 2/9 verlangt genau einen Parameter R* = −0,00758 (Fit). Unter bekannten Skalen kommt −Σm_ℓ/v auf 0,89 % heran (Zufallserwartung 0,06), liegt in δ aber 63σ daneben. Nachträglich: Mit dem Fit-Wert bleibt K exakt ⅔ und δ = 2/9 im selben Minimum.

Einordnung: Mit Skala tragen Tauschsymmetrie und ein angepasster Parameter alle drei Leptonmassen; das sind so viele Eingaben wie Koide plus Brannen-Phase. Die offene Wahl ist zur Gleichheit der Massenterme gewandert. Gegenbefund bleibt H150b (harte Abschneidung). OP3 offen, kein Vorzeichen gesetzt. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H155_Skala_als_Setzung.md`.

### Die Algebra erzwingt die Schleife über {1, U} nicht; die Abweichung von ⅔ ist Messrauschen (25.11.2026, Test H154, k337)

Zwei Fragen des Autors nach H153. Erstens: Gibt es einen algebraischen Grund, dass im Fluss nur die Unteralgebra {1, U} läuft? Nein. Eine Symmetrie bestimmt, welche Terme im Potential stehen, nicht, welche Felder in der Schleife laufen; die zweite Ebenenrichtung U′ trägt im Koide-Bereich immer bei. Die einzige Drehung, die {1, U} erhält (exp(αU)), lässt U′ neutral und erhält das Potential nur bei voller Norm. Am Gildener–Weinberg-Punkt ist U′ ein Goldstone, läuft im Fluss davor aber masselos mit. Eine Eichung der Ebenen-Drehung frisst den Goldstone, das Eichfeld bricht den Tausch aber zusätzlich (K 0,634 … 1,922 über 40 Starts). Übrig bleiben zwei Setzungen: U′ ist kein Freiheitsgrad, oder U′ ist schwer (braucht eine Skala). Zweitens: Die Abweichung zwischen ⅔ und dem Messwert ist Messrauschen. Mit m_τ = 1776,93 ± 0,09 MeV ist K = 0,6666645 ± 0,0000051, 0,43σ unter ⅔ (der früher benutzte Wert 0,666661 ± 0,000007 beruhte auf m_τ = 1776,86). Der Fehler kommt praktisch ganz aus m_τ; ⅔ exakt verlangt m_τ = 1776,969 MeV. Laufende Massen an einer gemeinsamen Skala verschieben K um etwa +1,2·10⁻³ (wie H1: 0,6678 bei M_Z), der Frame (Form S) und δ tragen nichts bei.

Einordnung: Die Wahl n_B = 1 bleibt eine Setzung und führt auf die Weggabelung skalenfrei gegen Skala als Setzung zurück. Koide gilt für Polmassen; die nächste τ-Massenmessung ist der Test. OP3 offen, kein Vorzeichen gesetzt. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H154_Unteralgebra_und_Abweichung.md`.

### Eine Normierung wählt nur die Startlinie; K = ⅔ exakt nur, wenn die Schleife über die Unteralgebra {1, U} läuft (25.11.2026, Test H153, k336)

Auf Wunsch des Autors wurde geprüft, ob eine aus der Algebra begründete 1:2-Normierung den skalenfreien Fluss auf Koide zieht. Drei Normierungen von A = φ² und B = |y|² (je Komponente; nach der Spur der Auslesung 1/3 : 2/3; über alle drei Kopien) sind Umparametrisierungen: Der Fluss in den umgeschriebenen Kopplungen ist exakt der konjugierte (Nullrest, Python und Wolfram). Sie ändern nur, welcher Start „symmetrisch“ heißt. Weil die β-Funktionen homogen sind, zählt nur der Startstrahl, deshalb geben die ersten beiden dasselbe K. Ergebnis auf je 24 Starts: K 0,678 … 0,978 bzw. 0,560 … 0,678, kein Treffer innerhalb 3σ, θ nicht stabil bei π/4; mit der kubischen Norm (ξ ≠ 0) landet δ weiter auf 0 oder π/3. Läuft die Schleife dagegen nur über die von Ψ erzeugte Unteralgebra {1, U} ≅ ℂ, ist der Tausch eine exakte Symmetrie des Flusses, und jeder symmetrische Start mit κ < 0 endet bei θ = π/4 und K = ⅔ exakt (0,81σ vom Messwert).

Einordnung: Die Normierung allein legt K nicht fest. Die offene Frage verschiebt sich auf die Freiheitsgrade: Erzwingt die Algebra, dass nur {1, U} in der Schleife läuft? Das friert δ ein und ist bisher eine Setzung. OP3 offen, kein Vorzeichen gesetzt. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H153_Normierung_1_zu_2.md`.

### Der vollständige skalenfreie Ansatz: δ landet auf 0 oder π/3, K bleibt startabhängig (25.11.2026, Test H152, k335)

Auf Wunsch des Autors wurde der nach einem Kopplungsterm abgeschnittene Fluss aus H150 vervollständigt: alle Terme vierter Ordnung, die die drei Kopien (Z₃ ⋊ Z₂) zulassen, und die Rückwirkung von HS(3) über vier Felder C (wie H133). Neu ist genau ein Term, ξ·φ·C₃(y), die skalenfreie Form der kubischen Norm; die β-Funktionen schließen (Python und Wolfram gleich). Auf der Kugel geht der neue Term wie ξ cos θ sin³θ cos 3δ, sein Minimum liegt deshalb immer bei δ = 0 oder π/3: In allen 144 Gitterpunkten sind zwei Massen gleich (73-mal δ = 0, 71-mal π/3). K am Gildener–Weinberg-Punkt streut von 0,662 bis 0,818 und hängt von den Startwerten ab; ⅔ liegt im Bereich, ist aber nur mit gewählten Startkopplungen erreichbar. θ liegt nur in 20 von 144 Fällen innerhalb 0,01 von π/4.

Einordnung: Der Fluss wählt eine Brannen-Phase, aber die entartete. Eine Phase zwischen 0 und π/3 bräuchte einen Term sechster Ordnung (cos 6δ, H149), der nicht skalenfrei ist. Das Abschneiden war nicht der Grund für die Verschiebung. OP3 offen, kein Vorzeichen gesetzt. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H152_Erweiterter_Ansatz.md`.

### Hängt die Koide-Verschiebung mit 2/9 oder einer Setzung zusammen? Nein, und die Frame-Differenz hebt sie nicht auf (25.11.2026, Test H151, k334)

Frage des Autors nach H150: ob die Verschiebung des skalenfreien Flusses (K ≈ 0,672 statt ⅔) mit δ = 2/9 zusammenhängt, sonst mit einem der von Hand eingesetzten Werte, oder mit der Frame-Differenz. **δ:** Der Fluss hängt nur von der Norm in der Kopien-Ebene ab und ist unter Drehungen darin invariant; er verschiebt den Polwinkel θ, nie den Azimut δ. **Feste Zahl:** Die Verschiebung hängt von den Startkopplungen ab (ΔK zwischen 0 und 0,011); einen festen Wert gibt es nur als Grenzwert auf dem Fixstrahl λ_A/λ_B = 10/9, K* = 1/3 + √10/9 = 0,6847. Einen Fixstrahl mit κ < 0 gibt es nicht. **Setzungen:** 48 Vergleiche mit Funktionen von 2/9 ohne Treffer; 540 Vergleiche mit 15 Setzungen (β_sym, γ_L, ε, μ, κ, γ_M, γ_T, CT-002, ½, Komponentenzahl …) geben zwei Treffer derselben Zahl (θ* − π/4 ≈ γ_M/18, −0,21 %), im Zufallsbereich (Erwartung 0,58). **Frame:** Form S lässt K unverändert. Ein Frame-Boost erhält ReΨ² und damit den Lichtkegel; der Fluss-Punkt liegt auf der raumartigen Seite und erreicht ⅔ für keine Rapidität (mit artanh β_sym: K' = 0,6718).

Einordnung: Die Verschiebung ist eine Folge der ungleichen Komponentenzahl, kein Hinweis auf 2/9. Koide sitzt genau auf dem Lichtkegel, den nur die Tausch-Symmetrie hält. OP3 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H151_Verschiebung_und_Zwei_Neuntel.md`.

### Folgt das Vorzeichen für den Koide-Winkel aus der Feldgleichung? Nur mit „skalenfrei und Kondensation“ (25.11.2026, Test H150, k333)

Nach H149 hängt, ob θ = π/4 ein Minimum ist, am Vorzeichen von 2a − b. Mit der Zuordnung A = Norm der Vorstufe (HS(0)), B = Norm der Kopienrichtung ist das 2λ − κ, mit κ der Kopplung zwischen Vorstufe und Anhang aus k295/H129. Die Feldgleichung lässt κ frei; mit geeichter U(1) ist 2a − b genau null. **Skala als Setzung:** Koide ist Minimum für das ganze Fenster −2λ < κ < 2λ, kein Vorzeichen wird festgelegt. Mit einer Abschneidung und ungleicher Komponentenzahl (reelle Einheit gegen die Kopien-Ebene) wird der Massenterm tauschungerade, und θ wandert nach cos 2θ = c_L/f², unabhängig von den Kopplungen. **Skalenfrei:** Ein Kondensat am Koide-Punkt gibt es nur für κ < 0 (Klasse (iv), dort entsteht immer eine Skala), und dann ist 2a − b > 0 ohne weitere Wahl. Für 0 < κ < 2λ entsteht keine Skala, die Krümmung geht gegen null. Mit der tatsächlichen Komponentenzahl schiebt der Fluss den Punkt auf K ≈ 0,672 (+0,8 %), mit der ganzen Im𝕆 auf ≈ 0,70; genau ⅔ nur bei gleicher Komponentenzahl. Die HC-Form gibt κ < 0 aus der Beschränktheit, legt das Minimum aber auf tan θ = μ.

Einordnung: Das Vorzeichen folgt aus der Feldgleichung nur, wenn man skalenfrei rechnet und verlangt, dass die Skala durch Kondensation entsteht; die Richtungsentscheidung des Autors entscheidet also mit. Die zurückgestellte Idee I4 (Kondensation als Massenquelle) ist berührt. OP3 offen, kein Vorzeichen gesetzt. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H150_Vorzeichen_2a_minus_b.md`.

### Was θ = π/4 und δ = 2/9 festlegt: Frame-Tausch ja, Phase nein (25.11.2026, Test H149, a nicht blind, k332)

Frage nach H148: Was legt den Mischwinkel θ = π/4 und die Phase δ = 2/9 fest? Rückwärts gesucht wurden stationäre Punkte zulässiger Terme ohne abgestimmte Koeffizienten. **θ:** π/4 ist der einzige Fixpunkt des Tauschs J: ψ ↦ Uψ̄ zwischen HS(0)-Einheit und Kopienrichtung (θ ↦ π/2 − θ). Das ist nach k297 der Tausch Materie-Frame ↔ Tachyon-Frame (μ → 1/μ), und dort ist Ψ lichtartig (ReΨ² = cos 2θ = 0). Für das allgemeine Potential vierter Ordnung ist θ = π/4 genau dann stationär, wenn der tauschungerade Teil verschwindet (eine Bedingung: 2a − 2c + μ₀² − μ₁² = 0). Mit Tausch ist es immer stationär. Ob Minimum oder Maximum, entscheidet allein das Vorzeichen von 2a − b; das Gegenstück ist θ = 0 mit K = ⅓. Der HC bricht den Tausch und gäbe K = 0,364. Bei geeichter U(1) ist θ flach. **δ:** Ein einzelnes Element hat nur N und Re, beide unabhängig von δ. Erst die kubische Norm N(W) = c₀c₁c₂ sieht δ, und zwar nur über cos 3δ. Ohne Anpassung sind ihre stationären Punkte δ = 0 oder π/3 (zwei gleiche Massen) und δ = π/12 mit N(W) = 0, also masselosem Elektron (Oktant, H101). Eine Abtastung von 966 Minima fand bei drei verschiedenen Massen nur π/12. Vier vorab gelistete Strukturwerte liegen 7 bis 32 % neben δ.

Einordnung: θ = π/4 ist auf ein Vorzeichen der Feldgleichung zurückgeführt, das nicht gesetzt wird. δ = 2/9 bleibt eine Anpassung (ein abgestimmter Koeffizient oder die Verschiebung um γ_M/6 aus CT-002). Ein vorab bemerkter Zahlentreffer (−4cos(2/3) ≈ −π) hält nicht (42σ). OP3 offen, Vorzeichen offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H149_Was_legt_Theta_und_Delta_fest.md`.

### Warum die Massen aus den Kopien danebenliegen: Koide braucht den Mischwinkel π/4 (25.11.2026, Test H148, teilweise nicht blind, k331)

Frage des Autors: Warum liegen die Werte aus H146 daneben? Die Gram-Auslesung vergleicht feste Zustände der drei Kopien, deren Überlappung die 120°-Lage aus Im z³ = 0 festlegt (Überlappung² ¼ bzw. 1/16). Koide K = ⅔ braucht Überlappung² ½, also π/4; daran ändern weder Kopienwahl noch Frame-Maske etwas. Nimmt man den freien Mischwinkel θ zwischen der reellen Einheit (HS(0)) und der Kopienrichtung aus H147 hinzu, gibt die Amplituden-Auslesung aus r13/k255 exakt K = 1/(3cos²θ), also K = ⅔ genau bei θ = π/4 (Wolfram exakt), dem im Projekt schon ausgezeichneten Winkel (exp(uπ/4), Oktant). Mit der eingesetzten Brannen-Phase δ = 2/9 stimmen m_μ/m_e und m_τ/m_μ auf 2·10⁻⁵. Der komplexe Ladungszustand (e₀ + i e₇)/√2 gibt dagegen K ≈ 0,34; der Koide-Zustand ist reell und damit zeitumkehrfest.

Einordnung: abgeleitet ist K = ⅔ ⇔ θ = π/4; gesetzt bzw. angepasst bleiben θ = π/4 selbst, δ = 2/9, die Skala und die Auslesung. Die Gram-Variante trifft K bei θ* = 26,2°, aber mit zwei gleichen Massen. OP3 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H148_Warum_Massen_daneben.md`.

### Die HS(0)-Linie des Rests als Graviton? Ein masseloser Skalar, kein Spin 2 (25.11.2026, Test H147, großteils nicht blind, k330)

Idee des Autors: Die verschwindend kleine HS(0)-Linie des Rests könnte das offene Austauschteilchen der Gravitation sein, die Tensorstruktur käme aus dem Raum, und der Skalar könnte zwischen Higgs und skalarer Gravitation mischen. Ergebnis: Die Linie ist neutral und in der Gram-Auslesung exakt masselos, aber unter jeder hier wirkenden Drehgruppe ein Skalar (Spin 0; die Rest-Generation hat unter SO(3) ⊂ SU(3) die Spins 0, 0, 1, 1, Wolfram exakt). Spin 2 gibt es nur im äußeren Tensorprodukt zweier Zustände oder antisymmetrisch über die Ableitungen D_{x,y}, die den Spin-2-Teil von su(3) voll erreichen; das Produkt der Algebra selbst löscht ihn. Zwei Rest-Zustände koppeln gleich stark an alle vier Kopien. Erkundung zum Mischwinkel: Im Rest liegen zwei Skalare, c ⊗ e₀ (reelle Einheit) und c ⊗ e₇ (Ladungsachse); die Ladungsdrehung dreht den einen stetig in den anderen, der Winkel ist unter der Symmetrie frei (wie beim Drehwinkel der Mischung), die Algebra unterscheidet nur die Enden.

Einordnung: eher skalare Gravitation bzw. Dilaton als Graviton; eine symmetrische Spin-2-Kopplung bräuchte die Metrik als eigene Regel (W1/W2). Ob das Ende an e₇ ein Higgs ist, ist nicht gezeigt. OP5 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H147_Rest_als_Graviton.md`.

### Massen aus der Kopien-Struktur? Nein, aber die Rest-Generation ist masselos (25.11.2026, Test H146, teilweise nicht blind, k329)

Frage des Autors: Was passiert, wenn man mit dieser Struktur die Massen ausrechnet? In der Gram-Auslesung (Massenwurzeln = Eigenwerte der Überlappungsmatrix der Generationszustände, r14–r16) geben die Kopien nur kleine rationale Überlappungen (¼, ⅝, −½). Daraus folgt höchstens K = 19/32 (Leptonen) bzw. ½ (Farbe), keine Hierarchie (Faktor ≤ 75 statt 3477), und bei S₃-symmetrischen Auswahlen zwei gleiche Massen (Wolfram exakt). Mit vier Kopien ist die HS(0)-Linie c = (−1, −1, 1, 1) der exakte Nullvektor der Gram-Matrix: Die Rest-Generation ist masselos, die übrigen drei haben K = 59/128 bzw. 11/32. Das Urteil hängt nicht am Frame (für geladene Leptonen ist die Maske eine Ähnlichkeitstransformation).

Einordnung: Ausgabe sind die Z₃-Phase und die masselose Rest-Generation; Eingabe bleiben die Auslesung, K = 2/3, die Brannen-Phase, die Hierarchie und die Skala. OP3 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H146_Massen_aus_Kopien.md`.

### Ist die Rest-Generation wieder ein HS(0)? Nicht als Algebra, aber auf HS(0) gebaut (25.11.2026, Test H145, großteils nicht blind, k328)

Frage des Autors: Könnte die Rest-Generation wieder ein HS(0) sein? Die Rechnung zeigt exakt: Der Rest zerfällt in die sich aufhebenden reellen Einheiten der Kopien (deren HS(0)-Anteil, D⁰ ⊗ e₀) und die Relationen der Richtungen mal Im𝕆. Die vollständige Rest-Generation ist eine ganze Oktonion-Kopie über einer reellen Linie (R⁰ ⊗ ℂ𝕆, Koeffizienten (−1, −1, 1, 1)). Die Linie hat die HS(0)-Merkmale: reell, nur ± als Wahl, zeitumkehrfest, ohne Ladung und Farbe. Ein eigenes HS(0) als Algebra ist der Rest aber nicht: Das Produkt zweier Rest-Zustände verlässt den Rest (bei den H142-Auswahlen ganz), und auf der Linie gibt es bei gleich orientierten Kopien kein Produkt (Σ c³ = 0). Ein neuer Turm wächst daraus nicht. Die Leptonen des Rests entstehen genau dort, wo die aufgehobenen reellen Einheiten mit einer Richtungsrelation zusammenfallen.

Einordnung: Bei gemischten Vorzeichen ist eine Kopie durch Konjugation transportiert (Anti-Isomorphismus); dort gelten zwei Vorab-Formeln nur in berichtigter Form (nachträglich), H145c ist nach Wortlaut widerlegt. Masse nicht berührt; OP3, OP4 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H145_Rest_als_HS0.md`.

### Trägt die Rest-Generation die anderen Sektoren? Nein, sie sieht aus wie eine Kopien-Generation (25.11.2026, Test H144, teilweise nicht blind, k327)

Frage des Autors: Hält die Rest-Generation aus H142/H143 die Generationen der anderen Sektoren (Licht, Tachyon), während die Kopien den Materiesektor bilden? Gesetzt wurde, dass der Faktor ℂ der Zustände der C-Faktor der Frames ist (x = E + iB, wie r51); Sektorgröße s = Σ x_a² über den Imaginärteil (T3) bzw. über alle Koordinaten. Ergebnis: Die Rest-Generation hat dieselbe Signatur wie eine einzelne Kopie, Quarks lichtartig (s = 0), Leptonen |s| = ½ (Wolfram exakt). Die vorab erwartete „Rest = Lichtsektor“-Lesart ist widerlegt (H144c). Die Frame-Abbildungen wirken innerhalb jedes Trägers und verbinden Kopien und Rest nicht; die Zeitumkehr z ↦ z̄ bildet den Rest auf sich ab mit q ↦ 1 − q und ist dasselbe wie der globale Vorzeichenwechsel der Orientierung. Die Sektorgröße folgt aus der Ladung (N(x, y) = 0 außer q + q′ = 1), deshalb lässt sich auch das Leck nicht als Sektorwechsel lesen.

Einordnung: Das Urteil hängt nicht am Frame (|s| ist unter z ↦ iz und z ↦ z̄ gleich), wohl aber an der Setzung „ℂ = C-Faktor“. Das offene globale Vorzeichen ist die Wahl der Zeitrichtung. T1 bleibt Vermutung; OP3, OP4 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H144_Rest_als_Sektoren.md`.

### Fünf Kopien: keine zweite Generation, nur mehr Leck (25.11.2026, Test H143, teilweise nicht blind, k326)

Auf HS(5) wurden alle 126 Auswahlen von fünf der neun Oktonion-Kopien gerechnet, jeweils mit allen 16 relativen Orientierungen. Der Rest (Kern der Abbildung der getrennten Träger in A₅) enthält höchstens **eine** vollständige, ladungsstabile Generation (0, ⅓³, ⅔³, 1), und zwar in 45 Auswahlen. Jede dieser 45 enthält genau eine der 9 Vierer-Auswahlen aus H142; eine neue Generation durch die fünfte Kopie gibt es nicht. Die fünfte Kopie bringt nur einen weiteren Quark-Satz (⅓³, ⅔³ ohne Leptonen) oder leckende Zustände mit Ladung ½ oder irrationalen Ladungen wie (5 ∓ √10)/10 (Wolfram exakt). Exakt bestätigt ist die Regel: Zahl der Rest-Generationen = Zahl der Relationen Σ c_k v_k = 0 mit Σ c_k = 0 (alle 2016 Fälle). Keine gemeinsame Ladung, keine Nullteiler.

Einordnung: Die Generationszahl im Rest ist eine lineare Eigenschaft der Kopienrichtungen und hängt über die Orientierung am offenen Vorzeichen. Nach Abzählen wären zwei Rest-Generationen erst ab sechs Kopien denkbar (nicht gerechnet). Massen und Mischung nicht berührt; OP3, OP4 offen. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H143_Fuenf_Kopien_HS5.md`.

### Noch eine Generation mehr: Mit vier Kopien schließt der Rest auch die Leptonen (25.11.2026, Test H142, teilweise nicht blind, k325)

In den Sedenionen gibt es keine vierte Kopie, deshalb wurden auf HS(5) alle 126 Auswahlen von vier der neun Oktonion-Kopien gerechnet (getrennte Träger, Rest = Kern der Abbildung in A₅). Farbe und Ladungsspektrum je Kopie sind gleich (H142a). Eine gemeinsame Ladung gibt es weiterhin nicht (H142c). Bei linear unabhängigen Richtungen bleiben nur drei Singuletts übrig (H142d). **H142b widerlegt:** In 9 Auswahlen enthält der Rest eine vollständige Generation mit den Ladungen 0, ⅓³, ⅔³, 1 (Wolfram exakt). Sie zerfällt unter der Farbe in 1 ⊕ 1 ⊕ 3 ⊕ 3̄ und ist unter der Ladung exakt stabil. Dazu kommen zwei leckende Singuletts mit ½. Kennzeichen ist die Wechselrelation v₁ − v₂ + v₃ − v₄ = 0, bei der sich auch die reellen Anteile aufheben. Bei drei Kopien (f₀ + f₁₂₀ + f₂₄₀ = 0) geht das nicht, deshalb trägt der Rest in H141 nur Quarks.

Einordnung: Die Orientierung der Kopien wird durch die Automorphismen transportiert. Ein Vorlauf mit willkürlichen Vorzeichen ist offengelegt; bei freien Vorzeichen ändern sich die Fälle, das Vorzeichen bleibt offen bis zur Feldgleichung. Ob die Rest-Generation ein physikalischer Zustand ist, ist nicht gezeigt. OP3 und OP4 bleiben offen, kein Guard berührt. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H142_Vier_Kopien_HS5.md)

### Vierte „Generation“ aus den fehlenden Zuständen: ein Quark-Satz ohne Leptonen (25.11.2026, Test H141, teilweise nicht blind, k324)

Frage des Autors nach H140: Was passiert, wenn eine vierte Generation die restlichen Zustände hält? Nimmt man die drei Kopien als getrennte Träger (24 Zustände) und bildet sie in die Sedenionen ab, bleiben 15 im Bild, und 9 heben sich auf (Kern), dazu fehlt e₈. Der Kern zerfällt unter der Farbe in 1 ⊕ 1 ⊕ 1 ⊕ 3 ⊕ 3̄ (H141a bestätigt). Er ist kein abgeschlossener Sektor: Die Ladung leckt (exakt ½) und das Produkt führt hinaus (H141b bestätigt). Seine Zustände sind keine Nullteiler (H141c bestätigt), und eine gemeinsame Ladung entsteht auch mit ihm nicht. Wolfram exakt: Die auf den Rest gestauchte Ladung hat das Spektrum ⅓³, ½³, ⅔³. Der Farbteil ist ladungsstabil und trägt genau die Quarkladungen ⅓ und ⅔; die drei Singuletts haben nur den Mittelwert ½ und lecken.

Einordnung: Der Rest ist ein stabiler Quark-Satz ohne Leptonen, kein vollwertiges viertes Mitglied. Ob das physikalisch etwas bedeutet, ist nicht gezeigt. OP3 und OP4 bleiben offen, kein Guard berührt. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H141_Vierte_Generation_Rest.md)

### Sind die drei Sedenion-Kopien Generationen? Gleiche Farbe, aber keine gemeinsame Ladung (25.11.2026, Test H140, teilweise nicht blind, k323)

Frage des Autors im Anschluss an H138/H139. Geprüft wurde (1), ob alle drei Kopien dieselbe Eichdarstellung tragen, und (2), ob die Kopienvertauschung S₃ mit der Eichgruppe vertauscht. **Farbe:** su(3) ist für alle drei Kopien exakt dieselbe und vertauscht mit S₃; jede Kopie zerfällt in 1 ⊕ 1 ⊕ 3 ⊕ 3̄ (H140a bestätigt). **Ladung:** Jede Kopie hat mit ihrer eigenen Ladung Q_k (k85-Form) genau das Spektrum einer Generation (H140b bestätigt), aber S₃ verschiebt Q_k nach Q_{k+1}. Eine gemeinsame Ladung α + βL_x + γR_x, die alle drei Kopien erhält, gibt es exakt nicht: Das Leck ist (12|β|² + 12|γ|² − 18 Re β̄γ)(|x|² + x₈²) ≥ 3|x|² (Wolfram; H140c bestätigt). Zusammen überdecken die Kopien nur 15 statt 24 komplexe Zustände. su(2)_L vertauscht auf ℂ⊗ℍ⊗𝕊 per Konstruktion (nicht gerechnet).

Einordnung: In ℂ⊗𝕊 sind die Kopien drei gleichwertige Lesarten einer Generation, keine drei Generationen. Ein möglicher Weg sind getrennte Träger ℂ⊗(O₀ ⊕ O₁₂₀ ⊕ O₂₄₀) mit Ladung je Kopie; dann entscheidet die Kopplung zwischen den Kopien (Ladungserhaltung im Produkt). Nicht gerechnet. Massen, Mischung und Vorzeichen nicht berührt. OP3 und OP4 bleiben offen, kein Guard berührt. [Ergebnis](../notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H140_Kopien_als_Generationen.md)

### Generationszahl aus den Sedenionen: drei Kopien je Verdopplung, darüber nur Nullteiler-Familien (25.11.2026, Tests H138, H139, k321, k322)

Frage des Autors: Erklären die Sedenionen, warum für die Generationen nur 3–4 Kopien entstehen? Gezählt wurden die G₂-stabilen Oktonion-Kopien mit gemeinsamer Eins auf HS(4) bis HS(6). **In 𝕊 gibt es genau drei**, weil die Abschlussbedingung für die Kopienrichtung z = t₁ + i t₂ exakt Im(z³) = 0 ist (Wolfram). Eine vierte Kopie ist dort ausgeschlossen; die drei spannen aber nur zwei unabhängige Richtungen auf (wie K28, Gillard–Gresnigt). Höher wächst die Zahl: HS(5) 15 abgeschlossene Kopien, davon 9 = 3 × 3 oktonionisch (je Verdopplung eine Dreierwahl), HS(6) mindestens 207, davon mindestens 79 oktonionisch. **H138a und H138b widerlegt** (Vorhersage 3^k Kopien und höchstens drei orthogonale). Oktonionische Kopien sind auf keiner Stufe paarweise orthogonal; orthogonale Mengen (2 bei HS(5), mindestens 5 bei HS(6)) bestehen nur aus nicht alternativen Algebren.

Marcs Vermutung, darüber hinaus gebe es nur Nullteiler, wurde als H139 vorab festgelegt. **Bestätigt (H139b, c):** Nullteiler von 𝕊 sind genau die Elemente mit gleichem Gewicht in allen Kopienrichtungen; exakt gilt für x = c e₁ + s e₁₀ det L_x = (c − s)⁴(c + s)⁴(c² + s²)⁴, alle 84 Basis-Nullteiler haben dieses flache Profil. Die Überschuss-Algebren auf HS(5) und HS(6) haben Imaginärteile aus lauter Nullteilern (Familien von Nullteilern). **H139a nach Wortlaut widerlegt:** Diese Nullteiler annihilieren Elemente außerhalb, nicht innerhalb der Algebra.

Einordnung: „3 statt 4“ ist innerhalb einer Verdopplung erzwungen (unter der Setzung G₂-Stabilität). Dass die drei Kopien Generationen sind, ist nicht gezeigt (k255), die Generationszahl bleibt eine Eingabe. Vorzeichen nicht berührt. OP3 und OP4 bleiben offen, kein Guard berührt. [Notizen](../notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/README.md)

### Runde r61: Korrekturen zu r56.4 und r07.4 (25.11.2026, Erkundung, nicht blind, k320)

Anlass ist die Gegenprüfung des englischen Artikels „One Object, Three Frames“. Dabei sind in zwei älteren Runden Formelversehen aufgefallen; Marc hat ihre Korrektur beauftragt. Die alten Runden bleiben unverändert (append-only).

- **r61.1 (zu r56.4):** Die Vakuumdichte ist ρ_Λ = Λ/κ, nicht 3Λ/κ, so wie es r56.2 selbst verwendet. Mit 3Λ/κ passten die beiden Formeln von r56.4 nicht zusammen. Richtig ist x*³ = κρ_M0(1−β²)/(β²Λ). Nur dieser Ausdruck ändert sich, um den Faktor 3. Λ = 3(1−β²)H*² = 2,0944603 H*², die Eindeutigkeit der Epoche, der Tausch von Λ gegen die Epoche (H96), r56.5, r57.1 und r59.5 bleiben, wie sie sind.
- **r61.2 (zu r07.4):** β_sym = √((γ_L−1)/(γ_L+1)) = 0,5494056. In r07.4(c) fehlte die Wurzel; so geschrieben ist der Ausdruck β² = 0,30185, und „Ω_M = β²“ gäbe wörtlich 0,091. Keine Zahl im Bestand wurde mit der falschen Form gerechnet, und die Aussage von r07.4 (der Vorfaktor des Flächengesetzes kürzt sich) bleibt bestehen.

Wolfram exakt (k320). Kein Test, keine Zahl und kein Status ändert sich; kein Guard berührt. [Runde](../notes/research/v4_10_0_r61_korrekturen/README.md)

### Bandschaltung auf Überlagerungen: linear und phasentreu, aber klassisch (25.11.2026, Test H137, nicht blind, k310)

Die reversible Qiskit-Schrittschaltung der Bandmaschine aus 19K–19L (`qam/examples/zuse_machine/machine_qiskit.py`) war bisher nur auf Basiszuständen gelaufen. Test H137 lässt sie auf Überlagerungen von Bandkonfigurationen laufen (Bandlängen 2 und 3, Qiskit; Gegenprobe in Wolfram exakt). Alle Ausgänge entsprechen der vorab offengelegten Erwartung, weil die Schaltung nur aus Toffoli-artigen Gattern besteht.

- **H137a bestätigt:** Die Schaltung ist unitär (eine Permutation der Basis) und bildet jede Überlagerung Σ a_c |c⟩ phasentreu auf Σ a_c |c, f(c)⟩ ab (Treue 1 auf 10⁻¹³ in 400 Zufallsfällen).
- **H137b widerlegt:** Der Folgezustand allein ist nicht kohärent. Die Eingabe bleibt als Kopie stehen und wirkt als Wegmarke; im Ausgaberegister verschwinden alle Nebendiagonalelemente (unter 2·10⁻¹⁵).
- **H137c widerlegt:** Für das Beispielprogramm gibt es keinen unitären Schritt auf dem Band allein: Beim Lesen der Null fällt `scan` mit einer schon haltenden Konfiguration zusammen (4 bzw. 12 Kollisionen, n·2ⁿ⁻¹). Mit einer umkehrbaren Regeltabelle geht es über den Bennett-Schritt (Orakel, Tausch, inverses Orakel): Hilfsregister kehrt auf |0⟩ zurück, Reinheit 1.
- **H137d:** Mit dem Kopf in Überlagerung entsteht Verschränkung zwischen Band und Kopf (1 Bit), aber keine zwischen zwei Zellen (reduzierter Zustand diag(0, ½, ½, 0), Negativität 0).

Für einen Quantenrechner im Träger fehlen damit (a) eine umkehrbare Regeltabelle oder ein Protokollband mit Rückrechnung, (b) mindestens ein Schritt, der Amplituden mischt statt sie zu verschieben (Hadamard-artig), und (c) eine Kopplung zwischen Zellen, die nicht über den Kopf läuft. (b) ist der eigentlich fehlende Baustein; ob der Turm ihn liefert (Holonomie ab HS(2), Oktantphasen aus H116/H118), ist offen. Kein OP berührt; Q1a und die Verpflichtungen U_Q, U_B, U_L, U_T, U_S bleiben offen.

Ablage: `notes/research/predictions/Ergebnis_H137_Bandschaltung_Ueberlagerungen.md`, Vorab-Notiz `notes/research/predictions/Vorab_Notiz_H137_Bandschaltung_Ueberlagerungen.md`, Skripte `notes/research/bandschaltung_ueberlagerung_2026_11_25/k310_test_h137.py` und `k310b_gegenprobe.wl` mit Ausgaben.

### Rückwirkung über den HC-Winkel: hält κ ≈ 1,2 nicht fest (25.11.2026, Test H136, teilweise nicht blind, k305)

Nach H135 blieb eine Möglichkeit offen: κ könnte am HC-Winkel θ hängen, und die Schleife des HS(3)-Anhangs könnte θ zurückstellen. **Ergebnis: widerlegt.**

**Mit geeichter SU(2) gibt es die Rückwirkung nicht.** Auf der Vorstufe ist dann nur A = A₁ + B invariant; A₁ − B, also cos 2θ, ist es nicht. Ein ruhender Winkel ist Eichung (k299), keine Schleife hängt an ihm.

**Ohne SU(2) (nur U(1) links und rechts) gibt es sie, sie stabilisiert aber nicht.** Koppelt der Anhang verschieden an die beiden Teile, (κ₁A₁ + κ₂B)·C, und sollen die Schleifen allein den Winkel θ₀ = 16,8° halten und zugleich κ_eff = 1,204 liefern, dann gibt es genau eine Lösung: κ₁ = 1,321, κ₂ = −0,078. Sie braucht eine negative Kopplung, θ₀ ist dort ein Minimum der Vakuumtiefe (der Winkel liefe weg), und die Steigung dκ_eff/dθ = −0,77 hat das falsche Vorzeichen gegenüber der Regel κ = 1/cos 2θ (+1,59). Mit HC-Strafe η verschiebt die Schleife den Winkel nur um 0,0098·(κ₂ − κ₁)/η.

**Bilanz zum Wert von κ.** H133: Form festgelegt, Wert frei. k303: keine Regel mit Prinzip, ein Zahlentreffer. H135: kein fester Punkt, Tiefe monoton. H136: keine stabilisierende Rückwirkung. Der Zahlentreffer κ = (γ_L + 1/γ_L)/2 bleibt eine unerklärte Auffälligkeit. Offen ist nur noch eine Kopplung des Anhangs an den Strom der drehenden Lösung; sie bringt eine neue Skala mit und verlässt das skalenfreie Bild. Kein Guard berührt.

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Ergebnis_H136_Rueckwirkung_HC_Winkel.md`, Vorab-Notiz `notes/research/predictions/Vorab_Notiz_H136_Rueckwirkung_HC_Winkel.md`, Skripte `k305_test_h136.py`, `k305b_gegenprobe.wl`.
### Test H134: Mit der Frame-Korrektur ist die TM1-Klasse mit JUNO verträglich, aber ohne Vorhersage (25.11.2026, teilweise nicht blind, k263)

Anlass war der Einwand des Autors zu k262, gemessen werde im verschobenen Frame. JUNO selbst benutzt keine Frames; der Einwand trifft die Vorhersageseite, die ohne erklärte Abbildung neben die Messung gestellt war. Frame-Abbildungen, die mit der Gruppe vertauschen (z ↦ iz, z ↦ z̄, der HC-Schatten z ↦ z + μ z̄ mit μ = β_sym²), können eine von der Restsymmetrie festgelegte Spalte nicht verschieben. Wirksam ist nur die Maske D = exp(ε W_l) mit ε = artanh β_sym = 0,6174 aus r57 und H45, die die Plätze unterscheidet und bisher nur auf TM2 angewandt war. Sie wurde unverändert auf die TM1-Klasse aus k262 angewandt, gegen JUNO 2026 (sin²θ₁₂ = 0,3036 ± 0,0064).

- **H134a bestätigt:** Wirkt die Maske auch auf die Neutrinos (Variante B), gibt es 56 Treffer mit θ₁₂ im JUNO-2σ-Bereich und θ₁₃, θ₂₃ in 3σ (32 davon in 1σ). Wirkt sie nur auf die geladenen Leptonen (Variante A), gibt es keinen, und θ₁₂ wird schlechter (≥ 0,346).
- **H134b widerlegt:** θ₂₃ und δ sind unter der Bedingung an θ₁₂ und θ₁₃ nicht scharf (Breiten 0,64 und 0,93).
- **H134c bestätigt:** Die Korrektur kann die Spannung ganz aufheben (Variante B).

„TM1 nach JUNO disfavorisiert“ gilt also nur für die unkorrigierte Spalte. Es bleibt eine Verträglichkeit mit freier Drehung φ und diskreten Wahlen, keine Vorhersage: Auch der Hopf-Wert von ε und die Klasse mit θ₁₃ = 0 treffen. In allen Treffern liegt θ₂₃ im oberen Oktanten (0,536 bis 0,583), während die TM2-Lesart mit derselben Korrektur [0,491; 0,498] gibt (H46). Kontrolle (i) war auf dem festgelegten 2°-Raster leer; ein nachträglicher Lauf mit 0,5° erfüllt sie und gibt dieselben Entscheidungen. OP3 und OP4 bleiben offen, kein Guard ist berührt. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/predictions/Ergebnis_H134_Frame_Rapiditaet_TM1_JUNO.md)

### Ist κ ≈ 1,2 selbststabilisierend? In den geprüften Lesarten nein (25.11.2026, Test H135, teilweise nicht blind, k304)

Frage des Autors zum Zahlentreffer aus k303: Könnte das System bei diesem Wert selbststabilisierend sein, sodass der Wert unter vielen Möglichkeiten nur oft genug auftreten muss? Geprüft wurden zwei vorab festgelegte Lesarten. **Ergebnis: widerlegt in beiden.**

**Fluss.** Der Ein-Schleifen-Fluss der Skalare ist homogen vom Grad 2, feste Werte ungleich null gibt es nicht. Von κ = 1,2 aus wächst κ zu großen Skalen bis zum Pol bei 1,4·10⁴ GeV, und benachbarte Startwerte laufen auseinander. Es gibt keinen Einzugsbereich.

**Vakuumtiefe.** Wäre κ beweglich, liefe es dorthin, wo das Vakuum am tiefsten ist. Bei fester Skala Λ ist die Tiefe proportional zu F(κ) = B·exp(−2A/B). Ohne Eichfelder und Top ist F für jedes κ gleich e³/(16π²). Mit ihnen steigt F monoton von 0 bei κ = 0,416 gegen diesen Wert (58 % bei κ = 1,2, 90 % bei κ = π). Es gibt kein inneres Maximum, κ liefe zu immer größeren Werten.

**Häufigkeit.** Ein Vakuum entsteht für jedes κ zwischen 0,416 und der Unitaritätsgrenze π, bei gleichverteiltem κ in 87 % der Fälle. Das System startet also fast immer, aber m_h liegt dann irgendwo zwischen 0 und 345 GeV, und nur 2,7 % der Werte geben 120 bis 130 GeV.

Was fehlt, ist eine Rückwirkung. Sie entstünde, wenn der HC die SU(2) bricht und der HS(3)-Anhang an Vorstufe und HS(2)-Anhang verschieden koppelt; dann verschiebt seine Schleife den HC-Winkel θ, und κ = 1/cos 2θ könnte ein fester Punkt dieser Schleife sein. Das ist nicht gerechnet. Kein Guard berührt.

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Ergebnis_H135_Kappa_selbststabilisierend.md`, Vorab-Notiz `notes/research/predictions/Vorab_Notiz_H135_Kappa_selbststabilisierend.md`, Skripte `k304_test_h135.py`, `k304b_gegenprobe.wl`.

### Rückwärtssuche nach einer Regel für κ ≈ 1,2: keine Regel, ein Zahlentreffer (25.11.2026, Erkundung, nicht blind, k303)

> **Nachtrag r70 (26.11.2026):** Der Zahlentreffer κ = (γ_L + 1/γ_L)/2 entsteht als 1/cos 2θ mit tan θ = b/a = β_sym². Mit b/a = β_sym (Portgewichte der Konvention F) ist derselbe Ausdruck γ_L = 1,8647, und der Treffer entfällt. Zufall oder Hinweis ist nicht entschieden.

Nach H133 ist der Wert der Kopplung κ zwischen Vorstufe und HS(3)-Anhang frei, nötig wäre κ* = 1,204. Die Rückwärtssuche hält zuerst die notwendige Bedingung fest: 16κ² = 8π²·m_h²/v² − (3/8)g⁴ − (3/16)(g² + g′²)² + 3y_t⁴. Eine Regel für κ ist im skalenfreien Bild also eine Vorhersage der Higgs-Masse.

**Regeln mit einem Prinzip dahinter treffen nicht.** Die volle Norm gibt κ = 0 (kein Minimum), Sp M⁴ = 0 gibt m_h = 0, die Veltman-Bedingung gibt κ ≈ 0,6 und m_h zwischen 32 und 49 GeV, die gesättigte Unitaritätsgrenze gibt κ = π und 345 GeV, und einen festen Punkt von κ mit Eichfeldern und Top gibt es nicht. Auch die Eichfelder der eigenen su(2) des Anhangs tragen nicht (24 GeV statt 312 GeV).

**Ein Zahlentreffer.** Unter 42 Kandidaten aus den HC-Zahlen liegt genau einer im Fenster: κ = 1/cos 2θ = (γ_L + 1/γ_L)/2 = 1,2004, das sind −0,29 % zum Ziel und m_h = 124,8 GeV. Bei dieser Suche ist etwa ein Zufallstreffer zu erwarten, die Ein-Schleifen-Formel ist nur auf einige Prozent genau, und γ_L ist eingesetzt (OP1). Der Treffer ist deshalb kein Beleg. Als Lesart: 1/cos 2θ ist auf der HC-Richtung das Verhältnis von Linksladung zu Rechtsladung (k292). Eine Herleitung dafür fehlt; erst mit ihr wäre ein blinder Test möglich (H135 frei).

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Rueckwaertssuche_kappa_k303.md`, Skripte `k303_rueckwaerts_kappa.py`, `k303b_gegenprobe.wl`.

### Der Anhang von HS(3): Form der Kopplung festgelegt, Wert frei (25.11.2026, Test H133, teilweise nicht blind, k302)

Nach k300 fehlen der Schleifen-Skala schwere Bosonen, und der Anhang ℍ → 𝕆 bringt vier neue reelle Felder mit. H133 fragte, ob der Turm ihre Kopplung an die Vorstufe so festlegt, dass 125 GeV herauskommen. **Ergebnis: nicht bestätigt. Die Form ist festgelegt, der Wert nicht.**

**Form.** Mit ψ = a + b·ℓ, A = N(a), C = N(b) wirkt die Linksmultiplikation mit einer Einheit p von ℍ als p(a + bℓ) = pa + (bp)ℓ, die Rechtsmultiplikation als (a + bℓ)q = aq + (b·q̄)ℓ. Auf dem Anhang b sind beides Rechtsmultiplikationen und vertauschen nicht. Die Linksmultiplikationen bilden auf 𝕆 keine SU(2) mehr (Abschluss Dimension 6), zusammen mit der Rechts-U(1) entsteht su(2) ⊕ u(1) auf a und eine eigene su(2) nur auf b (Dimension 7). Invariant sind nur A und C, im Grad 4 nur A², AC, C². Es gibt also genau einen gemischten Term κ·A·C, und die vier neuen Felder haben dieselbe Masse m² = 2κv². Terme, die in einem gewöhnlichen Modell mit zwei Dubletts die Massen aufspalten, sind durch die Nicht-Assoziativität verboten.

**Wert.** Nötig wären vier Felder bei 382 GeV, also κ ≈ 1,20. Keine Regel des Turms liefert das: Die volle Norm gibt masselose neue Felder, die HC-Strafe gibt κ = −2ημ² mit freiem η, und der Fluss mit einer Schleife (16π²·dκ/dt = 16κ(κ + 3λ_A + 3λ_C)) hat als feste Strahlen nur κ = 0 und die volle Norm. Nachträglich gefunden: Verlangt man die fortgesetzte schwache Wirkung und die Farb-su(3) zugleich, erzeugen beide so(8), und es bleibt nur die volle Norm, also wieder masselose Felder.

**Tragfähigkeit.** Mit κ = 1,20 überschreiten die Kopplungen 4π bei 1,4·10⁴ GeV (günstigster Fall λ_C(v) = 0), sonst schon unter 3 TeV. Das Bild wäre höchstens bis etwa 14 TeV gültig.

Andere Lesarten der Symmetrie geben 6 entartete Felder bei 345 GeV (su(3), ein farbiges Triplett) oder 7 bei 332 GeV (g₂). Grenzen: eine Schleife, Fluss nur mit Skalaren, Massen aus dem Gedächtnis, keine Beschleuniger-Schranken geprüft. Kein Guard berührt.

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Ergebnis_H133_Anhang_HS3_Kopplung.md`, Vorab-Notiz `notes/research/predictions/Vorab_Notiz_H133_Anhang_HS3_Kopplung.md`, Skripte `k302_test_h133.py`, `k302b_gegenprobe.wl`.

### Die Schleifen-Skala von 9,8 GeV: es fehlen schwere Bosonen (25.11.2026, Erkundungen, nicht blind, k300, k301)

Frage des Autors nach k299: Sind die 9,8 GeV statt 125 GeV schlimm, und warum klingt die Zahl nach g? Die Formel m_s² = [Σ_Bosonen n·m⁴ − Σ_Fermionen n·m⁴]/(8π²v²) enthält nur gemessene Massen und v, keine Setzung dieses Fadens. Mit W und Z allein kommt 9,78 GeV heraus (Faktor 12,8 in der Masse, 164 im Massenquadrat). Mit dem Top-Quark wird die Summe negativ (m_s² = −2129 GeV²), es gibt dann kein Minimum. Für 125,2 GeV fehlen an Bosonen 8,52·10¹⁰ GeV⁴, das sind zum Beispiel vier reelle Felder bei 382 GeV (eines: 540, acht: 321). Vier reelle Komponenten bringt der nächste Anhang ℍ → 𝕆 mit. Das ist eine Bedingung unter zwei Voraussetzungen (Skala nur aus Schleifen, Feld = elektroschwaches Feld), keine Vorhersage. Massen aus dem Gedächtnis eingesetzt.

Die Ähnlichkeit mit g = 9,81 m/s² ist ein Zufall der Einheiten: Sie besteht nur in GeV und m/s² (dieselbe Masse ist 10,4 Protonmassen, dieselbe Beschleunigung 32,2 ft/s²), g ist GM/R² der Erde und keine Naturkonstante, und ohne Einheiten verglichen liegen die Größen um den Faktor 4,5·10³² auseinander.

Fassung F des HC am ruhenden Knoten aus k291 (k301): Der Knoten verteilt seinen Strom gleichmäßig auf die drei inneren Richtungen (⟨S_i⟩ = S_ges/3). Das T, bei dem er am wenigsten kostet, liegt immer zwischen 5/3 und 3, mit dem Profil bei 2,91. Der HC-Wert T = 1/cos²2θ = 1,441 liegt darunter; dort kostet der Knoten das 9,2-fache des Minimums. In Fassung F würde der HC den Knoten also verformen. Die verformte Lösung ist nicht gerechnet. OP1, OP3, OP4, OP5 bleiben offen.

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Skala_9_8_GeV_und_Igel_k300.md`.

### Der HC als Bedingung an den Strom verträgt sich mit SU(2) (25.11.2026, Erkundung, nicht blind, k299)

Anschluss an H132. Unter SU(2) links ist der Winkel zwischen Vorstufe und Anhang Eichung, ein Potential kann nur von der vollen Norm abhängen, und die Fassung η(B − μ²A)² aus k297 ist deshalb nicht möglich. Invariant ist der Strom J = ψ̄·Dψ. Auf der Lösung ψ = e^{iωt}(a + b·j) ist J_i = ω(a² − b²) und |J_⊥| = 2abω, das Verhältnis 2μ/(1 − μ²) = (K − 1/K)/2 ist die Form der Ellipse in eichinvarianter Schreibweise (mit γ_L: 0,664).

Zwei Fassungen. **F (Form der Bewegung):** P = η₂(|J_⊥|² − τ²J_i²)²/N², invariant unter SU(2) links und U(1) rechts. Im Vakuum vierter Ordnung in den Eichfeldern, also keine Massen: Licht bleibt masselos, ρ = 1, Spektrum wie k291. Die Lösung mit b = μa bleibt exakt, Abweichungen kosten Energie nur am drehenden Feld. **S (Stauchung):** Zusatzterm ξ·J_i²/(2N), die entlang der Hopf-Faser gestauchte S³. Licht bleibt masselos, aber m_Z² bekommt den Faktor 1 + ξ und ρ = 1/(1 + ξ). Für jede naheliegende Zuordnung (1 + ξ = γ_L^{±1}, γ_L^{±2}, 1 + μ², 1/cos²2θ) liegt ρ zwischen 0,29 und 3,5 statt bei 1,0004 ± 0,0002 (Messwert aus dem Gedächtnis). Fassung S fällt durch, falls das Feld das elektroschwache ist.

Die Spannung aus H129 und H132 löst sich in Fassung F: Der HC ist dann eine Bedingung an die Bewegung, nicht an das Vakuum. Verloren geht das Bild aus k297 (HC als flache Richtung, Schleife gibt die Skala). Die Skala käme nur aus V(N) und den Eichfeld-Schleifen, das gäbe den bekannten Coleman–Weinberg-Wert von etwa 9,8 GeV statt 125 GeV. Beide Fassungen sind Setzungen. Gegenprobe in Wolfram Language (k299b). OP1, OP3, OP4, OP5 bleiben offen.

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/HC_SU2_vertraeglich_k299.md`.


### Welche Setzung aus H131 trägt die Spannung? Der Träger der Neutrinos (25.11.2026, Erkundung, nicht blind, k262)

Anschluss an H131. Die 24 Elemente aus k260 mischen den Realteil s_k und die Ladungsrichtung v_k der drei Einträge nicht. Auf s wirkt eine reelle vorzeichenbehaftete Permutation A, auf v wirkt +A (12 gerade Elemente) oder −A (12 ungerade). Auf s allein ist die Gruppe also die volle S₄, linear und reell; antilinear werden die ungeraden Elemente erst auf dem komplexen Triplett z = s + i·v. Gerechnet sind alle 900 Paare von Untergruppen (G_e, G_ν) in zwei Lesarten.

- **Lesart A (wie H131, Neutrinos auf z):** Keine Klasse hat die feste Spalte (2/3, 1/6, 1/6). Feste Spalten sind nur (1/3, 1/3, 1/3), (0, 1/2, 1/2), (1/4, 1/4, 1/2) und (0, 0, 1).
- **Lesart B (Majorana-Neutrinos auf s, reelle Massenform):** ℤ₃ mit einer ungeraden ℤ₂ gibt zwei Klassen zu je 12 Paaren. Die eine hat die TM1-Spalte (2/3, 1/6, 1/6) mit sin²θ₂₃ = 0,5 und |sin δ| = 1 (bei sin²θ₁₃ = 0,022 ist sin²θ₁₂ = 0,3183), die andere die Spalte (0, 1/2, 1/2), also θ₁₃ = 0 (ausgeschlossen). Wolfram exakt: Spalte {2/3, 1/6, 1/6}, und die μτ-Spiegelung gilt für jede reelle Form.

Die Spannung aus H131 sitzt damit nicht in der Gruppe und nicht in „Kopie k auf Platz k“, sondern in der Wahl des Trägers der Neutrinos. Lesart B ist das Muster von H8 (und k256), jetzt aus derselben Gruppe wie H131. Eine Rettung ist das nicht: H8 und TM1 (H4) stehen im Register als „nach JUNO disfavorisiert“; ein eigener Datenvergleich ist nicht gerechnet. Offen bleiben diskret die Wahl der ungeraden ℤ₂ (dieselbe Zweiteilung wie in k280) und das Vorzeichen von sin δ. Der Träger ist eine Setzung wie die übrigen (Plätze als Generationen, ℤ₃, ℤ₂, Majorana). OP3 und OP4 bleiben offen, kein Guard ist berührt. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/setzungen_k262/README.md`.


### H132: Auf der HC-Richtung bleibt kein Eichfeld masselos (25.11.2026, Test, teilweise nicht blind, k298)

Frage nach k297: Bleibt mit den Eichfeldern der Symmetrie des HC-Potentials (U(1) links × U(1) rechts) auf der HC-Richtung ψ₀ = f(cos θ + sin θ·j), tan θ = β_sym², ein masseloses Eichfeld, und hängt das Massenverhältnis nur an β_sym? Vorab-Notiz vor der Rechnung committet, mit einem Überschlag, der das Ergebnis weitgehend festlegte. **Urteil: widerlegt.** Die Determinante der Massenmatrix ist 4g_L²g_R²·A·B, also ungleich null, sobald Vorstufe und Anhang beide da sind. Das Verhältnis hängt allgemein an g_R/g_L; für gleiche Kopplungen ist es exakt m₋/m₊ = μ = β_sym² = 0,3018 (trägt teilweise). Für kleines μ ist m₋² = 4e²μ²f²: Der Anhang gibt dem sonst masselosen Feld eine Masse proportional zu seiner Amplitude.

Mit SU(2) links × U(1) rechts (wie k291) bleibt auf jeder Richtung ein Feld masselos, aber das HC-Potential η(B − μ²A)² ist nicht SU(2)-invariant. Masseloses Licht und das HC-Potential vertragen sich in dieser Übersetzung nicht, dieselbe Spannung wie in H129. Offen ist eine Übersetzung des HC, die mit SU(2) links verträglich ist (die quadratische Strafe war eine Setzung). Gegenprobe in Wolfram Language (k298b). OP1, OP3, OP4, OP5 bleiben offen.

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Ergebnis_H132_Eichfelder_HC.md`, Vorab-Notiz `notes/research/predictions/Vorab_Notiz_H132_Eichfelder_HC_Richtung.md`.

### Der HC gibt die Form vor, die Schleife die Größe (25.11.2026, Erkundung, nicht blind, k297)

> **Nachtrag r70 (26.11.2026):** Die Zahlen dieses Abschnitts gelten für b/a = β_sym² als Amplitudenverhältnis. Das ist nicht der Materie-Frame der Konvention F (dort b/a = β_sym). Werte dafür: Anteil 23,19 %, λ_B/λ_A = 10,98, m_H² = 2,415·η·f², m_s²/m_H² = 0,03058·η, Winkel 57,57°. Die Struktur des Ergebnisses ändert sich nicht.

Anschluss an H129: Bricht der HC die Tauschsymmetrie zwischen Vorstufe und Anhang? Ja. Der Tausch (Rechtsmultiplikation mit j) vertauscht die beiden Kreisanteile a und b und wirkt auf den Beltrami-Koeffizienten des HC als μ → 1/μ. Das ist die Orientierungsumkehr, die r23 als Tachyon-Frame führt. Der HC mit μ = β_sym² < 1 zeichnet die Vorstufe als den größeren Teil aus (91,65 % der Norm, Anhang 8,35 %). Die Tauschsymmetrie ist also die bekannte Wahl zwischen Materie-Frame und Tachyon-Frame; hergeleitet wird diese Wahl nicht.

Schreibt man die HC-Bedingung B = μ²A als Potential, V = η(B − μ²A)² = ημ⁴A² − 2ημ²AB + ηB², dann sind das genau die nach k295 zulässigen skalenfreien Terme, mit κ < 0 und genau auf der Stabilitätsgrenze κ = −2√(λ_Aλ_B). Auf der Richtung B = μ²A ist V = 0 für jede Größe f: Die Form ist fest, die Größe frei (k292, k272). Massen: zwei Phasen und die Größenmode null, die Formmode m_H² = 8ημ²f². Die Schleife legt dann die Größe fest (f² = e·M²/(8ημ²)) und gibt der Größenmode m_s² = (ημ²/π²)·m_H², mit μ = β_sym² also 0,00923·η·m_H². Das ist die Klasse (iv) aus H129, die einzige, in der immer eine Skala entsteht.

Mit dem HC als Bedingung sind zwei Vorzeichen nicht mehr frei: κ < 0 und die erzeugte Skala als feste Amplitude. Frei bleiben η, die Zahl β_sym (OP1) und die Wahl des Frames. Unter dem Fluss ist das Verhältnis nicht fest (16π²·dρ/dt = 64λ_Aρ(ρ − 1) für ρ = μ⁻⁴): Die Schleifen erzeugen β_sym nicht. Die quadratische Strafe ist eine Setzung (einfachste Übersetzung der linearen Projektion). Eine Schleife, ohne Eichfelder. Gegenprobe in Wolfram Language (k297b). OP1, OP3, OP4, OP5 bleiben offen.

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/HC_Tauschsymmetrie_k297.md`.

### Test H131: S₄ mit der Ladung als verallgemeinerter CP gibt eine einzige Klasse, aber ohne CP-Verletzung (25.11.2026, teilweise nicht blind, k261)

Anschluss an k260. Die 24 Elemente der Würfelgruppe wirken auf das Triplett der drei Plätze als 12 lineare (A₄) und 12 antilineare Abbildungen; die antilinearen sind Platzvertauschungen mit Vorzeichen zusammen mit der Konjugation der Ladung. Angesetzt wie in H39: ℤ₃ für die geladenen Leptonen, ℤ₂ und eine CP-Abbildung X für Majorana-Neutrinos (Vorab-Notiz 875e6d4). **H131a bestätigt:** Alle 48 zulässigen, nicht entarteten Kombinationen fallen in eine Klasse; die übrigen 48 (X der Ordnung 4) erzwingen zwei gleiche Neutrinomassen. **H131b widerlegt:** In dieser Klasse ist J = 0. Die CP aus der Ladung gibt δ = 0 oder 180° und kein maximales θ₂₃. Wolfram exakt: Die Majorana-Matrix ist in der Basis der geladenen Leptonen reell.

Nachträglich gerechnet: TM2 mit sin²θ₁₂ = 0,341 und sin²θ₂₃ = 0,395 oder 0,605 bei sin²θ₁₃ = 0,022. Die Lesart ist damit scharf, steht aber schlecht da: Die Spalte ist nach H39 schon 3,6σ von JUNO entfernt, θ₂₃ liegt weit von 45° (gegen H46, der obere Wert auch gegen H42), und mit H8 (δ = 270°, θ₂₃ maximal) ist sie nicht vereinbar. Getroffen sind die Setzungen dieser Lesart (Kopie k auf Platz k, ℤ₃ und ℤ₂ wie H39, Majorana), nicht H128 und H130. Ein Vergleich mit aktuellen globalen Fits für θ₂₃ und δ ist nicht gerechnet. OP3 und OP4 bleiben offen, kein Guard ist berührt. Notizen: `notes/research/predictions/Ergebnis_H131_S4_Ladung_CP_Mischung.md`, Skripte in `notes/research/hilbert_shift_felder_2026_11_24/mischung_h131/`.


### H129: Schleifen können die Skala erzeugen, legen aber den Anhang nicht fest (25.11.2026, Test, teilweise nicht blind, k296)

Frage nach k295: Erzeugt der skalenfreie Ansatz V = λ_A·A² + κ·A·B + λ_B·B² (μ² = 0) bei einer Schleife von selbst eine Skala im Anhang? Vorab-Notiz mit Kriterien vor der Rechnung committet; die Tauschsymmetrie Vorstufe ↔ Anhang und ein Überschlag waren dort offengelegt. **Urteil: nicht bestätigt.** Die Skala entsteht auf 67,8 % des Gitters (2668 von 3936 Punkten, „trägt teilweise“), im Anhang aber nur bei 29,5 % davon, genau so oft wie in der Vorstufe (widerlegt).

Die β-Funktionen sind 16π²·dλ_A/dt = 4(κ² + 20λ_A²), 16π²·dκ/dt = 16κ(κ + 2λ_A + 2λ_B), dλ_B entsprechend. Für κ < 0 entsteht immer eine Skala mit beiden Anteilen (der Fall a, b ≠ 0 aus k292). Für großes κ > 0 wird die kleinere der Kopplungen λ_A, λ_B zuerst null, und dieser Teil bekommt die feste Amplitude. Für 0 < κ ≲ 2√(λ_Aλ_B) fließt alles zum Potential der vollen Norm λ(A + B)², ohne Skala. Der Zusatzterm K₂ zeichnet bei einer Schleife die drei imaginären Richtungen aus (z = 24·c₂·J gegen 0), nicht den Anhang; K₁ behandelt alle vier gleich.

Was bleibt: Wo eine Skala entsteht, entsteht sie als feste Amplitude (wie μ² < 0), nie als gewöhnliche Masse. Dieses eine Vorzeichen folgt aus der Rechnung, solange man skalenfrei rechnet. Welcher Teil kondensiert, bleibt eine freie Zahl. Ohne die Kopplung κ gibt es keine Schleifen-Skala, mit κ > 0 wird die Vorstufe massiv (m² = κ⟨B⟩); „Licht bleibt masselos“ aus k295 und „Skala von selbst“ schließen sich in diesem Modell aus. Eine Schleife, ohne Eichfelder, nur ℂ → ℍ. Gegenprobe in Wolfram Language (k296b) stimmt genau. OP1, OP3, OP4, OP5 bleiben offen.

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Ergebnis_H129_Schleifen_Skala.md`, Vorab-Notiz `notes/research/predictions/Vorab_Notiz_H129_Schleifen_erzeugen_Skala_im_Anhang.md`.

### Die erste Skala steht im Anhang von HS(2) (25.11.2026, Erkundung, nicht blind, k295)

Anschluss an k294: Tritt das Amplituden-Potential erst bei HS(2) ein? In der vollen Norm geht das nicht. λ(N − f²)² ist auf der Vorstufe nicht null und enthält dort den Massenterm −2λf²·N(ψ₁). Verlangt man die Rekursion (der Anhang verschwindet ohne χ) und die Vorgabe „keine Masse auf HS(1)“ zusammen, bleiben bis zur vierten Ordnung genau drei Terme: B, A·B und B² mit A = N(ψ₁), B = N(χ) (17 Monome, 3 invariant unter Links- und Rechtsdrehung um i, 5 nur unter der Linksdrehung). Im Potential V = λ_A·A² + κ·A·B + λ_B·B² + μ²·B ist μ² die einzige Größe mit Massendimension. Die Skala f tritt also zum ersten Mal im Anhang von HS(2) auf (Lesart A aus k291).

Für μ² > 0 ist der Anhang ein gewöhnliches massives Feld. Für μ² < 0 bekommt er eine feste Amplitude: bei κ ≥ 0 liegt sie ganz im Anhang (B = −μ²/(2λ_B), Radialmode m² = −4μ², Vorstufe m² = −κμ²/λ_B), bei κ < 0 und κ² < 4λ_Aλ_B sind beide Anteile ungleich null mit A/B = −κ/(2λ_A). Für κ = 0 bleibt das Feld von HS(1) masselos, obwohl der Anhang eine feste Amplitude hat. Die Lösung im Anhang aus k292 ist am Minimum exakt, ihre Amplituden sind dann festgelegt (in k272 waren sie frei). Ohne Kondensat wachsen die langen Wellen des Anhangs (q² < −2(μ² + κA)), passend zur Schwelle aus k294.

Das Vorzeichen von μ² ist in dieser Schreibweise das offene Vorzeichen des σ-Terms aus k282 (Lesart). Die Rekursion lässt beide zu. λ_A, λ_B, κ, μ² sind freie Parameter, gerechnet ist klassisch und ohne Eichfelder. Offen: ob Schleifen der Zusatzterme μ² mit bestimmtem Vorzeichen erzeugen. Gegenprobe in Wolfram Language (k295b). OP1, OP3, OP4, OP5 bleiben offen.

Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Potential_im_Anhang_k295.md`.

### Feste oder schwankende Norm: eine scharfe Schwelle in der Wellenzahl (25.11.2026, Erkundung, nicht blind, k294)

Anschluss an k293. Mit einem Potential λ(N − f²)² und dem gegenläufigen Anteil unter dem Winkel θ zwischen ℂ und Anhang, ψ = a·e^{ip₁} + b·(cos θ + j·sin θ)·e^{−ip₂}, ist die gemittelte Energie in erster Ordnung linear in sin²θ: E/a²b² = 2λ + ½c₁Q + sin²θ·[(½c₁ + 2c₂)·Q − 2λ] mit Q = k²k′²·(4 − (1 + cos α)²). Das Minimum liegt deshalb immer an einem Ende. Für Q < 4λ/(c₁ + 4c₂) liegt der Anteil ganz im Anhang (feste Norm), darüber ganz in ℂ (schwankende Norm). Lange Wellen sehen also die feste Norm, kurze nicht; die beiden Lesarten A und B aus k291 sind zwei Bereiche derselben Gleichung. In den Größen aus k291 liegt die Schwelle bei (k_c·r₀)⁴ = (m_r·r₀)²/(8(1 + 4c₂/c₁)) mit der Radialmode m_r² = 8λf² und der Knotengröße r₀. Die Lösung im Anhang ist mit Potential exakt, die in ℂ nur in erster Ordnung gerechnet. Die Schwelle hängt an drei freien Koeffizienten, das Potential ist gesetzt, und woher f kommt, bleibt offen. sympy und Wolfram unabhängig. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Schwelle_feste_Norm_k294.md`.

### Der gegenläufige Anteil wandert nicht von selbst in den Anhang (25.11.2026, Erkundung, nicht blind, k293)

Anschluss an k292: Muss der gegenläufige Kreisanteil bei HS(2) in die neue Richtung j wandern, sodass die Norm fest wird? Verglichen wurden zwei Lösungen der freien Gleichung mit verschiedenen Laufrichtungen, ψ = a·e^{ip₁} + b·e^{−ip₂} (Anteil in ℂ) und ψ = a·e^{ip₁} + (b·j)·e^{−ip₂} (Anteil im Anhang). Die freie Energie ist gleich. Die gemittelte Energie des Flächenterms K₁ ist im Anhang doppelt so groß (a²b²k²k′²·W gegen die Hälfte, mit W = 4 − (1 + cos α)²), und der Kommutatorterm K₂ trägt nur dort bei (2·a²b²k²k′²·W). Der Unterschied ist (½c₁ + 2c₂)·a²b²k²k′²·W und verschwindet für parallele Wellen. Mit positiven Koeffizienten kostet das Wandern also Energie, und das positive c₁, das die Ruhemasse bei HS(2) braucht (k291), spricht dagegen.

Der Übergang zur festen Norm folgt damit nicht aus den Zusatztermen. Der einzige Baustein des Ansatzes, der ihn bevorzugt, ist ein Potential, das Schwankungen der Norm bestraft: Die Lösung in ℂ hat die Streuung 2a²b², die im Anhang keine. Welche Lösung gewinnt, hängt an freien Koeffizienten. Das Ergebnis ließ sich beim Festlegen des Kriteriums ablesen, deshalb Erkundung; H129 bleibt frei. Gerechnet in erster Ordnung auf ebenen Wellen, sympy und Wolfram unabhängig. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Anhang_Energie_k293.md`.

### Drei Oktonion-Kopien auf drei Plätzen: S₄, mit der Ladung A₄ (25.11.2026, Erkundung, nicht blind, k259, k260)

Anschluss an H130. **Vollständigkeit (k259):** Die Abschlussbedingung für farbstabile Unteralgebren der Sedenionen ist ein Polynomsystem; Wolfram (Reduce über ℝ) gibt als vollständige Lösungsmenge genau die drei Oktonion-Kopien O_0, O_120, O_240 und die zwei nicht alternativen Algebren B_±. H130 hängt damit nicht mehr an Zufallsstarts. **Kopien auf Plätzen (k260):** Legt man die Kopie k auf den Platz k von H₃(𝕊), dann bleibt von (Würfeldrehungen) × S₃ eine Gruppe mit 24 Elementen und den Ordnungen von S₄; stetig bleibt nur g₂. Jede Platzvertauschung braucht die passende Vertauschung der Kopien. Mit der Ladung je Platz in der Richtung der jeweiligen Kopie vertauschen 12 Elemente, das ist A₄; die anderen 12 erhalten die Ladung bis auf Vorzeichen und den Tausch von Links- und Rechtsmultiplikation. Die Massenform K bleibt 60 zu 54.

Einordnung: Eine endliche Familiengruppe entsteht hier schon ohne die Ladung, aus den drei Kopien, die HS(4) mitbringt. Die Zuordnung „Kopie k auf Platz k“ ist aber eine Setzung, und der zugehörige Teilraum ist keine Unteralgebra (Abschlussdefekt 0,31). Eine Mischungsmatrix ist nicht gerechnet. OP3 und OP4 bleiben offen, kein Guard ist berührt. Notiz: `notes/research/hilbert_shift_felder_2026_11_24/drei_kopien_k259/README.md`.

### Test H130: Die Ladungsrichtung liegt senkrecht zur Verdopplungseinheit, 9/10 ist festgelegt (25.11.2026, teilweise nicht blind, k258)

Anschluss an H128. Offen war, was den Winkel zwischen Ladungsrichtung u und Verdopplungseinheit e₈ festlegt, von dem das Massenverhältnis r = 1 − (1 − u₈²)/10 abhängt. Vorab festgelegte Forderung (3137c5f): Eine Generation soll in 𝕊 so gebaut werden können wie bei HS(3), also mit einem oktonionischen Träger, auf dem die Farbe su(3)_c als 1 ⊕ 1 ⊕ 3 ⊕ 3̄ wirkt. Die Suche (600 Zufallsstarts, alle konvergent) findet genau drei Klassen abgeschlossener farbstabiler Unteralgebren: die Kopie O_0 mit u = e₇, die Kopien O_120 und O_240 mit u = −½e₇ ± (√3/2)e₁₅, und zwei Algebren B_± mit u = e₈. Wolfram exakt: Die drei Kopien sind alternativ und normmultiplikativ, B_± sind es nicht. **H130a und H130b bestätigt:** Oktonionische Träger gibt es nur bei u₈ = 0.

Lesart: Zusammen mit H128 ist die Brechung SU(3) → SO(3) erzwungen, sobald eine Generation verlangt wird, und das Verhältnis von Spin 1 zu Spin 2 in der Form K ist 9/10 ohne Wahl von u. Die Ladung, die die Farbe auswählt, und die Brechung der Familiensymmetrie hängen an derselben Bedingung u ≠ ±e₈. Gesetzt bleiben die Forderung selbst, die Form K und ihr Vorzeichen im Potential (offen bis zur Feldgleichung). Die Vollständigkeit der Suche beruht auf Zufallsstarts, nicht auf einem Beweis. OP3 und OP4 bleiben offen, kein Guard ist berührt. Notizen: `notes/research/predictions/Ergebnis_H130_Ladungsrichtung_Verdopplungseinheit.md`, Skripte in `notes/research/hilbert_shift_felder_2026_11_24/ladungsrichtung_h130/`.

### Der HC legt die Form der HS(1)-Ellipse fest, nicht die Amplitude (25.11.2026, Erkundung, nicht blind, k292)

> **Nachtrag r70 (26.11.2026):** „b/a = β_sym², Halbachsen γ_L, 33,6° vom Pol“ gilt für x als Amplitudenverhältnis. Mit den Portgewichten der Konvention F ist b/a = β_sym, das Achsenverhältnis e^{2ε} = 3,439 und der Winkel 57,57°, die Lage des Materie-Frames auf der Kugel.

Frage des Autors: Gilt eher Lesart A (Amplitude f entsteht bei HS(2)) oder B (f liegt schon bei HS(1) fest, etwa durch den HC)? Der HC ist im Bestand eine quasikonforme Projektion mit Beltrami-Koeffizient μ = β_sym² und Dilatation γ_L. Die HS(1)-Ellipse a·e^{iωt} + b·e^{−iωt} ist die Abbildung z → a·z + b·z̄ mit μ = b/a und K = (a + b)/(a − b). Der HC legt also b/a = 0,3018 und das Achsenverhältnis 1,8644 fest und lässt die Größe frei; als lineare Abbildung kann er keine Amplitude auszeichnen. Die Norm ist bei HS(1) nicht fest, N = a² + b² + 2ab·cos 2ωt, und ein auf der Ellipse festgehaltenes Feld verträgt sich mit der Regel ψ̈ = −ω²ψ nur für ab = 0. Das spricht für A: Das Licht von HS(1) bleibt masselos.

Ein Teil von B bleibt richtig. Bei HS(2) kann der gegenläufige Anteil in die neue Richtung wandern: ψ = a·e^{iωt} + (b·j)·e^{−iωt} = e^{iωt}(a + b·j) hat die feste Norm a² + b², erfüllt ψ̇ = ωiψ und hat als Schatten in ℂ die alte Ellipse. Die Ladung der Rechtsdrehung ist ω(a² − b²), die von HS(1). Die Skala f² = a² + b² ist also bei HS(1) als Zeitmittel schon da und wird im nächsten Schritt zur festen Norm, an der die Ruhemasse und die Eichfeldmassen aus k291 hängen. Das ist eine genaue Fassung der „Protomasse“. Geprüft mit sympy und unabhängig mit Wolfram. Nicht gezeigt ist, dass der gegenläufige Anteil in den Anhang wandern muss; β_sym bleibt eingesetzt (OP1 offen). Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/HC_feste_Norm_k292.md`.

### Keine Masse auf HS(0) und HS(1): wo sie im Ansatz zuerst entsteht (25.11.2026, Erkundung, nicht blind, k291)

Hinweis des Autors: Auf HS(0) und HS(1) gibt es keine Masse im strengeren Sinn, HS(1) könnte aber eine Protomasse tragen, je nachdem, ob der Urknall bei HS(1) oder HS(2) liegt. Der Ansatz k290 kommt dort ohne Massenterm aus, wenn ω als Wellenfrequenz gelesen wird (ω = |k|, die Ellipse aus k253 löst □ψ = 0). Für ein Feld fester Norm f verschwindet der Flächenterm K₁ auf dem Kreis S¹ identisch, auf S³ ist 4·K₁ genau der Skyrme-Term. Nach der Derrick-Skalierung gibt es in drei Raumdimensionen ohne einen solchen Term keine ruhende lokalisierte Lösung. Eine Ruhemasse als Energie einer gebundenen Lösung entsteht deshalb erst bei HS(2): Der Igel auf S³ hat M ≈ 103,2·f·√c₁ (Verhältnis zur Schranke 1,2325 in Python und 1,2298 in Wolfram, Literatur 1,2315). Knoten mit Windungszahl gibt es nur für S³ (π₃ ist null für S⁰, S¹, S⁷).

HS(1) hat zwei Arten von Protomasse, beide ungebunden: die invariante Masse gekreuzter Lichtwellen (E² − P² = 4A²B²k⁴) und, bei fester Norm und geeichter U(1), die Masse m_A = e·f des Eichfelds. Im nächsten Schritt, HS(2) mit fester Norm, SU(2) links und U(1) rechts geeicht, sind die Massenquadrate g²f²/4 (zweimal), (g² + g′²)f²/4 und 0. Erst dort gibt es masseloses Licht neben massiven Eichfeldern. Die zwei Lesarten unterscheiden sich darin, ob f schon bei HS(1) festliegt (Protomasse, dann liegen zwischen HS(1) und HS(2) nur reine Zahlen) oder erst bei HS(2) entsteht. Das ist eine Lesart und keine Herleitung: Die elektroschwache Struktur ist mit der Wahl der geeichten Gruppen hineingesteckt, f ist gesetzt, und ob der HC als Normalisierer die feste Norm liefert, ist nicht geprüft. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/Masse_zuerst_k291.md`.

### Allgemeine Feldgleichung für den Turm, rekursiv geschrieben (25.11.2026, Erkundung, nicht blind, k290)

Auftrag des Autors: für jede Hilbert-Shift-Stufe eine allgemeine Feldgleichung hinschreiben, die später Stück für Stück rekonstruiert wird, möglichst so, dass jede Stufe nur etwas anhängt. Der Ansatz: Feld ψ_n(x) in der Cayley–Dickson-Algebra A_n, Verdopplung ψ_{n+1} = ψ_n + χ_n·ℓ_n mit ℓ_n² = g_n, und L_{n+1}[ψ + χℓ] = L_n[ψ] + Δ_n[ψ, χ]. Der Anhang Δ_n enthält eine Kopie des freien Teils der Vorstufe mit dem Faktor −g_n (weil N(ψ + χℓ) = N(ψ) − g_n·N(χ)), ist gerade in χ (weil χ → −χ ein Automorphismus ist) und verschwindet bei χ = 0. Die Vorstufe bleibt also als Lösung erhalten. Dazu kommt je Stufe genau ein Term neuer Art, der auf allen Vorstufen identisch verschwindet: die Fläche K₁ = N(X_μ)N(X_ν) − ⟨X_μ, X_ν⟩² bei HS(1), der Kommutator N([X_μ, X_ν]) bei HS(2), der Assoziator N([X_μ, X_ν, X_ρ]) bei HS(3) und der Normdefekt N(X_μX_ν) − N(X_μ)N(X_ν) bei HS(4), jeweils mit X_μ = D_μψ.

Geprüft (sympy mit symbolischen Vorzeichen g, Wolfram unabhängig): Die freie Lagrangedichte hat die volle Symmetrie so(2ⁿ) und sieht die Algebra nicht. Mit dem Term der jeweiligen Stufe hat sie die Dimensionen 0, 1, 3, 14, 14 für n = 0 … 4 (mit Abhängigkeit von Re ψ: 0, 0, 3, 14, 14), mit einer festen Einheit 0, 0, 1, 8. Das ist die Tabelle aus k253 (U(1), SU(2), G₂, Stabilisator SU(3)), jetzt als Symmetrie einer Lagrangedichte. Die Regel ψ̇ = ωuψ aus k253 ist die Euler–Lagrange-Gleichung des Terms erster Ordnung ½⟨ψ̇, uψ⟩ − (ω/2)N(ψ) und gilt exakt bis n = 3, bei n = 4 für allgemeines u nicht mehr. Jedes Vorzeichenmuster mit einem g = +1 gibt dem Anhang negative Bewegungsenergie (k272 in der Sprache der Lagrangedichte).

Zu den offenen Vorzeichen: Das eine g des Bestands zerfällt in der Gleichung zweiter Ordnung in zwei unabhängige Vorzeichen, das der Algebra (g_n) und das von μ² (Schwingung oder Wachstum bei ψ = 0). Der σ-Term aus k282 ist in der Rekursion der Unterschied zwischen der Masse der Vorstufe und der des Anhangs, sein freies Vorzeichen sagt also, ob der Anhang schwerer oder leichter ist. Die Rekursion legt es nicht fest. Kandidaten dafür sind Eichinvarianz (sie erzwingt gleiche Massen, wenn die geeichte Gruppe Vorstufe und Anhang mischt), die Forderung, dass nur die Algebra der höchsten Stufe zählt, und Schleifenkorrekturen. Das ist nicht gerechnet. Alle Koeffizienten, die Bauart der Zusatzterme (aus D_μψ oder aus den Strömen ψ̄D_μψ), die Eichgruppe je Stufe und die Wahl der Einheit u bleiben freie Parameter. Lösungen mit Ortsabhängigkeit, Stabilität und die Produktstufen bis ℂ⊗ℍ⊗𝕆 sind nicht gerechnet. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/`.
### Test H128: Der Hilbert-Shift HS(4) lässt G₂ × SU(3) übrig; die Ladungsrichtung macht daraus SO(3) (25.11.2026, teilweise nicht blind, k283)

Anlass ist die Vermutung des Autors, der Hilbert-Shift schaffe mehr Dimensionen und sei zugleich ein Kollaps der inneren Struktur, aus dem sich die Symmetriegruppen ergeben. Geprüft wurde das an der Albert-Algebra über den Sedenionen, H₃(𝕊), mit Vorab-Notiz (2b53bbd). Dimension und Symmetrie im Turm (dim H₃(A_n) / dim Der): ℝ 6/3, ℂ 9/8, ℍ 15/21, 𝕆 27/52, **𝕊 51/22**, A₅ 99/22. **H128a (dim Der = 17, also g₂ ⊕ so(3)) ist widerlegt:** Es überleben 22 Dimensionen, g₂ ⊕ su(3). Die su(3) ist die volle Symmetrie von H₃(ℂ) über der Verdopplungseinheit e₈, dem G₂-neutralen Teil von H₃(𝕊), und sie vertauscht mit ganz G₂. **H128b ist für die Ladungsrichtung e₇ bestätigt:** Die algebraweite Form K(W) = Σ_b ‖[L_b, L_W]‖² gibt für Spin 2 und Spin 1 die Werte 60 und 54, also μ₁²/μ₂² = 9/10 (Wolfram exakt). Für u = e₈ ist das Verhältnis 1 (widerlegt). Allgemein gilt r(u) = 1 − (1 − u₈²)/10.

Lesart: Der Schritt 𝕆 → 𝕊 senkt die Symmetrie von F₄ auf G₂ × SU(3). Die Brechung SU(3) → SO(3) ist der Winkel zwischen der Ladungsrichtung e₇ und der Verdopplungseinheit e₈; der Stabilisator der Ladungsebene wirkt auf dem Feld nur noch als so(3). Damit entsteht der Massenunterschied zwischen Spin 1 und Spin 2, den k281 verlangt, ohne Setzung von Hand, mit festem Verhältnis. Bei HS(5) wiederholt sich das Muster mit e₁₆ (dim Der = 22, Verhältnis 29/36; Erkundung). SO(3) → A₄ kommt nicht aus dem Turm, denn reelle Drehungen sind auf jeder Stufe Automorphismen; dafür bleibt die Ladung (12 von 24 Würfeldrehungen, auch in H₃(𝕊)). **Offen:** Der Turm legt das Verhältnis fest, nicht das Vorzeichen, mit dem K im Potential steht. Positiv gäbe „Spin 1 leicht“ (ℤ₃), negativ „Spin 1 schwer“ (ℤ₂ mit flacher Richtung). Das Vorzeichen wird nicht gesetzt und geht als offene Eingabe an die Feldgleichung. K ist eine gesetzte, kanonische Form; dass die Plätze Generationen sind und warum die Ladung e₇ und nicht e₈ ist, ist nicht gezeigt. OP3 und OP4 bleiben offen, kein Guard ist berührt. Notizen: `notes/research/predictions/Ergebnis_H128_Kollaps_Hilbert_Shift_Familiensymmetrie.md`, Skripte in `notes/research/hilbert_shift_felder_2026_11_24/kollaps_h128/`.

### Was die SU(3)-Entartung aufhebt: Konjugation und Einheit des Verdopplungsschritts (25.11.2026, Erkundung, nicht blind, k282)

Anschluss an k281, mit einer Bilanz der Setzungen für k275 bis k281 (`rueckwaerts/bilanz/`). Die beiden einfachsten Terme, die die Entartung aufheben, sind die zwei Strukturabbildungen des Schritts ℝ → ℂ: Tr(W∘σW) mit der Konjugation σ (e₇ → −e₇) und Tr((CW)∘(CW)) mit der Einheit C. Exakt gilt Tr((CW)²) = Tr W² − |d|² und für c = 0 Tr(W∘σW) = Tr W² − 4|v|². In su(3) erhält Tr W² alles, zusammen mit dem σ-Term nur so(3), zusammen mit dem C-Term nichts Kontinuierliches; die Ladungsmischung c ≠ 0 lässt von den 24 Würfeldrehungen 12 (A₄). Das ist die Kette aus r60, jetzt für das Potential. Der σ-Term koppelt das Feld an sein Konjugiertes (Majorana-Typ).

Die Vorzeichen der beiden Terme bleiben frei und entscheiden über das Vakuum (40 Starts je Punkt): Spin 1 leicht gibt ℤ₃, negativer Diagonalterm gibt V₄, Spin 1 schwer allein gibt ℤ₂ mit der flachen Richtung aus k279. Ein isoliertes ℤ₂-Vakuum trat in keinem der acht Vorzeichenfälle auf. Offen: ob der Turm die Vorzeichen festlegt. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k282/`.

### Beide Felder als ein Element: keine Ausrichtung (25.11.2026, Erkundung, nicht blind, k281)

Frage aus k280: Legt die Algebra das Vorzeichen der Kopplung fest? Das naheliegende Prinzip ist, beide Felder als Teile eines Elements W = Z_v(a) + Z_S(b) zu lesen. Dann füllen sie für ab ≠ −1 den ganzen spurfreien Teil von H₃(ℂ) (3 + 5 = 8 Dimensionen), und jedes Potential V = f(Tr W², N(W)) ist SU(3)-invariant. Das Vakuum ist die ganze Bahn W = (3ψψ⁺ − 1)/√6, ein ℂP². Numerisch erreichen 60 von 60 Starts je (a, b) dieselbe Höhe 1/√54 an verschiedenen Punkten, ohne Restgruppe in A₄ und ohne feste Mischungsspalte. Die Zwei-Feld-Vakua aus k280 liegen für beide Vorzeichen auf der Bahn und sind nicht ausgezeichnet. Das ℤ₃-Vakuum aus k278 ist im vollen Raum ein Sattel, außer bei a = ±1/√3.

Folgerung: Die Ausrichtungen aus k278 bis k280 (ℤ₃, ℤ₂, 45°, TM1-Spalte) entstehen dadurch, dass die Felder von Hand auf Teilräume eingeschränkt wurden. Das ist eine Setzung. Gebraucht wird ein Term, der Spin 1 und Spin 2 trennt (SO(3)- oder A₄-invariant, nicht SU(3)-invariant), etwa getrennte Massen. Das Ergebnis stand vor der Rechnung fest, deshalb Erkundung; H128 bleibt frei. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k281/`.

### Kopplung der beiden Felder: Winkel 45°, ℤ₂ geht in erster Ordnung verloren (25.11.2026, Erkundung, nicht blind, k280)

Anschluss an k278 und k279. Die niedrigsten gemischten Invarianten des Spin-1-Felds Z_v und des Spin-2-Felds Z_S sind exakt (Wolfram) I₁₁ = Tr(Z_v∘Z_S) = 2(b − a)·Σvₖsₖ sowie I₂₁ = Tr(Z_v²Z_S) und I₁₂ = Tr(Z_vZ_S²). Im ℤ₃-Vakuum v ∝ (1,1,1) und auf der flachen Richtung u = (cos θ, sin θ, 0) sind alle drei ∝ sin 2θ. Die Kopplung hebt die flache Richtung aus k279 also eindeutig auf: **θ = π/4**, Achse u = (1, ±1, 0)/√2, ein 2×2-Block mit gleicher Diagonale (maximale Mischung zweier Plätze). Der V₄-Punkt wird nicht gewählt. Das volle Minimum von V₁ + V₂ + ε·I₁₁ bestätigt 45,00° in 40 von 40 Starts für jedes ε ≠ 0. Dieselbe Kopplung bricht aber die ℤ₂ in erster Ordnung (kleine Nebendiagonalen ∝ ε), und eine gemeinsame Restgruppe gibt es nicht. Das ist das Ausrichtungsproblem der Literatur.

Lesart als Mischung (Setzung: Massenmatrix des zweiten Sektors gleich dem reellen Teil von Z_S, erster Sektor ℤ₃-diagonal): Festgelegt ist nur die Spalte der Achse u, nämlich (2/3, 1/6, 1/6) oder (0, 1/2, 1/2), die erste oder dritte Spalte der tribimaximalen Matrix. Die erste ist die TM1-Spalte (wie k256/H8), die zweite hat θ₁₃ = 0. Welche auftritt, hängt an einem hier freien Vorzeichen; die anderen Eigenwerte sind entartet, und die Spalte verschiebt sich in erster Ordnung in ε. Das ist deshalb keine Vorhersage. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k280/`.

### Zweites Feld im Spin-2-Teil: ℤ₂ nur als entartetes Vakuum (25.11.2026, Erkundung, nicht blind, k279)

Anschluss an k278. Ein einzelnes Feld im Spin-2-Teil (reell symmetrisch, spurfrei, Diagonale a, Nebendiagonale s), gemischt mit seiner Ladungsdrehung Z_b = S + b·C·S, hat exakt (Wolfram) Tr Z² = |a|² + 2(1 + b²)|s|² und N(Z) = a₁a₂a₃ + 2(1 − 3b²)·s₁s₂s₃ − (1 + b²)·Σaₖsₖ². Mit t = √(1 + b²)·s und γ = cos 3φ (tan φ = b) ist N = ½[(1 + γ)·det(D + T) + (1 − γ)·det(D − T)]. Daraus folgt die Vakuum-Menge ohne Rechnung, deshalb Erkundung und kein blinder Test (H128 bleibt frei): Für |γ| < 1 sind die Maxima von N die drei Großkreise uₖ = 0 der Achse u auf der Bahn (3uuᵀ − 1)/√6. Auf ihnen ist die Restgruppe fast überall **ℤ₂** (Vorzeichenwechsel zweier Plätze), an den Punkten u = eₖ die Kleinsche **V₄**. Numerisch erreichen 60 von 60 Zufallsstarts je b dieselbe Höhe 1/√54, mit ℤ₂ in 299 von 300 Läufen (b = 0,25 bis 4). Bei b = 0 und b = ±√3 ist N SO(3)-invariant, und es gibt keine Ausrichtung.

Folgerung: ℤ₂ kommt mit einem zweiten Feld vor, ist aber nicht festgelegt. Der Winkel auf dem Kreis ist eine exakt flache Richtung jedes Ein-Feld-Potentials und entscheidet zwischen ℤ₂ und V₄ (V₄ führt nach H39 auf trimaximale Mischung, widerlegt). Aufheben kann sie nur eine Kopplung an das erste Feld oder ein Term außerhalb des Ein-Feld-Prinzips. Weiter gesetzt: das Feld im Spin-2-Teil, die Plätze als Generationen, die Mischung b, alle Skalen. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k279/`.

### Ein-Feld-Prinzip für das Flavon-Potential (24.11.2026, Erkundung, nicht blind, k278)

Anschluss an r60.5. Ist der Flavon **ein einziges Element** der Albert-Algebra, Z_a = X(v) + a·C·X(v) mit beliebigem a, dann gilt exakt (Wolfram): Tr Z² = 2(1 + a²)|v|², N(Z) = 2(3a − a³)·v₁v₂v₃ und Tr Z⁴ = (Tr Z²)²/2. Ein Σv⁴-Term tritt nie auf. Jedes Potential eines Felds hängt also nur von |v|² und xyz ab, und die Ausrichtung ist zwingend (1,1,1) mit Restgruppe ℤ₃ (gedämpfte Dynamik wie k274: 80 von 80 Läufen). Fehlt der kubische Term (κ = 0, oder a ∈ {0, ±√3}, wo N(Z_a) ≡ 0 ist), bleibt das Vakuum unausgerichtet. **Folgerung:** ℤ₂ (Neutrino-Lesart) verlangt ein zweites, unabhängiges Feld. Geladene Leptonen und Neutrinos können nicht dasselbe Vakuum lesen. Das entspricht dem Zwei-Flavon-Aufbau der Literatur, folgt hier aber aus dem Prinzip. Offen: wo das zweite Feld sitzt (Kandidat: Spin-2-Teil) und ob r42 die Mischung a festlegt. Ein blinder Test (H128) wird damit denkbar. OP3/OP4 offen. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k278/`.

### Runde r60: Trialität, Familien-SO(3) und ihre Brechung zu A₄ (24.11.2026)

Auf Entscheidung des Autors („erstmal r60, dann weiter rechnen“) bündelt Runde v4.10.0-r60 die Erkundungen k275 und k277 und den Test H127 im Companion. Die Artikel ziehen später nach. Die Runde rechnet nichts neu. **r60.1:** In der Albert-Algebra ist der Kommutant von G₂ in f₄ eine Familien-SO(3), die auf den drei Plätzen als Vektor wirkt. Die Ladung bricht sie genau zu A₄, und zwar nur im farbneutralen Teil. A₄ ist damit hergeleitet statt gesetzt. **r60.2 (H127):** Die Brechung ist reiner Spin 3 (bestätigt). Stufe B ist nach Wortlaut widerlegt (Mangel der Vorab-Notiz). **r60.3:** Bei exakter A₄ bleiben die Quarks entartet, V_CKM = 𝟙 (No-go für jede SO(3)-verträgliche Kopplung). **r60.4:** Der xyz-Term ist die kubische Albert-Norm des ladungsgedrehten Flavons, N(CX) = −2v₁v₂v₃. **r60.5:** Ein Potential nur aus CX erzwingt die Ausrichtung ℤ₃. Mit gemischten Termen entscheidet ein freier Koeffizient zwischen ℤ₃ und ℤ₂, deshalb gibt es keinen blinden Test (H128 frei). **r60.6:** Die offene Wahl ist von der Slot-Symmetrie zu den Koeffizienten eines Potentials gewandert. Guards unverändert, OP1–OP5 offen. Notizen: `notes/research/v4_10_0_r60/`.

### Quark-No-go und xyz als kubische Albert-Norm (24.11.2026, Erkundung, nicht blind, k277)

Anschluss an H127. **No-go:** Auf den Quark-Tripletts sind A₄-invariante und SO(3)-invariante Operatoren dasselbe (dim 36; Spin 1 ⊗ Spin 1 hat nur l = 0, 1, 2, und A₄ hat dort außer l = 0 kein Invariantes). Jede SO(3)-verträgliche Konstruktion aus der Ladungsbrechung bleibt für die Quarks deshalb SO(3)-invariant, in jeder Ordnung. Solange A₄ exakt gilt, folgen entartete Massen und V_CKM = 𝟙 (H39d hergeleitet). **Der kubische A₄-Term ist algebraisch:** Für einen Flavon v in den e₇-Anteilen ist die kubische Norm nach der Ladungsdrehung N(C·X(v)) = −2 v₁v₂v₃ (Wolfram exakt). Den xyz-Term, den A₄-Modelle von Hand ansetzen, liefert also die Albert-Algebra. **Ausrichtung:** Ein Potential nur aus C·X erzwingt (1,1,1) mit Restgruppe ℤ₃ (Lesart der Dirac-Sektoren). Gemischte Terme bringen Σvᵢ⁴ mit freiem Koeffizienten, und dann entscheidet das bekannte Phasendiagramm zwischen ℤ₃ und ℤ₂. Kein blinder Test möglich, H128 bleibt frei. Offen: ein Prinzip für die Koeffizienten. OP3 offen. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k277/`.

### Test H127: Die Ladungsbrechung ist reiner Spin 3 (24.11.2026, blind, k276)

Anschluss an k275. Vorab-Notiz vor der Rechnung (ba473c5). **Stufe A bestätigt:** Die Ladungsstruktur L_e₇ je Platz, eingeschränkt auf den farbneutralen Teil H₃(ℂ) (dieselbe Art Objekt wie eine Massenmatrix MM†), liegt unter der Familien-SO(3) **ganz im Spin-3-Teil** (w₃ = 1 exakt, Wolfram; End(1 ⊕ 3 ⊕ 5) hätte auch l = 0 … 4). Sie ist A₄-invariant und wechselt unter den ungeraden Elementen das Vorzeichen. Die Brechung SO(3) → A₄ ist damit ein einziger Spin-3-Tensor vom Typ xyz (t_ijk = |ε_ijk|), genau das Objekt, das A₄-Flavon-Modelle von Hand ansetzen. **Stufe B nach Wortlaut widerlegt, inhaltlich offen:** Die vorab gewählte Kopplung K = Σ_Y L_Y · L_Y ist auf antisymmetrischen Operatoren (3/2) mal der Projektor auf f₄ (Schur, Rang 52), und L_e₇ steht senkrecht auf f₄. K gibt die Brechung deshalb nicht an die Quarks weiter, und die Leckordnung bleibt offen. Das ist ein Mangel der Vorab-Notiz, kein Befund über die Quarks. Eine Massenmatrix entsteht erst mit einem Vektor (M ∝ t·v), und das bleibt Setzung. OP3 offen. Ablage: `notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/h127/`, Notizen unter `notes/research/predictions/`.

### Trialität und drei Generationen: Albert-Algebra (24.11.2026, Erkundung, nicht blind, k275)

Anschluss an k273 (Lücke Spin ½ gegen Spin 1). In der Albert-Algebra H₃(𝕆) (Träger der Trialität, drei Plätze; dim Der = 52 = f₄) ist der Kommutant von G₂ eine **so(3), die auf den drei Plätzen als Vektor wirkt** (ε eingebaut über den antisymmetrischen Teil); der Kommutant der Farbe ist su(3)′ ⊃ so(3). Farbtripletts: alle Spin 1 (su(3)′-Fundamentale), und die so(3) vertauscht dort **exakt** mit der Ladungsstruktur (L_e₇, R_e₇ je Platz). Farbsinguletts: 1 ⊕ 3 ⊕ 5; in span(1, e₇) mischt L_e₇ die Eins (Spin 2/0) mit e₇ (Spin 1) und bricht die so(3) (Python und Wolfram gleich). **Rest mit Ladung: genau A₄** (12 der 24 Oktaeder-Elemente, die geraden; Ikosaeder bricht) – die Slot-Symmetrie, die r33/r55 bisher gesetzt hatten. Lesart: Quarks tragen die Familien-SO(3) exakt, Leptonen nur A₄ (vgl. kleine CKM, große PMNS, H125); nicht gerechnet. Nicht gezeigt: dass die Plätze Generationen sind, die Einbettung in den Turm, Massen. OP3/OP4 offen, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/trialitaet/README.md)

### Veröffentlichung v5.4.0 (24.11.2026)

Companion v5.4.0 ist veröffentlicht, DOI [10.5281/zenodo.24500009](https://doi.org/10.5281/zenodo.24500009), neue Version von v5.3.0 (Concept-DOI 10.5281/zenodo.19210728). Das Paket enthält die Runden v4.10.0-r31 bis r59. Das Physik-Paper steht damit auf r59: durchgerechneter OP5-Fall, Ergänzungen im Grenzen-Teil aus r52–r58 und ein Absatz zur Händigkeitsserie (H125: Vorzeichen der leptonischen CP-Phase unter einer Setzung, prüfbar bis etwa 2035; Cayley-Dickson-Turm legt keine Zahl fest). Zwei überbreite Formelzeilen in r38 und r46 wurden nur umbrochen. Kein OP und kein Guard ist geschlossen. Der deutsche Preprint steht auf Fassung 0.3.0 (DOI 10.5281/zenodo.24497991).

### Runde r59: Die Drehsinn-Reihe und der Hilbert-Shift-Turm (24.11.2026, Sammelrunde)

Auf Entscheidung des Autors („Erst Sammelrunde r59, dann Preprint“) bündelt Runde v4.10.0-r59 die Erkundungen k245–k274 und die Tests H125 und H126 im Companion, damit der deutsche Preprint 0.3.0 sie nach der Regel „Hauptpaper bleibt Quelle“ zitieren kann. Die Runde rechnet nichts neu und übernimmt den damals festgehaltenen Status: **Teil A, Drehsinn** (r59.1–r59.6): Hopf-Wert 1/√3 aus dem Nullpunkt j + ½ (Daten verfehlt), Restdrehung −π des größten Formzyklus (γ_M eingesetzt), τ_T = −τ_M, a − b mit der Parität von τ, Λ ↔ Drehrate nur Umbenennung; der absolute Drehsinn ist die Wahl von i, eine Konvention. H125 Stufe A bestätigt (nicht blind), Stufe B offen (sin δ_PMNS < 0 unter S1, Frist 2035). **Teil B, Turm** (r59.7–r59.14): Erzeugungsregel HS(0)–HS(3), ab HS(4) keine stetige Symmetrie mehr, diskrete S₃ und Bott-Periode, K = ⅔ genau bei exp(uπ/4), Mischung nur in bekannten Mustern, H126 nicht prüfbar, N_c = 3 im Turm-Modell erzwungen, CP-Phase erst ab N = 3, Duffing-Term ohne Strukturänderung. **r59.15 (Bilanz):** Nichts leitet β, Massen, Mischungswinkel oder Λ her. Alles außer H125/H126 nicht blind. OP1–OP5, Q1a offen; kein Guard berührt. [Runde](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r59/README.md)

### Nichtlineares Ursprungsfeld (24.11.2026, Erkundung, nicht blind, k274)

Anschluss an k272. Mit ψ̈ = −ω²ψ − λ|ψ|²ψ entsteht eine **Skala** (Duffing: T ≈ 2π(1 − 3λA²/8), Wolfram exakt über K(m)), die **Struktur** bleibt: Der Term ist G₂-äquivariant, Kreisbahnen exp(uΩt)ψ₀ mit Ω² = ω² + λ|ψ₀|² sind bis HS(3) exakt (Residuum ≤ 5·10⁻¹³) und brechen ab HS(4). Bei HS(1) präzedieren alle echten Ellipsen (Bertrand), geschlossen bleiben nur Linie (HS(0)) und Kreis (eine Generation); der Präzessionssinn folgt dem Umlaufsinn, einen Drehsinn wählt λ nicht. Für λ < 0 wechselt die Rückstellung bei |ψ| = ω/√|λ| das Vorzeichen: Oberhalb liegt das Feld im gespaltenen Fall von k272 (Lesart: dynamische M/T-Grenze, nicht gerechnet). OP1/OP3/OP5 offen, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/nichtlinear/README.md)

### Drei Generationen rückwärts (24.11.2026, Erkundung, nicht blind, k273)

Eine CP-Phase gibt es erst ab N = 3 (N = 2: J ≡ 0, Wolfram exakt); bei N = 3 ist jede Quartett-Invariante J·εε, und J ist ein Bargmann-Viereck aus Flavour- und Massenprojektoren: drei Generationen sind die kleinste Zahl mit Flavour-Holonomie. Ein Kreuzprodukt hat der Turm nur auf Im ℍ und Im 𝕆, ein dreidimensionales ε nur auf Im ℍ. Lesart: Die Generationsebene ist eine weitere HS(2)-Stufe, die **als Vektor** (Automorphismen SO(3)) wirkt; ℍ = 1 ⊕ 3, die Eins ist Singulett. Der Turm liefert über der Farbe die Verdopplungseinheiten e₈, e₁₆, e₃₂: Sie vertauschen mit Farbe und Ladung (Universalität), wirken aber als Spin ½, also als Dublett (zwei Generationen, wie ℂ⊗𝕊). Das ist der bekannte Rollentausch (Spin ½ gegen Spin 1) von der Rückwärtsseite. Offen: eine Turmstufe mit adjungierter HS(2)-Wirkung (Kandidat Trialität, nicht gerechnet). OP3/OP4 offen, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/generationen/README.md)

### Feldkonfigurationen des HS-Turms rückwärts (24.11.2026, Erkundung, nicht blind, k270–k272)

Anschluss an k253–k256. Von oben gelesen ist fast jede Wahl im Turm erzwungen oder Konvention. **Drei Farben:** Der Turm bietet je Stufe N_c = 0, 1, 3, 3, 4 Leitern (Radon–Hurwitz, eine Einheit fest). Im Turm-Modell (Ladung k/N_c, gerade Sektoren links, wie r43) sind nur N_c = 2 und 3 anomaliefrei mit reinen Singulett- und Fundamentaldarstellungen; der Turm erreicht davon nur N_c = 3, zuerst bei 𝕆 (sympy und Wolfram; Gegenprobe Q_u = ½ + 1/(2N_c) = (N_c − 1)/N_c ⇒ N_c = 3). **HS(2) allein ist anomal** (Tr Y³ = 3/4, ein Dublett, Witten): Der Turm muss bis zur Farbe. SU(3) bleibt genau bei **einer** festen Oktonion-Einheit; J = iL_u ist die Fock-Parität. **Drehsinn:** Auf ℂ ein echtes Bit, ab ℍ durch innere Drehung wegdrehbar (Konvention); als Bit bleibt links/rechts, das r43 per Anomalie wählt, bis auf den Frame-Spiegel. Der Projektor ½(1 + iL_u) ist auf der HS(1)-Ebene die Projektion auf einen Kreisanteil; HS(0) (a = b) gewichtet beide gleich. **Ursprungsfeld variiert** (ψ̈ = gω²ψ, alle 27 Vorzeichenmuster der drei Shifts): Nur (−,−,−) gibt kompakte G₂/SU(3) ohne Nullteiler; jedes +1 gibt gespaltene Oktonionen (Lecks ab der betroffenen Stufe, sl(3,ℝ) bzw. su(2,1) statt SU(3)), jedes 0 eine entartete Algebra. Amplitude, Frequenz und Phase wirken oben nicht. Gesetzt bleiben der r43-Rahmen und M gegen T; Massen, Koide-δ und Generationenzahl offen. OP1/OP3/OP5 offen, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/README.md)

### H126: PMNS aus der Kopplung zweier Oktonion-Richtungen (24.11.2026, Test, nicht prüfbar, k257)

Vorab-Notiz 0a1bd3aa (vor der Rechnung). Elektron- und Neutrino-Richtung mit Winkel χ, Neutrino-Zustand in Koide-Form, Massenmatrix M_jk = ⟨g_j, Ψ_ν(Ψ_ν g_k)⟩ mit e₈ als i. **Strukturprüfung (Wolfram exakt):** MM† hat für alle χ, δ_ν die Eigenwerte {0, 2cos²χ, 2cos²χ}, ist also überall entartet, und die Nicht-Assoziativität trägt exakt null bei (M − M_assoz ≡ 0). Nach dem festgelegten Kriterium ist H126 **nicht prüfbar**; der Datenvergleich zählt nicht. Grund: Die Paarung liest nur 1 und e₈; mit e₈ als i ist jedes V_w zweidimensional komplex (wie r13), der Assoziator fällt aus den gelesenen Komponenten heraus. Ein neuer Versuch bräuchte eine andere Paarung (neue Nummer, neue Vorab-Notiz). OP3/OP4 offen, kein Guard berührt. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/predictions/Ergebnis_H126_Kopplung_zweier_Richtungen.md)

### Mischungsmatrix aus der Kopiengeometrie? (24.11.2026, Erkundung, nicht blind, k256)

Anschluss an k255. Mit der S₃ der Kopien als Restsymmetrie stehen alle Mischungsmuster vor der Rechnung fest: beide Sektoren ℤ₃ → keine Mischung; Neutrinos ℤ₃ → trimaximal (wie H39a, widerlegt); Neutrinos mit Kopienspiegelung → θ₁₃ = 0 (ausgeschlossen). **Wörterbuch** (Flavour = Kopienbasis): TM2-Spalte (1,1,1)/√3 = reelle Eins, TM1-Spalte (2,−1,−1)/√6 = imaginäre Kopienachse; genau Konjugation ∘ Kopienspiegelung hält die TM1-Spalte (Majorana-artig) und gibt mit CP-Lesart H8 zurück. Nichts jenseits bekannter Muster (H4, H8, H39). Ein blinder Test braucht eine neue Zutat; vorgesehen ist H126 (nicht-assoziative Kopplung zweier Oktonion-Richtungen mit Winkel χ, Vorab-Notiz zur Freigabe). OP3/OP4 offen, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/mischung/README.md)

### r13 neu gelesen: S₃-Zyklus als Generationsschritt? (24.11.2026, Erkundung, nicht blind, k255)

Anschluss an k254. Das r13-Ergebnis („Zyklus unter der Ladung nur Phase“) ist **nicht allgemein zwingend**. Die 120°-Drehung ψ hält die r13-Ladungsachse e₈ fest und vertauscht mit L_{e₈}; deshalb gibt sie dort nur Phasen. In der Basis der drei Oktonionen-Kopien ist derselbe Operator eine Vertauschung: Auf V_w = span{1, w⊗f₁, w⊗f₂} trägt S₃ die Permutationsdarstellung 1 ⊕ 2, die Zustände g_k = 1/√3 + √(2/3)·w⊗f_k sind orthonormal, liegen je in einer Kopie **unter dem magischen Winkel** zur Eins (der in r13 fehlende Bezug ist nativ) und werden von ψ zyklisch vertauscht; in der Eigenbasis ist ψ = diag(1, ω, ω̄), die r13-Phase. **Koide (Wolfram exakt):** Für Ψ = α + β·w⊗n(δ) ist K = (α² + β²)/(3α²), also K = ⅔ genau für β = α, d. h. Ψ = exp(uπ/4) (Achteldrehung, ρ² = ½ wie r12, Phase π/4 wie H123); dann Brannen-Form 1 + √2 cos(δ − 2πk/3). δ bleibt frei (nur 120°-Schritte sind Symmetrie). Die Spiegelungen von S₃ kehren L_{e₈} um (S₃ = ℤ₃ ⋊ ℤ₂, vgl. H125). **Grenze:** Die Kopienladungen vertauschen nicht, ihr Mittel ist ½·𝟙; in ℂ⊗𝕊 passen drei Generationen nicht. Die Sedenionen liefern Generations-Etikett und Mischgeometrie (straffer Rahmen, Hauptwinkel 60°, nicht-assoziative Kopplung in die dritte Kopie; Nullteiler liegen zwischen den Kopien), den Teilcheninhalt nur mit drei orthogonalen Trägern (Weg B oder höhere Kopienregister). OP3/OP4 offen, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/r13/README.md)

### Warum bringt HS(4) nichts Neues? (24.11.2026, Erkundung, nicht blind, k254)

Anschluss an k253. „Nichts Neues“ gilt nur für die stetige Symmetrie (Der bleibt g₂). Bei HS(4) (Sedenionen) brechen Alternativität, Moufang-Identität und Normmultiplikativität (Hurwitz: nur 1, 2, 4, 8); Flexibilität und Potenzassoziativität bleiben bis n = 6. Die Nullteiler sind die Lecks des Atlas: Kern von L_a vierdimensional, G₂-Bahn 11-dimensional (Moreno). **Neu ist eine diskrete Symmetrie:** Wolfram findet exakt 6 G₂-verträgliche Automorphismen (S₃, Standarddarstellung auf den zwei Kopien der 7, Vorzeichen auf e₈); jede Spiegelung hält eine Oktonionen-Unteralgebra fest, die drei Kopien schneiden sich nur in ℝ und werden von S₃ vertauscht (Triole, Kandidat für Generationen; nach r13 wirkt der Zyklus unter Q_* aber als Phase, offen). **Kreisachsen:** Die größte Menge verträglicher (antikommutierender) Achsen ist 1, 3, 7, 8, 9 für n = 1 … 5, genau Radon–Hurwitz ρ(2ⁿ) − 1; fortgesetzt 0, 1, 3, 7 | 8, 9, 11, 15 | 16, …, also Bott-Periode: HS(n + 4) hat 8 Achsen mehr als HS(n). Der Turm hört nicht auf, er wird periodisch mit Periode 4; HS(6) hat 11 = 1 + 3 + 7 Achsen (Dixon) an der Stelle von HS(2). Algebra aus der Literatur, nur nachgerechnet; OP1, OP3, OP5 offen, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hs4/README.md) **Nachtrag 27.11.2026 (k407):** Die Periode 4 gilt für die Radon–Hurwitz-Obergrenze; für die Einheiten des Turms sind bei HS(6) und HS(7) nur 10 und 11 Achsen verträglich (nicht 11 und 15), die Periode ist dort 8.
### H125: Relatives CP-Vorzeichen zwischen Leptonen und Quarks (24.11.2026, Stufe A bestätigt, Stufe B offen, k252)

Nach k250 ist ein absoluter Drehsinn eine Konvention (Wahl von i). H125 fragt nach einem relativen. Vorab-Notiz 76f7a6c, Freigabe „mach weiter“. **Stufe A (nicht blind):** Die neutrale Familien-su(2) der Sedenionen (r14.4, unter CT-003) erfüllt auf dem Leptonblock H_n die Relation [R_e7, R_e8] = −2R_e15 und auf dem farbigen Block +2R_e15; Ursache ist die Nichtassoziativität der Rechtsmultiplikation. Relativ zum Lorentz-Spin (Linkswirkung von H, B = 1/4 + i/4) ist das Lepton-Dublett das komplex konjugierte: Bargmann-Invariante der Oktant-Projektoren 1/4 − i/4 gegen 1/4 + i/4 bei den Quarks, in allen 24 + 24 Zuordnungen mit vollem Rang (numpy auf der Infrastruktur von search.py; Wolfram exakt: B = 1/4 + is/4 für [J_x, J_y] = isJ_z). Das relative Vorzeichen bleibt unter i ↦ −i erhalten, weil beide Sektoren zugleich konjugiert werden; es ist der erste Befund der Drehsinn-Reihe, der ein Vorzeichen nicht setzt. **Stufe B (blind gegen künftige Daten):** Unter der Setzung S1 (CP entsteht in beiden Sektoren gleich aus der Familienstruktur) gilt sign J_PMNS = −sign J_CKM, also sin δ_PMNS < 0; entschieden bei ≥ 3σ, Frist 2035. NuFIT neigt heute schon dazu, entscheidet aber nichts; Grundwahrscheinlichkeit ½. OP3, OP4 offen; kein Guard berührt. [Ergebnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/predictions/Ergebnis_H125_Relatives_CP_Vorzeichen.md)

### Eine Erzeugungsregel für den Hilbert-Shift-Turm (24.11.2026, Erkundung, nicht blind, k253)

Frage des Autors: Gibt es eine Feldkonfiguration (oder Familie) für den ersten Hilbert-Shift, eine für den zweiten und von dort aus für alle folgenden, und werden die späteren einfacher, weil sie in bekannte Physik münden? **Regel:** Der Feldwert ψ lebt in der Cayley–Dickson-Algebra A_n (Dimension 2ⁿ = Trägergröße des Atlas), jeder Shift fügt eine neue imaginäre Einheit hinzu, und die Grundbahn ist ψ(t) = exp(uωt)ψ₀ mit einer Einheits-Imaginären u. **HS(0):** reelle Schwingung auf einer Linie; in HS(1) eingebettet ist das ψ = a e^{iωt} + b e^{−iωt} mit a = b, also zwei gleich starke Gegen-Kreisanteile (Kelvin-Paar), Fläche 0. Die Zeitumkehr vertauscht a und b, HS(0) ist genau die zeitumkehrinvariante Teilfamilie. **HS(1):** alle Ellipsen mit a ≠ b; Fläche π(a² − b²) = U(1)-Ladung (Wolfram exakt); die zwei Kreisanteile sind die sym/antisym-Trennung des HC, die Halbachsen a ± b die Periapsis-Aufspaltung; ein ungerader Stoß erzeugt sie, der Drehsinn u = ±i bleibt gesetzt. **HS(2):** H = ℂ², Zustände auf der Hopf-Sphäre, Berry-Phase γ = −Ω/2: die erste Holonomie (HS(1) hat keine), SU(2), Chiralität aus Links- gegen Rechtsmultiplikation. **HS(3):** Der(𝕆) = g₂, Stabilisator einer Einheit su(3). **Ab HS(4) nichts Neues:** dim Der(A_n) = 0, 0, 3, 14, 14, 14 (n = 0 … 5, Python; Wolfram bis n = 4 gleich), Stabilisator 0, 1, 8, 8, 8; die Kreisbahn schließt nur bis 𝕆 für jedes u (max|L_u² + 1| ≈ 10⁻¹⁶, bei den Sedenionen 0,85), dazu Nullteiler: der Lecktest des Atlas als Rechnung (Hurwitz). Danach baut der Turm aus Produkten; HS(6) = ℂ⊗ℍ⊗𝕆 = HS(1)⊗HS(2)⊗HS(3) (Dixon), mit U(1), SU(2), SU(3) je einmal auf einer Divisionsstufe. **Grenzen:** Die Algebra ist Standard, neu ist die Zuordnung zum Turm (Lesart). Drehsinn, Achse und Richtung bleiben gesetzt; die Gruppen sind Symmetrien des Feldwerts, keine Eichfelder; Hyperladung und Kopplungen nicht hergeleitet; „einfacher“ gilt algebraisch, nicht dynamisch gezeigt. OP1, OP3, OP5 offen; kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/README.md)

### Drehsinn aus dem Lichtgewicht? (24.11.2026, Erkundung, nicht blind, k250)

Frage aus dem Gedankenexperiment: Wenn der HC das Lichtgewicht a = b leicht stört, wirkt a − b dann wie ein Drehmoment und wählt den Drehsinn? **Nein.** a und b sind Diagonalgewichte (⟨σ_z⟩); unter der Orientierungsumkehr (ω ↦ ω², z ↦ z̄) bleiben sie unverändert, ein Umlaufsinn kippt. Unter dem Tausch M ↔ T (R = σ_y wie T = σ_z, r81.6(b)) wechselt a − b das Vorzeichen: Es hat die Parität von τ, nicht von ε, und zusammen mit einer orientierten Größe ergibt sich wieder τε aus H123. **Referenzwahl r14.2 mit a ≠ b (Wolfram, symbolisch):** Der Grundzustand (x, 1, 1) von −(aQ + bR) ist für alle a, b > 0 reell und positiv; die Bargmann-Invariante (x² + 2ω)³ hat für jedes reelle x dasselbe Phasenvorzeichen (Im = √3), das nur ω festlegt; K = ⅔ gilt nur bei a = b. Am Photonpunkt ρ = I/2 kann keine unitäre (HC-)Dynamik a = b stören. Auf dem Drei-Mulden-Ring ist eine statische Störung periodisch und gibt kein Netto-Drehmoment (Lesart). **Bilanz:** Über k245–k250 ist der Drehsinn überall gesetzt; die offene Wahl ist bei ε angekommen, also bei der Wahl von i, die über ℂ eine Konvention ist. Prüfbar bleibt ein *relativer* Drehsinn (Kandidat r14.4: entgegengesetzte Orientierung auf Leptonen und Quarks) und der Betrag bei Matter-Gewichten (bewusst nicht eingesetzt). H125 bleibt frei. OP1, OP3 offen; kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/drehsinn_lichtgewicht_2026_11_24/README.md)

### Λ und die Drehrate der Scheibe (24.11.2026, Erkundung, nicht blind, k251)

Frage des Autors: Hängt die kosmologische Konstante an der Winkelgeschwindigkeit der Drehung aus dem Gedankenexperiment „Zeit als Restdrehung“, eventuell in Kombination mit Umlaufsinn, Eigenfrequenz ω₀ und Länge ℓ des Sektorstrings? Dimensional passt Λc² ∝ Ω²; verlangt wäre Ω ≈ 0,8 H₀, eine Umdrehung pro Hubble-Zeit. **Ausgeschlossen:** räumliche Wirbelung (Gödel exakt Λ = −ω², falsches Vorzeichen; im expandierenden Raum verdünnt sich 2ω² wie a⁻⁴; CMB-Schranke (ω/H)₀ < 4,7·10⁻¹¹ lässt höchstens 10⁻²¹ von Λ zu) und Drehenergie eines inneren Feldes (w = −1 nur ohne Drehung; Kreisbahn ist Staub, Ladung verdünnt sich mit a⁻³). **Möglich, aber konventionell:** Im euklidischen de Sitter ist die Zeit ein Drehwinkel mit Periode 2π/Ω und Λ = 3Ω² (Gibbons–Hawking; im Repo als r06, KMS bei 2π/κ); positives Λ gehört zu geschlossener Drehung, AdS hat keine erzwungene Periode. Für die Kombination des Autors gilt im mitrotierenden System r̈ = (Ω² − ω₀²)r, im de-Sitter-Patch r̈ = (Λ/3)r: **Λ/3 ↔ Ω² − ω₀²**, positiv genau wenn die Drehung die Eigenfrequenz überholt. Das ist ein Formvergleich, keine Herleitung, mit demselben Frame-Risiko wie T9. Der Umlaufsinn geht nur als s² = 1 ein (Λ ist skalar), höchstens als Produkt zweier Orientierungen wie τε. Mit ω₀ = πc/ℓ: Λ = 3π²(r² − 1)/ℓ², r = Ω/ω₀; die Skala wandert zu ℓ (≈ 3,8 Hubble-Radien für r ~ 1, sonst r² − 1 ≈ 10⁻¹²³ bei Planck-Länge). **Urteil:** Verknüpfung nur konventionell, ohne unabhängige Festlegung von Ω oder ℓ eine Umbenennung von Λ, wie die Epoche in r56.4. Wolfram exakt; OP5 offen, r56 unverändert, H125 frei, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/lambda_drehrate_2026_11_24/README.md)

### Restdrehung als Holonomie der Drei-Sektor-Scheibe (24.11.2026, Erkundung, nicht blind, k246)

Anschluss an das Gedankenexperiment „Zeit als Restdrehung“ (Zeit = aufsummierte Drehung nach einem Formzyklus, wie bei der fallenden Katze). Gefragt war, ob ΔΦ = γ_M·A (I1-Brücke, A = ½) die Holonomie eines konkreten Formzyklus von drei Bögen auf dem Kreis ist. Der mechanische Zusammenhang folgt aus Drehimpuls null. **Kreismodell vom 12.11. (fester Radius, formunabhängige Massen):** Krümmung exakt null, kein Zyklus hinterlässt eine Drehung. **Radiale und tangentiale Welle mit Phasenversatz:** Restdrehung je Zyklus exakt −4πab/(a² + 2); die Kopplung ist genau bei der Koide-Amplitude a = √2 (K = ⅔) maximal, eine Umschreibung des bekannten 45°-Winkels. **Massen an den Bögen (m ∝ ℓ^p):** Der größte Formzyklus, bei dem jeder Bogen einmal leer wird, dreht die Scheibe um genau −π, für jedes geprüfte p > 0. Liest man γ_M als Kopplung des Zusammenhangs (Ashtekar–Barbero, γK), folgt ΔΦ = γ_M · ½. γ_M selbst entsteht aus der Geometrie nicht (die Krümmung enthält nur π und √2) und bleibt eingesetzt; die offene Wahl wandert von „eine Lichtquerung“ zu „größter Formzyklus“. Drehsinn gesetzt. Wolfram exakt, numerische Kontrolle; ein falsches sympy-Integral (−1,26 statt −π) wurde dabei gefunden. OP3 offen, kein Guard berührt, CT-001/CT-002 unverändert. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/holonomie_restdrehung_2026_11_24/README.md)

### Licht als Vermittler, Zeit aus Stringbewegung (Erkundung, 24.11.2026)

Der Autor hat eine seiner frühesten Ideen wieder aufgenommen: das Licht als Vermittler zwischen den Sektoren. Im Hauptkorpus steht sie als Federmodell (das Photon als masseloser Knoten zwischen Materie bei z⁻ = +β und Tachyon bei −β) und als Photonpunkt P, an dem Materie und Tachyon ihren Unterschied verlieren (r19). Spätere Runden haben sie zerlegt: z⁻ = 0 ist meist R (r21/r22), keine endliche Kaskade erreicht P (r23), die Dualität verbindet M und T direkt. **Gedankenexperiment (Lesart):** Zeit ist die Restdrehung (Holonomie), die nach einem Schwingungszyklus bleibt; Zyklen ohne umlaufene Fläche erzeugen keine Zeit. HS(0) ist zeitlos und stabil (ein Kanal, keine Fläche), HS(1) bringt den HC und die erste Ebene, HS(2) die erste Holonomie als Urknall. Im Julia-Bild (c = −1 + iγ) liegt der Zyklus bei γ = 0 auf der Achse (Fläche 0); bei γ ≠ 0 fängt ein anziehender 3-Zyklus jede Welle von außen ein, und die Fläche hat das Vorzeichen von γ (k249). Strömungsbild: Kirchhoff-Ellipse, inverse Kaskade, Burgers-Einstrom und Superradianz-Abgabe als Energiebilanz. **Rechnungen:** Ein Lichtsignal legt die Zeitrichtung τ in M fest, und unter der Tachyon-Abbildung mit holomorpher Adjungierter liest T den Gegensinn (k247, Wolfram exakt). Im Drei-Mulden-Modell ist die Schwelle zur Rotation ⅔ der Pendelfrequenz (nur Geometrie), ohne Zahl des Companion (k248). P erfüllt das Vermittler-Profil r30.7 nicht (A4, A5). **Der Drehsinn ist an keiner Stelle hergeleitet**; herleitbar wären nur Schwelle und Betrag, mit bestimmtem Außenfeld. Nicht blind, keine H-Nummer (H125 frei), keine Runde; OP1, OP3, OP5, Q1a offen, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/licht_vermittler_zeit_2026_11_24/README.md)

### H123 / Runde r58: Zeitlich geordnete Oktant-Auslese auf einer Punktierung (Q1a) (23.11.2026)

Faden „Auslesegesetz Q1a als H123 testen“, Freigabe des Autors „Committen und rechnen“. Vorab-Notiz 1a4662ef, Wolfram exakt, Qiskit-Zyklustest als
unabhängige Kontrolle; teilweise nicht blind. Gefragt ist, was eine Auslese in drei zeitlich geordneten Fenstern R → T → J_B (Bargmann-Invariante des
Oktant-Tripels) auf einer Punktierung vom Spin j leistet. **H123a bestätigt (nicht blind):** B = 2^(−3j) e^(iτεjπ/2) für alle j ≤ 20; die Zeitumkehr des
Protokolls (Reihenfolge umkehren und antiunitäres Θ_j) lässt B fest, wie r31.2 für Spin ½. **H123b widerlegt (erwartet):** Die Auslese gibt beiden
Orientierungen |j, ±j⟩ denselben Betrag, trennt sie aber nur für j ∉ 2ℕ; für j = 2, 4, … ist B(+j) = B(−j). **H123c bestätigt:** Ein einzelnes
Fenster (Eigenwert von R_j) trennt nur die halbzahligen j. **H123d trägt nicht:** Die daraus folgende Zählregel (Gewicht 1 auf geraden j) gibt
γ_M′ = 0,23412, γ_L′ = 1,8379, β′ = 0,5434, m_W′ = 80,099 GeV (−20σ); Leptonfenster und m_W verfehlt, Ω_M = 0,295 im Fenster. Lesart: Das
Oktantvorzeichen und das Gewicht 2 der Zählung sind in dieser Form nicht derselbe Datensatz; eine Dreiecksauslese, die U2 liefert, braucht einen
Raumwinkel Ω mit jΩ ∉ πℤ für alle j. Nachträglich: Das gebogene Dreieck der Restbiegung (≈ ⅔) erfüllt das, ist aber aus γ_M gebaut. Auslöser 3 von
I1 getroffen (als Ausweg genannt, nicht verfolgt). Q1a, OP1, OP3 offen; kein Guard berührt. [Ergebnis](../llm/Ergebnis_H123_Zeitliche_Oktantauslese.md), [Runde](../notes/research/v4_10_0_r58/README.md)

### H124 / Runde r57: Die Kaskade mit Attraktor Ω_M = β² (23.11.2026)

Auftrag des Autors: „jetzt weg b“ (Attraktor-Weg nach r56; Idee I7 aufgenommen). W1/W2 bleiben eingefroren; gerechnet wird an der einzigen Dynamik des Bestands für das Verhältnis, der Kaskade r31 mit Brücke 3 aus r05.5. **r57.1 (Rückwärtssuche, Wolfram exakt):** dΩ_M/dN = (1 − Ω_M)(εβ² − 3Ω_M) hat die abstoßende Materie-Ära Ω_M = 1 und den Attraktor εβ²/3. Er ist genau für ε = 3 gleich β², also Γ = 3H, ein Kaskadenschritt je Volumen-e-Faltung; am Attraktor w_eff = −0,698, Kopplung δ = 0,906. ε = 3 folgt aus der Attraktorforderung, nicht aus der Struktur. **r57.2 (H124, Vorab-Notiz 7b2b665, nicht blind):** An DESI DR2 BAO mit freiem Ω_M heute ist das Modell nicht ausgeschlossen (χ² = 18,42, p = 0,072, Schwelle 24,72), liegt aber Δχ² = 7,87 hinter ΛCDM und verlangt Ω_M heute ≈ 0,50. **Folge:** β² liegt in der Zukunft; das „warum heute“ bleibt unerklärt, die Epoche bleibt Eingabe wie in r56, der Wert von Λ ebenso. CMB, Supernovae und Wachstum sind nicht geprüft. OP5 und H96 offen. [Ergebnis](../notes/research/predictions/Ergebnis_H124_Kaskaden_Attraktor_DESI_DR2.md).

### Runde r56: Λ als Eingabe, Negativ-Schluss des OP5-Rests (23.11.2026)

Autorentscheidung: „Negativ-Schluss (A)“ statt Attraktor-Weg. Erkundung, nicht blind (Ergebnis stand analytisch vorher fest), keine H-Nummer; Wolfram exakt (k242). Die Runde bündelt r03, r05, r06 und r69/r70 zu einer Aussage über eine benannte Klasse 𝒦: Frame-Abbildungen und Auslesungen, W1/W2 unter G1 und G2, der semiklassische Weg (r06), das OP5-Vergleichsmodell mit affinem Zweig und die Markov-Kaskade mit Brücken Γ = εH. **r56.2:** Die Konstante fällt aus jeder Bewegungsgleichung in 𝒦. Die Verschiebung V → V + c ändert die Feldgleichung nicht (Differenz 0, exakt) und fügt (ρ, p) = (ac, −ac) mit w = −1 hinzu; mit spurfreier Gleichung und Erhaltung gilt d/dt(H² − κρ/3) = 0, die Konstante ist Integrationskonstante. **r56.3:** 𝒦 hat keine eigene Skala; alle festgelegten Zahlen sind dimensionslos und von Ordnung eins, gebraucht würde Λℓ_P² = 2,85·10⁻¹²². **r56.4:** Die Auslesung Ω_M = β² gilt für jedes Λ > 0 zu genau einer Epoche, x*³ = κρ_M0(1 − β²)/(3β²Λ), und gibt nur Λ = 3(1 − β²)H*² = 2,094·H*². Sie tauscht Λ gegen die Epoche. **r56.5:** In 𝒦 ist der Absolutwert von Λ eine Eingabe, gleichwertig die Epoche „heute“; das „warum heute“ ist dieselbe Eingabe, keine zweite. Das ist ein No-go für den Bestand, nicht für jede Erweiterung: Eine Konstruktion mit eigener Länge oder einer dimensionslosen Zahl nahe 10⁻¹²² entginge ihm. OP5 bleibt offen, H96 offen; der Attraktor-Weg ist als Idee I7 mit Auslösern zurückgestellt. [Notiz](../notes/research/v4_10_0_r56/README.md).

### Hopf-Lücke als Nullpunkt der Fläche (Erkundung, 23.11.2026)

Frage des Autors: Was passiert, wenn man in der Zählung statt ½ die Heisenberg-Unschärfe einsetzt? Die Fläche einer Punktierung ist heute √(j(j+1)) = √(j² + j); der Zusatz j ist bereits die Querunschärfe ΔJ_x² + ΔJ_y². Setzt man in beiden Frames das halbklassische Spektrum j + ½ ein (Nullpunkt ħ/2 wie beim Oszillator), wird die Zählgleichung geschlossen lösbar: M mit e^{−πγ} = ½, also γ_M = ln 2/π, T mit γ_T = ln 2/(2π). Damit ist γ_L **exakt 2** und β_sym **exakt 1/√3**, der Hopf-Wert aus `rem:bsym-hopf-gap`. Ohne Nullpunkt (Spektrum j) gibt es log₂ 3 = 1,585. Lesart (ungeprüft): Die Hopf-Konstruktion ist der halbklassische Grenzfall, und die Hopf-Lücke 1/√3 → 0,549 ist die Quantenkorrektur der kleinsten Punktierung (Spin ½, 13 % der Fläche). Als Faktor fällt die Unschärfe heraus, nur als Nullpunkt wirkt sie. Nicht blind (Hopf-Wert bekannt), keine H-Nummer, Skript k245 (Wolfram exakt, Python-Kontrolle). Mit j + ½ werden die Daten verfehlt (β² = ⅓, m_W); OP1 bleibt offen, kein Guard berührt. [Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hopf_gap_2026_11_23/README.md)

### Deutscher Preprint 0.2.0 veröffentlicht (23.11.2026)

Auf Freigabe des Autors ist der deutsche Preprint in Fassung 0.2.0 auf Zenodo erschienen: DOI
[10.5281/zenodo.24481107](https://doi.org/10.5281/zenodo.24481107), 55 Seiten, Stand der Runden bis v4.10.0-r55. Er übernimmt die
Befunde aus r53–r55 (Zählregel als Dimensionsformel, Auslese-Extremum H122, Querschnittskarte) in verkürzter Form; maßgeblich bleibt der
Companion. Kein offenes Problem ist geschlossen, keine Guard aufgehoben.

### Runde r55: Wie die offenen Probleme zusammenhängen; deutscher Physik-Artikel nachgezogen (23.11.2026)

Auftrag des Autors: „Alles mit Runde r55“ (Übernahme der heutigen Befunde in den deutschen Physik-Artikel, Zenodo-Concept-DOI 10.5281/zenodo.24405552). Die Erkundung zum Zusammenhang der offenen Fragen (PR #263) wird als Runde in den Companion übernommen und mit r53 und r54 nachgezogen; keine Rechnung, keine H-Nummer. **r55.1:** eine Zahl β_sym, fünf einzeln gesetzte Übersetzungen; OP1 hängt allein an den Zählregeln. **r55.2:** Querschnitt Q1 (Auslese) zerfällt in Q1a Orientierung (Oktantvorzeichen, Zählung; offen) und Q1b Rahmen und Achse (r54: bei OP1 vom Feld gewählt, bei OP5 äußere Setzung). **r55.3:** Querschnitt Q2 (Dynamik) ohne Skala und Vermittler; I1 einziger Kandidat für OP1, OP3, OP5. **r55.4:** eigene Reste je Problem. **r55.5:** Zuordnung der offenen Punkte von Artikel und Physik-Paper. **r55.6:** größter Hebel nach r54 ist Q1a. **Deutscher Artikel (`paper/preprint-de/`):** Abschnitt 5.6 beginnt mit der Querschnittssicht (r55), ergänzt beim nativen Operator die Orientierung der Zählung (r53) und ersetzt beim Quellgesetz „verteilt Achse und Ruhesystem anders“ durch das Ergebnis von r54; Literatureinträge zur OpenAI-Familie 148 und zu r55; Datum 23.11. Die Zenodo-Fassung 0.1.0 (24 Seiten) bleibt unverändert. Physik-Paper (One number) um einen Satz zu den Querschnitten ergänzt. [Runde](../notes/research/v4_10_0_r55/README.md). **Überarbeitung des deutschen Artikels nach einer Durchsicht (Autor: „Alles abarbeiten“):** Rechnungen nachgerechnet, kein Fehler. Die OP5-Fallstudie im Haupttext ist auf den Stand r33–r54 gebracht (c_h = 1 aus W2, Kegelgrenze und No-go r47/r49, Vakuumschranke r50/r51, Auslese r46/r54; Beispielwert g_m² = 3/100 nur in einem Material denkbar; Gleichsetzung Ruhedichte = Yukawa-Masse als Modellannahme); 5.4 führt γ_M, γ_T, die Zählregeln, OP1 und die Beobachterlesart ein; Anhang B ordnet die Vermittlersuche r33–r54 in zwei Tabellen; Prüfangaben auf ihren tatsächlichen Umfang beschränkt; Runden nach v5.3.0 als eigener Literatureintrag, alle Links auf Commit 852dc9b5 gepinnt; Primärquellen Koide, PDG, Dixon, Furey ergänzt; Begriffe eingeführt (W2, QAM, Frames R, Tachyon-Abbildung gegen Zeitumkehr), Einschränkungen präzisiert (Generationsindex nur für lineare farbäquivariante Auslesen, n = 3 gesetzt). Entwurf 51 Seiten, ohne Überläufe.

### H122 / Runde r54: Bestimmt die Auslese ihren Rahmen selbst? (Q1b) (23.11.2026)

Auftrag des Autors: „Q1 Auslesegesetz“, dann Wahl „Q1b Rahmen und Achse“. Vorab ein Befund der Rückwärtssuche: Q1 zerfällt in Q1a (Orientierung: OP3 nach H118, Zählung von OP1 nach r53) und Q1b (Rahmen und Achse: OP1 Lesart B und OP5 Ausleseseite, beide blind für die Zeitorientierung, r48). Hypothese H122, Vorab-Notiz d861db0e, Wolfram exakt; H122a und die modeweisen Teile nicht blind. **H122a bestätigt:** Bei OP1 gilt Q_F(u) − Q_F(R) = 2(E₀² + B₀²) sin²θ sinh²η ≥ 0; der Rahmen E ∥ B ist das eindeutige Minimum der Auslese über alle Beobachter, entartet genau entlang der Achse. **H122b widerlegt:** Bei OP5 ist das Ruhesystem der Präparation ein Sattel der Gezeitenauslese unter Detektorboosts, modeweise, im Azimutmittel und im isotropen Mittel (entlang 2b²(5b² − 2)/(45(1 − b²)²), quer 2b²(4 − b²)/(45(1 − b²)²)). **H122c widerlegt:** Die Achse ist bei OP5 keine Entartungsrichtung. **Trägt nicht:** Bei OP1 wählt das Feld Rahmen und Achse aus, bei OP5 sind sie eine äußere Setzung des Detektors; das schärft r48.2. Nachträglich: Eine Präparation nur quer zur Achse (k_z = 0) hat die OP1-Struktur (a²b² sin²t/3, null genau entlang der Achse); das wäre eine neue Setzung. Physik-Paper (Abschnitt zur OP5-Fallstudie) und Preprint Anhang B nachgezogen. Q1, OP1, OP5 offen. [Ergebnis](../llm/Ergebnis_H122_Auslese_Extremum.md), [Runde](../notes/research/v4_10_0_r54/README.md).

### Runde r53: Zählregeln als Dimensionsformel und Frame-Austausch für C5 (OP1, C5) (23.11.2026)

Auftrag des Autors: „Runde r53 anlegen“. Die Runde übernimmt die Volltextprüfung der OpenAI-Familien 148 und 149 (Eintrag unten) in den Companion; Erkundung, nicht blind, keine H-Nummer. **r53.1:** In natürlichen Einheiten r_j = e^{−2π√(j(j+1))} ist jede Zählgleichung eine Moran-Gleichung mit Dimension γ < 1; mit Gibbs-Gewichten gilt H(p)/χ = γ exakt, und für endliche Abschneidungen ohne exakte Überlappung ist dim_H μ = γ nach 148 (in T-Einheiten, D > 1, nicht anwendbar). **r53.2:** Das Gewicht 2 von M braucht zwei verschiedene Abbildungen für |j, ±j⟩; zusammengelegt oder nur einer zugelassen folgt γ₁ = 0,161586, für T die Dimension 0. **r53.3:** Zwei Kontraktionen vertauschen genau bei gleichem Fixpunkt; eine Zählung ohne Reihenfolge der Punktierungen kollabiert den Attraktor. **r53.4 (Lesart):** Das Gewicht 2 verlangt eine Auslese, die die beiden Orientierungen unterscheidet, ohne eine auszuwählen (H118, Q1); U2 und die T-Regel sind nicht hergeleitet. **r53.5:** Ein Frame-Austausch als schwach reversibles Massenwirkungsnetz hält C5_M über einer positiven Schranke (149); C5_M → 0 nur einseitig wie die Kragenrekursion. **r53.6 (klassisch):** Keine endliche Null in Massenwirkungsnetzen; eine endliche Null braucht eine nicht-Lipschitz-Dynamik oder einen Vorzeichenwechsel. **r53.7:** Für Form (iii) von C5 bleiben diese beiden Klassen; der Vorzeichenwechsel ist für den Score gescheitert (r21.12). Physik-Paper (Grenzen, Abschnitt „One number“) und Preprint 5.6 nachgezogen. Kein Guard berührt; OP1 und C5 offen. [Runde](../notes/research/v4_10_0_r53/README.md).

### Volltextprüfung der OpenAI-Familien 148 und 149 an OP1 und C5 (Erkundung, 23.11.2026)

Auftrag des Autors: „148 und 149 prüfen“. Volltexte (Einleitung und Hauptsätze) und Lean-Umfang gelesen, gerechnet mit Wolfram; Erkundung, nicht blind, keine H-Nummer. **OP1 (148):** In natürlichen Einheiten r_j = e^{−2π√(j(j+1))} ist jede Zählgleichung eine Moran-Gleichung mit Dimension γ < 1, auf die der Satz dim_H μ = min{1, h_RW/χ} auch bei exakten Überlappungen anwendbar ist (in T-Einheiten, D = γ/γ_T > 1, greift er nicht). Kontrolle: γ_M = 0,237533, γ_T = 0,127384, γ_P = 0,274067; mit Gibbs-Gewichten gilt H(p)/χ = γ exakt. Fallen |j, +j⟩ und |j, −j⟩ zusammen oder wird nur einer zugelassen, folgt γ₁ = 0,1616 (für T Dimension 0): Das Gewicht 2 verlangt eine Auslese, die beide Orientierungen unterscheidet, ohne eine auszuwählen (Lesart, Bezug H118 und Q1). Gespiegelte Kopien mit eigenem Zentrum zählen voll; Reihenfolge-Unabhängigkeit aller Punktierungen kollabiert den Attraktor. **C5 (149):** Hat der Austausch zwischen den Frames als Massenwirkungsnetz einen Rückweg, bleibt C5_M über einer positiven Schranke (M ⇌ T: Grenzwert k₂/(k₁ + k₂); auch nichtlinear und mit drei Frames); C5_M → 0 verlangt einen einseitigen Übergang wie die Kragenrekursion. Klassisch erreicht kein Massenwirkungsnetz null in endlicher Zeit; für einen Zeugen der Form (iii) bleiben eine nicht-Lipschitz-Dynamik am Nullpunkt oder ein Nulldurchgang (für den Score gescheitert, r21.12). OP1 und C5 offen, kein Guard berührt. [Notiz](../notes/research/openai_148_149_fulltext_2026_11_23/README.md).

### Sichtung des OpenAI-Mathematikpakets (Literatur, 23.11.2026)

Auftrag des Autors: alle 721 Manuskripte (373 Familien, github.com/openai/math, Stand 30.10.) auf Brauchbarkeit für die offenen Probleme prüfen. Fünf Lesesichtungen der Abstracts gegen ein Suchprofil, Gegenkontrolle per Stichwortsuche; keine Volltexte, nichts davon begutachtet. **Direkt verwendbar (A):** nur Quasi-RH (Familie 003: keine Nullstellen von ζ und Dirichlet-L-Funktionen bei Re s > 7/8 bzw. 11/12, keine Siegel-Nullstellen), und nur für das RH-Paper des Autors: Mit Nullstellen ½ + iE gilt |Im E| < 3/8; das ist eine Schranke des kontravarianten Anteils und ein dritter Prüfstein für das Programm (eine bekannte nullstellenfreie Region reproduzieren). Quasi-RH benutzt Euler-Produkt und eine Familie sextischer Twists, nicht die Spiegelung s ↦ 1 − s̄; das bestätigt die Prüfung des RH-Papers vom 19.10. (B8). **Methoden (B):** 148 (Hausdorff-Dimension selbstähnlicher Maße auch bei exakten Überlappungen; Prüffrage für die Moran-Lesart von OP1: sind |j, ±j⟩ zwei Abbildungen oder eine?), 149 (Permanenz schwach reversibler Massenwirkungssysteme; No-go für eine Zeugenklasse von C5), 104 (Mean-Payoff-Spiele; exakte Entscheidung von C6/T2 bei endlicher Auslesungsklasse), 334 (formal in allen Ordnungen, trotzdem keine lokale Lösung; Warnung für Jet-Befunde am OP5-Keim), 376 (Unentscheidbarkeit in Navier–Stokes; No-go-Vorlage für C6/T2). Für OP2, OP4, Q1 und Q2 kein Treffer. Der bekannte Vorzeichenfehler (drei zurückgezogene Arbeiten zu Weil-Klassen und K3) betrifft keinen Treffer. Kein OP, Guard oder Vorhersage berührt. [Notiz](../notes/research/openai_math_screening_2026_11_23/README.md).

### Zusammenhang der offenen Fragen: Wurzel, zwei Querschnittslücken, eigene Reste (Erkundung, 23.11.2026)

Auftrag des Autors: „prüfe erstmal wie alle offenen fragen im paper zusammenhängen“, „Ja, festhalten“. Keine Rechnung, keine H-Nummer. Die Wurzelkarte vom 18.11. gilt unverändert: Jede Zahl von OP2 bis OP5 ist eine Funktion von β_sym aus OP1, die fünf Übersetzungen (Versatz, Restbiegung, |U_e2|² und ε, Ω_M, cot θ_W) sind einzeln gesetzt. Seit r31 (Holst) und r52 (J_B) hängt OP1 allein an den Zählregeln; eine Lösung von OP1 liefert die Zahl, keine Übersetzung. **Zwei Querschnittslücken** liegen quer zu den OP-Nummern. (Q1) **Auslese:** Rahmen u, Achse n und Zeitorientierung fehlen in OP1 (Lesart B, φ = sech 2η), OP3 (Vorzeichen des Oktantschritts, H118) und OP5 (gerichtete Kopplung, r40, r45, r46). Das ist in r45.4 bereits benannt und hier nur in die Wurzelkarte eingetragen; nach r48 sind die Ausleseformen verwandt, nicht gleich, ein einziges Auslesegesetz ist also nicht gezeigt. (Q2) **Dynamik:** W1/W2 eingefroren, keine Skala, kein Vermittler erfüllt A1–A5; I1 (String M–T) ist der einzige Kandidat, der OP1, OP3 und OP5 zugleich berührt. Lose: Die Stringrelaxationsfrage des Physik-Papers und die Summe der M- und T-Lesart geben beide w = −⅓, nicht w = −1. **Eigene Reste:** Existenz von D₋ (OP2), Generationen und Koide (OP3), ℤ₂, δ_CP, CKM und Eichzuordnung (OP4), Absolutwert von Λ (OP5), C5, C6/T2. Die offenen Punkte von Preprint 5.6 und Physik-Paper sind diesen Schichten zugeordnet. Folge für OP5: Ein Negativ-Schluss (Λ als Eingabe) betrifft nur den OP5-Rest; ein Attraktor-Weg für Ω_M → β² liegt in Q2 und braucht zusätzlich die Übersetzung. Alle OPs, C5 und C6/T2 offen. [Notiz](../notes/research/op_cross_map_2026_11_23/README.md).

### Runde r52: Die Frame-Abbildung J_B am Flächenoperator (H121, OP1) (23.11.2026)

Auftrag des Autors: „weiter mit OP1“, „J_B am Flächenoperator“. Vorab ein Überblick über den OP1-Stand: Die eine Zahl γ_L = γ_M/γ_T = cosh 2η_sym = 1,8647 hängt an der Zuordnung der Zählregeln (DL zu M, ABCK zu T), rund 25 Mechanismen sind ohne Treffer geprüft, und als letzter struktureller Kandidat für ein frame-abhängiges Flächenquant war die nicht-unitäre Frame-Abbildung J_B ungeprüft. Hypothese H121, Vorab-Notiz c35174df, Skript k241 (Python). **H121a bestätigt (nicht blind):** J_B ist ein Automorphismus der Lorentz-Algebra; er hält L_x und K_x fest und tauscht quer zur Achse Drehungen und Boosts (L_y ↦ iK_z, L_z ↦ −iK_y, K_y ↦ −iL_z, K_z ↦ iL_y). **H121b bestätigt (nicht blind):** Eine Konjugation, unitär oder nicht, lässt jedes Spektrum fest (Prüfung 8,9·10⁻¹⁶); Nicht-Unitarität allein ändert also kein Flächenspektrum. **H121c widerlegt:** Liest T die Fläche über die transformierte Simplizitätsbedingung ab, wird aus K = γL die Beziehung K′ = diag(γ, −1/γ, −1/γ)L′; bei γ_M ergibt das −4,21 quer und 0,2375 längs, weder γ_T = 0,1274 noch γ_L. **Lesart:** Unitärer Boost (Rovelli–Speziale), Holst-Dualität (r31) und J_B tragen alle kein frame-abhängiges Flächenquant; OP1 hängt allein an den Zählregeln selbst (U2 für M, j = ½ für T). Physik-Paper (Grenzen), Preprint 5.6, Offene Probleme und Vorhersagen-Seite nachgezogen. OP1 offen. Notizen: `llm/Vorab_Notiz_H121_JB_Flaechenoperator.md`, `llm/Ergebnis_H121_JB_Flaechenoperator.md`, `notes/research/v4_10_0_r52/`.

### Runde r51: Ein Medium unter der Frame-Abbildung J_B, Lesart (b) (23.11.2026, Erkundung)

Auftrag des Autors: „Lesart (b) prüfen“. Methode vorab (20c34729), nicht blind; Python/sympy (Wolfram nicht erreichbar). J_B ist der komplexe Boost mit Rapidität iπ/2 entlang der M–T-Achse, durch den T das Bild von M ist; getrennt davon das Tachyonbild einer Wirkung (iπ, H79), nur als Kontrolle. **Algebra:** J_B erhält die Metrik und hält genau die lichtartigen Richtungen entlang der Achse (Phasen ∓i) und die Querebene fest; Strukturen des Photon-Frames „überleben“ J_B also. **Folge:** Ein Medium aus diesen Richtungen ist quadratisch in ihnen und bekommt (∓i)² = −1. Das Gegenstrom-Medium, in M gesund (Kegelgrenze 0,803), ist in T überlichtschnell (Geschwindigkeitsquadrate 2,5 bis 4, Grenze 4,66). Unter J_B invariant sind nur Ausbreitungstensoren, die entlang der Achse lichtschnell bleiben (1,1995 in beiden Frames). Kontrolle iπ: Das Medium bleibt unverändert und in beiden Frames gesund. **Trägt nicht.** Die Idee ist wörtlich erfüllt, aber mit falschem Vorzeichen: Aus Verengung in M wird Weitung in T. Lesart: Weite Kegel passen zum Tachyon-Frame; die Dynamik in T regelt nach H79 aber das Tachyonbild der Wirkung, und J_B gehört zur Auslese. Die Vakuumschranke aus H120 gilt in M unabhängig davon. Damit sind beide Lesarten der Idee geprüft. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_jb_medium_2026_11_23/`, `notes/research/v4_10_0_r51/`.

### Runde r50: Ein Medium aus lichtartigen Strahlen (H120) und eine Vakuumschranke (23.11.2026)

Anlass, Autor: „was ist wenn das medium nur für den photon frame funktionieren würde und in den anderen frames müsste es sich verbiegen?“, „mit (a) anfangen“ (Lesart a: gewöhnliche Boosts). Präzisiert: Ein Boost ändert nur die Beschreibung; messbar wird die Verbiegung über die Invarianten u·l zwischen Beobachter und den lichtartigen Vektoren des Mediums. Hypothese H120, Vorab-Notiz d3810e58, Skript k240 (Python). Alle drei Felder laufen auf einer gemeinsamen effektiven Metrik G = η + κΣw_s l_s l_s. **H120a bestätigt (nicht blind):** Ein einzelner lichtartiger Strahl lässt seine Richtung lichtschnell; die Kegelgrenze bricht für jedes κ (1,1995). **H120b teilweise:** Zwei Gegenströme halten die Grenze in allen Richtungen (35 von 49 Parametersätzen, z. B. 0,803). Ein Beobachter, der sich entlang der Stromachse bewegt, sieht die Gewichte a e^{−2η}, b e^{2η}; zum Photon-Frame hin dominiert ein Strom, und das Medium wird zu einem Strahl (Grenze 1,05 ab η = 1, gegen 1,1995). Es ist also ein Medium nur nahe seinem Gleichgewichtssystem, nicht im Photon-Frame; T9 wird nicht gestützt. **H120c bestätigt:** Für jede universelle Verlangsamung ε verlangt die Grenze exakt ε ≥ √(7g_m²/6). Mit einer Laborgrenze ε ≤ 10⁻¹³ folgt g_m² ≲ 8,6·10⁻²⁷: Das Vergleichsmodell (g_m² = 3/100) ist im Vakuum um rund 25 Größenordnungen ausgeschlossen; ein beobachtbarer gerichteter Kontrast braucht ein Material (die Grenze 10⁻¹³ betrifft Fermionen und ist für den Higgssektor übernommen). Physik-Paper 6.9, Preprint B.1 und 5.6, Vorhersagen-Seite nachgezogen. OP5 offen. Notizen: `llm/Vorab_Notiz_H120_Nullmedium.md`, `llm/Ergebnis_H120_Nullmedium.md`, `notes/research/v4_10_0_r50/`.

### Runde r49: Das Feldruhesystem R als Bezugssystem der Verlangsamung; No-go für den lichtschnellen Higgsradius (23.11.2026, Erkundung)

Auftrag des Autors: „weiter“ nach r48. Methode vorab (a306f879), nicht blind (Symmetrieüberlegung vorab). Wolfram exakt, nachträglich sympy. **Symmetrie:** Ein Feld mit E ∥ B ist unter Boosts entlang seiner Achse invariant; R ist damit nur bis auf solche Boosts bestimmt. Invariant sind genau die Tensoren diag(s₁, s₂, s₂, −s₁), darunter der Energie-Impuls-Tensor des Feldes. Jede daraus gebaute Ausbreitung ist entlang der Achse lichtschnell; quer kann sie verlangsamen (G = η + λT: (1 − λρ)/(1 + λρ), ½ bei λρ = ⅓). **Kegelgrenze:** Mit dieser richtungsabhängigen Verlangsamung hält die Grenze quer zur Achse (0,675), bricht aber nahe der Achse (1,040), weil dort der massive Kanal koppelt und lichtschnell bleibt. **Trägt teilweise:** Entlang der Achse bräuchte es einen Ruhevektor eines Mediums, den das Feld nicht hat. **Nachträglich, No-go:** Mit c_h² = 1, wie W2 es erzwingt (r33), ist die obere Bedingung der Kegelgrenze identisch −⅔g_m²(1 + r_m − α) − j_0²/(1 − r_0) − j_m²/(1 − r_m) < 0. Die gerichtete Kopplung ist mit dem Higgsradius von W2 für keine Wahl der Vermittlergeschwindigkeiten kausal verträglich, auf keiner Seite der Weggabelung. Verlangsamt werden müssten drei Ausbreitungen, Higgsradius und beide Vermittler; alle drei brauchen ein Medium mit eigenem Ruhevektor. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP1, OP5 offen. Notizen: `notes/research/op5_rest_frame_R_2026_11_23/`, `notes/research/v4_10_0_r49/`.

### Runde r48: Auslese von OP1 (Lesart B) und des OP5-Vergleichsmodells verglichen (23.11.2026, Erkundung)

Auftrag des Autors: „mach das“ (Konsistenzprüfung nach r47). Kriterien vorab (498f0578), teilweise nicht blind, Wolfram exakt. **Rechnung:** Für ein Feld mit E ∥ B misst ein Beobachter quer zur Achse |E′|² + |B′|² = (E₀² + B₀²) cosh 2η, also φ = sech 2η; entlang der Achse bleibt φ = 1. Der OP5-Zähler aus r46.3 ist mit β = tanh η ein Polynom in cosh 2η und cosh 4η. Alles ist gerade in η. **Vergleich:** Gemeinsam ist der Kern, nämlich der elektrische Teil einer Feldstärke relativ zur Vierergeschwindigkeit des Beobachters (F bei OP1, Riemann-Tensor bei OP5); weil er quadratisch in u ist, fällt die Zeitorientierung in beiden heraus. Verschieden ist die Zuordnung: Bei OP1 gehören Ruhesystem R und Achse (E ∥ B) dem Feld und nur die Rapidität dem Beobachter, die Auslese ist ein dimensionsloses Verhältnis; beim Vergleichsmodell gehört die Achse dem Detektor, die Geschwindigkeit bezieht sich auf die Präparation, die Auslese ist absolut. **Verwandt, nicht gleich.** Damit beide gleich wären, müsste die Messachse die E ∥ B-Achse des Feldruhesystems sein und der Detektor sich auf R beziehen; R wäre dann Kandidat für das Bezugssystem auf der Feldseite, das r47 für die Verlangsamung verlangt (benannt, nicht geprüft). Kein Widerspruch zwischen beiden. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP1, OP5 offen. Notizen: `notes/research/op1_op5_readout_compare_2026_11_23/`, `notes/research/v4_10_0_r48/`.

### Runde r47: Kegelgrenze bei lichtschnellen Vermittlern, Korrektur zu r46, Ende von Weg 2 (23.11.2026, Erkundung)

Anlass: Auftrag des Autors „versuchen wir 2.“ (Bigravitation von M und T als bewusst neue Zutat). Bei der Vorwissen-Prüfung fiel die Bedingung aus der Notiz zur metrischen Kegelgrenze auf: Läuft ein Vermittler lichtschnell (r_i = 1), muss seine Hauptkopplung an den Higgsradius verschwinden, sonst ist ein Hauptminor von K − V negativ. Nicht blind, keine H-Nummer. Wolfram: Das größte Geschwindigkeitsquadrat ist im Vergleichsmodell 0,675, bei r_0 = r_m = 1 aber 1,064, mit c_h² = 1 (W2) 1,199 und mit je einem lichtschnellen Kanal 1,031 bzw. 1,041. **Korrektur zu r46:** Die Aussage, r_m = 1 sei zulässig, war falsch; sie stützte sich nur auf die Stabilitätsbedingungen aus r38. Die verlangsamte Ausbreitung wird für die Kausalität gebraucht und bleibt gesetzt; Zweig B trägt damit nur **teilweise**. Ein Lorentz-kovariantes Feld ist in jedem Rahmen lichtschnell; ein engerer Kegel braucht ein ausgezeichnetes Bezugssystem auf der Feldseite. Die Weggabelung löst sich also nicht einseitig auf: Die Auslese trägt Rahmen, Achse und Orientierung der Kopplung, die Feldseite die Verlangsamung. **Folgen:** Schon ein gewöhnliches, lichtschnelles Graviton verletzt mit dieser Kopplung die Grenze. Weg 2 scheitert bei proportionalen Hintergründen an derselben Bedingung; helfen könnte nur ein engerer zweiter Kegel, H78 gibt T aber einen weiteren. Physik-Paper 6.9, Preprint B.1 und 5.6 korrigiert. OP5 offen. Notizen: `notes/research/op5_cone_check_2026_11_23/`, `notes/research/v4_10_0_r47/`.

### Runde r46: Zweig B, Rahmen, Achse und Orientierung als Daten der Auslese (23.11.2026, Erkundung)

Auftrag des Autors: „Zweig B: Auslese“. Methode vorab (bb7274a1) mit dem strengen Raster aus r45 (Setzungen müssen sinken, Vorhersage über N_m hinaus); teilweise nicht blind. Wolfram exakt. **Ergebnis:** Die gerichtete Kopplung ist exakt die kovariante Auslese −hΠ^{μν}u^αu^βR_{μανβ} eines Detektors mit Ruhesystem u und Messachse n (Π = Projektor quer zu n); im Ruhesystem gibt sie genau die bifokale Quelle und den Zähler N_m. Sie zerfällt identisch in −R_uu − E_nn; N_m kommt aus der ganzen Quer-Auslese, nicht aus einem Teil. Die Zeitorientierung fällt heraus (u steht quadratisch, der Zähler ist gerade in ω). Der führende statische Kontrast ⅔g_m²a²/m² hängt nicht von r_m ab; mit r_m = 1, also einem gewöhnlichen Lorentz-kovarianten Feld, sind die Stabilitätsbedingungen aus r38 erfüllt. **Vorhersage:** Der Kontrast hängt von der Bewegung des Detektors relativ zur Präparation ab, entlang der Achse ⅔a(a − β²k_z²), quer ⅔a²(1 + β²cos²φ); im Zweig H hinge er an der Bewegung eines Mediums. Für Laborgeschwindigkeiten ist β² sehr klein. **Trägt nach dem strengen Raster:** Gesetzt bleiben nur ein massiver Spin-2-Vermittler (Masse m) und seine Kopplung g_m an den Higgsradius über die Auslese; Rahmen, Achse, r_m und Orientierung entfallen als Setzungen, die Fragen aus r39–r44 stellen sich nicht. Offene Feldfrage, jetzt ohne Rahmen: Gibt es im QSC-Modell einen massiven Spin-2-Freiheitsgrad mit linearer Kopplung an den Higgsradius? W1 und W2 haben ihn nicht. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_readout_branch_2026_11_23/`, `notes/research/v4_10_0_r46/`.

### Runde r45: Bilanz der Vermittlerkette und die Weggabelung dahinter (23.11.2026, Audit)

Auftrag des Autors: das Muster der wiederkehrenden „drei bis vier Ecken“ untersuchen und „eine bis zwei Ebenen höher“ neu bewerten. Audit ohne Kriterium, eine Kontrollrechnung (Wolfram, nicht blind). **Herkunft:** N_m entstand am 20.11. in den Notizen zur bifokalen Antwort als Fierz–Pauli-Kontraktion einer von Hand gebauten gerichteten Quelle aus der Kopplung −hP^{ij}R⁽¹⁾_{0i0j} („ausdrücklich gesetzt“); r_m = ½ und g_m² = 3/100 sind Vergleichseingaben. **Kontrolle:** Die Quelle ist erhalten, und der gewöhnliche kovariante Fierz–Pauli-Zähler S·S − (trS)²/3 ist genau N_m; die Zeit-Quer-Komponenten koppeln und tragen −2ax bei, ohne sie wäre der Zähler ⅔(a+x)². **Folgerung:** Die Richtung steckt im ursprünglichen Bau in der Kopplung (Rahmen u, Achse n), nicht im Vermittler. Erst die Zerlegung von r38/r39 erzeugte die Frage, warum H_0i nicht koppeln; die Kette r39–r44 beantwortet eine Frage dieser Zerlegung (Korrektur der Lesarten, append-only). **Bilanz:** Über r33–r44 bleibt die Zahl der freien Wahlen bei eins und wandert; gesetzt bleiben gerichtete Kopplung, verlangsamte Ausbreitung r_m und Werte, alles Daten eines ausgezeichneten Bezugssystems. **Weggabelung:** Die vier Ecken (Hintergrund r36, String r37/I1, Zeitorientierung H118/r40, Keim-Gegenstrom r41) liefern alle u, n und eine Orientierung. Zweig (H), Feldseite, wurde in r35–r44 stillschweigend gewählt; Zweig (B), Ausleseseite, entspricht dem ursprünglichen Bau, der widerspruchsfreien Lesart B von OP1 und H118 („Zeitorientierung der Auslese“). Entscheidung des Autors. Neue Verfahrensregel in AGENTS.md (Bilanz nach zwei „trägt teilweise“). Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_mediator_audit_2026_11_23/`, `notes/research/v4_10_0_r45/`.

### Runde r44: Fortsetzbarkeit der Bild-Jets zum zweiten Jet (23.11.2026, Erkundung)

Auftrag des Autors: „weiter“ nach r43. Methode vorab (2f835585), blind im Ergebnis, mit Prüfung der Suchrichtung nach drei Varianten mit derselben offenen Voraussetzung. Ein erster Jet ist nur zulässig, wenn er sich zu einem zweiten Jet fortsetzen lässt; das System dafür hat 128 Gleichungen, 240 Unbekannte und Rang 113, also 15 Verträglichkeitsbedingungen. Python/mpmath, 40 Stellen. Geprüft: der gespeicherte Jet, das Zeitumkehr- und das Spiegel-Jet aus r43 und zwei zufällige Glieder der Familie. Alle fünf lassen sich fortsetzen (volle Reste 2·10⁻²³ bis 4·10⁻²¹ bei rechten Seiten der Größe 27–38; Rang überall 113). **Keine Einschränkung:** Auch der zweite Jet trennt Zeitumkehr und Spiegelung nicht. Werte, erster und zweiter Jet sind damit ausgeschöpft; höhere Jets hängen an der offenen Omega-Bedingung des Keimprogramms. Die zurückgestellte Idee I1 (String M–T) ist der andere Weg und dem Autor vorgelegt. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_counterflow_second_jet_2026_11_23/`, `notes/research/v4_10_0_r44/`.

### Runde r43: Bilder des Gegenstroms in der Familie der ersten Jets (22./23.11.2026, Erkundung)

Auftrag des Autors: „weiter“ nach r42. Methode vorab (1a23dd7a), teilweise nicht blind (Abzählung 31 + 40 < 96). Python/mpmath auf dem vorhandenen Bau der vervollständigten Bedingungen R = (F, G, dg). Der vervollständigte Jet weicht vom Jet aus r42 nur um 1,7·10⁻¹⁴ ab; r42 gilt auch dort. Die Jacobi-Matrix von R hat Rang 31 von 32 bei 96 Ableitungen: Die ersten Jets bilden eine 65-dimensionale Familie. Gedämpftes Newton-Verfahren für R = 0 zusammen mit je einer Bildbedingung: Das Zeitumkehrbild ist verträglich (|R| = 1,7·10⁻⁴⁰ nach 9 Schritten), das Spiegelbild ebenso (3·10⁻⁴⁰ nach 8 Schritten); die innere Umkehr (|R| = 0,15 nach 12 Schritten) und beide Bilder zugleich wurden nicht erreicht. **Unterbestimmt:** Der erste Jet entscheidet nicht zwischen Zeitumkehr und Spiegelung. Korrektur der Lesart aus r42: „keines passt“ beschreibt die gespeicherte Lösung, nicht den Keim. Lauf 1 (zu wenige Schritte) und Lauf 2 (Skriptfehler) sind mit abgelegt. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_counterflow_jet_family_2026_11_22/`, `notes/research/v4_10_0_r43/`.

### Runde r42: Zeitumkehr oder Spiegelung am ersten Jet des Keims (22.11.2026, Erkundung)

Auftrag des Autors: „weiter“ nach r41. Methode vorab (8006e893), teilweise nicht blind (Handskizze erwartete eine innere Umkehr der Ströme). Python/mpmath auf dem ersten Jet des 70-stelligen Keims. Geprüft: Ist Block 2 auch in den ersten Ableitungen das Bild von Block 0 unter Zeitumkehr T, Spiegelung x ↦ −x (R) oder innerer Umkehr ohne Koordinatenwechsel (I)? Relative Abweichungen der Ableitungen: T 1,28, R 1,87, I 0,72 (gegen Block 1: 1,07, 0,93, 1,07); Raster 10⁻². **Unentschieden, keines passt.** Auch die Blöcke 0 und 1 derselben Laufrichtung unterscheiden sich in den Ableitungen um das 4,9-Fache der Skala; die Handskizze (I) trifft nicht zu. Die Bildbeziehung aus r41 gilt also nur für die Werte am Keimpunkt, nicht als lokale Feldbeziehung. Nachträglich: Die Geschwindigkeitsableitungen folgen nicht der Hubble-Form v = ±x/t (∂_x v = 0,72, 3,21, −0,25 statt ±1); „Hubble-artig“ in k168 war eine Lesart aus den Werten. Grenze: Der Jet erfüllt F = 0 und g = 0, die vervollständigten G-, dg-Bedingungen sind nicht gelöst. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_counterflow_jet_2026_11_22/`, `notes/research/v4_10_0_r42/`.

### Runde r41: Gleiche Gewichte beider Zeitorientierungen aus dem Gegenstrom des Keims (22.11.2026, Erkundung)

Auftrag des Autors: „weiter“ nach r40. Methode vorab (10e483e1) als Rückwärtssuche, nicht blind (Dichten aus k168 auf zwei Stellen bekannt). Ziel: p = ½ aus r40.4. Ausgeschlossen vorab: der Paar-Konnektor aus r34 (Tachyon-Abbildung hebt nicht auf) und ein String M–T mit ganz umgekehrter Orientierung (p = 0). Gerechnet: der Gegenstrom des OP5-Keims, Python/mpmath auf dem 70-stelligen Keim und Wolfram exakt. Block 2 (läuft mit −x/t, Spin −e_y) ist bis auf 7,9·10⁻⁴ das lokale Zeitumkehrbild von Block 0 (+x/t, Spin +e_y). Die Dichten beider Laufrichtungen sind 5,969 + 0,426 gegen 6,384, also p = 0,5004 (φ²) bzw. 0,5003 (J⁰) und |w| < 10⁻³; der Zähler weicht relativ höchstens um |w| von N_m ab. Mittel mit Zeitumkehr gibt genau 3N_m, Mittel mit Spiegelung x ↦ −x nur für k entlang des Gegenstroms. **Trägt teilweise:** Die Fierz-Größen unterscheiden Zeitumkehr und Spiegelung nicht; die Zeitumkehr ist gewählt, weil nur sie N_m gibt. Die Auslese der Austauschenden in den Blockströmen ist eine Lesart, und es ist nur ein Keimpunkt. Nachträglich: Die Nettogeschwindigkeit der drei Blöcke ist 9·10⁻⁵; der Keim ruht im System seines Gesamtstroms, so dass der Rahmen, den der Vermittler braucht, auch die Gleichgewichtung liefern könnte (Lesart). Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_counterflow_orientation_2026_11_22/`, `notes/research/v4_10_0_r41/`.

### Runde r40: Warum die Zeit-Quer-Komponenten nicht koppeln (22.11.2026, Erkundung)

Auftrag des Autors: „H_0i-Entkopplung begründen“. Methode vorab (0e57242a), teilweise nicht blind, Wolfram exakt. Vier Kandidaten für die Entkopplung w = 0 aus r39. (K1) Ein massives Fierz–Pauli-Feld auf dem Unterraum (t, x, y) sieht die erhaltene Quelle J_ab nicht: Der Austausch ist bei c = 1 identisch null, sonst am Pol null, nie ∝ N_m. (K2) H_0i als Hilfsfelder über E_ij = ∂_tH_ij − ∂_iH_0j − ∂_jH_0i mit Steifigkeit μ: Die Abweichung vom Ziel ist −2a_⊥x d_m/(μ(x − x_μ)) mit einem zweiten Pol bei x_μ = (m² + r_m q)(1 − 2a_⊥/μ); nur μ → ∞, also erzwungenes H_0i = 0, gibt N_m. (K3) Unter Zeitumkehr ω ↦ −ω sind J_00 und J_ij gerade, J_0i ungerade; eine zeitumkehrinvariante Kopplung verbietet H_0iJ_0i genau, wenn H_0i gerade ist, H also nicht wie ein Raumzeittensor transformiert. (K4) Gewichtet der Austausch gleiche relative Zeitorientierung seiner Enden mit p und umgekehrte mit 1 − p, ist der Zähler exakt N(c, w = 2p − 1); N_m bei c = 1 genau für p = ½. Die Tachyon-Abbildung statt der Zeitumkehr gibt keine Aufhebung. **Trägt teilweise:** Die Lesart aus r39 (Fierz–Pauli-artige Hilfsfelder ohne Pol) ist widerlegt. Die Entkopplung heißt: Der Austausch ist gerade unter der relativen Zeitumkehr seiner Enden, derselben, die nach H118 die Orientierung des Oktanten umkehrt und die kein Kandidat festlegt. Gleiche Gewichte sind benannt, nicht hergeleitet. Zurückgestellte Idee I1 berührt: Zwei Enden mit unabhängiger Zeitorientierung passen zu einem String zwischen M und T. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_mediator_h0i_decoupling_2026_11_22/`, `notes/research/v4_10_0_r40/`.

### Runde r39: Der Skalar als Komponente eines einzigen Tensorfelds (22.11.2026, Erkundung)

Auftrag des Autors: „skalar als zeit-zeit-komponente herleiten“. Methode vorab (538b11d6), nicht blind, Wolfram exakt. Ein symmetrisches Tensorfeld H_ab auf dem Unterraum (t, x, y) senkrecht zur Achse, mit einer Masse und einer Geschwindigkeit, koppelt an J_ab = ∂_a∂_bη − cη_ab□_∥η; die Zeit-Quer-Komponenten H_0i koppeln mit Gewicht w. Der Austausch ist genau dann λN_m, wenn w = (3c+1)(c−1)/2. Erhalten ist J_ab genau für c = 1, die Fassung der Verbesserung S^{μν} = p^μp^ν − η^{μν}d aus r32.0 auf diesem Unterraum; dann verlangt der Abgleich w = 0 und gibt g′² = g_m²/3. Damit folgen Gewicht und Entartung des Skalars aus r38 aus einem Feld mit einer Masse. Stabilität wie r38 (geisterfrei für g_m² < 3, statisch g_m² ≤ 3r_m). **Trägt teilweise:** Die Entkopplung von H_0i ist gewählt (in einer Fierz–Pauli-artigen Dynamik wären sie Hilfsfelder; Lesart). Die Zeit-Zeit-Komponente koppelt an Δ_⊥η statt an ∂_t²η, und die Zerlegung weicht von r38 und vom Stringvertex aus r37 ab (gleiche Summe, keine Drehung im Feldraum). Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_mediator_single_tensor_2026_11_22/`, `notes/research/v4_10_0_r39/`.

### Runde r38: Feldgleichungen für den Vermittler, erster Ansatz (22.11.2026, Erkundung)

Auftrag des Autors: „wäre eine feldgleichung bzw. ein erster ansatz davon nicht erstmal sinnvoll?“, „ja, anlegen und rechnen“. Methode vorab (6bad83cb), nicht blind, Wolfram exakt, Stabilität zusätzlich auf einem Raster. Ansatz: ein Tensorfeld X_ij quer zur Achse und ein Skalar S, gekoppelt an den Higgs-Radialmodus über g X_ij(∂_i∂_j − κδ_ij∂_t²)η und g_s S∂_t²η. Feldgleichungen: (∂_t² − r_mΔ + m²)X_ij = g(∂_i∂_j − κδ_ij∂_t²)η, (∂_t² − r_sΔ + m_s²)S = g_s∂_t²η, 2(∂_t² − Δ + m_H²)η = 𝒥_h + g(∂_i∂_jX_ij − κ∂_t²X_ii) + g_s∂_t²S. Der Austausch reproduziert den Vermittlerterm −g_m²N_m/d_m des Vergleichsmodells exakt, eindeutig für g² = ⅔g_m², κ = ½, g_s² = ⅓g_m², wenn Tensor und Skalar gleiche Masse und Geschwindigkeit haben. κ = ½ ist genau der Wert des gespannten Strings aus r37. Geisterfrei für g_m² < 3; die statische Energie ist genau dann positiv, wenn g_m² ≤ 3r_m (Raster bei r_m = ½: 7/5 stabil, 8/5 instabil). Damit hat r_m eine Rolle: Ein Medium mit r_m → 0 trüge diesen Vermittler nicht stabil. **Trägt teilweise:** Der Skalar (Gewicht ½ relativ zum Tensor) und seine Entartung mit dem Tensor sind gesetzt. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_mediator_field_equation_2026_11_22/`, `notes/research/v4_10_0_r38/`.

### Runde r37: Gespannter String als Vermittler (22.11.2026, Erkundung, I1)

Auftrag des Autors: „weg c“. Methode vorab (7ecb9fce), nicht blind, Wolfram exakt im Fock-Raum. Annahmen: ein Nambu–Goto-String ist zwischen M- und T-System gespannt (feste Enden, Länge L entlang der Achse), seine Spannung hängt vom Higgsradius ab, T₀(1 + τη/v), und η ist längs der Achse langwellig. Der String liefert damit Rahmen (Ruhesystem der Enden), Achse (Spannrichtung) und Polarisationsstruktur (Querschwingungen) selbst. Die Zwei-Quanten-Zustände der Grundmode geben einen Pol bei 2ω₁ mit Residuum ∝ 2a_⊥² − 2a_⊥x + x²: Die gerichteten Anteile stimmen im Verhältnis exakt mit N_m = ⅔(x² − a_⊥x + a_⊥²) überein, der ungerichtete Anteil x² ist halb so groß. Dazu kommt ein Pol bei ω₁ mit Zähler a_⊥; das Massenverhältnis 1 : 2 ist eine Vorhersage dieses Bildes. **Trägt teilweise.** Die Spannungsabhängigkeit vom Higgsradius ist gesetzt. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_string_mediator_2026_11_22/`, `notes/research/v4_10_0_r37/`.

### Runde r36: Vakuumhintergrund als Träger des Vermittlers (22.11.2026, Erkundung)

Auftrag des Autors: „weg b“. Methode vorab (9f91c274), nicht blind, Wolfram exakt. Ein neues Feld X koppelt linear an |Φ|², also an den Higgs-Radialmodus. Im Lorentz-invarianten Vakuum gibt der Skalar X|Φ|² nur einen ungerichteten Pol; Vektor (Proca) und Tensor (Fierz–Pauli) mit Ableitungskopplung geben gar keinen Pol, nur Kontaktterme. Ein gerichteter Pol braucht also in jedem Fall einen Hintergrund. Mit Rahmen u und Achse n erreicht ein Spin-2-Feld quer zur Achse den Zähler N_m = ⅔(x² − a_⊥x + a_⊥²) des Vergleichsmodells exakt, mit positiver Polarisationssumme (zweiparametrige Familie; die negative Mischung kommt aus einer Kopplung von Zeit-Zeit-Komponente und Querspur). Das ist die Potenz a_⊥², die dem Materialweg fehlte. Gesetzt bleiben Rahmen, Achse und Polarisationsstruktur; als Hintergrund nennt der Bestand Strömung und Spinvektor des OP5-Keims sowie das raumartige Tachyonbild eines ruhenden Materiezustands, beides Lesarten: **trägt teilweise.** Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_background_mediator_2026_11_22/`, `notes/research/v4_10_0_r36/`.

### Runde r35: Optische Mode der Präparation als Vermittler (22.11.2026, Erkundung)

Auftrag des Autors: „Weg A: Material“. Methode vorab (a86479e0), nicht blind, Wolfram exakt. Eine Rückwärtssuche zeigt zuerst, warum kein Vakuumfeld tragen kann: r_m ≠ 1 und die Paarung von Materie und Tachyonbild bei gemeinsamer Rapidität zeichnen ein Bezugssystem aus (ein Boost um ξ ändert q² des Paar-Konnektors um 4m² cosh(2η+ξ) sinh ξ). Im Materialweg ist der Vergleichsskalar der Higgs-Radialmodus, gekoppelt an die Massendichte zweier Komponenten. Eine isotrope Probe gibt nur q-abhängige Terme. Eine einachsige Probe (Paarfeder längs starr) gibt einen gerichteten Term mit der optischen Lücke als Masse und dem Gewicht a_⊥·μ(Y₁/ρ₁ − Y₂/ρ₂)²; er koppelt nur, wenn die Komponenten verschieden große Higgs-Anteile ihrer Ruhemasse haben. Das führende Glied des Kontrasts braucht r_m nicht. Der Zähler ist aber a_⊥ statt ⅔a_⊥² wie im Vergleichsmodell: **trägt teilweise.** Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_material_mediator_2026_11_22/`, `notes/research/v4_10_0_r35/`.

### Runde r34: Vermittler-Suche für den OP5-Fall (22.11.2026, Erkundung)

Auftrag des Autors: „Vermittler-Suche starten“. Methode vorab (a3443d99), nicht blind, Wolfram exakt. Acht Kandidaten des Bestands wurden gegen fünf Anforderungen geprüft (massiv, unterluminal, linear an den Higgsradius gekoppelt, gerichtet, mit Feldgleichung). Kein Vakuumfeld erfüllt alle fünf. Der gegenläufige Paar-Konnektor aus einem Materiezustand und seinem Tachyonbild ist massiv (q² = 2m² sinh 2η), unterluminal (|v| = e^{−2η} = 0,29) und gerichtet, hat aber weder Wirkung noch eine belegte Kopplung an den Higgsradius; der gegenläufige Übergangs-Konnektor ist tachyonisch, die mitlaufenden sind lichtartig. Die optische Mode des zweikomponentigen Materials hat die Lücke ω₀² = k(ρ₁+ρ₂)/(ρ₁ρ₂) und koppelt genau bei Y₁/ρ₁ ≠ Y₂/ρ₂ an die Higgsquelle; sie erfüllt alle Anforderungen, macht den gerichteten Kontrast aber zu einer Eigenschaft der Präparation. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_mediator_search_2026_11_22/`, `notes/research/v4_10_0_r34/`.

### Runde r33: Annahme (40) gegen W2 geprüft (22.11.2026, Erkundung)

Auftrag des Autors: „lass uns annahme 40 untersuchen“. Methode vorab (a9b61787), nicht blind, Wolfram exakt. Im Higgs-Sektor von W2 gilt für den Radialmodus 2(∂_t² − Δ)η + 4μ²η = 𝒥_h; die Gleichsetzung δJ_OP5 = δ𝒥_h ist also exakt, wenn das OP5-Vergleichsfeld η ist. Das erzwingt c_h = 1 (gesetzt waren 1/2) und im minimalen W2 g₀ = 0 (keine lineare Metrik-Mischung) sowie g_m = 0 (Kopplung an massive Vektoren quadratisch). Der gerichtete Kontrast hängt damit an einer anderen Annahme: einem unterluminalen, linear an den Higgsradius gekoppelten massiven Vermittler, den W2 nicht enthält. Der kompakte gewöhnliche Teil bleibt unberührt. Physik-Paper 6.9, Preprint B.1 und 5.6 nachgezogen. OP5 offen. Notizen: `notes/research/op5_assumption40_w2_2026_11_22/`, `notes/research/v4_10_0_r33/`.

### Deutscher Preprint: H113 im Eichteil und Abschnitt „Was offen bleibt“ (22.11.2026)

Anlass: Die Triage-Rezension von AI Physics Review zum Preprint v0.1.0 nennt drei Entwicklungspunkte (native Operatoren, Herleitung der Eichzuordnung, unabhängiges geometrisches Quellgesetz). Der Preprint hat jetzt (a) in 2.4 den Befund H113: Eine farbäquivariante lineare Auslese verschwindet, ein Generationsindex kann nicht in der Farbe sitzen, nur in einer farbneutralen Multiplizität; (b) einen Abschnitt 5.6 „Was nach dieser Fassung offen bleibt“, der die drei Punkte mit ihrem Stand bündelt. Quelle von H113 ist Companion-Runde r30.8; keine neue Runde nötig. Preprint 45 Seiten. Kein Punkt ist geschlossen.

### Runde r32: Durchgerechneter OP5-Fall, Companion als Quelle (22.11.2026)

Auf Wunsch des Autors ist der Companion die maßgebliche Fassung: Die Runde v4.10.0-r32 führt den OP5-Fall mit Beweisen (r32.0 gesetzte Eingaben, r32.1 Higgsquelle, r32.2 elastische Präparation, r32.3 kompakter Außenbeitrag, r32.4 gerichteter Kontrast, r32.5 Bündelfaktor und planare Kontrolle, r32.6 zweite Ordnung, r32.7 Status). Physik-Paper 6.9 und Preprint-Anhang B verweisen jetzt auf diese Runde. Neue Daueranweisung „Hauptpaper bleibt Quelle“: Nachweise aus der Artikelarbeit kommen im selben Arbeitsgang als Runde in den Companion. OP5 offen.

### Physik-Paper: OP5-Fallstudie aus dem Preprint übernommen (22.11.2026)

Die im deutschen Preprint hergeleitete OP5-Fallstudie (Anhang B) steht jetzt knapp auf Englisch im Entwicklungsteil Geometrie des Physik-Papers („A worked case: one matter modulation and two geometric responses“), dazu ein Satz im Haupttext. Inhalt: Higgsquelle δ𝒥_h aus der Kompression, elastische Zwei-Komponenten-Präparation mit kompaktem gewöhnlichem Außenbeitrag (retardierte Lösung γ̄ = −16πG T_*), gerichteter Kontrast 16𝒜P/(m²R⁴) auf derselben Achse, Bündelfaktor 1 − 36κ⟨ξ⟩, planare Kontrolle, Bilanz zweiter Ordnung als offene Aufgabe. Die Gleichsetzung der Quellen ist ausdrücklich als Annahme ohne Wirkung benannt. Wirkt erst mit der nächsten Version. OP5 offen.

### Deutscher Preprint: Anhang B mit Herleitungen zu Abschnitt 4.4 (22.11.2026)

Auf Anregung eines anderen Sprachmodells, vom Autor beauftragt: Die Gleichungen (39)–(51) der OP5-Fallstudie im Preprint sind in einem neuen Anhang B Schritt für Schritt hergeleitet (Quelle der elastischen Verschiebung, Profilwahl, kompakter Außenbeitrag, Achsenprofil mit Faktor 230400, Gezeitenkontrast 16𝒜P/(m²R⁴), Bündelfaktor 1 − 36κ⟨ξ⟩, planare Kontrolle, Energiebilanz, Piola-Tensor zweiter Ordnung) und exakt mit Wolfram geprüft (`paper/preprint-de/audit/anhang-b/`). Offengelegt sind die beiden Annahmen: die gewählten Koeffizienten des Antriebsoperators (39) und die Gleichsetzung (40) der Higgsquelle mit dem OP5-Antrieb. Ohne (40) bleiben Mechanik, Erhaltung und kompakter gewöhnlicher Außenbeitrag gültig; der gerichtete Kontrast skaliert mit der Normierung und braucht eine gemeinsame Wirkung. OP5 bleibt offen. Preprint jetzt 43 Seiten.

### Runde r31: Orientierung des Oktanten; Holst-Term und Frame-Abbildungen (22.11.2026)

Die Arbeiten nach v5.3.0 stehen jetzt als Runde v4.10.0-r31 im Companion (r31.1–r31.6): H118 (Oktantphase τ·ε·π/4, Vorzeichen = Zeitorientierung der Auslese, im Bestand nicht festgelegt), OP3 ruht (Autor; keine zeitliche Reihenfolge aus Feldabbildungen), W1 + Holst (nur Dualität der Krümmung ändert γ; A² + B² erhalten, γ_L bei gleichem G ausgeschlossen), Horizontnormale und Helizitätsachse nur über (S1) gleich, Datenstand 22.11. (kein offener Test entschieden). Keine neue Rechnung. Notiz: `notes/research/v4_10_0_r31/`.

### Dynamik: W1 mit Holst-Term und die Frame-Abbildungen (22.11.2026, Erkundung)

Auftrag des Autors: „Ja, Holst-Erkundung“ (Dynamik-Linie W1/W2 dafür geöffnet). Verfahren vorab festgelegt (1e9a5e2a), nicht blind, Wolfram exakt. In W1 + Holst, L = A⟨⋆Σ,R⟩ + B⟨Σ,R⟩ mit B/A = 1/γ, lassen Boosts, Drehungen und der komplexe Boost η + iπ/2 die Wirkung unverändert. Nur eine Dualitätsdrehung der Krümmung ändert γ: arctan γ′ = arctan γ + θ (auf R allein) bzw. + 2θ (auf Σ und R), das Flächenquant κγ um cos(arctan γ)/cos(arctan γ + θ). J_B als Drehung um π/2 gibt γ ↦ −1/γ oder lässt γ fest. Keiner der Winkel π/4, π/2, iπ/2, η, 2η bildet γ_M auf γ_T ab; nötig wäre θ* = −0,1065, im Bestand nicht ausgezeichnet. OP1 offen; W1/W2 sonst weiter eingefroren. Notiz: `notes/research/w1_holst_frame_maps_2026_11_22/`.

**Nachtrag (nachträglich, analytisch):** Jede Dualitätsdrehung, auch komplex, verzerrt oder mehrfach, erhält A² + B² (Einstein- und Holst-Koeffizient). Für reelle Ergebnisse ist das Verhältnis der Flächenquanten dann ±√((1 + γ_T²)/(1 + γ_M²)) = ±0,981, unabhängig vom Weg; der in r10.3 verlangte Faktor 0,536 bei gleichem G ist für jede Folge von Dualitätsdrehungen ausgeschlossen. Die Nähe 1,855 ≈ γ_L bei π/4 gehört zu γ′ = 1,62, nicht zu γ_T.

### OP3: Orientierung des Oktanten ist eine Zeitorientierung (H118, 22.11.2026)

Vorab festgelegt (Commit 371f14d7), teilweise nicht blind, Wolfram exakt. **H118a bestätigt:** Die Phase der acht Oktant-Tripel aus Polen von R, T, J_B ist τ·ε·π/4 (τ Umlaufrichtung, ε Produkt der Polvorzeichen); R, T, J_B erhalten ε, die Umkehrwalze Θ kehrt es um. **H118b widerlegt:** Von neun vorab gelisteten Kandidaten legt keiner die Bahn nativ fest (gerade: Frame-Abbildungen, Kompensator, Beträge/Ränge/Zertifikate; Schalter: Θ; zirkulär: Zeitrichtung des Dreierzyklus r16.9 über die Leptongewichte; ohne Festlegung oder Abbildung: Polwahl, Hilbert-Shift, Phasenregister, Residuum Im ζ_sh). Zusatz: Die Zeitumkehr der Feldamplituden wirkt auf χ als komplexe Konjugation und kehrt die Orientierung um, die Parität wirkt wie σ_x und erhält sie. Das Vorzeichen des Oktantschritts ist also eine Zeitorientierung der Auslese. OP3 offen. Dateien: `llm/Vorab_Notiz_H118_*`, `llm/Ergebnis_H118_*`, `llm/h118_octant_orientation.*`.

### Deutscher Preprint im Repository nachgezogen (22.11.2026)

Der deutsche Preprint „Quantum Sphaera: Auf dem Weg zu einem gemeinsamen Rahmen für Materie, Eichstruktur und Raumzeitgeometrie“ (v0.1.0, [10.5281/zenodo.24405552](https://doi.org/10.5281/zenodo.24405552)) liegt jetzt als Quelle unter `paper/preprint-de/`. Neu gegenüber 0.1.0: Abschnitt 3.3.3 zum Vorzeichen des Oktantschritts (Beträge und Endpunkte legen nur π/4 fest; der Kompensator vernichtet die geschlossenen ungeraden Zustände; Auswahl des Rückwegs offen, H115–H117) und Abschnitt 5.4 zur einen Zahl β = 0,5494 mit fünf getrennten Gleichsetzungen, der Zufallsabschätzung und Rovelli–Speziale. Neue Daueranweisung: Vor jeder Übergabe werden Physik-Paper, Wiki und Preprint auf den Forschungsstand gebracht. Eine neue Zenodo-Version des Preprints nur mit Freigabe.

### Runde r30: Eine Zahl und ihre Übersetzungen; Orientierung des Oktantschritts (22.11.2026)

Vorbereitung für v5.3.0 (Auftrag des Autors: „Zenodo-Veröffentlichung vorbereiten“, Zielversion v5.3.0, Physik-Paper ergänzen). Die Arbeiten vom 17. bis 22.11. stehen jetzt als Runde v4.10.0-r30 im Companion. Keine neue Rechnung, keine neue Nummer.
- **Teil I, OP1 (Erkundungen):** Ein unitär wirkender Boost ändert das Flächenspektrum nicht (Rovelli–Speziale); ein frame-abhängiges Flächenquant braucht eine nicht-unitäre Frame-Abbildung oder eine Mittelwert-Lesart (r30.1). Ein Boost mit η_M entlang der Normalen bevorzugt die Extremzustände, wählt sie aber nicht aus (r30.2). Die T-Regel (nur j = ½) hat keinen datenfreien Grund; die Dimensionsleiter ist für T im Kreis, J_B² = −1 und 47 Einheiten liefern keinen (r30.3, r30.4). Die drei Treffer von γ_L sind mit Zufall verträglich, sobald man die Wahl des Paars aus 36 mitzählt (r30.5). Die Zahlen von OP2–OP5 gehen auf eine Zahl zurück, die fünf Übersetzungen sind einzeln gesetzt (r30.6); kein Vermittler-Kandidat erfüllt das Profil A1–A5 (r30.7).
- **Teil II, OP3 (H113–H117, nicht blind):** Keine farbäquivariante lineare Auslese des Generationsrasters (r30.8); der Photonpunkt legt die Bargmann-Phase nicht fest, unter Bures-Identifikation det G(r) = (√(1+r) − 1)/2 (r30.9); der direkte Kompensator hat auf geschlossenen ungeraden Zuständen Rang null, eine reelle Halbierung braucht eine zusätzliche Phasenwahl (r30.10); Beträge und Endpunkte legen das Vorzeichen des Oktantschritts nicht fest (r30.11); im Zwei-Fenster-Modell 3× +π/4, 3× −π/4, 9 gesperrt, 1 mehrdeutig (r30.12).
- **OP5 und Rechenprüfungen:** geschlossene Form des ungeraden Dirac-Schalenplateaus, Ausschluss gleicher Sondensignale für streng konvexe bifokale Formen, Hintergrundmodell aus gepaartem Vakuum und Staub ohne Herleitung der H96-Quote; Bandmaschine MMA/SystemVerilog in 209 Fällen gleich (r30.13).
- **Physik-Paper:** zwei neue Unterabschnitte („Orientation of the octant step“ im Massenteil, „One number and several translations“ im Ausblick) und je ein Satz im Haupttext; neue Literatur Rovelli–Speziale 2003.

OP1–OP5, C5, C6/T2 offen. Notiz: `notes/research/v4_10_0_r30/`.

### Spinorband: Wegwahl im zweiten Umlauf (22.11.2026)

Zwei Umläufe tragen als endliches Vergleichsmodell. Der erste hält Kandidaten in einem vorläufigen Zustand fest, der zweite kann bei unterschiedlicher Zulässigkeit entgegengesetzte Oktantphasen wählen. Beide zulässigen Richtungen lassen den Ausgang mehrdeutig. Wolfram, MMA und beide HDL-Steuerungen bestätigen den Vergleich. Eine native vorzeichenempfindliche HC-/Routing-Regel ist offen.

### Spinorband: Phasenfolge und Rückkehrregel (22.11.2026)

Der Companion führt bereits eine Vernam-artige Heuristik zur Rekonstruktion lokaler Persistenzregeln. Im idealen Oktantvergleich liefern entgegengesetzte Rückwege bei gleichen Überlappungsbeträgen signierte Schritte ±45°. Gleich häufige Gesamtphasen können auch durch konstante Einzelschritte entstehen. Die native Wahl des gerichteten Rückwegs und ihre Phasenauslese bleiben offen.

### OP3: Kompensator und Oktant-Nullrichtung (22.11.2026)

Auf den geschlossenen J-ungeraden Generationszuständen hat der direkte Kompensator Rang null. Eine reelle Spiegelung einer Hälfte der komplexen Oktant-Nullgeraden erzeugt im Vergleich die Kette 6→5→4. Die Gram-Matrix lässt die reelle Phasenrichtung frei. Eine ambient antiunitäre Projektion kann Rang fünf auf einer anders eingebetteten, nicht invarianten Teilstruktur erreichen.

### OP3: Photon-Eigenpunkt und flacher Oktant (22.11.2026)

Der Photonpunkt hat zum reinen Rand den Bures-Abstand π/4. Das Dublett am Photonpunkt erzwingt dennoch keine Bargmann-Phase des Generationsraums. Werden beide Größen identifiziert und die paarweisen Überlappungen festgehalten, fällt der komplexe Gram-Rang am Photonpunkt von drei auf zwei, reell direkt von sechs auf vier. Eine Fünferzwischenstufe und Stabilität brauchen zusätzliche Struktur.

### OP3: Farbauslese des Generationsrasters (22.11.2026)

Die wörtliche Diagonale mit Spalten e₄,e₅,e₆ trägt bei farbneutralen Generationszeilen den Farbtyp des Tripletts und hat unter farbäquivarianten linearen Auslesen in ein Singulett Rang null. Die farbneutrale Restspalte hat drei Richtungen. Im H26-Vergleich ergänzt der schwache Quaternionfaktor in jeder Zeile das Paar aus Neutrino und geladenem Lepton. Die Massenfrage bleibt offen.

### OP5: A-Port-Kreuzkontrast und Aktorprüfung (21.11.2026)

Pro Frequenz fallen separable multiplikative Fehler im A-Vierfachkontrast exakt heraus. Ein unabhängig kalibrierter Vierzustands-Phasenrest kann die Einzelgrenzen weiter verschärfen. Für die gewöhnlichen Aktoren gibt es eine Sechs-Richtungen-Messung mit Fehlergrenze und einen Stellwegtest für den gemeinsamen Gegenhub. Reale Referenz- und Materialdaten fehlen. [Kreuzkontrast und Aktorprüfung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_A_Kreuzkontrast_Aktorpruefung.md)

### OP5: Ausführbare A-Port-Prüfung (21.11.2026)

Das gewöhnliche A-Prüfschema verarbeitet zwei Bandenden mit Lastvariation, Kontrollpunkt und eigenem Direktstandard. Synthetische Fehlerfälle unterscheiden gekrümmte Lastantwort und affinen Interzeptfehler. Das gewöhnliche Ansteuerungsfenster ist dimensionslos formuliert und enthält einen bedingten Aktor-Rangtest. [Auswertung und Grenzen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_A_Port_Auswertung.md)

### OP5: Optischer Vorversuch und Ansteuerungsfenster (21.11.2026)

Ein rein optischer A-Kontrollversuch kann die gewöhnliche Echo- und Referenzkette mit unabhängigem Direktstandard prüfen. Die kohärente Quelle entfernt Gemeinsames, lässt aber gemischte Delay-Terme. Das gewöhnliche Kontrollpotential hat eine messbedingte Untergrenze und mechanisch bedingte obere Grenzen. [Kontrollversuch und Ansteuerung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Optischer_Kontrollversuch_Ansteuerungsfenster.md)

### OP5: Endpunktphase und Materialhub (21.11.2026)

Die Resonanz-A-Null lässt Phase und Verlust offen. Bei 99 Prozent Konversion bleibt im Modell eine J-Reflexionsamplitude von einem Prozent, die in der Lastnormierung zu berücksichtigen ist. Drei bekannte Lasten bestimmen bei fester Quelle deren Rückreflexion. Für das gewöhnliche Momentprofil sind notwendige Grenzen für Hub, Dehnung, Dichte und Stützkraft abgeleitet. [Endpunktphase und Materialhub](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Endpunktphase_Laststandard_Materialhub.md)

### OP5: Bandendpunkte und glatte Momentkerne (21.11.2026)

Zwei getrennt abgestimmte Kalibrierfrequenzen reichen für den bisherigen Endpunktbeitrag, verlangen im verlustbehafteten Vergleich aber besonders enge Stabilität. Zwei kohärente Wellenstandards kalibrieren den Pilotabgriff bei endlicher Richtwirkung. Endlich breite glatte Kerne erfüllen die selektiven Momentbedingungen exakt. [Endpunkte und Momentkerne](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Bandendpunkte_Pilot_Momentkerne.md)

### OP5: Resonatorband und Momentprofil (21.11.2026)

Der synchron resonante Zweimodenvergleich benötigt für das bisherige 100-MHz-Band eine weit größere effektive Kopplung als das räumliche Vergleichsmodell. Ein lokaler Pilotabgriff kürzt den Empfängergewinn. Das gewöhnliche Momentprofil ist direkt konstruierbar, und die b₄-Achsenselektivität schränkt das Variationsinfimum im betrachteten Übergang auf rund 95 915 bis 96 014 ein, gegenüber 362 für die fünf Polynom-Momente allein. [Resonator und Momentprofil](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Resonator_Pilot_Momentprofil.md)

### OP5: Phasenanpassung, Pilot und Gradientenbudget (21.11.2026)

Phasenangepasste Konversion benötigt im idealisierten Modell einen Metermaßstab und engere Index- und Verlustgrenzen als die kurze Schicht. Ein separat kalibrierter Pilot bestimmt den komplexen Direktgain-Transfer. Die Kompensation erzwingt beim gewöhnlichen Gradienten eine nichtverschwindende Mindestvariation. [Konversion und Gradientenbudget](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Phasenanpassung_Pilot_Gradient.md)

### OP5: Konverterlast, Leerkörper und Ringfehler (21.11.2026)

Ein separat kalibrierter reziproker Modenkonverter könnte einen A-Spiegel als J-Last abbilden. Der Leerkörperkalibriertransfer braucht einen unabhängigen Direktwert. Lokale Bernstein-Grenzen senken den radialen Formfehler, reichen für den steilen Übergangsring aber nicht für ein brauchbares relatives b₄-Budget. [Konverter und lokale Ringgrenzen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Konverter_Leerkoerper_Ringfehler.md)

### OP5: Laststandard, Direktpfadmonitor und Annulus (21.11.2026)

Zwei passive additive H/HCl-Kontakte können keine reine J-Last bilden. Ein separat kalibrierter Direktmonitor begrenzt den sichtbaren Rücklauf. Ein exakt kompensierter Übergangsring zeigt, warum eine globale Dichteänderungsgrenze allein keine brauchbare relative b₄-Genauigkeit liefert. [Last und Kontrollprofil](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Laststandard_Monitor_Annulus.md)

### OP5: J-Terminierung, Echokontrolle und Radialraster (21.11.2026)

Eine bekannte komplexe J-Last liefert das kohärente Produkt aus Hin- und Rückübertragung. Bei reziproken Ports bleibt das Wurzelvorzeichen. Kalibrierte Dämpfung eines unmarkierten Rücklaufs erlaubt Extrapolation mit quadratischem Rest. Abgestufte Flächenringe senken die Formfehlergrenze für eine Lipschitz-Säulendichte. [Terminierung und Ringraster](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Terminierung_Echo_Radialraster.md)

### OP5: Leistungsbilanz, Fourier-Echos und Ringmessung (21.11.2026)

Eine A-Leistungsbilanz kann eine J-Amplitude bei separat begrenzten Verlusten und anderen Ausgängen eingrenzen. Ein 3×3-Phasengitter liefert gerade markierte Echokanäle. Die gewöhnliche Achsensäule ist mit exakten logarithmischen Ringgewichten und einem Fehlerbudget für Messlücken berechenbar. [Leistung, Fourier und Säule](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Leistungsbilanz_Fourier_Ringmessung.md)

### OP5: Optische Null, gekoppelte Echos und Achsensäule (21.11.2026)

Ein kohärenter H/HCl-A-Nullabgleich kann im Modell eine J-Richtung erzeugen. Die absolute J-Amplitude bleibt offen. Zwei unabhängig geschaltete Echophasen entfernen auch gemischte Zweierpfade im linearen Modell. Eine gewöhnliche Säulendichtemessung mit Außenreferenz kann das Achsenpotential des Kontrollprofils und damit den gewöhnlichen b₄-Beitrag bestimmen. [Nullport und Säulendichte](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Optischer_Nullport_Echo_Achsensaeule.md)

### OP5: Kreuzstandard, Echophasen und Weyl-Kontrolle (21.11.2026)

Ein kalibrierter Standard mit nichtverschwindendem A/J-Kreuzeintrag fixiert die relative Portskala. Komplexes Phasenmitteln unterdrückt einen gezielt phasenmarkierten skalaren Echo-Rundlauf. Ein s⁴-Kern prüft den gewöhnlichen Weyl-Anteil bei verschwindender massiver Gezeitenantwort und macht den entarteten gewöhnlichen Koeffizienten im Achsenpotential separat zugänglich. [Standards und Kontrolle](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Standards_Echophasen_Weylkontrolle.md)

### OP5: Portprojektion, Referenzphase und Spotbreite (21.11.2026)

Eine separat kalibrierte J-Einspeisung und A-Empfangsprojektion bestimmen die Kreuzreflexion gezielt. Der 4-m-Vergleich hat nun ein Budget für acht Rohwerte und einen gemischten Referenzphasenterm. Identisch breite runde Spots erhalten die Radialtrennung im Profilkern bei bekannter gewöhnlicher Profilform. [Port- und Spotrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Port_Referenz_Spot.md)

### OP5: Anschlussabgleich und Polarisationswege (21.11.2026)

Die Kaskadenrechnung begrenzt die Kreuzreflexion der äußeren Anschlussebene. Ein Längenkreuzquotient entfernt auch chromatische Referenzterme, sofern sie den Längenwechsel überstehen. Ein seitlich versetzter Strahl hebt im Profilkern die Weyl-Polarisation hervor. Unterschiedliche Radialformen trennen im kompensierten Vergleich gewöhnliche und massive Weyl-Beiträge. [Anschluss und Polarisationswege](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Anschluss_Pilot_Polarisation.md)

### OP5: Feste Terminierung und Referenzebenen (21.11.2026)

Im homogenen Marker reicht die kleine Kreuzreflexion für die A-Zweilastmessung mit fester passiver J-Last. Für 4 m bleibt die Änderung des relativen A/J-Referenzwegs im Beispiel auf Pikometerniveau zu begrenzen. Zwei orthogonale Polarisationen prüfen die Ricci-/Weyl-Struktur des Elektronenvergleichs. [Terminierung und Geometrie](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Terminierung_Referenzebenen.md)

### OP5: Passive Lasten, Dispersion und Schwellen (21.11.2026)

Im homogenen Modell erreichen getrennte passive A/J-Lasten das zuvor angesetzte Lastdreieck nicht. Eine passive Modenumwandlung kann es theoretisch erreichen. Bei unverändertem Fehlerbudget trennen rund vier Meter freie Strecke die illustrative massive Dispersion vom konstanten Versatz bei 100 MHz. Eine einzelne Dirac-Schwelle liefert eine nichtproportionale Kinetikmatrix, die Summe braucht einen eigenen Abgleich. [Last- und Schwellenrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Passive_Last_Dispersion.md)

### OP5: Zweikanal-Lastvariation und J/A-Laufphase (21.11.2026)

Bei zwei Rücklaufmoden bestimmen drei affin unabhängige Laststellungen den A-Durchgang. Eine feste J-Reflexion kann bei bloßer A-Variation einen Offset hinterlassen. Im J-Beispiel ist die Längenphase auflösbar, die Änderung über 100 MHz bleibt unter der Fehlergrenze. Der minimale klassische Zwei-Ableitungssektor hat bei gemeinsamer Metrik einen gemeinsamen transversalen Hauptteil. [Last- und Phasenrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Lastvariation_Laufphase.md)

### OP5: Durchgang und parallele Prüfkriterien (21.11.2026)

Zwei Laststellungen mit kohärenter Portmessung bestimmen den A-Einwegdurchgang trotz einfallender Gegenwelle. Drei abgeglichene Längen liefern einen Konsistenztest für eine isolierte J-Mode. Der verallgemeinerte Eigenwertabstand der elektrischen und magnetischen Kinetik bestimmt, ob eine masselose lokale Laufphasenaufspaltung möglich ist. [Durchgang und Prüfkriterien](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Durchgang_Parallelpruefung.md)

### OP5: Rücklauf und Einwegfehler (21.11.2026)

Der Vier-Zustands-Rücklauf misst das Produkt der Einwegfaktoren. Der Einwegfehler kann auf 5·10⁻⁷ im Loggewinn begrenzt werden, wenn Echo-Rest und unabhängig belegte gemischte Richtungsasymmetrie zusammen höchstens 10⁻⁶ betragen. A-Durchgang, J-Ausbreitung und native Differenzkopplung haben damit getrennte Prüfgrößen. [Einwegrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Einweg_Ruecklauf.md)

### OP5: Gekreuzte Schaltkontrolle (21.11.2026)

Der Vier-Zustands-Quotient kürzt getrennte Körper- und Schaltfaktoren. Eine zustandsgemischte Anschlussänderung bleibt mit der Markertransmission multipliziert und braucht einen unabhängigen Kontrolltransfer. Vier oder acht zeitlich gestaffelte Messungen können affine beziehungsweise quadratische Drift des differentiellen Loggewinns kürzen. [Schaltkontrolle](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Gekreuzte_Schaltkontrolle.md)

### OP5: Kohärente A-Nullreferenz (21.11.2026)

Zwei flankierende Nullmessungen kürzen affine Drift der logarithmischen Verstärkung und Phase, wenn der Phasenzweig verfolgt wird. Eine schaltabhängige Änderung des komplexen Gewinns braucht eine unabhängige Kontrolle. Für den vollen Zweikanalmarker genügt im Beispiel ein symmetrischer J-Amplitudenanteil von höchstens 2,890·10⁻⁴ je Einkanalanschluss. Die Rechnung budgetiert Zeitdrift und Projektion an beiden Bandenden. [Nullreferenz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Einkanal_Nullreferenz.md)

### OP5: Diagonalfehler des skalaren Markers (21.11.2026)

Das 100-MHz-Schichtmodell begrenzt die Abweichung der A-Diagonale von der skalaren Transmission auf 1,612·10⁻⁶. Im J-Kanal kürzen sich Teile der ersten und zweiten Korrektur. Die Abweichung vom freien J-Referenzwert bleibt unter 1,638·10⁻⁶. Bei Verwendung beider skalarer Diagonalwerte bleiben nach Rücklauf und Modellfehler 4,596·10⁻⁶ für die komplexe Referenzmessung und weitere Beiträge. [Diagonalrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Diagonalreferenz.md)

### OP5: Komplexe Vorwärtsreferenz (21.11.2026)

Nach Abzug des Rücklaufs bleiben im 100-MHz-Modell rund 6,234·10⁻⁶ für komplexe Kalibrierfehler und weitere Markierungsreste. Die Schichttoleranz allein deckt eine Zentralmessung nicht ab. Ein glatter linearer Indexverlauf kann die skalare Transmission am Bandrand um 7,856·10⁻³ verschieben. Für den Kalibrieranteil der Laufzeitdifferenz genügen direkte Messungen der tatsächlichen Diagonalen an beiden Bandenden, wenn die Feldbasis und das Fehlerbudget eingehalten werden. [Referenzrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Komplexe_Referenz.md)

### OP5: Rücklauftoleranzen mit massivem J-Modellkanal (21.11.2026)

Eine auf das Bandzentrum abgestimmte massive J-Dispersion erhält die drei zentralen Auslöschungen. Im 100-MHz-Schichtbeispiel mit gemeinsamen Grenzen von 2,5·10⁻⁷ für relativen Dickenfehler, reelle Indexabweichung und imaginären Index bleibt der einfache Rücklauf unter 3,513·10⁻⁶. Die skalare Reflexion dominiert. Verlust und Phasendrift der Transmission benötigen eine eigene Kalibrierung. [Toleranzrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Ruecklauf_Toleranzen.md)

### OP5: Phasenaufgelöste Rückstreugrenze (21.11.2026)

Bei endlichem A-Hub liest die erste Rückumwandlung die Wellenzahlsumme sowie einen durch die interne Gegenwelle unterdrückten Differenzanteil. Beide verschwinden im Zentrum des idealisierten Vergleichsbands. Mit der Phasenabschätzung der zweiten Iteration sinkt die analytische 100-MHz-Obergrenze der Reflexionsnorm auf rund 1,84·10⁻⁶ und liegt für diesen Rücklaufbeitrag unter dem bisherigen Quotientenbudget. Reale Dispersion, Schichtfehler und Anschlussantwort bleiben zu prüfen. [Reflexionsrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Rueckstreuung_Band.md)

### OP5: Endlicher Markerhub und Rückstreugrenze (21.11.2026)

Eine exakt behandelte A-Schicht trägt den endlichen Phasenhub. Für eine schwache J-Beimischung begrenzt eine konvergente Reihe die Abweichung der Vorwärts- und Rückstreumatrix. Der diagonale Markerkontrast ändert sich erst quadratisch in der Beimischung, während Umwandlung linear sein kann. Das analytische 100-MHz-Beispiel erlaubt einen Kontrast nahe zwei und erfordert weiterhin eine eigene Rücklaufkontrolle. Die Anschlussgrenze und die physische Kalibrierung bleiben offen. [Markerhub und Schranken](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Endlicher_Markerhub.md)

### OP5: Zweikanalstreuung am Feldmarker (21.11.2026)

Bei unterschiedlichen A/J-Wellenzahlen gewichtet Vorwärtsstreuung die Modenumwandlung mit der Wellenzahldifferenz, Rückstreuung mit der Summe. Ein gemischter lokaler Rang-eins-Marker kann in Born-Ordnung eine Vorwärtskorrektur vom Rang zwei ergeben. Die Modenzuordnung verlangt nur einen kalibrierten Diagonalkontrast der Vorwärtsmatrix im betrachteten diagonalen Streckenmodell. Eine exakte Schichtmatrix ergänzt die schwache Rechnung für endliche Phasen. Die geometrische Mindestantwort der Zweikanalanschlüsse und freie J-Ausbreitung bleiben offen. [Streurechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Zweikanal_Marker.md)

### OP5: Passiver Markierungshub und Anschlussband (21.11.2026)

Im verdünnten HCl-Einlinienmodell kostet ein Pi-Hub bei höchstens einem Prozent Amplitudenverlust rund 313 Halbbreiten Verstimmung. Die Anschlussantwort sinkt dabei. Die Bandrechnung gibt eine notwendige Überlappung und eine gemeinsame Säulenbedingung an. Für das bisherige schwach gekoppelte HCl/H-Beispiel unterschreitet schon die geometrische Anschlussschranke das Ziel. Ein separater off-resonanter H-Marker umgeht den HCl-Phasen-Verlust-Konflikt des Markers. Die reale Vorwärtsantwort und die Zweikanalanschlüsse bleiben zu prüfen. [Schicht- und Bandrechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Passiver_Vorwaertshub.md)

### OP5: Rang-eins-Feldreferenz und zeitgleiche Null (21.11.2026)

Eine kalibrierte Rang-eins-Vorwärtsantwort genügt zur vorzeichenfesten Modenzuordnung, sofern ihre beiden Diagonalgewichte verschieden sind und ihr komplexer Hub bekannt ist. Die illustrativen HCl/H-Richtungen haben günstige Gewichtstrennung. Das bestimmt weder einen erreichbaren Vorwärtshub noch die Anschlussverstärkung. Bei tatsächlich gemeinsam benutzten Anschlüssen kürzt eine zeitgleiche Nullmessung ihre gemeinsame Drift exakt. Das kombinierte Fehlerbudget führt Profil- und Markierungsquotient zusammen. [Herleitung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Feldreferenz.md)

### OP5: Vorzeichenfeste Modenzuordnung (21.11.2026)

Eine im Feldraum kalibrierte Markierung der beiden Moden erlaubt die Spurauslese ihrer komplexen Übertragungen auch bei gleichen Eigenphasen. Die Fehlerschranke hängt von Profil- und Markierungsfehlern ab. Profilgebundene Anschlussdrift muss weiterhin begrenzt werden. Referenzierte Einzelphasen der zwei Läufe bestimmen die mittleren Kopplungen auch bei ungleichen Modengewichten. Ohne gemeinsame Zeitreferenz liefern vier differentielle Läufe bei unabhängig variierten, bekannten Strahlgewichten vollen Rang. Die physische J-selektive Markierung und die reale Anschlusskalibrierung bleiben offen. [Herleitung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Modenzuordnung.md)

### OP5: Zweilauf-Kalibrierung mit endlicher Strahlbreite (21.11.2026)

Wird das Querintegral des Kalibrierprofils durch einen getrennten Ring außerhalb des Strahlkerns ausgeglichen, bleibt der OP5-Gezeitenkontrast für alle Strahlen im Kern null, und die gewöhnliche Gezeitenkrümmung ist dort konstant. Ungleiche erste Modenmomente können weiterhin einen gewöhnlichen Laufzeitrest erzeugen. Die Zweilauf-Auswertung enthält Schranken für Modengewichte, Kalibrierfaktor und Anschlussfehler sowie eine Bedingung für eindeutig zugeordnete Eigenphasen. Bei unveränderten Beispielvorgaben von 100 MHz und 0,25 ps fordert die Aufteilung des reinen Matrixbudgets auf beide Läufe rund 0,0319 kleinste Singulärzahl pro Ende. Messwerte für reale Modengewichte, Anschlüsse und native Kopplung fehlen. [Zweilauf-Rechnung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Zweilauf_Kalibrierung.md)

### OP5: Gewöhnliches Binnenfeld und Kalibrierprofil (21.11.2026)

Das statische A/B-Signalprofil hat auf der Mittelachse keine gewöhnliche Laufzeit- oder Phasenänderung. Sein gewöhnlicher Gezeitenkontrast ist dennoch proportional zum OP5-Gezeitenkontrast. In der bisherigen strikt stabilen Vermittlerfamilie kann der proportionale Koeffizient nicht auf null gesetzt werden, ohne die transversale Stabilitätsreserve zu verlieren. In der idealen Zweimodenauslese mit gleicher Bahn fällt die gemeinsame minimale Phase aus dem Eigenwertverhältnis heraus. Ein eigenes Kalibrierprofil liefert gewöhnliche Achsenkrümmung bei verschwindendem modelliertem OP5-Gezeitenkontrast und verschwindender gewöhnlicher Achsenlaufzeit. Es erlaubt eine getrennte Schätzung des angenommenen gewöhnlichen Krümmungsgewichts bei stabilen Anschlüssen und Modengewichten. [Binnenfeld und Kalibrierprofil](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Binnenfeld_Messweg.md)

### OP5: Energieabschätzung in der Schaltphase (21.11.2026)

Die Druck- und Uhrkorrektur erlaubt für kleine Auslenkung und feste glatte Schaltbahn eine gleichmäßig positive symmetrische Reduktion im bewegten Innenbereich. Eine Energieabschätzung begrenzt das Wachstum freier Störungen über die endliche Schaltzeit ohne zusätzlichen Ableitungsverlust, solange kein Energiefluss vom Rand eintritt. Aus der retardierten Lösung folgt eine Schranke für ein zeitlich gefenstertes gewöhnliches Gezeitensignal am Außenmesspunkt. Sie enthält Gewichte proportional zu $d^{-1}$, $d^{-2}$ und $d^{-3}$ für Abstand $d$ und hängt vom Messband und den Materialkoeffizienten ab. Die Grenze ist für den idealisierten Außensensor formuliert. Randdynamik, Zahlen für eine reale Auslese, Binnenfeld und native Kopplung bleiben offen. [Energie- und Messabschätzung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Schaltphase_Fehlergrenze.md)

### OP5: Störungen des Speichers und der Eigenzeituhr (21.11.2026)

Das druckfreie Speichermodell hat im homogenen Eingangsplateau einen longitudinalen Jordanblock. Geschwindigkeitsfehler erzeugen Dichtefehler proportional zu Wellenzahl und Zeit. Eine kompakte stationäre Dichtestörung bei gleicher Gesamtmasse und gleichem Dipol kann bereits eine gewöhnliche Außenquadrupolkrümmung erzeugen. Druck- und Uhrterme, deren erste Variation auf der Sollbahn verschwindet, erhalten die bisherige Außenkompensation der Sollbahn. Sie geben im homogenen Ruhepunkt reguläre akustische und gekoppelte elastische Uhrmoden. Die Stabilität über die Schaltphase und das gewöhnliche Außenfeld ihrer Störungen bleiben offen. [Störungsrechnung und symbolische Kontrolle](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Stabilitaet_Arbeitsspeicher.md)

### OP5: Lokale kovariante Kopplung für den Arbeitsspeicher (21.11.2026)

In der vorbereiteten Schaltung beginnt die Änderung der Ruheenergie im Speicher quadratisch, die Mitnahmekraft aber linear. Eine gemeinsame Kontinuumswirkung liefert die Kraft über eine aus Materiallabels und Eigenzeit gebildete 1-Form. Ihr Kopplungsterm ist metrikunabhängig. Elastischer Tensor und Speicher-Tensor ergeben wieder die bilanzierte gewöhnliche Quelle. Die Uhr mit idealem Eigenzeitzwang hat auf der Sollbahn Multiplikator null. Die Uhr- und Matrixgleichung folgen bis zur zweiten Auslenkungsordnung aus der Trägergleichung und der Variationsidentität zur Diffeomorphismeninvarianz. Die retardierte gewöhnliche Außenkompensation bleibt in linearer Gravitation erhalten. Stabilität, reale Schaltkomponenten und native Kopplung sind offen. [Wirkung und Rechenkontrolle](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Kovariante_Speicherkopplung.md)

### OP5: Druckfreier Arbeitsspeicher und Kraftreaktion (21.11.2026)

Ein mitgeführter druckfreier Teilchenstrom mit veränderlicher Ruheenergie je Teilchen liefert im Kontinuumsmodell den verlangten Gegenfluss. Sein kompakter Relativweg ist proportional zu $\dot s^2$ und geht an den Enden auf null. Die Teilchenzahl bleibt erhalten. Der relative Speicherstress beginnt oberhalb der zweiten Ordnung, die Reaktionskraft auf die Matrix ist lokal bilanziert. Passiver Drag mit beschränktem Faktor liefert die nötige Mitnahme im druckfreien Modell nicht. Ein bekannter zusätzlicher quadratischer Speicherstress lässt sich bei gleicher Energie- und Flussbilanz durch Nachstellen der aktiven Materialmetrik kompensieren. Die gewöhnliche linearisierte Außenkompensation bleibt unter diesen Annahmen bestehen. Die Realisierung der Kraft- und Energieübertragung und die native Kopplung bleiben offen. [Herleitung und Kontrolle](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Druckfreier_Arbeitsspeicher.md)

### OP5: Quadratisch nachgeführte Umschaltung (21.11.2026)

Bei zwei aktiven elastischen Kontinua kann der Schaltverlauf der zweiten Verschiebung dem Quadrat des ersten folgen. Dann heben sich die quadratischen Beiträge zu Dichte, Impulsstrom und räumlichem Impulsfluss punktweise auf. Eine kompakte symmetrische Spannung realisiert die Bahn über die veränderliche Materialmetrik. Ein mitbewegter Speicher führt den elastischen Leistungsfluss zurück und erreicht seine anfängliche Energie pro Massenelement. Unter dem effektiven Gesetz eines Speicherflusses ohne zusätzlichen räumlichen Stress bis zur betrachteten Ordnung bleibt die retardierte linearisierte Außenkrümmung während der gesamten Schaltung null. Der abweichende Schaltverlauf hat eine berechenbare erhaltene Restquelle. Ansteuerung, Speicherstress einer realen Apparatur und native Kopplung bleiben offen. [Herleitung und symbolische Kontrolle](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Umschaltung_Ruhelagen.md)

### OP5: Spannungsfreie Ruhelagen und statisches Außenfeld (21.11.2026)

Zwei idealisierte elastische Komponenten haben je zwei kompatible Ruhelagen mit gleicher gespeicherter Energie und verschwindendem Cauchy-Stress. Eine kompakte Verschiebung zweiter Ordnung in der zweiten Komponente gleicht den quadratischen Massentransport punktweise aus. Die lineare Dichteänderung ist ein Laplace-Profil und behält ihre lokale Higgsquelle im W2-Vergleich. In linearer Gravitation ist das gewöhnliche statische A/B-Außenfeld der mechanischen Quelle bis einschließlich zweiter Ordnung in der Auslenkung null. Die Modellenergie liefert die Schaltbarriere und einen Leistungsport. Physische Ansteuerung, Schalttransienten, gewöhnliches Binnenfeld der Sonde und native Kopplung bleiben für die Auslese zu prüfen. [Herleitung und symbolische Kontrolle](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Spannungsfreie_Ruhelagen.md)

### OP5: Dynamische Halterung und Materialbilanz zweiter Ordnung (20.11.2026)

Zwei idealisierte elastische Komponenten erhalten beim Schalten den linearen mechanischen Tensor. Ein gezielt geformtes Profil hält den direkten gewöhnlichen linearen Gravitationsbeitrag auch während des Übergangs kompakt und erhält den axialen Plateaukontrast. In quadratischer Ordnung gleicht ein ortsfestes Reservoir die Gesamtarbeit aus. Die bekannte direkte Energiedichte kann trotzdem einen Quadrupol haben. Ein aktiv verformter Kompensator mit erhaltenem Tensor gleicht diesen berechneten Dichteanteil auf dem Plateau aus. [Dynamische Gegenbewegung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Dynamische_Gegenbewegung.md) · [Reservoir](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Reservoir_Quadrupolabgleich.md)

Für zwei proportionale Saint-Venant–Kirchhoff-Kontinua mit ausschließlich interner Paarfeder addieren sich die quadratischen Piola-Beiträge. Ein positives Spurmittel schließt bei nichttrivialer kompakter longitudinaler Erstverschiebung eine kompakte zweite Summenverschiebung aus. Der gewöhnliche Gesamtstress einschließlich Verbindung und Ansteuerung, die native Higgs–OP5-Kopplung und H96 bleiben offen. [Hyperelastische Halterung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Hyperelastische_Halterung.md)

### OP5: Gewöhnliches Außenfeld und statische Halterung (20.11.2026)

Ein quer ausgeglichenes kompaktes Laplace-Profil erhält den axialen Krümmungskontrast. Unter der direkten W2-Restmassenannahme liegt das statische Newton-Potential vollständig im Profilträger. Zwei überlagerte linearelastische Kontinua mit verstellter innerer Feder können die stationäre Umverteilung tragen. Ihre linearen Spannungen heben sich auf und die verbleibende direkte Masse hat weiterhin ein kompaktes Potential. Punktweise Massekompensation würde in der Restmassen-Näherung auch die Higgsquelle löschen. Zeitabhängige Impulsbilanz, Energieversorgung, native Higgs–OP5-Kopplung und H96 bleiben offen. [Quadrupolkompensation](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Quadrupol_Kompensation.md) · [Halterung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Halterung_Spannungsbilanz.md)

### OP5: Molekülanschlüsse, Nullprofil und materielle Quelle (20.11.2026)

Die elektrische R(0)-Linie von H³⁵Cl bei 0,360329 eV erlaubt im Dipolmodell auch einen hypothetischen J-Übergang. Zusammen mit separat angesteuertem atomarem Wasserstoff ergibt sich formal Rang zwei. Bei schwacher J-Kopplung nähern sich die Anschlussrichtungen an. Die kleinste Singulärzahl begrenzt dann die auslesbare zweite Komponente. Additive Messfehler und profilsynchrone Phasenänderungen an den Anschlüssen gehen getrennt in das A/B-Fehlerbudget ein. Eine bekannte Nullstellung im selben Zweig lässt feste Anschlussfaktoren herausfallen. [HCl-Übergang](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_HCl_Vektoranschluss.md) · [Fehlerbudget](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_AB_Fehlerbudget.md) · [Nullpfad](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Nullpfad_Abgleich.md)

Im linearen, extern angetriebenen Tensorvergleich schaltet ein quer ausgeglichenes Profil den axialen Krümmungskontrast, während der direkte modellierte Hintergrund an den Enden in beiden Stellungen verschwindet. Ein absolut einseitiger statischer Antrieb kann den integrierten Skalarhintergrund nicht kompakt halten. Eine ausgeglichene Differenz zweier Quellen kann gemeinsame Ausläufer erhalten. W2 liefert über die Yukawa-Kopplung eine lineare Higgsantwort auf Kompression. In der Restmassen-Näherung trägt diese Dichteänderung beim bisher verwendeten Profil einen gewöhnlichen gravitativen Quadrupol. Die Identifikation des Higgsradius mit dem OP5-Profilfeld, die Bilanz der Halterungen und die Apparaturkalibrierung bleiben offen. H96 hat keinen neuen Datenvergleich. [Nullprofil](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Gleicher_Messweg_Nullprofil.md) · [Antrieb](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_Signierter_Profilantrieb.md) · [W2-Dichte und Quadrupol](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op5_bifocal_response_2026_11_18/OP5_J_W2_Dichteantrieb.md)

### OP5: Formantwort der bifokalen Kristall-Schnittstelle (18.11.2026)

Erkundung mit vorab festgelegter Geometrie. Eine Änderung des Brennpunktabstands erzeugt ein gegenpunktgerades Residuum, das eine starre Translation nicht aufheben kann. Bei festem Sollwert der Abstandssumme kompensiert die Änderung der kleinen Ellipsenhalbachse den Defekt exakt. Die physikalische Quellenabbildung fehlt. Eine zusätzliche Umfangssteifigkeit mit fester Ruhelänge hinterlässt einen linearen Restdefekt und quadratische Energie. Eine Ruhelänge, die der Reparaturellipse mitgeführt wird, vermeidet beides im Modell. Ob eine solche Kopplung physikalisch vorliegt, bleibt offen. [Formantwort](../notes/research/op5_bifocal_response_2026_11_18/README.md), [Energieprüfung](../notes/research/op5_bifocal_response_2026_11_18/Steifigkeit.md).

### OP5: Gepaarter Vakuumanteil und ungepaarter Staub (18.11.2026)

Analytische Erkundung mit vorab committeten Kriterien. In einem gemeinsamen Ruhesystem liefert der Ansatz für positive Beiträge A ≥ B mit p = −2B den Staubanteil (A−B)/(A+B). Bei A=B bleibt Vakuum, bei B=0 Staub. Bei getrennter Erhaltung entwickelt sich der Anteil wie im flachen Staub-plus-Vakuum-Modell. Eine konstante innere Quote erfordert Energietransfer. k183 verfehlt den Vakuumgrenzfall. k193 liefert nahe dem Kondensat Staub plus Vakuum, lässt ihr Verhältnis aber als Anfangsdaten frei. Die Kristall-Auslesung begründet dabei keine gravitative Quellenabbildung. H96 und OP5 bleiben offen. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/README.md).

**Kristall–Julia-Nachtrag:** Der M–T-Vergleich unter der bedingten Chart-Abbildung w ↦ iw ergibt nach Rücktransport exakt dieselbe Orbitmaske. Eine unverändert übernommene T-Formel erzeugt dagegen Koordinatenartefakte. Ungleiche Antwortgewichte reproduzieren den globalen Quotienten nur als Eingabe. Die gravitative Quellenabbildung und die P-Randkarte bleiben offen. [Nachtrag](../notes/research/op5_pairing_readout_2026_11_18/Julia_Frames.md).

**Kopplungsnachtrag:** Ein adiabatisch minimierter Ordnungsparameter liefert Vakuum plus in erster Ordnung drucklosen Überschuss. Ohne direkte Gegenwirkung führt die Kopplung zu negativer adiabatischer Schallgeschwindigkeit im Quadrat. Ein vollständiges Quadrat in der Energie ergibt im effektiven Modell exakt drucklosen Überschuss; dessen erhaltene Menge bleibt frei. Eine native Zellenwirkung und H96 bleiben offen. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/Kopplung.md).

**Kristallverbund:** Eine eigenständige M–T-Schnittstellenkoordinate kann bei festem Überschuss den Geometrierest vollständig ausgleichen, wenn ihr keine zusätzliche Rückstellenergie entgegensteht. Eine feste P-Verankerung kann positiven Zusatzdruck erzeugen; eine frei mitgehende P-Koordinate vermeidet ihn im Modell. Die native Kopplung und die H96-Anfangsbedingung fehlen. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/Verbund.md).

**P-Randprobe:** Zwei Fortsetzungen im selben Maxwell-Nullsektor können trotz gleicher Anfangstangente konstante bzw. quadratisch steigende Energiedichte haben. Die freie Dualitätsbahn liefert einen energieflachen Kandidaten. Die Nullbedingung bestimmt weder die native Randabbildung noch die Energie der gemeinsamen Kopplung. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/P_Rand.md).

**Dualität am P-Rand:** Eine gemeinsame Vierteldrehung erlaubt Kopplungen mit positiver Energiekrümmung. Selbst eine stetige gemeinsame Symmetrie kann relative Verschiebungen verankern. Außerdem kann eine exakte Symmetrie des Defektnormquadrats einen bestehenden Defekt nicht durch gemeinsame Rotation abbauen. Gesucht ist eine tatsächlich reparierende relative Bewegung ohne Zusatzdruck. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/Dualitaet.md).

**OP2-Sondenprobe:** Ein direkter Zweimoden-Mischterm erhält die Besetzungsdifferenz im Allgemeinen nicht. Zwei unterschiedliche diagonale Phasengeschwindigkeiten erzeugen dagegen bei festem Überschuss einen veränderlichen gemischten Geometriekanal. Der Kanal oszilliert; stationäre Reparatur, M/T-Zuordnung und effektiver Druck bleiben offen. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/OP2_Sonden.md).

**Dritter Sondenkanal:** Im kanonischen Modell schließt die Erhaltung von N für alle Zustände ein Bindungspotential für die dazu konjugierte Phase aus. Ein dritter Kanal kann stattdessen die Summe Q erhalten. Das Modell besitzt eine stabile stationäre relative Phase und lineare Überschussenergie am Minimum. Nahe Zustände oszillieren; native Kopplung, Einregelung und heutige Überschussmenge fehlen. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/OP2_Lock.md).

**Prüfung am Sondenblock:** Die beiden aktiven linearen Kopplungen zum dritten Kanal zwingen in der hermiteschen Dreimodenreduktion alle erhaltenen diagonalen Ladungsgewichte zur Gleichheit. Ein stationärer Zustand kann einen von null verschiedenen Geometrie-Kreuzterm tragen. Das vorherige konservative Bindungsmodell oszilliert bei Auslenkung. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/OP2_Block.md).

**Feistel-artiger Zellschritt:** Die getrennten Teilflüsse des Dreikanalmodells ergeben eine reversible Zellregel mit exakt erhaltenem Gesamtüberschuss Q. Der reparierte Fixpunkt ist linear stabil für 0<τ²K/I<4. Die Regel erzeugt keine Einregelung; ihre Koeffizienten und das geometrische Phasenziel sind bislang Eingaben des effektiven Modells. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/Feistel.md).

**Zellfixpunkt aus Residuen:** Der reversible Schritt kann direkt aus dem Gradienten der quadrierten Zellresiduen gebildet werden. Ein invertierbarer lokaler Residuen-Jacobi liefert einen eindeutigen Fixpunkt mit Nullresiduum. Bei zusätzlicher Verankerungsenergie kann ein stationärer Restdefekt bleiben. Die historischen Zellbedingungen liefern die benötigten nativen Antwortfunktionen noch nicht. [Notiz](../notes/research/op5_pairing_readout_2026_11_18/Zellfixpunkt.md).

**Kreisgrenzfall:** Bei zusammenfallenden Foki beginnt die minimierte feste Rückstellenergie in vierter Ordnung des signierten Fokusabstands. Bei getrennten Foki bleibt der quadratische Term. Die Quellenabbildung sowie zusätzliche direkte Energieterme sind ungeklärt. [Symmetrieprobe](../notes/research/op5_bifocal_response_2026_11_18/Symmetrie.md).

**Dipolauslesung:** Der erste Kosinuskoeffizient der Brennpunktdifferenz liest den signierten Fokusabstand auf der Reparaturellipse exakt aus. Der Winkelmittelwert bleibt null. Der quartische Energieleitterm bleibt auch in dieser Auslesekoordinate quartisch. Eine native orientierte Achse und eine erhaltene physikalische Ladung folgen daraus noch nicht. [Notiz](../notes/research/op5_bifocal_response_2026_11_18/Dipol.md).

### Profil des Vermittlers (18.11.2026)

Auftrag des Autors: „Ja, Vermittler-Profil“. Erkundung ohne Rechnung. Eine Übersetzungsschicht müsste (A1) η als Ergebnis liefern, (A2) M und T über einen eigenen Zustand koppeln, (A3) stabil sein, was bei direkter Kopplung nach H74 verstimmte Spektren in M und T verlangt, (A4) alle fünf Übersetzungen der Wurzelkarte erzeugen und (A5) für einen Teilchentest eine Skala mitbringen. **Befund:** Kein Kandidat erfüllt das. Die String-Brücke I1 ist der einzige mit zwei Übersetzungen zugleich (Zählung von T über CT-004, Restbiegung γ_M/2 über CT-002); das Kondensat I4 bringt als einziger eine Skala, aber keine Zahl; der Konnektor k185 trägt η nur als Eingabe. Neu: Die Stabilitätsbedingung A3 passt zu γ_L ≠ 1, erklärt den Wert aber nicht. Nächster möglicher Schritt: I1 auf eine dritte Übersetzung prüfen (|U_e2|² oder Ω_M), vorab festgelegt. Alle OPs offen. [Notiz](../notes/research/op_mediator_profile_2026_11_18/README.md).

### Wurzelkarte der offenen Probleme (18.11.2026)

Frage des Autors: Sind die OPs wirklich offen, oder hängen sie an einer fehlenden Übersetzungsschicht? Erkundung ohne Rechnung. **Befund:** Für die Zahlen stimmt die Vermutung. Jede Zahl, die OP2 bis OP5 heute liefern, ist eine Funktion der OP1-Zahl β_sym. Für die Übersetzungen stimmt sie noch nicht: Versatz (OP2), Restbiegung (OP3), Mischungselement und ε (OP4), Dichteanteil (OP5) und Kopplungsverhältnis (H15) sind fünf einzeln gesetzte Gleichsetzungen, vier nachträglich. Das erklärt, warum die Treffer mit Zufall verträglich sind. Jedes OP hat außerdem einen eigenen Rest, der nicht an der Zahl hängt. Eine Übersetzungsschicht müsste nach Rovelli–Speziale einen eigenen Zustand zwischen den Sektoren haben. Alle OPs offen. [Notiz](../notes/research/op_root_map_2026_11_18/README.md).

### OP1: Kann ein Boost das Flächenquant ändern? (18.11.2026)

Auftrag des Autors: „Weiter an OP1“. Erkundung, Literatur gelesen (Rovelli–Speziale, gr-qc/0205108). Nach r10 ist die Zuordnung DL → M, ABCK → T gleichwertig mit einem frame-abhängigen Flächenquant (γ_M/γ_T = γ_L). Rovelli und Speziale zeigen: Ein geboosteter Beobachter misst einen anderen, nicht vertauschenden Flächenoperator mit **demselben** Spektrum, sofern der Boost unitär wirkt; nur der Mittelwert kontrahiert. Unter Lesart (B) sind M und M̄ durch einen echten Boost verbunden und sehen also dasselbe γ; die Dualitätsdrehung lässt die Geometrie ohnehin fest (r10). **Folge:** Ein frame-abhängiges Flächenquant ist mit unitären Boosts unverträglich. Die Zuordnung braucht eine nicht-unitäre Frame-Abbildung (einzige Kandidatin: J_B mit imaginärer Rapidität iπ/2) oder eine Umdeutung von γ_T als Mittelwert (zirkulär). OP1 offen. [Notiz](../notes/research/op1_area_quantum_boost_2026_11_18/README.md).

### OP1: Die Regel des Frames T (18.11.2026)

Auftrag des Autors: „T-Regel angehen“. Erkundung, nicht blind. Von fünf Gründen dafür, dass T nur j = ½ zählt, ist keiner datenfrei und tragfähig: Tachyon-Boden (trägt nicht, r10), Irreduzibilität (braucht (A)), eine Querung = ein Strang (CT-002), Fundamentaldarstellung offener Strings (CT-004), Dimensionsleiter. **Neu:** Die Dimensionsleiter der Moran-Lesart hängt an der Einheit. Sie gibt T, M, P auf Linie, Fläche und Raum genau für Einheiten γ₀ ∈ [1; 1,0757) · γ_T; die untere Grenze ist das T-Quant selbst. Mit der Einheit über M (D_M = 2) oder P steht eine andere Regel auf der Linie. Für T ist die Leiter damit im Kreis. Kandidaten für einen datenfreien Grund (ungeprüft): J_B wählt die Dubletts mit J_B² = −1; eine unabhängige Einheit im schmalen Fenster. **Nachtrag (18.11.):** Der J_B-Kandidat entfällt. Unter (A) wählt J_B² = −1 wie R² die Kramers-Regel (alle halbzahligen j; das stand schon im Nachtrag vom 15.11. und hätte den Kandidaten ausgeschlossen). Ohne (A), als Dualitätsdrehung auf Helizitätszuständen, gilt J_B² = −1 für jedes j oder nur für j = 1, 3, 5, …. Keine natürliche Wirkung wählt allein j = ½. **Nachtrag 2 (18.11.):** Auch der zweite Kandidat entfällt. Eine vorab festgelegte Liste von 47 natürlichen Einheiten (ohne γ_T; Commit c64caff) hat keinen Eintrag im Fenster [γ_T; γ_P/2), bei 0,94 erwarteten Zufallstreffern. Die Dimensionsleiter bleibt für T im Kreis; die T-Regel hat keinen datenfreien Grund. OP1 offen. [Notiz](../notes/research/op1_t_rule_2026_11_18/README.md).

### OP1: U2 unter Lesart (B), Boost an einer Punktierung (18.11.2026)

Auftrag des Autors: „U2 unter (B) prüfen“. Erkundung, nicht blind; Verfahren vorab festgelegt (Commit 4ee7618). Frage: Löst ein Beobachter, der mit der Rapidität des Frames M (η = artanh β_sym = 0,6175) entlang der Horizontnormalen geboostet ist, an einer Punktierung nur die Extremzustände |k, ±k⟩ auf? Rechnung in der SL(2,ℂ)-Hauptreihe (EPRL-artig, γ = γ_M). **Ergebnis: graduell.** Die Extremzustände bleiben am besten erhalten (P = 0,74–0,82 gegen höchstens 0,59–0,73 für |m| < k, k = ½ … 3), werden aber nicht ausgewählt; die vorab gesetzten Schranken für „scharf“ werden in beide Richtungen verfehlt. Nachträglich: Die Trennung wächst mit der Rapidität und wäre erst in der masselosen Grenze (S1′) scharf; transversale Boosts zeichnen nichts aus. U2 folgt aus (B) allein nicht. OP1 offen. [Notiz](../notes/research/op1_u2_boost_2026_11_18/README.md).

### OP1: Welche Prämisse teilen die Begründungen der Zuordnung? (18.11.2026)

Auftrag des Autors: „Gemeinsame Prämisse“. Erkundung, keine Rechnung. Sechs nachträgliche Wege begründen die Zuordnung DL → M, ABCK → T (Prinzip P, Irreduzibilität, masselose Querung, Moran-Lesart, eine Querung = ein Strang, I1). Geordnet nach dem, was jede Begründung leisten muss: Spektrum √(j(j+1)) (allen gemeinsam, Literatur), Gewicht 2 für M, alle Spins für M, nur j = ½ für T. **Befund:** Es gibt keine einzelne gemeinsame Prämisse. Für das Gewicht 2 wählen drei Wege dieselbe Zustandsmenge |j, ±j⟩ (Unschärfe, Invarianz, Helizität); der gemeinsame Kern ist U2 („M liest nur Extremzustände“). „Alle Spins“ ist nur als Maximalität gesetzt. Für j = ½ in T gibt es fünf verschiedene, teils unverträgliche Gründe; zwei sind schon belastet (P2 trägt nicht, r10; (A) fällt unter (S1′)). Ein gemeinsames Prinzip für M und T liefert nur die Moran-Lesart, mit gesetzter Zuordnung Frame ↔ Dimension. **Folge:** Bester Angriffspunkt ist U2 (unter Lesart (B): löst ein Beobachter mit Rapidität η an einer Punktierung nur Extremzustände auf?), schwächste Stelle die T-Regel. OP1 offen. [Notiz](../notes/research/op1_common_premise_2026_11_18/README.md).

### Zufallsabschätzung der Treffer von γ_L (18.11.2026)

Auftrag des Autors: „Ja, Zufallsabschätzung“. Erkundung, nicht blind; Verfahren vor der Rechnung festgelegt (Commit 8557ed7). **Teil A** (belegte Auswahl je Treffer): Ω_M = β² p = 0,73 (26 Lesarten), |U_e2|² = β² 0,12, cot θ_W = γ_L 0,17, Φ_e = π/4 − γ_M/2 0,29; erwartet 1,31 Zufallstreffer, beobachtet 4, P(4 von 4) = 0,004 als Untergrenze (nicht gezählte Suchen, Auswahl nach dem Sehen). **Teil B** (fester Katalog aus 16 Messgrößen, 8 Formen, 2σ): DL/ABCK trifft 3 (sin²θ₁₂, cot θ_W, Ω_m); ein zufälliges γ_L trifft 3 mit P ≈ 0,018–0,023, über die 36 Zählregel-Paare also 0,64–0,81 erwartete Paare dieser Güte. Beobachtet ist genau eines. Ergebnis: **mit Zufall verträglich**, sobald die Paarwahl mitgezählt wird; nur bei datenfrei feststehendem Paar etwa 2 %. Nachträglich: Die beiden Ziele um 0,30 hängen zu 73 % zusammen. Folge: Das Gewicht von „eine Zahl“ hängt an einer datenfreien Begründung der Zuordnung (OP1) und an vorab festgelegten Vorhersagen (H9, H15, H96, H102, H112). OP1 offen. [Notiz](../notes/research/chance_estimate_2026_11_18/README.md).

### H112: Überbestimmung von β² aus Mischung und Kosmologie (17.11.2026)

Auftrag des Autors: „H112 Überbestimmung“. Vorab festgelegt, noch keine Prüfdaten. Der Companion liest β_sym² zweimal ab: als |U_e2|² = sin²θ₁₂ cos²θ₁₃ (H9) und als Ω_M (H96). H112 verlangt nur, dass beide Messungen dieselbe Zahl zeigen (|z| ≥ 3 widerlegt), gleich welche; der Wert 0,30185 aus der Zählregel (OP1) geht nicht ein. Fallen H9 oder H96, H112 aber nicht, ist die Zählregel belastet, nicht die Gleichsetzung; fällt H112, fällt mindestens eine der beiden Lesarten. Prüfdaten wie H9 und H96, Frist 31.12.2029. Offen gesagt: schwacher Test (gemeinsames σ ≈ 0,007–0,009); TM1 und β_sym² trennt er nicht, die Hopf-Variante 1/3 schon. Heute (kein Test) in allen vier Paarungen verträglich. OP1 und OP4 offen. [Vorab-Notiz](../notes/research/predictions/Vorab_Notiz_H112_Ueberbestimmung_beta.md), Skript `k234_test_h112.py`.

### OP4: Bestandsaufnahme der Mischungs-Linie (17.11.2026)

Auftrag des Autors: „OP4 aufgreifen“. Keine Rechnung. Datenstand: NuFIT v6.1 (Daten November 2025) ist die neueste Version, JUNO zuletzt am 29.09.2026; die offenen Vorhersagen H9, H42, H46, H100 warten. Tabelle aller Mischungstests nach hergeleitet, angepasst, offen. Neu: H9 und H45/H46 hängen an β_sym bzw. η, also an der Zahl von OP1; die kommenden Neutrinodaten prüfen sie indirekt mit. OP4 offen. [Notiz](../notes/research/op4_status_audit_2026_11_17/README.md).

### Runde r29: Die Zählregel von M als eine Zahl (17.11.2026)

Die Arbeiten aus PR #167–#173 stehen jetzt als Runde v4.10.0-r29 im Companion (r29.1–r29.7, mit drei ausdrücklichen Rücknahmen). Keine neue Rechnung. Kern: Die Zählgleichung ist eine Moran-Gleichung, γ_L ist die Hausdorff-Dimension des M-Fraktals und zugleich Frequenzverhältnis, cosh 2η und 1/b_M; die Registerbreite ist eine Beobachtergröße; OP1 ist die Frage nach β_sym. OP1–OP5 offen. [Runde](../notes/research/v4_10_0_r29/README.md).

### OP1: Beide Lesarten der Registerbreite getestet (17.11.2026)

Auftrag des Autors: „teste beides“. Erkundung, nicht blind. Gegen die Bestandsaussagen gehalten: Die Beobachterlesart (B), φ = sech 2η, gibt alle Definitionen des Registers wieder (R mit E ∥ B bei φ = 1, P als Nullfeld bei 0, M und T bei 0,5363, getrennt durch das Vorzeichen von Re s). Die Helizitätslesart (H) widerspricht der Definition von R (dasselbe reelle Feld läge bei 0, in der Lage von P). **Folge:** Die Frequenzkette der Notizen zu Flusslinien, Auslesefrequenz und Spannung zu P gilt nur unter (H) und ist dort als bedingt vermerkt; Moran-Lesart und Dimensionsleiter sind unberührt. Unter (B) ist OP1 die Frage, warum der Beobachter M sich mit β_sym = 0,5494 relativ zum Ruheframe des Feldes bewegt; neun vorab festgelegte Horizontgeschwindigkeiten treffen nicht (nächste 1/√3, 5,1 %). OP1 offen. [Notiz](../notes/research/op1_two_readings_2026_11_17/README.md).

### OP1: Rückwärtssuche und eine offene Voraussetzung (17.11.2026)

Stand nach PR #167–#172 als Rückwärtssuche: sechs notwendige Bedingungen (Flächenauslesung, reine Stränge mit unbekanntem Port, Breite ≠ 0, Frequenz γ_L · ln 2 · T_H ohne Schwarzschild-Ruhequelle, kein Boost aus T, Gleichgewichtshorizont liest wie P) und die ausgeschlossenen Wege. **Offene Voraussetzung:** Die Registerbreite b von Konvention F lässt zwei Lesarten zu, beide mit Wert 1/γ_L: (H) Helizitätsbreite entlang der Port-Achse, Eigenschaft des Feldzustands, verlangt eine Frequenz; (B) Beobachterlesart r = |s|/(2u), Eigenschaft des Beobachters (Rapidität η vom flussfreien Profil), keine Frequenz nötig, dafür die alte Frage nach β_sym. Welche gemeint ist, legt der Autor fest. OP1 offen. [Notiz](../notes/research/op1_backward_search_2026_11_17/README.md).

### OP1: Eine Zahl in sechs Gestalten (17.11.2026)

Auftrag des Autors („weiter“). Zusammenstellung, nicht blind. γ_L = 1,864699765 ist zugleich das Verhältnis der Zählparameter γ_M/γ_T (Definition), die Hausdorff-Dimension des M-Fraktals (Satz), das Verhältnis der Bohr-Frequenzen ω_M/ω_T (Identität), cosh 2η mit β_sym = tanh η (Definition), der Kehrwert der Registerbreite 1/b_M (Konvention F) und der Lorentz-Faktor zweier flussentgegengesetzter Beobachter (r11.5(b), Lesart).

**Frequenz von M (Lesart):** Das Bit-Quant von T (ln 2 · T_H), gesehen von einem Beobachter mit Rapidität 2η, hat die Energie γ_L · ln 2 · T_H = ω_M. Die Frequenz von M ist danach keine Ruhefrequenz des Horizonts, sondern die geboostete Bit-Frequenz von T; deshalb fand die Suche unter Schwarzschild-Ruhefrequenzen nichts. **Nachtrag (Paar geprüft):** Das Paar ist (M, M̄), nicht (M, T). Ein Boost erhält s = (E + iB)²; der T-Frame (J_B-Bild) verlangt s ↦ −s̄ (Materie → Tachyon) und liegt um iπ/2 verschoben. Das Beispiel aus r11.5(b) sah nur wie T aus, weil die T-Abbildung auf Feldern mit E·B = 0 eine Drehung um π ist. γ_L ist der Lorentz-Faktor von M und M̄ und das Energiedichteverhältnis M/R. Die Boost-Lesart der Frequenz von M ist zurückgenommen; die Frage nach der Frequenz ist wieder offen. OP1 offen. [Notiz](../notes/research/op1_one_number_2026_11_17/README.md).

### OP1: Die Zählgleichung als Moran-Gleichung (17.11.2026)

Frage des Autors: Gibt es eine geometrische Struktur, die das Problem von selbst löst? Erkundung, nicht blind.

- **Exakt:** In Einheiten des T-Quants ist die Zählgleichung Σ g(j) r_j^D = 1 mit r_j = 2^{−a(j)/a(½)}, die Moran-Gleichung eines selbstähnlichen Fraktals. Die Frame-Faktoren sind Hausdorff-Dimensionen: T 1 (Strecke), M 1,8647 = γ_L, P 2,1515; die Breite von M ist b_M = 1/D_M. Mit linearem Spektrum ist M das Sierpinski-Dreieck (log₂ 3).
- **Fläche:** Das M-Fraktal liegt überlappungsfrei in der Ebene (explizite Anordnung). Die volle SU(2)-Zählung (P) kann auf keiner Fläche liegen (Σ r² = 1,199 > 1). Im Regelraum von H98 schließt die Ebenenbedingung genau diese eine Regel aus; M hat unter den übrigen die größte Dimension.
- **Prinzip (Lesart, nachträglich):** 2 ist die größte ganze Kopienzahl je SU(2)-Skala, die auf eine Fläche passt (3 gibt D = 2,27). „Der Horizont trägt das reichste selbstähnliche Gebilde mit ganzer Kopienzahl, das auf die Fläche passt“ legt die Regel von M, γ_L und b_M ohne freien Parameter fest.

Grenzen: nicht blind, Prinzip nachträglich gewählt, Literatur (Moran, Mauldin–Urbański, Moon–Moser) aus Vorwissen. OP1 offen. **Nachtrag Dimensionsleiter:** Im Regelraum von H98 ist die reichste Regel, die in ℝ^d passt, für d = 1 die von T (zwei Hälften füllen die Strecke), für d = 2 die von M, für d = 3 die von P. Die Frames sind die reichsten Auslesungen auf Linie, Fläche und Raum; T ⊆ M ⊆ P wird zu 1 ⊂ 2 ⊂ 3. Nur im Regelraum S; nicht blind. Ein blinder Test folgt aus der Moran-Lesart allein nicht. **Spannung zu P aufgelöst:** Mit Register b = 0 (statisches Feld, Lage von P) passt keine Registerzählung auf eine Fläche (Σ N r² = 1,199); auf eine Fläche passt sie erst ab b > b_c ≈ 0,25–0,35, und eine solche Breite gibt es nur mit Frequenz. Kette: Flächenauslesung ⇒ b > b_c ⇒ Frequenz ⇒ nicht statisch. Der statische Horizont liest wie P (Raumstufe), M ist die Flächenstufe mit zeitharmonischer Auslesung; die Regel von M entspricht reinen Strängen mit unbekanntem Port, nicht dem M-Register. [Notiz](../notes/research/op1_moran_geometry_2026_11_17/README.md).

### Sichtung verworfener Ideen und Vergleich mit anderen TOE-Versuchen (17.11.2026)

Aufträge des Autors. Erkundung, nicht blind.

**Verworfene Ideen:** 35 widerlegte Tests, zurückgezogene Bedingungen und I1–I4 gegen zehn später berichtigte Grundannahmen gehalten. Echter Kandidat ist nur **H6, Kriterium C**: TM1 folgt, wenn die Gruppe aus Triole und Spiegelung die vierelementige Vorzeichen-Symmetrie enthält; damals fehlte ein modellinterner Grund, seit 16.11. hat der Bestand die Kleinsche Gruppe der Frame-Abbildungen (mit dem Dreierzyklus A₄, mit Spiegelung S₄, Ordnung 24). Ob beide dieselbe Gruppe sind, ist offen und prüfbar. Nachgerechnet und weiter widerlegt: H13 (mit β_sym z = −4,9), H73 (Tachyon-Frame |w + 1| = 0,104). H61–H63 sind offen statt verneint (Testannahme), P2 verdient eine Neufassung als Frequenzbedingung. [Notiz](../notes/research/review_discarded_ideas_2026_11_17/README.md). **Nachtrag:** Der Kandidat H6 trägt nicht. Die Vorzeichen-Symmetrie ist die Kleinsche Gruppe im Torus von Stab(e₇) = SU(3); sie hält span(1, e₇) fest (dort wirken die Frame-Abbildungen) und vertauscht mit der Familien-su(2). Es bleibt eine Parallele (A₄/S₄ auf zwei verschiedenen Räumen), keine Gleichsetzung; Kriterium C bleibt ohne Grund. Keine H-Nummer (analytisch vorher entschieden). [Notiz](../notes/research/op4_h6_criterion_c_2026_11_17/README.md).

**Andere TOE-Versuche:** Kaluza–Klein, Supergravitation, GUTs, Strings, LQG, selbstduale Variablen, Twistoren, E8, Divisionsalgebren, Connes, Koide-Herleitungen hängen an vier Stellen: Chiralität/drei Generationen, Zustandsauswahl, freier Gravitationsparameter, Realität gegen Selbstdualität. Lesart: Drei davon sind dieselbe Geometrie, die Kugel der komplexen Strukturen (reell am Äquator, selbstdual an den Polen). Der Companion nennt die Breite ausdrücklich: Frame M bei b = 1/γ_L. OP1 ist in dieser Sprache die Frage, warum die Auslesung dort liegt. Kein Beweis, kein OP geschlossen. [Notiz](../notes/research/toe_comparison_2026_11_17/README.md).

### OP1: Mit welcher Frequenz liest M aus? (17.11.2026)

Auftrag des Autors („weiter“). Erkundung, nicht blind. Literatur: Dreyer (Quasinormal-Frequenz ln 3/(8πM), Flächenquant 4 ln 3), Corichi, Polychronakos (äquidistantes Spektrum), Frodden–Geiller–Noui–Perez (γ = ±i gibt S = A/4; im Bild von r17.4 die Pole, also die Ports).

- **Befund:** Die Gewicht-2-Regel von M mit linearem Flächenspektrum gibt γ = ln 3/π, und ihr kleinster Schritt (Δj = ½) hat genau die Fläche 4 ln 3, Dreyers Quasinormal-Quant. Die Bohr-Frequenz dieses Schritts ist die Quasinormal-Frequenz; Bekenstein–Hawking gilt zugleich, ohne SO(3) und ohne j_min = 1. In den gelesenen Arbeiten steht diese Kombination nicht.
- **Mit dem Spektrum √(j(j+1)) des Bestands** passt keine Regel (M 5,17; P 5,97). T trifft in beiden Spektren 4 ln 2 (Bekensteins Bit).
- **Preis:** Linear wird γ_L = log₂ 3 = 1,585 und Ω_M = 0,226 statt 0,302; die Datenpaarung von H98 fällt. Gabel: Quasinormal-Frequenz ⇒ lineares Spektrum ⇒ H98 fällt; √(j(j+1)) ⇒ M ohne Quasinormal-Frequenz.

**Nachtrag (Gabel spektrumfrei):** T hat in jedem Spektrum das kleinste Quant 4 ln 2; das Verhältnis der Auslesefrequenzen ist ω_M/ω_T = γ_L. „M liest mit der Quasinormal-Frequenz“ ist daher gleichwertig mit γ_L = log₂ 3, für jedes Spektrum, solange T nach ABK zählt. Umgekehrt legt die Datenpaarung (γ_L = 1,8647) die Auslesefrequenz von M auf 1,2925 · T_H fest, ohne bekannte Quelle. **Quellensuche:** 16 vorab festgelegte Frequenzen (Quasinormalmoden asymptotisch und Grundtöne, Bekenstein-Bit, Photonring, Planck-Maxima, Maggiore, 2η) – 0 Treffer; nächster 2η = 1,2351 (4,4 %). Eine Quelle für 1,2925 wäre gleichwertig mit einer Herleitung von γ_L. OP1 offen. [Notiz](../notes/research/op1_readout_frequency_2026_11_17/README.md).

### OP1: Querungen oder Flusslinien? (17.11.2026)

Auftrag des Autors („weiter“). Erkundung, nicht blind. Literatur: Am isolierten Horizont gilt T(l, l) = 0, also φ₀ = 0; es quert keine Strahlung (Eder–Sahlmann, arXiv:1801.00747). Maxwell-Punktierungen sind dort Flusslinien mit elektrischer und magnetischer Ladung, keine Querungen. Eine Lesart der U(1)-Zählung als Zählung masseloser Helizitäten wurde nicht gefunden.

- Flusslinien sind reelle Felder und liegen auf der χ-Kugel auf dem Äquator, also in der Lage von P (Helizität 0, r16.3(c)); die Dualität dreht dort nur den Ladungswinkel. Die Ports (Pole) und die Breite von M erreichen nur komplexe, zeitharmonische Felder.
- Folge: (S1′) als masselose Querung passt nicht zum isolierten Horizont, an dem DL und ABK zählen. Lesart (nicht hergeleitet): Ein Horizont im Gleichgewicht trägt Punktierungen in der Lage von P und zählt 2j + 1 (0,274), wie die SU(2)-Behandlung; die Gewicht-2-Zählung von M bliebe einem nicht isolierten Horizont vorbehalten. Für H102 ist das eine Warnung, kein Befund.

Grenze: LQG-Stränge sind gravitative Flusslinien; die χ-Lage ist nur für das Maxwell-Feld erklärt. **Nachtrag (Entscheidung des Autors: Erkundung statt Test):** Auch reelle Weyl-Felder (Typ D, beliebiges Ψ₂) liegen bei P; eine Breite ungleich null, also M und die Ports, gibt es nur mit relativen Phasen, das heißt bei Frequenz ω > 0. Die Gewicht-2-Zählung von M gehört damit, wenn überhaupt, zu einer zeitharmonischen Auslesung, nicht zum statischen Horizont; gesucht ist die Frequenz, mit der M ausliest. Kein blinder Test möglich, H112 frei. OP1 offen. [Notiz](../notes/research/op1_flux_lines_2026_11_17/README.md).

### Runde r28: Stand von Restbiegung und Zählregel (17.11.2026)

Die Tests und Erkundungen vom 16. und 17.11. (H106–H111, OP3-Diagnose, H102-Grunddaten, U1, (S1), Korrekturterm, Topologie, HC je Frame, Register-Entropie) stehen jetzt als Runde v4.10.0-r28 im Companion (r28.1–r28.7), als Vorbereitung für v5.2.0. Keine neue Rechnung. Kern: Die Phase ist im Träger starr; der bewachte Kern entgeht dem über die Verbindung, seine Größe kommt nur aus der Zählregel von M; H102 prüft Kernlesart, U(1)-Zählung und Flächenspektrum gemeinsam. OP1 und OP3 offen. [Runde](../notes/research/v4_10_0_r28/README.md).

### OP1: Zählung aus der Register-Entropie (17.11.2026)

Auftrag des Autors. Erkundung, nicht blind. Modell: Eine Punktierung mit Spin j ist ein Bündel aus 2j Strängen, jeder im Registerzustand seines Frames (Konvention F).

- **P:** Der Photonpunkt ist maximal gemischt; das Bündel verteilt sich gleichmäßig auf alle 2j + 1 Zustände, also γ_P = 0,274067. Die dritte Zählart folgt damit aus dem Register von P.
- **R:** reiner Zustand, ein Zustand je Spin.
- **M:** Das Register von M gibt eine vom Spin abhängige Zahl (gegen 2,40 bzw. 1,865), nicht die konstante 2 der Regel. Die Regel von M entspricht stattdessen reinen Strängen mit unbekanntem Port (ein Bit je Punktierung), also der Zählung reiner R-Zustände mit unbekanntem Vorzeichen.

Ergebnis: Die Entropie erklärt die Enden des reellen Asts (R und P), nicht M. OP1 offen. [Notiz](../notes/research/op1_entropy_count_2026_11_17/README.md).

### OP1: Verwischte HC-Auslesung und Gegen-HC (16.11.2026)

Zwei Ideen des Autors: Der Materie-Frame liest mehr aus, verwischt aber heimlich; und zum HC gehört beim Wechsel oder Vergleich ein Gegen-HC, der ihn beim Messen rückgängig macht. Erkundung, analytisch.

- **Verwischen:** Die HC-Maske (m = ±j längs einer Achse), über alle Achsen gemittelt, ist voll drehinvariant und nimmt jeden Zustand des Spins j mit Wahrscheinlichkeit 2/(2j+1) an. Ihr Zählgewicht bleibt 2 je Spin, also γ = 0,2375 ohne Eichfixierung. Preis: gezählt wird die Spur einer unscharfen Auslesung, keine Zustandszahl (die SU(2)-Literatur zählt Zustände und kommt auf 0,274).
- **Unschärfe:** Der HC wählt genau die unschärfeminimalen Zustände (r63.2). Ein Gegen-HC als Komplement (Partner-Port) holt den Rest dazu und gibt 0,274; ein Gegen-HC als Verwischen der Achse behält 0,2375.
- **Herkunft des Verwischens:** nicht aus dem Vergleich M ↔ T (gemeinsame Port-Achse nach Konvention F); möglich aus der Horizontgeometrie, weil die Normale über den Horizont jede Richtung genau einmal annimmt (ABK, Feld vom Grad 1). Nicht geprüft.

OP1 offen. [Notiz](../notes/research/op1_hc_blur_2026_11_16/README.md).

**HC je Frame und dritte Zählart (Nachtrag):** Bisher trägt P keine Zählung (seit r63); die dritte Zählart (alle 2j + 1, SU(2), γ = 0,274) ist ungenutzt. Vorschlag: ein eigener HC je Frame. T: nur j = ½ (0,1274); M: Extremzustände längs der Port-Achse (0,2375); P: keine Auswahl, weil am Photonpunkt beide Ports gleich sind (F2), also alle 2j + 1 Zustände (0,2741). Die Masken sind geschachtelt (T ⊆ M ⊆ P); verwischt unterscheiden sie sich nur durch eine Annahme je Spin (1, 2/(2j+1), nur j = ½). Spannung: In Konvention F liegt P zwischen M und T, in der Zählung außen. Setzung, kein Datenvergleich.

**Lage von P (Nachtrag, 17.11.):** Die Spannung ist ein Effekt der Koordinate x. In Rapiditäten (x = tanh²η) liegt M bei η, T beim Tachyon-Boden η + iπ/2 (1/x), und beide Äste enden für η → ∞ bei P. P ist also der gemeinsame Endpunkt im Unendlichen, nicht die Mitte; von R aus liegt P außen, wie in der Zählung. Auf dem reellen Ast R → M → P wächst die Zählung mit der Register-Entropie (0 / 0,78 / 1 bit). T hat dieselbe Entropie wie M und bildet einen eigenen, imaginär verschobenen Ast. Restspannung: Ein Grenzwert von Masken mit Rang 2 erreicht nie 2j + 1; der HC von P muss ein eigener sein (aus F2), kein Grenzwert.

### OP3: Das Kern-Bild topologisch (16.11.2026)

Auftrag des Autors: topologische Analyse. Erkundung, analytisch.

- **Grenze:** Topologie legt ganze Zahlen und Symmetrieanteile fest (Chern-Zahl 1, Oktant = 2π/8), keine stetigen Werte. Die Zielphase 2/3 ist kein rationaler Teil von 2π; ΔΦ = γ_M/2 muss also von außen kommen (OP1).
- **Genau ein Kern** ist topologisch die einzige starre Biegung (n Kerne geben n − 1 freie Holonomien).
- **Neu:** Als Symmetrie der Verbindung verlangt die Umkehrwalze Θ = iσ_y K eine antipodensymmetrische Flussdichte, F(−n) = F(n). Dann ist ein flussfreier Kern bei der Zyklusachse nur mit einem zweiten bei der Gegenachse verträglich; Fall A (Fluss sammelt sich am Gegenpol) widerspricht der Symmetrie. Das Kernpaar ist im Quotienten ℝP² wieder eine einzige Punktierung. Seine Phase ist nicht ausgewertet (nur mit Vorab-Notiz).
- **Neu:** Nach Borsuk–Ulam gibt es über der Antipodenabbildung keine Struktur mit Θ² = −1 auf dem trivialen Bündel. Eine fermionische Umkehrwalze erzwingt Fluss, also eine nichtverschwindende Phase; ihren Wert legt sie nicht fest.

[Notiz](../notes/research/op3_topology_core_2026_11_16/README.md).

**Mehrere Umkehrwalzen (Nachtrag, Frage des Autors, Abgleich mit den Kryptologie-Teilen):** Der Bestand hat schon mehrere: C = PT (Rundweg, zentral), J_B (Reflektor) und ihre Rotor-Konjugate R_α⁻¹J_B R_α (Enigma-Muster aus r02.5; bei α = π/4 genau T). Auf der Generationskugel ist C die Identität, J_B und die Konjugate sind Halbdrehungen um Achsen der Äquatorebene. Genau eine Walzenstellung, α = π/8, tauscht Kern und Gegenpol (und den Oktanten mit dem gegenüberliegenden). Auch sie verlangt als Symmetrie ein Kernpaar. Fixpunktfrei auf χ ist keine Umkehrwalze des Bestands; die Antipodenabbildung Θ wäre eine zusätzliche. Alle Walzenstellungen zugleich können keine Symmetrie sein; wie bei der Enigma wirkt jeweils eine, und sie wechselt (Lesart).

**Wechselnde Walze (Nachtrag):** Im Kick-Raster des Bestands (Triole ∪ J_B(Triole), sechs Kicks je Schlag, r14) haben die wirksamen Umkehrwalzen drei Achsen (90°, 150°, 30°), und zwei aufeinanderfolgende ergeben die Drehung um 120° um die Helizitätsachse, also den Drittelzyklus von r16.9: Zwei Reflexionen setzen einen Generationsschritt zusammen. Die Walze, die Kern und Gegenpol tauscht (α = π/8), liegt dagegen im Viertelraster (r14.1(b), Faktor ½), das die Zyklusachse nur über Oktantenmitten führt (Grundschritt 90°). Kern-Bild und Generationszyklus gehören damit zu zwei verschiedenen Walzenrastern (Lesart).

**Zwei Raster verglichen (Nachtrag):** Das Viertelraster erzeugt eine Diedergruppe der Ordnung 8, liegt ganz in der Symmetrie des Oktanten und enthält alle Frame-Abbildungen (die Kleinsche Vierergruppe der HS(8)-Kopien). Das Triolenraster erzeugt eine der Ordnung 6, liegt nicht in der Oktantensymmetrie und enthält von den Frame-Abbildungen nur J_B. Gemeinsam sind nur 1 und J_B. Die Dreierachse des Generationszyklus (Helizitätsachse) und die Achse des Frame-Oktanten (1, 1, 1) stehen genau im magischen Winkel 54,74°. Es gibt also zwei Oktanten, beide mit Phase π/4; eine Biegung entstünde erst aus einer Verbindung beider Bilder. Eine solche Konstruktion wird nur mit Vorab-Notiz gerechnet.

**H111 (16.11.):** Die Verbindung beider Oktanten über eine Kreuz-Gram (Generationen aus dem Zeitzyklus, Auslesung über die Frame-Eigenzustände) ist widerlegt: 4 Versuche, kein Treffer. Nachträglich erkannt: Beide Familien liegen in ℂ², die Kreuz-Gram hat Rang 2, ein √m ist immer null; die Konstruktion bleibt auf dem Rand. Eine biegende Verbindung muss aus ℂ² hinausführen (Spin 1, S). [Ergebnis](../notes/research/predictions/Ergebnis_H111_Zeitoktant_durch_Frames.md).

### OP3: Methoden-Notiz zu einem zeitabhängigen Korrekturterm (16.11.2026)

Idee des Autors: einen von der Zeit abhängigen Korrekturterm einfügen, der die Werte in die richtige Richtung biegt, und rückwärts untersuchen, wie er sich in jedem Schritt ändern müsste. Vor jeder Rechnung festgelegt: System (Basis s₊, w, s̄₋; freie Entwicklung nach r16.8; eine Periode), zwei Startzustände (Spin-1-Dreieck, flacher Oktant), Ziel K = 2/3 und φ = 0,666674 mit Spielraum, feste Generatoren (Dipol, Quadrupol; getrennt dissipativ), Auswahlprinzip kleinster Eingriff, Robustheitsvarianten, vier Formmerkmale (Richtung, Charakter, Zeitverlauf, Integral) und eine Liste erwarteter Artefakte. Vorab festgehalten: K und φ hängen nur von den Populationen ab. Ein Befund zählt erst, wenn er stabil ist und ein Übertragungstest mit eigener H-Nummer (Neutrinos, Laufen bis M_Z) ihn bestätigt. Erkundung, nicht blind. [Methoden-Notiz](../notes/research/op3_correction_term_2026_11_16/Methoden_Notiz.md).

**Erste Rechnung (16.11.):** Alle 16 Läufe erreichen das Ziel. Kein Befund nach den vorab festgelegten Kriterien: Die Richtung (Dipol gegen Quadrupol) und die dissipative Mischung (91 % J₊, 9 % J₋²) sind über die Varianten nicht stabil, der Zeitverlauf zeigt nur die benannten Artefakte (Resonanz, Geodätenform), und keine Pulsfläche trifft eine Konstante (S2: 0,123 gegen γ_M/2 = 0,1188). Der minimale Eingriff folgt der Tangente des Koide-Kreises. Die Läufe mit τ = 3π sind nicht konvergiert; eine Wiederholung steht aus. [Ergebnis](../notes/research/op3_correction_term_2026_11_16/README.md).

**Nachlauf (16.11.):** Mit Startfeld nahe null konvergiert auch τ = 3π. Weiterhin kein Befund. Die über fast alle Varianten gleiche dissipative Mischung (91 % J₊, 9 % J₋²) ist analytisch durch die Tangente des Koide-Kreises festgelegt. Ergebnis: In der Darstellung auf S hängen K und φ nur an den Populationen, und kein natives Element verschiebt sie; jeder Korrekturterm ist dort fremd und sein minimaler Verlauf reine Geometrie. Vorschlag: denselben Ansatz mit einer zeitabhängigen Verbindung (Fluss, wie beim bewachten Kern) statt eines Hamiltonterms.

**Methoden-Notiz 2 (16.11.):** Derselbe Ansatz mit zeitabhängiger Verbindung: Auf der Generationskugel bleiben die drei Auslesezustände fest (K = 2/3 exakt), und nur der Berry-Fluss durch das Oktantendreieck wird umverteilt (Gesamtfluss 2π fest, Kontinuitätsgleichung). Gesucht ist der sparsamste Fluss-Strom, der 0,1187 aus dem Dreieck bringt; verglichen mit der Kern-Konfiguration von H102 (flussfreie Kappe, Fluss am Gegenpol) und mit gleichmäßiger Verteilung. Vorab genannte Erwartung: Lokaler Transport schiebt Fluss am Rand hinaus und bildet keinen Kern; bestätigt sich das, ist es ein Ausschluss für eine lokale Herkunft des Kerns. [Methoden-Notiz 2](../notes/research/op3_correction_term_2026_11_16/Methoden_Notiz_Verbindung.md).

**Ergebnis (16.11.):** Der sparsamste lokale Fluss leert einen flussfreien Saum entlang der drei Kanten des Dreiecks (Breite gegen gut 3°), keinen Kern in der Mitte. Die Kern-Konfiguration von H102 kostet mindestens das 270-fache, mit Fluss am Gegenpol etwa doppelt so viel wie bei gleichmäßiger Verteilung. Ausschluss: Ein lokaler, sparsamer Fluss erzeugt den Kern nicht. Erzwingen würde ihn ein undurchlässiger Rand des Dreiecks mit Abfluss nur über eine Punktierung (Lesart „removed“), nicht gerechnet. [Ergebnis](../notes/research/op3_correction_term_2026_11_16/README.md).

**Undurchlässiger Rand (16.11.):** Ein Grund im Bestand ist nicht gefunden. Die Kanten sind Spiegelkreise, aber der Berry-Fluss ist pseudoskalar (die Bargmann-Phase wechselt unter Konjugation das Vorzeichen), also erzwingt die Spiegelung keinen verschwindenden Normalstrom. Setzt man den Rand undurchlässig mit einer Punktierung, wird der Abfluss eine flussfreie Scheibe vom Raumwinkel 2ΔΦ mit freier Lage (19,5° um die Mitte), also genau die Struktur von H102. Die Größe ist dabei die Zielbedingung, kein Ergebnis; offen bleiben „genau ein Kern“ und ΔΦ = γ_M/2 (OP1).

### OP1: Einheitliche Flussauslesung in R – Vorprüfung statt Test (16.11.2026)

Geplant war ein Test: eine Auslesung im Bezugsframe R (dein ursprünglicher „Photon-Frame“), M bei Rapidität η, T bei −η + iπ/2. Die Vorprüfung zeigt, dass der Ausgang feststeht: Sind die Frame-Abbildungen invertierbar und sektorerhaltend, hat der Effekt in jedem Spin denselben Rang wie die Maske; M und T zählen dann gleich (Form von r10.4(c), nachgerechnet bis j = 5). Keine H-Nummer. Offen bleiben zwei Auswege: verschiedene Objekte (Flusslinien gegen Querungen, r24.4) oder sektormischende Boosts wie in Spinschaum-Modellen (K = γL), den Ort, den r10.3 nennt; Literatur dazu nicht geprüft. [Notiz](../notes/research/op1_r_readout_precheck_2026_11_16/README.md).

**Nachtrag Literatur (EPRL arXiv:0711.0146, Bianchi arXiv:1204.5122):** Lorentz-Boosts mischen in γ-einfachen Darstellungen die SU(2)-Spins (K = γL gilt nur schwach), Ausweg 2 ist also formal offen. Bianchis Quanten-Rindler-Horizont (Facetten |j, +j⟩ längs der Normalen) gibt aber Unruh-Temperatur unabhängig von j und γ und S = A/4 für jedes γ: Der Boost-Teil liefert keinen frame-abhängigen Flächenquant, und γ wird durch die Entropie nicht festgelegt. γ_M = 0,2375 ist eine Eigenschaft der mikrokanonischen Flächen-Ensemble-Zählung. Dazu eine neue Grunddaten-Abhängigkeit von H102: Mit dem Flächenspektrum j bzw. j + ½ statt √(j(j+1)) gäbe die Beziehung 0,6105 bzw. 0,6751.

### OP1: Setzung (S1) geprüft – masselose Querungen statt „derselben SU(2)“ (16.11.2026)

Auftrag des Autors: (S1) prüfen. Erkundung, nicht blind.

- **(S1)/(A) als Gleichheit der Gruppen ist nicht haltbar.** Die räumliche Drehgruppe, deren Casimir die Fläche einer Punktierung gibt, lässt s₊ und
  s₋ fest (nachgerechnet); χ ist ihr Singulett. Die Frame-Abbildungen wirken in einer inneren SU(2) des Dubletts.
- **Natürliche Verriegelung (S1′): Stränge sind masselose Quanten, die den Horizont entlang der Normalen queren.** Dann ist die Helizität die
  Spinkomponente längs der Normalen (U1, Pol von χ, Port), und die kleine Gruppe masseloser Teilchen lässt je Spin nur ±j zu (U2). Das ergibt die
  DL-Zählung ohne weitere Wahl; massive Punktierungen gäben 2j + 1 (Ghosh–Mitra).
- **Preis:** Unter (S1′) lassen R, T und J_B die Spinkomponente längs der Normalen fest (T und J_B kehren Helizität und Ausbreitungsrichtung zugleich
  um). Annahme (A) fällt damit, und mit ihr die r17.3-Begründung der T-Regel; diese ruht dann allein auf r24.4 (Querungen). Masselose Stränge sind
  außerdem Nullfelder ohne Punkt auf der χ-Kugel (r16.3(a)).

OP1 steht damit an der Frage, ob die Punktierungs-Stränge masselos sind und normal queren. Literatur dazu nicht geprüft.

**Nachtrag Literatur (16.11.):** In ABK ist die U(1)-Achse die Horizontnormale (internes Feld r vom Grad 1; m = Spin längs r). Nach Mitra (arXiv:0705.3741) folgt j = |m| (U2) aus der Entropie, sobald nur die Horizontzustände gezählt werden; die Zählregel des Frames M verkürzt sich damit auf U1 („M zählt nur Horizontzustände“). Ghosh–Noui–Perez (arXiv:1309.4563): Die Statistik der Punktierungen lässt sich aus der Entropie nicht entscheiden, wie r24.1 für (S2). Eine Lesart der U(1)-Zählung als Zählung masseloser Helizitäten wurde in den gesichteten Arbeiten nicht gefunden. OP1 offen; H98, H102
unverändert. [Notiz](../notes/research/op1_s1_check_2026_11_16/README.md).

### OP1: Bedingung U1 geprüft – die native Achse ist die Helizitätsachse (16.11.2026)

Auftrag des Autors: U1 prüfen. Erkundung, nicht blind. **Berichtigung vorweg:** Dass γ_M der U(1)-Wert ist und die Literatur SU(2) (0,274)
bevorzugt, steht schon in v4.9.0-r68.3/r68.4; die vorige Notiz hatte das nicht als Vorwissen geführt.

- **Was U1 genau verlangt** (QAM-Notiz zu den Zählmasken): eine ausgezeichnete Achse u an jeder Punktierung. Dann ist die M-Maske
  1{J² − J_u² − |J_u| = 0} mit Rang 2 je Spin, und ihre Spur gibt die DL-Gleichung (0,237533); ohne Achse kommt Ghosh–Mitra (0,274) heraus.
- **Der Bestand hat diese Achse nativ.** Die Dualitätsdrehung z ↦ e^{ia}z dreht χ um die Helizitätsachse (nachgerechnet); die Tachyon-Abbildung R
  ist ihr Element bei a = π/2. Die Pole sind die Ports (Eigenzustände von iL_e7, r16.2(b)), und Konvention F definiert den Frame M über den
  Kompensator-Port. U1 lautet also: M liest die Helizitätsladung eines Strangbündels.
- **Offen bleibt (S1):** dass der Spin einer Horizont-Punktierung das χ-Qubit eines Strangs ist, und damit die Frage, ob die Horizontnormale (die
  in der Literatur die U(1) festlegt) die Helizitätsachse ist. Dualität ist außerdem nur für das freie Feld eine Symmetrie.

Kette jetzt: Phase ← Kern γ_M ← DL-Zählung M ← U1 (Helizitätsachse, nativ) + U2 (Extremdublett, Lesart) ← (S1). OP1 offen; H102 unverändert.
[Notiz](../notes/research/op1_u1_check_2026_11_16/README.md).

### OP1/OP3: Grunddaten von H102 und die Zählregel des Frames M (16.11.2026)

Auftrag des Autors: prüfen, ob H102 von falschen Grunddaten ausgeht, und die Zählregel angehen. Erkundung, nicht blind.

- **Messdaten in Ordnung.** H102 rechnet mit PDG 2024 (m_τ = 1776,93 ± 0,09 MeV); die Listings 2026 geben denselben Wert. Spannung +2,3σ;
  Belle II 2023 allein (1777,09 ± 0,14) läge bei +0,3σ. Entschieden wird wie festgelegt mit der ersten PDG-Ausgabe nach dem 13.11.2026.
- **Kritisch ist γ_M.** Die Zählregel des Frames M ist genau die U(1)-Zählung von Domagala–Lewandowski/Meissner (nur m = ±j, γ = 0,237533). Die
  neuere Literatur (Übersicht Barbero–Pranzetti 2022) bevorzugt für Horizonte die SU(2)-Zählung (Engle–Noui–Perez) bzw. Ghosh–Mitra mit γ = 0,274;
  die U(1)-Randbedingungen gelten dort als leichte Überzählung. Mit 0,274 gäbe die H102-Beziehung φ = 0,648 und m_τ ≈ 1868 MeV, und der
  Frame-Faktor γ_L wäre 2,1515 statt 1,8647. H102, γ_L sowie H15, H46 und H96 stehen also auf der U(1)-Zählung.
- **Die Zählregel zerlegt.** DL für M folgt aus zwei Bedingungen: U1, der Materie-Frame liest an einer Punktierung nur eine U(1)-Ladung (Vermutung:
  J = L_e7 wählt sie aus); U2, jede Ladung mit kleinster Fläche, j = |m| (Lesart: Extremdublett der Port-Auslesung, r24.2). Das Gewicht 2 ist dann
  die Zahl der Extremzustände, kein Statistik-Ansatz. Offen ist U1; das ist die bisher genaueste Fassung von OP1.

[Notiz](../notes/research/op1_counting_rule_data_2026_11_16/README.md). OP1 und OP3 offen; H102 unverändert.

### OP3: Auswahlgesetz – Berichtigung zur Diagnose, Rückführung auf OP1 (16.11.2026)

Auftrag des Autors: das Auswahlgesetz für den Feldzustand angehen. Die Vorwissen-Suche fand den bewachten Kern (r14.5–r14.7) und die offene
Vorhersage H102, die die Diagnose übersehen hatte. **Berichtigt:** Die Phase 2/3 hat eine geometrische Lesart, $\varphi=\pi/4-\gamma_M/2$
(Oktant minus eine flussfreie Kappe vom Raumwinkel $\gamma_M$, Abweichung $3{,}3\cdot10^{-5}$). Der Kern ändert nicht die Zustände, sondern die
Verbindung auf der Generationskugel; der verdrängte Fluss sitzt am Gegenpol (Umkehrwalze). So entgeht er der Starrheit mit genau einer Zahl.

Die Kette lautet: Phase ← Kern ($\Omega$) ← Flächenquant des Beobachter-Frames M ← Zählregel des Frames M ← OP1. Das Auswahlgesetz läuft damit
auf eine Frage hinaus: warum der Materie-Frame alle Spins mit Gewicht 2 zählt. H102 ($m_\tau=1777{,}134$ MeV, heute $+2{,}3\sigma$) bleibt
eingefroren und wird mit der nächsten PDG-Ausgabe entschieden. OP1 und OP3 offen.
[Nachtrag zur Diagnose](../notes/research/op3_chain_diagnosis_2026_11_16/README.md).

### OP3: Diagnose – woran die Biegung scheitert (16.11.2026)

Auftrag des Autors: die Logikkette zurückgehen und bei OP5 nachsehen. Erkundung, nicht blind.

- **Ziel und Gram-Lesart stimmen.** Jede positive Dreiergruppe hat die Brannen-Form; $K$ legt nur $|c|$ fest, $\delta$ ist eine zweite,
  unabhängige Zahl. Aus den Polmassen: $|G_{01}|^2=0{,}499991$, Bargmann-Phase 0,666689.
- **Zwei Zahlen, eine Geometrie.** In jeder reinen, generationssymmetrischen Konstruktion legt die Überlappung den Kegel und der Kegel die Phase
  fest. Kohärente Zustände mit Überlappung² ½ geben für Spin ½, 1, 3/2, 2 die Phasen 0,785, 0,679, 0,650, 0,637; 2/3 liegt zwischen Spin 1 und 3/2.
- **Der Zielzustand ist nicht kohärent.** In der Lesart von r16.9 verlangen $K=\varphi=2/3$ ein Kohärenzmaß 1,068 statt 1, also Rang zwei der
  Invariantenmatrix $S$ (r16.8), deren Größe für jedes Feld frei ist. Die fehlende Zahl ist eine Eigenschaft des Feldzustands, nicht des Trägers.
- **Gleiche Lücke wie OP5:** Auch dort lässt die Algebra eine Familie frei und wählt den Wert nicht aus (Zustandsauswahl); ein berechneter Umlauf
  (Quelle–Rückweg) fehlt. Folgerung: Weitere Träger-Varianten helfen OP3 nicht; Fortschritt hängt an der Dynamik.

Davor am selben Tag (Erkundungen, Ideen des Autors): Frame-Lesung der Hälften und der Generationen (H109 widerlegt); die vier Kopien von HS(8)
als Kleinsche Vierergruppe der Frame-Abbildungen mit Kopie 00 als Betrachter; Querdephasierung um die Zyklusachse mit $\kappa^2=0{,}880706$ als
Bedingung (H110 widerlegt, kein natives $\kappa$); C⊗H⊗O⊗S ist HS(10) mit Nullteilern. OP3 offen.

[Diagnose](../notes/research/op3_chain_diagnosis_2026_11_16/README.md) · [Betrachter](../notes/research/op3_frame_algebras_observer_2026_11_16/README.md) ·
[Sedenionen](../notes/research/op3_dixon_times_sedenions_2026_11_16/README.md) · [natives κ](../notes/research/op3_native_kappa_2026_11_16/README.md) ·
[H109](../notes/research/predictions/Ergebnis_H109_Generationsabhaengige_Frames.md) · [H110](../notes/research/predictions/Ergebnis_H110_Betrachter_HS7_Haelfte.md).

### OP3: Renormierung schließt den Rest nicht (16.11.2026)

Erkundung, nicht blind (die Richtung folgte schon aus H1, v4.8.0-r12); der zweite Weg des Autors nach H106–H108. Die Bargmann-Phase der Runden ist
dreimal die Koide-Phase δ von H1 (Polmassen 0,666674, Spin-1-Dreieck 0,679042).

| Massen | 3δ | gegen Polmassen |
|---|---|---|
| Polmassen | 0,666674 | 0 |
| laufend bei M_Z (H1) | 0,663370 | −0,0033 |
| Ein-Schleifen-QED bei m_τ / M_Z / 10⁹ MeV | 0,663406 / 0,663360 / 0,663247 | −0,0033 bis −0,0034 |
| Spin-1-Dreieck (Ziel) | 0,679042 | +0,0124 |

Die Renormierung verschiebt die Phase um einen fast festen Sprung **nach unten**, weg vom Spin-1-Dreieck, und um nur ein Viertel des Rests. Sie
schließt ihn nicht. Damit sind vier Wege geprüft (Singulett, verschachtelte Normierung, Verschränkung, Renormierung); der Rest 0,012376 bleibt
offen.

[Erkundung](../notes/research/op3_renormalisation_2026_11_16/README.md).

### OP3: Test H108, verschränkte Generationszustände (16.11.2026)

Auftrag des Autors nach H107: verschränkte Zustände prüfen. Vorab festgelegt (H108, 01a0f86): Jeder Spin-1-Zustand der zwei Kopien-Qubits ist
durch zwei Punkte auf der Kugel bestimmt (Majorana-Darstellung); gleiche Punkte geben den kohärenten, verschiedene einen verschränkten Zustand.
Generation k bekam den Punkt n_k und als zweiten einen natürlichen Punkt der Konstruktion (Nachbar n_{k+1}, Pole ±z, Gegenpunkt −n_k, Gegenpunkt
des Nachbarn).

**Widerlegt:** 10 Versuche, kein Treffer. Ein gemeinsamer Punkt am Pol der Zyklusachse macht das Dreieck wieder flach (Phase π/4, eine masselose
Generation), Gegenpunkte geben reelle Zustände (Phase 0), der Nachbarpunkt überdreht (0,176). Das unverschränkte kohärente Dreieck (0,679) bleibt
am nächsten an der Lepton-Phase.

**Einordnung:** Mit H106, H107 und H108 sind drei parameterfreie Familien aus der Kopienstruktur von HS(8) widerlegt. Nach der Regel zur Suchrichtung
ist der nächste Schritt der zweite Weg des Autors, die Renormierung (Polmassen gegen laufende Massen).

[Vorab-Notiz](../notes/research/predictions/Vorab_Notiz_H108_Verschraenkte_Generationen.md) · [Ergebnis](../notes/research/predictions/Ergebnis_H108_Verschraenkte_Generationen.md).

### OP3: Test H107, verschachtelte Normierung in HS(8) (16.11.2026)

Idee des Autors: HS(8) als ein HS(7) und zwei HS(6) verschachteln; ein HS(6) als Normierung, das HS(7) als Normierung der beiden HS(6), wobei
die Basiswahl entscheiden könnte. Vorab festgelegt (H107, 30a4a50; vor der Rechnung auf die volle Grammatik von HS(8) erweitert, 44cda89):
Das Singulettgewicht ist das Gewicht eines Knotens des Generationszustands, unnormiert oder in seiner HS(7)-Hälfte normiert; Basis ist die
Zyklusachse. Für die Aufzählung der Beziehungen gibt es jetzt die Hilfskonstruktion `tools/hs_partition.py` (Idee des Autors).

**Widerlegt:** 20 Versuche, kein Treffer auf 0,0002 rad. Am nächsten kommt das Gewicht eines mittleren HS(6) (−0,0015 statt −0,0124), außerhalb
der Toleranz und nicht gedeutet.

**Struktureller Befund:** Für die kohärenten Generationszustände $\lvert n\rangle\lvert n\rangle$ ist jedes HS(6), in seiner HS(7)-Hälfte
normiert, genau das Gewicht eines einzelnen Kopien-Qubits ($\sin^2(\psi/2)$ oder $\cos^2(\psi/2)$). Die Verschachtelung trägt bei
Produktzuständen also nichts über HS(7) hinaus. Damit sie Information trägt, müssten die Generationszustände über die Kopien verschränkt sein.
Offen bleiben dieser Weg und die Renormierung (Polmassen gegen laufende Massen).

[Vorab-Notiz](../notes/research/predictions/Vorab_Notiz_H107_Verschachtelte_Normierung.md) · [Ergebnis](../notes/research/predictions/Ergebnis_H107_Verschachtelte_Normierung.md).

### OP3: Test H106, das Singulett schließt den Rest nicht (16.11.2026)

Vorab festgelegt (H106, abf54a0): Kann das Singulett der vier Dixon-Kopien aus r25 den Rest der Biegung erklären, also die 0,012376 rad
zwischen dem Spin-1-Dreieck (Phase 0,679042) und der Lepton-Phase 2/3? Geprüft wurden zwei Mechanismen ohne freien Parameter, jeweils mit
Überlappung ½:
- **M1:** jede Generation mit Singulettgewicht ¼ (Dimensionsanteil des Singuletts). Ergebnis: Phase 0,640, um das Doppelte des Rests zu weit.
- **M2:** jede Generation als Paar benachbarter Richtungen $\lvert n_k\rangle\lvert n_{k+1}\rangle$ (die „Normalen“ der Paare). Ergebnis:
  dieselbe Phase wie das Dreieck; die Paare sind nur eine andere Schreibweise.

**Widerlegt.** Nachträglich und nicht gedeutet: Ein Singulettgewicht von 0,0979 träfe die Lepton-Phase genau; es ist ans Ziel angepasst.
Ein Test dazu bräuchte einen Mechanismus, der das Gewicht vorher festlegt.

[Vorab-Notiz](../notes/research/predictions/Vorab_Notiz_H106_Singulett_Restbiegung.md) · [Ergebnis](../notes/research/predictions/Ergebnis_H106_Singulett_Restbiegung.md).

### Berichtigung: Die Bildprüfung von HS(6) steht im Atlas (16.11.2026, Runde r27)

Auf den Auftrag, die Bildprüfung von HS(6) zu machen, zeigte das Lesen des Atlas: Sie ist schon da, in der Schicht r59 direkt nach r58.
Runde r26 hatte sie fälschlich als offen geführt; r27 berichtigt das.

**Was r59 zeigt:** Das erreichbare Bild der Codierungsabbildung über die Fangklassen ordnet sich so:

| Klasse | Bedeutung | Status |
|---|---|---|
| A₁ | Kragen-Inneres | Dixon-zulässig |
| A₂, A₃ | Selektor-Wechsel S₁₂, S₂₃ | geroutet |
| A₄ | nicht benachbarter Wechsel S₁₃ | blockiert |
| A₅ | HC/MM-Buchführungsfläche | absorbiert, schuldfrei |
| A₆ | Überlappungskante | geroutet oder zulässig |

Unter den Null-Register-Annahmen (Leck von HS(4), Schuld von HS(5), verborgenes Leck, HC/MM-Schuld) und der Vollständigkeit der Fangabbildung
bleibt **keine offene Klasse**. Die Schichten danach prüfen das Routenmenü: OP5 ist im erklärten Rahmen lokal geschlossen und nur an der Grenze
zur vollen Active-Core-Integration offen. r59 rät außerdem ausdrücklich, keinen neuen algebraischen Träger hinzuzufügen; HS(7) und HS(8) aus
r25 und r26 liegen also außerhalb des Zwecks des Atlas-Turms (wie r26.3 schon sagte). Keine Rechnung, kein neues Ergebnis.

**Warum der Atlas abgeraten hat, und was davon heute gilt (r27.2, auf Frage des Autors).** Der Atlas (v4.7) nennt drei Gründe:

| Grund im Atlas | was seitdem passiert ist | gilt heute |
|---|---|---|
| (a) Die Dixon-Codierung macht die OP5-Prüfung endlich; ein neuer Träger öffnete die Routensuche wieder. | Die alte OP5-Frage wurde ausgesetzt und neu gestellt: Die Λ-Auslöschungspflicht ist keine etablierte Folge des Kerns, das Quelle–Rückweg-Paket ein bedingtes Schema ohne native Route (r05, r11.2). Der lokale OP5-Abschluss enthält keine Frame-Größe und bleibt in seinem Rahmen (v4.9.0-r23(f)). | für die Codierung von OP5-Routen ja, für andere Nutzungen des Trägers nicht |
| (b) Vorsicht: Ab HS(4) kann eine naive Erweiterung „sedenionenartig“ werden; der Atlas setzt deshalb Projektor und Leckregister statt freier Sedenionen. | Die Regel aus r26 verdoppelt den Träger in Kopien, wie HS(5), und keine Algebra; die Kopien bleiben $\mathbb C\otimes\mathbb H\otimes\mathbb O$. | trifft Kopien nicht; träfe eine Sedenionen-Lesart von 128 Kanälen (Weg A aus r13) |
| (c) Rahmen: Dixon nur als Routen-Code, ohne Teilchenanspruch. | Seit v4.8 nutzt das Projekt $\mathbb C\otimes\mathbb H\otimes\mathbb O$ ausdrücklich als Träger einer Generation (CT-003, r13, r16.1, r19, r25). | eine Rahmenaussage für die Atlas-Schicht, kein Satz gegen die zweite Rolle; beide Rollen getrennt halten (Routen-Masken sind keine Generationszustände) |

Ergebnis: Der Rat war eine Rahmenentscheidung für das OP5-Programm von v4.7 und eine Vorsicht vor Algebra-Verdopplung. Keines von beiden verbietet HS(7) und HS(8) als Kopienträger für Generationen. Für die Codierung von OP5-Routen bleibt der Rat sinnvoll.

[Runde](../notes/research/v4_10_0_r27/README.md).

### Zulässigkeit von HS(7) und HS(8): eine Verdopplungsregel (16.11.2026, Runde r26)

Erkundung, nicht blind; offener Punkt aus r25. Der Atlas (v470/32, Schicht r58) definiert die Stufenzahl $C_n = 2^n$ für jedes $n$, deutet aber
nur HS(0) bis HS(6). Er setzt zwei Regeln, das Leck-Tor von HS(4) (der Meta-Septum-Projektor muss mit dem inneren Operator vertauschen) und
die Schuldfreiheit von HS(5) (Verdopplung vorne/hinten mit gleichem Projektor auf beiden Seiten). Außerdem empfiehlt er, vor einer neuen
Stufe die Bildprüfung von HS(6) zu machen, und nutzt den Dixon-Träger als Routen-Code für OP5, ausdrücklich ohne Teilchenaussage.

**Gesetzte Regel (r26.1, Autorentscheidung):** Über HS(6) entsteht jede Stufe durch Verdopplung nach dem Muster von HS(5):
$\mathrm{HS}(n+1) = \mathrm{HS}(n)\oplus\mathrm{HS}(n)$ mit demselben Projektor in beiden Kopien. Also HS(7) = 2 × HS(6), HS(8) = 4 × HS(6).

**Ergebnisse (r26.2):**
- Jede Operation, die nur zwischen den Kopien wirkt, ist leck- und schuldfrei; das gilt für alles aus r25 (Kopien-Qubit, Triplett und
  Singulett; das Spatprodukt ist eine Auslese und berührt die Register nicht).
- Schuld entsteht nur durch Bewegung innerhalb einer Dixon-Kopie aus dem Sektor heraus, nie durch das Mischen von Kopien. Das HS(4)-Tor muss
  in jeder Kopie gelten.
- Die Stufen bleiben verschachtelt; die Halbierung aus r25 ist verträglich.

**Grenzen (r26.3):** Die Regel ist gesetzt, die Bildprüfung von HS(6) ist nicht gemacht. **Berichtigt in r27:** Die Bildprüfung von HS(6) ist im Atlas bereits gemacht (Schicht r59): Im erreichbaren Bild der Fangklassen A₁–A₆ bleibt keine offene Klasse, unter den Null-Register-Annahmen und der Vollständigkeit der Fangabbildung. Die Zulässigkeit zeigt nur, dass die Generations-
Lesart aus r25 den Atlas-Regeln nicht widerspricht; sie stützt sie nicht, denn im Atlas hat der Turm eine andere Aufgabe.

[Erkundung](../notes/research/op3_hs78_admissibility_2026_11_16/README.md) · [Runde](../notes/research/v4_10_0_r26/README.md).

### OP3: Zwei und vier Dixon-Kopien; die vierte als Normale der drei Generationen (16.11.2026, Runde r25)

Erkundung, nicht blind; Idee des Autors. Frage: Reichen die 64 Dimensionen der Dixon-Algebra $\mathbb C\otimes\mathbb H\otimes\mathbb O$? Im
Atlas hat der Tensor-Shift HS(n) $2^n$ Kanäle; HS(6) ist der Dixon-Träger mit 64 Bit. Weiterschieben gibt HS(7) mit zwei und HS(8) mit vier
Dixon-Algebren. Die Vermutung des Autors: Die vierte speichert die Normalen der drei anderen zueinander.

- **Kopien und Ladung (r25.1):** Auf $n$ Kopien hat der Kommutant von Eich- und Lorentzgruppe die Dimension $6n^2$, mit Kopienanteil
  $M_n(\mathbb C)$. Die Eichgruppe wirkt auf dem Kopienindex nicht; jeder Zustand dort hat bestimmte Ladung.
- **HS(7), zwei Kopien (r25.2):** ein Qubit. Seine drei unverzerrten Zustände geben K = 2/3, aber den **flachen** Oktanten ($\det G = 0$,
  eine masselose Generation). Das passt zu den zwei Generationen von Weg A in r13.
- **HS(8), vier Kopien (r25.3):** zwei Qubits, also Triplett (Spin 1) plus Singulett ($\varepsilon_{ab}$). Das Spin-1-Dreieck liegt im
  Triplett und ist **gebogen** (Phase 0,679, drei positive Massen). Die einzige mit SU(2) verträgliche Abbildung von drei Triplett-Vektoren auf
  das Singulett ist ihr Spatprodukt $\det V = v_1\cdot(v_2\times v_3)$; die Kreuzprodukte sind die Normalen. Nachgerechnet:
  $|\det V|^2 = \det G$.

| Fall | Phase | $`\det G = \lvert\det V\rvert^2`$ |
|---|---|---|
| flacher Oktant (HS(7)) | $`\pi/4`$ | 0 |
| Spin-1-Dreieck (HS(8)) | 0,679 | 0,0503 |
| Leptonen | 2/3 | 0,0557 |

  Die vierte Algebra ist genau dann besetzt, wenn alle drei Generationen massiv sind; sie speichert die Biegung, die offene Größe von OP3.
  Ladungsneutral, also der seit r13.6 gesuchte neutrale Levi-Civita-Träger.
- **Halbierung (r25.4, Vermutung des Autors bestätigt):** HS(8) = 2 × HS(7) = 4 × HS(6); die vier Kästen sind die vier Dixon-Algebren.
  Triplett und Singulett liegen quer dazu: Die Generationen sind über die Kästen verteilt.
- **Nachträglich (r25.5):** Die Kästen tragen die Massenhierarchie: Gewichte 0,7927 / 0,1952 / 0,0120 je Generation, die Wurzel-Gewichte des
  Spin-1-Dreiecks; gegen die Leptonen τ auf 0,05 %, μ auf 0,9 %, e auf 11 % (die bekannte Restbiegung).
- **Offen:** HS(7) und HS(8) sind im Atlas nicht definiert; die Auswahl der drei Zustände (Überlappung ½) bleibt gesetzt; den Rest 0,0124 zur
  Lepton-Phase erklärt das Singulett nicht. Kein Test.

[Erkundung](../notes/research/op3_dixon_copies_2026_11_16/README.md) · [Runde](../notes/research/v4_10_0_r25/README.md).

### OP1: Test H105 unter Setzung V1 (16.11.2026)

Eine Suche nach einem blinden Test für die Querungs-Lesart (r24.4) ergab: Sie hat eine messbare Folge nur, wenn **jede** Querung des
Horizonts ein T-Quant ist (Fassung V1), auch eine einfallende Gravitationswelle. Dann ändert jede Querung die Fläche um
$4\ln 2\,\ell_P^2$; das ist das Bekenstein–Mukhanov-Spektrum mit $\alpha = 4\ln 2$, und ein Loch kann den Grundton des Ringdowns
nicht absorbieren, wenn er zwischen zwei Linien liegt: Echos. In der Fassung V2 (nur Hawking-Partner) gibt es nur Linien in der nicht
messbaren Hawking-Emission.

Der Autor hat V1 gesetzt. **Vorab-Notiz H105** (b77ba9e), vor jeder Auswertung festgelegt: Es zählen nur Analysen, die nach dem
16.11.2026 erscheinen und Flächenquantisierung ausdrücklich prüfen; Frist 31.12.2028; Ausgänge bestätigt, widerlegt, widersprüchlich,
nicht entscheidbar. Offen gesagt: V1 ist eine Wahl, die den Test erst ermöglicht; $\alpha = 4\ln 2$ ist nicht projektspezifisch; ob
solche Echos beobachtbar sind, ist umstritten (arXiv:2201.03245). Beispiel aus `k227_test_h105.py`: Endmasse 60 Sonnenmassen, Spin 0,7:
Linienabstand 12,4 Hz, Grundton 288 Hz, Lage 5,51 Linien, also fast genau mittig.

[Testsuche](../notes/research/op1_crossing_test_search_2026_11_16/README.md) · [Vorab-Notiz](../notes/research/predictions/Vorab_Notiz_H105_Flaechenschritte_Echos.md).

### OP1: Statistik je Frame rückwärts geprüft; T zählt Querungen (16.11.2026, Runde r24)

Erkundung, nicht blind; OP1 bleibt offen. Die Zählregel „M alle Spins mit Gewicht 2, T nur j = ½“ (H98) war seit r17.5 als Statistik
von Penrose-Strängen gelesen: bosonische Stränge geben alle j, fermionische nur j = ½. Offen war die Setzung (S2): Warum liest T
fermionisch und M bosonisch?

**Rückwärtssuche zu (S2) (r24.1).** Ein Grund müsste auf dem Austausch von Strängen wirken, von der Tachyon-Abbildung vertauscht werden
und nicht auf die Kramers-Regel führen. Im Bestand gibt es keinen:

| Kandidat | warum er ausscheidet |
|---|---|
| Frame-Abbildungen je Strang | wirken strangweise und vertauschen mit dem Strangtausch |
| R² = −1 | führt auf Kramers (r17.6) |
| Port-Parität J des Hauptkorpus („C bosonisch, A fermionisch“) | J_B tauscht nur die beiden Helizitätsanteile eines Feldes ($F_+\mapsto iF_-$), kein Strangtausch |
| Kompensator strangweise | erzeugt ausgerichtete, symmetrische Bündel, nie antisymmetrische |

Alles, was die Tachyon-Abbildung vertauscht, wirkt strangweise. (S2) ist aus der Frame- und Portstruktur **nicht begründbar**. Nebenbei
gibt der strangweise Kompensator eine Lesart für (S3): Liest M jeden Strang durch einen Port, entstehen genau die ausgerichteten Bündel
$|j,\pm j\rangle$, das Extremdublett mit Gewicht 2 (r24.2).

**I1 verfolgt (Autorentscheidung; Auslöser I1-3 getroffen).** Zählt T Endpunkte einzelner Strings, folgt j = ½ aus der Einzahl, ohne
Statistik. Die bisherige Setzung dafür, „T = String-Sektor“ (Guard 1 von CT-004), hat aber keine Stütze:
- **T11 widerspricht ihr (r24.3):** T11 ordnet Strings dem Port C, LQG dem Port A zu. Mit den Scheiben-Ports der C5-Lesart liest M den
  Port C und T den Port A, also M Strings, T LQG. Mit den algebraischen Ports trennt T11 die Frames gar nicht.
- **Der Name γ_string ist nur ein Name:** Der Wert ist die LQG-Zählung (ABCK) mit nur j = ½.

**Ersatz: T zählt Querungen (r24.4, Lesart).** Der Bestand gibt dem Tachyon eine eigene Rolle zwischen zwei getrennten Bereichen: Der
Kern eines Schwarzen Lochs erreicht das Außen nur durch Tunnelung als Tachyon (`thm:core`), γ_string ist die Zählung des einfallenden
Tachyons (r64(e)), und ein Tachyon läuft auf einen einzigen Boden zu (r63.3). Mit I1 gelesen ist die Brücke zwischen den Systemen das,
was den Horizont quert. Eine T-Punktierung ist eine Querung, eine Querung trägt einen Strang, also j = ½ mit Gewicht 2.

| Setzung | vorher | nach r24 |
|---|---|---|
| Guard 1 von CT-004 | T = String-Sektor, ohne Stütze | T zählt Querungen; Stütze `thm:core`, r64(e), r63.3 |
| (S2) Statistik je Frame | nötig, nicht begründbar | nicht nötig |
| (S1) Strang = Quant von χ | nötig | weiter nötig |
| (S3) ausgerichtete Bündel in M | nötig | weiter nötig, mit Lesart r24.2 |
| Flächenspektrum | fest (H104) | unverändert |

**Grenzen:** Lesart, kein Test. `thm:core` ist eine Erzählung des Hauptkorpus ohne Statusvermerk; warum M keine Querungen sieht, ist nur
als „M bleibt außen“ gelesen. Ein Test bräuchte eine weitere Folge der Querungs-Lesart, etwa die Zahl der T-Punktierungen eines
Horizonts im Verhältnis zu seiner Hawking-Rate. Das Register CT-004 ist nicht geändert.

[Rückwärtssuche](../notes/research/op1_statistics_backward_2026_11_16/README.md) · [I1, Querungen](../notes/research/op1_i1_crossing_2026_11_16/README.md) · [Runde](../notes/research/v4_10_0_r24/README.md).

### Wohin führt die Kaskade? (16.11.2026, Runde r23)

Erkundung, nicht blind. Offene Frage aus r22.4: Führt die Kaskade des Hauptkorpus, die „alles zurück zu $z^-=0$“ projiziert, zum
Bezugsframe R (reiner Zustand, $\phi = 1$) oder zum Photonpunkt P (lichtartige Klasse, $\phi = 0$)?

**Antwort: Der Hauptkorpus führt zwei Kaskaden unter einem Namen**, und ihre Endpunkte sind genau die beiden Rollen von $z^-=0$ (r21.9,
r22):

| Kaskade | Art des Schritts | Endpunkt |
|---|---|---|
| $\hat K = C\circ\Pi_J$, Kollar-Schritt, Hopf-Kette, Markov mit Λ = 0 | selektive Projektion (Kompensator) | **R** |
| Nullachsen-Transport (`thm:fractal`, Nullachse nach v4.8.0-r06 = $s = 0$) | umkehrbar, klassenerhaltend | trägt **P**, führt nicht hin |
| Dephasierung über viele Frequenzen (r28.2(b)) | effektiv nicht umkehrbar | **P** nur im Grenzwert |
| offenes System mit Tachyon-Reservoir (r28.2(c)) | Austausch | zwischen P und R, je nach Kopplung |

- **Kompensation macht rein, nicht lichtartig (r23.2):** Das Kompensatorbild jedes Feldes hat $\phi = 1$, auch das eines lichtartigen.
  Die Kompensator-Kaskade endet daher immer in R.
- **Reservoir (r23.4):** Der Attraktor $|b|_\infty = \sin^2\theta/(1-\cos^2\theta\cos 2\alpha)$ geht bei $\alpha = \pi/6$ von 0,0006 ($\theta = 1°$) über
  0,40 (30°) bis 1,0000 (89,9°): Schwache Kopplung führt zu P, starke zu R.
- **Zum Nullzustand P führt im Bestand keine endliche Kaskade.** Dahin kommen nur Grenzwerte (Boosts, Dephasierung, schwache Kopplung)
  oder für einen Augenblick die freie Zeitentwicklung. Das ist dasselbe Bild wie bei C5.

[Erkundung](../notes/research/cascade_endpoint_2026_11_16/README.md) · [Runde](../notes/research/v4_10_0_r23/README.md).

### Der Kollapszustand im ganzen Hauptkorpus (16.11.2026, Runde r22)

Lesart, nicht blind, ohne Rechnung. Der Kollapszustand $z^-=0$ ist die früheste Idee des Autors und trägt den zentralen Satz des
Hauptkorpus (`thm:unity`). Auf Wunsch des Autors sind alle 93 Stellen mit $z^-$ im Hauptkorpus gegen Konvention F und die
Berichtigungen r23, r24 und r29 typisiert. Der Hauptkorpus wird nicht umgeschrieben.

| Gruppe | Stellen | $z^-=0$ ist dort |
|---|---|---|
| 1. Nullpunkt des Versatzes (rund zwei Drittel) | Dunkle Energie als Versatz, symmetrischer Frame, Feder, Vakuum, Λ = 0, GUE-Taktgeber, c, Hawking-Photon | **R**, der reine Bezugsframe |
| 2. Das invariante Objekt | `thm:unity`, „die Sphaera ist ein Photon“, Licht als Fixpunkt und als Kompensator des Universums | die **Rolle von P**, aber dem Punkt $z^-=0$ zugeschrieben |
| 3. Der Horizont | Schwarzschild-Horizont, Kaskaden-Singularität, `thm:core`, „Schwarzes Loch als umgekehrte Sphaera“ | $z^-\to\infty$ bei $\beta\to1$: der **Ort von P** |
| 4. Kein Punkt | Planck-Boden, Pauli, $J$, Vorzeichen, zurückgezogene RH-Zeile | Skala, Orientierung oder zurückgezogen |
| 5. Richtung der Kaskade | „die Kaskade projiziert alles zurück zu $z^-=0$“ | offen |

- **Die Koordinate läuft von R nach P (r22.2, Lesart):** bei $z^-=0$ der reine Zustand, bei $z^-\to\infty$ der maximal gemischte. Das ist
  dieselbe Linie wie die Rapidität in r21.8, mit derselben Funktion $\mathrm{sech}\,2\eta$. Der Hauptkorpus benutzt $z^-$ aber mit
  wechselnder Skala.
- **Der Kollapszustand als Nullzustand ist das Horizont-Ende (r22.3).** Der Name steht bei $z^-=0$ (dort R), seine Hauptrolle als
  invariantes Objekt gehört zu P, und P liegt in der Koordinate des Hauptkorpus beim Horizont. Das passt zum Kern als Schatten eines
  Horizonts (r15.2) und zu r29.1(b).
- **Berichtigung zu r21.9:** „We can never fully reach $z^-=0$“ meint den bleibenden Versatz des Materie-Frames, also R, nicht P. Die
  dort vermerkte Spannung mit r24.3 besteht nicht.
- **Offen (r22.4):** ob die Kaskade „zurück zu $z^-=0$“ zum Punkt R oder zur Klasse P führt. Versatz null spricht für R, ein
  absorbierender, nicht umkehrbarer Schritt für P. **Beantwortet in r23:** zwei Kaskaden unter einem Namen (siehe oben).

[Erkundung](../notes/research/collapse_state_typing_2026_11_16/README.md) · [Runde](../notes/research/v4_10_0_r22/README.md).

### C5 frame-sauber neu gestellt (16.11.2026, Runde r21)

Erkundung (nicht blind; alle Rechnungen stehen analytisch fest). Der Autor hat entschieden, C5 neu zu stellen (offene Frage aus
r20.4). Die verbotene Aussage C5 = 0 wird nicht gemacht; **C5 bleibt offen.**

**Größen.** Auf dem Dublett (E, B) mit $2u = E^2 + B^2$, $s = (E + iB)^2$ und $b_x = 2E\cdot B/2u$:

| Größe | Definition | Frame |
|---|---|---|
| $`C5_M`$ | $`(1 + b_x)/2`$, Anteil im Kompensatorport | Materie-Frame |
| $`C5_T`$ | $`(1 - b_x)/2`$, Anteil im Partnerport | Tachyon-Frame (liest nach r28 die getauschten Ports) |
| Boden $`\phi`$ | $`\lvert s\rvert/2u`$ | frame-frei: fest unter R, T und J_B |

Es gilt immer $C5_M + C5_T = 1$; in der Kollar-Rekursion sind die kumulierten Anteile $(3/4)^n$ und $1 - (3/4)^n$.

**Drei Fragen statt einer.** Der alte Eintrag C5_zero („keine endliche Stufe N mit Score 0“, r86) zerfällt in:
1. **Übergangsfrage (frame-typisiert):** Gibt es eine endliche Stufe mit $C5_M = 0$, also $C5_T = 1$?
2. **Photonpunkt-Frage (frame-frei):** Erreicht ein nicht lichtartiger Zustand mit Inhalt ≠ 0 bei endlichem Parameter $\phi = 0$?
3. **Brückenfrage:** Ist das Erreichen von $\phi = 0$ eine Entladung der Obstruktion im Sinn von r86 und r88?

**Befunde.**
- **Die Übergangsfrage ist eine Verlagerung (r21.4, innerhalb der Lesart von r10).** $C5_M = 0$ gilt genau für E = −B. Ein solches
  Feld gibt es schon statisch; dort ist $C5_T = 1$ und der Boden maximal ($\phi = 1$). Wegen der festen Summe verschwindet in der
  typisierten Frage nichts: Der Inhalt wechselt den Frame, und das fällt unter (δ) aus r88. In der selektiven Rekursion tritt
  $C5_M = 0$ bei keiner endlichen Stufe ein (r86.2).
- **Die Photonpunkt-Frage hat eine positive Antwort als Aussage über Felder (r21.5).** Boosts und die Drehungen von Lesart B lassen
  |s| fest; der Fluss von r27 erreicht P nur im Grenzwert (außer bei α = π/4); die freie Zeitentwicklung erreicht $\phi = 0$ zu
  endlicher Zeit für die Familie von Kodimension 1 aus r20.1. Das ist keine Aussage über C5.
- **Bleibende Null (r21.6).** Das Zeitmittel von $|s(t)|^2$ ist $(|s_+|^2 + 4|w|^2 + |s_-|^2)/16$. Also ist s(t) = 0 für alle t
  genau dann, wenn $s_+ = s_- = w = 0$, und die Beträge dieser Größen ändert die freie Zeitentwicklung nicht. Ein Feld, das
  bleibend im Photonpunkt steht, stand dort von Anfang an (ebene Wellen). Die freie Zeitentwicklung führt in keine bleibende Null.
- **Berichtigung zu r20.4 (r21.3(c)).** „Beide Anteile ½“ kennzeichnet den Photonpunkt nicht: Gleiche Anteile heißen E·B = 0 und
  gelten auf der ganzen M–T-Achse der Scheibe, auch für ein reines E-Feld. Der Photonpunkt ist durch $\phi = 0$ gekennzeichnet;
  gleiche Anteile sind notwendig, nicht hinreichend.

**Wo die offene Frage jetzt sitzt (r21.7).** Allein in der Brückenfrage. Sie hängt an drei Punkten: (B1) der Lesart „Obstruktion =
Boden des augenblicklichen Feldes“ (r10, r20.2), die eine Lesart bleibt; (B2) Augenblick oder Dauer; (B3) warum Felder der Familie
von Kodimension 1 vorliegen sollten. Zu (B2): Genügt ein invarianter Augenblick (Ereignis-Lesart), dann ist der Nullaugenblick aus
r20.1 ein Kandidat. Muss die Null bestehen bleiben (Dauer-Lesart), dann liefert die freie Zeitentwicklung keinen Zeugen, und der
Kandidat aus r20 scheidet aus. **Der Autor hat die Ereignis-Lesart am 16.11.2026 als Arbeitsannahme gesetzt (r21.10);** sie ist
gesetzt, nicht hergeleitet. (B1) bleibt offen.

**Vorliegen der Felder, Punkt (B3) (r21.11).** Ein Nullaugenblick liegt in einem Punkt genau dann vor, wenn die Gleichung
$\bar s_- x^2 + 2wx + s_+ = 0$ eine Wurzel auf dem Einheitskreis hat. Die Bedingung von Kodimension 1 aus r20.1 betrifft die
Amplituden in einem Punkt; im Raum ist sie auf Flächen erfüllt.
- **Eine ebene Welle:** $s(t) = 0$ immer, bei jeder Polarisation (bleibende Null, r21.6).
- **Zwei ebene Wellen gleicher Frequenz:** $s(t) = 2\,z_1(t)\cdot z_2(t)$. Ist eine linear polarisiert, verschwindet sie zweimal je
  Periode; das Feld ist dann die andere Welle, lichtartig und ≠ 0. **Nullaugenblick in jedem Punkt des Raums.** Sind beide
  elliptisch, nur auf einer Fläche.
- **Linear heißt gleiche Helizitätsgewichte (½, ½)**; das passt zu r20.3.
- **Allgemeines monochromatisches Feld:** Die Punkte mit Nullaugenblick bilden Flächen im Raum (sechs Wellen auf einem Gitter
  geprüft).

„Nicht generisch“ war also eine Aussage über einen Punkt, nicht über ein Feld. Die alte Frage, warum solche Felder vorliegen
sollten, entfällt; offen bleibt, warum ein Zeuge gerade an einem solchen Punkt sitzen sollte. **Literatur (nachträglich
gefunden):** Die Nullstellen von F·F heißen Riemann–Silberstein-Wirbel (Kaiser 2003; Białynicki-Birula und Białynicka-Birula
2003). Der Nullaugenblick ist ein Punkt auf einem bekannten Objekt; nur seine Rolle als C5-Kandidat ist projektspezifisch.
**Nachtrag (Erkundung, noch nicht in der Runde):** Helizitätsneutral (lineare Polarisation, $b_y = 0$) ist die einzige
Helizitätsstufe, die alle drei Frame-Abbildungen erhalten: R lässt $b_y$ fest, T und J_B kehren es um (r16.2(a)). Für eine ebene
Welle ist die Neutralität zudem beobachterunabhängig. Eine Teilwelle, die kein Frame nach Helizität unterscheidet, erzeugt also
Nullaugenblicke an jedem Punkt. Dass eine solche Teilwelle vorliegt, ist damit nicht begründet; „gleiche Helizitätsanteile“ ist
als Neutrino-Prinzip schon einmal an den Daten gescheitert (r18.1).
[Erkundung (B3)](../notes/research/c5_presence_2026_11_16/README.md).

**(B1) rückwärts und Berichtigung zu r20.2 (r21.12).** Was ist im Bestand „die C5-Obstruktion“? Nach v4.7.0-r01/r02 das Residuum
des endlichen Witness-Fits, und nach r04 ist der Score $\Phi_5 = \lVert\rho_{5,\mathrm{bd}}\rVert^2 + \lVert\rho_{5,\mathrm{ext}}\rVert^2 +
\lVert\rho_{5,\mathrm{mix}}\rVert^2$, das Normquadrat dieses Residuums. **Obstruktion und Score verschwinden also nur gemeinsam.**
Die Anforderung (α) aus r88 unterscheidet zwei Zugänge (exakt gegen asymptotisch), nicht zwei Größen.
- Auf der Kollar-Bahn liegen alle kompensierten Zustände auf der Kompensatorachse; Boden, Score und Inhalt sind dort gleich,
  $(3/4)^n$. Die Lesart von r10 ist dort verträglich, aber leer.
- Am Nullaugenblick ist der Boden 0, der Score ½ des Inhalts. Der Boden ist dort also nicht die C5-Obstruktion.
- r10.2(b) nannte den Boden ein Hindernis für den Weg über Boosts; r20.2 hat ihn mit dem Residuum gleichgesetzt. Das ist
  berichtigt: (α) ist am Nullaugenblick nicht erfüllt.

**Folge:** Die Brückenfrage ist unter der ursprünglichen Definition **negativ beantwortet**. Der Nullaugenblick bleibt ein Ergebnis
über Felder (Photonpunkt-Frage, zwei Klassen, Riemann–Silberstein-Wirbel), ist aber kein C5-Zeuge. **Form (iii) hat keinen
Kandidaten mehr.** C5 bleibt offen, und zwar in der Übergangsfrage, die innerhalb der Lesart von r10 nur durch Verlagerung
erreichbar ist.

**Zwei Klassen (r21.8).** Anlass war die Frage des Autors, ob es auf der untersten Ebene nur „liegt im Nullzustand oder nicht“
gibt. Die Erkundung k220 kannte die Bahnen von SO(3,ℂ) × Dualität auf z = E + iB: die Schalen |s| = r, den Nullkegel und {0}.
Nimmt man die Skala z ↦ λz hinzu, bilden alle nicht lichtartigen Felder eine einzige Bahn, die lichtartigen eine zweite. Unter
Lorentz-Gruppe, Dualität und Skala bleibt also genau eine Aussage: lichtartig oder nicht. Jede Klasse hat einen ausgezeichneten
Vertreter:

| Klasse | Vertreter | Boden | erreichbar |
|---|---|---|---|
| nicht lichtartig | Bezugsframe R (E ∥ B, reiner Zustand, r24.3) | $`\phi = 1`$ | durch einen endlichen Boost |
| lichtartig | Photonpunkt P | $`\phi = 0`$ in jedem Frame | durch Boosts nur im Grenzwert |

Für die Rapidität des Boosts nach R gilt $\phi = \mathrm{sech}\,2\eta_R$; R und P sind die beiden Enden einer
Rapiditätslinie ($\eta_R = 0$ und $\eta_R = \infty$). Entlang des Nullaugenblicks divergiert $\eta_R$: Die freie Zeitentwicklung
erreicht in endlicher Zeit, was Boosts erst bei unendlicher Rapidität erreichen. Anteile, Score und der Wert des Bodens sind
Auslesungen eines Frames über dieser Ja/Nein-Ebene.

**Der Kollapszustand mit heutigem Wissen (r21.9, Lesart).** Der Hauptkorpus nennt z⁻ = 0 den Kollapszustand und setzt ihn mit dem
Photon und dem einzigen frame-invarianten Objekt gleich. Er arbeitet in einem einzigen Frame (r24) und schreibt z⁻ = 0 für zwei
Dinge, die heute getrennt sind:
- **Nullpunkt des Versatzes** (Ziel der Umrechnungen mit γ_L, Λ = 0): Das ist R, ein Frame mit maximalem Boden, kein Nullzustand.
- **Das invariante Objekt, das Photon:** Das ist P, die lichtartige Klasse. In dieser Rolle gilt „Kollapszustand = Nullzustand“.
- **Spannung, nicht aufgelöst:** „We can never fully reach z⁻ = 0“ (`thm:dark-offset`) passt als Aussage über Erreichbarkeit zu P,
  die Rechnungen mit dem Versatz passen zu R. Kandidat für einen Statusvermerk; der Hauptkorpus wird nicht umgeschrieben.
- Der Kompensator als „Projektion auf den Kollapszustand“ trifft keines von beiden: Sein Bild ist nicht null (r11.2(f)).

Grenzen: nur der freie Träger; mit Ladungen ist die Dualität keine Symmetrie, mit Massen die Dilatation nicht. Dass Skala und
Dualitätsphase auf der untersten Ebene herausgeteilt werden, ist eine Setzung.

[Erkundung](../notes/research/c5_restatement_2026_11_16/README.md) · [Runde](../notes/research/v4_10_0_r21/README.md).

### C5, Form (iii): ein Nullaugenblick der Feldinvariante (15.11.2026, Runde r20)
### OP3: Der Generationsindex braucht Kopien (15.11.2026, Runde r19)

Erkundung (nicht blind; das Ergebnis folgt aus dem Lemma von Schur). Geprüft wurde, ob die drei Generationen als Eigenzustände der drei Frame-Abbildungen T, J_B und R auf dem Träger der Materie sitzen können (r15.5, offener Punkt „geladener Träger“ aus r16.7). Dafür müssten drei antikommutierende Operatoren mit Eich- und Lorentzgruppe vertauschen.
- **Eine Generation:** Auf C⊗H⊗O vertauschen nur sechs Phasen, eine je Multiplett (Q, L, u^c, d^c, e^c, ν^c); kein antilinearer Operator. Kein Generations-Qubit. R ist zentral, T und J_B sind keine Symmetrien (sie bilden auf die konjugierte Darstellung ab).
- **Mehrere Kopien:** Erst dann enthält der Kommutant M_n(C) und damit ein Qubit. Die Kopien müssen vorher da sein, und die Frame-Abbildungen wirken auf ihnen nicht. Die Lesart „drei Generationen = drei Frame-Abbildungen“ nimmt die Zahl drei deshalb als Eingabe.
- **Vorliteratur:** Die drei Basen des Felddubletts (E/B, E ± B, Helizität) stehen bei Golat, Vernon und Rodríguez-Fortuño (2024); Oktant, Phase π/4 und Neutrino-Phase 2/9 + π/12 bei Brannen (2010); K = 2/3 als 45° bei Foot (1994).

[Erkundung](../notes/research/op3_frame_bridge_2026_11_15/README.md) · [Literatur](../notes/research/literature_check_2026_11_15/README.md).

### C5, Form (iii): ein Nullaugenblick der Feldinvariante (15.11.2026)

Erkundung (nicht blind); die verbotene Aussage C5 = 0 wird nicht gemacht. Für zeitharmonische Felder läuft die augenblickliche
Invariante s(t) auf einer Ellipse um w/2. Bei nicht generischen Feldern (Kodimension 1) geht sie durch 0: Zu einer endlichen
Zeit ist s(t) = 0, das Feld aber nicht null, und der Zustand steht im Photonpunkt P (b = 0), mit Kompensatoranteil ½. Der
Augenblick ist Lorentz-invariant und wiederholt sich jede halbe Periode.
- **Gegen (α)–(δ) aus r88:** (β), (γ), (δ) erfüllt; (α) nur, wenn die Obstruktion die augenblickliche Invariante s(t) ist und
  nicht die Zustandsgrößen s±, w.
- **Lesart der Obstruktion (Nachtrag):** Lesart B betrachtet reelle Felder in einem Punkt (r05.2(a)), und r10 begründet die
  Obstruktion mit dem Boden |s| dieses augenblicklichen Feldes. Innerhalb dieser Lesart ist (α) damit erfüllt; die Lesart
  selbst bleibt gesetzt. **Berichtigt in r21.12:** Der Score ist im ursprünglichen C5 das Normquadrat der Obstruktion; am
  Nullaugenblick ist der Boden 0, der Score ½. (α) ist dort nicht erfüllt.
- **Zeit und Kollar-Stufe (Nachtrag):** Zeitentwicklung und Dualitätsdrehung (die Kollar-Stufe) fallen nur bei reiner
  Helizität zusammen, und gerade dort gibt es keinen Nullaugenblick (|s(t)| konstant). Felder mit Nullaugenblick tragen beide
  Helizitäten; ihre Zeitentwicklung ist keine Folge von Kollar-Stufen. Das ist die Unabhängigkeit, die (β) verlangt, lässt aber
  offen, wie ein Zeitpunkt als endliche Stufe zu zählen wäre.
- **Frame-Audit (r20.4):** Pro Frame liest M den Kompensatoranteil (3/4)ⁿ, der Tachyon-Frame den Partneranteil 1 − (3/4)ⁿ; die
  Summe ist fest. Die alte Frage „C5 = 0“ heißt damit: Der Tachyon-Frame liest den ganzen Inhalt, ein vollständiger
  Frame-Wechsel. C5 ist in der alten Form, wie OP4 vor r61, frame-gemischt gestellt; frame-frei ist der Photonpunkt P mit
  beiden Anteilen ½, und den erreicht der Nullaugenblick. Dazu: Das Wort „Kompensator“ meint in der C5-Lesart die σ_x-Achse
  (Seite), in r42/r51 die Helizitätsachse; R tauscht die einen Ports und lässt die anderen fest.
- **Keine Entladung:** offen sind die Bedeutung einer periodischen Null, die Zählung als Stufe und warum gerade solche Felder
  vorliegen. Ob C5 frame-sauber neu gestellt wird, entscheidet der Autor. C5 bleibt offen.

[Erkundung](../notes/research/c5_null_instant_2026_11_15/README.md).

### OP4: Der Zeitzyklus als Dreierzyklus der Dirac-Auslesung (15.11.2026, Runde r18)

Erkundung (nicht blind). Der Slotzyklus τ, unter dem die Dirac-Kopplungen nach r55 invariant sind, ist gleichwertig zur
Verschiebung um ein Drittel der Periode von s(t) (r16.9). Dann sind die Slotzustände die drei gleich gewichteten Auslesungen
zu den Zeiten 0, T/3, 2T/3 und die Fourier-Moden die Masseneigenzustände der geladenen Leptonen. TM2 heißt in diesem Bild:
Ein Neutrino-Masseneigenzustand ist die gleich gewichtete Auslesung zu einem Zeitpunkt.
- **Grenze:** Die ℤ₂ der Neutrinos hat keine Frame-Herkunft. Die Frame-Abbildung T fixiert jeden Slotzustand; die
  Transposition ρ gibt θ₁₃ = 0 (ausgeschlossen, vgl. H6). TM2 bleibt 3,6σ über JUNO; eine Zahl folgt nicht.
- **Herkunft der Neutrino-ℤ₂ (Nachtrag):** Das Vorzeichentripel (1, −1, −1), das TM2 erzeugt, ist das Zentrumselement von
  Spin(8), die Fermionparität: +1 auf dem Vektor-Slot, −1 auf den Spinor-Slots. Eine Majorana-Matrix mit dieser Invarianz
  entkoppelt den Vektor-Slot und gibt genau TM2. Mit der Maske aus r57 treffen nur die ℤ₂ mit maskenfreiem festem Slot
  (je 388 Treffer, der Maskenslot keinen) – verträglich mit „fester Slot = Vektor-Slot = Bezugsslot“. Keine neue Zahl.
- **H2 nachgerechnet (15.11.):** Σm_ν = 0,0592 eV, stabil mit JUNO, SNO+ und NuFIT 6.1; verträglich. Zur Ordnung: JUNO allein
  bestimmt sie noch nicht; eine globale Analyse mit JUNO-Daten bevorzugt die normale Ordnung schwach (Δχ² = 4,6).

[Erkundung](../notes/research/op4_time_cycle_mixing_2026_11_15/README.md),
[Nachrechnung H2](../notes/research/blind_test_search_2026_11_15/README.md).

### Suche nach einem blinden Test aus r15–r17 (15.11.2026)

Erkundung ohne Kriterium. Ergebnis: **kein blinder Test gefunden.** Die neuen Strukturen formulieren bekannte Größen um oder
führen sie auf Setzungen zurück. Wo sie eine neue Aussage über Neutrinos machen, widerspricht sie vorhandenen Daten: „Majorana
heißt gleiche Helizitätsanteile“ gibt R = 0, „nur eine Helizität“ gibt R = 0,0052 (beobachtet 0,0298); mit positiven Wurzeln
ist K = 2/3 für Neutrinos nicht erreichbar (bekannt, H2). Für δ_CP, Majorana/Dirac und die Strang-Statistik fehlt eine
Konstruktion ohne neue Wahl. Ein blinder Test braucht eine Struktur, die Treue ½, die Biegung oder die Statistik je Frame
festlegt. H105 bleibt frei.

[Erkundung](../notes/research/blind_test_search_2026_11_15/README.md).

### OP1: Die Frame-Abbildungen wirken nur bei j = ½ irreduzibel (15.11.2026, Runde r17)

Erkundung (nicht blind). Unter der Annahme, dass die drei Frame-Abbildungen (halbe Drehungen um senkrechte Achsen, r16.7)
auf einer Horizont-Punktierung mit Spin j über dieselbe SU(2) wirken, gilt: **Irreduzibel wirken sie nur bei j = ½**
(geprüft bis j = 20); das Extremdublett |j, ±j⟩ ist bei jedem j invariant.
- **Zählregel:** T zählt Punktierungen, auf denen die Frame-Abbildungen irreduzibel wirken (nur j = ½, Gewicht 2); M zählt
  je j das invariante Extremdublett (Gewicht 2). Das ist genau das Paar aus H98: γ_L = 1,864700, β = 0,54941. Die
  Kramers-Regel (alle halbzahligen j) ist davon verschieden und bleibt ausgeschlossen.
- **Gewinn:** Die gescheiterte Energiebedingung P2 (r10.2) wird durch eine gruppentheoretische Auslesebedingung ersetzt;
  sie gibt dieselbe T-Regel wie die Stringlesart (I1), ohne „T = String-Sektor“ (Guard 1 von CT-004).
- **Offen:** die Brücke vom Feld-Dublett zur Punktierung; warum T Irreduzibilität verlangt und M nicht; M braucht weiter P1.
  Kein Test.
- **Brücke über die Barbero-Verbindung (Nachtrag):** A_γ = c₊A₊ + c₋A₋ mit c± = (1 ∓ iγ)/2; reelles γ liegt auf dem
  Äquator des Dubletts aus selbst- und antiselbstdualer Verbindung, wie reelle Felder bei χ. Die Frame-Abbildungen wirken
  dann auf γ als −1/γ, −γ, 1/γ; keine bildet γ_M auf γ_T ab. Das gibt die Brücke zu den Punktierungen nicht.
- **Penrose-Stränge (Nachtrag):** Ist eine Spin-j-Kante ein symmetrisiertes Bündel aus 2j Strängen und der Strang ein Quant
  von χ, wirken die Frame-Abbildungen auf der Punktierung als exp(−iπJ) (geprüft bis 2j = 8). Bosonisch gelesene Stränge
  geben alle j (M), fermionisch gelesene nur j = ½ (Λ² ist ein Singulett ohne Fläche, Λ³ leer), die Regel von T. Die
  ausgerichteten Bündel sind das Extremdublett von M. Ersetzt die Guards T = String-Sektor und Chan–Paton von CT-004 durch
  „Strang = Quant von χ“ und „T liest fermionisch“; T11 meint mit bosonisch/fermionisch die J-Parität (Register
  unverändert).
- **Begründung für „T liest fermionisch“ geprüft (Nachtrag):** Die Lesart über R² = −1 führt auf alle halbzahligen j, also
  auf die ausgeschlossene Kramers-Regel; die Frame-Abbildungen vertauschen mit dem Austausch und sehen die Statistik nicht.
  Die fermionische Lesart von T ist damit eine reine Setzung.

[Erkundung](../notes/research/op1_frame_irreducibility_2026_11_15/README.md).

### OP3: Ein Drittel der Periode als Dreierzyklus (15.11.2026, Runde r16.9)

Erkundung, Rückwärtssuche (nicht blind). Die Verschiebung um ein Drittel der Periode von s(t) ist ein nativer
Dreierzyklus auf der invarianten Matrix S; ihre Bahn hat von selbst eine zirkulante Gram-Matrix (Brannen-Form).
- **Rückwärts:** Koide und die Lepton-Phase verlangen die Gewichte p₀ = 0,793 (Mittelwertanteil w), p₊ = 0,193,
  p₋ = 0,013 auf den drei Frequenzanteilen; Kontrolle: Massenverhältnisse 1 : 206,77 : 3477,5.
- **Ergebnis:** Kein nativer Wert (5 abgeleitete Größen, 24 vorab gelistete Kandidaten, 0,5 %, Zufallserwartung 0,44).
  Die Gewichte sind Brannens Parameter in anderer Form; die Zustände liegen weit vom kohärenten Sektor (Rang 2), also nicht
  beim Oktanten aus r16.7. H105 bleibt frei.
- **Lesart (Nachtrag):** Die Gewichte sind die normierten Massenwurzeln, √m_k/Σ√m: τ gehört zum Mittelwert w, μ und e zu
  den schwingenden Anteilen der Mehrheits- bzw. Minderheitshelizität. Masseneigenzustände = Eigenzustände der
  Zeitverschiebung; drei, weil s(t) quadratisch ist. Koide heißt: Die Autokorrelation der Invariante nach einem Drittel
  der Periode hat den Betrag 1/√2. Im flachen Grenzfall ist der Minderheitsanteil null-artig (Elektron masselos).
- **Photon-Uhr (Nachtrag):** Die Koide-Bedingung hat genau die Form des Kohärenzfunktionals der Photon-Uhr-Sonde (r90),
  aber keine Fensterschwelle liegt bei ½ (V3 3/5, V5 2/5, V8 7/9), und die Drift von 120° je Auslesung liegt weit außerhalb
  der Toleranz von 26,57°. Eine Gleichsetzung von Uhr- und Feldfrequenz lehnt die Quelle ab. Kein Prinzip für ½.
- **Kandidat für ein Prinzip (Lesart):** Treue ½ als maximale Unsicherheit der Frage „zeigen zwei Auslesungen dasselbe
  Objekt?“ (ein Bit, Entropie maximal bei ½). Gibt das Oktant und K = 2/3 aus derselben Quelle; das Maximieren ist gesetzt,
  ein neuer Test folgt nicht (Neutrinos schon in H2/H99/H100, Quarks ausgenommen nur per Setzung).

[Erkundung](../notes/research/op3_time_cycle_2026_11_15/README.md).

### OP3: Die dritte Lorentz-Invariante w (15.11.2026, Runde r16.8)

Erkundung (nicht blind). Ein zeitharmonisches Feld mit komplexen Amplituden hat sechs reelle Lorentz-Invarianten:
s₊ = (E + iB)², s₋ = (E − iB)² und **w = F₊·F̄₋**. Die augenblickliche Invariante zerfällt exakt in
s(t) = ¼ [s₊ e^{−2iωt} + 2w + s̄₋ e^{2iωt}]; w ist ihr Mittelwert.
- **Matrix S = [[s₊, w], [w, s̄₋]]:** invariant, komplex symmetrisch, ein Spin-1-Objekt; die Zeitverschiebung gibt die
  Gewichte −1, 0, +1, ihre Achse ist die Helizitätsachse. Rang-1-Matrizen sind die kohärenten Zustände, also das Dublett χ;
  das Oktant aus r16.7 liegt dort.
- **Biegung:** Die dritte Richtung, die sie braucht, ist der Rang-2-Anteil von S. Ihre Größe (σ₂/σ₁) legt die Feldstruktur
  nicht fest; sie bleibt beim Kern (γ_M, OP1).
- **H105 nicht vergeben:** Ohne ein Prinzip für σ₂/σ₁ würde ein Test eine Wahl prüfen, nicht die Struktur.

[Erkundung](../notes/research/op3_third_invariant_2026_11_15/README.md).

### Grundidee: Was heißt „ein Objekt“? (k220, Erkundung vom 7.11.2026, übernommen am 15.11.)

Erkundung ohne Kriterium. G = SO(3,ℂ) × U(1)_Dualität wirkt auf z = E + iB **transitiv auf jeder Schale |s| = r > 0**
(konstruktiv geprüft, 2000 Paare); die Bahnen sind die Schalen, der punktierte Nullkegel und {0}, und s = 0 ist der einzige
Fixpunkt der Dualität.
- **Materie und Tachyon** liegen auf einer Bahn: „ein Objekt“ im Sinn einer aktiven Symmetrie des freien Trägers.
- **Licht** liegt auf einer anderen Bahn; mit M und T ist es nur über den gemeinsamen Träger oder als Grenzwert verbunden.
- Die Gleichsetzungen des Kerns zerfallen in Arten: Symmetrien und Beobachterwechsel erhalten Information; Kompensator,
  Mischung und Hopf-Lesart verlieren oder vermischen sie. Die Zählregel je Frame gehört zu keiner Art; ein frame-abhängiges
  Flächenquantum kann nicht aus G kommen.

Die Erkundung lag bis zum 15.11. nur auf einem lokalen Zweig. [Notiz](../notes/research/k220_ein_objekt_2026_11_07/README.md).

### OP3: Die Koide-Phase und die Helizitätsachse (15.11.2026, Runde r16)

Erkundung (nicht blind). Das Feld-Dublett (E, B) hat nach r04 und r05.2 drei Stokes-Achsen: σz (Materie gegen Tachyon),
σx (Photonseite) und σy, die **Helizität** (nur für komplexe Amplituden; reelle Felder füllen eine Scheibe).
- **Zusammenhang:** Die Tachyon-Abbildung ist die halbe Drehung um die Helizitätsachse und erhält die Helizität; T und J_B
  kippen sie. Das ist dasselbe Muster wie die Chiralität der Algebra in r51.1(a). Die σy-Pole gehen unter φ in die Ports
  1 ± i e₇ über.
- **Koide:** Drei Zustände in der Scheibe haben die Bargmann-Phase 0 oder π. Für jedes Oktant-Tripel gilt
  Σ b_y² = 1: Die Koide-Phase braucht Helizität, also komplexe Amplituden.
- **Grenze der Hermiteschen Kugel:** Unter Boosts ändert sich b_y; erhalten bleibt nur die Zerlegung in die
  Helizitätsanteile.
- **Invariante Kugel (Nachtrag):** Die bilinearen Größen s± = (E ± iB)² sind Lorentz-invariant. Auf der Kugel des Dubletts
  χ = (√s₊, √s₋) liegen reelle Felder auf dem Äquator (Winkel −arg s), selbstduale Felder an den Polen; Licht (s₊ = s₋ = 0)
  hat keinen Punkt. R, T, J_B wirken wie in r04 und r51. Materiefeld, Feld der Photonseite und selbstduales Feld bilden ein
  Oktant (K = 2/3, Phase ±π/4), das unter Boosts unverändert bleibt. Für komplexe Felder ist ein Punkt nur bis auf R
  bestimmt (Wurzelzweig). Die Überlappung ½ bleibt gesetzt.
- **Drei Vorzeichen (Nachtrag):** Die Achsen sind sign Re s (Materie/Tachyon), sign Im s (Photonseite) und das
  Helizitätsvorzeichen. R, T, J_B erhalten je genau eines davon (Kleinsche Vierergruppe), ihre Eigenzustände sind die
  Pole. Verlangt man je Frame-Abbildung einen Auslesezustand als Eigenzustand, folgt die Überlappung ½ (bedingt).
  Keine lineare Feldabbildung vertauscht die Achsen zyklisch; ein Dreierzyklus müsste aus anderer Struktur kommen.
- **Hurwitz-Kandidat (Nachtrag):** Der Zyklus der Hurwitz-Einheiten auf N (r13.2) liefert ihn nicht. Auf N ist R skalar, und T
  bildet N auf den ladungskonjugierten Raum ab; die Frame-Gruppe wirkt auf N anders als auf χ. Das Prinzip „je
  Frame-Abbildung ein Auslesezustand“ bleibt ohne Begründung im Bestand.
- **Auslesungen eines Objekts (r16.7):** Die sechs Pole sind die einzigen Eigenzustände der Frame-Abbildungen. Höchstens drei
  davon sind paarweise nicht orthogonal, und die 8 Tripel dieser Größe sind genau die Oktanten (Überlappung ½, K = 2/3,
  Phase ±π/4; zwei Bahnen nach Orientierung). Verlangt man, dass Auslesungen eines Objekts Eigenzustände und nicht
  orthogonal sind und alle vorkommen, folgen Zahl drei, Überlappung ½ und Phase π/4 zusammen; ein Dreierzyklus wird nicht
  gebraucht. Gesetzt bleiben Eigenzustands-Bedingung und Maximalität. Nicht blind.

[Erkundung](../notes/research/op3_helicity_axis_2026_11_15/README.md).

### OP3: r38 neu gelesen, eine Generation je Frame-Abbildung (15.11.2026, Runde r15)

Erkundung (nicht blind). **r38** ordnet die Frames den Triality-Slots zu (Photon Vektor-Slot, Materie und Tachyon
Spinor-Slots) und rechnet ohne den C-Faktor. Seit **r51** wirken die Frame-Abbildungen aber über den C-Faktor auf das
Dublett, und die Tachyon-Abbildung lässt die Chiralität fest. Damit widerspricht r38 (Punkt 6: M ↔ T als
Chiralitätswechsel) r51.1(a); r51 hat r41–r49 berichtigt, r38 nicht. Die Algebra von r38.1 bleibt gültig. Der offene
Punkt „Frames und Generationen auf denselben Slots“ entfällt in seiner ursprünglichen Form, weil beide auf verschiedenen
Tensorfaktoren sitzen.
- **Lesart:** Jede Generation ist ein Eigenzustand je einer der drei Frame-Abbildungen T (σz), J_B (σx), R (z ↦ iz). Die
  Basen sind paarweise unverzerrt; alle Wahlen geben K = 2/3 und Phase ±π/4. Der Frame-Wechsel R erhält das Vorzeichen,
  die antiunitäre Konjugation kehrt es um.
- **Offen:** ob der Generationsindex auf dem Frame-Dublett sitzt; die Biegung (Kern, OP1).
- **Runde:** Berichtigung und Statusvermerke stehen in v4.10.0-r15.
- **Nachtrag (15.11., nach r15):** Auf den Zuständen von C⊗O trägt die Lesart nicht. Dort ist R die skalare
  Multiplikation mit i, T und J_B sind antilinear und haben dieselben Eigenstrahlen (reelle Zustände), und diese haben
  keine bestimmte Ladung oder Chiralität (⟨Q⟩ = ½). Die drei unverzerrten Basen gibt es nur auf der komplexifizierten
  Amplitudenebene z; die Lesart fällt damit auf ein gesetztes Qubit zurück (Komplementarität, r15.4).

[Erkundung](../notes/research/op3_frame_map_generations_2026_11_15/README.md).

### OP3: Koide als vollständige Komplementarität (15.11.2026)

Erkundung (nicht blind). Der Oktant besteht aus je einem Eigenzustand von σx, σy und σz, also aus je einem Zustand jeder
der drei gegenseitig unverzerrten Basen eines Qubits. Allgemein gibt ein Zustand aus jeder Basis eines vollständigen
Satzes in Dimension d genau N = d + 1 Zustände mit **K = 2/(d + 1) = 2/N** (geprüft für d = 2, 3, 5, 7). Nur d = 2 gibt
drei Zustände; dann ist K = 2/3. In dieser Lesart sind „drei Generationen“ und „Koide 2/3“ eine einzige Aussage.
- **Was gesetzt bleibt:** zwei Prinzipien, „ein Zustand je komplementärer Basis“ und „vollständiger Satz“.
- **Was die Lesart nicht leistet:** Die Biegung zu den echten Massen bleibt beim Kern (γ_M, OP1), die Neutralität bei
  CT-003.

[Erkundung](../notes/research/op3_koide_complementarity_2026_11_15/README.md).

### OP3: Das Spin-1-Dreieck (15.11.2026)

Erkundung (nicht blind). Drei kohärente Spin-1-Zustände mit Überlappung ½ (Seitenwinkel 65,53°, cos = √2 − 1) tragen in
*einer* su(2) zugleich Koide 2/3, Rang 3 (drei positive Massen) und einen Zyklus der Ordnung 3. Das hebt das Hindernis
„Spin ½ gegen Spin 1“ auf. Das Dreieck ist ohne Kern schon gebogen: Phase 3·arccos(1 − 1/√2) − π = 0,6790; bis zu den
Leptonen fehlen 0,0124.
- **Rückwärtssuche:** Für die Bezugsrichtung (38,68° zur Zyklusachse) gibt es unter 143 vorab festgelegten nativen
  Kandidaten keinen Treffer.
- **Warum:** Die Richtung folgt allein aus der Überlappung ½. Gleichwertig: Koide verlangt drei Zustände genau auf
  halbem Fubini–Study-Weg zwischen gleich und orthogonal. Die Frage führt also auf die Herkunft der Überlappung ½ zurück.

[Erkundung](../notes/research/op3_spin1_triangle_2026_11_15/README.md).

### OP3/OP1: Der Kern als Schatten eines Horizonts (15.11.2026)

Idee des Autors, als Erkundung festgehalten (nicht blind). Der flussfreie Kern auf der Generationskugel wird als
**Schatten** eines Horizonts auf dem Himmel des Beobachters gelesen.
- **Was der Schatten leistet:** Er ist die gesuchte Sorte Abbildung (Fläche → Raumwinkel) und von selbst flussfrei. Im
  Paper hat er einen Anker: `rem:hc-shadow-vs-core` (v470/12), verschiedene Auslesungen zeigen verschiedene sichtbare
  Schatten desselben Kerns.
- **Die Größe bleibt offen:** Der Schwarzschild-Schatten hängt vom Abstand ab; γ_M ergäbe sich erst bei etwa 9 r_s, ohne
  Grund. Die Sektorlesart von CT-001 gibt γ/2, also die Hälfte.
- **Die Ladung behebt den Faktor 2 nicht:** Drei kohärente Spin-1-Zustände mit Überlappung ½ sind schon von selbst
  gebogen (Phase 3·arccos(1 − 1/√2) − π = 0,6790, drei Massen 1 : 16,2 : 65,9), liegen aber neben den Leptonen.
- **Frame M:** Weil Schatten frame-abhängig sind, die Massen aber nicht, muss der Schatten im Frame M gelesen werden.
  Das gibt dem Guard „Ende im Frame M“ von CT-002 einen Grund (Lesart).

[Erkundung](../notes/research/op3_horizon_shadow_2026_11_15/README.md).

### OP1 mit I1: Tachyon-Frame zählt Stringendpunkte (15.11.2026)

Erkundung (nicht blind) auf Autorentscheidung, mit der zurückgestellten Idee I1. Gesucht war ein Grund, warum der
Materie-Frame alle Spins zählt (γ_M = 0,2375) und der Tachyon-Frame nur j = ½ (γ_T = 0,1274).

- **Kramers ist ausgeschlossen:** Eine Regel über die fixpunktfreie Umkehrwalze würde alle halbzahligen Spins zählen.
  Das gibt γ_L = 1,256 und β = 0,337, weit außerhalb des Fensters.
- **Lesart über I1:** T ist der String-Sektor (T11; γ_string heißt im Companion „string coupling“). Seine
  Punktierungen sind Endpunkte einzelner offener Strings, und die tragen die Fundamentaldarstellung (Chan–Paton),
  also j = ½ mit Gewicht 2. M zählt Kanten des Spin-Netzwerks mit beliebigem j.
- **Was das bindet:** Damit fallen die „eine Querung“ von CT-002, der eine Kern aus OP3 und die Zählung in T auf eine
  Aussage. Die gescheiterte Energiebrücke von r09/r10 wird durch ein Argument aus der Darstellungstheorie ersetzt.

Annahmen bleiben: T = String-Sektor und der Chan–Paton-Schritt. Ein blinder Test folgt nicht; OP1 ist nicht geschlossen.
Auf Autorentscheidung stehen beide Annahmen jetzt als Platzhalter **CT-004** im Gegenterm-Register, mit vier Guards; die
Zählregel erbt sie. **Berichtigung nach Prüfung:** Der Name „string coupling“ für γ_string trägt nichts
(v4.8.0-r03: ABCK-Wert, keine Stringkopplung), und T11 ordnet die Sektoren nach J-Parität, nicht nach Frame. Die Lesart
hängt damit allein an I1; die Spannung steht im Register. Auf Autorenauftrag sind auch die offenen Vorhersagen H15 (m_W), H46 (sin²θ₂₃) und H96 (Ω_M), die
auf dieser Zählregel ruhen, verknüpft und erben dieselben vier Guards; ihre Kriterien bleiben unverändert.
[Rückwärtssuche](../notes/research/op1_i1_string_endpoints_2026_11_15/README.md).

### OP3: Bewachter Kern verdrängt Fluss (15.11.2026)

Idee des Autors, als Erkundung nachgerechnet (nicht blind). Der bewachte Kern des Orbit-Scans (v470/05,
X = S³ ∖ B_ε(K)) wird als flussfreie Kappe auf der Bloch-Kugel der Generationen gelesen.

- **Vorzeichen:** Liegt der Kern im Generationsdreieck, sinkt die Bargmann-Phase unter π/4. Das ist die richtige
  Richtung (drei Massen). Liegt er außerhalb, bricht Koide. Das Vorzeichen folgt also aus der Lage.
- **Lage:** Innerhalb des Dreiecks spielt die genaue Position keine Rolle.
- **Menge:** Verlässt der verdrängte Fluss das Dreieck, gilt φ = π/4 − γ_M/2, die Beziehung von H102. Verteilt er sich
  gleichmäßig, trifft es nicht (0,6795 statt 2/3).

Offen ist, warum der Kern den Raumwinkel γ_M hat.

Drei Nachträge vom selben Tag:
- **Abfluss:** Vollständiger Abfluss ist die Lesart „removed“ des Papers (v470/05: „removed or shielded“). Eine
  entfernte Kappe hat einen Rand, und dann bindet keine Chern-Zahl den Fluss.
- **Neutrinos:** H99 legt die Neutrinos ein Oktant *über* den Oktanten, nicht auf ihn. Beide Sektoren verlieren
  denselben Kern γ_M; die Idee „Ladung legt den Kern ins Dreieck“ ist verworfen.
- **Kugel und Fasern:** Die Kugel B_ε(K) des Papers entfernt keine Faser ganz, bricht aber die Fasern über einer Kappe
  vom Radius 2ε. γ_M entspricht ε = 7,90° (binär) oder einem Volumenanteil γ_M/(4π) des S³ (gewichtet, ε = 25,94°).
- **Zählregel und Literatur:** Die Zählregel legt die Kerngröße nicht fest. Die Geometrie isolierter Horizonte (ABK,
  ENP, geprüft) hat dieselbe Struktur, gibt aber keinen festen Winkel γ_M: Der Defekt hängt von der Horizontfläche ab,
  und das nötige Level 4π/γ_M = 52,9 ist nicht ganzzahlig.
- **Topologie:** Genau ein Kern ist die einzige Zahl, die Biegung erlaubt und keinen freien Parameter hat. Kein Kern
  biegt nicht; ab zwei Kernen gibt es freie Aharonov-Bohm-Holonomien.
- **Berichtigung zu „Abfluss“:** Bei einem Kern kann der Fluss nicht entweichen. Fall A heißt richtig: Der Kern ist
  flussfrei, und der verdrängte Fluss sitzt außerhalb des Dreiecks, etwa am Gegenpol (Dirac-Faden).
- **Umkehrwalze (Hinweis des Autors auf die Enigma-Analogie):** Nach r02 ist die involutive Umkehrwalze antilinear und
  fixpunktfrei. Auf einer Spin-½-Kugel ist eine fixpunktfreie antilineare Abbildung die Antipodenabbildung, sie verlangt
  Θ² = −1, also Fermionen. Liest man den Kern als Umkehrwalze, geht der verdrängte Fluss zum Gegenpol, und das ist genau
  Fall A, für geladene Leptonen wie für Neutrinos. Das ist Lesart; offen bleibt die Größe γ_M.
- **Kerngröße als Frame-Quant:** Liest man den Kern als Flächenquant des Beobachter-Frames, ergibt sich γ_M für alle im
  Materie-Frame gemessenen Massen, auch für Neutrinos (das Paper liest sie dort). Die Kerngröße fällt damit mit OP1
  zusammen: warum M alle Spins zählt (γ_M) und T nur den Boden (γ_T). Das vereinheitlicht die Lücken, leitet aber nichts
  her. Einen blinden Neutrino-Test mit anderem Frame gibt der Bestand nicht her.
[Rechnung](../notes/research/op3_guarded_core_flux_2026_11_15/README.md).

### OP3: Abbildung C⊗S → C⊗H⊗O, die zwei Generationen sitzen am Platz des Spins (15.11.2026)

Erste Abbildung zwischen dem Sedenionen-Rahmen (Ladung über e8, Platzhalter CT-003) und der Dixon-Algebra, als
Rückwärtssuche (Erkundung, nicht blind).

- **Ladungsinhalt:** C⊗S enthält {ν, e⁺, u, d̄} je zweifach.
- **Abbildung:** Farb- und ladungstreue injektive Abbildungen gibt es, als 20-dimensionale Familie; Farbe und Ladung
  legen sie also nicht fest. Die naive Cayley-Dickson-Einbettung erhält die Ladung nicht.
- **Familien-su(2):** Die neutrale su(2) der Sedenionen lässt sich nur auf die Linkswirkung von H abbilden, die in r33
  der Lorentz-Spin ist. Auf den Isospin (Rechtswirkung) und auf die r33-Slotdrehung (Konjugation) geht sie nie. Auch
  beim Spin klappt es nur sektorweise, mit entgegengesetzter Orientierung für Leptonen und Quarks.

**Lesart:** Über Farbe und Ladung verglichen, besetzen die zwei Generationen von C⊗S den Platz der zwei Spinzustände.
Farbe und Ladung allein trennen Generation und Spin nicht, und das schwächt Weg A. H_n entspricht dem Spin-½-Dublett
(Linkswirkung), das r33-Generationstripel dem Vektor Im H unter der Konjugation (Spin 1). Damit ist der Rollentausch
erklärt: Ein Träger, der beides zugleich ist, müsste Spin ½ und Spin 1 auf denselben drei Achsen vereinen.
**Nachtrag „gebogene Achsen“ (Idee des Autors):** Drei Zustände mit Überlappung ½ geben immer K = 2/3. Ihre
Gram-Determinante ist det G = (√2 cos φ − 1)/2, wobei φ die Bargmann-Phase ist.
- **Gerade Achsen (φ = π/4):** det G = 0. Das ist der flache Oktant, liegt in einem Qubit und hat eine Masse null.
- **Gebogene Achsen (φ < π/4):** Die Zustände spannen C³ auf und tragen drei positive Massen. Bei φ = 2/3 rad ergeben
  sich die Lepton-Verhältnisse 1 : 14,38 : 58,97.
- **Die Biegung:** π/4 − 2/3 = 0,1187 rad, das ist der Fluss von CT-001/CT-002 (γ_M/2). Hergeleitet ist er nicht.

[Rechnung und Einschränkungen](../notes/research/op3_cs_dixon_map_2026_11_15/README.md).

### OP3: Keine Quelle für gleiche Kopplungen gefunden (14.11.2026)

Eine Rückwärtssuche (Erkundung, nicht blind) hat nach einer vorhandenen Wirkung gesucht, die
H = −a(Q + R) mit gebunden gleichen Kopplungen liefert. Gefunden wurde keine. Drei Befunde
schärfen die Voraussetzung:

- **Symmetrie:** Native Slotsymmetrien (Permutationen mit Phasen, 1296 Elemente) bilden ⟨D⟩
  stets auf ⟨D⟩ ab, nie auf ⟨τ⟩. Sie können a = b daher nicht erzwingen.
- **Paarwahl:** Unter allen Summen der zwölf Eigenprojektoren der vier Weyl-Untergruppen
  (gegenseitig unverzerrte Basen) wählt jedes gleich gewichtete Paar aus zwei verschiedenen Basen
  den Oktanten-Bezug, mit K_orb = 2/3 und π/4. Das sind alle 54 Paare, denn die Überlappung ist
  stets 1/3. Offen ist also nur die Gleichgewichtung, nicht die Wahl von Q und R.
- **Zählregeln:** Demokratische Zählregeln treffen nicht. Die Eigenwert-1-Linien aller vier Basen
  geben K_orb = 3/5.

Gleichgewicht heißt Selbstdualität: −J(Z + Z†) − h(X + X†) ist bei J = h F-selbstdual. In einer
Z3-Potts-Kette wäre das der kritische Punkt. Eine solche Kette gibt es im Companion aber nicht.
Damit ist die Bezugsauswahl die fünfte Variante mit derselben offenen Voraussetzung, und die Linie
ruht bis zur Entscheidung über H100 oder H102.
Nachtrag nach Durchsicht der übrigen Teilbäume: Die Mischungsrechnung r46/r47 (OP4) benutzt dieselbe Form,
zirkulante Kopplung plus Einslot-Maske. Ihre aus der Chiralitätsabweichung hergeleitete Maske ist nur für Leptonen
ein reiner Einslot-Projektor, W_l = diag(0, 0, −3). In r47-Form gibt sie K_orb = 2/3 bei ε = 1/12 (numerisch).
ε ist in r47 nicht hergeleitet. Die Folgerunden r50 bis r56 haben die lineare Form aber schon widerlegt. In den
exakten Formen braucht der Bezug ε ≈ 0,104, die Mischungsanpassung gibt ε_e ∈ [0,44; 0,82].

Im Gespräch mit dem Autor kamen am 14. und 15.11. Frame-Lesarten hinzu, alle als Erkundung, nicht blind:

- **Balance als Photonengewicht:** Liest man a und b als Frame-Gewichte, gilt K_orb = 2/3 genau bei
  Photonengewichten. P ist lichtartig und damit zu sich selbst orthogonal.
- **Levi-Civita auf den Frames:** Ein Levi-Civita-Symbol auf den Frames wäre genau das Oktanten-Profil. Die
  Frame-Abbildungen bilden aber sl(2, R): Ihr geordnetes Produkt ist nur ±1 und gibt keine Phase.
- **r33 geprüft:** r33 ist nicht der Engpass. Jede Frame-Ebene ist kommutativ, und die native Frame-Triole ist
  eine Transposition, kein Dreierzyklus (r38). Das Levi-Civita-Tripel mit Hurwitz-Zyklus gibt es nativ auf den
  Generationsslots Im H, mit der Frame-Einheit als komplexem i. Dort bricht es aber die Ladung.

Neue offene Frage: ob diese Ladungssperre auch unter der Ladungsachse e8 (CT-003) gilt.
[Rückwärtssuche und Nachweis](../notes/research/op3_action_balance_search_2026_11_14/README.md).

### OP3: Bezugsauswahl durch zwei Energieterme (14.11.2026)

Eine neue, nicht blinde Erkundung prüft eine schwächere Frage als die
aktive Fourier-Herkunft: Kann derselbe Bezug als Energie-Minimum entstehen?
Auf dem gewählten neutralen C³ seien e=(1,0,0), s=(1,1,1)/sqrt(3),
Q=ee† und R=ss†. Die zusätzlich gesetzte Energie H=-(aQ+bR), a,b>0,
hat einen eindeutigen Grundzustand. Bei a=b ist seine Richtung
(1+sqrt(3),1,1); die bekannte S-Bahn liefert das Diagnostikum K_orb=2/3
und die Bargmann-Phase pi/4. Fourier muss dafür nicht aktiv erzeugt werden.

Die Kontrolle mit freien Gewichten zeigt jedoch exakt:
K_orb=2/3 gilt bei positiven Gewichten genau für a=b. Das Austausch-/
Balanceprinzip der beiden Projektoren ist eine neue, noch unbegründete
Voraussetzung. Die Auswahl ist nicht automatisch eine Präparation.
Das feste H bricht S; seine S-Bilder sind keine drei gleichenergetischen
Grundzustände. S-Symmetrisierung verliert bei a=b die nichttriviale Bahn.
Ihre Gram-Matrix hat zudem Rang zwei und eine Nullrichtung, also kein
volles geladenes Leptonspektrum. Ein physisches Massengesetz fehlt weiter.
Symbolisch für alle positiven Gewichtsverhältnisse und separat analytisch
geprüft; keine neue Hypothese, Registry-Eintragung oder Guard-Schließung.
[Herleitung, Symmetriekontrolle und Nachweis](../notes/research/op3_reference_energy_selection_2026_11_14/README.md).

### OP3: Dynamikbrücke über zwei Sonden geprüft (14.11.2026)

Der vorhandene Kanal T_12 benennt eine mögliche Kopplung, legt seine
Generationenmatrix aber nicht fest. Ein zu jeder Zeit tau-erhaltender
Generator kann Fourier nicht als aktive Slotoperation erzeugen; das gilt
auch mit Hilfskanälen bei derselben Gesamtzykluswirkung. Fourier-
Diagonalisierung einer zirkulanten Matrix ist weiterhin ein Basiswechsel.

Zusätzlich analytisch geprüft: Im kanonischen, komplex-linearen,
statischen Vergleich H=[[0,C],[C†,0]] lautet der Rückkehrblock derselben
Sonde cos(T sqrt(CC†)). Er ist hermitesch und kann daher kein unitäres
Fourier mit Eigenwerten 1,-1,i bis auf Gesamtphase sein. Die antilinearen
r44-Verbinder müssten für diese Lesart zuerst passend typisiert werden;
die volle relativistische Gleichung ist damit nicht pauschal ausgeschlossen.
Übertragung zwischen den Sonden ist etwas anderes: C=mu F überträgt
bei T=pi/(2mu) mit Fourier, setzt F aber bereits ein und hat drei gleiche
Singulärwerte. Daraus folgt keine Massenhierarchie.

Offen bleiben der aus der Wirkung bestimmte tau-brechende Generator,
beide physischen Dreierräume und ein begründetes Auswahlgesetz für Zeit
oder Vakuum. Bis dahin ruht die reine Fourier-Herkunftsroute; keine
weiteren Fits derselben freien Kopplungen. OPs und Guards unverändert.
[Quellen und analytische Herleitung](../notes/research/op3_two_probe_fourier_bridge_2026_11_14.md).

### OP3: Trialitätsphasen und direkte Fourier-Sperre (14.11.2026)

Die volle Trialität erlaubt verschiedene farbneutrale Phasen je Slot.
Mit J_0=(L_e7+R_e7)/2 auf der neutralen Ebene und
J_c=(L_e7-R_e7)/2 auf dem farbigen Teil erhält
g_i=exp(alpha_i J_0+beta_i J_c) die Form Re((xy)z), wenn
alpha_0=beta_2-beta_1 und zyklisch sowie sum beta_i=0 (modulo 2pi).
Die g_i kommutieren mit dem gemeinsamen r35-Ladungsoperator Q_8.
Alle 512 infinitesimalen Tensorbedingungen wurden exakt geprüft:
sechs Unbekannte, Rang vier, zweidimensionaler Kern.

D=diag(1,omega,omega²) ist neutral realisierbar, seine volle Hebung hat
aber Ordnung neun: Der Kubus ist neutral eins und farbig ein nichttriviales
Farbzentrum. S=diag(1,omega,omega) ist nur bis auf eine gemeinsame neutrale
Phase realisierbar; diese Phase ist auf dem Gesamtträger nicht global.
Auf Q_8=0 erscheinen die konjugierten neutralen Phasen, durch Inversion
ebenfalls realisierbar. Die Winkel werden damit zugelassen, nicht ausgewählt.

Die aktive Fourier-Operation selbst kann die ursprüngliche Trialitätsform
bei dieser neutralen Einbettung nicht erhalten: Der Wert an (1,0,0) ist
null, nach Fourier jedoch 1/(3sqrt(3)). Auch eine Gesamtphase behebt die
Sperre nicht; sie gilt ebenso für den komplexifizierten Q_8=0-Dreierraum.
Damit ist diese reine Symmetrieroute ausgeschlossen. Offen bleibt eine
begründete Dynamik oder Operatorbrücke, die die Slots mischt und die Form
nicht erhalten muss. Kein Koide-Nachweis, keine neue Hypothese oder
Guard-Schließung. [Herleitung und exakter Lauf](../notes/research/op3_triality_slot_phases_2026_11_14/README.md).

### OP3: Native Herkunft der Fourier-Operation (14.11.2026)

Analytische Erkundung, nicht blind: Auch beliebige komplexe Summen der
Slot-Permutationen tau und P erhalten die gleichmäßige Slotgerade
s=(1,1,1)/sqrt(3). Die Fourier-Matrix bildet s dagegen auf e_0 ab und liegt
daher außerhalb dieser Algebra. Kohärente Summen der Permutationen allein
schließen die in r13.6 benannte Lücke nicht. Die zusätzliche Uhr
D=diag(1,omega,omega²) verlässt diese Algebra bereits.

Eine native unitäre Operation U wäre bis auf Gesamtphase als Fourier
festgelegt, wenn sie beide Regeln U tau U†=D^-1 und U D U†=tau erfüllt.
Die erste Regel allein lässt relative Eigenraumphasen frei; F²=P allein
hat ebenfalls andere unitäre Lösungen. Ein Basiswechsel zu Fourier-Moden
begründet keine aktive Operation relativ zur festgehaltenen Phase S.
Offen bleiben die native Uhr, ihre Vertauschungsoperation, S und die
Bezugsauswahl. Die Schranke betrifft den skalaren Permutationsraum,
keine bereits ausgewertete volle Trialitätswirkung. Nächste Pflicht ist
deren Darstellung auf einem gemeinsamen farb- und ladungstypisierten
Slotraum. Keine neue H-Nummer oder Guard-Schließung; H100/H102 bleiben offen.
[Herleitung und Geltungsgrenzen](../notes/research/op3_fourier_native_gate_2026_11_14.md).

### OP3: Elastische Strings mit fester Gesamtlänge (12.11.2026)

Die Autorenidee wurde als zusätzliches Längenmodell untersucht:
sum ell_i=L und E=(1/2)sum k_i ell_i². Das eindeutige Minimum hat
ell_i proportional 1/k_i. Unter der zusätzlichen Auslese sqrt(m_i)
proportional ell_i liefern gleiche Steifigkeiten K=1/3. Ein um den
Faktor 4+3sqrt(2) weicherer String neben zwei gleichen liefert exakt
K=2/3, aber zwei gleiche Massen. Der Faktor ist aus dem Ziel rückgerechnet.
Für K>1/2 muss ein String länger als die beiden anderen zusammen sein;
drei kürzeste paarweise Torusverbindungen scheiden daher aus.
Eine konkrete Netzgeometrie mit Wicklungen sowie eine unabhängige
Elastizitätsregel bleiben offen. Keine native Herleitung oder OP-Schließung.
[Analytische Erkundung](../notes/research/op3_string_length_exploration_2026_11_12.md).

### OP3: Rückwärtsdiagnose mit gemessenen Leptonmassen (12.11.2026)

Die ausdrücklich beauftragte Rückrechnung verwendet CODATA-2022-Werte
für Elektron/Myon und den PDG-2025-Tauwert 1776,93±0,09 MeV. Die
H18-Torusbedingung m_tau≤m_mu+m_e scheitert an 1776,93 gegenüber
106,16937 MeV: Fehlbetrag 1670,76063 MeV, rund 94,03 Prozent der
Tau-Masse. Positive generationsabhängige Multiplikatoren derselben
Dreiecksroute müssten notwendig eine Streuung f_max/f_min≥16,73675
haben; eine gemeinsame Frame-Normierung kann das nicht leisten.
Die volle Torus-Gram-Matrix scheitert separat an Rang≤1 gegenüber drei
positiven Zielmassen. Aus den Messwerten folgt K≈0,66666446; Koide wird
nicht als exakt vorausgesetzt. Die Massendaten bestimmen nur ein Spektrum,
keine eindeutige native Kopplung. Bekannte-Daten-Erkundung mit gespeichertem
Skript und geprüftem Laufmanifest, keine Vorhersage oder OP-Schließung.
[Eingaben, Rechnung und Grenzen](../notes/research/op3_mass_backsolve_2026_11_12/README.md).

### OP3: Frameabhängige Massen und kanonische Rückauslesung (12.11.2026)

Die Frame-Frage ist bereits in r84/r85 konkret behandelt: Der vollständige
komplexe Spinorboost erhält den antisymmetrischen Massenterm,
$S^{\mathsf T}\varepsilon S=\varepsilon$. Unter der dort festgelegten
zweiten Lesart tragen Kinetik und Massenterm die gemeinsamen Gewichte
$k=a-b$ und $p=a+b$. Für k>0 ergibt kanonische Normierung
$D_{\mathrm{eff}}=(p/k)D$, bei Materiegewichten also $\gamma D$.
Das skaliert alle Fermionmassen gemeinsam und erzeugt keine Hierarchie.
Die Reduktion zweier Lesarten zu einem Feld ist dabei kein allgemeiner
M/P-Frame-Wechsel. Eine bloße imaginäre Phase einer komplexen
Dirac-Kopplungsmatrix verändert ihre positiven Singulärwerte nicht.
Am Photon-Endpunkt k=0 ist diese Normierung undefiniert.
Generationsabhängige kinetische Gewichte oder relative Kopplungen könnten
andere Verhältnisse ergeben, sind auf den nativen Leptonzuständen jedoch
noch nicht ausgewertet. OPs und Guards unverändert.
[Quellenprüfung und Herleitung](../notes/research/op3_frame_mass_normalization_2026_11_12.md).

### OP3: Komplexe Kreuzprodukte und Grenze der vollen Gram-Matrix (12.11.2026)

Die Literatur kennt bereits ein SU(3)-angepasstes komplexes Kreuzprodukt:
Das gewöhnliche epsilon-Kreuzprodukt wird komplex konjugiert und ist dann
antilinear in beiden Eingängen. Seine Farbkomponenten dürfen nicht mit
Generationenslots gleichgesetzt werden. Die Oktonionen liefern außerdem
ein siebendimensionales Kreuzprodukt mit G2-invarianten Strukturkonstanten.
Auf den imaginären Anteilen des farbfesten Torus verschwindet es, weil
diese alle entlang e7 liegen. Der äußere Flächentensor ist davon verschieden.

Die im Chat vorgeschlagene positive hermitesche Matrix
$H_{ij}=\sum_{c,d}(A_i)_{cd}\overline{(A_j)_{cd}}$ behält mehr Korrelationen
als ihre Diagonale. Auf dem bisherigen zweidimensionalen Slotträger sind
aber alle A_i proportional zu derselben Zweiform: $H=2ss^{\mathsf T}$.
Damit hat H höchstens Rang eins. Seine Eigenwerte liefern dort unter einer
zusätzlichen Masseninterpretation keine drei positiven Massen. Dies
schränkt den Vorschlag ein; OPs und Guards bleiben unverändert.
[Herleitung, Quellen und Grenzen](../notes/research/op3_epsilon_hermitian_review_2026_11_12.md).

### OP3: Analytischer Ausschluss der H18-Torusroute (12.11.2026)

Auf dem farbfesten r15-Torus gilt für die rechte Gram-Auslesung exakt
$\mu_i=2\sin^2(\alpha_j-\alpha_k)$. Die drei Werte können positiv und
verschieden sein. Unter dem zusätzlichen H18-Massengesetz
$m_i=\kappa\sqrt{\mu_i}$ sind die Massen jedoch proportional zu den
Sehnenlängen der drei Punkte $e^{2e_7\alpha_i}$ und erfüllen deshalb
eine Dreiecksbedingung. Auch die Massenwurzeln erfüllen diese Bedingung;
daraus folgt $1/3\leq K\leq1/2$. Bei drei positiven Massen ist die obere
Ungleichung strikt; bei ausschließlich verschwindenden Massen ist K
undefiniert. Koide $K=2/3$ ist für diese Route unabhängig von der
Phasenauswahl ausgeschlossen. Ein Auswahlpotential auf demselben Torus
oder eine gemeinsame Skala kann das nicht ändern. Andere Massengesetze
und Träger werden dadurch nicht allgemein ausgeschlossen. Analytische
Erkundung/Selbstprüfung, kein neuer blinder Test; OPs und Guards unverändert.
[Beweis und Grenzen](../notes/research/op3_gram_torus_bound_2026_11_12.md).

### OP3: Konkrete rechte Gram-Auslesung gefunden (12.11.2026)

Der r33-Zweig definiert tatsächlich drei nichtlineare Auslesungen eines
Trialitätstripels: Aus der quaternionischen Gram-Matrix werden drei
imaginäre Komponenten und deren Quadratsummen gebildet,
$\mu_i=2(\|x_j\|^2\|x_k\|^2-\langle x_j,x_k\rangle^2)$.
Diese Funktionen sind auch auf dem r15-Konfigurationsraum auswertbar.
Sie liefern skalare Labels, keine drei linearen Masseneigenzustände.
Die reine Drei-Slot-Ablage ist unter der linken Spinorwirkung nicht
abgeschlossen (schon $i\cdot i=-1$); die Gram-Invarianz gilt auf dem
größeren Quaternionträger. Positive reelle Quadratsummen und die
komplex-bilineare Boost-Fassung sind dabei zu unterscheiden.
Der historische Massentest H18 mit $m_i\propto\sqrt{\mu_i}$ bleibt
für seine geprüften Potentialfamilien widerlegt. Offen sind Auswahl,
Massenskala und native Operatorbindung. Nächster Schritt ist die
analytische Einschränkung dieser Auslesung auf den farbfesten r15-Torus.
[Quellen und Selbstprüfung](../notes/research/op3_dixon_gram_bridge_2026_11_12.md).

### OP3: Spektrale Schnittstelle und Trialitäts-Massenbrücke (12.11.2026)

Der Abgleich mit der ursprünglichen spektral-zu-Masse-Schnittstelle bestätigt
die bereits dokumentierte Identifikationslücke: R_m benennt einen Übergang
nach Closure und Transport, wertet aber keine Trialitätskonfiguration aus.
Die Generationenzerlegung fordert eine zulässige Aufspaltung, konstruiert
jedoch keine drei Zustände. Auch die Higgs-Vermittlung liefert dort keine
generationenaufgelöste Kopplung. Für Masseneigenzustände fehlen die konkrete
Abbildung in einen linearen physikalischen Zustandsraum und die native
Operatorwirkung; für drei Auslesungen fehlen drei definierte Funktionen
mit Einheiten und physikalischer Bedeutung. Drei Funktionen auf dem
farbfesten Torus sind möglich, aber dadurch weder ausgewählt noch als drei
Teilchenzustände identifiziert. Nächster Quellenauftrag ist der vorhandene
rechte Dixon-/Gram-Zweig und seine mögliche Trägerbindung. OP3 und die
Guards bleiben offen bzw. unverändert; kein neuer Fit oder MMA-Beleg.
[Quellenabgleich](../notes/research/op3_triality_mass_bridge_2026_11_12.md).

## Lokaler v4.11.0-Kandidat

Der Kandidat baut auf v4.10.0 und dem Forschungsstand `ec9b2b8` auf. Sein neuer Koide-Abschnitt trennt die bedingte Überlagerung von Massenwurzeln, die exakte Polrechnung bei endlicher Lücke und die Frage nach einem nativen Erzeugungsmechanismus. Bei der Modelllücke 68 sind unter 2 bis 16 gleich gewichteten Beiträgen nur 15 möglich, bei Lücke 100 sind es 10 bis 16. Das ist eine Rückrechnung aus den Leptonmassen. Die physikalische Zahl der Auslesungen und die native Lücke bleiben offen.

**Quellenstand: 7.11.2026, GitHub `main` bei cf48496 plus Runden r70 bis v4.9.0-r86 und v4.10.0-r01 bis r11.** Diese Seite fasst den aktuellen Stand zusammen; sie ist kein neuer Beweisaudit. Was im Companion insgesamt steht, beschreibt die [Inhaltsübersicht](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Inhalt); die Ergebnisse aller Runden nach Themen die [Forschungslinie](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungslinie). [Quellenkarte](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Versionen-und-Quellen).

## Bedingte Ergebnisse

Die v4.9.0-Linie enthält unter anderem bedingte Cartan-Vergleiche, endliche Normal-Inversen und Quellgesetze, Koide-bezogene Gleichnormbedingungen sowie Untersuchungen zur HC-Massenidentifikation und Generationenkopplung. Voraussetzungen und Einschränkungen stehen in den jeweiligen Abschnitten und Analysen. Ein endlicher Inversen- oder Kompatibilitätssatz liefert für sich weder regionale PDE-Existenz noch native physikalische Identifikation.

## Jüngste Korrekturen auf der 4.10-Basis

Die [Basisrevision](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_base/README.md) archiviert zurückgezogene Aussagen, korrigiert bekannte Fehler und kennzeichnet offene bzw. umgedeutete Aussagen. Historischer Text ist zusammen mit seinem aktuellen Status zu interpretieren.

Die [Layer r63–r68](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r63_r64/README.md) unterscheiden Zählregeln und prüfen deren Frame-Deutung. Dokumentiert wird insbesondere:

- `thm:k-values` mit $k(\gamma_{\mathrm{BI}})=0$ widerspricht `thm:frame-offset`. Dieser Widerspruch ist nicht neu: v4.9.0-r09 hat ihn bereits festgestellt und aufgelöst, indem `thm:frame-offset` nur vom strukturellen Faktor $\gamma_L$ spricht. r66 korrigiert die fehlende Zitierung in r64 und erweitert die Statusnotiz.
- In der Zähllesart liegt der Frame-Unterschied in $\gamma$; die Zuordnungen für $\hbar$ und $G$ benötigen eine andere Begründung.
- Die Photon-Planck-Skalierung $\gamma_L^{-3/2}$ und der Vakuumquotient $\gamma_L^5$ werden durch diese Lesart nicht gestützt.
- Im Hawking-Abschnitt wird eine Tachyonzählung dem austretenden Photon zugeordnet. r65 ergänzt hierzu Statusnotizen im Haupttext.
- In der Zähllesart ist der strukturelle Faktor eine feste Zahl; die beiden Zählregeln sind diskret und liefern keinen stetig driftenden lokalen Frame-Faktor (r66). Die Drift-Lesarten aus r08/r09 sind ohnehin durch Atomuhren ausgeschlossen.
- Zu Einsteins „größtem Fehler“ (`rem:einstein-blunder`, r67): Die Bemerkung und die Feldgleichung in `rem:omega-bsym` setzen $\beta_{\mathrm{sym}}^2$ auf $\Lambda$, `thm:dark-energy` setzt denselben Wert auf die Materie ($\Omega_M=\beta_{\mathrm{sym}}^2$). In der Zähllesart ist $\Lambda$ als Krümmung frame-unabhängig; erklärbar wäre höchstens der Anteil $\Omega_\Lambda=2\gamma_T/(\gamma_M+\gamma_T)\approx0{,}698$, und nur für die heutige Epoche. Offen bleibt, warum ein Zählanteil einem Energieanteil entsprechen soll.
- Unabhängige Nachrechnung (r68): Die Zahlen von H47 und r63–r67 bestätigen sich. Einschränkung: Die Zähllesart funktioniert nur mit der U(1)-Behandlung der Horizontzustände ($\gamma\approx0{,}2375$). Die als besser begründet geltende SU(2)-Behandlung ergibt $\gamma\approx0{,}274$ und $\beta_{\mathrm{sym}}\approx0{,}604$, außerhalb des Leptonfensters. Die registrierte Vorhersage H46 bleibt mit dem ungerundeten Wert gültig.

Das sind Einschränkungen bestimmter Argumente, keine allgemeine Widerlegung jeder möglichen Gravitationstheorie.

## OP5: Vakuumterm, Frames und Neutralität (r69)

Der Autor hat vom 25. bis 27. Oktober mit einem weiteren Sprachmodell an OP5 gearbeitet; die Notizen liegen unter `analysis/` (Prefix `OP5_`). [Layer r69](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/b12adf5fc0a69d32e0405b78dfb505c3b9bbea44/notes/research/v4_10_0_r69/README.md) bindet sie ein. Alle Prüfskripte ließen sich reproduzieren, neun Aussagen wurden mit eigenem Code nachgerechnet. Jede positive Aussage der Serie ist bedingt (Vergleichsmodell, gewählter Zeuge oder zwei Stichpunkte). Festgehalten wird:

- Ein passiver, invertierbarer Frame-Wechsel skaliert einen Bilanzdefekt nur; er kann ihn nicht beseitigen. Die Ersetzung von $\gamma_L$ durch $e^\eta$ schließt die historische Bilanz nicht.
- „Neutral“ hat drei verschiedene Bedeutungen: Mittelpunkt zweier Skalenframes; gleichgewichtige Mischung eines Zustands mit seinem Tachyonbild ($I/2$, Etikett P); flussfreier Beobachter zweier Nullströme (Stress $\mathrm{diag}(\rho,\rho,0,0)$, kein Vakuumtensor). Sie dürfen nicht gleichgesetzt werden.
- Keine der geprüften Routen legt den absoluten Vakuumterm fest. Ein gemeinsamer Energieversatz ist bei festem Hintergrund unbeobachtbar; im alternativen affinen Vergleichsmodell löst ein Zweig die Feldgleichungen für jede Konstante.
- Der Lichtkegel der Sondengleichung kommt aus der Clifford-Struktur, nicht aus Masse-, $M_{16}$-, triadischen oder HC-Termen. Kegeldaten legen weder eine absolute Skala noch das Gewicht eines Vakuumterms fest.
- Mit der verbundenen Querauslese $E=\tfrac12 Dj$ gilt $T=\tfrac12 Rj$. Torsionsfrei und mit gewöhnlicher Einstein-Vakuumgleichung folgt $\Lambda_{\mathrm{geom}}=0$, wo $j\neq0$: ein Ausschluss unter diesen Voraussetzungen, keine Aufhebung von Vakuumenergie.
- Drei Fehler im Hauptkorpus wurden gefunden: `rem:regularization-B` (Reihenentwicklung und Vorzeichen des Gegenterms falsch; der Wert 0,940 stimmt nicht), `thm:dirac-probe` und `prop:three-compatible-readings` stützen die Uhrskala auf das archivierte `thm:gue-selfdet`, und das Korollar „Cosmological constant revisited“ gibt für dieselbe Größe null und $\gamma_L^5$ an. Alle drei sind seit der 4.10-Konsolidierung korrigiert bzw. mit Statusvermerk versehen (siehe unten). Der in r69 genannte richtige Wert 1,689 war selbst falsch; richtig ist 1,686953 (r70).

OP5 bleibt in der exakten Form offen; die lokale Detektorschließung $\mathrm{OP5}_{\mathrm{eff}}$ ist davon nicht berührt.

## 4.10-Konsolidierung, H48 und Λ als Mischung (r70)

Am 29. und 30. Oktober hat das zweite Sprachmodell den Forschungskandidaten direkt weitergeschrieben; Runde r70 übernimmt das in die lokale Gesamtquelle und verbucht es.

- **Korrekturen im Hauptkorpus.**
  - Die Regularisierung lautet jetzt $R(\tau) = -1/\tau + 1 - \tfrac{11}{24}\tau + \dots$ mit Gegenterm $-\log(\varepsilon/\mu)$. Der endliche Teil bei $T = 0{,}393$, $\mu = 1$ ist 1,686953 und hängt von der gewählten Skala $\mu$ ab. Das alte Ziel 0,893 ist zurückgezogen.
  - Statusvermerke stehen jetzt an der Dirac-Sonde, an den drei Lesarten der fermionischen Sonde, am Λ-Korollar, an der Verschränkung als gemeinsamer Eigenzeit (eine gemeinsame Uhr beweist allein keine Verschränkung) und an der alten Vorhersageliste.
  - Die Faser $S^7$ war als Gruppe „$\supset G_2 \supset SU(3)$“ beschriftet. Das ist falsch und entfernt: $G_2$ ist die Automorphismengruppe der Oktonionen, $SU(3)$ der Stabilisator einer imaginären Einheit.
- **Neuer Abschnitt „States, Mediators and Clock Comparisons“.**
  - **Vermittler:** Quanten- und Relativitätsauslesung eines gemeinsamen Trägers werden nur über einen Vermittler mit ausdrücklichen Beweispflichten verbunden.
  - **Feld-Dublett:** Das reale Dublett $[E\,|\,B]$ lässt sich lokal aus seiner Gram-Matrix und drei Orientierungsparametern vollständig zurückgewinnen. Der normierte Zustand allein verliert Skala und Flussrichtung.
  - **Uhren:** Zwei Uhren mit festen Raten stimmen nach einer Kalibrierung $\tau = at_a = bt_b$ überein; dafür braucht es keine zweite Quantenzeit.
  - **Numerik:** Die numerische Verträglichkeit der Feldgleichungen erreicht an drei Punkten die vierte Ableitungsordnung. Das ist keine Lösung auf einem Gebiet.
- **H48 (Vorab-Test, widerlegt).** Getestet wurde, ob $\beta_{\mathrm{sym}}$ als eingefrorene Länge des Materie/Tachyon-Zustands aus einer Dynamik folgt.
  - Der eingefrorene Wert hängt an Expansion und Dichte, nicht nur an einem Ratenverhältnis.
  - Ein Einstein–Cartan-Spinterm koppelt nicht, weil der Zustand in der dichten Phase senkrecht zur Chiralitätsachse liegt.
- **Λ als Mischung über Sektor-Kreuzungen (Erkundung).** Keine der 26 Lesarten trifft besser als Zufall. $\Omega_M = \beta_{\mathrm{sym}}^2 \approx 0{,}302$ bleibt die beste Zahl (Planck 2018 −1,9σ, DESI DR2 +0,5σ).
  - Festgehalten wird eine Identität: $\beta^2$ ist das Verhältnis der beiden Eigenwerte des Materie/Tachyon-Zustands.

Nichts davon schließt OP5 oder ändert die Guards.

## OP5: Struktur des Vergleichssystems und eine exakte Eichsymmetrie (r71)

Am 2. November hat der Autor die OP5-Arbeit dort fortgesetzt, wo das zweite Sprachmodell aufgehört hatte (Commit `cf48496`): ein auf 70 Stellen genauer Feldkeim bis zur fünften Ordnung im festen Vergleichsmodell, die zusätzliche Bedingung $\Omega$ an die dritten Ableitungen und eine Zählung bei Grad 5, die je nach Schwelle 1, 0 oder −1 ergab. Runde r71 hält fest:

- **Der Keim ist unabhängig bestätigt.** Zwei eigene Implementierungen ohne gemeinsamen Code mit dem anderen Modell zeigen, dass der Keim das vollständige System $R = (F, G, dg)$ bis Grad 3 erfüllt. Dazu gehört auch der Teil $G$, der vorher nur vom anderen Modell geprüft war.
- **Die −1 ist ein Rechenartefakt.** Mitgezählt wurde eine Richtung, die die Grundregel „der Rand eines Randes ist null“ verletzt. Sauber gezählt kommen mit dem gespeicherten $\Omega$ bei Grad 5 vier neue Klassen heraus, nicht 0 oder 1.
- **Die Struktur dahinter.**
  - Das System lässt eine freie Funktion von vier Variablen unbestimmt.
  - $\Omega$ ist für diese freie Richtung blind und bringt neue Information nur für Wellen auf dem Lichtkegel der rekonstruierten Geometrie oder in zwei besonderen Ebenen.
- **Die freie Funktion ist eine exakte Eichsymmetrie.** Sie verschiebt das Feld entlang des Polarwinkels $\vartheta$. Der Hintergrund des Modells hängt nur von $t$, $r$ und $\varphi$ ab: Die Masse ist $h(t, r)$, die Verbindung ist $A = M(t)\,d\varphi$. Deshalb ändert keine $\vartheta$-Umparametrisierung die Gleichungen.
- **H49 (Vorab-Test, widerlegt).** Vermutet war, dass abseits des Äquators schon bei den zweiten Ableitungen eine versteckte Bedingung auftaucht. Das trifft nicht zu. Die Prämisse, ein Term $\propto z/\rho^2$ breche die Freiheit, war falsch.
- **H50 (Vorab-Test, widerlegt).** Gefragt war, ob $\Omega$ über die $\vartheta$-Richtung auf $\Psi$ zurückwirkt (Frage des Autors). Das tut es nicht: $\Omega$ ist eichinvariant und ändert sich unter allen geprüften Verschiebungen um höchstens $10^{-10}$.

Folgerung: Vor einem Existenzsatz nach Cartan–Kuranishi muss die $\vartheta$-Eichung festgelegt werden. Die Symmetrie gehört zum gewählten Hintergrund; ein Hintergrund, der von $\vartheta$ abhängt, würde sie brechen. OP5 bleibt offen, die Guards sind unverändert.

## OP5: Die ϑ-Eichung, ein Cartan-Test und vier versteckte Bedingungen (r72)

Am 3. November hat der Autor den nächsten Schritt aus r71 angestoßen: die $\vartheta$-Freiheit festlegen und dann prüfen, ob das System vollständig ist. [Layer r72](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r72/README.md) hält fest:

- **Die Eichung.** Als Bedingung dient, dass eine Komponente des Stroms, $\Psi^\dagger K_2\Psi$, eine vorgegebene Funktion des Ortes ist. Sie reagiert auf die $\vartheta$-Verschiebung und legt diese damit eindeutig fest. Auf der Ebene des Symbols ist jede solche Wahl gleichwertig. Die Eichung nimmt genau die freie Funktion heraus und sonst nichts.
- **H51 (Vorab-Test, bestätigt).** Der Cartan-Test prüft, ob die Gleichungen höherer Ordnung nichts Neues mehr erzwingen (Involutivität). Für das geeichte Symbol ist das ab Ordnung 6 der Fall, bei Ordnung 4 und 5 noch nicht – genau wie vorab aus dem Wachstum der Dimensionen vorhergesagt. Danach bleibt keine freie Funktion von vier Variablen mehr übrig; formal hängen die Lösungen von 14 Funktionen von drei Variablen ab, also von Anfangsdaten auf einer Fläche.
- **Formale Integrabilität: drei Tests ungültig (H52–H54).** Ein involutives Symbol reicht nicht; zusätzlich dürfen beim Fortsetzen der Taylorreihe keine neuen Bedingungen auftauchen. Alle drei Tests dazu sind nach ihren eigenen Kriterien ungültig, jedes Mal wegen eines Fehlers in der Testplanung. Was sie trotzdem zeigen:
  - Die gespeicherten Koeffizienten fünfter Ordnung des Keims lassen sich nicht fortsetzen; sie erfüllen die einmal abgeleitete $\Omega$-Bedingung nicht. Für Prüfungen muss die fünfte Ordnung frei bleiben.
  - Über dem reparierten Keim bis Ordnung 4 ist mit den Gleichungen bis Grad 6 alles sauber: Die Freiheitsgrade stimmen genau mit dem geeichten Symbol überein.
  - Mit den Gleichungen vom Grad 7 kommen **vier zusätzliche Bedingungen an die sechsten Ableitungen** hinzu (848 statt 852 Freiheitsgrade).
- **Warum genau vier (Erkundung).** Die Spencer-Kohomologie des Symbols gibt an, wie viele versteckte Bedingungen höchstens möglich sind. Für das geeichte Symbol ist bei Ordnung 5 Platz für genau vier, bei Ordnung 4 für keine. Eine Fehlerschranke (Satz von Weyl) zeigt, dass die gemessenen 848 nicht durch Rechenfehler entstanden sein können. Inhaltlich sind es damit genau vier; formal bestätigt ist das nicht.

Folgerung: Das geeichte Symbol ist involutiv, das geeichte System aber nach allem Anschein bei Ordnung 6 nicht formal integrabel. Nächster Schritt: an einem zweiten Grundpunkt vorab prüfen (H55), dann die vier Bedingungen ausdrücklich bestimmen, ins System aufnehmen und den Cartan-Test wiederholen. OP5 bleibt offen, die Guards sind unverändert.

## OP5: Die vier versteckten Bedingungen bestimmt (r73)

[Layer r73](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r73/README.md) bestätigt und bestimmt die vier Bedingungen aus r72:

- **H55 (Vorab-Test, bestätigt).** Auch an einem zweiten Ausgangspunkt (Ableitungen vierter Ordnung um 50 % geändert) kommen mit den Gleichungen vom Grad 7 genau vier Bedingungen an die sechsten Ableitungen hinzu. Das geeichte System ist bei Ordnung 6 also nicht formal integrabel. Einschränkung: Ein Teil der Rechnung hängt nur von den Ableitungen bis Ordnung 2 ab und ist an beiden Punkten gleich.
- **Was die vier Bedingungen sind (Erkundung).**
  - Echte Gleichungen sechster Ordnung; mit ihnen hat das vollständige Symbol bei Ordnung 6 477 statt 481 Dimensionen.
  - Sie betreffen nur lichtartige Wellen, also Wellen, deren Richtung auf dem Lichtkegel der rekonstruierten Geometrie liegt. Für jede solche Richtung legen sie genau eine von sieben möglichen Polarisationen fest.
  - Welche der vier Bedingungen dabei greift, hängt quadratisch von der Wellenrichtung ab, und zwar über genau die vier Quadriken, die auf den beiden besonderen Ebenen aus r71 verschwinden.
  - Lesart: Es sind die „Krümmungsreste“ der vier Beziehungen $q\,d_k\,\Omega$ aus r71. Auf der Ebene des Symbols sind diese Beziehungen Identitäten; mit den Termen niederer Ordnung bleibt von jeder eine Bedingung sechster Ordnung übrig. Das passt zur Spencer-Zahl $H^{5,2} = 4$.
- **Cartan-Test des erweiterten Symbols: zwei Tests ungültig (H56, H57).** Bis Ordnung 7 ist das Ergebnis sauber: 477 und 594 Dimensionen, bei Ordnung 6 nicht involutiv. Ab Ordnung 8 reicht die Rechengenauigkeit nicht: Ein einzelner sehr kleiner Wert entscheidet, ob das Symbol bei Ordnung 7 oder 8 involutiv wird. Ursache ist, dass $\Omega$ von einem älteren Keim stammt (Abweichung etwa $10^{-7}$), die vier Bedingungen vom reparierten.

Nächster Schritt: ein konsistenter Datensatz am reparierten Keim ($\Omega$ und die vier Bedingungen) mit höherer Genauigkeit, dann den Cartan-Test wiederholen. OP5 bleibt offen, die Guards sind unverändert.

## OP5: Konsistente Daten und eine Genauigkeitsgrenze (r74)

[Layer r74](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r74/README.md):

- **Konsistente Daten (H58, ungültig nach Kriterium).** $\Omega$ wurde am reparierten Keim neu bestimmt, mit derselben Methode wie die vier Bedingungen. Mit diesen konsistenten Daten ergibt sich: Das um die vier Bedingungen erweiterte Symbol wird erstmals bei Ordnung 8 involutiv; formal bleiben 12 Funktionen von drei Variablen. Der Wert 724 aus H57 war ein Artefakt. Weil fünf Rangentscheidungen knapp unter der festgelegten Schwelle lagen, ist der Test formal ungültig.
- **Obergrenze für weitere Bedingungen (Erkundung).** Die Spencer-Kohomologie des erweiterten Symbols lässt Raum für bis zu vier weitere versteckte Bedingungen an siebten und drei an achten Ableitungen. Ob sie auftreten, ist offen.
- **Warum die Rechnung hier an eine Grenze stößt (Methodenprüfung).** Das Symbol aus den Grundgleichungen allein ist numerisch gut gestellt. $\Omega$ und die vier Bedingungen wirken aber nur auf lichtartige Wellen und sind als Gleichungen fast Folgen der Grundgleichungen; ihr eigener Anteil hat nur ein Gewicht von etwa $10^{-8}$. In normaler Rechengenauigkeit lassen sich ein bis zwei solcher Stufen trennen, nicht drei. Eine stufenweise Elimination spart Speicher, löst das aber nicht.
- **Ebene Wellen (Erkundung).** Der Versuch, die Symbolräume aus ebenen Wellen auf dem Lichtkegel aufzubauen, trägt nicht: Die Wellen erreichen die bekannten Dimensionen nicht ganz; der Symbolmodul hat Vielfachheiten.

Nächster Schritt: entweder die ganze Rechenkette mit höherer Genauigkeit oder eine Umformulierung, die die Vielfachheiten berücksichtigt. OP5 bleibt offen, die Guards sind unverändert.

Nachtrag (3. November, Erkundung): Ein erster Lauf auf parallelen GitHub-Runnern hat die Symbolräume des eingefrorenen Symbols bis Ordnung 12 gerechnet. Alle bekannten Werte kamen genau wieder heraus; neu sind $\dim g'_{10}, g'_{11}, g'_{12} = 1065, 1246, 1441$, mit konstanten zweiten Differenzen 14 wie nach H51 erwartet. Einzelheiten unter [Parallele Rechnungen](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Parallele-Rechnungen).

## OP5: Hohe Genauigkeit, formale Integrabilität am Keim und Kovarianz (r77)

[Layer r77](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r77/README.md): Am 3. und 4. November wurde die ganze Rechenkette in hoher Genauigkeit wiederholt (160 bzw. 70 Stellen). Die entscheidenden Eliminationen liefen parallel auf GitHub-Runnern. Danach ging es um Anknüpfungen an die Physik.

- **Genau vier versteckte Bedingungen (Erkundung).** Die Lücke zwischen echten Werten und Rauschen beträgt $10^{58}$. Das erweiterte Symbol hat die Dimensionen 477, 594, 723, 865 bei Ordnung 6 bis 9. Es ist erstmals bei Ordnung 8 involutiv, mit den Charakteren 723, 130, 12, 0.
- **Keine weiteren versteckten Bedingungen (H59, bestätigt).** Die Fasern der 7- und 8-Jets sind 594 und 723, also genau so groß wie das Symbol; die Gegenprobe bei 6-Jets ergibt 477. Damit ist das System am Keim formal integrabel. Seine allgemeine formale Lösung hängt von 12 Funktionen dreier Variablen ab.
- **Sechs masselose Moden (H60, bestätigt).** Je Lichtrichtung gibt es genau 6 reelle Polarisationen, außerhalb des Lichtkegels keine. Die 12 Anfangsdaten sind also 6 masselose Moden.
- **Kein Weyl- oder Majorana-Typ (H61, widerlegt).** Liest man Ψ als drei Dirac-Spinoren mit der üblichen Spin-Wirkung, haben die Moden keine feste Händigkeit und keine feste Helizität.
- **Keine Symmetrie bei festem Hintergrund (H62 und H63, widerlegt).** Das Symbol ist nur unter Skalierung invariant. Schon der dynamische Teil F hat keine Lorentz-Symmetrie. Das ist strukturell zu erwarten: Ψ am Keim steht selbst im Hauptsymbol. Die Sonderebenen Π₀, Π₁ entstehen im G-Teil (r71).
- **Die Konstruktion ist kovariant (H64, bestätigt; zweiter Lauf, nicht blind).** Transformiert man Jets und Hintergrund mit, bleibt R auf Symbolebene unverändert. Das gilt unter beliebigen linearen Koordinatenänderungen und unter inneren Lorentz-Transformationen von Ψ; die Residuen liegen bei höchstens $4\cdot10^{-10}$. Hält man den Hintergrund fest, bricht die Kovarianz mit 0,26. Die Lorentz-Brechung kommt also vom Hintergrund (Ψ am Keim, die Felder A und h), nicht von einem Baustein des Modells.

Nächster Schritt: prüfen, ob auch Ω, θ, die Eichung Ψ†K₂Ψ = S und die vier Bedingungen kovariant sind, und klären, woher der Hintergrund A, h kommt. OP5 bleibt offen, die Guards sind unverändert.

## OP5: Kovarianz auf Werteebene und die Eichung (r78)

[Layer r78](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r78/README.md):
- **R ist vollständig kovariant (H66, bestätigt; nicht blind).** Auch mit allen Termen niedrigerer Ordnung und außerhalb der Lösungsmenge bleibt R unter linearen Koordinatenänderungen und inneren Lorentz-Transformationen unverändert. Die Residuen liegen bei höchstens $2\cdot10^{-11}$. Hält man den Hintergrund fest, steigen sie auf 57 bzw. 1200. Damit ist auch Ω kovariant, denn es wird allein aus R abgeleitet.
- **Die Eichung zeichnet eine Richtung aus (H65, ungültig nach Kriterium).** Wie vorhergesagt bleibt Ψ†K₂Ψ = S nur unter so(1,2) erhalten, also unter der Drehung um y und den Boosts entlang x und z. Teil (a) von H65 wurde ungültig, weil die Kontrollschranke zu streng gewählt war; H66 holt ihn nach.
- **Folge:** Die vier versteckten Bedingungen stammen aus R zusammen mit der Eichung. Sie sind deshalb höchstens unter so(1,2) kovariant. Offen ist, ob ihre Zahl und ihre Lage auf dem Lichtkegel von der Wahl der Eichung abhängen.

OP5 bleibt offen, die Guards sind unverändert.

## OP5: Die vier Bedingungen sind eichunabhängig (r79)

[Layer r79](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r79/README.md):
- **Gleiche Bedingungen in fünf Eichungen (H67, bestätigt).** Die hochgenaue Rechnung der 6-Jet-Faser wurde für fünf Eichungen wiederholt. Neben der bisherigen Eichung (y-Strom) waren das die Dichte Ψ†Ψ, der z-Strom, Ψ†Q₃Ψ und der Lorentz-Skalar Ψ̄Ψ. Jede Eichung lief als eigener Job auf einem GitHub-Runner.
- In allen fünf Fällen hat die Faser die Dimension 477 (20 Ω-Folgerungen und 4 Bedingungen). Auf dem Lichtkegel gibt es 6 Polarisationen, außerhalb keine. Die Lücken liegen bei mindestens $4\cdot10^{56}$.
- **Folge:** Zahl und Lage der vier Bedingungen hängen nicht von der Eichung ab, auch nicht bei der kovarianten Eichung Ψ̄Ψ. Mit r78 gehören sie damit zum kovarianten Inhalt des Systems. Die Lorentz-Brechung kommt nur noch vom vorgegebenen Hintergrund (Ψ am Keim, A, h).

Nächster Schritt: eine eigene Dynamik für den Hintergrund. OP5 bleibt offen, die Guards sind unverändert.

## OP5: Der Hintergrund kommt nicht aus den Spinoren; Abschluss des Zweigs (r80)

[Layer r80](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r80/README.md):
- **Fierz-Erkundung.** Am Keim liegen alle drei Spinorblöcke im regulären Dirac-Sektor (Yvon–Takabayasi-Winkel ≤ 0,07°). Die Blöcke 0 und 1 strömen mit v = +x/t, Block 2 entgegen (γ = 1,25); alle Spins zeigen entlang der Azimutrichtung, die auch Eichung und Hintergrund auszeichnen.
- **H68 widerlegt.** Geprüft wurde in der Metrik des Modell-Koframes, ob A = M(t) dφ Yang–Mills auf span(λ₂, λ₄, λ₆) mit dem Farbstrom als Quelle erfüllt und h Klein–Gordon mit der Yukawa-Quelle Ψ̄(Y⊗1)Ψ, jeweils mit einer Kopplung. Residuen: Yang–Mills 0,955, Klein–Gordon masselos 0,995, massiv 0,826; schon der Wert am Keim scheitert. Die Quellen sind rund 10³-mal zu klein, die Spinorströme liegen fast ganz in anderen Farbrichtungen. Kontrollen (Bianchi-Identität, exaktes □h, Keimresiduum) gültig. In der flachen Metrik scheitert es ebenso.
- **Abschluss (Autorentscheidung 4.11.).** Das Vergleichssystem hat damit keine innere Quelle für seine Lorentz-Brechung; sie kommt von einem Hintergrund, den es nicht selbst erzeugt. Der Zweig r71–r80 ist geschlossen; seine Ergebnisse bleiben gültige lokale Aussagen über diese Konstruktion, nicht über das QSC-Modell.

Nächster Schritt eine Ebene höher: Bestandsaufnahme der bisherigen Wirkungsansätze und der Mindestanforderungen an eine gemeinsame Dynamik. OP5 bleibt offen, die Guards sind unverändert.

## Die Brücke des Zählprinzips, und die Zählregel als frame-abhängiges Flächenquantum (Runde v4.10.0-r10)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r10/README.md): Geprüft wurde die offene Brücke aus r09: Zählt der Tachyon-Frame nur die kleinste Flächenanregung, weil er „am Boden sitzt“?
- **Die Zählgleichung ist eine Unruh-Statistik (r10.1):** Nach dem lokalen ersten Gesetz (Frodden–Ghosh–Perez) hat ein Durchstoßpunkt mit Spin j für einen Beobachter im Abstand ℓ die Energie γ·a(j)/ℓ, die Unruh-Temperatur ist 1/(2πℓ). Im Exponenten fällt ℓ heraus. Alle statischen Beobachter zählen gleich.
- **T sieht dieselbe Statistik (r10.2):** Die Tachyon-Abbildung vertauscht mit dem Boost und lässt das Vakuum fest (r07). Der Boden aus r63 ist eine Eigenschaft eines Tachyon-Teilchens, nicht des Zustands am Horizont. **Korrektur zu r09.2:** Die Brücke in P2 trägt so nicht.
- **Die Zählregel als Flächenquantum (r10.3):** Sehen beide Frames dieselbe Statistik und dieselbe Geometrie und erfüllen beide S = A/4, bleibt nur ein frame-abhängiges Flächenquantum: γ_M = γ_BI, γ_T = γ_string, Verhältnis γ_L = 1,8647. Das kleinste Flächenquantum wäre im T-Frame um γ_L kleiner, Fläche und G bleiben gleich. Ein Grund dafür ist nicht bekannt; die drei Vorhersagen am γ_L-Kern (H15, H46, H96) hängen an dieser Annahme.
- **Parallele Prüfung (r10.4):** Die OP5-Rekonstruktion mit einem anderen Sprachmodell (Notizen `op5_spin_selection_audit`, `op5_common_state_access`, `op5_projector_spin_bridge` vom 6.11.) kommt zum selben Urteil und ergänzt: Unschärfesättigung allein wählt j = ½ nicht aus (auch |1,1⟩ sättigt), der Tachyon-Boden enthält j gar nicht, und ein passiver Beschreibungswechsel kann keine Spinsektoren entfernen. Die Sonderstellung aus H98 bleibt unberührt.

## Einordnung der OP5-Quellenrekonstruktion mit einem anderen Sprachmodell (Runde v4.10.0-r11)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r11/README.md): Der Autor hat am 6./7.11. mit Codex die Herkunft von OP5 bis zum Kern zurückverfolgt (Notizen `op5_*_2026_11_06.md`, `qsc_back_to_basic_idea_2026_11_06.md`, `qam_*_2026_11_06/07.md`, Paket `qam/tex/qam-physics.sty`). Die Runde hält den Inhalt fest, rechnet die tragenden Formeln mit eigenem Code nach (k219, 31 von 31 bestätigt) und ordnet sie gegen r05–r10 ein. Kein Test, keine neue H-Nummer.
- **Autorentscheidung (r11.1):** Die historische Herleitung der OP5-Aufgabe (spektraler Term → metrische Wirkung → nackter Λ-Term → Auslöschung durch Θ und R) ist als Grundlage ausgesetzt; Wirkung und Skala waren nie hergeleitet. Neue Arbeitsfrage: Welche unabhängig definierte Messgröße lässt sich begründet aus dem Kern auslesen? Die Einheit von M, T und P ist die zu prüfende Hypothese, kein vorausgesetztes Ergebnis.
- **Was die Rekonstruktion zeigt (r11.2):** Der Quelle–Rückweg-Satz gilt als bedingtes Schema, eine native Route ist nicht instanziiert; das Mittel `m = (f + b)/2` verliert die Zweiginformation. Registerverhältnis `q = λ₋/λ₊`, Ausflussanteil der Kaskade, γ-Kontrast und Ω_M haben verschiedene Nenner; die Kaskade r31 setzt β² ein und stabilisiert es nur. Eine explizite Feldfamilie gleicher Skala und Orientierung trägt jedes q, und Energiegewichte machen aus q jeden Anteil. Unschärfesättigung wählt m = ±j, nicht j = ½; die Spinmengen {½} und {½, 1} geben γ = 0,1274 bzw. 0,2018. Der Chiralitätsprojektor vertauscht mit der Tachyon-Abbildung und liefert keine verschiedenen M/T-Masken. Dualität verbindet s > 0 und s < 0 gleichen Betrags, nicht s ≠ 0 mit s = 0; das Kompensatorbild ist nicht lichtartig.
- **Verhältnis zu r05–r10 (r11.3):** kein Widerspruch. Präzisiert werden r05.3(i) („OP5-Kern lokal geschlossen“ heißt: als bedingtes Schema geschlossen, native Route offen) und r05.3(ii) (die Λ-Auslesung ist die zusätzliche Gleichsetzung q = Ω_M aus H96; r31 leitet die Zahl nicht her, wie schon K1 in r08). H98 bleibt; die Projektorprüfung bestätigt r10.3 von der inneren Seite.
- **QAM als Frame-Schnittstelle (r11.4):** `qam-physics.sty` führt Physikprofile (etwa ART, QM) und Übergänge nur mit deklarierter Abbildung und Zielformel; 34 Softwarefälle sind Buchführungs-, keine Physiktests. r07.2 ist eine solche Konversion; r10.3 heißt in dieser Sprache: Das T-Profil unterscheidet sich vom M-Profil durch sein Flächenquantum, eine erzeugende Abbildung ist nicht bekannt.
- **Lesart-Kandidat (r11.5, nachträglich):** Für ein nicht lichtartiges Feld ist `1/r = cosh 2η` der gewöhnliche Lorentzfaktor zwischen zwei Beobachtern gleicher Feldskala mit entgegengesetztem Energiefluss; bei `r = 1/γ_L` ist der Boost ins flussfreie Profil gerade β_sym. Das ist eine mögliche Stelle für den offenen Grund aus r10.3, keine Identifikation mit M und T. Der fehlende Anteil 3/4 beim Mitteln der Drehrichtungen ist der Faktor aus r27.

## Die Zählregel je Frame: Sonderstellung (H98) und ein Prinzip (Runde v4.10.0-r09)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r09/README.md): Nach r08 ist die Zuordnung der Horizontzählungen zu den Frames die am stärksten belastete Annahme (M alle Spins mit Gewicht 2, T nur j = ½).
- **H98 bestätigt (vorab festgelegt, nicht blind gegenüber den Daten):** In einem vorher festgelegten Raum natürlicher Zählregeln (Spinbereiche: alle, halbzahlig, ganzzahlig, nur ½, nur 1; Gewichte 2 oder 2j + 1; 36 Paare) trifft nur das gewählte Paar zugleich das Leptonfenster, m_W (2σ) und Ω_M (2σ). Leptonfenster und Ω_M lassen je zwei Paare zu, erst m_W wählt eindeutig. Das SU(2)-Paar der Literatur verfehlt alle drei. Ein zufälliger Dreifachtreffer ist von der Größenordnung weniger Prozent; weil die m_W-Beziehung selbst nachträglich gefunden wurde, ist das keine Signifikanz im strengen Sinn.
- **Ein Prinzip (Erkundung, nicht blind):** Ein Frame zählt nur Zustände, die (P1) die Unschärfe sättigen und (P2) zu seiner Energiebedingung passen: M hat alle Anregungsstufen, T relaxiert zum Boden und erreicht nur die kleinste Fläche (Brücke: lokales erstes Gesetz am Horizont, E ∝ A). P wählt im Regelraum genau das bestätigte Paar. Damit ist die Zählregel nicht hergeleitet, aber auf zwei Lesarten mit eigenem Grund zurückgeführt. Ungeprüft ist die Brücke in P2 (Teilchenenergie am Boden gegen Horizontenergie eines Beobachters).

## Annahmen des Companion und Abhängigkeit der offenen Vorhersagen (Runde v4.10.0-r08)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r08/README.md): Nach dem Vorbild von Dorau–Much (wenige, offen gesetzte, unabhängig begründete Annahmen) eine Bestandsaufnahme. Kein Test, keine Vorhersage.
- **Gravitation unter den Gewichten (r08.1):** Der Verdacht, die zweite Lesart ((a − b)·S_M) und die Photon-Gewichte der Gravitation (a = b) setzten die Quelle der Materie auf null, trifft nicht zu. Die Summe a − b entsteht nur im nicht gewählten Gebiet G1. Unter G2 gilt nach dem Urknall a·S_M; die Photon-Gewichte betreffen die Gravitationswirkung und geben G_eff = (a/a_g)·G, einen gemeinsamen Faktor. Stillschweigend vorausgesetzt war dabei: Alle Felder tragen nach dem Urknall dasselbe Gewicht (Annahme U; sonst verschiedene aktive Gravitationsmassen bei gleicher träger Masse). Sie ist jetzt ausgesprochen. Die Grenze aus r07 (massive Felder) betrifft nur die Zeit vor dem Urknall.
- **Annahmenliste (r08.2):** jede Annahme mit Herkunft und Kategorie: V vorher mit eigenem Grund, R nachher als Auswahl oder Reparatur, K Fehlerkorrektur, A Arbeitsannahme, L Literatur, S stillschweigend. Das eingefrorene Dynamik-Programm W1/W2 hat sieben R/A-Einträge in zwei Tagen; keiner geht in die offenen Vorhersagen ein.
- **Worauf die offenen Vorhersagen ruhen (r08.3, QAM):** Alle vier haben den Status „Lesart“. H15 (m_W), H46 (θ₂₃ ∈ [0,49; 0,50]) und H96 (Ω_M) hängen am selben Kern: den beiden Literaturwerten γ_BI, γ_string, der Zuordnung der Zählregeln zu den Frames (U(1) statt SU(2)) und der Lesart von γ_L als Lorentzfaktor. Mit der SU(2)-Zählung der Literatur (γ_L ≈ 2,15) ergäben sich m_W = 82,69 GeV und Ω_M = 0,365. Nur H42 (θ₂₃ ≤ 0,54) ist von diesem Kern unabhängig. Die vier Vorhersagen sind also zwei unabhängige Prüfungen, nicht vier. Am stärksten belastet ist die Zählregel je Frame (OP1); sie herzuleiten stärkte drei Vorhersagen zugleich.

## Die Kette im Tachyon-Frame, und warum der Vorfaktor ¼ unerreichbar ist (Runde v4.10.0-r07)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r07/README.md): Der Autor fragte, ob der Companion die Herleitung von Dorau–Much (r06) intern abbilden kann. Geplant war ein Test; die Vorwissen-Suche zeigte, dass das Ergebnis analytisch feststeht. Daher eine Erkundung, keine Hypothesennummer.
- **Korrektur zu r06.5:** $z = E + iB$ ist das Feld, $z \mapsto iz$ die elektromagnetische Dualitätsdrehung ($E \mapsto -B$, $B \mapsto E$), eine Abbildung im Feldraum. Sie vertauscht mit der ganzen Lorentzgruppe (v4.8.0-r20.1). Der Boost bleibt ein Boost; $z \mapsto iz$ ist nicht die Wick-Rotation. Die Aussage in r06.5 war falsch.
- **Die Kette im T-Frame (r07.2):** Für das freie Maxwell-Feld gibt die Herleitung im Tachyon-Frame dieselbe Einstein-Gleichung wie im Materie-Frame. Gründe: Die Dualität ist eine Symmetrie, lässt das Vakuum fest und vertauscht mit dem Boost (also mit der Modulargruppe); die relative Entropie ist darunter invariant; der Energie-Impuls-Tensor ist in $z$ hermitesch und damit dualitätsinvariant. Das Vorzeichen wechseln nur die bilinearen Größen $s = z \cdot z$ (Lagrangedichte, $E \cdot B$). Gravitation ist für das Maxwell-Feld damit frame-blind; aus der Lesart von r64 wird für diesen Fall ein Satz. Neue Physik ist es nicht. Numerische Kontrolle k217.
- **Buchführung (r07.3):** In der QAM trägt die interne Einstein-Gleichung dieselben Eingaben wie bei Dorau–Much (lokale Flachheit, Flächengesetz).
- **Warum Gewinn 1 gelingt und Gewinn 2 nicht (r07.4):** Die Frame-Abbildung ist eine Symmetrie; sie liefert Gleichheiten zwischen den Frames, aber keinen Wert. Der Vorfaktor des Flächengesetzes ist ein absoluter Wert. Die beiden Zählungen des Companion sind auf ihn kalibriert: $\gamma_* = N\kappa$ für $S = A/(N\ell_P^2)$, mit einer kombinatorischen Konstante $\kappa$. Im Verhältnis $\gamma_L = \kappa_{\mathrm{DL/M}}/\kappa_{\mathrm{ABCK}} = 1{,}8647$ fällt $N$ heraus, ebenso in $\beta_{\mathrm{sym}}$ und $\Omega_M = \beta^2$. Alles, was der Companion aus den Zählungen baut, ist genau der Teil, in dem die Normierung verschwindet. Mit diesen Eingaben ist der Vorfaktor grundsätzlich nicht herleitbar; der Companion erbt die Barbero–Immirzi-Mehrdeutigkeit. Nötig wäre ein absoluter Wert von $\gamma$ aus der eigenen Struktur. Die $1/4$ des Hopf-Punkts (r17) damit gleichzusetzen wäre eine Einzelzahl-Gleichsetzung ohne Mechanismus und wird nicht vorgeschlagen.

## Einstein-Gleichungen aus relativer Entropie: Literaturbezug (Runde v4.10.0-r06)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r06/README.md): Der Autor wies auf die Arbeit von P. Dorau und A. Much (Leipzig) hin, *From Quantum Relative Entropy to the Semiclassical Einstein Equations*, Phys. Rev. Lett. 136, 091602 (2026), arXiv:2510.24491. Die Runde hält fest, was dort gezeigt und was vorausgesetzt wird, und wo es die Auslesungen des Companion berührt. Es ist eine Erkundung der Literatur, kein Test und keine neue Vorhersage.
- **Was das Paper zeigt:** Am lokalen Rindler-Horizont ist die relative Entropie (Araki) zwischen Vakuum und einer kohärenten Anregung eines Skalarfelds gleich dem Energiefluss über den Horizont. Grund: Die Modulargruppe des Vakuums ist der Lorentz-Boost (Bisognano–Wichmann), das Vakuum ist dort thermisch (KMS, Unruh). Mit dem *vorausgesetzten* Flächengesetz $S = \delta A/4$ und der Raychaudhuri-Gleichung folgen die semiklassischen Einstein-Gleichungen. $\Lambda$ bleibt eine beliebige Integrationskonstante. Das Vakuum ist dabei Bezugszustand, keine Energiequelle; die Pressefassung „Gravitation aus Vakuumenergie“ verkürzt.
- **Entropiefaktor = Gravitationskopplung (r06.2):** Gibt eine Horizontzählung $S = c\,A/4$, dann folgt aus derselben Kette $G_{\mathrm{eff}} = G/c$. Die beiden Zählungen des Companion (nur $j = 1/2$ bzw. Domagala–Lewandowski/Meissner) unterscheiden sich bei gleichem $\gamma$ um $\gamma_L = 1{,}8647$ (v4.8.0-r03 F11a). Zählten Tachyon- und Materie-Frame mit demselben $\gamma$, sähen sie verschiedene Newton-Konstanten. Ein gemessenes $G$ verlangt, dass jeder Frame das $\gamma$ benutzt, bei dem seine Zählung $S_{\mathrm{BH}}$ trifft. Das ist die Lesart von r64 (Frame-Unterschied in $\gamma$, nicht in $G$).
- **Λ frei (r06.3):** wie im Companion seit v4.10.0-r03 und r05; stützt die Einordnung „Λ ist nicht Teil der Dynamik“, ist aber kein Erfolg des Companion.
- **Vorzeichen (r06.4, nachträglich):** Aus $S_{\mathrm{rel}} \ge 0$ folgt anziehende Gravitation; das deckt sich mit der Korrektur von W1 in v4.10.0-r01. Keine Herleitung von W1 (dort Spinoren und Torsion).
- **Frames (r06.5; in r07 als falsch korrigiert, siehe oben):** Unter der Tachyon-Abbildung $z \mapsto iz$ wird der Boost eine Drehung. Die KMS-Periode $2\pi$ ist im euklidischen Bild genau der volle Drehwinkel; der Companion hat diese Brücke selbst (Wick-Rotation in thm:artqft). Ob $z \mapsto iz$ diese Wick-Rotation ist, ist offen; präzise Frage: Gibt es einen Zustand, dessen Modulargruppe das Tachyonbild des Boosts ist?

## Rückschau vom Kern, OP5 neu geordnet, Λ als Auslesung (Runde v4.10.0-r05)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r05/README.md): Anlass war die Beobachtung des Autors, dass man „immer nur ein wenig danebenliegt, aber sehr viel aus der Struktur entsteht“.
- **Gravitonen am Urknall:** Mit Materie-Gewichten wäre ΔN_eff ≈ 3,6. Der Autor legte Photon-Gewichte für die Gravitation fest. Die Nachrechnung zeigt aber, dass das nur lange Wellen unterdrückt; die Energie entsteht bei kΔ ≈ 0,76, und es bleibt ΔN_eff ≈ 2,6. Eine Abschneidegrenze x_c ≲ 0,13 wäre eine weitere Wahl. ΔN_eff am Urknall wird als offenes Problem geführt.
- **Rückschau:**
  - Gegen Messdaten gibt es bisher keine bestätigte blinde Vorhersage; bestätigt ist nur innere Mathematik.
  - Was „funktioniert“, ist großenteils bekannte Physik, die der Companion aufnimmt (Dixon, Furey, Einstein–Cartan, Boyle–Finn–Turok).
  - Neu ist die Frame-Lesart. Ihre Aussagen sind Gleichsetzungen einzelner Zahlen; bei so vielen Konstanten sind nahe Treffer zu erwarten.
  - Seit r81 fielen etwa zwölf Entscheidungen, meist als Reparatur.
- **OP5 neu geordnet (Autorentscheidung):** Im Kern ist OP5 die Umkehr-Schließung I(OP1) = I(OP5_sym) (lokal geschlossen). Λ ist dort eine *Auslesegröße*, Ω_Λ : Ω_M = (1 − β²) : β² als Verzweigung der Kaskade, keine dynamische Vakuumenergie. Die Suche nach einer Λ-Dynamik (OP5-Serie ab Ende Oktober, W1/W2) beantwortete eine Frage, die der Kern nicht stellt. Diese Linie ist jetzt ein eigener, eingefrorener Zweig.
- **Epoche „heute“ (Autorentscheidung) und H96:** Ω_M = β_sym² = 0,30185 ohne freien Parameter, vorab festgelegt. Prüfung am ersten Ω_m aus DESI DR3 (BAO allein) oder Euclid. Bekannte Werte (DESI DR2 0,2975 ± 0,0086, Planck 0,3153 ± 0,0073) sind offengelegt und zählen nicht.
- **Dynamik:** Die einzige Dynamik für das Verhältnis ist die r31-Kaskade. Eine Brücke zur kosmischen Zeit fehlt. Die einfachste Brücke ohne freien Parameter (Vakuum zerfällt mit der Rate β²H in Materie) ist an DESI DR2 BAO ausgeschlossen (**H97 widerlegt**, χ² = 105); ΛCDM bei Ω_M = β² passt (χ² = 10,9).

## Vakuumterm mit Tachyon-Zweig, Bosonen am Urknall (Runde v4.10.0-r04)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r04/README.md): Ein letzter Versuch, Λ aus der Struktur zu holen (I3: Λ als Folge der Dunkle-Materie-Rechnung).
- **Gebiet G1 (Erkundung):** Unter der zweiten Lesart gibt es keinen tachyonischen Zweig. Massive Felder geben Staub, Λ ist ein freies Vielfaches von V_min. I3 braucht den tachyonischen Zweig als eigene Freiheitsgrade.
- **Autorentscheidung, dann zurückgenommen:** Der T-Zweig wurde als eigene Freiheitsgrade zugelassen, mit dem bekannten Preis: Quanten negativer Energie und Vakuumzerfall (H76). Nach den beiden folgenden Befunden hat der Autor das zurückgenommen.
- **Feste Gewichte (Erkundung):** Die Mischung ist ein einziges Fluid mit konstantem w = −b/(3a). Für Ω_Λ ≈ 0,69 fehlt zur Rekombination die dunkle Materie um den Faktor ~10⁵. Ausgeschlossen.
- **H95 widerlegt:** Auch ein frei strömendes Zweig-Gas erreicht nirgends zugleich die dunkle Materie zur Rekombination und w ≈ −0,7 heute (0 von 144 000 Gitterpunkten).
- **Bosonen am Urknall (Abschätzung):** Mit Δ ≲ ℓ_P entsteht eine Planck-heiße, nichtthermische Bosonen-Strahlung ohne Fermionen, ρ ≈ g·0,0051·k_max⁴.
- **Prüfdaten:** H15, H42, H46 weiter offen. Offengelegt: Das PDG-Weltmittel 2026 für m_W (Mai 2026) war vor H15 veröffentlicht, wurde dort aber nicht als bekannt genannt (0,13σ, kein Test).
- **Stand:** I3 ist in beiden geprüften Formen gescheitert. Λ bleibt eine Eingabe. OP5 bleibt offen.

## Fermionen und Bosonen am Urknall, Vakuumterm unter G2 (Runde v4.10.0-r03)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r03/README.md): Was folgt aus dem Urknall-Übergang unter G2 für die übrigen Felder und für Λ?
- **Fermionen (Erkundung):** Die gewichtete Dirac-Gleichung wird von ψ = c^{−1/2}χ exakt gelöst. Fermionen werden am Urknall nicht erzeugt, sie gehen exakt CPT-gespiegelt hindurch, mit dem Faktor ±i·β_sym. Bei einer Gleichung erster Ordnung lässt sich das Gewicht wegskalieren, bei Skalaren und Eichfeldern nicht.
- **H94 bestätigt:** Die Norm der Bosonen geht von +1 (lange Wellen) nach −1 (kurze Wellen), mit genau einer Nullstelle; dazwischen ist der Übergang nicht normerhaltend. Fermionen haben exakt −1.
- **Autorentscheidung Δ ≲ Planck-Länge:** Alle Moden unterhalb der Planck-Skala gehen normerhaltend hindurch: Bosonen mit n = 0,404 je Mode, Fermionen CPT-gespiegelt. Der nicht unitäre Bereich liegt an der Planck-Skala, die gesamte erzeugte Bosonen-Energie bleibt offen.
- **Drehsinne (Erkundung):** exakt konjugiert, M(L̄) = [[d̄, b̄], [c̄, ā]]. Daraus folgen |C₊| = |C₋| und die Produktregel aus r85 mit Korrekturterm.
- **Λ unter G2 (Erkundung):** Weder die Mischung (I3, nur Staub), noch tachyonische Kondensation (I4, das Bild sieht −V und läuft davon), noch das Geist-Kondensat (nur vor dem Urknall) gibt nach dem Urknall einen Vakuumterm. Λ = a·V_min bleibt frei.
- **Korrektur:** Eine punktweise Identifikation des T-Felds mit dem Bild des M-Felds bräuchte eine nicht festgelegte Richtung und einen Ursprung und ist für a ≠ b quantenmechanisch unvereinbar. Die daraus abgeleiteten Randbedingungen am Urknall entfallen. G2 ist eine Aussage über die Wirkung mit unabhängigen Daten vor dem Urknall.

## Asymptotik der Urknall-Beimischung (Runde v4.10.0-r02)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r02/README.md): Unter G2 ist der Urknall ein Übergang von der Tachyon- zur Materie-Lesart. Eine Mode bekommt dabei eine Beimischung C, die für kurze Wellen abfällt (r85). r86 fand den Abfall nahe e^{−πkΔ} mit einem unerklärten Vorfaktor. Drei vorab festgelegte Tests klären das, alle mit offengelegten formalen Mängeln.
- **H91 (ungültig nach Kriterium a, Planungsfehler):** Die Werte bis kΔ = 60 sind gesichert. Glatte Fits tragen nicht, die lokale Steigung ist wellig und erreicht bei 60 erst 3,026. |C| ist für beide Drehsinne gleich (nachträglich).
- **H92:** Am Pol t₀ = iπΔ/2 hat das Gewicht w = e^{Ls} eine wesentliche Singularität. Das lokale Problem hängt nur von λ = L·kΔ/2 ab und gibt C ≈ r(λ)·e^{−πkΔ}. Bestätigt: Die Wellen stecken in r, |r(λ̄)| = |r(λ)|, und der Born-Grenzfall stimmt. Verfehlt: Es bleibt ein fester Faktor von etwa 0,54.
- **H93 (vorab hergeleitet):** **ln|C| = −πkΔ + c√(kΔ) − ½ln(a/b)**, c = 2√π Γ(3/4)/Γ(1/4)·Re√L = 1,809. Der Exponent kommt von der Lage der Singularität, der Wurzelterm von der wesentlichen Singularität (WKB am Pol vierter Ordnung, Betafunktion), die Konstante von der adiabatischen Amplitude zwischen den Gewichten vor und nach dem Urknall. Gemessen: Steigung auf 0,013 %, keine weitere Konstante, volles Problem auf ≤ 0,009. Formal ungültig wegen einer Genauigkeitskontrolle (Drehsinn +, kΔ = 600: 1,4·10⁻⁵ statt ≤ 10⁻⁶); für Drehsinn − gültig und bestätigt.
- **Stand:** Die Abschneideskala ist etwa 1/(πΔ), verschoben nur um einen Faktor e^{1,8√(kΔ)}. Δ bleibt frei. OP5 bleibt offen, die Guards sind unverändert.

## Volle Einstein-Gleichung von W1 und Vorzeichen der Gravitation (Runde v4.10.0-r01)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r01/README.md): Erste Runde nach dem Release v4.10.0. Sie schließt die Lücke, die r86 offen ließ, mit einem vorab festgelegten Test (H90, nicht blind). Gerechnet wurde an allgemeinen Punkten dreier zufälliger gekrümmter Hintergründe, alle Felder als Taylor-Jets bis zur dritten Ordnung (drei Weyl-Felder, Maxwell-Feld).
- **H90 bestätigt:** Die Cartan-Gleichung wird von ω = ω̃ + K gelöst, mit total antisymmetrischer Kontorsion K ∝ κ ε j. Die Variation nach dem Vierbein ergibt auf den Feldgleichungen genau die Einstein-Gleichung mit der Quelle T^eff = T^Bel − g L_W + T^Maxwell plus Vier-Fermionen-Term, voll nichtlinear und symmetrisch. Die Quelle ist erhalten, ∇̃^μ T^eff_μν = 0, wie die Bianchi-Identität verlangt (Reste ≤ 4·10⁻¹⁵). Negativkontrollen (ohne Vier-Fermionen-Term, Spinoren außerhalb der Feldgleichung) geben Reste der Größe 0,1–1.
- **Vorzeichenbefund:** W1 war mit +(1/2κ)∫e R in der Signatur (+, −, −, −) aufgeschrieben. Damit gilt G̃ = −κT: Die Gravitation stößt positive Energie ab. Eine Gegenprobe im schwachen Feld mit Wolfram (G_00 = 2∇²Φ) bestätigt, dass G̃ = +κT Anziehung bedeutet. Die frühere Kontrolle gegen den Hehl–Datta-Wert hatte nur den Betrag 3/16 geprüft.
- **Autorentscheidung (6.11.):** W1 wird auf **S_grav = −(1/2κ)∫e R** korrigiert (wie bei Landau–Lifschitz). Dann gilt G̃ = κT, der Vier-Fermionen-Term ist **+(3/16)κ j·j**, sein Beitrag zur Quelle T^(4f) = −(3κ/16) j² g (Λ-Form, negativ, Höhe ∝ j²).
- **Korrekturen (nur Vorzeichen):** r81.1(b) und r86.2: Torsionsterm +(3/16)κ j·j statt −. r86.3: Der homogene Zustand zweier entgegengesetzter Spins hat ρ = p = −(3κ/16) n² < 0, die aus der Einstein–Cartan-Theorie bekannte negative Spin-Energiedichte; die Korrektur r86.4 ist im Vorzeichenteil zurückgenommen. **r82.4:** Der Torsions-Paarkanal ist abstoßend; ein Kondensat an der Planck-Skala und die daraus geschätzte ν^c-Majorana-Masse mit See-saw entfallen. Nicht betroffen sind H69–H86 im Übrigen (H75 war schon mit Newtonscher Anziehung gerechnet, H76 hängt nur an κ⁴).
- **Stand:** Die Feldgleichungen von W1 sind jetzt vollständig unabhängig hergeleitet. W1 erzeugt weiterhin keinen Vakuumterm; der ganze Tensor eines homogenen Zustands ist steif mit negativer Energie, kein Λ. **Zurückgestellte Idee I3:** Auslöser berührt (negativer Λ-förmiger Vier-Fermionen-Anteil). OP5 bleibt offen, die Guards sind unverändert.

## Unabhängige Prüfung mit Wolfram: Urknall-Beimischung und Feldgleichungen von W1 (Runde r86)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r86/README.md): Die Rechnungen von r81 bis r85 stammen aus Python- und sympy-Skripten derselben Sitzungen. Am 5. und 6. November wurden sie mit einem zweiten, unabhängigen System (Wolfram Language) nachgerechnet bzw. aus den Definitionen neu hergeleitet. Alle drei Tests sind nicht blind, weil die Sollwerte bekannt waren.
- **H87 (Gegenprobe zu H86):** Die Zahlen von H86 stimmen auf mindestens 5·10⁻⁷ (a bestätigt), die Formeln des scharfen Übergangs symbolisch (c bestätigt, β/α = 0,53634, n = 0,40382). Für kurze Wellen wurde entlang einer Linie unterhalb der Singularität bei iπΔ/2 integriert, das ist gut konditioniert (|C| bis 10⁻³⁷). Die Steigung von ln|C| zwischen kΔ = 20 und 30 ist 2,956, 5,9 % unter π (b widerlegt wie formuliert, Kriterium 3 %). Nachträglich: Ein Fit mit Potenzvorfaktor (kΔ)^p e^{−s·kΔ} gibt s ≈ π (3,15 bzw. 3,08). Die Abschneideskala ist also etwa 1/(πΔ); Δ bleibt frei.
- **H88 bestätigt:** Die Feldgleichungen von W1 folgen aus den Definitionen: Der Erzeuger ist kovariant, die Elimination aller 24 Kontorsionskomponenten gibt für zwei Weyl-Spinoren genau L_eff = −(3/16)κ j·j (wie r81), die Weyl-Gleichung mit Strom- und Torsionskopplung ist exakt, die Ward-Identität (Stromerhaltung) gilt.
- **H89 bestätigt:** Der Energie-Impuls-Tensor von W1: Der Vier-Fermionen-Anteil allein hat Λ-Form, T^(4f) = (3κ/16) j² g, aber mit nicht konstanter Höhe. Für einen homogenen Zustand aus zwei entgegengesetzten Spins ist der ganze Tensor steife Materie, ρ = p = (3κ/16) n² > 0. Die Variation nach dem Vierbein in erster Ordnung ist genau der negative Belinfante-Tensor und symmetrisch. Zwei Fehler im Prüfcode wurden gefunden, offengelegt und behoben; sie lagen nicht in W1.
- **Korrektur zur W1-Notiz:** Das Vorzeichen von ρ hängt am Zustand, nicht an einer Konvention (hier positiv). „Nicht wie Λ“ gilt für den ganzen Tensor, nicht für den Vier-Fermionen-Term allein. „W1 erzeugt keinen Vakuumterm“ (r81) bleibt.
- **Offen:** die volle nichtlineare Einstein-Gleichung und die Bianchi-Identität (zu groß für die Laufzeitgrenze von etwa 100 s). **Zurückgestellte Idee I3** (Λ als Folge der Dunkle-Materie-Rechnung): Auslöser „weitere Λ-Rechnung“ durch H89 berührt, dem Autor vorgelegt. OP5 bleibt offen.

## Massen, Epoche τ*, Urknall als CPT-Übergang (Runde r85)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r85/README.md):
- **H82 (nicht blind):** Majorana- und Dirac-Massenterme sind unter dem komplexen Boost invariant und tragen. Nach kanonischer Normierung wachsen α, Fermionmassen und G mit γ, die Higgsmasse und die Planck-Länge mit √γ; die W-Masse und der Weinbergwinkel bleiben. Das Muster hängt nur an der Zahl der Ableitungsterme. Mit r19 stimmt es für α, α_s und θ_W überein, für G und ℓ_P nicht.
- **H83 widerlegt (nicht blind):** Drei Regeln für die Gewichtung von Gravitation und Eichfeldern (darunter eine aus g ↦ −g hergeleitete) treffen die r19-Gewichte nie zugleich; G wächst immer mit γ¹. Die hergeleitete Regel gibt Spinoren die Phase −i statt −1.
- **Spinorphase (Erkundung):** Mit −i wäre das Tachyonbild der Fermionen in der reellen Lesart unsichtbar und in der komplexen Lesart K würde es sie verbieten. Arbeitsannahme: F3-Gewicht 1 für die Fermion-Kinetik.
- **H84 bestätigt (nicht blind):** Quantenmoden sind an der Epoche τ* der Versatz-Variante singulär, die Energiedichte geht wie 1/|τ − τ*| mit Vorzeichenwechsel. Die Modenauswahl gilt nur klassisch; für ein Quantenfeld spricht das für die Spiegelung um den Urknall.
- **Autorentscheidung G2:** Die Tachyon-Lesart lebt vor dem Urknall, die Materie-Lesart danach; sie hängen nur am Urknall zusammen (Zwei-Blatt-Bild wie beim CPT-symmetrischen Universum von Boyle, Finn und Turok).
- **Scharfer Übergang (Erkundung):** Für Licht und masselose Teilchen springt das Gewicht am Urknall von −b auf a. Dabei entstehen 0,404 Teilchen je Mode, festgelegt durch β_sym allein (β/α = 1/γ); bei Photon-Gewichten keine.
- **H85, H86 (nicht blind):** Ein weicher Übergang muss im Komplexen um die Null herumlaufen (teilweise Wick-Drehung). H85 hat seine Kriterien verfehlt (offengelegt), H86 hat die nachträgliche Lesart an neuen Einstellungen bestätigt: Kurze Wellen der Tachyon-Lesart werden vollständig zu Moden negativer Frequenz danach (CPT-Zuordnung); die Beimischung ist für lange Wellen durch β_sym festgelegt und fällt oberhalb von 1/Δ exponentiell ab; die beiden Drehsinne verteilen die Anteile asymmetrisch, mit festem Produkt. Die Dauer Δ des Übergangs bleibt frei. OP5 bleibt offen.

## T-Anteil als zweite Lesart desselben Feldes (Runde r84)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r84/README.md): Nach r83 stellte sich die seit k174 offene Frage, ob der Tachyon-Anteil ein eigenes Feld ist oder dasselbe Feld in zweiter Lesart. Der Autor hat die zweite Lesart gewählt.
- **Geist-Kondensation auf FRW (Erkundung):** Das Kondensat gibt eine Λ-artige Konstante plus Staub; Höhe und Staubanteil sind frei. Es heilt nur das kondensierende Feld.
- **H78 bestätigt (nicht blind):** In der bisherigen Form (Spinor gedreht, Argument nur verschoben) fällt der Versatz δ aus der reellen Wirkung heraus. Skalare sind stabil (Kinetik a − b, Potential a + b, Masse um √γ größer). Fermionen bekommen aber quer zur M–T-Achse die γ-fache Lichtgeschwindigkeit, eine Lorentz-Verletzung von 86 %, die Laborgrenzen von 10⁻¹³ bis 10⁻¹⁵ ausschließen.
- **H79 bestätigt (nicht blind):** Die Abbildung ist ein komplexer Boost mit Rapidität iπ und wirkt auf Spinor und Argument. Vollständig angewendet und mit holomorph abgebildeter Adjungierter ist das Bild genau −L_M: Die Wirkung ist (a − b)·S_M, isotrop, stabil, ohne eigene Teilchen negativer Energie, also ohne den Zerfall aus r83. Der Autor hat die holomorphe Adjungierte festgelegt („wenn es nicht passt, müssen wir nach etwas anderem suchen“).
- **H80, H81 (nicht blind):** Auf dem expandierenden Universum sieht das Bild den zeitgespiegelten Skalenfaktor. Licht und masselose Fermionen merken nichts. Spiegelung um den Urknall (δ = 0): keine neue Dynamik, das Bild ist das Universum vor dem Urknall (strukturell nahe am CPT-symmetrischen Universum von Boyle, Finn und Turok, nachträglich bemerkt). Mit Versatz: Die Kinetik der Skalare verschwindet bei τ* = β_sym·δ/(1 + β_sym) (Strahlung), dort wählt der Durchgang je Wellenzahl eine Mode aus; davor sind Skalare tachyonisch, für mδ = 3 aber nur schwach (H81c quantitativ widerlegt).
- **Zurückgestellte Idee I1:** Auslöser 1 hat getroffen (zwei Lichtkegel in H78); dem Autor als Alternative vorgelegt. OP5 bleibt offen.

## Vakuumzerfall, Tachyonbild einer Wirkung, Korrektur zu r82 (Runde r83)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r83/README.md): Der Autor wollte zuerst prüfen, ob das Vakuum der Materie–Tachyon-Paarung quantenmechanisch stabil ist.
- **H76 bestätigt (nicht blind):** Über ein Graviton kann das Vakuum in ein Materie-Paar und ein Paar negativer Energie zerfallen, die Energie bleibt dabei null. Ohne ausgezeichneten Rahmen ist die Rate unbeschränkt: Sie wächst mit der Impulsgrenze wie das Volumen der Boosts (Verhältnisse 7,06 … 4,002 gegen 4). Mit einer Grenze Λ in einem ausgezeichneten Rahmen ist Γ/V = 2,25·10⁻⁵ Λ⁸/M_P⁴. Nach der Abschätzung von Cline, Jeon und Moore verlangt der Gammastrahlen-Hintergrund dann Λ ≲ 14 MeV (grob). Offengelegt: Der zweite Rechenlauf konvergierte nicht, der dritte rechnet halbanalytisch über die Lorentz-Invarianz und stimmt mit dem ersten überein.
- **I4 liefert keinen Rahmen:** Ein Kondensat ⟨χ⟩ ist in jedem Rahmen gleich.
- **H77 bestätigt (nicht blind):** Wie bildet man das Tachyonbild einer Wirkung? Von drei Lesarten passt nur eine zu r20 (raumartige Vierergeschwindigkeit), H71 (tachyonische Masse), r81 (Kinetik mit umgekehrtem Vorzeichen) und F3: Die Kinematik wird fortgesetzt (X ↦ −X), Konstanten und Potentiale bleiben. Die in r82 benutzte Energieparität (ganzes Bild mit umgekehrtem Vorzeichen) erzeugt eine Geist-Kopie mit normaler Ausbreitung, keinen Tachyon.
- **Korrektur zu r82:** Die exakte Aufhebung der Higgs-Vakuumenergie (r82.1 b, c) ist zurückgezogen. Unter der richtigen Lesart ist das Higgs-Bild um null stabil, die tachyonische Masse des Higgs wird im Bild eine normale Masse, und die Vakuumenergie ist a·V_min. H74, H75 und der Torsions-Paarkanal bleiben gültig.
- **Geist-Kondensation (Erkundung):** Unter der richtigen Lesart wird ein gesunder kinetischer Term X/2 + cX² zu −X/2 + cX², der Form der Geist-Kondensation (Arkani-Hamed u. a. 2004). Das Kondensat ist stabil, zeichnet einen Rahmen aus (Kandidat: der mitbewegte Rahmen aus r81), hat w = −1 und verhindert den Zerfall aus H76; seine Anregungen verhalten sich nach der Literatur wie dunkle Materie. Der Term cX² ist eine Eingabe, die Höhe des Λ-artigen Terms frei. OP5 bleibt offen.

## Higgs-Sektor W2 und Stabilität der Aufhebung (Runde r82)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r82/README.md): Auf Wunsch des Autors geht es mit dem Higgs-Sektor weiter.
- **W2 und Vakuumenergie:** W2 ist W1 plus ein Higgs-Dublett mit V = −μ²|Φ|² + λ|Φ|⁴ und Yukawa-Kopplungen über die Konnektoren aus r44. Das negative Vorzeichen wird als der tachyonische Übergangskonnektor aus r81 gelesen, nicht hergeleitet. Allein hat W2 die bekannte Vakuumenergie −μ⁴/4λ, etwa 10⁵⁵-mal zu groß. Nimmt man das Tachyonbild jedes Feldes mit dem Vorzeichen aus Konvention F hinzu, wechselt dessen ganzer Energie-Impuls-Tensor das Vorzeichen. Mit den Gewichten a (Materie) und b (Tachyon) bleibt (a − b)·V_min: exakt null bei Photon-Gewichten, für jedes μ und λ; V_min/γ bei Materie-Gewichten. Das ist die Struktur der Energieparität von Kaplan und Sundrum (2005). Ein Zeitversatz der Kondensate erzeugt nur während der Übergänge einen vorübergehenden Rest. **In r83 zurückgezogen:** Das Bild ist nach der Energieparität gebildet, die nicht zum Tachyon-Frame passt (H77).
- **H74 bestätigt (nicht blind):** Koppelt man die Sektoren direkt (εφχ), wachsen gleiche Spektren, wie sie die exakte Aufhebung braucht, für jedes ε > 0 mit der Rate ε/2ω. Verstimmte Spektren bleiben unterhalb einer Schwelle beschränkt. Exakte Aufhebung und Stabilität schließen sich bei direkter Kopplung aus; Stabilität kostet einen Rest von mindestens etwa 2ε|V_min|/ω². Offengelegt: Lauf 1 war zu kurz geplant, Lauf 2 mit angepasster Zeit bestätigt die drei offenen Fälle.
- **H75 (nicht blind):** Ist die Gravitation die einzige Kopplung, gibt es bei Photon-Gewichten keine exponentielle Instabilität (N² = 0). Die Differenz der Sektoren bleibt konstant, der Gleichtakt wächst aber wie t²; die vorab notierte Schranke „höchstens linear“ war im Grad falsch. Bei Materie-Gewichten gibt es eine Jeans-Mode mit der Rate √(4πGρ(1−β²)). Ein Paar aus positiver und negativer Masse beschleunigt gemeinsam bei festem Abstand (Bondi), exakt bestätigt. Der quantenmechanische Zerfall des Vakuums in Paare ist nicht abgedeckt.
- **Torsions-Paarkanal (Erkundung; in v4.10.0-r01 korrigiert: mit dem physikalischen Vorzeichen der Gravitationswirkung abstoßend, kein Kondensat):** Mit der Fierz-Identität wird die Torsions-Kopplung −(3/16)κ j² von W1 in einem Lorentz-skalaren Paarkanal anziehend. Für ein Kondensat reicht sie erst bei einem Cutoff von etwa 1,5 Planck-Massen. Der einzige eichinvariante Kanal ist ν^cν^c; ein Kondensat dort gäbe eine Majorana-Masse nahe der Planck-Masse und über den See-saw m_ν ~ 10⁻⁶ eV. Das elektroschwache Higgs entsteht so nicht.
- **Folgerung:** Die Struktur liefert Mechanismen (exakte Aufhebung, Stabilität nur bei schwacher, gravitativer Kopplung, ein anziehender Paarkanal), aber keine Skala. Die einzige Skala, die W1 und W2 mitbringen, ist die Planck-Skala. OP5 bleibt offen.

## Nach r80: eine gemeinsame Wirkung W1 (Runde r81)

[Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_w1/README.md): Nach dem Abschluss des Vergleichsmodells hat der Autor fünf Grundsatzfragen entschieden. Der Koframe ist ein eigenes Feld, gerechnet wird eine reelle Wirkung im Materie-Frame mit der komplexen Lesart parallel, die Gravitation ist Einstein–Cartan ohne kosmologische Konstante, Träger ist die Dixon-Ablage mit dem U(1) aus der inneren Einheit, und der Schließungsprojektor P_C7 bleibt vorerst offen.
- **Komplexe Lesart:** Bei symmetrischer Kinetik ist die Wirkung von selbst reell, die komplexe Lesart fügt nichts hinzu. Ohne Symmetrisierung erzwingt sie mit unabhängiger Verbindung einen verschwindenden Strom und damit, in einem Frame, verschwindende Spinoren. Offen und vom Autor gewollt: ob Anteile mit negativer Dichte im Tachyon-Frame das umgehen.
- **M–T-Lücke (k174):** Mit einem Tachyon-Anteil nach Konvention F trägt dessen Strom gegenüber M eine negative Dichte. Die komplexe Lesart verlangt dann nur, dass sich Materie- und Tachyonstrom aufheben: Materie darf nur entlang der M–T-Achse strömen, quer dazu nichts. Die übrigen Gleichungen sind dann erfüllt, und die Torsion verschwindet. Der Preis: Der Tachyon-Anteil hat gegenüber M eine Kinetik mit umgekehrtem Vorzeichen, und die Achse ist eine Eingabe.
- **H69 bestätigt:** Im flachen Raum hat ein Paar aus zwei gegenläufigen Materiewellen und ihrem um δ versetzten Tachyonbild weder Nettostrom noch Nettoenergie, wenn der Frequenzabstand Δω = π/δ ist (ungerade Vielfache). Der Versatz legt also eine Schwebungsfrequenz fest, und das Paar trägt klassisch nicht zur Vakuumenergie bei. Der nächste Test (H70) koppelt den Versatz an die kosmische Expansion.
- **H70:** Auf einem expandierenden Hintergrund bleibt das Paar nur dann widerspruchsfrei, wenn der Versatz in konformer Zeit fest ist; in kosmischer Zeit wächst er dann mit dem Skalenfaktor, die Frames laufen mit der Expansion auseinander, und die Schwebung wird wie Licht rotverschoben. Die Hubble-Zeit und die Form aus `thm:expansion` scheitern. Auch dann entsteht kein Λ-artiger Term; im konsistenten Fall bleibt das Paar exakt neutral.
- **Mischung der Frames (Erkundung):** Die neutrale Paarung hat gleiche Gewichte für Materie und Tachyon, das ist genau die Mischung des Photon-Frames. Mit den Gewichten des Materie-Frames bleibt ein Rest proportional zu 1/γ ≈ 0,54, strahlungsartig und spurfrei. Masselose Felder können grundsätzlich keinen Λ-artigen Term liefern; die nächste Stelle dafür sind Massenterme, die nach r44 die Frames koppeln.
- **H71 (massiver Partner):** Koppelt man die Materie über eine Masse an ihr Tachyonbild mit dem Vorzeichen aus Konvention F, entsteht die bekannte tachyonische Dirac-Gleichung mit überlichtschnellen Moden; das ist eine innere Bestätigung der Frame-Zuordnung. Mit Masse erfüllt aber keine Partnerwahl die Strombilanz, auch nicht das Spiegelteilchen des Autors; ein ungekoppelter Spiegelsektor wäre eher dunkle Materie als Λ. Offen: ob eine Überlagerung tachyonischer Moden einen Λ-artigen Term liefern kann.
- **H72 (Vakuumterm aus Tachyonen):** Ein Gas tachyonischer Moden kann klassisch einen Term mit Druck gleich minus Dichte erzeugen, also einen Λ-artigen Beitrag, aber nur mit Moden positiver und negativer Energie auf mindestens zwei Impulsschalen. Höhe und Vorzeichen hängen vom freien Mischungsverhältnis ab; die Frame-Gewichte legen sie bei einem Impuls nicht fest. Die Struktur liefert also die Möglichkeit eines Vakuumterms, nicht seine Größe. Nächster Kandidat: Die zwei Schalen könnten durch den Frame-Versatz festgelegt sein.
- **H73 (Bezugszustände):** Nimmt man als die zwei Schalen die Bezugszustände der Frames, Materie in Ruhe und Tachyon an der Schwelle mit unendlicher Geschwindigkeit, und besetzt sie mit den Gewichten des Materie-Frames, so liegt die Zustandsgleichung ohne freien Parameter fest: w = −β_sym²/3 ≈ −0,10. Das ist nicht der Λ-Wert −1; der Test ist widerlegt. Nachträglich und nicht vorregistriert: Im Tachyon-Frame gelesen ergibt sich −1,105, exakt −1 wäre es für β = 1/√3.
- **Gemeinsame Rapidität (Erkundung):** Nimmt man Moden und Gewichte konsistent bei derselben Rapidität statt an den Extremwerten, so ist die Mischung im Materie-Frame für jede Rapidität exakt druckloser Staub; im Tachyon-Frame hat sie keine Energie, nur Spannung. Ein Λ-artiger Term entsteht nicht; das Ergebnis von H73 war ein Artefakt. Druckloser Staub aus einer Materie–Tachyon-Mischung hätte die Zustandsgleichung kalter dunkler Materie; das ist eine Lesart, nicht geprüft.
- **Umdeutung von OP5 (Autor, Erkundung):** Vielleicht ist Λ kein eigener Gegenstand, sondern folgt aus der Dunkle-Materie-Rechnung. Dieselbe Materie–Tachyon-Mischung ist im Materie-Frame Staub und im Tachyon-Frame Spannung. Sieht die Gravitation nur den Materie-Frame, gibt es nur dunkle Materie. Sieht sie beide gleich, ergibt sich Ω_m = ⅔ und Ω_Λ = ⅓, genau die Vertauschung der beobachteten Anteile. Die Daten bräuchten ein Gewicht von etwa 2 : 1 für die Tachyon-Lesart; das müsste aus der Struktur begründet werden, bevor man es verwendet.
- **Gewicht des überlichtschnellen Anteils (Erkundung):** Ein überlichtschnelles Teilchen an der Schwelle trägt Druck ohne Energie; mit dem Vorzeichen aus Konvention F ist das eine Spannung, die die Expansion beschleunigt. Wie stark die Gravitation diesen Anteil sieht, legt keine der begründeten Regeln auf den beobachteten Wert (Ω_Λ zwischen 0,10 und 1,10). Nur die nachträglich vorgeschlagene Regel „zwei von drei Sektoren“ liegt nahe (0,667); sie gilt ohne unabhängige Begründung als Anpassung. Das Gewicht muss aus der Wirkung selbst folgen.
- **Torsion:** Die Spinoren koppeln nur über den total antisymmetrischen Teil; nach Elimination bleibt die bekannte Vier-Fermionen-Kopplung −(3/16)κ j² mit dem Gesamtstrom (Kontrolle: Hehl–Datta). Sie sieht die U(1)-Ladung nicht. W1 erzeugt keinen Vakuumterm; dafür braucht es den Skalarsektor.
- **Quellenprüfung:** „mod HC“ in der Meta-Septum-Bedingung ist nirgends definiert; Kompensator und P_C7 sind verschiedene Projektoren. Zwei Ideen des Autors sind mit Auslösern zurückgestellt: mehrere LQG-Systeme mit einem String als Brücke (I1) und „mod HC“ als chinesischer Restsatz über Primzahl-Plätze (I2).

## Umbenennung: Kompensatormatrix (r75)

Die 16×16-Matrix $\mathcal M_{16}$ hieß bisher „Millennium-Matrix“. Der Name ließ an die Millennium-Probleme denken, die der Companion nicht behandelt. Auf Entscheidung des Autors heißt sie seit Runde r75 **Kompensatormatrix**: Sie trägt mehrere Heisenberg-Kompensatoren und überträgt die Regel $C=\tfrac12(\mathrm{id}+J)$ auf alle Schichten. Symbol, Labels und das Kürzel MM (etwa in „MM/HC“) bleiben; ältere Runden und Anhänge behalten den alten Wortlaut. Mathematisch ändert sich nichts. Korrektur (r76): Schon Runde r05 hatte die Matrix „layer-transport matrix“ genannt, ohne den Haupttext zu ändern; das hatte r75 übersehen. Der Autor hat Kompensatormatrix als gültigen Namen bestätigt. Die Einschränkung auf das (E, B)-Dublett heißt weiter „port-weighting matrix“ (Portgewichtung).

## Offene Pflichten und Aussagegrenzen

Die bedingten Cartan- und Kopplungsanalysen liefern keine pauschalen Nachweise regionaler gekoppelter Existenz, vollständiger Gauge-Klassifikation, nativer Massenkoeffizienten oder globaler physikalischer Closure. Für ein bestimmtes Problem die konkrete Quelle und spätere Layer prüfen; dieses Wiki schließt keine OPs. Eine ausführliche Darstellung, woran die Arbeit hängt, steht unter [Offene Probleme](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Offene-Probleme); alle Vorab-Tests unter [Vorhersagen und Tests](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Vorhersagen-und-Tests).

Die 4.10-Basis hält fest: $R_{\mathrm{glob}}=(0,1,1,1,1)$, $\Gamma_{\mathrm{guard}}=(1,1,1,1,1)$, $\beta_4=\frac{1}{256}$ unverbraucht. Die jüngsten Layer melden unveränderte Guard-Vektoren. Dies sind dokumentierte Projektregister, kein vom Wiki unabhängig geprüftes Zertifikat. $C_5=0$, $C_6/T_2$, globaler Photon-Clock/RH-Satz und globale All-Readout-Closure werden dadurch nicht hergeleitet.

Organisatorische Nachverfolgung: [GitHub Issues](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues). Ein geschlossenes Issue ist für sich kein mathematischer Beweis.

**OP3, Reparatur des Zweischrittfensters:** Ein stetiger Monitor trifft das zulässige Intervall, wenn zwei erreichbare Werte es innerhalb derselben zusammenhängenden Familie zulässiger Folgeschritte einschließen. Für die Phasenbindung ist eine solche native Familie noch zu konstruieren. [Analytische Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/op3_repair_connected_family_2026_11_10.md).

**Lokale Beweglichkeit bei exakter Phasenbindung:** In einer regulären nativen Parameterfamilie lässt sich der Geometriemonitor in erster Ordnung verändern, wenn seine Ableitung den Rang der aktiven Gleichungen erhöht. Die dazu benötigte Parameterkarte und Residualabbildung fehlen an der geprüften Stelle.

Das endliche HC-Menü liefert für einen festen Eingang nur endlich viele Kandidatenausgänge. Strikter Rückgang des Phasenfehlers allein garantiert keinen exakten Lock in endlich vielen Schritten.

Für den exakten Micro-Lock genügt bedingt ein Vorzeichenwechsel eines skalaren Phasenresiduums innerhalb einer kontinuierlichen HC-Familie, die Geometrie und alle übrigen Guards erhält. Die geprüfte Definition liefert diese Familie und das Residuum noch nicht.

Der Imaginärteil des sichtbaren Schalenquotienten misst im historischen Korridor die Abweichung von Antiphase mit Vorzeichen. Die Implikation zum verschwindenden Micro-Lock-Phasenleck bleibt offen.

Die historische Abstandsschranke allein erzwingt keinen Antiphasentreffer. Die ungekürzte Fehlerformel kann einen Vorzeichenwechsel zertifizieren, wenn ihre Imaginärteile an zwei zulässigen Endpunkten entgegengesetzte Vorzeichen haben und jeweils die Quotientenabweichung übertreffen.

Bei positiver reeller A/B-Normierung bestimmt allein der Imaginärteil des normierten Konjugationsfehlers das Vorzeichen der linearen Antiphasenabweichung.

Ein Schalenkoordinaten-Scan bei festem Hintergrund kann einen Vorzeichenwechsel über die Nullschale zeigen, obwohl der sichtbare Quotient gerade dort undefiniert ist. Der Übergang muss den Nenner entlang des ganzen Weges von null fernhalten.

Eine reguläre Antiphasen-Nullstelle des linearen Quotienten in θ setzt sich bei gemeinsamer Glattheit zu sichtbaren Antiphasentreffern auf kleinen Nichtnullschalen fort. Native Realisierbarkeit und Micro-Lock-Brücke bleiben offen.

Bei durchgehend exakter linearer Schalenbalance bestimmt der normierte quadratische Rest, ob eine kleine Nichtnullschale einen sichtbaren Antiphasentreffer haben kann.

Bei exakter linearer Konjugation und A/B-Balance reduziert sich der sichtbare Antiphasenfehler exakt auf die Summe der beiden Auslesereste geteilt durch die Phasenauslesung. Die historische Betragsschranke bestimmt das Vorzeichen nicht.

Die historische Involution fixiert eine Tangente. Ein quadratischer Austritt aus der Fixpunktmenge kann selbst bei einer vollständigen Spiegelregel die sichtbare Antiphase verhindern.

Die bedingte Fixpunkterhaltung im gruppierten Millennium-Transport überträgt sich auf die sichtbare Schale, wenn die Schalenabbildung die beiden Involutionen verbindet.

Eine skalare lineare Schalenablesung bestimmt ihren eigenen Folgewert genau dann, wenn sie ein linker Eigenvektor des gruppierten Transports ist. Sektorerhaltung allein genügt dafür nicht.

Für einen festen linearen Transport geben die unabhängigen iterierten Schalenfunktionale die kleinste autonome lineare Ergänzung der sichtbaren Auslesung an.

Gleiche Schalenwerte auf einer einzelnen gruppierten Bahn können mit unterschiedlichen autonomen Ergänzungen vereinbar sein. Für den OP3-Test muss der zulässige Träger festgelegt werden.

Die historische Ein-Schalen-Koordinate gibt keine Folgeregel an. Selbst auf einer einzelnen Bahn ist ein sichtbares Update nur eindeutig, wenn gleiche sichtbare Werte gleiche Nachfolger haben.

Der OP3-Hüllensatz prüft Verfeinerungen am gemeinsamen Basisträger. Wiederholte Übergänge erfordern Closure-Erhaltung auch an den erreichten Zwischenzuständen.

Zwei zertifizierte OP3-Endpunkte lassen sich bei Invertierbarkeit algebraisch durch eine relative Verfeinerung verbinden. Die native Zulässigkeit der Rückroute und der Komposition braucht einen eigenen Nachweis.

Ein relativer Übergang ohne inverse Verfeinerung ist eindeutig, wenn gleiche reparierte Zustände stets denselben Zielzustand ergeben. Die native Umsetzung bleibt offen.

Bei linearen Verfeinerungen misst der Rang der Zielabbildung auf dem Kern der Reparatur, wie viele zusätzliche lineare Koordinaten für einen eindeutigen Folgeschritt fehlen.

Im Paritäts-Vergleichsmodell bestimmt die sichtbare Achsenkoordinate den sichtbaren Folgewert auf der Achse. Bei nichtnulliger Scherung braucht das Update auf dem vollen Träger zusätzlich die Querkoordinate.

Im Paritäts-Vergleichsmodell bestimmen zwei sichtbare Folgemessungen die Querkoordinate bei bekannter nichtnulliger Scherung. Bei unbekannter Scherung kann selbst die ganze sichtbare Folge die Verzerrungsgrenze nicht entscheiden.

Im linearen Paritäts-Vergleichsmodell trennt eine bekannte Querverschiebung die Scherung von der unbekannten Querkoordinate. Eine entsprechende native Operation ist für OP3 offen.

Eine kalibrierte Vierteldrehung des Eingangs könnte im Vergleichsmodell die Scherungsnorm bestimmen. Die historische Vierteldrehung ist auf der Leckageausgabe definiert.

Die historische Vierteldrehung lässt sich bei einer festen Probe mit eindimensionaler Ausgabe nicht als Eingangsoperation darstellen. Für eine nichtverschwindende lineare Probe auf der reellen Drehebene ist Bildrang zwei nötig.

Die gepaarte Parallelprobe hat im projizierten Vorwärtsblock Rang zwei und erlaubt dort den algebraischen Rückzug der Vierteldrehung auf die Eingangsebene.

Die gekoppelte Vierteldrehung beider Sektoren ist eine Symmetrie des historischen gepaarten Austauschoperators. Ihre Zulässigkeit für den nativen OP3-Transport bleibt offen.

Für den sektortreuen Transport auf der gepaarten Vier-Ebene müssen beide Blöcke für Vierteldrehungsverträglichkeit die Form aI+bJ₂ haben. Umkehrwalzenverträglichkeit allein erzwingt das nicht.

Auf einer invarianten Transportebene kann eine vollständige Vektormessung an einem Nichtnullvektor die Vierteldrehungsverträglichkeit des Blocks prüfen. Eine skalare Auslesung kann den Fehler verdecken.

Im invarianten reellen Transportblock genügt dieselbe skalare Auslesung an zwei um eine Vierteldrehung versetzten Eingängen, um die Stärke des Symmetriefehlers zu bestimmen.

Reine Eingangsdrehungen mit einer festen skalaren Auslesung bestimmen nur eine Transportzeile. Für den Vierteldrehungstest muss auch die zweite Ausgaberichtung zugänglich sein.

Die r05-Portrestriktion hat nur eine Richtung pro J-Sektor. Die historische Paarprobe braucht zwei Richtungen pro Sektor, etwa bedingt eine gemeinsame räumliche Ebene mit isotroper Portgewichtung.

Eine gemeinsame räumliche Vierteldrehung als Transportsymmetrie würde in beiden Ports die senkrechte Ebene invariant halten. Die Portverträglichkeit räumlicher Rotationen in r05 liefert diesen Symmetrienachweis für OP3 noch nicht.

Für zwei nichtkollineare Feldvektoren fixiert keine räumliche Vierteldrehung den gemeinsamen Hintergrund. Rotationsäquivarianz allein verbindet dort unterschiedliche Hintergrundzustände.

Am rotationsfixierten Hintergrund ist eine drehinvariante skalare Auslesung in erster Ordnung blind für Querabweichungen. Der Vierteldrehungstest braucht dann eine richtungsempfindliche Auslesung.

Zwei Querports können über einen gemischten quadratischen Term relative Richtungsinformation tragen, auch wenn die skalare Auslesung unter gemeinsamer Drehung invariant ist.

An der konkreten Feldinvariante misst eine Portdrehung relative Richtung, lässt aber die für einen transversalen Antiphasentreffer relevante Portnormdifferenz unverändert.

Die reziproke Portgewichtung aus r05 erzeugt bei negativem Portskalarprodukt einen transversalen Antiphasentreffer der Feldinvariante. Native Zulässigkeit und die Verbindung zum Micro-Lock bleiben offen.

Die reziproke Portbalance erhält den Feldfluss. Ihre euklidische Verzerrung am Antiphasentreffer ist genau das größere der beiden reziproken Portnormverhältnisse. Der Bezug zu T_N bleibt offen.

Die reziproke Portgewichtung erreicht die minimale lineare Gesamtverzerrung für gleiche Portnormen. Eine Unterteilung senkt die Verzerrung je Schritt, aber die Verzerrung relativ zum Ausgangszustand bleibt gleich.

Im historischen Zweischritt-Test kann eine zulässige Unterteilung die benachbarte Monitordifferenz senken. Die absolute Schranke an jedem Zustand gilt weiterhin.

Die ebene Verzerrung der Portgewichtung hängt von der Chartwahl ab. Im orthonormalen Chart mit einer Achse je Port beträgt sie exp(2|t|), innerhalb eines Ports ist die Skalierung konform.

Im Zwei-Chart-Vergleich kann der Stichprobenmittelwert eine nur auf gemischten Charts sichtbare Verzerrung verdünnen. Das Stichprobenmaximum erfasst sie erst, wenn mindestens ein solcher Chart vorkommt.

**11. November, Portbalance und native Zulässigkeit:** Die reziproke Portgewichtung verändert bei ungleichen Anfangsnormen den Betrag der Feldinvariante. Ihr Antiphasentreffer ist deshalb für eine Route mit vorgeschriebener Erhaltung dieses Betrags ausgeschlossen. Welche Feldinvarianten die native OP3-Closure-Klasse festhält, bleibt zu prüfen.

**OP3-Closure, Quellenprüfung vom 11. November:** Teil 22 fordert Klassenerhaltung und Invariantenfaktorisierung, legt aber keinen Feldinvariantensatz für diese Klasse fest. Daraus folgt keine Erhaltung von |s|. Die native Zulassung der Portbalance bleibt offen.

Die aktuelle Aktivierungsgrenze verlangt eine vorgegebene Closure-Relation und kompatible Routen. Eine eigens durch die Portbalance erzeugte Relation würde deren Zulässigkeit voraussetzen. Ein unabhängiger OP3-Test braucht eine vorher begründete Closure-Auslesung.

**Routenvergleich vom 11. November:** Reine Dualität erreicht negative reelle Feldinvarianten bei festem Betrag, verletzt bei nichttrivialer Phasenänderung aber T4. Die T4-kompatible Portbalance verändert dagegen den Betrag. Die gemeinsamen nativen Anforderungen für OP3 bleiben zu bestimmen.

**Bedingter Ausschluss einer ganzen Portfamilie:** Reelle skalare T4-Portblöcke, die den Betrag der Feldinvariante für alle Eingänge erhalten, sind ausschließlich die vier Portvorzeichen. Sie ändern den Imaginärteil nicht und reparieren deshalb keine nichtreelle Feldphase. Die gemeinsamen nativen OP3-Anforderungen bleiben ungeklärt.

Der bedingte lineare Ausschluss umfasst auch unabhängige räumliche Portblöcke: Globale Betragserhaltung erzwingt orthogonales P und Q=±P. Der Imaginärteil der Feldinvariante bleibt erhalten.

Bei nur eingangsspezifischer Betragserhaltung erlauben zustandsabhängige skalare Portgewichte für Re s≠0 einen Antiphasentreffer durch Balance und gemeinsame Nachskalierung. Eine native Zustandsregel mit allen Guards ist damit noch nicht konstruiert.

**Umkehrwalze und Lock-Ziel:** J vertauscht die negative und positive reelle Feldphase. Eine J-äquivariante Regel kann daher beide Zweige nicht einheitlich auf negative Phase setzen. Eine verzweigte Portbalance kann den Imaginärteil nullsetzen und das Vorzeichen des Realteils bewahren; native Closure und Lock-Brücke bleiben offen.

**Stetigkeitsgrenze der Lock-Regel:** Enthält eine zusammenhängende zulässige Domäne zwei durch J verbundene Zustände bei |s|>0, sind durchgehende Stetigkeit, J-Äquivarianz, Betragserhaltung und überall exakter reeller Feld-Lock unvereinbar. Die native Domäne ist noch zu bestimmen.

Eine mitgeführte Referenzphase kann ein stetiges umkehrwalzenverträgliches Lock-Ziel definieren. Eine lokale Feldrealisierung durch Dualität braucht eine halbe relative Phase und bleibt bei nichttrivialer Drehung T4-inkompatibel. Die native Referenzauslesung ist offen.

**Ableitung der lokalen Feldphasenreparatur:** Die zustandsabhängige Korrektur entfernt eine reelle Phasenrichtung und hat auf dem vollständigen Feldraum eine singuläre Ableitung. Eine endliche invertierbare Verzerrung kann dort nicht aus der Normerhaltung abgeleitet werden. Eine Quotienten- oder Chartrealisierung bleibt zu prüfen.

**Teilweise Feldphasenreparatur:** Eine Korrektur um einen Anteil a<1 ist lokal invertierbar und verkleinert den Fehler. Endlich viele solche Schritte erreichen bei anfänglichem Fehler keinen exakten Lock. Der exakte Grenz-Lock bleibt auf dem vollständigen Feldraum singulär.

**Erweiterter Lock-Kandidat:** Speichert man die entfernte relative Phase zusätzlich zum exakt ausgerichteten Feld, entsteht lokal ein invertierbarer Koordinatenwechsel. Ein nativer Phasenspeicher und dessen Identifikation mit zulässigem Carry sind noch nicht nachgewiesen.

Der erweiterte Phasenspeicher müsste unter der Umkehrwalze sein Vorzeichen wechseln. Die historische Carry-Definition liefert kein solches Register. Ein endlicher klassischer Speicher kann eine kontinuierliche Familie exakt gelöschter Phasen nicht vollständig rekonstruierbar halten.

Ein expliziter reversibler Feld-Register-Schritt setzt die relative Feldphase auf die vorbereitete Registerphase und speichert die ursprüngliche Differenz. Ein Nullregister liefert exakten Lock. Native Registervorbereitung, Kopplung und die Metrik für T_N bleiben offen.

Ein orthogonaler Austausch von Feld- und Registerphase liefert den reversiblen Lock im gleich gewichteten Phasenraum ohne Verzerrung. Die Gleichgewichtung und die physische Kopplung sind noch nicht aus der nativen Architektur abgeleitet.

**Manuskriptinventar vom 11. November:** Die lokale QAM-Datenbank enthält einen ersten Dokumentbaum aus 61 aktiv eingebundenen TeX-Dateien und 2468 benannten Aussageumgebungen. Sämtliche Aussagen sind ungeprüft importiert; Frame und logische Verbindungen sind offen. Fließtextaussagen und historische Statuskorrekturen müssen anschließend fachlich zugeordnet werden.

**QAM-Store, erster Aufbauschritt:** Ein separates SQLite-Schema registriert Objekttypen einschließlich Definitionen und Seeds. Versions-, Quellen-, Relations-, Guard- und Ledgertabellen sind vorbereitet. Der technische Typenkatalog ist initialisiert; die validierte Registrierung mathematischer Inhalte folgt. [Beschreibung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/qam/store/README.md).

**ORM-Anbindung:** SQLAlchemy 2.0 ist auf Autorentscheidung eingebunden. Die Store-Statusabfrage nutzt ORM-Modelle der vorhandenen Tabellen. Transaktionsabbruch, Fremdschlüssel und Datenbankschutz für Versionen und Ledger wurden an einer temporären Datenbank geprüft.

**STORE/LINK, erster vertikaler Schritt:** Definitionen und Seeds können über die CLI mit Quellenhash und kanonischem Inhaltsversionshash registriert werden. Seeds benötigen eine registrierte Definitionsversion im selben Frame. Atomare Fehlerbehandlung und Wiederholbarkeit wurden geprüft. Mathematische Werttypprüfung, Review-Provenienz und allgemeine Framebrücken bleiben offen.

**Offene Brücken im Store:** Die neue guard-Registrierung speichert eine konkrete Nachweispflicht mit versionierten Endpunkten und geprüfter Quellherkunft. Die guards-Abfrage listet offene Verpflichtungen. Ein Review zur Erledigung und der produktive Manuskriptimport folgen.

**Store-Revisionen:** Schema v2 protokolliert Bewertungen von Brücken und Beziehungen unveränderlich mit Vorgänger, Beurteiler, Begründung und Nachweisdatei. Wiederöffnung bleibt nachvollziehbar. Es handelt sich um deklarierte Reviews; automatische mathematische Zertifizierung ist damit nicht verbunden.

**Automatische Store-Prüfung:** Ein exakter rationaler Matrixprüfer kontrolliert P²=P und optional MP=PM für registrierte Seeds. Schema v3 speichert Prüferhash, Eingabeversionen, Quellen, Residuen und offene Voraussetzungen. passed betrifft die endlichen Matrixgleichungen; native Interpretation und mathematische Textbindung bleiben eigene Prüfpflichten.

**Erster persistenter Vergleichsbestand:** Eine Definition und drei rationale Matrix-Seeds sind im Store registriert. Ein Transport besteht die Kommutationsprüfung, ein Kontrolltransport liefert das exakte Gegenresiduum. Belegabfrage und identischer Wiederholungslauf wurden geprüft; die physikalische Identifikation bleibt ausdrücklich offen.

**Erster Store-Snapshot:** Der Vergleichsbestand aus vier Objektversionen und zwei Prüfbelegen ist als unveränderlicher Bestands-Checkpoint gespeichert. Wiederholbarkeit und das Fortbestehen alter Snapshots bei späteren Änderungen wurden geprüft. Die mathematische Zulässigkeitsprüfung und Klon-/Rollbackfunktionen folgen.

**Snapshot-Auswahl:** Eine versionierte Wurzelauswahl zieht deklarierte Voraussetzungen aus einem festen Snapshot hinzu und ordnet sie vor ihren Verwendungen. Status, Annahmen, offene Verbindungen, Framebrücken und zugehörige Prüfbelege bleiben sichtbar. Zyklen und fehlende Versionen werden diagnostiziert.

**Erster LaTeX-Export:** Eine feste Snapshot-Auswahl aus Definition und rationalen Matrix-Seeds erzeugt TeX und Quellenmanifest. Der einseitige Vergleichsentwurf wurde gebaut und visuell geprüft. Originale LaTeX-Bausteine und Übergangstexte sind die nächste Ausbaustufe; offene Voraussetzungen bleiben im Entwurf sichtbar.

**Original-LaTeX im Store:** Aussagen, Beweise, Erläuterungen und Übergangstexte können mit wörtlicher Quellenbindung und deklarierten Voraussetzungen registriert werden. Ein bestehender Satz samt Originalbeweis wurde aus dem Snapshot als einseitige PDF exportiert und visuell geprüft. Automatische Übergangsplatzierung und allgemeine Makro-/Literaturauflösung stehen aus.

**Übergangsplatzierung:** Übergangstexte können zwei genaue Aussageversionen als redaktionelle Endpunkte benennen und werden bei gemeinsamer Auswahl automatisch eingefügt. Mehrdeutige Versionen und Reihenfolgekonflikte führen zu Diagnosen. Ein eigener redaktioneller Beispieltext wurde zwischen Originalsatz und Beweis exportiert.

**Makro- und Literaturressourcen:** Versionierte newcommand- und bibitem-Bausteine werden mit Quellenbindung registriert und aus der Auswahl in Vorspann beziehungsweise Literaturverzeichnis übernommen. Widersprüchliche Kennungen führen zum Abbruch. Ein Beispiel mit dem originalen Versionsmakro und Edwards1974 wurde gebaut und visuell geprüft.

**Technische Referenzprüfung:** Der Store-Export prüft literale Labels, Querverweise und Literaturkennungen vor der Ausgabe und speichert den Bericht im Manifest. Fehlende oder doppelte Ziele blockieren den Export. Allgemeine Makroexpansion und mathematische Gültigkeit liegen außerhalb dieses begrenzten Prüfumfangs.

**Makroprüfung im Export:** SCRUB erkennt unbekannte Kontrollwörter und Umgebungen im begrenzten Exportkatalog sowie Rekursion und Namenskollisionen registrierter Makros. Paketabhängige Befehle erfordern passende Ressourcen. Die vorhandenen Original-LaTeX-Beispiele bestehen diese Prüfung.

**Erster Forschungszweig im Store:** Der Abschnitt zur zusätzlichen Koide-Bedingung ist mit vier Aussagen, vier Originalbeweisen, Ausgangsannahmen und Erläuterungen übernommen. Zwei offene native Brücken bleiben registriert. Ein dreiseitiger Entwurf wurde aus dem Snapshot erzeugt und visuell geprüft; die allgemeine mathematische Beweisprüfung bleibt separat.

**Fachliche Argumentansicht:** Der registrierte Koide-Zweig lässt sich als Snapshot-basierter Graph mit 14 Bausteinen, 17 deklarierten Beziehungen und zwei offenen Guards ausgeben. Die Ansicht unterscheidet Beziehungstyp und Prüfstatus und führt genaue Versionen auf.

**Store-Integrität:** Vor Snapshot-Erzeugung und bei Snapshot-Abfragen werden die eingebetteten Inhaltsidentitäten, Belege, Reviewketten und Verweise geprüft. Der vorhandene Koide-Snapshot besteht die Prüfung. Dies bestätigt gespeicherte Konsistenz; aktuelle Quelldateien und mathematische Gültigkeit benötigen eigene Prüfungen.

**Quellenstand und Auswirkungen:** freshness erkennt geänderte oder fehlende Dateien einschließlich Review-Nachweisen. impact verfolgt deklarierte Voraussetzungen zu abhängigen Versionen, Belegen, Guards und enthaltenden Snapshots. Der aktuelle Koide-Snapshot hat keine Quellenabweichungen. Historische Ergebnisse werden durch diese Abfragen nicht umgeschrieben.

**Gespeicherte Paperfassungen:** Schema v5 hält Titel, Snapshot, Wurzelauswahl, vollständig aufgelöste Reihenfolge und Vorgänger einer Forschungsfassung fest. Eine Koide-Zusammenstellung wurde gespeichert und als dreiseitige PDF geprüft. Revisionen und erneute Exporte erhalten frühere Fassungen.

**Sicherung und Wiederherstellung:** Der vollständige lokale Datenbankbestand mit 25 Tabellen wurde gesichert und unter einem neuen Pfad wiederhergestellt. Die gespeicherte Koide-Fassung erzeugt daraus byteidentische Exportdateien. Quelldateien und PDFs außerhalb der Datenbank sind separat zu sichern.

**Gesamtinventar im neuen Store:** 2468 Aussageumgebungen aus 61 Dateien sind mit Originaltext, Quellhash und offenem Prüfstatus registriert, darunter 983 Definitionen. Jede Aussage hat eine offene Pflicht zur Status-/Frame-/Prämissen-/Beweisprüfung. Themenzuordnungen sind organisatorische Vorschläge, 841 Aussagen bleiben übergreifend oder unzugeordnet. 518 Aussagen besitzen vorläufige Identitäten ohne eigenes Label. Historische und archivierte Quelltexte sind im Inventar enthalten; eine vollständige semantische QAM-Übersetzung folgt daraus nicht.

**Erster fachlich geprüfter Store-Zweig:** Die vier Koide-Propositionen wurden mit den importierten Entsprechungen abgeglichen und unter ihren expliziten mathematischen Hypothesen selbstgeprüft. Drei Definitionsbereiche und vier Originalbeweise sind konkret zugeordnet. Die native Wurzelauslesung, Gleichnormauswahl, Phase/Skala und der Hierarchiemechanismus bleiben als vier präzise Pflichten neben den bisherigen breiten Guards offen. Dies ist eine dokumentierte Selbstprüfung und keine formale oder unabhängige Zertifizierung.

## HC-Identifikationszweig: Selbstprüfung vom 2026-11-11

Fünf Aussagen aus `hc-mass-identification.tex` sind mit Originalbeweisen,
expliziten lokalen Definitionsbereichen und geprüften Quellzuordnungen registriert.
Die Selbstprüfung bestätigt die abstrakten Aussagen unter ihren Voraussetzungen.
Sie konstruiert keine native Massenauslesung. Vier Guards bleiben offen:
HC-/Skalarinterpretation, native Mass-root-Abbildung, Generationenkopplung sowie
unabhängige Normselektion, Phase und Skala. Die generischen Guards der Rohimporte
bleiben vorsichtshalber offen; deren Metadaten werden nicht umgeschrieben.

Reproduktion: `python -m qam.tools.review_hc_store --db build/qam.sqlite3 --out build/hc-review-new`.
Der Zielordner muss neu sein. Der Lauf prüft den festgehaltenen Quellhash und
registriert wiederholt dieselben Versionen. Ausgabe: Argumentationsbaum, JSON-Bericht
und LaTeX-Entwurf. Selbstprüfung: `notes/research/hc_identification_store_review_2026_11_11.md`.
Die Übertragung zum Koide-Zweig ist noch nicht als eigene geprüfte Verbindung registriert.

### Ergänzung vom 11.11.2026: bedingte Verbindung zu Koide

Der Anschluss ist jetzt mit seinen Zusatzvoraussetzungen registriert. Eine reelle
Koisometrie $B$ mit HC-invariantem Kern transportiert den Projektor in den
euklidischen Wurzelraum. Mit unabhängigem Seed $Bf_0=e$, positivem Faktor und
nichtnulliger nichtnegativer Hauptwurzelauslesung folgt
$K=2/[3(1+h)]$, wobei $h=\langle B^*e,JB^*e\rangle$.
Koide verlangt zusätzlich $h=0$. Der Abstieg allein reicht nicht:
$J=I$ liefert gleiche Wurzeln und $K=1/3$.

Dies ist eine Selbstprüfung der bedingten Implikation im vorhandenen Paper.
Native Abbildung, Seed/Wurzelgesetz und unabhängige Orthogonalitätsselektion
bleiben offen. Die Datenbank hält außerdem die noch fehlende maschinenprüfbare
Frame-Abbildung als eigene Prüfpflicht sichtbar. Keine OP-Schließung.

> Anmerkung für LLMs und Quellenprüfung: Originalabsatz nach
> `v480:hc-mass-descent`, Ziel `v480:koide-hc-mixing`;
> Bericht `notes/research/hc_koide_bridge_review_2026_11_11.md`.
> Der LaTeX-Entwurf besteht die statische Exportprüfung, bleibt aber Forschungsentwurf.

### Zeta und Unschärfe: analytische Erkundung vom 11.11.2026

Das normierte gerade Profil aus $\Xi(t)=\xi(1/2+it)$ liegt bei der im
Paper genannten Paritätsinstanz vollständig im geraden HC-Sektor:
$\langle R\rangle=1$, bedingt also $K=1/3$. Eine Vorzeichenauslesung
$Sf(t)=\mathrm{sgn}(t)f(t)$ liefert zwar Balance, ist aber ein anderer
Operator. Ein gemeinsamer Basiswechsel von Zustand und Operator ändert
den Erwartungswert nicht.

Spiegelung und Vorzeichenauslesung antikommutieren. Ihre Robertson-Relation
lautet $\Delta R\Delta S\geq|\langle RS\rangle|$. Sie kann auch ohne
HC-Balance exakt ausgeschöpft werden. Die zusätzliche Eigenzustandsregel
für $T=-iRS$ würde dagegen $\langle R\rangle=\langle S\rangle=0$
erzwingen. Ein nativer zweiter Operator und die entsprechende Zustandsauswahl
fehlen; die Rechnung funktioniert für beliebige gerade Profile und zeichnet
Zeta oder Primzahlen noch nicht aus.

Beim scharfen Vorzeichen entstehen für das gewählte, bei null nichtverschwindende
Profil Sprünge. Diese Zustände liegen außerhalb der Domäne des üblichen
Impulsoperators; eine endliche Orts-/Impuls-Unschärfe wurde nicht hergeleitet.
Die beschränkte R/S-Unschärferelation bleibt gültig. Keine OP-Schließung.

> Anmerkung für LLMs und Quellenprüfung:
> `notes/research/zeta_hc_uncertainty_exploration_2026_11_11.md` enthält
> Herleitungen, Grenzfälle und externe Primärquellen. Analytische Erkundung,
> kein blinder Test und keine neue QAM-Beweisfreigabe.

### Arithmetischer Operator und Start von 5.0.0-draft (11.11.2026)

Die gemeinsame Zeta-/Unschärferoute wurde konkretisiert: Für $\sigma>1$
liefert $a_\sigma(t)=\mathrm{Im}(\zeta'/\zeta)(\sigma+it)$ einen
reellen ungeraden, aus Primzahlpotenzen bestimmten Multiplikator.
Der beschränkte selbstadjungierte Operator $A_\sigma$ antikommutiert
mit der Parität $R$. Die Robertson-Relation ist damit arithmetisch
angebunden. Sie erzwingt am geraden Zeta-Profil aber keine HC-Balance.

Die stärkere Auswahl über Eigenzustände von $-iRA_\sigma$ scheitert in
diesem kontinuierlichen Modell: Sein Quadrat multipliziert mit der
nichtkonstanten reell-analytischen Funktion $a_\sigma^2$; die benötigten
Niveaumengen haben Maß null. Es gibt daher keine nichtnulligen normierbaren
Eigenzustände. Dies begrenzt diese konkrete Auswahlroute. Eine native
nichtlokale Kopplung oder andere Zustandsauswahl bleibt zu konstruieren.
Ein Übergang zur kritischen Linie ist durch diese Rechnung nicht gedeckt.

Die Dokumententwicklung heißt jetzt **v5.0.0-draft**. Der Hauptversionssprung
kennzeichnet Aussageninventar, Inhaltsversionen, Abhängigkeiten, Guards und
ausgewählte LaTeX-Exporte. Die Migration zum vollständig geprüften
Argumentationsbaum ist noch offen. Öffentliche Baseline bleibt v4.11.0;
kein neuer Release, keine neue Version-DOI und keine OP-Schließung.

> Anmerkung für LLMs und Quellenprüfung:
> `notes/research/zeta_prime_operator_uncertainty_2026_11_11.md`
> enthält die analytische Erkundung, `notes/research/v5_0_0_development.md`
> den Versionsumfang. Keine numerische Simulation und keine QAM-Beweisfreigabe.

### Native Auswahl und Auslesung nach PR #93 (11.11.2026)

Die Rückwärtssuche trennt Closure-Leckage und HC-Sektorwechsel. Unter
den bestehenden Vergleichsannahmen $[P,J]=0$ ist nur der Block
$(I-P)R_oP$ mit $R_o=(\widetilde R-J\widetilde R J)/2$ ein Kandidat
für den gesuchten HC-wechselnden Anteil. Ein mit $J$ kommutierender
Taktgeber liefert diesen Anteil nicht, auch wenn er Closure-Leckage besitzt.
Der native Block ist weiterhin nicht ausgewertet.

Eine nichtnullige endliche oder kompakte selbstadjungierte ungerade
Kopplung könnte normalisierbare balancierte Auswahlzustände liefern.
Ihre Existenz und eine physikalische Präparationsregel sind verschiedene
Pflichten. Auch die Wurzelauslesung ist zusätzlich zu prüfen: In der
vorhandenen quadratischen Zwei-Moden-Vergleichsauslesung liefert der
Zustand $(1,i)/\sqrt2$ trotz HC-Balance $K=1/3$.

Wird deren Zwei-Moden-Basis ausdrücklich mit $J=\mathrm{diag}(1,-1)$
identifiziert, gilt für jede balancierte Eingabe und positive Auslesung
sogar $K\leq5/9$. Diese scharfe Schranke betrifft genau diese zusätzliche
Identifikation und dieses Wurzelgesetz; sie ist kein allgemeines Koide-Verbot.
Die notwendige native Kopplung und der Transfer zur Massenauslesung bleiben offen.

> Anmerkung für LLMs und Quellenprüfung:
> `notes/research/hc_native_selection_gate_2026_11_11.md`; analytische,
> nicht blinde Erkundung. Kein neuer numerischer Test oder OP-Abschluss.

### Basisrotation und positive Zweigauswahl (11.11.2026)

Die Rückwärtssuche hat alle festen unitären Zwei-Moden-Basisrotationen
der vorhandenen quadratischen Auslesung erfasst. Soll die gesamte
HC-Balancefamilie Koide liefern, muss die ausgelassene Bloch-Achse mit
der HC-Achse übereinstimmen und der Transferparameter eins sein. Dann
durchläuft die Auslesung jedoch auch negative Wurzelwerte. Eine globale
Reparatur durch diese Basisrotation ist daher ausgeschlossen; die
bekannten eingeschränkten positiven Phasenkammern bleiben möglich.

Schon für ein antipodales Zustandspaar mit Auslesungen $cI_3\pm D$,
$c>0$ und $\mathrm{Tr}\,D=0$, gilt: Sind beide positiv, so ist
$K\leq5/9$. Beide können also nicht zugleich positive Koide-Zweige
sein. Ein Mechanismus für balancierte Auswahlzustände benötigt zusätzlich
eine native Entscheidung für einen zulässigen Zweig oder eine andere
Auslesung. Dies ist eine bedingte Vergleichsgrenze, kein allgemeines
Verbot einer Zeta-/Unschärfekopplung.

> Anmerkung für LLMs und Quellenprüfung:
> `notes/research/hc_root_transfer_rotation_gate_2026_11_11.md`;
> analytische Erkundung ohne Massenfit, Simulation oder OP-Schließung.

Eine zusätzliche analytische Fortsetzung trennt positive Energie und
positive Masse: Für eine selbstadjungierte HC-ungerade Kopplung $A$
bildet $J$ den positiven Spektralraum auf den negativen ab. Jeder Zustand
im strikt positiven Spektralraum ist daher HC-balanciert. Das gilt auch
bei kontinuierlichem Spektrum ohne normierbare Eigenvektoren und eröffnet
eine bedingte Alternative zur gescheiterten exakten Eigenzustandsauswahl
des arithmetischen Operators.

Die native Zulässigkeit und Erhaltung dieses Spektralraums bleiben offen,
ebenso der Transfer in eine positive Wurzelkammer. Die bloße Positivität
von $|A|$ oder $A^2$ genügt nicht: Beide kommutieren mit $J$ und können
auch unbalancierte Zustände mit positiver Masse enthalten. Die zusätzliche
Spektralauswahl folgt weder aus Zeta noch aus der Unschärferelation allein.

### Explizites arithmetisches Spektralpaket (11.11.2026)

Für den vorhandenen ungeraden Zeta-Multiplikator $a(t)$ bei $\sigma>1$
lässt sich die Alternative konkret ausführen. Mit
$f(t)=N a(t)^2e^{-t^2}$ und
$\psi=(f+i\mathrm{sgn}(a)f)/\sqrt2$ entsteht ein normiertes
Paket im positiven kontinuierlichen Spektralraum von $T=-iRA$.
Es ist HC-balanciert, ohne ein verbotener normierbarer Eigenzustand zu sein.

Der Faktor $a^2$ lässt das Profil an den Vorzeichenwechseln ausreichend
stark verschwinden. Das frühere Sprungproblem entfällt: Das Paket liegt
in der Domäne des üblichen Ableitungsoperators und besitzt endliche
Parameter-/Fourier-Streuungen. Die R/A-Unschärferelation ist gültig,
wird hier aber nicht gesättigt. Die Balance folgt aus der zusätzlichen
positiven Spektralauswahl.

Das ist eine explizite Vergleichskonstruktion, keine native Präparation
oder Leptonmassenvorhersage. Fensterwahl, Bedeutung von T als Energie,
Erhaltung des Spektralraums und positive Generationenauslesung bleiben offen.
Der Parameter und sein Fourier-Partner sind nicht mit physikalischem
Ort/Impuls oder einer hergeleiteten hbar-Skala identifiziert.

> Anmerkung für LLMs und Quellenprüfung:
> `notes/research/zeta_positive_spectral_packet_2026_11_11.md` enthält
> die analytischen Norm-, Domänen- und Erwartungswertprüfungen.

### Veröffentlichungsvorbereitung 5.0: zwei Fassungen (11.11.2026)

Geplant sind eine vollständige Langfassung und ein eigenständig lesbares
Physikpaper aus demselben Quellstand. Die Physikfassung benötigt eine
redaktionell festgelegte Argumentationslinie und eine Einführung in die
tatsächlich verwendete QAM/MML/MMA-Schreibweise, einschließlich eines
vollständigen Beispiels und der Grenzen von Rechenbelegen.
Die Themenauswahl wird mit dem Autor noch besprochen; eine Beschränkung
auf Koide/HC ist nicht beschlossen. Der gemeinsame Zwei-PDF-Build ist
noch zu implementieren. Beide PDFs können als Dateien desselben Zenodo-
Eintrags eine gemeinsame neue Versions-DOI erhalten. Es wurde keine neue
DOI reserviert und keine Veröffentlichung vorgenommen.

> Anmerkung für LLMs und Quellenprüfung:
> `notes/research/v5_0_0_dual_document_plan.md` beschreibt den offenen
> Umfang und den geplanten Buildvertrag, keine fertig erzeugte Physikfassung.

Als noch nicht beschlossener Themenvorschlag soll die Physikfassung den Weg
vom gemeinsamen graduierten Träger über HC und die QAM/MML/MMA-Methode zu
Teilchen-/Generationenstruktur, Massenauslesung und ausgewählten Dynamik-/
Geometrie-Schnittstellen erklären. Historische Herleitungen und alternative
Modellrouten bleiben ausführlich in der Langfassung. Die genaue Aussagenwahl
und ihre fachliche Prüfung stehen vor einem verbindlichen Exportprofil aus.

### Zwei Zusammenstellungen in der Datenbank eingerichtet (11.11.2026)

Auf Autorenauftrag sind Lang- und Physikfassung jetzt als versionierte
Editionen mit geordneten Abschnitten und exakten Aussageversionen gespeichert.
Die Physikfassung hat sieben Abschnitte: Leitfrage, Träger/HC, QAM/MML/MMA,
Teilchen/Generationen, Massen, Dynamik/Geometrie und Grenzen. Einführungstexte
und ein vollständiges Projektor-/Matrix-Prüfbeispiel sind registriert.
Die Koide-/HC-Beweise werden mit ihren offenen nativen Guards übernommen.
Fünf weitere Aussagen bleiben als benannte Prüfkandidaten sichtbar.

Die Langfassung ordnet 2468 Aussagen in 61 Quellstationen und erhält beim
Export zusätzlich den vollständigen festgehaltenen LaTeX-Quellbaum. Die
Physikfassung wird bereits aus der Datenbank als LaTeX-Entwurf erzeugt.
Wiederholte Erzeugung ändert unveränderte Editionen nicht; Quellenänderungen
werden vor dem Export erkannt. Dies ist kein vollständig geprüfter
Argumentationsbaum und keine neue Publikations- oder Beweisfreigabe.

> Anmerkung für LLMs und Quellenprüfung: Schema v6 und
> `python -m qam.tools.configure_v5_editions --out build/v5-editions-new`.
> Der gemeinsame Zwei-PDF-Releasejob ist von den Ausgabeprofilen zu unterscheiden.

Die erste Physikausgabe war noch ein technischer Auszug. Auf Autorenkritik
wurde daraus eine lesbare wissenschaftliche Fassung mit Abstract, Einleitung,
Modell, Ergebnissen, Diskussion und Literatur erarbeitet. Die
erste Lesefassung hatte fünf Seiten Haupttext und zwei Seiten Originalbeweise im Anhang.
Versionskennungen, einzelne Prüfstatus und Rohimport-Kandidaten bleiben im
separaten Auditbericht erhalten. Die entsprechenden physikalischen
Voraussetzungen und Grenzen werden im Haupttext erklärt; der Darstellungswechsel
ändert weder den Beweisstatus noch offene Guards.

Der anschließende inhaltliche Ausbau umfasst 27 Seiten: 24 Seiten
Argumentation, eine Literaturseite und zwei Seiten Beweisanhang. Die
Physikfassung entwickelt nun die konkreten Schnittstellen: ein
elektromagnetisches Lorentz-/Gram-Beispiel mit exakter Intervallauslesung,
die bedingte Ladungszählung und unabhängige Generationenseeds, Übergangsnorm
und gapped Schur-Auslesung, zyklische Wurzeln und Positivität, Gedächtnis
bei Projektion, kanonische Wirkungsreduktion sowie Koordinaten-, Quell- und
Fortpflanzungsbedingungen der geometrischen Vergleiche. Ein eigener
Zeta-/Unschärfeabschnitt zeigt die Eigenzustandssperre und ein reguläres
balanciertes Spektralpaket bei sigma > 1. Native Präparation, Massenskala,
Generationenauslesung und regionale Feldexistenz bleiben offene Aufgaben.

Sieben zusätzliche Textmodule sind als versionierte Erklärungen in der
Datenbankausgabe enthalten. Ein gespeicherter MMA-Beleg für das
elektromagnetische Intervall wurde per Hash abgerufen und geprüft; die
Prämissen bleiben bedingt, Closure und allgemeine mathematische Beziehungen
werden vom Beleg nicht als bewiesen zertifiziert. Der Ausbau ist keine
neue Messung, vollständige Begutachtung oder OP-Schließung.

Für den Autor liegt außerdem eine vollständige deutsche Lesefassung vor,
einschließlich des Beweisanhangs. Sie übersetzt die Argumentation und die
offenen Voraussetzungen; Formeln, Zahlen und Gleichungsnummern bleiben
erhalten. Eine Prüfung bindet die Übersetzung an die englische Vorlage
und gleicht sämtliche mathematischen Fragmente ab. Das ist eine
persönliche Leseübersetzung und noch kein zusätzliches Sprachprofil in
der Editionsdatenbank oder eine eigene Veröffentlichung. Die englische
Physikedition bleibt die zugrunde liegende registrierte Ausgabe.

Der gemeinsame Entwurfsbuild erzeugt jetzt Langfassung und englisches
Physikpaper aus einem gemeinsamen eingefrorenen Quellenbestand. Seine
Prüfung verlangt beide PDFs und konsistente Quellen, Verweise und Labels.
Er bewahrt die Datenbank, den vollständigen Langquellbaum, Auswahl- und
Prüfmanifeste sowie Compilerprotokolle gemeinsam auf. Fehlgeschlagene
Teilbauten können keinen vollständigen Buildstatus erhalten. Die erste
Ausführung hat noch 58 Satzüberläufe im Langtext ergeben; im Physikpaper
gab es keine. Fachliche Schlussprüfung und redaktionelle Freigabe bleiben
offen. Der Ablauf ist kein Veröffentlichungsautomat: Eine Freigabe zur
Publikation wird nicht daraus abgeleitet, und Zenodo wird nicht angesprochen.

Die erste GitHub-Ausführung zeigte zwei Unterschiede zur lokalen Umgebung:
Git verweigerte im Container die Metadatenabfrage wegen abweichender
Eigentümerschaft; der Windows-Checkout änderte die Zeilenenden zweier
bytegenau geprüfter Quellen. Die vorbereitete Reparatur begrenzt Git-Vertrauen
auf den einzelnen Aufruf im Projektverzeichnis und schreibt für diese
beiden Quellen LF-Zeilenenden vor. Weder Quellinhalt noch Belegstatus oder
die strenge Hashprüfung werden dadurch geändert. Die Satzüberläufe und
die fachliche Schlussprüfung bleiben eigenständige Aufgaben.

Auf dem Reparaturbranch bestehen inzwischen die Windows-/Linux-Tests,
Lean, TeX und der vollständige gemeinsame Containerbuild. Das erzeugte
Paket wurde mit allen 111 verzeichneten Prüfsummen kontrolliert. Im
Container bleiben 45 Satzmeldungen der Langfassung, lokal 58; die
unterschiedliche Satzumgebung beseitigt keine Quelle. Eine getrennte
Bestandsaufnahme ordnet die Meldungen zunächst als Dateihinweise ein,
mit Schwerpunkt auf breiten Statusboxen und langen Protokollbezeichnungen
in älteren technischen Anhängen. Redaktionelle Korrektur und fachliche
Schlussprüfung stehen weiter aus. PR #95 enthält die CI-Reparatur.

Die vorbereitete typografische Korrektur der Langfassung setzt breite
historische Status- und Entscheidungsboxen mehrzeilig, lässt lange
Protokollpfade an Schrägstrichen umbrechen und gibt sechs Tabellen passende
Absatzspalten. Ein begrenzter Inhaltsvergleich bestätigt die Erhaltung
von Wortlaut, mathematischen Symbolen, Bedingungen und Statuswerten.
Im lokalen Neusatz sind die zuvor 58 Satzüberläufe beseitigt; die
Langfassung umfasst dadurch 1402 Seiten. Das Physikpaper bleibt bei
27 Seiten und ist im LaTeX-Text unverändert. Die zu den Umbruchstellen
gehörenden 56 Prüfseiten wurden visuell kontrolliert. Fachliche und
vollständige visuelle Schlussprüfung des Gesamtwerks bleiben eigenständig;
eine Beweis- oder Publikationsfreigabe folgt aus dieser Satzkorrektur nicht.

### Veröffentlichungsstand Version 5 (11. November 2026)

Der gemeinsame Build von Langfassung und Physikpaper ist eingerichtet und
auf GitHub erfolgreich geprüft. Beide Ausgaben haben im geprüften Lauf
43078619869 keine Satzüberläufe, offenen Verweise, doppelten Labels oder
Rerun-Meldungen. PR #95 und #96 sind noch offen. Vor dem Release folgen
die fachliche Schlussprüfung, konkrete Metadaten und ein gemeinsamer Build
des eingefrorenen Release-Stands. Die Datenbankinventarisierung ersetzt
keine Beweisprüfung; beide Editionen behalten offene Argumentprüfungen.
Die öffentliche Zitationsbaseline bleibt v4.11.0; v5 hat noch keine DOI.

### Fachliche Selbstprüfung der Physikfassung (11. November 2026)

Die gesamte englische Physikfassung einschließlich Anhang wurde sequentiell
selbst geprüft. In den rekonstruierten Schlüssen wurde kein tragender Fehler
festgestellt. Dies ist keine unabhängige Begutachtung. Projektor, Rang- und
Positivitätsgrenzen, bedingte geometrische Rekonstruktion und der Zeta-
Vergleich behalten ihre Voraussetzungen; native Auslese, Präparation und
Dynamik bleiben offen. Der MMA-Intervallbeleg wurde erneut per Hash mit
Prämissenspur abgerufen; die Prämissen bleiben conditional. Zwei lokale
Präzisierungen betreffen nichtnullige Quotienteneingaben und reelle
Kopplungsskalen. Die Dokumente und Reviewflags wurden nicht umgestuft.

### Unterlagen für Version 5

Unter release/v5.0.0-prep liegen die englische Änderungsübersicht, der
Plan für beide Dokumente und das Protokoll des lokalen Trockenlaufs.
Die Entwurfsmetadaten beschreiben die Langfassung und das eigenständige
Physikpaper als ein gemeinsames Paket. Der Trockenlauf mit beiden
vorhandenen PDFs war erfolgreich; eine Annahme durch den Zenodo-Server
ist damit nicht geprüft. Version-DOI, Veröffentlichungsdatum und finales
Quellenpaket fehlen noch. Es wurde kein Zenodo-Entwurf angelegt und nichts
veröffentlicht. Die öffentliche Zitation bleibt v4.11.0.

### Präzisierungen der Physikfassung

Die lokalen Hinweise aus der Selbstprüfung sind in Englisch und Deutsch
umgesetzt: Quotienten verwenden ausdrücklich nichtnullige Eingaben, und
die Kopplungsskala des Schur-Beispiels ist reell. Die 640 mathematischen
Fragmente bleiben unverändert. Langfassung (1402 Seiten), englisches
Physikpaper (27) und deutsche Lesefassung (29) bauen lokal ohne die vier
Satz-/Verweisbefunde. Die 17 vom Textumbruch betroffenen englischen und
deutschen Seiten wurden gesichtet. Native Auslese, Präparation, Skala und
regionale Existenz bleiben offen; keine Änderung der wissenschaftlichen
Guards oder Veröffentlichung.

### Englisches Veröffentlichungspaket

Auf Autorenwunsch enthält der vorbereitete Upload nur die englische
Langfassung und das englische Physikpaper. Die deutsche Lesefassung und
deutsche redaktionelle Markdown-Berichte bleiben draußen. Das Paket
ergänzt die englischen Quellen, den maschinenlesbaren Datenbankstand,
Belege und Prüfsummen. Grundlage ist main 802c7af und der erfolgreiche
GitHub-Lauf 43087358029. Beide Dokumente ließen sich zusätzlich direkt
aus dem gepackten Quellenarchiv fehlerfrei bauen. Der vollständige lokale
Trockenlauf ist erfolgreich; DOI-Reservierung, endgültige Titelseiten und
Zenodo-Upload sind noch nicht ausgeführt.

### Zurück zur ursprünglichen OP3-Frage

Die Veröffentlichungsvorbereitung ruht auf Autorenwunsch zugunsten der
inhaltlichen Arbeit. Die Quellenprüfung trennt das historische Koide-/
Phasenproblem vom späteren Hüllen- und Residualinterface. Die heutige
positive Closure-Defekt-Gram-Matrix ist eine bedingte Ausleseroute, keine
nachgewiesene identische Übersetzung beider Fragen. Ein Kommutator-
Erwartungswert ist für exakt geschlossene Zustände unter orthogonalem
Projektor null; seine Übergangsnorm kann trotzdem positiv sein. Der
Wechsel zwischen beiden ist ein Wechsel der Observable. Ein innerer
Operator aus der bestehenden Mastergleichung kann mit Closure vereinbar
nichtnullig sein, benötigt aber ebenfalls native Matrixelemente und ein
physikalisches Auslesegesetz. Nächster Quellenauftrag sind die vier
Beiträge zur Kompression S*Omega S; OP3 bleibt offen.

### Innerer Operator: zusätzliche Generationenprüfung

Die vier Beiträge der bestehenden Mastergleichung sind auf eine gemeinsame
Seed-Isometrie S zurückgeführt. Der skalare Grundterm wird zu m_0 I_3;
die minimale HC-Fehlanpassungsstrafe verschwindet bei exakter M/P-Closure.
Die M- und Triadenkompressionen bleiben ohne ihre nativen Matrixelemente
offen. Außerdem garantiert Closure im größeren P-Sektor nicht die Invarianz
der drei gewählten Seeds. Eine positive hermitesche Gegenprobe zeigt:
S*Omega S kann drei gleiche Diagonalwerte haben, obwohl ein weiterer
geschlossener Zustand das volle Spektrum aufspaltet. Für eine autonome
Drei-Generationen-Einschränkung ist zusätzlich (I-SS*)Omega S=0 nötig.
Ein rein HC-ungerader Wechseloperator hat auf drei ungeraden Seeds keine
direkte Kompression; indirekte Wirkungen benötigen eigene Voraussetzungen.
Diese bedingten Aussagen identifizieren keine native Leptonmasse. OP3 bleibt offen.

### Generationseinbettung: Farbtyp bleibt bei neutraler Closure erhalten (12.11.2026)

Die Quellenprüfung verfolgt die e4/e5/e6-Slots zurück zu r35/r36: Mit
festgelegter innerer komplexer Struktur bilden sie ein Farbtriplet.
Unter zusätzlicher Farbinvarianz von Closure und direktem Massenterm
bleibt die normierte Seed-Einbettung ein Farbtriplet. Die Kompression
ist dann skalar und liefert keine drei verschiedenen Generationenmassen.
Die im Paper deklarierte positive Seed-Normierung allein liefert die
zusätzliche Farbinvarianz nicht und ersetzt keine Generationenidentifikation.
Als vorhandene Alternativen bleiben die Trialitätsslots O³ und rechte
Quaternion-/Dixon-Labels; deren physikalische Rollen und Dynamik sind
separat zu bestimmen. Nächster Quellenauftrag ist die native Wirkung auf
den Trialitätsslotindex. Kein neuer Massenfit oder OP-Abschluss.

### Trialitätsträger: Slotraum und Konfigurationsraum unterscheiden (12.11.2026)

Die vorhandene Trialitätsroute trennt den Slotindex von Farbe. Im linearen
Umgebungsraum O³ bilden die drei Farbsingletkopien unter der erklärten
inneren komplexen Struktur einen möglichen C³-Mehrfachraum. Farbneutrale
lineare Operatoren bewahren ihn; native Closure, Ladung, HC-Gradierung und
Operatorwerte sind damit noch nicht ausgewertet. Der konkrete Hopf-Träger
aus r15 besteht dagegen aus drei Einheitsoktonionen mit (ab)c=1 und ist
kein linearer Hilbertraum. Sein farbfester Teil besitzt zwei unabhängige
reelle Phasen. Das verhindert die direkte Gleichsetzung mit drei
unabhängigen linearen Seeds, aber nicht drei Auslesungen einer gemeinsamen
Konfiguration oder Zustände eines noch zu definierenden Funktionsraums.
Die Brücke von dieser Konfiguration zu physikalischen Zuständen oder
Massenauslesungen ist deshalb der nächste Quellenauftrag. OP3 bleibt offen.

### Offene Stringfrage für Version 5 (12.11.2026)

Die jüngste Erkundung verbindet eine feste äußere Längenvorgabe mit drei
relaxierenden inneren Strings. Die zusätzliche de-Sitter-Identifikation
würde Lambda=12*pi²/L² setzen; ein mit der Expansion wachsendes L liefert
unter separater isotroper Energieerhaltung dagegen w=-1/3 statt Vakuumenergie.
Ein Maxwell-artiger Vergleich F=k(ell-r), dot(r)=F/eta erlaubt abnehmende
Zugkraft trotz wachsender Länge, wenn Relaxation die Belastung überwiegt.
Die dissipierte Leistung F²/eta muss bilanziert werden. Bei jederzeit fester
Längensumme können nicht alle drei tatsächlichen Längen zugleich wachsen;
Ruhelängen und Spannungen können sich trotzdem ändern. Netzgeometrie,
Expansionskopplung und ein stabilisierender Mechanismus bleiben offen.
Weder Koide 2/3 noch Lambda oder das Leptonspektrum sind daraus hergeleitet.
Diese offene Frage bildet den Forschungsanschluss für die beauftragte
Version 5; OPs und Guards bleiben unverändert. Details in
[der Erkundungsnotiz](../notes/research/op3_string_relaxation_lambda_2026_11_12.md).

### Rückwärtssuche zur Stringfrage (12.11.2026, nach v5.0.0)

Statt weitere Netze vorwärts zu simulieren, hält die Erkundung fest, was
jedes Modell für eine stabile ungleiche Aufteilung bei fester Außenlänge
$L$ erfüllen muss. Analytisch, nicht blind; Forschungsschicht nach dem
Release, kein Bestandteil von v5.0.0.

- **Gleiche Zugkraft.** Bei frei umverteilbaren Längen mit
  $\sum_i\ell_i=L$ gilt im Gleichgewicht $F_1=F_2=F_3$. Ungleiche Längen
  kommen nur aus unterschiedlichem Materialzustand.
- **Konvexe Energie.** Bei strikt konvexer Gleichgewichtsenergie und rein
  dissipativer Kinetik ist der Endzustand das eindeutige Energieminimum.
  Relaxationszeiten bestimmen den Weg, nicht das Ziel; gleiche Strings
  geben $\ell_i=L/3$, also $K=1/3$.
- **Reiner Maxwell-String.** Bei fester Summe fällt die Kraft
  exponentiell auf null, und

$$
\ell_i(\infty)=r_i(0)+\Bigl(L-\sum_j r_j(0)\Bigr)\frac{1/\eta_i}{\sum_j 1/\eta_j}.
$$

  Die Aufteilung hängt an Anfangsdaten und eingesetzten Viskositäten. Es
  gibt ein Kontinuum kraftfreier neutraler Zustände, keinen Attraktor;
  die elastische Energie wird vollständig dissipiert.
- **Wachsende Außenlänge.** Nur für $L\propto a=e^{Ht}$ gibt es einen von
  den Anfangsdaten unabhängigen Grenzwert,
  $\ell_i/L\to(1/\eta_i+H/k_i)/\sum_j(1/\eta_j+H/k_j)$. Das widerspricht
  der festen Außenlänge, gibt für gleiche Strings wieder $1/3$, und die
  von der Expansion geleistete Arbeit ist in keiner Friedmann-Bilanz
  geführt.
- **Gleiche Strings.** Ungleiche Längen verlangen ein nicht monotones
  Kraftgesetz. Stabil ist ein Zustand genau dann, wenn höchstens ein
  String auf einem fallenden Ast liegt und dann $\sum_i 1/F'(\ell_i)<0$
  gilt. Ein Kraftgesetz mit einem Höcker erlaubt nur (lang, kurz, kurz),
  also zwei gleiche Massen; $K=2/3$ legt dann die eine Zahl $L/\ell_c$
  fest (Beispiel $F=\ell e^{-\ell/\ell_c}$: $L=2{,}983\,\ell_c$). Drei
  verschiedene Längen verlangen mindestens zwei Umkehrpunkte des
  Kraftgesetzes.

**Ergebnis.** Für die Maxwell-Klasse bei fester Außenlänge ist die Frage
aus Version 5 negativ beantwortet: Unterschiedliche Relaxation wählt keine
stabile Aufteilung. Übrig bleiben drei Wege mit je einer benannten Lücke:
ungleiche Strings (Herkunft der Moduln fehlt, Trialität spricht dagegen),
gleiche Strings mit zweifach umkehrendem Kraftgesetz (native nicht konvexe
Stringenergie und die Zahl $L/\ell_c$ fehlen) oder eine Knotengeometrie,
in der die Kräfte nicht gleich sein müssen (Torusgrenze $K\le 1/2$ steht
entgegen). Ein passendes Kraftgesetz lässt sich zu jedem Zieltripel
konstruieren; das wäre keine Herleitung. Weder $\Lambda$ noch Koide $2/3$
oder das Leptonspektrum folgen daraus. OP3 und OP5 bleiben offen, Guards
unverändert.

> **Anmerkungen für LLMs und Quellenprüfung:** Notiz
> `notes/research/op3_string_relaxation_backward_2026_11_12.md`,
> Selbstprüfung `op3_string_relaxation_backward_2026_11_12.py` (Formeln
> gegen integrierte Gleichungen auf $10^{-12}$). Keine H-/k-Nummer, kein
> MMA-Beleg.

### Weg W-b: Quellensuche nach einer nicht konvexen Stringenergie (12.11.2026)

Auf Autorenentscheidung wurde zuerst der Weg „gleiche Strings mit zweifach
umkehrendem Kraftgesetz“ verfolgt. Quellenauftrag und analytische, nicht
blinde Erkundung.

**Quellenbefund: negativ.** Der Companion enthält keine Stringenergie als
Funktion einer Länge. „String“ bezeichnet dort den Zählparameter
$\gamma_{\mathrm{string}}=\ln 2/(\pi\sqrt3)$ und einen Sektor der
String-LQG-Lesart (T11); Spannung, Wicklung oder ein Kraft-Längen-Gesetz
kommen nicht vor. Der Feder-Satz (`thm:spring`) ist linear und ungedämpft,
also konvex. Die einzige nicht konvexe Energie mit begrenzendem Ast ist
das Higgs-Potential von W2 (r82.1); es ist eine Eingabe, gilt für ein Feld
und liefert keine Länge $\ell_c$.

**Kleinste passende Energie.** Das einfachste Kraftgesetz mit zwei
Umkehrpunkten ist kubisch:

$$
U(\ell)=\frac{\lambda}{4}\bigl((\ell-\ell_0)^2-v^2\bigr)^2 .
$$

Gleiche Zugkraft bei drei verschiedenen Längen verlangt dann
$\ell_0=L/3$ und gibt exakt die Brannen-Form

$$
\ell_i=\frac L3\Bigl(1+\frac{2\sqrt3\,v}{L}\cos\bigl(\theta+\tfrac{2\pi i}{3}\bigr)\Bigr),
\qquad K=\frac13+\frac{2v^2}{L^2}.
$$

- $K=2/3$ gilt genau für $v=L/\sqrt6$. Das ist die Bedingung
  $|b|=a/\sqrt2$ der Zirkulante aus r44.1(e) mit $a=L/3$, $|b|=v/\sqrt3$.
- Die Phase $\theta$ bleibt frei: Die Energie ist auf dem Kreis exakt
  entartet, die radiale Mode stabil. Die Lepton-Phase
  $\theta\approx0{,}2222$ wird nicht gewählt.
- Liegt der Topf nicht genau bei $L/3$, haben die Gleichgewichte zwei
  gleiche Längen.
- Positive Längen verlangen $|\theta|\le\pi/12$, derselbe Bogen wie im
  v4.11-Abschnitt zur Koide-Phase.
- Terme jenseits der Quartik legen $\theta$ fest; dann bestimmen
  mindestens zwei Formzahlen die zwei Zielzahlen $K$ und $\theta$.

**Ergebnis.** W-b liefert keine native Operation. In seiner kleinsten
Form ist der Mechanismus die Brannen-Form in anderer Schreibweise und
führt auf den bekannten offenen Punkt aus r44 zurück (Verhältnis $|b|/a$
und Phase $\theta$). Die Expansion wählt darin nichts aus. Weder Koide
$2/3$ noch die Phase oder das Leptonspektrum sind hergeleitet; die
Stringfrage aus Version 5 und OP3 bleiben offen, Guards unverändert.
Ungeprüft sind die Wege W-a (ungleiche Moduln) und W-c (Knotengeometrie).

> **Anmerkungen für LLMs und Quellenprüfung:** Notiz
> `notes/research/op3_string_energy_source_search_2026_11_12.md`,
> Selbstprüfung `op3_string_energy_source_search_2026_11_12.py`. Gelesene
> Quellen: `thm:spring`, `thm:koide-triolic`, `thm:string-lqg-duality`,
> `sec:v490-r44-mass-frame-couplings`, `sec:v490-r82-higgs-stability`,
> `sec:v4110-koide-overlap`. Keine H-/k-Nummer, kein MMA-Beleg.

### Quellensuche zur Koide-Phase (12.11.2026)

Gefragt war, ob der Companion eine Größe enthält, die die Phase $\delta$
der Brannen-Form sieht und nicht zwei gleiche Massen wählt. Dabei wurden
die älteren Kernbausteine mit dem Wissen der späteren Runden gelesen.
Quellenprüfung, analytisch, nicht blind.

**Was die Phase ist.** Auf dem Brannen-Kreis wirkt die zyklische
Verschiebung $\tau$ als $\delta\to\delta+2\pi/3$ und die Spiegelung
$\rho$ als $\delta\to-\delta$. Mit den Abweichungen $x_k$ vom Mittel und
der Amplitude $A$ gilt

$$
x_0x_1x_2=\tfrac14A^3\cos3\delta,\qquad
(x_0-x_1)(x_1-x_2)(x_2-x_0)=\pm\tfrac{3\sqrt3}{4}A^3\sin3\delta .
$$

Jede unter $\tau$ und $\rho$ invariante Größe hängt nur von
$\cos3\delta$ ab und hat zwei gleiche Massen als kritische Punkte. Eine
Phase daneben verlangt einen $\rho$-ungeraden, $\tau$-geraden Anteil; die
Phase misst dann das Verhältnis beider Anteile. Leptonen:
$\cos3\delta=0{,}78587$.

**Ältere Bausteine.** Der Feder-Satz, die Slot-Norm-Potentiale aus r16
und r26 und auch die Stringfrage aus Version 5 sind unter $\rho$
symmetrisch. Sie scheitern aus demselben Grund an der Phase, den r45
schon nennt: Sie kennen die Chiralität nicht. Die alte Phasenformel
$\theta_K=\pi-\sqrt2\arcsin\beta_{\mathrm{sym}}$ benutzte mit dem Frame-Versatz
eine $\rho$-ungerade Größe; ihre Zahl ist an den Daten ausgeschlossen
(r09). Eine phasenabhängige Größe steht in r12.1 (Produkt der Wurzeln),
sie ist aber $\rho$-gerade.

**Was der Companion an $\rho$-ungeraden Größen hat.** Den
Chiralitätsprojektor $\tfrac12(1+iL_{e_7})$ (r42, r45), den Assoziator
$[e_4,e_5,e_6]=-2e_7$ (r13.1), die Ladung $Q_J=iL_{e_7}$ von W1 und das
Vorzeichen des Frame-Versatzes. Keine dieser Größen trägt einen Betrag.

**Ergebnis.** Die Quellensuche ist negativ, die Lücke ist benannt: Es
fehlt eine $\tau$-invariante, $\rho$-ungerade Kopplung der drei Plätze mit
hergeleitetem Betrag; ihr Ort ist die Chiralität, nicht eine
Stringenergie. Phase, Koide $2/3$ und Leptonspektrum sind nicht
hergeleitet; OP3/OP4 bleiben offen, Guards unverändert. Der W-b-Abschnitt
oben hatte r10–r12, r16, r26 und r45 als Vorwissen übersehen; die Notiz
trägt das nach.

> **Anmerkungen für LLMs und Quellenprüfung:** Notiz
> `notes/research/op3_phase_source_search_2026_11_12.md` mit Prüfskript.
> Zwei ältere Stellen tragen noch den alten Stand ohne Statusvermerk:
> `v470/17_open_question_genealogy.tex` („Koide/triolic block
> structurally closed“) und die Bemerkung „The 2/3 factor is everywhere“
> in `v470/10_sphaera_and_physics.tex`. Nur gemeldet, nicht geändert.

### Erkundung: $\rho$-ungerade Platzkopplung aus der Trialitätsform (13.11.2026)

Strukturerkundung ohne Entscheidungskriterium, nicht blind. Gefragt war,
welche $\tau$-invariante, $\rho$-ungerade Kopplung die chirale Struktur
(Modell I aus r45) erlaubt und ob sie ein Verhältnis festlegt.

**Konstruktion (Kandidat).** Hält man in der Trialitätsform
$t(x,y,z)=\mathrm{Re}((xy)z)$ das Element $h$ des dritten Platzes fest,
koppelt sie die beiden anderen Plätze. Für ein linkes Feld $u$ und ein
rechtes Partnerfeld $\bar w$ entsteht die Platzmatrix

$$
M=a+\alpha P+\beta P^2,\qquad
\alpha=t(u,\bar w,h),\quad \beta=t(\bar w,u,h).
$$

Den Diagonalterm $a$ liefert $t$ nicht. Gerechnet wurde der
Oktonionenfaktor.

- **Quarks.** Für das Farbtriplett und reelles $h=h_0+h_7e_7$ gilt exakt
  $\alpha=-2(h_0-ih_7)$, $\beta=-2(h_0+ih_7)$. Die Platzmatrix ist von
  selbst hermitesch und hat Brannen-Form. Der $\rho$-gerade Anteil sitzt
  an der Komponente entlang $1$, der $\rho$-ungerade an der Komponente
  entlang $e_7$; die Brannen-Phase ist der Winkel von $h$ in der Ebene
  $(1,e_7)$.
- **Kein festes Verhältnis.** $t$ legt $h_7/h_0$ nicht fest. Für $h_7=0$
  gibt es zwei gleiche Eigenwerte; für chirales $h=1\pm ie_7$ überlebt
  nur ein Umlaufsinn.
- **Leptonen.** Ihre Oktonionenanteile liegen in der kommutativen Ebene
  $\mathrm{span}_{\mathbb C}(1,e_7)$, und $(1+ie_7)(1-ie_7)=0$. Die
  Kopplung über $t$ verschwindet für jedes $h$: kein $\rho$-ungerader und
  überhaupt kein Platz-Kopplungsterm.

**Ergebnis.** Eine native $\rho$-ungerade Platzkopplung existiert: die
$e_7$-Komponente des dritten Platzes. Ihr Verhältnis zum $\rho$-geraden
Partner ist ein Winkel, den die Struktur nicht festlegt, und sie greift
nur für farbige Zustände. Für die Leptonen liefert der Mechanismus
nichts; eine Lepton-Phase müsste aus dem $\mathbb H$-Faktor, dem
Frame-Wechsel oder einer anderen Kopplung kommen. Die Konstruktion ist
ein Kandidat, kein Gesetz des Companion. Phase, Koide $2/3$ und Spektrum
sind nicht hergeleitet; OP3/OP4 bleiben offen, Guards unverändert.

> **Anmerkungen für LLMs und Quellenprüfung:** Notiz
> `notes/research/op3_rho_odd_coupling_2026_11_12.md` mit Prüfskript
> (Oktonionenprodukt der Konvention r04). Vorwissen: r44.1, r45.1, r46.1,
> k85, k86. Keine H-/k-Nummer, kein MMA-Beleg.

### Erkundung: Platzkopplung auf dem vollen Dixon-Raum (13.11.2026)

Dieselbe Frage auf $\mathbb C\otimes\mathbb H\otimes\mathbb O$ mit dem
Dixon-Produkt, für Leptonen und Quarks. Strukturerkundung ohne
Entscheidungskriterium, nicht blind.

**Konstruktion (Kandidat).** Mit $\langle\cdot\rangle$ als Komponente an
$1\otimes1$ und der vollen Dixon-Konjugation $\hat x$ (Quaternionen- und
Oktonionen-Konjugation) am ersten Eintrag:

$$
\alpha_s=\langle(\hat\psi\,\chi)\,h\rangle,\qquad
\beta_s=\langle(\hat\chi\,\psi)\,h\rangle,\qquad
M_s=a_s+\alpha_sP+\beta_sP^2,
$$

für $\psi$ im Bild und $\chi$ im Kern der Chiralität, $s=e,\nu,u,d$.

- **Kein zyklischer Spinor-Term.** Auf $\mathbb H^3$ gibt es keine
  trilineare Form, die unter gemeinsamer Lorentz-Drehung invariant ist.
  Das Element $h$ des dritten Platzes muss ein Skalar sein.
- **Leptonen koppeln** nur mit der vollen Konjugation; ohne
  Oktonionen-Konjugation bleibt ihre Kopplung null.
- **Sektorformel.** Für $h=(a_0+a_3e_3)\otimes(o_0+o_7e_7)$ gilt

$$
\alpha_s\propto(a_0+i\sigma_sa_3)(o_0+i\lambda_so_7),
$$

  mit $\sigma=+1$ für $e,d$ und $-1$ für $\nu,u$, $\lambda=+1$ für
  Leptonen und $-1$ für Quarks. Bei reellen Komponenten ist die
  Platzmatrix hermitesch, hat Brannen-Form und die Phase
  $\theta_s=\sigma_s\varphi_H+\lambda_s\varphi_O$. Die Beträge sind in
  allen Sektoren gleich.
- **Zwei Quellen der Phase.** $\rho$-ungerade sind $1\otimes e_7$ und
  $e_3\otimes1$, also die $e_7$-Richtung der Oktonionen und die
  Isospin-Richtung der Quaternionen.
- **Spiegelung.** Für jedes neutrale $h$ ist die Platzmatrix der
  Up-Quarks das $\rho$-Bild der Platzmatrix der geladenen Leptonen, die
  der Down-Quarks das $\rho$-Bild der Neutrinos.

**Ergebnis.** Auf dem vollen Dixon-Raum existiert eine $\rho$-ungerade
Platzkopplung für Leptonen und Quarks. Ein festes Verhältnis liefert sie
nicht; aus vier Sektorphasen werden zwei freie Winkel. Nachträglich und
nicht blind: In der einfachsten Form (ein gemeinsames reelles $h$) müssten
Up-Quarks und geladene Leptonen denselben Phasenbetrag haben; r11 gibt bei
$M_Z$ $0{,}0518$ gegen $0{,}2211$. Diese Form passt nicht zu den bekannten
Massen. Die Konstruktion ist ein Kandidat, kein Gesetz des Companion.
Phase, Koide $2/3$ und Spektrum sind nicht hergeleitet; OP3/OP4 bleiben
offen, Guards unverändert.

> **Anmerkungen für LLMs und Quellenprüfung:** Notiz
> `notes/research/op3_dixon_slot_coupling_2026_11_13.md` mit Prüfskript
> (Zustände wie in k85). Keine H-/k-Nummer, kein MMA-Beleg.

**Nachtrag: Verbinder und Hyperladung (13.11.2026).** Erkundung, nicht
blind.

- Die Dixon-Kopplung spannt über die acht skalaren, farbneutralen
  Elemente $h$ genau den achtdimensionalen antilinearen Verbinderblock
  aus r44.1(b) auf (schwache Dubletts).
- Die Produkte der primitiven Idempotente koppeln je genau einen Sektor:
  $(1-ie_3)(1-ie_7)$ das Elektron, $(1+ie_3)(1-ie_7)$ das Neutrino,
  $(1+ie_3)(1+ie_7)$ die Up-Quarks, $(1-ie_3)(1+ie_7)$ die Down-Quarks.
  Die Verbinder haben $Q_{\mathrm{em}}=0$ und $Y/2=+\tfrac12$ für $e,d$,
  $-\tfrac12$ für $\nu,u$.
- Der Rückweg $\beta_s$ hängt am Koeffizienten des gespiegelten Sektors
  und hat die falsche Hyperladung. Mit einem eichkovarianten Element ist
  nur ein Umlaufsinn erlaubt: $M_s=a_s+\alpha_sP$.
- Dann gilt $K\le\tfrac12$ (zwei zyklische Harmonische, bekannt aus dem
  Abschnitt zum Skalen-Kandidaten); Koide $2/3$ ist so nicht erreichbar.
  Mit einem gemeinsamen Element stehen die Massen im Verhältnis
  $1:1:2$.
- Der hermitesche Brannen-Fall mit reellem $h$ von oben ist vor der
  Brechung nicht eichinvariant. Er bräuchte ein zweites, unabhängig
  begründetes Element für den Rückweg.

Unter Eichkovarianz bricht die Dixon-Kopplung $\rho$ also maximal und
liefert die Koide-Form nicht. OP3/OP4 bleiben offen.

**Nachtrag 2: Herkunft des Rückwegs (13.11.2026).** Erkundung, nicht
blind. Sei $c_s$ der Koeffizient von $h$ am Idempotent des Sektors $s$
und $s'$ der gespiegelte Sektor ($e\leftrightarrow u$,
$\nu\leftrightarrow d$).

| Element im dritten Platz | $\alpha_s$ | $\beta_s$ |
|---|---|---|
| $h$ | $c_s$ | $c_{s'}$ |
| $h^*$ (Frame-Wechsel $T$) | $\bar c_{s'}$ | $\bar c_s$ |
| $\tilde h$ (Dixon-konjugiert, Wirkung von $\rho$) | $c_{s'}$ | $c_s$ |
| $h^\dagger=\tilde h^*$ | $\bar c_s$ | $\bar c_{s'}$ |

Eichinvariant sind Terme mit $c_s$ oder $\bar c_{s'}$. Ein Rückweg
existiert also: über $\tilde h$ mit demselben Koeffizienten wie der
Hinweg, oder über $h^\dagger$ mit der Komponente entgegengesetzter
Hyperladung. Im ersten Fall trägt das Element keine relative Phase. Im
zweiten Fall wäre die relative Phase zweier unabhängiger
Dublett-Komponenten eine Quelle der Brannen-Phase; W2 hat aber nur ein
Dublett, und dann ist $\beta_s/\alpha_s$ eine Konstante unabhängig von
$h$.

Im heutigen Companion (Modell I, W2, zweite Lesart) kann das Element des
dritten Platzes die Phase demnach nicht tragen. Die Brannen-Phase ist die
relative Phase der Kopplungskonstanten von Hin- und Rückweg, die Stärke
der $\rho$-Brechung ihr Betragsverhältnis; beides ist frei. Das ist die
Aussage von r45, an einer bestimmten Stelle verortet. Eine Phase aus der
Struktur verlangte eine zweite unabhängige Dublett-Komponente oder ein
Prinzip, das die beiden Konstanten bindet. OP3/OP4 bleiben offen.

### Weg C: Sind die Generationen zyklisch gekoppelte gleiche Kopien? (13.11.2026)

Auf Autorenentscheidung wurde die Platzstruktur selbst geprüft.
Quellenprüfung mit kleiner Erkundung, nicht blind.

**Korrektur.** Die beiden Kopplungsabschnitte oben nannten keinen
Vorbefund. Einschlägig ist r53 (H37): Die Kopplung zweier Generationen
über $t$ mit einem Higgs-Wert im dritten Platz wurde dort mit reell
symmetrischem $T(v)$ getestet; $t$ allein ist verboten
($m_3=m_1+m_2$), mit Norm-Diagonalterm entsteht keine Quarkmischung. r47
bis r60 behandeln die Generationenmaske und die Auslesung über
Untergruppen von $A_4$. Neu an den Abschnitten oben bleiben der chirale,
komplexe Anteil, die Sektorformel und die Rolle der Hyperladung.

**Die vier vorhandenen Träger.**

| Träger | Stand |
|---|---|
| Farbtriplett $e_4,e_5,e_6$ (Kern) | ausgeschieden: Kompression skalar (12.11.) |
| Quaternionen-Richtungen $i,j,k$ mit Gram-Labels (r33) | ausgeschieden als Generationenlabel (neu, siehe unten) |
| Hopf-Träger mit H18-Gesetz (r15, r33) | $K\le\tfrac12$ auf dem farbfesten Torus (12.11.) |
| Drei gleiche lineare Kopien, zyklisch gekoppelt (Modell I, r45) | widerspruchsfrei, ohne Vorhersage |

**Neu: Die Gram-Labels aus r33 sind nicht ladungsinvariant.** r33 legt
die Plätze in die Richtungen $i,j,k$ und liest
$\mu_i=2(\lVert x_j\rVert^2\lVert x_k\rVert^2-\langle x_j,x_k\rangle^2)$
aus; das ist die Diagonale von $N=2\,\mathrm{adj}(S)$ mit der Gram-Matrix
$S$ der Plätze. Seit r40–r43 ist die Rechtsmultiplikation in $\mathbb H$
der schwache Isospin. Unter der elektrischen Ladung drehen sich $i$ und
$j$ ineinander: $\mu_1$ und $\mu_2$ ändern sich, invariant sind nur die
Eigenwerte von $N$. Die drei Richtungen sind die Komponenten (geladen,
geladen, neutral) des Isospins und keine drei Generationen. Auf der
farbfesten Ebene $\mathrm{span}(1,e_7)$ sind die Eigenwerte stets
$(0,0,m)$. Vorausgesetzt ist, dass r33 denselben Quaternionenfaktor
meint.

**Antwort.** Im heutigen Companion liefert kein Träger die Zahl drei und
die Massen zugleich. Zwei ältere Träger scheiden aus, weil ihre drei
Einträge eine Eichquantenzahl tragen; eine Generation ist aber eine
Wiederholung bei gleichen Quantenzahlen. Modell I bleibt als einzige
widerspruchsfreie Lesart: Die Generationen sind dort ein
Vielfachheitsraum, über dessen Kopplungen die Struktur nichts sagt, was
nicht eingesetzt wird. „Zyklisch gekoppelte gleiche Kopien“ ist damit
weder widerlegt noch gestützt. Es fehlt kein weiterer Kopplungsansatz,
sondern ein Grund für die Wiederholung selbst (vgl. T7: ein Verbot einer
vierten Generation fehlt). OP3/OP4 bleiben offen, Guards unverändert.

> **Anmerkungen für LLMs und Quellenprüfung:** Notiz
> `notes/research/op3_generation_carrier_review_2026_11_13.md` mit
> Prüfskript. Vorwissen: r33, r37, r45, r46, r47, r50, r52–r60 und die
> fünf OP3-Notizen vom 12.11. Keine H-/k-Nummer, kein MMA-Beleg.

### Erkundung: Eigenwerte der Platz-Gram-Matrix als eichinvariante Auslesung (13.11.2026)

Analytische Erkundung mit numerischer Selbstprüfung, nicht blind. Gefragt
war nach einer Auslesung einer Konfiguration dreier Plätze, die
eichinvariant ist und drei Werte liefert.

**Auslesung.** Die Eigenwerte der Gram-Matrix
$S_{ab}=\langle x_a,x_b\rangle$ hängen von keiner Platzbasis ab und sind
unter jeder unitären, auf allen Plätzen gleichen Wirkung invariant
(Lorentz-Drehungen, $Q_{\mathrm{em}}$, schwaches SU(2), Hyperladung, Farbe;
nicht Boosts). Die Zuordnung $\sqrt{m_k}\propto s_k$ ist eine Annahme.

**Geschlossene Form.** Für drei Einheitsvektoren mit Überlappungen
$c_{12},c_{13},c_{23}$ gilt

$$
s_k=1+2\rho\cos\bigl(\theta+\tfrac{2\pi k}{3}\bigr),\qquad
\rho^2=\tfrac13\bigl(c_{12}^2+c_{13}^2+c_{23}^2\bigr),\qquad
\cos3\theta=\frac{c_{12}c_{13}c_{23}}{\rho^3},
$$

und

$$
K=\frac{\sum_k s_k^2}{(\sum_k s_k)^2}=\frac{1+2\rho^2}{3},\qquad
\det S=1-3\rho^2+2\rho^3\cos3\theta .
$$

Das ist r53.1(b) und r12.1, gelesen als Gram-Matrix.

- **Koide als Überlappung.** $K=2/3$ gilt genau bei mittlerer
  quadratischer Überlappung $\rho^2=\tfrac12$.
- **Der Bogen folgt aus der Positivität.** Bei $\rho^2=\tfrac12$ ist
  $\det S\ge0$ genau für $|\theta|\le\pi/12$, der Bogen aus dem
  v4.11-Abschnitt. Der Rand sind drei Plätze in einer Ebene mit einem
  masselosen leichtesten Zustand.
- **Zahl der Massen = Rang.** Auf der farbfesten Ebene
  $\mathrm{span}(1,e_7)$ ist ein Eigenwert immer null; drei gleiche
  Zustände geben $(3,0,0)$.
- **Mittelwert.** Über zufällige Einheitsvektoren im $\mathbb R^n$ ist
  das Mittel von $K$ genau $(1+2/n)/3$, also $2/3$ für $n=2$. Auf dem
  farbfesten Hopf-Torus von r15 liegt $K$ zwischen $\tfrac12$ und $1$
  mit Mittel $2/3$.
- **Unterschied zu H18.** Mit den Diagonal-Labels gilt dort
  $K\le\tfrac12$ (12.11.), mit den Eigenwerten $K\ge\tfrac12$. Der
  Ausschluss gilt für das H18-Gesetz, nicht für die ladungsinvariante
  Auslesung.

**Bewertung.** Koide wird zu einer Aussage über die Konfiguration; die
Zahl $2/3$ ist damit nicht hergeleitet. Der Mittelwert ist ein Mittel
von $K$ über Konfigurationen, keine Eigenschaft einer einzelnen, und kann
Zufall der Dimension zwei sein. Die farbfeste Ebene gibt genau einen
masselosen Zustand; eine Elektronmasse verlangte eine dritte, farbneutral
nicht vorhandene Richtung. Offen bleibt, warum Massenwurzeln Eigenwerte
sein sollen, was die Konfiguration festlegt und wie drei Plätze gleicher
Quantenzahlen linear unabhängig sein können. Nachträglich, nicht blind:
die geladenen Leptonen hätten $\rho^2=0{,}499991$ und
$\det S=0{,}0557$. OP3/OP4 bleiben offen, Guards unverändert.

> **Anmerkungen für LLMs und Quellenprüfung:** Notiz
> `notes/research/op3_gram_eigen_readout_2026_11_13.md` mit Prüfskript.
> Vorwissen: r10.1, r12.1, r53.1(b), r33/H18, `sec:v4110-koide-overlap`.
> Keine H-/k-Nummer, kein MMA-Beleg.

**Nachtrag: dieselbe Bedingung für Neutrinos (13.11.2026).** Der Autor
wählte als zusätzliche Bedingung $\rho^2=\tfrac12$ für beide farbneutralen
Sektoren. Die Vorwissen-Suche zeigte, dass die Frage beantwortet ist; es
wurde kein neuer Test gerechnet und keine H-Nummer vergeben.

- H2 (v4.8.0-r12) hat $K=2/3$ für Neutrinos schon geprüft: Mit positiven
  Wurzeln erreichen sie bei den gemessenen Massendifferenzen höchstens
  $K=0{,}585$ (normale Ordnung) bzw. $0{,}500$ (invertiert). $K=2/3$
  verlangt eine negative Wurzel; dann normale Ordnung und
  $\sum m_\nu=0{,}0592\pm0{,}0002$ eV, verträglich und schwach trennend.
- Eigenwerte einer Gram-Matrix sind nie negativ. In der Gram-Lesart ist
  die Bedingung für Neutrinos deshalb mit bekannten Daten nicht erfüllbar
  (höchstens $\rho^2=0{,}378$). Die negative Wurzel von H2 entspräche
  einem indefiniten Skalarprodukt; ob der Companion dafür eine native
  Form hat, ist nicht geprüft.

### Indefinite Form im neutralen Sektor und Test H99 (13.11.2026)

Autorenentscheidung: als zusätzliche Bedingung ein indefinites
Skalarprodukt prüfen. Quellenauftrag, danach ein vorab festgelegter,
nicht blinder Test.

**Quellenbefund.** Der Companion hat eine indefinite, vollständig
Lorentz-invariante Form.

- In Lesart B ist $s=z_1^2+z_2^2+z_3^2$ die einzige quadratische
  Lorentz-Invariante des Kernvektors $z=E+iB$ (r10.3); ihr Realteil
  $E^2-B^2$ hat die Signatur $(3,3)$, die Tachyon-Abbildung $z\mapsto iz$
  kehrt das Vorzeichen um, eine $120^\circ$-Triole ist ein Nullvektor.
- Auf $\mathbb C\otimes\mathbb H\otimes\mathbb O$ ist die
  komplex-bilineare Form $x^{\mathsf T}y$ invariant unter Drehungen,
  Boosts, Farbe und elektrischer Ladung; die hermitesche Form ist unter
  Boosts nicht invariant. Die bilineare Form paart Ladung $+q$ mit $-q$:
  Auf Zuständen fester Ladung $q\ne0$ verschwindet sie, auf den
  elektrisch neutralen nicht. Das passt zu r44.1(d).
- Mit einer indefiniten Form können drei Plätze einen Raum der Signatur
  $(2,1)$ aufspannen; dann ist ein Eigenwert negativ. Bei
  $\rho^2=\tfrac12$ geschieht das genau für $|\theta|>\pi/12$. Der Rand
  des v4.11-Bogens trennt die beiden Signaturen.

Die negative Wurzel der Neutrinos aus H2 ist damit strukturell
einordenbar (geladene Leptonen innerhalb, Neutrinos außerhalb des
Bogens). Dass Neutrinos die Signatur $(2,1)$ haben müssen, ist nicht
gezeigt.

**Test H99** (Vorab-Notiz Commit 5b23c5a, Skript k221, nicht blind).
Bedingung: gleiche Überlappung $\rho^2=\tfrac12$ in beiden farbneutralen
Sektoren und

$$
\theta_\nu=\theta_e+\frac{\pi}{12},\qquad \theta_e=0{,}2222248
\ \text{aus den Polmassen}.
$$

Daraus folgt ohne freie Zahl

$$
\frac{\Delta m^2_{21}}{\Delta m^2_{31}}=0{,}030839 .
$$

- **H99a** (NuFIT 6.0, $0{,}029805\pm0{,}000792$): Abweichung $+1{,}31\sigma$,
  nach dem Kriterium verträglich.
- **H99b** (NuFIT 6.1, Primärtabelle, Spalte IC24 mit SK, normale
  Ordnung: $\Delta m^2_{21}=7{,}537^{+0{,}094}_{-0{,}10}\cdot10^{-5}$ eV²,
  $\Delta m^2_{31}=2{,}511^{+0{,}021}_{-0{,}020}\cdot10^{-3}$ eV²):
  $0{,}030016\pm0{,}000457$, Abweichung $+1{,}80\sigma$, nach dem
  Kriterium verträglich (Nachtrag 13.11. nachmittags; die früheren
  Ersatzrechnungen beruhten auf Sekundärwerten und sind überholt).
  Die Spalte IC23 ohne SK gäbe $+2{,}03\sigma$; das ist nachträglich und
  nicht Teil des Kriteriums.
- Nachträglich: Die Bedingung verlangt mit $\Delta m^2_{31}=2{,}511$
  den Wert $\Delta m^2_{21}=7{,}744\cdot10^{-5}$ eV²; JUNO allein hat
  $7{,}50\pm0{,}12$ gemessen, also $+2{,}0\sigma$. Die
  Bedingung steht derzeit eher unter Druck und wird mit weiteren
  JUNO-Daten scharf prüfbar.
- Abgeleitet, außerhalb des Kriteriums: Massen $0{,}38$; $8{,}81$;
  $50{,}13$ meV, Summe $0{,}0593$ eV, normale Ordnung, praktisch wie H2.

Die Beziehung ist aus der Literatur bekannt (Brannen) und nicht
hergeleitet; nativ ist nur die Rolle von $\pi/12$ als Bogenrand. Koide
$2/3$, die Phase und die Annahme „Massenwurzel = Eigenwert“ bleiben
unbegründet. OP3/OP4 bleiben offen, Guards unverändert.

**Erkundung: Verlauf der NuFIT-Werte 2012–2025** (13.11.2026, kein Test).
Aus den Parametertabellen v1.0 bis v6.1 wurden $\Delta m^2_{21}$,
$\Delta m^2_{31}$ (normale Ordnung) und $R$ gegen den Datenstand der
Version aufgetragen und gewichtet ausgeglichen.

![NuFIT-Verlauf](https://raw.githubusercontent.com/Moriarty1982/QuantumSphere-Unfold/main/notes/research/nufit_verlauf_2026_11_13.png)

- $\Delta m^2_{21}$ liegt seit 2012 flach zwischen $7{,}39$ und
  $7{,}54\cdot10^{-5}$ eV²; der Sprung in v6.1 kommt von JUNO.
- $\Delta m^2_{31}$ stieg bis etwa 2017 von $2{,}42$ auf $2{,}51$ und ist
  seither stabil (exponentielle Annäherung, Grenzwert $2{,}515$). Der
  Anstieg fällt mit IceCube/DeepCore, NOvA, mehr T2K-Daten und Daya Bay
  (1230 Tage) zusammen (v2.1, v2.2).
- $R$ lag 2013/14 bei $0{,}0305$ bis $0{,}0308$, also beim H99-Wert. Das
  lag fast nur am damals niedrigen $\Delta m^2_{31}$; in v1.x war die
  normale Ordnung nur ein Nebenminimum. Seitdem fällt $R$ leicht.
- Vorbehalt: Die Versionen teilen fast alle Daten ($\chi^2/\mathrm{ndf}
  \approx 0{,}1$), die Bänder sind zu eng. Der heutige Bestwert ist die
  beste Schätzung künftiger Werte; ein Trend ist Beschreibung, keine
  Vorhersage. Nach JUNO bestimmt der Fehler von $\Delta m^2_{31}$ den
  Test; bei gleichen Mittelwerten läge H99 dann etwa $3\sigma$ daneben.

**Erkundung: Varianten zu H99 nach drei Ideen** (13.11.2026, nicht
blind, kein Test). Gefragt war, warum H99 über dem Messwert liegt:
(1) andere Verschiebung als $\pi/12$, (2) andere Annahmen ($K_\nu$,
Auslesung), (3) Skala der Leptonmassen.

- 24 naheliegende Varianten (Spiegelung am Rand, Vorzeichenwechsel der
  Überlappungen, $\det S_\nu=-\det S_e$; Auslesung $m\propto|s|$ und
  Seesaw $m\propto s^4$; Pol und $M_Z$): nur die H99-Form passt, alle
  anderen liegen $49\sigma$ bis über $1000\sigma$ daneben.
- Die Skala allein ($\theta_e$ bei $M_Z$) schließt 29 % der Lücke
  ($+1{,}27\sigma$).
- Nachträglich, aus einem Fit gefunden: Nimmt man alle drei Bestandteile
  von H99 bei derselben Skala $M_Z$, also
  $\rho_\nu^2=\rho_e^2(M_Z)$ ($K=0{,}6678$) und als Verschiebung den Rand
  des eigenen Bogens $\theta_b=0{,}26006$, folgt ohne freie Zahl
  $R=0{,}030087$: $+0{,}16\sigma$ gegen NuFIT 6.1,
  $\Delta m^2_{21}=7{,}555\cdot10^{-5}$ eV² ($+0{,}46\sigma$ gegen JUNO
  allein). Erst die Kombination der drei Ideen schließt die Lücke.
- Vorbehalt: Bei rund 26 Varianten ist das kein Befund. Warum $M_Z$ die
  richtige Skala sein soll, ist nicht begründet. Künftige JUNO-Werte
  trennen beide Fassungen ($0{,}030840$ gegen $0{,}030087$) mit etwa
  $3\sigma$; eine blinde Prüfung braucht eine Vorab-Notiz.
- Nachtrag Skala: $M_Z$ ist nicht ausgezeichnet. Jede Skala zwischen
  5 GeV und $2\cdot10^{16}$ GeV gibt $R=0{,}03006$ bis $0{,}03012$. Der
  Unterschied zu den Polmassen ist die QED-Selbstenergie, im
  Massenverhältnis der Faktor $1+(3\alpha/2\pi)\ln(m_i/m_j)$ (für
  $\tau/e$ etwa 2,8 %). Die Wahl lautet also „Polmassen oder
  Kopplungen“. Für die Kopplungsseite spricht, dass die Brannen-Form in
  den Erkundungen in Kopplungen entsteht (Platzkopplung, W2-Yukawas) und
  Neutrinos keine Photonwolke haben; dagegen, dass Koide $2/3$ nur bei
  Polmassen exakt gilt.
- Nachtrag Koide-Spannung: Die Pol-Koide-Beziehung trifft $2/3$ auf
  0,2 % der QED-Verschiebung; als Zufall wäre das unwahrscheinlich. Ein
  Ausweg aus der Literatur (Sumino 2009, arXiv:0812.2103): Eine
  Familien-Eichkorrektur hebt die QED-Korrektur bei geladenen Leptonen
  auf, deshalb gilt Koide für Polmassen. Bei Neutrinos wirkt sie allein.
  Mit Koide exakt und dieser Korrektur folgt $R=0{,}0302$ bis $0{,}0305$
  (Exponent $c=1$ bzw. $1/2$; $+0{,}5\sigma$ bzw. $+1{,}2\sigma$), bei
  $c=2$ $0{,}0297$ ($-0{,}8\sigma$). Nicht nativ: Der Companion hat keine
  Familien-Eichsymmetrie (r14, r33).
- Nachtrag Exponent und Familiensymmetrie: Mit der Mittelung über die
  PMNS-Mischung (die Familienkorrektur ist in der Basis der geladenen
  Leptonen diagonal) gleicht $c\approx1{,}7$ bis $1{,}8$ exakt aus; das
  natürliche $c=1$ gibt $+0{,}7\sigma$ bis $+0{,}8\sigma$. Bei Sumino
  liegen $\ell_L$ in $\mathbf3$, $e_R$ in $\bar{\mathbf3}$, Aufhebung bei
  $\alpha_F=4\alpha$; der Neutrino-Term $\ell_L\ell_L$ erhält die
  Korrektur mit demselben Vorzeichen wie die geladenen Leptonen. Im
  Companion gibt es nur diskrete Dreiersymmetrien ($S_3$ aus Sedenionen
  und Trialität, $\Delta(96)$ in der Farbe) und keine
  Familien-Eichsymmetrie. Einziger stetiger Kandidat ist die global
  wirkende $U(3)$ auf dem Platzindex der Gram-Matrix; formal spielt die
  Gram-Matrix die Rolle von Suminos Feld $\Phi$. Eichung,
  Bosonenmassen und $\alpha_F=4\alpha$ fehlen.
- Nachtrag $c$ als Integral: $c=1{,}8\pm1{,}0$; $c-1$ ist nur
  $0{,}8\sigma$ von null entfernt, $c=0$ (H99) $1{,}8\sigma$. Gelesen als
  Verhältnis zweier Log-Integrale (Familienkorrektur, die der
  Neutrino-Term sieht, zur QED-Korrektur der geladenen Leptonen) ist bei
  Sumino $c=1$, weil $\alpha_F=4\alpha$ beide Integrale gleich macht.
  $c\neq1$ wäre ein Maß für ein abweichendes Integral auf der
  Neutrinoseite; heutige Daten verlangen das nicht.

**Erkundung: Eichung der U(3) auf dem Platzindex** (13.11.2026, nicht
blind, kein Test). Die drei Plätze bilden ein Feld $X$, die Gram-Matrix
ist $S=X^\dagger X$, die Familiensymmetrie wirkt als $X\to XU$ und wird
mit einem $u(3)$-Zusammenhang geeicht. Das ist ein neues Strukturelement.

- Die neun Familienbosonen erhalten aus dem kinetischen Term die Massen
  $M^2=s_i$ (diagonal) und $(s_i+s_j)/2$ (je zweimal); alle sind massiv.
  Das ist die Struktur, die Sumino braucht. Trüge $S$ selbst die Ladung,
  blieben drei Bosonen masselos.
- Die Auslesung legt die Kopplungsbedingung fest: Mit $\sqrt m\propto s$
  (Gram-Lesart, H99) ist $M_{ii}^2\propto\sqrt{m_i}$ und die Aufhebung
  verlangt $\alpha_F=8\alpha$; mit $m\propto s$ ist $X$ genau Suminos
  $\Phi$ und $\alpha_F=4\alpha$, aber die Überlappungs-Lesart von Koide
  geht verloren.
- Mit Suminos Ladungen ($\ell_L$ in $\mathbf3$, $e_R$ in $\bar{\mathbf3}$)
  ist die Massenmatrix die bilineare $X^TX$. Der Exponent $c$ für
  Neutrinos bleibt 1.
- Nicht hergeleitet: das Feld $X$, sein Potential, $\alpha_F$ und die
  Vereinigung mit $SU(2)_L$.
- Nachtrag Auslesung A oder B: Entschieden für A ($\sqrt m\propto s$).
  Nur A erlaubt negative Wurzeln (indefinite Form) und damit Koide für
  Neutrinos (H2); B schließt sie aus ($K_\nu\le0{,}585$). Der Bogen
  $|\theta|\le\pi/12$ gilt in beiden. Die Sumino-Bedingung
  $\alpha_F=4\alpha$ hängt am Feld: In A gilt sie, wenn die
  Überlappungsmatrix selbst das Feld ist (Singulärwerte $s$, etwa als
  $M\to UMU^T$ mit Suminos Ladungen); mit $X$ als Feld wäre
  $\alpha_F=8\alpha$. Dafür braucht es Überlappungen zwischen zwei
  verschieden geladenen Tripeln (links und rechts); das ist nicht nativ.
- Nachtrag zwei Tripel und Sonden: Die beiden Tripel liefert das
  Zwei-Sonden-System (prop:triadic-two-probe). $\Psi_1$ und $\Psi_2$ sind
  L- und R-Tripel, $g_Y\mathcal T_{12}$ ist ihre Überlappung als
  Massenblock, $\Psi_\perp$ der dritte Platz. Der Block
  $`\begin{pmatrix}0&C\\C^\dagger&0\end{pmatrix}`$ hat die Eigenwerte
  $\pm s_k$ der Gram-Matrix (Auslesung A als Dirac-Paar). Transformiert
  $\mathcal T_{12}$ als Feld wie bei Sumino ($C\to U^\dagger CU^*$), sind
  alle Familienbosonen massiv und $\alpha_F=4\alpha$. Offen: $\mathcal T_{12}$
  ist im Text ein fester Operator, die Eichung ist nicht angelegt, der
  Neutrino-Block (L mit L) fehlt.
- Nachtrag Neutrino-Block: Der Majorana-Block L mit L ist $\Omega_1$ im
  Zwei-Sonden-System (neutraler Sektor; $\Omega_2$ für $\nu^c$ ist nativ,
  r44.1(d)). Mit $\Omega_1\propto X^T\eta X$ sind alle Familienbosonen
  massiv ($c=1$), und bei Signatur (2,1) ist genau ein Eigenwert negativ
  (716 von 716 Ziehungen), also die negative Wurzel von H2. Ein Seesaw mit
  der geladenen Struktur ($R=0{,}0035$, $-58\sigma$) und ein Tensorprodukt
  ($K_\nu=1/2$) scheiden aus. Weil $\nu_L$ und $e_L$ dasselbe Tripel
  teilen, muss der ganze Unterschied in der Form $\eta$ liegen: H99
  verlangt, dass $\eta$ die Überlappung erhält und die Phase um den
  Bogenrand verschiebt. Eine solche native Form ist nicht gefunden.

**Vorab H100 und Suche nach der Form $\eta$** (13.11.2026). H100
(Vorab 9c77ddd) legt drei Werte für $R$ im nächsten NuFIT-Fit fest:
H99 $0{,}030839$, eine Skala $0{,}030087$, Sumino-Korrektur $0{,}030375$.

Erkundung $\eta$, ohne Datenvergleich:
- Die Brannen-Phase ist ein Drittel der Bargmann-Phase der drei Plätze:
  $\cos3\theta=\mathrm{Re}(c_{12}c_{23}c_{31})/\rho^3$; bei gleichen
  Beträgen ist $3\theta=\arg(c_{12}c_{23}c_{31})$, die geometrische
  Phase des Tripels.
- H99 heißt dann: Die geometrische Phase der Neutrinos ist um
  $3\theta_b=\pi/4$ gedreht, bei gleichen Beträgen (Daten: $0{,}774$).
- Ausgeschlossen: Umphasen der Plätze (Phase invariant),
  Vorzeichenwechsel in der Eigenbasis (gleiche Massenverhältnisse), der
  bloße Wechsel hermitesch → bilinear (keine feste Verschiebung, 0 von
  4000 Tripeln).
- Verlangt ist ein Fluss $\pi/4$ durch das Dreieck der drei Plätze:
  gerichtete Kantenphasen $\pi/12$, in Gegenrichtung konjugiert. Das
  ist hermitesch möglich und eichinvariant.
- Die nativen Phasen ($\omega$ aus Triole und $\tau$, $i$ aus $L_{e_7}$,
  $-1$ aus Spiegelungen) erzeugen nur Vielfache von $\pi/6$; $\pi/4$ ist
  nicht darunter (Paritätsargument). Gebraucht würde eine achte
  Einheitswurzel.
- $\pi/4$ ist die Bargmann-Phase eines koplanaren Koide-Tripels
  ($\cos\pi/4=1/\sqrt2=\rho$). H99 heißt: Neutrino-Phase = geladene
  Phase plus die eines koplanaren Koide-Tripels. Eine native Quelle ist
  nicht gefunden; der Majorana-Verbinder für $\nu^c$ ist ein möglicher,
  ungeprüfter Ort.
- Nachtrag $\pi/4=\tfrac32\cdot\pi/6$: $\pi/6$ ist nativ
  ($\omega\,i^{-1}$). Die Faktoren $3\rho^2$ und $1/K$ treffen $3/2$ nur
  bei $\rho^2=1/2$ (Numerologie). Strukturell trägt die Lesart
  $3/2=3\cdot\tfrac12$: drei Kanten des Platzdreiecks, je eine Drehung um
  $\pi/6$, die auf Spinoren mit $\pi/12$ wirkt. Offen: warum $\pi/6$ je
  Kante und warum nur im Majorana-Block.
- Nachtrag Spinor-Transport: Ein raumzeitlicher Spinor-Transport
  scheidet aus, weil jeder Lorentz-invariante Massenterm ihn nicht sieht
  ($U^T\varepsilon U=\varepsilon$). Ein innerer Transport mit Winkel
  $\pi/6$ je Kante gibt den Sektorunterschied $(q_L-q_R)\cdot3\cdot\pi/6$;
  H99 verlangt $q_L-q_R=1/2$. Nachträglich: Das ist die
  Hyperladungsdifferenz von $\ell_L$ und $e_R$ (die Hyperladung des
  Higgs). Schwacher Treffer, weil mehrere Größen den Wert $1/2$ haben;
  ein Hyperladungsfluss durch den Familienraum ist nicht angelegt.
- Nachtrag Dixon-Sektorphase: In $\theta_s=\sigma_s\phi_H+\lambda_s\phi_O$
  unterscheiden sich $\nu$ und $e$ nur im Vorzeichen von $\phi_H$
  (Higgs gegen konjugiertes Higgs), also hyperladungsgebunden. H99
  verlangt aber in allen Zweigen ein ungerades Vielfaches von $\pi/24$
  für $\phi_H$ oder $\phi_O$; native Phasen sind Vielfache von $\pi/6$.
  Die Verbinder tragen die Differenz 1, nicht $1/2$, und ergeben mit
  $\pi/6$ je Einheit $\pi/6$ statt $\pi/12$. Die Spiegelung auf die
  Quarks ($|\theta_u|=|\theta_e|$, $|\theta_d|=|\theta_\nu|=0{,}48$ gegen
  $0{,}10$) widerspricht den Daten. In der einfachsten Form ist die
  Sektorphase keine Quelle des Flusses.
- Nachtrag halbe Ladungsdifferenz: Zählt man die Hyperladung des
  Verbinders, der die Plätze koppelt, mit $\pi/6$ je Einheit $Y/2$, dann
  verschiebt sich die Phase der Majorana-Neutrinos (Weinberg $\ell\ell HH$,
  $Y/2=1$) gegen die der geladenen Leptonen ($H$, $Y/2=1/2$) um genau
  $\pi/12$, wie H99 verlangt. Für Dirac-Neutrinos ($\tilde H$) folgt
  $\pi/6$, derselbe Wert wie aus der Dixon-Sektorphase. Die halbe
  Differenz ist also die zweite Higgs-Einsetzung des Majorana-Terms.
  Nachträglich gefunden; die Annahme „Verbinder-Hyperladung erzeugt eine
  Kantenphase im Familienraum“ ist nicht hergeleitet. Die Lesart setzt
  Majorana-Neutrinos voraus.
- Nachtrag Mechanismus: Die Regel ist eine Holonomie $J^{y}$ je Umlauf
  ($J$ die Komplexstruktur, $y$ die Verbinder-Hyperladung); H99 ist
  $J^{1/2}=e^{i\pi/4}$. Exakt gilt: Drei Spin-1/2-Zustände entlang dreier
  orthogonaler Achsen haben $\rho^2=1/2$, Rang 2 und Bargmann-Phase
  $\pi/4$ (halber Raumwinkel des Oktanten). Das Rand-Tripel des
  Koide-Bogens ist also genau dieses Oktanten-Tripel. Kandidat: Das
  zusätzliche Higgs-Dublett des Majorana-Terms trägt diese Phase, wenn es
  an den drei Plätzen entlang orthogonaler Achsen zeigt. Hindernis: Solche
  Isospin-Richtungen sind nicht $Q_{\mathrm{em}}$-invariant (r33).
- Nachtrag Hopf-Träger (r15): Die Bedingung $(ab)c=1$ ist das Schließen
  einer Transportschleife über die drei Plätze. Am symmetrischen
  Generationspunkt $a=\exp(2\pi e_7/3)$ ist jeder Schritt ein
  Automorphismus, der $e_7$ festhält und mit $L_{e_7}$ vertauscht (das
  Zentrum der Farb-$SU(3)$), also $Q_{\mathrm{em}}$-verträglich. Eine Richtung
  unter dem Winkel $\arccos(1/\sqrt3)$ zur Ladungsachse läuft dabei genau
  um ein Oktanten-Tripel: Überlappung $1/2$, Rang 2, Phase $\pi/4$. Das
  Hindernis aus r33 entfällt für diesen Träger. Offen: warum dieser
  Winkel, warum nur der Majorana-Block, Verträglichkeit mit r14.
- Nachtrag magischer Winkel: Er ist gleichwertig mit „die drei
  Platzrichtungen sind orthonormal“ (Achse einer zyklischen Drehung eines
  Dreibeins ist dessen Diagonale). Im Oktonionenfaktor hat jede solche
  Richtung Farbanteile (Stabilisator 8 → 3), im Isospinfaktor
  Ladungsanteile (r33). Der farb- und ladungsneutrale Teil
  ($e_3\otimes1$, $1\otimes e_7$, $e_3\otimes e_7$) hat Signatur (2,1),
  passend zur negativen Wurzel, erlaubt aber keinen exakten Oktanten.
  Ein neutraler Ort für das Oktanten-Tripel ist nicht gefunden.
- Nachtrag Lorentz-Fassung: Im Lorentz-Qubit ($SU(1,1)$) ist
  $|\langle a|b\rangle|^2\ge1$, also kein Koide-Tripel. In Signatur (2,1)
  auf drei Dimensionen trifft keine native Zeitachse (Zyklusachse,
  Koordinatenachsen, Eigenvektoren, Platzrichtung) die H99-Forderung;
  Lösungen gibt es nur als nicht ausgezeichnete Familie. Die Suche nach
  einem nativen Mechanismus für $\pi/4$ endet vorerst hier; H100 bleibt
  der nächste belastbare Schritt.
- Nachtrag neutrale $SU(2)$: In Suminos Modell transformiert $\Phi$ als
  $U\Phi O^T$ mit $O\in SO(3)$; im Vakuum sitzen die drei Generationen auf
  drei orthogonalen Achsen dieser farb- und ladungsneutralen Gruppe. Für
  Spin $j$ entlang dreier orthogonaler Achsen ist $\rho^2=(1/2)^{2j}$ und
  die Bargmann-Phase $j\pi/2$: Nur Spin 1/2 gibt zugleich Koide
  ($\rho^2=1/2$) und $\pi/4$. Lesart: Die Neutrinos tragen die Phase eines
  Spinors dieser Gruppe, die geladenen Leptonen koppeln über den
  Vektorindex. Eine solche neutrale $SU(2)$ ist im Companion nicht
  gefunden; der Ort liegt bisher in Suminos Modell.
- Nachtrag Suche: Eine $SU(2)$, die mit Farbe, Isospin, Hyperladung und
  Lorentz-Gruppe vertauscht, wirkt nach Schur nur auf den
  Generationsindex (in $g_2$ ist der Zentralisator der Farbe null). In
  der Familien-$U(3)$ gibt es nur zwei Einbettungen: $SO(3)$
  (Generationen als Vektor, nur ganzzahlige Spins) oder $2+1$ (Spinor,
  aber keine drei gleichberechtigten Achsen). Die Oktanten-Lesart braucht
  daher eine zweite Familien-$SU(2)$ mit einem Spinor-Feld im neutralen
  Sektor, etwa $\nu^c$. Im Companion ist sie nicht angelegt.
- Nachtrag Feldsuche: Im Dixon-Raum sind die beiden $SU(2)$ des
  H-Faktors vergeben (links Lorentz, rechts Isospin); in $so(8)$ ist der
  Zentralisator der Farbe nur abelsch. Der einzige native
  Neutrino-Kandidat, ein $\nu^c\nu^c$-Kondensat (r82.4), gibt mit
  Oktanten-Spins ein entartetes Spektrum und kein Koide. Ein passendes
  Feld verlangt eine Erweiterung außerhalb von $\mathbb C\otimes\mathbb
  H\otimes\mathbb O$ (eigener Familienfaktor mit $SU(2)$).
- Prüfung dieses Punktes: Eine stetige $SU(2)$ ist nicht nötig. Das
  Oktanten-Tripel ist die Bahn eines Qubits unter einem Element der
  Ordnung 3 (Hurwitz-Einheit $-(1+i+j+k)/2$); zusammen mit $i,j,k$ erzeugt
  es die binäre Tetraedergruppe, deren $SO(3)$-Bild die native
  Platzsymmetrie $A_4$ (r55) ist. In den Sedenionen ist die Ebene
  $(e_7,e_{15})$ ein farbneutrales Dublett, auf dem der Zyklus als
  $\mathrm{diag}(\omega,\omega^2)$ wirkt. Reelle Zustände dort geben
  $K=1/2$; erst ein komplexer Bezug unter dem magischen Winkel gibt
  $K=2/3$ und $\pi/4$. Es fehlt nur noch dieser Bezugszustand.
- Nachtrag Bezugszustand: In den Sedenionen ist
  $\mathbb H_n=\mathrm{span}(1,e_7,e_8,e_{15})$ eine farbneutrale
  Quaternionenalgebra; der Zyklus $\psi$ ist dort eine Drehung um $120^\circ$
  um $e_8$. Die Raumdiagonale $(e_7+e_8+e_{15})/\sqrt3$ steht unter dem
  magischen Winkel und liefert als Bahn das Oktanten-Tripel ($K=2/3$,
  $\pi/4$) aus nativen Bausteinen. Hindernis ist nun die Ladung: $\psi$
  dreht $e_7$ nach $e_{15}$, und $L_{e_7}$ dreht $(e_8,e_{15})$; mit
  $J=L_{e_7}$ als Ladungsstruktur ist der Träger nicht
  $Q_{\mathrm{em}}$-verträglich (Ladung auf den Sedenionen im Companion nicht
  definiert).
- Nachtrag Ladung fortgesetzt: Keine Fortsetzung der Ladung auf die
  Sedenionen, die auf $\mathbb O$ die bekannte Ladung behält, vertauscht
  mit $\psi$ (lineares System nicht lösbar), weil $\psi$ die Ladungsachse
  $e_7$ dreht. Die ladungsverträgliche Drehung um $e_7$ gibt zwar wieder
  den Oktanten, ist aber kein Automorphismus der Sedenionen, und $e_8$,
  $e_{15}$ tragen dann die Ladungen $1/3$, $2/3$. Ein farb- und
  ladungsneutraler Träger ist auch in den Sedenionen nicht gefunden.
- Nachtrag Ladung über $e_8$ (Erkundung, nicht blind): Rückwärts gesucht
  wurde jede Ladung $Q$ auf $\mathbb C\otimes\mathbb S$ mit $[Q,\psi]=0$,
  $[Q,su(3)_c]=0$, $\bar Q=1-Q$ und Spektrum $`\{0,\tfrac13,\tfrac23,1\}`$
  ($3\mapsto\tfrac23$), ohne $Q|_{\mathbb O}=Q_8$ zu verlangen. Auf dem
  farbigen Teil ist sie eindeutig. Auf dem farbneutralen Block
  $\mathrm{span}(1,e_7,e_8,e_{15})$ ist sie bis auf zwei Vorzeichen
  eindeutig: $Q_*=\tfrac12-\tfrac i2 L_{e_8}$ (oder $R_{e_8}$). Die
  Ladungsachse der Leptonen ist also $e_8$, die einzige $\psi$-feste
  imaginäre Richtung. Der Kern $N=\mathrm{span}(1+ie_8,\;e_7-ie_{15})$ ist
  ein **farb- und ladungsneutrales Qubit**, auf dem $\psi$ als
  $\mathrm{diag}(1,\omega)$ wirkt (Ordnung 3). Der Bezug unter dem
  magischen Winkel ist dort aber nicht nativ: Für reelle Elemente mit
  rationalen Koeffizienten ist $\cos\theta$ rational. Die frühere Diagonale
  gibt $K=5/9$, die Hurwitz-Einheiten geben $K=1/2$. Nötig wäre das
  Amplitudenverhältnis $\tan(\theta/2)=2\sin(\pi/12)$. Preis:
  $Q_*$ lässt $\mathbb O$ nicht invariant, und $\varepsilon$ wirkt auf den
  Leptonen als Ladungskonjugation ($S_3\to\mathbb Z_3$). Die Lücke
  verschiebt sich vom neutralen Träger zum Bezugszustand. OP3/OP4 bleiben offen.
- H103 (vorab 45314b2): Die Companion-Ladung $Q_S$ (über $e_7$) wirkt auf $N$
  als $\tfrac12+\tfrac13\sigma_y$. Ihr Bezug steht senkrecht zur $\psi$-Achse und gibt
  $K=1/2$. **H103a ist widerlegt.** In der festen Nebenliste mit 96 Einträgen trifft
  nachträglich nur $iR_f$ mit $f=(e_7+e_8+e_{15})/\sqrt3$ den magischen Winkel. Das ist ein
  Suchtreffer und bräuchte eine eigene Vorab-Notiz.
- Nachtrag (14.11., Erkundung, nicht blind): Der Treffer $iR_f$ ist analytisch
  erzwungen. Weil $\mathbb H_n$ assoziativ ist, ist $N$ ein Rechtsmodul über $\mathbb H_n$.
  $iR_{e_7}$, $iR_{e_{15}}$ und $iR_{e_8}$ wirken auf $N$ als Pauli-Tripel mit $e_8$ als
  $\psi$-Achse, also gilt $c(iR_u)=|\langle u,e_8\rangle|$. Jede Raumdiagonale liefert damit
  den magischen Winkel. $L_f$ ist auf $N$ skalar. Offen bleiben, warum die Rechtswirkung
  maßgeblich ist und was die Diagonale auszeichnet. Der Bezug ist nicht hergeleitet.
- Generationen unter $Q_*$ (14.11., Erkundung, nicht blind): $\mathbb C\otimes\mathbb S$
  enthält unter $Q_*$ genau zwei vollständige Generationen ($\nu$, $e^+$, $3\,u$,
  $3\,\bar d$). Die $\psi$-Sektoren sind aber keine Generationen: Der Sektor $\psi=1$
  enthält nur $\nu,e^+$, der Sektor $\omega$ enthält $\nu,u,\bar d$, der Sektor
  $\bar\omega$ enthält $e^+,u,\bar d$. Jede Zerlegung in zwei Generationen ist
  $\psi$-invariant, $\psi$ wirkt also **innerhalb** der Generationen als Phase und
  ist kein Generationsschritt. Das neutrale Qubit $N$ ist der Raum der zwei
  Neutrino-Flavours, $\psi$ eine relative Phase zwischen ihnen. Der dritte Flavour
  fehlt (K28, Weg A).
- Hurwitz-Einheiten auf $N$ (14.11., Erkundung, nicht blind): Die 24 Hurwitz-Einheiten
  von $\mathbb H_n$ wirken von rechts treu auf $N$ als binäre Tetraedergruppe $2T$
  (projektiv $A_4$). Damit ist $N$ ein natives $2T$-Dublett, also das Spinor-Feld, das in
  der Feldsuche fehlte. Die $\psi$-Achse $e_8$ ist eine zweizählige Achse; alle vier
  dreizähligen Achsen liegen unter $|\cos|=1/\sqrt3$ dazu. Der Bezug ist ein Eigenzustand
  einer Hurwitz-Einheit der Ordnung 3, etwa $(1+e_7+e_8+e_{15})/2$, und gibt unter $\psi$
  $\rho^2=1/2$, $K=2/3$ und $\pi/4$. Die Raumdiagonale ist damit durch die ganzzahlige
  Struktur von $\mathbb H_n$ ausgezeichnet. $\psi$ normalisiert $2T$ nicht. Einschränkungen:
  nur zwei Flavours, $\psi$ ist kein Generationsschritt, $e_8$ als Ladungsachse ist eine
  Annahme. Koide ist nicht hergeleitet.
- Rechtswirkung von $\mathbb H_n$ auf ganz $\mathbb C\otimes\mathbb S$ (14.11., Erkundung; Punkt (c) „zweite
  Familienstruktur“): Die Rechtsmultiplikationen $R_{e_7},R_{e_8},R_{e_{15}}$ vertauschen auf dem ganzen Raum mit
  $\mathfrak{su}(3)_c$ und mit $Q_*$; die Linksmultiplikationen $L_{e_7},L_{e_{15}}$ tun das nicht. Auf dem neutralen
  und auf dem farbigen Teil gelten die Quaternionen-Relationen, aber mit entgegengesetzter Orientierung
  ($R_xR_y=R_{yx}$ neutral, $R_xR_y=R_{xy}$ farbig). Die erzeugte Lie-Algebra ist deshalb
  $\mathfrak{su}(2)_{\text{Leptonen}}\oplus\mathfrak{su}(2)_{\text{Quarks}}$, und die $R_g$ der Hurwitz-Einheiten sind
  erst mit $\bar g$ auf dem farbigen Teil eine Darstellung von $2T$. Jede Teilchenart ($\nu$, $e^+$, $u$, $\bar d$) ist
  ein Dublett (Casimir $3/4$): Die zwei Generationen sind ein Dublett einer nativen, farb- und ladungsneutralen
  Familien-$\mathfrak{su}(2)$. $\psi$ wirkt darauf als Drehung von $\mathrm{Im}\,\mathbb H_n$ um $e_8$ um $120^\circ$.
  Mit einer Hurwitz-Einheit als Zyklus und einem $\psi$-Eigenzustand als Bezug entsteht der Oktant in seiner ersten
  Form ($\rho^2=1/2$, $K=2/3$, $\pi/4$). Ein Majorana-Bilinear des Dubletts ist symmetrisch und damit ein Vektor in
  $\mathrm{Im}\,\mathbb H_n$ ohne Singulett; ein Dirac-Term darf familienblind sein. Einschränkungen: Eine
  $U(2)$ je Teilchenart folgt für zwei Generationen schon aus dem Schur-Lemma, neu ist nur die Realisierung durch eine
  native Operation. Die Generationen sind ein Dublett und keine drei Achsen; es bleiben zwei Generationen (K28), und
  das Dublett tragen alle Teilchenarten, nicht nur der Majorana-Block. Alles erbt die Guards von CT-003. Koide ist
  nicht hergeleitet.
- Majorana-Vektor auf $N$ (14.11., Erkundung, nicht blind): Eine symmetrische Form auf $N$ ist $M=(m\cdot\sigma)\varepsilon$
  mit $m\in\mathbb C^3$ in $\mathrm{Im}\,\mathbb H_n$. Die native Bilinearform von $\mathbb S$ verschwindet auf $N$.
  Kurze native Wörter aus $L_a,R_a$ geben nur reelle Richtungen entlang $e_8$ oder senkrecht dazu, also zwei gleiche
  Massen. Allgemein: reelle Richtung heißt zwei gleiche Massen, Nullvektor heißt eine Masse. $\psi$-Invarianz lässt
  nur $M_{11}$ zu (ein massives, ein masseloses Neutrino); Invarianz unter einer Hurwitz-Einheit gibt die
  Raumdiagonale mit zwei gleichen Massen. $K$ läuft zwischen $1$ und $1/2$ und erreicht $2/3$ nur bei einem freien
  Mischwinkel. Der Majorana-Vektor ist durch die Symmetrien nicht festgelegt, drei Massen aus zwei Flavours gibt es
  nicht. Der Paarkanal $\nu^c\nu^c$ aus r82.4 ist hier nicht gerechnet. Koide ist nicht hergeleitet.
- Dritte Generation als Singulett (14.11., Erkundung, Rückwärtssuche): Verglichen wurden $\mathbb S\oplus\mathbb O$
  mit $\psi\oplus1$ und Weg B, $\mathbb O^3$ mit dem Slotzyklus $\tau$. Im farbigen Teil sind beide dieselbe
  $\mathbb Z_3$-Darstellung (Vielfachheiten $(6,6,6)$ für $1,\omega,\bar\omega$); für $u$ und $\bar d$ stimmt
  „Dublett plus Singulett“ also mit Weg B überein. Im neutralen Teil steht $(4,1,1)$ gegen $(2,2,2)$: Die Ebene
  $\mathrm{span}(1,e_8)$, an der $Q_*$ und der $\psi$-feste Neutrinozustand hängen, ist unter $\psi$ fest und hat
  in $\mathbb O^3$ kein Gegenstück. Die $e_8$-Ladung lässt sich nicht $\tau$-symmetrisch auf drei Plätze setzen (die
  Paarkopplung ist eine Spiegelung, $A^2=-1$ ist dann unlösbar); $Q_*$ ist eine Paarstruktur. Weg B hat dagegen ein
  $\tau$-symmetrisches $2+1$ für alle Teilchenarten: symmetrische Slot-Mode als Singulett, Dublett $(\omega,\bar\omega)$
  mit $\tau=\mathrm{diag}(\omega,\bar\omega)\in SU(2)$. Dort fehlt der magische Winkel: Die native Slotgruppe
  $S_3$ ist auf der Bloch-Kugel eine Diedergruppe mit zweizähligen Achsen senkrecht zur dreizähligen, ein reeller
  Slot-Vektor gibt $K=1/2$. Die Wege sind komplementär: Weg A hat $2T$ und den Bezug, aber zwei Generationen; Weg B
  hat drei Generationen und den Zyklus, aber nur $S_3$. Es fehlt eine zweizählige Achse unter dem magischen Winkel auf
  dem $\tau$-Dublett. Koide ist nicht hergeleitet.
- Achse auf dem $\tau$-Dublett (14.11., Erkundung, nicht blind): Die Lücke wird von den vorhandenen Operationen nicht
  geschlossen. Monomiale Slotoperationen (Permutation mal Phasen je Slot; dazu gehören $\tau$, $\rho$, die
  Vorzeichenwechsel von $A_4$ und die slotweise Trialität) erhalten die Zerlegung $2+1$ nur als Zahl mal Permutation
  und geben auf dem Dublett nur Drehungen um die $\tau$-Achse oder um Achsen senkrecht dazu (10 368 Elemente
  durchgezählt, 72 erhalten $2+1$, der magische Winkel kommt nicht vor). $A_4$ aus r55 erhält $2+1$ gar nicht; die drei
  Slots sind dort der irreduzible Vektor. Das gesuchte Element überlagert alle drei Slots und ist nicht monomial.
  Grund: Die Quaternionengruppe braucht ein Dublett aus zwei Slots (Weg A, dort sind $R_{e_7},R_{e_8},R_{e_{15}}$
  monomial und die Hurwitz-Einheit ihre halbzahlige Summe); der Slotzyklus macht das Dublett zum Fourier-Paar (Weg B).
  Mit dem jetzigen Bestand ist das Profil nicht erfüllbar. Nicht geprüft ist eine neue Struktur auf $\mathbb O^3$,
  etwa die Jordan-Algebra mit $F_4$. Koide ist nicht hergeleitet; OP3/OP4 bleiben offen.
- Fourier-Transformation der Slots (14.11., Erkundung, **nicht blind**, Ziel bekannt): Die Lücke aus r13.6 ist auf eine
  benennbare Operation zurückgeführt. Die diskrete Fourier-Transformation $F$ der drei Slots ist die gleichgewichtete
  Summe der neun monomialen Operationen $\tau^aD^b$ (Zyklus $\tau$, Uhr $D=\mathrm{diag}(1,\omega,\omega^2)$), alle
  Koeffizienten vom Betrag $1/3$. $F^2$ ist die Vertauschung zweier Slots, also der Slotteil der nativen Operation
  $\rho$, und zerlegt den Slotraum in ein gerades Dublett und ein ungerades Singulett. Auf dem Dublett erzeugen $F$
  und die Phase $S=\mathrm{diag}(1,\omega,\omega)$ die Gruppe $2T$; zwischen ihren Achsen ist
  $|\cos|=1/\sqrt3$, weil $\langle e_0|F|e_0\rangle=1/\sqrt n$ mit $n=3$ Slots. Die Bahn eines $F$-Eigenzustands,
  etwa des Fourier-festen Slot-Vektors $(1+\sqrt3,1,1)$, unter $S$ gibt $\rho^2=1/2$, $K=2/3$, $\pi/4$ und
  $\tan(\theta/2)=2\sin(\pi/12)$. Nur für $n=3$ ist der gerade Teil ein Qubit mit einem Singulett daneben. Angenommen
  und nicht hergeleitet sind $F$ und $S$ als Operationen. Nicht erfüllt: Das Element der Ordnung 3 ist die Phase $S$,
  nicht der Slotzyklus (der die Gruppe nur über die Heisenberg-Gruppe normalisiert); das Dublett tragen alle
  Teilchenarten. $F_4$ und die Jordan-Algebra wurden nicht gerechnet. Koide ist nicht hergeleitet.
- H104 (14.11., vorab c58f449, nicht blind gegenüber den Daten): Robustheit von H98 bei freiem Flächenspektrum.
  **Widerlegt.** Mit den Spektren $\sqrt{j(j+1)}$, $j+\tfrac12$ und $j$ gibt es 23 Regeln und 253 Paare; im
  $m_W$-Fenster liegen zwei, und beide treffen auch die anderen Fenster: das bekannte Paar ($\gamma_L=1{,}864700$)
  und ein zweites mit $\gamma_L=2\ln(1-1/\sqrt2)/\ln(2-\sqrt3)=1{,}864824$. Die Sonderstellung aus H98 hängt also am
  festgehaltenen Spektrum. H98 bleibt in seinem Regelraum bestätigt; H15, H46 und H96 sind nicht berührt. OP1 offen.
- Platzhalter-Methode an der Einheit bei $\gamma/2$ (14.11., Erkundung, nicht blind):
  Rückwärts verlangen die Massen $\kappa s=\Delta\Phi/\gamma_M=0{,}49982$ (1σ-Band
  $[0{,}49974;\,0{,}49990]$). Die Bargmann-Phase des Qubit-Tripels selbst ist $\Omega/2\approx\pi/4$
  (Abweichung $10^{-5}$), also ist $\Delta\Phi$ ein äußerer Fluss. Als Dirac-Phase eines
  Monopolfelds mit minimalem $qg=1/2$ folgt $\kappa s=1/2$ pro Steradiant, ohne
  Flächeneinheit. Der Platzhalter ist damit verkleinert, nicht beseitigt: Es bleiben die
  Monopol-Annahme und der Raumwinkel $\Omega_{\mathrm{ext}}=\gamma_M$ (neuer Restplatzhalter). Die
  2,3σ-Spannung von H102 bleibt bestehen. Die Spannung zu r10 lautet jetzt: Ist $\gamma_M$ auch
  als Winkel lesbar?
- Schritt 2 (14.11., Hinweis des Autors „Kreisfläche zur Bogenlänge gegen eingeschlossenen
  Winkel“): Ein Sektor mit Öffnungswinkel $\theta$ hat $A=r^2\theta/2$, also $A/r^2=\theta/2$. Liest
  man den Flächenbeitrag $A_j=8\pi\gamma a(j)\ell_P^2$ als Sektor mit Öffnungswinkel $\gamma$
  (Radius $r_j^2=16\pi a(j)\ell_P^2$, unabhängig von $\gamma$), sind die drei Konventionen von
  CT-001 ein Sektor, dreimal gemessen: relativ zum eigenen Kreis $\gamma/2$ (für alle $j$), in
  $8\pi G\hbar$ das $\sqrt3$-fache, in $G\hbar$ (r10) das $8\pi\sqrt3=43{,}5$-fache. Die
  einheitenfreie Messweise ist die für Phasen übliche ($\Omega=A/R^2$) und gibt $\gamma/2$. Die ½ ist
  damit Sektorgeometrie. Offen bleibt, warum der Öffnungswinkel $\gamma_M$ ist (CT-002). Die
  Zählregel r10.1 misst in $8\pi G\hbar$; welche Messweise wofür gilt, ist die nächste Frage.
- Schritt 3 (14.11., Herleitung von $\gamma_M$ als Winkel gesucht): Der Wert ist nativ. Die
  Zählregel $\sum_j 2e^{-2\pi\gamma a(j)}=1$ ist in der Sektorlesart eine Gleichung für den
  Öffnungswinkel, mit Wurzel $\gamma_M$. Im Unruh-Bild von r10.1 ist $\oint K\,ds$ der euklidische
  Drehwinkel; der Boltzmann-Exponent $2\pi\gamma a(j)$ ist die $\gamma K$-Phase eines vollen Umlaufs.
  $\gamma$ ist also die $\gamma K$-Phase pro Radiant und Spingewicht. Der Lepton-Fluss $\gamma/2$
  verlangt Spingewicht ½ über genau einen Radianten (Daten: $\kappa=0{,}99964\pm0{,}00016$, also
  2,3σ). Sektorlesart und $\gamma K$-Holonomie sind dieselbe Aussage. Offen ist nur die Kopplung:
  Warum durchläuft der Lepton-Fluss einen Radianten? Eingeordnet, nicht hergeleitet.
- Schritt 4, I1 verfolgt (14.11., Zurückgestellte Idee I1, Auslöser 4): Ein String vom
  Lepton-Sektor zu einer Horizont-Punktierung überstreicht im euklidischen Unruh-Bild einen
  Kreissektor, $A_{\mathrm{ws}}=\ell^2\varphi/2$. Von vier vorab gelisteten Dauern (halbe Querung, eine
  Lichtquerung, hin und zurück, thermischer Umlauf) passt nur **eine Lichtquerung**: Bogen = Länge,
  also $\varphi=1$ (lorentzsch Rapidität 1). Dann ist $A_{\mathrm{ws}}/\ell^2=\tfrac12$ und
  $\Delta\Phi=\gamma_M/2$. Damit hat jeder Faktor eine Herkunft: Zählregel, Unruh-Bild und Sektor.
  Die Lesart lautet „die Information quert die Brücke einmal“. Hergeleitet ist sie nicht: Offen sind
  der Grund für genau eine Querung, das Ende im Frame M und die Stringdynamik. Die Daten liegen
  2,3σ neben einer Querung (H102).
- Eingetragen (14.11.): CT-001 (Status partially_constrained) und CT-002 (placeholder) stehen im
  Gegenterm-Register (Schema v7, PR #114). H102 hängt an beiden und erbt sieben offene Guards.
  Die Blindheitsprüfung meldet für jeden Vergleich mit $m_\tau$ der PDG `not_blind`, weil $m_\tau$ in
  den Fit einging; eine neue Datenversion wird gesondert ausgewiesen.
- T11 und QAM-Shift (14.11., Erkundung): Die Wick-Rotation von T11 (`thm:wick`) trägt die euklidische
  Lesart von CT-002, die damit den Status von T11 erbt (Lesart). Einen Grund für **eine** Querung gibt
  weder T11 noch der QAM-Shift, der nur Marken umbenennt. Die Planck-Untergrenze gibt 0,152 rad, nicht 1.
  Das ist der vierte Ansatz an derselben Stelle. Die Suche ruht, bis die nächste PDG-Ausgabe H102 prüft.
- Platzhalter-Bilanz (14.11.): Neu eingetragen ist CT-003, die Ladungsachse $e_8$ der Sedenionen-Route
  (placeholder, drei Guards). Daran hängen das neutrale Qubit, das 2T-Ergebnis und die Generationszählung.
  Der Elektron-Abstand $\pi/12-\theta_e$ ist genau $\Delta\Phi/3$, hängt also an CT-001/CT-002 und ist kein
  eigener Eintrag. Stand: drei Einträge, keiner strukturell abgeglichen.

**Runde v4.10.0-r12 und offene Fäden** (13.11.2026). Die Runde r12
(Statusvermerke) hält fest: Das historische Koide-OP3 ist nicht
„strukturell geschlossen“, die Bemerkung zum Faktor $2/3$ ist kein
Ergebnis, die Zuschreibung der Massenabweichung an $\beta_{\mathrm{sym}}$ ist
hinfällig, die r33-Labels sind nicht ladungsinvariant, und der Rand des
Koide-Bogens ist exakt das Oktanten-Tripel. Zu den Fäden:
- Potential: $\mathrm{tr}\,S^2=3+6\rho^2$, $\mathrm{tr}\,S^3=3+18\rho^2+6\rho^3\cos3\theta$.
  Grad 4 in $X$ ist linear in $\rho^2$ (kein inneres Extremum); Grad 6
  gibt $\rho^2=1/2$ nur mit abgestimmtem Koeffizientenverhältnis. Koide
  verlangt ein Auswahlprinzip; gleichwertige Lesarten sind die Mitte des
  Bereichs $[1/3,1]$, die Gleichverteilung $\|S-1\|=\|1\|$ und die
  paarweise Treue $1/2$. Der Kandidat $\mathrm{tr}(S^2-2S)^2$ gibt
  $K=0{,}556$.
- $\mathcal T_{12}$ dynamisch: Als Feld hat es nur die Singulärwerte als
  Invarianten; $\rho$ und $\theta$ werden zu zwei abgestimmten
  Kopplungen, eine Vorhersage entsteht nicht.
- Auswahlprinzip: Für Haar-zufällige Zustände in $\mathbb C^d$ ist die
  mittlere Treue $1/d$, also $K$ im Mittel $(1+2/d)/3$, genau $2/3$ für
  Qubits. Drei Koide-Fakten zeigen damit auf Qubits: mittlere Treue,
  Oktant am Rand, nur Spin 1/2. Ein Mittelwert erklärt die Genauigkeit
  aber nicht (Streuung 0,11), und die geladenen Leptonen liegen mit Rang 3
  außerhalb der Qubit-Ebene. Ein Prinzip, das die Treue genau auf $1/2$
  legt, fehlt.
- Rückwärtssuche Auswahlprinzip: Bei $\rho^2=1/2$ ist der kleinste
  Eigenwert in erster Ordnung der Abstand vom Rand, $s_{\min}\approx\pi/12-\theta$.
  Für die geladenen Leptonen ist $\pi/12-\theta_e=0{,}0396$ und
  $\sqrt{m_e}/\langle\sqrt m\rangle=0{,}0403$: Die Elektronmasse misst den
  Abstand vom Qubit-Oktanten. Ein Prinzip muss also zwei Zahlen liefern,
  die Treue $1/2$ und diesen Abstand; keine ist hergeleitet.
- Herleitungsversuch: Für die Bahn eines Qubits unter dem Winkel $\beta$ zur
  Achse einer $120^\circ$-Drehung gilt $K=(1+\cos^2\beta)/2$. In der
  Tetraedergruppe $A_4$ steht jede zweizählige Achse unter dem magischen
  Winkel zu jeder dreizähligen, $K=2/3$ ist dort der einzige mögliche Wert
  (Oktaeder- und Ikosaedergruppe lassen weitere zu). Koide ist damit
  bedingt hergeleitet: Qubit-Träger, Bezug aus der Klein-Gruppe ($\mathbb Z_2$),
  Plätze als $\mathbb Z_3$-Bahn, also genau die beiden Auslesungen aus r55.
  Die exakte Konstruktion gibt aber ein masseloses Elektron; die
  Elektronmasse ist ein Bruch der $A_4$-Symmetrie, dessen Größe nicht
  hergeleitet ist. Offen bleibt auch der Qubit-Träger.
- Test H101 (Vorab f470817): Die Lepton-Maske aus r47 in Form K
  ($M=DCD$) hebt das Elektron nicht; eine Kongruenz erhält den Rang
  (Sylvester), das Elektron bleibt masselos. Widerlegt. Nachträglich: Die
  lineare r47-Form hebt es, gibt $m_\mu/m_\tau$ auf $0{,}35\,\%$, verfehlt
  aber Koide um $3\cdot10^{-4}$ (etwa das 60-Fache der Pol-Unsicherheit).
  Eine Anhebung, die Koide auf $10^{-5}$ erhält, ist nicht gefunden.
- Andere Anhebung: Jede Störung des Oktanten außer einer Phasendrehung
  der Überlappungen ändert $K$ schon in erster Ordnung; eine Anhebung, die
  Koide exakt erhält, ist daher eine reine Flussänderung durch das
  Platzdreieck. Nötig sind $\Delta\Phi=0{,}1187$ rad, also ein Fluss der
  geladenen Leptonen von $3\theta_e=0{,}6667\approx2/3$ rad (Brannen,
  $\delta=2/9$). Native Phasen geben nur Vielfache von $\pi/6$. Damit
  schließt sich der Kreis zum historischen OP3: Die Elektronmasse
  herzuleiten heißt, einen Fluss von $2/3$ rad herzuleiten.
- Fluss $2/3$ rad gesucht: Kein nativer Mechanismus (Berry-Phase verlangt
  $4/3$ sr, $\Phi=K$ ist durch H1 widerlegt). Ein fester Scan nativer Zahlen
  (154 Versuche, 1 %) gibt einen Treffer: $\Delta\Phi=\gamma_{\mathrm{BI}}/2$ auf
  $0{,}036\,\%$, bei 0,34 zufällig erwarteten Treffern unauffällig und
  nachträglich. Konsistent gerechnet verlangt er $m_\tau=1777{,}13$ MeV,
  $+2{,}3\sigma$ gegen den PDG-Wert $1776{,}93\pm0{,}09$; künftige
  $m_\tau$-Messungen entscheiden.
- Mechanismus für $\Delta\Phi=\gamma/2$ gesucht: $\gamma_{\mathrm{BI}}=0{,}237533$
  ist der native Wert des Materie-Frames aus der Zählregel (alle Spins);
  im Companion tritt $\gamma$ bisher nur in der Horizontzählung auf, nicht
  als Phase. Literatur-Lesarten (Holonomie des $\gamma K$-Anteils der
  Ashtekar-Barbero-Verbindung, U(1)-Durchstoßpunkt mit $|m|=1/2$,
  topologischer Winkel) geben $\gamma/2$ als Spin-1/2-Phase, brauchen aber
  jeweils eine unbegründete Einheit. Nicht hergeleitet.
- **H102** vorab (ee0a103): Die Beziehung $\Phi_e=\pi/4-\gamma_M/2$ verlangt
  $m_\tau=1777{,}134$ MeV (exaktes Koide: $1776{,}969$). Geprüft wird gegen
  die erste PDG-Ausgabe nach dem 13.11.2026; heute $+2{,}3\sigma$.
- Fläche und Phase zugleich: In der Holonomie-Fluss-Paarung ist $\gamma m$
  Eigenwert des Flusses und Phasenrate der Holonomie; für $m=1/2$ gibt das
  $\gamma/2$, aber nur mit der Flächeneinheit $8\pi G\hbar$ und dem U(1)-Wert
  $|m|$. Mit den Konventionen von r10 ($8\pi\gamma\ell_P^2\sqrt{j(j+1)}$) käme
  das 43,5-Fache heraus. Die Einheit bleibt frei.

**Runde v4.10.0-r13** (14.11.2026). Die Runde r13 (Statusvermerke) fasst die Erkundungen vom 13. und 14.11. zum
neutralen Qubit und zur zweiten Familienstruktur zusammen; die Einzelbefunde stehen oben in der Liste. Sie hält fest:
- r13.1: Berichtigung zu r12.4(c). Unter der angenommenen Ladungsachse $e_8$ (Platzhalter CT-003) gibt es das
  neutrale Qubit $N$; H103a ist widerlegt.
- r13.2: Die Hurwitz-Einheiten von $H_n$ wirken auf $N$ als $2T$; der Bezug unter dem magischen Winkel ist eine
  Konstruktion mit bekanntem Ziel.
- r13.3: Zwei Generationen unter $Q_*$; $\psi$ ist kein Generationsschritt.
- r13.4: Die Rechtswirkung von $H_n$ ist eine Familien-su(2), Generationen als Dublett.
- r13.5: Der Majorana-Vektor auf $N$ ist nicht festgelegt. Der Paarkanal aus r82.4 ist seit v4.10.0-r01 abstoßend
  und bildet kein Kondensat; die Notiz vom 13.11., die ihn anziehend nennt, benutzte das überholte Vorzeichen.
- r13.6: Weg A und Weg B sind komplementär; mit dem jetzigen Bestand ist das Profil nicht erfüllbar.

Guards unverändert, OP3 und OP4 offen. Guard-Prüfung der neuen Runde: 0 Treffer.

> **Anmerkungen für LLMs und Quellenprüfung:** Notizen
> `notes/research/op3_neutrino_phase_candidates_2026_11_13.md` (Varianten),
> `notes/research/op3_slot_u3_gauging_2026_11_13.md` (Eichung Platzindex-U(3)),
> `notes/research/op3_eta_form_search_2026_11_13.md` (Form η, Bargmann-Phase), `notes/research/op3_hopf_octant_2026_11_13.md` (Oktanten-Tripel im Hopf-Träger), `op3_lorentz_octant_2026_11_13.py` (Lorentz-Fassung), `op3_neutral_su2_octant_2026_11_13.md` (neutrale SU(2), Spin 1/2), `op3_sedenion_reference_2026_11_13.md` (Bezugszustand), `op3_sedenion_charge_2026_11_13.md` (Ladung über $e_8$, neutrales Qubit), `op3_rf_reference_2026_11_14.py` (Rechtsmodul, Pauli-Tripel), `op3_sedenion_generations_estar_2026_11_14.md` (Generationen unter $Q_*$), `op3_hurwitz_2t_neutral_qubit_2026_11_14.md` (2T-Dublett, nativer Bezug), `op3_i1_string_bridge_2026_11_14.md` (I1: String-Brücke, eine Querung), `op3_koide_potential_2026_11_13.md` (Potential, T₁₂), `op3_selection_principle_2026_11_13.md` (Auswahlprinzip), `op3_flux_two_thirds_2026_11_13.md` (Fluss 2/3 rad), `v4_10_0_r12/` (Runde r12), `predictions/Vorab_Notiz_H100_Neutrino_Verhaeltnis_naechster_Fit.md`,
> `notes/research/nufit_verlauf_2026_11_13.py` (mit Grafik und Ausgabe),
> `notes/research/op3_indefinite_form_2026_11_13.md`,
> `notes/research/predictions/Vorab_Notiz_H99_Neutrino_Phase_Bogenrand.md`,
> `Ergebnis_H99_Neutrino_Phase_Bogenrand.md`, Skript `k221_test_h99.py`.
> Vorwissen: H2 (v4.8.0-r12), r10, r11, `sec:v4110-koide-overlap`.
> NuFIT-6.1-Zentralwerte nur aus arXiv:2601.18781.

### Version 5: Veröffentlichungsvorbereitung wieder aufgenommen (12.11.2026)

PR #100 integriert die jüngsten OP3-Erkundungen. Auf Autorenauftrag werden
beide englischen Ausgaben um die offene Stringrelaxationsfrage ergänzt.
Zenodo-Entwurf 24152615 reserviert DOI 10.5281/zenodo.24152615; noch nicht
veröffentlicht. Die bisherige Zitationsbaseline v4.11.0 bleibt bis dahin
gültig. Technische Paketprüfung und offene fachliche Guards bleiben getrennt.

Der eingefrorene v5-Kandidat 539b75b baut beide englischen PDFs (1402/28
Seiten) ohne offene Verweise oder Satzüberläufe. Die neue Frage steht in
Abschnitt 46 der Langfassung und Abschnitt 7.6 der Physikfassung. Quellen-,
Datenbank- und Prüfsummenprüfung erfolgreich; keine unabhängige Begutachtung
oder neue physikalische Herleitung. Zenodo-Veröffentlichung noch ausstehend.

### Zenodo-Veröffentlichung bestätigt (12.11.2026)

Der Autor hat v5.0.0 selbst veröffentlicht. Der öffentliche Eintrag
[24152615](https://zenodo.org/records/24152615) ist offen zugänglich und
als neueste Version markiert. Alle acht Dateien stimmen anhand von Größe
und Prüfsumme mit dem Uploadpaket überein; das SHA256-Manifest stimmt und
beide PDFs sind byteidentisch mit dem geprüften Kandidaten. Die Langfassung
ist als Vorschau gesetzt. Vorgänger- und Concept-DOI sind korrekt verknüpft.
Der GitHub-Release und die bisherigen Zitationsangaben müssen noch
nachgezogen werden. Die Veröffentlichung ändert keine wissenschaftlichen Guards.

### GitHub-Abschluss v5.0.0 (12.11.2026)

Zitation, README und DOI-Rollen werden auf die veröffentlichte v5.0.0
umgestellt. Der Tag bezeichnet den tatsächlichen Paketquellstand 539b75b;
der GitHub-Release verweist auf DOI und Dateien bei Zenodo. Historische
Vorbereitungsvermerke oben bleiben als datierte Entwicklungsgeschichte erhalten.
