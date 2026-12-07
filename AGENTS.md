# AGENTS.md

Gemeinsame Arbeitsanleitung für alle KI-Assistenten in diesem Repository (Codex, Claude, ChatGPT und andere). Sie gilt
unabhängig vom Werkzeug. `CLAUDE.md` verweist nur hierauf. Regeln werden **hier** geändert.

## Was dieses Repository ist
Quellen, Notizen und Werkzeuge zum *Quantum Sphaera Companion*, dem mathematischen Unfold der Paper-Reihe „Quantum
Sphaera“. Die öffentliche Baseline ist **v5.11.0** vom 2026-12-05
(Version-DOI 10.5281/zenodo.24867351, Concept-DOI 10.5281/zenodo.19210728;
Vorgänger v5.10.0, 10.5281/zenodo.24830837; davor v5.9.0, 10.5281/zenodo.24749833, v5.8.0, 10.5281/zenodo.24685167, v5.7.0, 10.5281/zenodo.24648448, v5.6.0, 10.5281/zenodo.24632437, v5.5.0, 10.5281/zenodo.24563811, v5.4.0, 10.5281/zenodo.24500009, v5.3.0, 10.5281/zenodo.24434403, und v5.2.0, 10.5281/zenodo.24294648).
**v5.11.0 (veröffentlicht 5.12.2026; Paketquellstand b8a4127599d11ddf142acd8b50b80b905213e3a3, Merge von PR #754, Tag v5.11.0; Preprint 0.10.0 10.5281/zenodo.24867366, OOTF 1.7.0 24867378, QAM-Paper 1.4.0 24867382)** bringt die Runden v5-r19 bis v5-r28 (v5-r28 = Vorhersage-Register v5.11.0: 26 von 27 Zeilen und alle Abhängigkeitszeilen unverändert, eine Zeile im Wortlaut berichtigt (Quadrant „≈ 282°“ → „≈ 258°“, Grund Fehler, H469); Seed-Liste 6 Zahlen, 1 Bit, 8 Setzungen), zusammen mit Preprint 0.10.0, „One Object, Three Frames“ 1.7.0 und QAM-Paper 1.4.0 (`release/v5.11.0/README.md`).
v5.10.0 (veröffentlicht 4.12.2026; Paketquellstand 511de97394c33e26d61955af517e5a56665b7050, Merge von PR #683, Tag v5.10.0) bringt die Runden v5-r06 bis v5-r18 (v5-r18 = Vorhersage-Register v5.10.0, alle 27 Zeilen und alle Abhängigkeitszeilen unverändert, Beschreibung der Massenordnung nach H357; Seed-Liste 7 Zahlen, 2 Bits, 9 Setzungen), nur der volle Companion. Am selben Tag veröffentlicht und gegenseitig verlinkt: deutscher Preprint 0.9.0 (10.5281/zenodo.24830838), „One Object, Three Frames“ 1.6.0 (10.5281/zenodo.24830839) und QAM-Paper 1.3.0 (10.5281/zenodo.24830842) (`release/v5.10.0/README.md`). Das Register `register_v5_10_0.json` bleibt so, wie es im Paket veröffentlicht ist (Hash eingefroren).
v5.9.0 (veröffentlicht 2.12.2026; Paketquellstand 997c32edbddd6d345a533dc868b412100bd6e0c9, Merge von PR #592, Tag v5.9.0) bringt die Runden v5-r01 bis v5-r05 (r01 AIPR-Revision: Chiralitätsbeweis, Einheiten; r02 Frame-Tausch auf dem farbigen Block H335–H338; r03 Wörterbücher, Zeit, Zwei-Sonden-Bild, Ring H341–H346, H348–H354; r04 HC, Zählpostulat, t = it, δ_CP-Vorzeichen, Spiegel, Koide-Quarks H311–H334, H339, H340; r05 Vorhersage-Register v5.9.0, alle Zeilen unverändert), nur der volle Companion. Am selben Tag veröffentlicht und gegenseitig verlinkt: deutscher Preprint 0.8.0 (10.5281/zenodo.24749856), „One Object, Three Frames“ 1.5.0 (10.5281/zenodo.24749857) und QAM-Paper 1.2.0 (10.5281/zenodo.24749832) (`release/v5.9.0/README.md`). Das Register `register_v5_9_0.json` bleibt so, wie es im Paket veröffentlicht ist (Hash eingefroren). Nächste Runde: v5-r36 (v5-r35 = H518–H522, zweite Zählung hinter γ_L (ABCK-Zahl), alle widerlegt: zwei zulässige Zählungen über einen dritten Frame geben Verhältnisse 1,055 bis 1,789 statt 1,8647 (Spiegel) bzw. 1,1968 (Schub), über P keine reelle Zahl, V1 durch S1 ausgeschlossen (H518); die ABCK-Zahl ist exakt die Restentropie je Fläche der S2-Leiter, γ_L = σ(Zählpunkt)/σ(eingefroren), aber der eingefrorene Frame ist R und T zählt wie M, zwei Horizonte trennen die Zählungen nicht (H519, nur Umbenennung); „Verhältnis zweier Barbero–Immirzi-Werte = Lorentz-Faktor“ ist allgemein leer, n Regeln als Frames brauchen n − 1 Raumrichtungen, auf der Frame-Linie geht nur ein Paar (H520); die Frame-Kugel kennt von jedem Boost nur Γ⊥ quer zum Feld, senkrechte Schübe landen im selben Punkt, kein Träger (H521); J_B ist die Umkehr der Register-Temperatur von T, gegen k182 passt nur das Vorzeichen, die Besetzungsumkehr ist im OP5-Lauf eine exakte Symmetrie (H522, nur Umbenennung); das Paar DL/ABCK bleibt Setzung (S2, Z1); Register v5.11.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP1 und OP5 offen, Quellstand; v5-r34 = H515, H516 und Punkt 48 der Erkundung „Frames im flachen Vier-Sektoren-Bild“: die umgedrehte Richtung der Kern-Kern-Kopplung T[e₀,e₈] tauscht nur die Rollen von e₀ und e₈ (P S(−1) P = T_S exakt), gleiche Zeilen-Muster trennen kaum (H515, widerlegt); Idee I3 im OP5-Lauf: w_eff aus a³ = J/t startet als Spannung (93,7 % w < −1) und wird steifer, nie Staub → Spannung (H516, widerlegt; I3 in drei Formen gescheitert); das Original hat bei t = ½ einen exakten de-Sitter-Augenblick (H = 2/3, Ḣ = 0), der Rand w = −1 ist eine Kurve vom Maß null, auf der die Anfangsdaten der Notiz durch Wahl liegen, 92,5 % der beschleunigten Daten sind Phantom (Erkundung); Register v5.11.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen, Quellstand; v5-r33 = Punkte 39–45 der Erkundung „Frames im flachen Vier-Sektoren-Bild“ und H512–H514: unter G bleibt eine Anregung im Kern-Paar, die volle Zeitmatrix T aus linken Kanten verteilt 47 % gleichmäßig auf alle 14 Sonden (Erkundung); exp(πG) = L(e₈) exakt als kleinster Schritt, bei dem der Fluss eine Vierteldrehung ist, ohne Skala (Erkundung); J_i = τ_i f(t), der Zwei-Sonden-Ausschluss bleibt auch mit T, der Takt kehrt J um, nur Doppeltakt passt (Erkundung); T/√15 ersetzt die gesetzte OP5-Kopplung σ_y, die Kern-Sonde spielt die dritte Mode (1,14 %, Median t₀ 2,51 gegen 1,95), die Kern-Kopplung verlängert nicht (H512, trägt teilweise); übernimmt der Kern einen Anteil einer Sonde, ist die Kopplung nötig, aber selten und kurz (H513, widerlegt); mit der Zeit-Einheit e₈ als übernehmender Kern-Sonde J > 0 bis Median 2,40 (e₀ 1,91), Grund nicht das τ-Muster (H514, trägt teilweise), sondern vor allem die Kopplung e₀–e₈ (Erkundung); Register v5.11.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen, Quellstand; v5-r32 = H503–H511: Versatz der Sektoren: S und T sind dieselbe Spin-1-Darstellung, die Viertelphase mit Drehung des Dubletts um 90° führt S in T über, C ist durch keine Verschiebung erreichbar, die relative Lage bleibt eine benannte Wahl (H503, trägt teilweise); kein gemeinsamer Rahmen der Sektoren trennt S von T, das Kanten-Wörterbuch H263 lässt von S, T, C nur die Ströme zu, C verschiebt θ₁₂ und θ₁₃ für keine Stärke, Nachtrag: die Antisymmetrie folgt aus Träger (spurfrei im Block) zusammen mit dem Abschluss, nicht aus dem Träger allein (H504, trägt teilweise); Produkte orthonormaler Generationsfelder sind von selbst Ströme, T und C fallen in jeder Fassung, neu benannte Eingabe „Kopplung aus Produkten der Generationsfelder“ (H505, trägt teilweise); die Feldgleichung erster Ordnung koppelt die Generationsfelder in der Lage (N) nicht, Lesart C1 nicht hergeleitet (H506, widerlegt); der Zwei-Kopien-Term L(U_a)L(U_b) koppelt in (N) äquivariant nur über Ströme, steht im Bestand nur als Struktur (H507, trägt teilweise); der Strom der Feldgleichung zeigt genau in die Stromrichtung n_a × n_b, eine Regel „Symbol = Strom“ fehlt (H508, trägt teilweise); eine Strom-Strom-Wirkung gibt „Symbol = Strom“ nur als ersten Teil, der zweite bringt T und C (H509, widerlegt); als festes Feld gibt der Kern K_c = U_aU_b die reine Strom-Kopplung, der Bestand führt Kerne nicht als eigene Felder (H510, trägt teilweise); die Kern-Relation legt nur die Winkelsumme fest, keine Kern-Gleichung im Bestand (H511, widerlegt); Kette H504–H511 endet bei: reine Strom-Kopplung ⇔ Symbol der Feldgleichung am Produkt-Kern K_c = U_aU_b als Hintergrund gehalten, gesetzt sind „Hintergrund“ und die Wahl dieses Kerns; „nur Ströme“ bleibt Wahl ohne eigenen Seed-Eintrag, Register v5.11.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP4 offen, Quellstand; v5-r31 = H497–H502: der Frame-Tausch J_B trägt Z2 nicht auf die volle Matrix M = C + P, Ströme liegen ganz in den Richtungen ohne feste Parität, Anteil W für keine Lage fest, kein Wörterbuch im Bestand, Lesart (L) bleibt Lesart (H497, widerlegt), P ist in erster Ordnung eine Drehung von C (Erzeuger X senkrecht zum Kommutanten, Drehungsform ρ = 1, K = ⅔, Mischung gleichwertig mit dem Register, höchstens 0,048σ), aber X ist kein Strom (28,1 % in G_anti, 71,9 % in G_sym) und der Bestand nennt P überall additiv ohne Grund (H498, trägt teilweise), X = α (b·L) + β {n̂·L, b·L} = ad(C₀)⁻¹ P, jede reelle Drehung aus Strömen allein gibt sin²θ₂₃ = ½ und |δ_CP| = 90° exakt, die Abweichung des Registers kommt aus dem Tensorteil, Klasse RΩ nur mit angepassten Phasen ohne Prüfwert (H499, trägt teilweise nach Wortlaut), die volle Matrix des Registers liegt exakt auf der Bahn von C₀ mit geladenem Teil = P (6 Punkte), der äquivariante Raum hat Dimension 3, Linearität, „nur Ströme“ und Bahn sind gesetzt (H500, widerlegt), der Abschluss als Lie-Algebra lässt genau drei Geraden S, T, C, „nur Ströme“ ist die Wahl S unter drei, gleichbedeutend mit „ungerade unter der Zeitumkehr K“, Erwartung der Vorab-Notiz (zwei Geraden) war falsch (H501, trägt teilweise), J_B gibt ein J_K, aber keine im Bestand festgelegte Übertragung auf die Amplituden, für vier Übertragungen und zwölf Wirkungen ist der Raum der verträglichen Kopplungen null, S nur beim Paar (K, −1) (H502, widerlegt); Register v5.11.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), „nur Ströme“ ohne eigenen Eintrag (Einordnung Sache des Autors), Z2 für die volle Matrix bleibt Lesart, OP1, OP3 und OP4 offen, Quellstand; v5-r30 = H491–H496: nur m_W trennt ½ ln 3 vom Registerwert (4,318 MeV, heute 0,55σ, e⁺e⁻-Maschinen 9–11σ; Ω_m und sin²θ₁₂ nicht; H491, trägt teilweise), keine der fünf Ergänzungen von ½ ln 3 erfüllt B1–B4 (log₂ 3 gegen 1,864 und 5/3; E1 lässt H102 fallen, E4 verletzt die Zählung um 4,7·10⁻⁴; H492, trägt teilweise), die lineare Fläche ist die halbe einseitige Rate, Fläche im Bestand bleibt Casimir, 4 ln 3 = Stufe des Exponenten (H493, trägt teilweise), H102 ohne Zählung sitzt besser (Selbstbezug +0,41σ, E4 +0,75σ, Register +2,27σ), aber kein Grund im Bestand, Selbstbezug seit H166a bekannt (H494, trägt teilweise), kein bekannter Korrekturterm erklärt den Abstand zu 2/9 (H495, widerlegt), ρ² = 1 − κ²/3 = (16 cos φ − 7)/9 im vollen Modell, keine weitere Zahl, Z2 nur an der ungestörten Form begründet (H496, trägt teilweise); ½ ln 3 bleibt Alternativlesart, Register unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP1 offen, Quellstand; v5-r29 = H478–H490: die „Halb“-Setzungen sind drei getrennte Probleme (Spiegelung des Kerns Z2, Kern statt Richtungen C1, ruhender Strahl der Wand u² = 0), kein gemeinsamer Punkt (H478, widerlegt), in der Spiegel-Lesart D1 gilt W′ ⇔ Z2 und u² = 0, unter dem G-verträglichen Wörterbuch DW ruht kein reeller Kern-Strahl (H479, trägt teilweise), Casimir und glatt sind Mittel über beide Seiten der Wand, der Seitentausch ist die Konjugation (H480, Herleitung widerlegt, Darstellung trägt), „fest unter Seitentausch und Frame-Tausch“ wählt die 2j + 1 richtungsneutralen Moden, nicht den Kern (H481, widerlegt), an einer lichtartigen Wand ruhen genau die zwei Enden des Multipletts (H482), derselbe Frame-Zustand für M und T nur bei P, Kern-Paar von C1 = drittes Paar einer Vierergruppe (H483), die Viertelphase führt P-Paar in Kern-Paar über, ist aber keine Symmetrie (H484), S6 in der Spiegel-Lesart = „abklingend“ ohne Abkling-Regel im Bestand (H485), Tiefe = Schub R → M mit J_B als Erzeuger und Zählung mit Abklingraten gibt ½ ln 3 (H486), Faktor 1/3 aus der Eingabe ½, Summe 1 ⇔ Gewicht 2 (H487), an der Einbahn-Wand wirkt der Kanal des Bestands als J_B (H488), Einbahn ⇔ scharfe Frequenz von G (H489), die zwei getragenen Zustände = Gewicht-2-Paar aus H474, S6 und S1 geben zwei Reihen (H490), H482–H490 alle trägt teilweise; gesetzt bleiben Bezug, Normierung, β = Tiefe, Spiegel-Lesart D1 bzw. S6 für Wand-Erzeuger, Wahl von J_B; ½ ln 3 ist Alternativlesart (nicht blind, H271), Register bleibt beim Zählpostulat, OP1 offen, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Quellstand; v5-r28 = Vorhersage-Register v5.11.0; v5-r27 = H470–H477: Zweig-Rolle von S11 und relative Orientierung in B4 sind verschiedene Größen (H470, widerlegt), Zählregel S2 als konformes Gewicht w der Kern-Moden mit Fläche² = (j+½)² − ((1−w)/2)² und Koide K = ⅔ − N/(3·Spur²) lichtartig in derselben Ebene (1, J) (H471, Herleitung widerlegt, Darstellung trägt), Tausch w ↦ 2 − w = Viertelphase, Kern selbstdual ⇔ Z2, zwei Gewichte geben K < ⅔ (H472, trägt teilweise), Gewicht 2 aus den harmonischen Moden des 2-dimensionalen Kerns mit S6 und J_B (H474, trägt teilweise), keine Symmetrie und keine Grundzustandsregel wählt den Kern (H475, widerlegt), größte Ladung je Grad |q| = k + λ/2 = Seite (1 + J)/2 des lichtartigen Randes (H476, widerlegt), Zeit sperrt nur den Abstieg in HS(0) (H473, widerlegt), zwei Stufen mit gemeinsamer Zeit, drei Kopien ab ℍ aus derselben Ursache (H477, trägt teilweise), Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Quellstand; v5-r26 = H468, H469, S9 nach der Streichung von B2 (H468, trägt teilweise: sin δ_CP = −0,97989, 258,49° aus S6, S8, B4 ohne S9), Ein-Feld-Zeile H176 keine Stellung des vollen Modells (H469, widerlegt; abgelöster Fit-Kandidat k373, Quadrant „≈ 282°“ im Register v5.10.0 berichtigt auf 257,71°), Entscheidung des Autors 05.12.2026: S9 gestrichen und als Brückenaussage zur Quarkseite geführt (Seed-Liste 6 Zahlen, 1 Bit, 8 Setzungen), Berichtigung zu H458 (Etikett „Zweig sin δ < 0 von H125“ nur in Konvention F), Quellstand; v5-r25 = H460–H467, relative Orientierung hinter B4: Drehrichtung in ψ ist im Im-Sektor eine verdeckte Wahl, sichtbar nur relativ Re gegen Im (H460), gemeinsame Hand +G gibt σ_rel = b_R·b_I, +1 nur mit „ein g“ (H461, trägt teilweise), Kopplung W ≠ 0 ist „ein g“ umgeschrieben (H462), kein Energiezweig, kein Wörterbuch Sektor ↔ Teilchen, positive Energie nur als S6 im Ein-Teilchen-Raum mit Berichtigung zu H463, Energie wählt nicht zwischen getrennten Hamiltonoperatoren (H463–H465), keine Auswahlregel, Orientierung und Klasse j bilden ein relatives S₃-Element der Zuordnung Generation → Kopie (H466), Überlapp-Minimum = Phasengleichheit umgeschrieben (H467), alle widerlegt außer H461; B4 bleibt die Wahl eines relativen S₃-Elements, Streichung von B2 bleibt (Seed-Liste 6 Zahlen, 1 Bit, 9 Setzungen), Quellstand; v5-r24 = H455–H459, Lesarten hinter B4: kein Sektor-Transport legt t fest (H455), S8 mit einem i gibt im Re-Sektor die Ablesebeziehung statt des festen Im-Vorzeichens und gezählt wird nach Massenrang (H456), Objekt der Ablesung (Strom/Feld) und Zweig bleiben offen (H457), Feld-Lesart t = 2 durch Daten und Bahn ausgeschlossen, t = 0 rückwärts bestimmt (H458), Bahn-Ausschluss von g⁻¹ ruht auf der Hand von G in ψ und B4 (H459), B4 echte Setzung (Seed-Liste 6 Zahlen, 1 Bit, 9 Setzungen), Quellstand; v5-r23 = H452–H454, Lesart C1 (Ebenen-Zuordnung folgt aus Prüfgleichung, S3, H264; Klasse j_eff nur über Z5, widerlegt nach Wortlaut K4), Klasse j ohne Z5 nicht festgelegt (widerlegt), Z5 als Bit B4 geführt, diskrete Wahl t ∈ ℤ₃ (Seed-Liste 6 Zahlen, 1 Bit, 9 Setzungen), Quellstand; v5-r22 = H450–H451, Ebene = S₃-Dublett von G_anti, Versatz-Lesart aus Z4 und S3, Bit B1 gestrichen (Seed-Liste 7 Zahlen, 0 Bits, 9 Setzungen), Quellstand; v5-r21 = H446–H449, Bit B2 gestrichen (Seed-Liste 7 Zahlen, 1 Bit, 9 Setzungen), Reihenfolge der Re-Phasen aus S6, S8, H263 mit Prüfgleichung im Re-Sektor und Lesart C1, Spannung κ aufgelöst, Quellstand; v5-r20 = H441–H445, Leck auf Spinor-Ebene (chirale Drehung = Dualitätsdrehung, Masse = Sprungamplitude, Ladung sieht den Sprung nicht, Dipol-Bindung abstoßend), Seed-Liste gleich, Quellstand; v5-r19 = H421–H440, vierter Bereich, Bit B2 (B2 = R∘K, Klasse des geladenen Sektors hergeleitet H430, +G und S6 schließen den exakten Partner aus, offen Ebenen-Zuordnung je Sektor und Klasse j im Re-Sektor), Energie-Leck M↔T (Dualitätsdrehung unsichtbar, J_B-Sprung tauscht Impuls, Schwankungen zweiter Ordnung binden, keine Skala), Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen), Quellstand; v5-r18 = Vorhersage-Register v5.10.0; v5-r06 = H347, H355–H367 und Seed-Liste; v5-r07 = H368–H376, Tiefe, Wand zu M, Massenwand von G; v5-r08 = H377, H378, Wandfluss und Zweig der neutralen Form; v5-r09 = H379–H381, faire Hälfte, Viertelphase W und Sonden-Koframe; v5-r10 = H382–H392, W-Vermittler, Kompensator-Familie und Z2, Berichtigung zu H390, Strang Z2 angehalten; v5-r11 = H393–H403, Strang W von den Sonden zum Erzeuger G, Lesarten (I)/(II) unverträglich, Strang W angehalten; v5-r12 = Erkundung Seed-Liste, H404–H406, Seed-Liste von 11 auf 9 Setzungen (S7 folgt aus S6, S5 entfällt); v5-r13 = H407–H411, Ladungsachse aus der Uhr, CT-003 auf ein Bit verkleinert (geladenes Lepton im Kern), Berichtigungen zu H406/H409/H410; v5-r14 = H412, H413, Graviton über Licht ausgeschlossen (Strang ruht), S11 mit zwei Rollen, Baum und Rand b = 0 teilen den Faktor o, Berichtigungen zu Vorab_H413 und Präzisierung zu H245; v5-r15 = H414, H415, S11 ist die Wahl des Trägers s und keine antilineare Symmetrie des Bestands gibt G = ±1 (Strang S11 angehalten), S10 und S2 nur bei m = 0 verträglich, Bilanz der Seed-Tests H407–H415, Berichtigungen zu Vorab_H414; v5-r16 = H416, H417, Selbststabilisierung widerlegt (Strang angehalten), Seed-Landschaft; v5-r17 = H418–H420, vierte Richtung (Lage-Etikett für S4), Lage und δ getrennte Bits, vierter Bereich trägt die Dreierprodukte, Seed-Liste gleich; alle Quellstand).
v5.8.0 bringt die Runden v4.10.0-r82 bis r86 (r82 Wand, Sprache ℂ ⊕ ℂ⁷, Lage H281–H295; r83 Achse E/B als Konvention H296/H297; r84 Lage der Generationen H298–H300, Strang angehalten; r85 Vorhersage-Register v5.8.0, alle Zeilen unverändert; r86 Higgs-Ablesungen, Abhängigkeitskarte k525–k527, Prüf-Qubit, Drei-Kopf-Maschine H301–H310, Register unverändert), nur der volle Companion; Paketquellstand
501ea11260e3298c33e73156bbbc6ac095b32552 (Merge von PR #528), Tag v5.8.0. Am selben Tag veröffentlicht und gegenseitig verlinkt: deutscher Preprint 0.7.0 (10.5281/zenodo.24685192),
„One Object, Three Frames“ 1.4.0 (10.5281/zenodo.24685199) und QAM-Paper 1.1.0 (10.5281/zenodo.24685175; Concept-DOI des QAM-Records 10.5281/zenodo.24655029)
(`release/v5.8.0/README.md`). Das Register `register_v5_8_0.json` bleibt so, wie es im Paket veröffentlicht ist (Hash eingefroren).
v5.7.0 bringt die Runden v4.10.0-r76 bis r81 (r76 Wände/Kopien/Zweigvorzeichen H237–H245, r77/r78 θ₁₂-Strang H246–H269 mit Korrektur zu H208 in r77.1a, r79 OP2-Erkundung H270, r80 Vorhersage-Register v5.7.0, r81 Nachtrag H271–H280 mit Setzung SÂ), erstmals nur der volle Companion ohne Physik-Ausgabe (1650 Seiten); Paketquellstand
5ffa9429c734993414353fa45847d92496f46d53, Tag v5.7.0. Am selben Tag veröffentlicht und gegenseitig verlinkt: deutscher Preprint 0.6.0 (10.5281/zenodo.24648449),
„One Object, Three Frames“ 1.3.0 (10.5281/zenodo.24648450) und das eigenständige QAM-Paper 1.0.0 (10.5281/zenodo.24655030, Quelle `paper/qam-standalone/`, Tag qam-paper-v1.0.0)
(`release/v5.7.0/README.md`). Das Register `register_v5_7_0.json` bleibt so, wie es im Paket veröffentlicht ist (Hash eingefroren); der Paketquellstand steht hier und in der Release-Notiz.
v5.6.0 bringt die Runden v4.10.0-r69 bis r75 mit dem ersten datierten Vorhersage-Register (r75) (1604/41 Seiten); Paketquellstand
2635e037ef0e5d377c7bb2ca2ef229ba186f230f, Tag v5.6.0 (legt der Autor an). Am selben Tag veröffentlicht: deutscher Preprint 0.5.0
(10.5281/zenodo.24632440) und Physik-Artikel „One Object, Three Frames“ 1.2.0 (10.5281/zenodo.24632621; Concept-DOI des Records 10.5281/zenodo.24539643).
v5.5.0 bringt die Runden v4.10.0-r60 bis r68 (1572/38 Seiten); Paketquellstand e69452a4073426f71c4337617a5ed902347eec4b,
Tag v5.5.0 (legt der Autor an). Am selben Tag veröffentlicht: Physik-Artikel 1.1.0 (10.5281/zenodo.24563808; Concept-DOI des Records
10.5281/zenodo.24539643) und deutscher Preprint 0.4.0 (10.5281/zenodo.24563916).
v5.4.0 bringt die Runden v4.10.0-r31 bis r59 (überwiegend Erkundungen) und im Physik-Paper den durchgerechneten OP5-Fall,
Ergänzungen im Grenzen-Teil (r52–r58) und die Händigkeitsserie (r59) (1537/36 Seiten); Paketquellstand
122eb34315a7870106a3e7a8d8fcbf74c438449d, Tag v5.4.0.
v5.3.0 brachte die Runden v4.10.0-r29 und r30 und im Physik-Paper die Abschnitte 5.9 (Orientierung des Oktantschritts) und
7.7 (eine Zahl, mehrere Übersetzungen) (1465/31 Seiten); Paketquellstand 53e9393a9502a9773300d8876bada7950999f138, Tag v5.3.0.
v5.2.0 bringt die Runden v4.10.0-r15 bis r28 und im Physik-Paper den Abschnitt 5.8 zur Herkunft der fehlenden Zahl
(1457/30 Seiten); Paketquellstand 8fb6e9378f6e6789697c60d3ba8b748cc2b56de6, Tag v5.2.0.
v5.1.0 brachte die Runden v4.10.0-r12 bis r14, das Gegenterm-Register und einen Abschnitt zum gebogenen Oktanten im
Physik-Paper (1412/29 Seiten); Paketquellstand dfdb41387264e728a13a9a51a8636fd532011ff2, Tag v5.1.0.

Eigenständiger Physik-Artikel „One Object, Three Frames“ 1.1.0 vom 2026-11-26 als eigener Record: Version-DOI 10.5281/zenodo.24563808
(Vorgänger 1.0.0 vom 2026-11-25, 10.5281/zenodo.24539644)
(Quelle `paper/physics-standalone/`, Ablauf `notes/anleitungen/paper-release.md`).

Version 5 enthält die datenbankgestützte Dokumentarchitektur und zwei englische
Ausgaben (1402/28 Seiten). Der veröffentlichte Paketquellstand ist
539b75bfce29ce20bb9aa7e59c251727b49faa45, Tag v5.0.0. Nachfolgende Arbeit ist
Forschungsschicht, kein neues Release. Die offene Stringrelaxationsfrage bleibt
offen; Veröffentlichung und technische Paketprüfung schließen keine Guards.
Details: `release/v5.0.0/README.md`, Entwicklungsgeschichte in
`notes/research/v5_0_0_development.md`.

- `sources/research/`: der modulare Kandidat (`v480-companion.tex` mit Teilen unter `parts/`). Die Runden v4.9.0-r01–r86 stehen in
  `parts/v490-post-release-layers.tex` (so in v4.10.0 veröffentlicht); die Runden `v4.10.0-r01` bis `r86` stehen in
  `parts/v4100-post-release-layers.tex`. **Ab der nächsten Runde nach r86** (Entscheidung des Autors vom 30.11.2026) heißen neue Runden
  `v5-rNN`, beginnend mit `v5-r01`, und kommen in die neue Schichtdatei `parts/v5-research-layers.tex` (beim ersten Mal anlegen und in
  `parts/support-route.tex` direkt nach `v4100-post-release-layers` einbinden). Labels `sec:v5-rNN-…`, Ordner `notes/research/v5_rNN_<thema>/`.
  Die alten Runden behalten ihre Namen (append-only).
- `notes/research/v4_10_0_rNN/`: Notizen, Skripte und Rundentext je Runde. Vorab-Notizen liegen in
  `notes/research/predictions/`.
- `analysis/`: Arbeitsstände, u. a. das OP5-Vergleichsmodell unter `analysis/op5-field-slices/`.
- `wiki/`: Quelle des GitHub-Wikis. Sie wird beim Push auf `main` automatisch gespiegelt.
- `notes/anleitungen/`: Schritt-für-Schritt-Abläufe.
- `skills/`: [Methoden für alle Sprachmodelle](skills/README.md), auch durch direktes Lesen der passenden `SKILL.md`.

## Für alle Modelle verbindlich
- **Rechenwerkzeuge wählen:** Bei jeder neuen oder wiederaufgenommenen Rechen- und Beweisaufgabe vor dem Ansatz prüfen, ob Wolfram Language und/oder Qiskit für Herleitung, Rechnung oder unabhängige Kontrolle besser geeignet sind. Das jeweils besser geeignete Werkzeug tatsächlich einsetzen, bei verschiedenen geeigneten Teilaufgaben beide. Wolfram insbesondere für symbolische und exakte Rechnungen, Qiskit für explizit definierte Quantenschaltungen, Zustands- und Messsimulationen. Die Werkzeugwahl, die durchgeführten Prüfungen und die Grenzen des Ergebnisses bei relevanten Befunden festhalten. Die vorgesehenen QAM/MML/MMA-Abläufe gelten weiterhin.
- **Rechenausgaben festhalten:** Bei Skripten für Forschungsbefunde die relevanten tatsächlich erzeugten Ausgaben (insbesondere `Print[...]` in Wolfram Language) zusammen mit dem Skript oder der Ergebnisnotiz im Projekt ablegen. Symbolische Nullreste, Rückgabewerte und Warnungen unterscheiden.
- **Standardsprache für Medien:** Präsentationen, Audio und Videos für dieses Projekt standardmäßig auf Englisch erstellen. Das gilt auch für Folientexte, Sprechskripte und Untertitel. Eine andere Sprache verwenden, wenn der Autor sie für den jeweiligen Auftrag ausdrücklich vorgibt.
- **QAM-Belege abrufen:** Bei Fragen zu gespeicherten MMA-Belegen, QAM-Aussagen oder Prämissenspuren im Projekt
  zuerst den schreibgeschützten MCP-Server `qsc-qam` verwenden, falls verfügbar. Belege per Hash prüfen und
  offene Guards in der Antwort angeben. Falls MCP nicht verfügbar ist, die lokalen Lesebefehle aus
  `mcp/README.md` verwenden, soweit verfügbar. Neue MML-Rechnungen laufen über den dafür vorgesehenen MMA-Ablauf.
  Stapelberichte ohne bekannten Hash über `list_qam_batch_reports` suchen und anschließend per Hash abrufen.
- **Subagenten projektweit einsetzen:** Gibt es mehrere substanzielle unabhängige Teilaufgaben, verteilt der
  Hauptagent sie standardmäßig parallel auf Subagenten, sofern das Werkzeug sie unterstützt. Das gilt im
  gesamten Repository, etwa für getrennte Forschungsfragen, Rechnungen und unabhängige Gegenprüfungen,
  Codeänderungen, Tests und Dokumentation. Jeder Subagent erhält eine konkrete Aufgabe und bei Änderungen
  einen klar abgegrenzten Dateibereich. Der Hauptagent koordiniert gemeinsame Prämissen und Abhängigkeiten,
  prüft die Ergebnisse und führt sie zusammen. Kleine Einzelaufgaben und unmittelbar voneinander abhängige
  Schritte bearbeitet der Hauptagent direkt. Die Vorgaben zur QAM-Belegprüfung gelten zusätzlich.
- **QAM-Belegprüfung parallelisieren:** Bei einem Auftrag zur Prüfung mehrerer unabhängiger MMA-Belege oder
  Prämissenzweige bei verfügbarer Delegation je Prüfgruppe einen Agenten mit der [QAM-Belegprüfung](skills/qsc-qam-evidence/SKILL.md)
  betrauen (Codex-Profil `qam_evidence_reviewer`). Gemeinsame Prämissen nur einmal prüfen,
  Abhängigkeiten in ihrer Reihenfolge auswerten und die Befunde nach Beleg-
  und Prämissenhash zusammenführen. Einzelne Abrufe direkt erledigen.
- **MML-Stapel ausführen:** Für ausdrücklich beauftragte gespeicherte Paarstapel in Codex `qsc-qam-batch`
  verwenden, falls verfügbar. Den Sammelbericht in Eingabereihenfolge auswerten und blockierte Anfragen mit
  ihrem Vorgänger benennen. Bei fehlendem Stapelserver den lokalen `mma-batch`-Aufruf aus `qam/README.md` nutzen.
  Für ausdrücklich beauftragte Paarstapel aus dem Chat `run_qam_pair_batch` auf demselben Server nutzen.
- **HDL-Vergleich automatisch einsetzen:** Bei Änderungen an `RUN_TAPE`, der zugehörigen SystemVerilog-Steuerung
  oder Aussagen über deren Übergangsregeln die Vergleichssuite mit MMA ausführen. In Codex
  `run_qam_hdl_check` auf `qsc-qam-batch` verwenden, wenn verfügbar. Sonst den lokalen Aufruf in
  `qam/examples/zuse_machine/hdl/README.md` nutzen. Bei offenen Problemen den Vergleich als unabhängige
  Kontrolle einsetzen, wenn die Schlussfolgerung von einem konkret definierten endlichen Such-, Auswahl-
  oder Guard-Ablauf abhängt. Ist dieser Ablauf in der festen Suite nicht abgedeckt, dafür eigene Testfälle
  formulieren und mit den MMA-Referenzspuren vergleichen. Den geprüften Bereich, gegebenenfalls die
  erste Abweichung und offene Voraussetzungen festhalten. Die Wahl der Rechenwerkzeuge für die fachliche Herleitung
  richtet sich weiterhin nach der jeweiligen Aufgabe.
- **Abläufe:** Schritt-für-Schritt-Anleitungen in `notes/anleitungen/` (Übersicht und Nutzung je Modell in
  `notes/anleitungen/README.md`). Sie sind die einzige Quelle; Claude-Skills im lokalen Ordner verweisen nur darauf.
  - `weitermachen.md`: Sitzungsstart, Stand aus Übergabe und Repo rekonstruieren.
  - `sitzung-uebergeben.md`: am Ende eines Arbeitsblocks die Übergabe neu schreiben.
  - `hypothese-testen.md`: Test HNN von der Vorab-Notiz bis zur Ergebnis-Notiz.
  - `qsc-runde-einbauen.md`: neue Runde schreiben und einbauen.
  - `op5-vergleichsmodell-rechnen.md`: Rechnungen am OP5-Vergleichsmodell.
  - `wiki-nachziehen.md`: Ordner `wiki/` im selben PR nachziehen.
  - `qs-werkzeug.md`: `tools/qs.py` (Querverweise, Guards, Ledger, Audit, Manifest).
  - `zenodo-release.md`: neue Version auf Zenodo.
  - `paper-release.md`: eigenständige Papers (QAM-Paper, Physik-Paper) als eigene Zenodo-Records.
- **Modellunabhängig arbeiten:** Ohne Shell oder GitHub-Zugang nennt das Modell die Befehle, und der Autor führt sie aus.
- **Vorab-Notizen:** Jeder Test mit Entscheidungskriterium wird vor der Rechnung festgeschrieben und committet.
  Erkundungen ohne Vorab-Notiz heißen „Erkundung“.
- **Append-only:** Bestehende Runden werden nie umgeschrieben. Korrekturen kommen in eine neue Runde.
- **Merges** auf `main`: PRs ohne Rückfrage mergen, sobald die CI grün ist, und danach kurz melden (Dauerauftrag des Autors vom
  26./27.11.2026). Ist keine CI gelaufen oder ist sie rot, nur mit ausdrücklicher Freigabe.
- **Gemergte Zweige löschen:** Zweige, die vollständig in `main` enthalten sind und keinen offenen PR haben, nach
  jedem Merge ohne Rückfrage löschen, lokal und auf GitHub (Dauerauftrag des Autors vom 14.11.2026). Prüfen mit
  `git merge-base --is-ancestor <zweig> <remote>/main`. Nicht gemergte Zweige bleiben stehen, auch fremde. Den Zweig
  eines ausgecheckten Worktrees nicht löschen; ungetrackte Dateien in Worktrees vor dem Entfernen sichern.
- **Versionsverwaltung** (Dauerauftrag des Autors vom 15.11.2026):
  - **Interne Nummern ohne Rückfrage vergeben:** H-, k-, Runden- (v5-rNN; bis r86 v4.10.0-rNN) und CT-Nummern. Vorher gegen das Repo
    prüfen, damit keine Nummer doppelt vergeben wird, und die vergebene Nummer in der Übergabe nennen.
  - **Buchführungs-Commits ohne Rückfrage auf `main` pushen:** `llm/Uebergabe.md` sowie Stand-Zeilen und
    Änderungsnachweise ohne neuen Inhalt.
  - **Weiterhin nur mit Freigabe:**
    - inhaltliche Änderungen (nur über Zweig und PR) und Merges;
    - jeder Zenodo-Schritt (Reservierung, Upload, Veröffentlichung);
    - die Entscheidung, dass eine neue öffentliche Version entsteht.
- **Zenodo-Vorschau prüfen** (Auftrag des Autors vom 24.11.2026): Nach jedem Hochladen auf Zenodo, auch nach dem Veröffentlichen,
  die Vorschau kontrollieren und bei Bedarf korrigieren (`zenodo-fix-preview.yml`; Einzelheiten in `notes/anleitungen/zenodo-release.md`).
- **Zenodo-Vorbereitung:** Vor jeder neuen Veröffentlichung die
  [Anleitung zur Vorbereitung der Aussagen-Datenbank und des LLM-Kontexts](notes/anleitungen/zenodo-datenbank-vorbereiten.md) anwenden.
  Danach die Pflichtliste in [zenodo-release.md, Abschnitt 0.2](notes/anleitungen/zenodo-release.md) abarbeiten; `python tools/release_check.py`
  (Workflow `docs-check.yml`, läuft bei jedem PR) muss ohne Fehler sein. Releases mindestens mit Opus vorbereiten (Entscheidung des Autors vom 05.12.2026).
- **Issues nachziehen** (Dauerauftrag des Autors vom 15.11.2026): Nach jeder inhaltlichen Änderung (Runde, Erkundung mit
  OP-Bezug, Merge, Release) das OP-Register #17 und die berührten OP-Issues ohne Rückfrage aktualisieren, im selben Schritt
  wie das Wiki. Fehlt einem offenen Problem ein Issue, eines anlegen und in #17 verlinken. Ehrlicher Status: kein OP als
  geschlossen darstellen.
- **Artikel vor jeder Übergabe nachziehen** (Dauerauftrag des Autors vom 22.11.2026): Vor jeder Übergabe alle Artikel auf den
  Forschungsstand bringen, soweit seit dem letzten Abgleich neue Befunde dazugekommen sind: das Physik-Paper
  „One Object, Three Frames“ (`paper/physics-standalone/`; bis v5.6.0 auch die Physik-Ausgabe `qam/editions/v5_physics_article.tex`), die Wiki-Seiten Gesamtbild und Forschungsstand sowie den deutschen
  Preprint (`paper/preprint-de/`, Zenodo-Concept-DOI 10.5281/zenodo.24405552). Inhaltliche Änderungen über Zweig und PR; eine neue
  Zenodo-Version des Preprints nur mit Freigabe. In der Übergabe vermerken, welcher Artikel auf welchem Stand ist.
- **Hauptpaper bleibt Quelle** (Dauerauftrag des Autors vom 22.11.2026): Wird in einem Artikel (Physik-Paper, deutscher Preprint)
  ein Nachweis, eine Herleitung oder ein neuer Befund ergänzt, kommt er im selben Arbeitsgang als Runde in den Companion
  (ab v5-r01 `sources/research/parts/v5-research-layers.tex`, davor `v4100-post-release-layers.tex`), mit Beweis und Prüfung. Die Artikel verweisen auf diese Runde und geben
  sie verkürzt wieder; der Companion ist die maßgebliche Fassung.
- **Wiki:** Jede inhaltliche Änderung zieht `wiki/` im selben PR mit. Das Wiki gibt den Inhalt wieder, nicht nur Links.
- **Keine festen absoluten Pfade** in Skripten. Datenordner als Argument übergeben oder relativ zum Repo auflösen.
- **Sparsam arbeiten:** [Anleitung für LLM-Kontext und Cache](notes/anleitungen/llm-cache-optimieren.md) anwenden.
- **Artikel mitziehen und DOIs verlinken** (Dauerauftrag des Autors vom 28.11.2026): Bei jeder neuen Companion-Version den deutschen Preprint
  (`paper/preprint-de/`) und das englische Physik-Paper „One Object, Three Frames“ (`paper/physics-standalone/`) mit einer neuen Fassung nachziehen.
  Die DOIs verlinken sich gegenseitig: in den Zenodo-Metadaten Companion `isSupplementedBy` Preprint und Paper, Preprint und Paper je `isSupplementTo`
  Companion und `references` das jeweils andere; im Text nennt jeder Artikel den Companion und den anderen Artikel mit DOI.
- **Physik-Ausgabe im Companion-Paket** (Entscheidung des Autors vom 28.11.2026): v5.6.0 erscheint noch mit beiden Ausgaben (Companion und
  Physik-Ausgabe „Graded carriers and physical readouts“). Ab v5.7.0 wird die Physik-Ausgabe nicht mehr mitgebaut; das englische Physik-Paper ist dann
  allein „One Object, Three Frames“ (`paper/physics-standalone/`, eigener Record). Umgestellt am 29.11.2026: Regel in `qam/tools/v5_document_set.py` (Physik-Ausgabe nur bis Version 5.6.0 laut
  `qam/editions/v5_release.json`; Prüfbau-Override `--physics-edition include|omit`), Quellen der Physik-Ausgabe bleiben für v5.0.0–v5.6.0.
- **Artikel zeigen den aktuellen Stand** (Dauerauftrag des Autors vom 29.11.2026, ab Preprint 0.6.0 und „One Object, Three Frames“ 1.3.0): Der Haupttext der
  Artikel gibt immer den aktuellen Stand wieder; neue Befunde werden in die passenden Kapitel eingearbeitet, nicht als Nachtrag angehängt. Zurückgezogene oder
  korrigierte Aussagen stehen nicht mehr mitten im Text. Hinten steht ein Anhang „Änderungen je Version“ (neu; korrigiert mit Begründung; frühere
  Vorhersage-Register und Verweis auf die frühere DOI). Der Companion bleibt append-only.
- **Vorhersagen je Version** (Dauerauftrag des Autors vom 28.11.2026): Jede öffentliche Version (Companion, Physik-Paper, deutscher Preprint)
  enthält einen datierten Abschnitt mit dem Modellstand und seinen Vorhersagen (Datum, DOI; ältere Versionen bleiben sichtbar). Für jede Vorhersage
  offen kennzeichnen, was hergeleitet, was gesetzt (Postulat, Setzung), was gemessene Eingabe und was nachträglich gefunden ist. Korrekturen nur in
  einer neuen Version mit Begründung (Modellfortschritt oder Fehler), nie Nachjustieren nach einer neuen Messung. Als Test zählt die Version, die vor
  der Messung festgeschrieben war. Maßgeblich ist das Register im Companion (zuerst Runde v4.10.0-r75 für v5.6.0).
- **Keine Anhalte-Empfehlung als Standard** (Entscheidung des Autors vom 04.12.2026): Die frühere Regel „Bilanz der Setzungen nach zwei Runden mit ‚trägt teilweise‘ und Empfehlung, den Strang anzuhalten“ ist gestrichen. Ergebnis-Notizen und Antworten empfehlen nicht von sich aus „Strang anhalten“. Umbenennungen und gesetzte Eingaben bleiben ehrlich gekennzeichnet (hergeleitet / gesetzt / nur umbenannt). Vom Autor bereits angehaltene Stränge bleiben angehalten, bis er sie wieder aufnimmt.
- **Seed-Liste als Maßstab** (Entscheidung des Autors vom 02.12.2026, Anlass H347): `notes/research/Seed_Liste.md` führt, was das Modell
  zusammen als gesetzt braucht (Zahlen, Bits, strukturelle Setzungen). Jede Vorab-Notiz nennt, welchen Eintrag der Test senken könnte, und
  jede Ergebnis-Notiz, ob die Zahl der Einträge gesunken, gleich geblieben oder gestiegen ist. Ein Eintrag fällt nur weg, wenn er aus den
  übrigen hergeleitet ist (Urteil „trägt“); Umbenennen zählt nicht. Die Liste im selben PR fortschreiben. Rückwärts aus Messwerten
  bestimmte Größen heißen „rückwärts bestimmt“ und zählen nicht als Herleitung.
- **Runde bei gefallenem Seed-Eintrag selbstständig** (Auftrag des Autors vom 05.12.2026): Sobald nachgewiesen ist, dass ein Bit oder ein Input der Seed-Liste nicht mehr gebraucht wird, weil er aus dem Modell selbst folgt, und keine weiteren Prüfungen dazu offen sind, baut der ausführende Thread die zugehörige Companion-Runde ohne Rückfrage ein (samt Wiki und Übergabe; Merge wie üblich bei grüner CI). Die Streichung des Eintrags selbst bleibt Entscheidung des Autors.
- **Krypto-Werkzeuge wachsen mit** (Wunsch des Autors vom 04.12.2026): Beim optionalen Krypto-/Zufallscheck (`tools/krypto/`, Skills `crypto-pattern-scan`, `chance-look-elsewhere`) erweitert der ausführende Thread Werkzeug und Skill ohne Rückfrage per PR, wenn eine Methode fehlt oder ein bestätigter Befund gesichert werden soll; Regel, Vertrag und Änderungslog in `tools/krypto/METHODEN.md`. Nur diagnostisch, jede neue Methode mit Nullmodell-Test in der CI, Schwellen nie an Wunschergebnisse anpassen.
- **Ehrlicher Status:** offene Probleme (OP1–OP5, C5, C6/T2) nicht als geschlossen darstellen. Die Guards stehen im
  jeweiligen Ledger der Runde.
- **Gesamtbild zuerst:** vor inhaltlicher Arbeit `wiki/Gesamtbild.md` lesen (Mindmap, Thesen T1–T15, Dokumentkarte) und jede Einzelfrage dort einordnen.
- **Vorwissen-Pflicht:** vor jeder neuen Hypothese das Repo nach Vorbefunden durchsuchen: `notes/research/predictions/`, die Notizen und Skripte unter `notes/research/v4_10_0_*/`, `analysis/OP5_*`. Die Fundstellen kommen in einen Abschnitt „Vorwissen geprüft“ der Vorab-Notiz. Für OP5 gilt der Abschnitt „Bereits beantwortet“ in `notes/anleitungen/op5-vergleichsmodell-rechnen.md`.
- **Suchrichtung prüfen:** Bei Wiederaufnahme, vor einem größeren Rechenlauf und nach zwei Varianten mit derselben offenen Voraussetzung prüfen, ob eine Rückwärtssuche günstiger ist. Ziel und notwendige Bedingungen festhalten, daraus Kandidaten erzeugen oder ausschließen und vorhandene QAM-Regeln, Prämissen und Belege abgleichen. Erst danach weitere Kandidaten simulieren. Fehlt einer Modellroute eine native Operation, diese Lücke direkt untersuchen und Modelloptimierung nur bei einer konkreten offenen Modellfrage fortsetzen.
- **Nicht blind = offen sagen:** Steht das Ergebnis vor der Rechnung analytisch fest, wird es als Erkundung oder ausdrücklich „nicht blind“ geführt, nicht als blinder Test. Nachträglich Gefundenes wird als nachträglich markiert.
- **Zurückgestellte Ideen:** `notes/research/v4_10_0_w1/Zurueckgestellte_Ideen.md` führt Ideen des Autors mit Auslösern (I1–I6). Beim Start und immer, wenn ein Ansatz scheitert, die Auslöser prüfen; trifft einer zu, die Idee dem Autor als möglichen Ausweg vorschlagen.
- **Stand der letzten Sitzung:** Im lokalen Ordner des Autors ist `llm/Uebergabe.md` der Einstiegspunkt (Stand, offene PRs, zuletzt vergebene H-Nummer, nächster Schritt). Auf GitHub: jüngste Runde unter `notes/research/`, offene PRs, Actions-Läufe.
- **Parallel rechnen:** große Rangrechnungen über `.github/workflows/op5-parallel.yml`, ein Job je Parameter (Einzelheiten in der OP5-Anleitung).
- **Frames:** Konvention F (M, T, P) einhalten; Größen verschiedener Frames erst nach einer erklärten Abbildung vergleichen. Tachyon-Abbildung (z ↦ iz) und Zeitumkehr (z ↦ z̄) nicht verwechseln (r51, r81).
- **Namen der Frames und Sektoren** (Entscheidung des Autors vom 26.11.2026, Runde v4.10.0-r69): In neuen Texten heißen die Frames
  R **Ruheframe** (rest frame; bisher Referenz-/Bezugsframe), M **Materie-Frame**, T **Dual-Frame** (dual frame; bisher Tachyon-Frame) und
  P **Lichtpunkt** (light point; bisher Photon-Eigenframe). Die zwei Lepton-Sektoren heißen **Re-Sektor** (neutrale Leptonen, c = 0) und
  **Im-Sektor** (geladene Leptonen, c = 1), nur für Leptonen und als Lesart unter H99; Quarks behalten Up- und Down-Sektor. Beim ersten
  Auftreten den alten Namen in Klammern dazuschreiben. Bestehende Runden und veröffentlichte Fassungen nicht umbenennen. „Bosonisch/fermionisch“
  und „Licht-Frame“ nicht als Namen für Frames oder Sektoren verwenden.

## Arbeitsweise des Autors (gilt für jedes Modell, auch lokal mit ChatGPT/Codex)
- **Sprache:** Mit dem Autor auf Deutsch kommunizieren.
- **Nummern:** Nächste freie H- und k-Nummer vor der Vergabe gegen `origin/main` prüfen (`git grep -n "H2[0-9][0-9]"`, Ordnernamen unter
  `notes/research/`); parallele Sitzungen vergeben ebenfalls Nummern. Stand 27.11.2026: nächste freie H212, k425.
- **Rechnung und Gegenprobe:** Hauptrechnung in Python (Skript `kNNN_*.py`, Ausgabe `kNNN_out.txt`), unabhängige Gegenprobe in
  Wolfram Language (`kNNNb_gegenprobe.wl`, Ausgabe `kNNNb_out.txt`); Nachträge als `kNNNc_*`. Wolfram-Fallstrick: `N` vor `Sort`.
- **Hergeleitet vs. angepasst:** In jeder Ergebnis-Notiz offen trennen, was hergeleitet, was gesetzt/angepasst und was nachträglich
  gefunden ist. Urteile: trägt / trägt teilweise / widerlegt.
- **Wenn eine Vermutung nicht trägt:** zuerst die Eingaben einzeln mit Stichproben durchgehen, dann variieren (stochastische Suche);
  für jeden Sektor einzeln die nötige Konfiguration suchen und vergleichen, was gesetzt sein muss (HS-Stufe beachten).
- **Vor „von Daten disfavorisiert“:** prüfen, ob die Vorhersage in den Materie-Frame übertragen ist (für Mischung Maske mit
  ε = artanh β_sym, H45).
- **Offene Vorzeichen** sollen aus der finalen Feldgleichung folgen, nicht gesetzt werden.
- **Laufend pushen:** Änderungen während der Arbeit regelmäßig committen und pushen, nicht erst am Ende; Zwischenergebnisse laufender
  Rechnungen sofort melden.
- **Zenodo:** Nur `deposition_id` verwenden, nie `new_version_of`; jeder Zenodo-Schritt und jede neue öffentliche Version nur mit
  Freigabe des Autors; nach jedem Upload/Publish die Vorschau prüfen.
- **Wiki:** Absätze in `wiki/Offene-Probleme.md` sind mehrzeilig; nie „nach der ersten Zeile“ einfügen, sondern nach dem ganzen Absatz.
- **Ordner für neue Runden:** `notes/research/v4_10_0_rNN/` gehört zur alten v4.9.0-Serie. Die v4.10.0-Runden r01–r86 haben eigene
  Ordner `notes/research/v4_10_0_rNN_<thema>/` und stehen in `v4100-post-release-layers.tex`. Neue Runden (ab v5-r01, Entscheidung des Autors
  vom 30.11.2026) bekommen `notes/research/v5_rNN_<thema>/`; der Text kommt nach `sources/research/parts/v5-research-layers.tex`.
- **Modellwahl:** Offene, schwere Herleitungen und lange Argumentketten mit dem stärksten verfügbaren Modell; klar umrissene Tests,
  Rechnungen und PRs mit einem starken Standardmodell; Routine (Branches, Wiki, Formatierung) mit einem kleineren Modell. Bei einer
  neuen Aufgabe von sich aus ein passendes Modell vorschlagen.
- **Keine privaten Daten** (E-Mail-Adressen, Zugangsdaten) in Dateien, Commits oder Anfragen an externe Dienste.

## Lokale Arbeitskopie des Autors
Die Monolith-Fassung und die vollständige Rundentabelle liegen im lokalen Ordner des Autors. Dessen `AGENTS.md` ist die
ausführliche Fassung dieser Datei. Der aktuelle Forschungsstand für Leser steht im Wiki unter „Forschungsstand“ und
„Hinweise für LLMs“.
