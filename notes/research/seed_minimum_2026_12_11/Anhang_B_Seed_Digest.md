# Seed-Digest (Bestandsaufnahme, nur lesend; Stand Repo 11.12.2026)

Quellen: `notes/research/Seed_Liste.md` (SL, 260 Zeilen; letzter Eintrag 08.12.2026, "Punkt 93"; seither nicht geändert, laut llm/Uebergabe.md "Seed_Liste.md nicht geändert" bis H563), `wiki/Offene-Probleme.md` (OP), `wiki/Forschungsstand.md` (FS), `llm/Uebergabe.md` (UE, Abschnitte ab 05.12.2026 = Zeilen 1–1446), dazu Hilfsquellen `qam/recipes/data/register_v5_13_0.json`, `notes/research/v5_r78_vorhersage_register_v5_13_0/register_v5_13_0.md`, `qam/boot/boot_report_v4.md` (Prämissen je Register-Zeile, Stand Register v5.7.0). Urteilskürzel: tt = "trägt teilweise". Zeilenangaben "SL:n" = Zeile in Seed_Liste.md. Kein eigenes Physik-Urteil; Zitate knapp.

Aktueller Stand (SL:9): **6 Zahlen (Z1 β_sym, Z2 K, Z3 φ, Z4 λ, Z6 m_τ, Z7 Δm²₃₁), 1 Bit (B4), 8 Setzungen (S1, S2, S3, S4, S6, S8, S10, S11)**. Regel (SL:3–5): "Ein Eintrag fällt nur weg, wenn er aus den übrigen hergeleitet ist (Test mit Vorab-Notiz, Urteil „trägt“). Umbenennen oder Verschieben einer Setzung senkt die Zahl nicht."

Hinweis zu Namenskollisionen (wichtig beim Zählen):
- **„C1“ hat zwei Bedeutungen**: (a) in S2 = „nur die zwei Moden größter G-Ladung zählen“ (H364, H474–H476, H481–H483); (b) in B2/B4-Kontext = „Lesart C1“: Re-Sektor liest Strom-, Im-Sektor Feldebene bzw. „Re-Felder mit halber Phase, Ströme als Kommutatoren“ (H432–H435, H449, H452, H506).
- **„S1“ hat zwei Bedeutungen**: Seed-S1 = Frame-Gleichberechtigung (Tausch J_B); in Register/Boot-Report und im alten S9 = „Setzung S1 (H125): CP aus der Familienstruktur in beiden Sektoren, J_CKM > 0 ⇔ sin δ_PMNS < 0“.
- „SÂ“ = S4 (Lage „keine Gerade“); „Z5/H263“ in älteren Einträgen = heute B4 (t = 0).
- Die Tabelle „Gestrichene Einträge“ (SL:94–98) führt nur B3; B1, B2, S5, S7, S9 stehen mit „entfallen“ in den Haupttabellen, Z5 als „zu den Bits verschoben“.

---------------------------------------------------------------------------------------------------

## 1. Aktive Einträge

### Z1 β_sym = 0,5494056 (SL:15)
- **Wortlaut heute:** gesetzt über das Zählpostulat (S2); Z1 = β_sym aus γ_L = γ_M/γ_T, γ_M = Zählpunkt der S2-Leiter (Summe = 1), γ_T = eingefrorener Zustand derselben Leiter (nur Grundstufe j = ½, Restentropie je Fläche 2 ln 2/√3, γ_T = ln 2/(π√3)); "gesetzt bleibt, dass der Nenner den eingefrorenen Zustand liest (Zuordnung zu T ohne Grund: im Register ist R der eingefrorene Frame, T zählt wie M)"; rückwärts aus m_W +0,13 σ.
- **Tests (Urteil · Rest):**
  - H355, H356, H360–H364 (tt): Casimir-Fläche = Betrag von ½+(j+½)J; Leiter/Fläche = Laplace-Moden der Hopf-S³; gesetzt bleiben Modenbild, Gewicht 2, "Wahl ohne Krümmungsterm", C1 (nur zwei Moden), C2 (Fläche = Casimir) (SL:55–71).
  - H358 widerlegt; H365/H366 (Portabstand legt Einheit nicht fest; "S2 und Z1 bleiben gesetzt", SL:73).
  - H367–H372 (tt, teils nur umbenannt): Casimir k(k+2) = Austausch BB† des Feldkerns; p₈²=1 ⇔ "Kern als Feld 2. Ordnung / Abzug 5/4" (umbenannt); Setzung heißt "Tiefe = ln r"/"Tiefen-Erzeuger = D".
  - H373 widerlegt: "Kein einzelnes c gibt β im Korridor; ½ ln 3 braucht beide Zählungen zugleich". H374–H376 (tt): Wandbild für ½ ln 3 bräuchte glatte statt Casimir-Fläche und zwei neue Einträge (+2). H377 widerlegt: "β = η bleibt gesetzt".
  - H485–H490 (tt, Alternativlesart ½ ln 3, nicht blind): gesetzt bleiben Bezug, Normierung, "Summe = 1", einseitige Rate statt Casimir, β = Tiefe, Spiegel-Lesart D1, Wahl von J_B; "Register bleibt beim Zählpostulat".
  - H491–H494 (tt): nur m_W trennt (4,3 MeV, 0,55σ); keine der 5 Ergänzungen von ½ ln 3 erfüllt B1–B4; H102-Selbstbezug ohne Herleitung.
  - H518, H520, H521, H522, H523, H525 widerlegt (zweite Zählung über dritten Frame, Immirzi/Lorentz allgemein, senkrechte Boosts, T-Temperatur, μ = ¾, de-Sitter-Augenblick). H519 widerlegt/nur Umbenennung (γ_T = Restentropie der S2-Leiter; Zuordnung zu T folgt nicht). H528 tt (Auftauen der Leiter; Nenner = "Anfangszustand beim kleinsten Horizont", Umbenennung).
  - Entscheidung des Autors 07.12. (SL:245): Wortlaut Z1 umgeschrieben (T-Regel → eingefrorener Zustand der S2-Leiter); "Zuordnung des eingefrorenen Zustands zum Nenner bleibt gesetzt".
- **Gleichwertigkeiten/Abhängigkeiten:** "Z1 hängt an S2" (SL:15); H520: "γ_DL/γ_ABCK = cosh 2η_sym bleibt Setzung für dieses eine Paar (Z1, S2)"; H373: ½ ln 3 braucht Casimir- und glatte Zählung zugleich; H415: S2 und S10 nur bei m = 0 verträglich (Bestand nutzt β_sym).
- **Kleinste Restform:** "gesetzt bleibt, dass der Nenner den eingefrorenen Zustand liest" (+ S2 selbst).

### Z2 K = ⅔ (SL:16)
- **Wortlaut heute:** gesetzt; unter dem Tausch als Lesart fest (H317, H322); rückwärts −0,43 σ. Seit H386 nicht mehr angepasst: "Z2 = S1 auf dem Kern + Vorzeichen β > 0 des C-Quadrats im Kernpotential (gesetzt)".
- **Tests:** H379 (tt), H380 (tt), H384 (tt), H385 (widerlegt), H386 (tt), H387 (tt), H388 (tt), H389 (tt), H390 (widerlegt), H391 (tt), H392 (Erkundung), H395/H397 (tt, berührend), H398 (widerlegt, berührend), H416 (widerlegt), H417 (Beobachtung: "D4-invariant + stationär" ⇒ nur 45°, Umbenennung), H471 (Darstellung trägt, Herleitung widerlegt), H472 (tt), H478 (widerlegt), H479 (tt), H484 (tt), H495 (widerlegt), H496 (tt), H497 (widerlegt als Begründung für volle Matrix), H498/H499 (tt), H547 (nur umbenannt). Strang von Marc angehalten 03.12.2026 (Runde v5-r10).
- **Gleichwertigkeiten (wörtlich):** H379 "Z2 und Z4 haben denselben Wert aus dem ebenen Rahmen … K = λ ist gleichbedeutend mit θ = 45°, also Z2 selbst"; H380 "Z2 gleichbedeutend mit ‚Kern fair unter der Zeitumkehr C‘ … erzwingen kann das nur eine zweite Zeitumkehr 45° gegen C (= T1)"; H384 "Kopplungsvektor des W-Vermittlers hat dieselbe Form … die Übertragung Kern → Triade ist gesetzt"; H385 "Z2 und der W-Vektor bleiben zwei getrennte Wahlen gleicher Form"; H386 "J_B = L8·C … Z2 = S1 auf dem Kern + Vorzeichen β > 0"; H387 "β > 0 gleichwertig mit ‚Heisenberg-Kompensator im J_B-Kanal, λ_H > 0‘, dazu Beschränktheit α₀ > g"; Weggabel J_B vs L8⁻¹R8 offen (H388/H389); H390 "Z2 über den Kompensator ⇔ Kernphase ohne stetige Symmetrie"; H471 "K = ⅔ ⇔ √m-Vektor lichtartig in der Ebene (1, J) von S2"; H472 "Kern selbstdual unter der Viertelphase (w = 1) ⇔ 45°"; H478 "45° ⇔ fair unter C ⇔ K = ⅔ ⇔ fest unter der Viertelphase ⇔ Kanal J_B; kürzeste Fassung: S1 gilt für den Zustand"; H479 "in der Spiegel-Lesart Z2 gleichwertig mit ‚Kern-Zustand ist reine Seite e± der Wand‘; ‚Kern ruht an der Wand‘ gleichwertig mit Z2 und u² = 0 zusammen"; H484 "Z2 und C1 sind dieselbe Bedingung (lichtartig für die Form der Kern-Ebene) in zwei Lesarten … folgt keiner aus dem anderen"; H497 "Ohne Phase ist Z2 in ‚Kernzustand J_B-fest‘ (S1/T1) enthalten, mit freier Phase ist die Kernbedingung leer"; H547 "Kernstrahl eindeutig unter der Monodromie = Kern fest unter J_B (T1, Z2)" (nur umbenannt); H416 "Alternativen sind Bilder unter einer Symmetrie des Bestands (C bzw. J_B)".
- **Zusatz (H495–H499, Sache des Autors):** Z2 und Z3 sind an der ungestörten Form definiert; "Lesart: Z2/Z3 gelten für die volle Matrix" = "Umdeutung von Z2"; im vollen Fit ρ = 0,9993, K = ⅔ − 4,66·10⁻⁴; "ob K = ⅔ im vollen Modell Folge oder Fit ist, ist offen" (SL:213–217, OP:181–183, UE:1315/1321).
- **Kleinste Restform:** "S1 auf dem Kern + Vorzeichen β > 0 (gesetzt)" (H386); H387: Vorzeichen = Kanal des Kompensators + λ_H > 0 + α₀ > g (Bestand legt nichts davon fest).

### Z3 φ = 0,0395773 (SL:17)
- Reine Messzahl; kein Ziel. Tests nur ohne Treffer (Katalog: H224–H226, H228–H236, H279 u. a., ~20). H494 (tt): "Z3 (φ) bleibt Messzahl"; H495/H496: "Z2 und Z3 an der ungestörten Form definiert". Abhängigkeit: B3-Streichung nutzte Z3 (Größenordnung, H357); Wert "φ aus m_e/m_μ bei K = ⅔" (H347).
- **Restform:** reine Messzahl.

### Z4 λ = ⅔ (SL:18)
- **Wortlaut:** gesetzt (H261); rückwärts +0,74 σ; "Wert = Kehrwert der Rahmenkonstante, gesetzt ist die Anteils-Lesart (H379)".
- **Tests:** H252–H261 (Katalog: tt…, H261 trägt), H379 (tt: "die Anteils-Lesart selbst wird nicht geprüft"), H451 (trägt: Versatz-Lesart folgt aus Z4 + S3 → B1 gestrichen), H500 ("Linearität gesetzt").
- **Gleichwertigkeiten:** "gleicher Wert wie Z2 aus dem ebenen Rahmen, K = λ ⇔ θ = 45°" (H379: λ = d/N, K = 1/(N cos²θ)).
- **Restform:** "die Anteils-Lesart" (Massen sehen Überlapp o_k, Ströme den Anteil c_k = ⅔ o_k; Asymmetrie nicht hergeleitet, H261).

### Z6 m_τ (SL:20), Z7 Δm²₃₁ (SL:21)
- Reine Messzahlen; keine direkten Tests (Katalog: H221, H227, H283 widerlegt, H350/H351 ohne Ergebnis). Restform: Messzahl.

### B4 Zuordnung Generation → Kopie, t ∈ ℤ₃ (bisher Z5, a₀ = 30°) (SL:29)
- **Wortlaut:** gesetzt, diskrete Wahl aus 3 (Autor 05.12. nach H454): a₀ ∈ {30°, 150°, 270°}; nur t = 0 im Datenfenster; keine Mischung äquivariant (0 von 66); "Informationsgehalt log₂3 ≈ 1,58 Bit"; umfasst auch die **relative Orientierung** Re gegen Im und "ein g" (H460/H461).
- **Tests:** H452 (widerlegt nach Wortlaut K4: C1-Ebene folgt aus Prüfgleichung + S3 + H264; Klasse j legt Z5/H263 fest), H453 (widerlegt: ohne Z5 legt H264 j nicht fest, "0 von 9"), H454 (tt: keine stetige Zahl → Bit), H455 (widerlegt: kein Sektor-Transport legt t fest), H456 (widerlegt: S8 mit einem i gibt Ablesung), H457 (widerlegt: "B4 ist eine echte Setzung"), H458 (tt: Feld-Lesart t = 2 ≥ 7,5σ daneben; "t = 0, rückwärts bestimmt"), H459 (tt: Bahn-Ausschluss von g⁻¹ ruht auf Hand von G im ψ-Faktor und B4), H460 (widerlegt: Drehrichtung ψ = Orientierung), H461 (tt: relative Orientierung +1 ⇔ beide Sektoren benutzen denselben Schritt g), H462–H465, H467 (widerlegt), H466 (widerlegt: "relatives S₃-Element der Zuordnung, 6 Alternativen"), H470 (S11-Zweig nicht in B4), H477 (B4 unberührt), H546 (tt, Wand-Bit H540 ≟ „ein g“).
- **Abhängigkeiten:** "Streichungen von B1 und B2 hängen an t = 0 (in älteren Einträgen ‚Z5/H263‘)"; H453 "Streichung von B2 hängt ausdrücklich an Z5 (Seed-Eintrag)"; H459 "B2-Streichung ruht auf Hand von G und B4"; S9-Streichung: "δ_CP-Vorzeichen folgt aus S6, S8 und B4" (H468); H457 "t = 0 braucht drei Übertragungen aus dem Im-Sektor (W1, W2, W4), die zusammen Z5/H263 zurückgeben".
- **Restform:** "B4 = Wahl eines relativen S₃-Elements" (H467), echte Setzung.

### S1 Frame-Gleichberechtigung (Tausch J) (SL:35) — Postulat
- Keine eigenen Tests in der Statuszeile. Vorkommen: H386 (Z2 = S1 auf dem Kern + β > 0), H474 ("J_B (kehrt G um) gibt die zweite Mode"), H478 ("kürzeste Fassung: S1 gilt für den Zustand"), H488 (Kanal J_B), H490 ("S2 liest sich als ‚S6 und S1 an einer Einbahn-Wand‘"). Abhängigkeiten: Z2, S2 (Gewicht 2), Wand/Kanal J_B.
- **Restform:** Postulat.

### S2 Zählregel (Gewicht 2 je Spin, Casimir-Fläche, alle Spins) (SL:36) — Postulat
- **Tests:** H316, H355; H360 (Casimir = Betrag von ½+(j+½)J), H361 (Turm trägt Spins nur bis 3), H362–H364 (Modenbild; C1, C2), H367, H368–H372 (p₈², Tiefe = ln r), H373 (widerlegt), H415 (widerlegt: S10/S2 nur bei m = 0 verträglich), H471 (Herleitung widerlegt, Darstellung trägt: Gewicht w = 0 der Kern-Moden), H472 (tt: w ↦ 2−w = Viertelphase), H474 (tt: **"die Zahl 2 in C1 ist hergeleitet"** – harmonische Moden z^k, z̄^k des 2-dim. Kerns; S6 wählt eine, J_B aus S1 die zweite; gesetzt bleibt "M zählt nur den Kern"), H475 (widerlegt: keine Symmetrie/Grundzustandsregel wählt Kern-Moden; C1 = "nur größte G-Ladung je Grad"), H476 (widerlegt: Seite (1+J)/2 des Lichtrands bleibt gesetzt), H480 (tt), H481 (widerlegt; C1 = "nur Enden m = ±j"), H482 (tt: "C1 samt Gewicht 2 folgt aus ‚M zählt an der lichtartigen Wand‘"), H483 (tt), H473 (widerlegt: d = 4 nicht aus der Zeit), H528 (tt), H518–H525 (Z1-Seite).
- **Gleichwertigkeiten/Abhängigkeiten:** H482 "C1 (S2) und u² = 0 sind eine Aussage; über H479 hängt unter der Spiegel-Lesart auch Z2 daran (Vorbehalt: C1 braucht die Drehung als Uhr, Z2 die Spiegel-Lesart)"; H484 "Z2 und C1 dieselbe Bedingung"; H490 "S2 liest sich als S6 und S1 an einer Einbahn-Wand; gesetzt bleiben Bezug, Wahl von J_B, Normierung, β = Tiefe"; H415 S2 ⊥ S10; H478 "C1 folgt nicht aus dem 45°-Strahl (0° leistet dasselbe)".
- **Restform:** "M zählt nur den Kern" + Seite (1+J)/2 + Casimir-Fläche (C2) + "Wahl ohne Krümmungsterm" + Tiefe = ln r (H362, H370, H474, H476).

### S3 Bäume π/6 und π/12 mit gemeinsamem Versatz (SL:37)
- **Tests:** H173, H273; H357 (B3 fällt: nutzt S3); H413 (widerlegt: S11 folgt nicht aus S3); H417 (tt: Baumzuordnung nur anthropisch ausgewählt, äußere Zahl m_n−m_p); H421 (tt: Wort (U₀U₁)U₂ trägt 45° am Im-Baum π/12), H422 (tt: "Klammerungs-Bit" verbleibt), H423, H424 (widerlegt: Bit hängt nicht an Hand von G), H425 (tt: Bit ⇔ sign(c) mit Lesart „Ankunft“), H426 (tt: Bit ⇔ Vorzeichen des Im-Baums bezüglich I = sign(c)·R(e₈); "sign(c) fällt heraus, das Bit bleibt gesetzt"), H427 (widerlegt: Baum legt δ_e fest, nicht Vorzeichen δ_CP), H429 (tt) / H430 (**trägt**: Z₃-Klasse von δ_e / Versatz j = k+1 hergeleitet aus Wörterbuch T↔g, Bahn τ = ψ∘g, S8).
- **Gleichwertigkeiten:** H422 "Im-Baumwert ⇔ K = ⅔ + Massenordnung (Kopien-Lesart) + Klammerungs-Bit"; H425 "Klammerungs-Bit ⇔ sign(c) (Lesart ‚Ankunft‘ = Lesart (a) aus H325)"; H426 "Vorzeichen des Im-Baums ⇔ Klammerungs-Bit"; H421 "Wahl der Startgeneration ⇔ Wahl des Baums (S3)" (Umbenennung).
- **Restform:** S3 enthält mehrere diskrete Wahlen unter einer Nummer: Baumzuordnung, Im-/Re-Versatzvorzeichen (H417 D2/D3/D4), Klammerungs-Bit (H422). Gesetzt: "das Bit bleibt gesetzt" (H424, H426).

### S4 Lage „keine Gerade“ ⇔ SÂ (SL:38)
- **Tests:** H295; H298 (nicht blind, gegen Daten); H416 (widerlegt: nur Abschluss F1 wählt, aber (G) gegen die Daten); H418 (tt: ⇔ "vierte Komplement-Richtung n₃ = (n₀n₁)n₂ existiert, Assoziator ≠ 0", Umbenennung); H419 (widerlegt: Lage und Vorzeichen von δ getrennte Bits); H423 (tt: "generationsblinde Ladung" wählt n₃ = ±e₇ in (N), nicht als Setzung übernommen); H446 (tt: B2 hängt nicht an S4); H511 (widerlegt: ℓ legt Lage nicht fest, "S4 bleibt"); H378 (S11 ≠ S4, Lage kürzt sich aus Sektorvergleich). Strang von Marc angehalten (30.11., Katalog).
- **Restform:** Lage (N) statt (G) bzw. n₃ existiert.

### S6 c ≠ 0, Zeit = Fluss von c·G; positive Frequenz legt i = sign(c)·R(e₈) fest (SL:40)
- **Tests:** H343, H404 (trägt: S7 folgt aus S6; Axiom Spektralbedingung); H401/H403 (L-Ablesung läuft gegen Uhr, Spannung zu S6); H409/H410 (Achse e₈ und Typ L unter S6 hergeleitet); H425 (sign(c) wird unter Kopien-Lesart sichtbar), H426 (sign(c) unter der Kette Konvention, exakte Symmetrie (c,δ)↦(−c,−δ)); H434 (S6 + gemeinsame Hand +G schließen exakten B2-Partner aus); H465 (S6 nur Ein-Teilchen-Raum); H485 (tt: Spiegel-Lesart = „abklingend“, keine Abkling-Regel im Bestand); H489 (S6 steht nur für Zustände); H490.
- **Abhängigkeiten:** S7 gefallen an S6; B2/S9 gefallen an S6 + S8 + B4; Wand/S2-Gewicht 2 (H474, "S6 wählt eine Mode").
- **Restform:** c ≠ 0 und Fluss von cG als Zeit; Spektralbedingung der QM zählt als Axiom (H404-Voraussetzung).

### S8 ℂ-lineares Wörterbuch (SL:42)
- **Tests:** H295, H342; H407 (widerlegt: "keine Bestandsladung bindet das äußere i an G auf den Sektoren der Felder"); H401 (S8 wählt nicht zwischen L und R); H455/H456 (S8 als fester Wert vs. Ablesung; "t hängt an zwei offenen Lesarten im Re-Sektor"); H457. Nächster Kandidat laut v5-r12: "Brücke Q = ½ − (i/3)G … als Angriff auf S8" → H407 widerlegt.
- **Abhängigkeiten:** B2-/S9-Streichung (S6, S8, B4); H430 (Z₃-Klasse nutzt S8).
- **Restform:** ℂ-lineares Wörterbuch.

### S10 Strom c·z bleibt beim Spalten (HC) im Mittel erhalten (SL:44)
- **Tests:** H359 (tt: neu gefasst; Feldgleichung liefert sie nicht, 128 Erhaltungssätze), H415 (widerlegt: "S10 und S2 nur bei m = 0 verträglich … keine folgt aus der anderen; der Faktor 2 je Spin kommt aus den zwei Schritten der Feldgleichung, nicht aus S10"), H416 (Dämpfung aus S10 wählt nichts), H440 (HC-Austausch). Katalog V4: faire Kette (glatte Zählregel) vs. stromerhaltende Kette "beide zugleich nur bei z = 0".
- **Restform:** Stromerhaltung beim Spalten (daraus Gewichte (1±mz)/2, Born, "wie die Tiefe").

### S11 N̂ reell aus den Brannen-Wurzeln gebaut (SL:45)
- **Tests:** H173; H357 (nachgetragen); H378 (tt: S11 ≠ S4; "gleiche Orientierung der Flavor-Algebra" wählt Re-Zweig); H413 (widerlegt: folgt nicht aus S3, zwei Rollen); H414 (widerlegt: keine antilineare Symmetrie gibt G = ±1; "gleichwertig mit Träger s aus k262"); H416; H417 (D4 = H245); H470 (widerlegt: Zweig-Rolle ≠ σ_rel aus B4); H503 (Neutrino-Setzungen legen χ = 0 nur im Strom-Rahmen fest); H509 (reelle Amplituden ⇒ Strom null).
- **Gleichwertigkeiten:** "zwei Rollen: Zweig (⇔ σ_Re = σ_Im) und reelle Form (⇔ CP-Bedingung G = 1, wirkt auf θ₁₃, θ₂₃, δ_CP)" (H413); "S3 und S11 hängen am selben Punkt" (Katalog, H357: Re-Baum π/6 liegt auf dem Rand b = 0); H245: S11 + S3 legen Zweig π/6 − φ fest.
- **Restform:** N̂ reell (Träger s).

---------------------------------------------------------------------------------------------------

## 2. Gestrichene Einträge

| Eintrag | gefallen durch | woran die Streichung hängt |
|---|---|---|
| B3 Ordnung der Neutrinomassen | H357 (trägt), 02.12.2026 | "normale Ordnung folgt aus Z2, Z3 (Größenordnung), S3 und dem Bau von N̂" (S11 im selben Schritt nachgetragen: "keine neue Setzung, sie fehlte in der ersten Fassung") |
| S7 positive Frequenz | H404 (trägt), 03.12. | S6 (c ≠ 0, Fluss von cG): I = sign(c)·R(e₈) eindeutig; Voraussetzung: "Spektralbedingung der Quantenmechanik zählt als Axiom, nicht als Eintrag; sonst wäre S7 nur umbenannt" |
| S5 Hand von G = Hand von D_θ | H405 (tt, neu gefasst), H406 (trägt), 03.12. | G = Erzeuger von D_θ (H345), absolute Hand Konvention (H405); Voraussetzung: "Abgrenzung: eine relative Hand, die kein Ergebnis benutzt, ist kein Eintrag; wer sie trotzdem zählt, kommt auf trägt teilweise und die Zahl bleibt 10" (H406); Berichtigung zu H406 in H407 (Q(e₇) = ½ + (i/3)G₈) |
| B2 Zweig (s_b, a → 180°−a; Vorzeichen δ_CP) | Autor 05.12. nach H449 (H449 = tt) | S6, S8, Z5/H263 (= B4, t = 0), **Prüfgleichung im Re-Sektor** und **Lesart C1** (beide "als Bestand gezählt", keine neue Zahl); H453: "hängt ausdrücklich an Z5"; H459–H461: "ruht auf der Hand von G und B4 einschließlich ‚ein g‘"; Partner brauche −G oder andere Kopie-Kante-Zuordnung |
| B1 Ebene | Autor 05.12. nach H450 (tt)/H451 (trägt, nicht blind) | Doppelzählung zu Z5: Ebene folgt aus Z5 (Wörterbuch H263, Kopien-Kopplung H258), Z4 (Anteils-Lesart) und S3 (Baum ungestört); "‚Ebene aus‘ braucht K₂ aus der Massenerhaltung (H206) und ist mit Z5 unverträglich" |
| S9 (S1 aus H125, J_CKM > 0 ⇔ sin δ_PMNS < 0) | Autor 05.12. nach H468 (tt)/H469 (widerlegt) | Doppelzählung zu B4 seit B2-Streichung: sin δ_CP (−0,97989) folgt im vollen Modell aus S6, S8, B4; bleibt als "Brückenaussage zur Quarkseite" (J_CKM > 0, nicht blind); Vermerk: die abgelöste Ein-Feld-Zeile H176 bleibt ohne S9 vorzeichenoffen |
| Z5 a₀ = 30° → B4 | Autor 05.12. nach H454 (tt) | nur verschoben/umgewidmet (keine stetige Zahl; ℤ₃); Zahl der Einträge gleich: "6 Zahlen, 1 Bit, 9 Setzungen" |

Abhängigkeitskette der Streichungen: B1, B2 (und damit S9) → B4 (t = 0) bzw. Z5/H263; B2 zusätzlich → S6, S8, "Prüfgleichung + Lesart C1". Ergo "Streichungen von B1 und B2 hängen an t = 0" (SL:29). B3 → Z2, Z3, S3, S11. S7 → S6. S5 → Konvention + Abgrenzung.

---------------------------------------------------------------------------------------------------

## 3. Gesetztes/Lesart/Wahl ohne eigenen Seed-Eintrag

Spalte "Register": ob eine Zeile des Vorhersage-Registers v5.13.0 davon abhängt (R = ja laut Register/Boot-Report; E = nur Erkundung/Alternativlesart; ? = unklar). Boot-Report-Prämissen beziehen sich auf Register-Stand v5.7.0; Zeilen/Prämissen im Register v5.13.0 sind laut Register-JSON unverändert (alle 27 Zeilen identisch).

| # | Was ist gesetzt / als Lesart geführt | H | Fundstelle | Register |
|---|---|---|---|---|
| 1 | **„Nur Ströme“** (Kopplung der Kopien nur über Ströme/G_anti; "Wahl aus drei", log₂3 ≈ 1,58 Bit, bzw. zwei benannte Wahlen: Darstellung S/T und relative Lage der Sektoren) | H246, H258; H500–H511 | SL:217–229 (z. B. H501 SL:218, H503 SL:220, H504 SL:221, Nachtrag SL:229); OP:167, 171, 221, 223; FS:41, 44, 284, 288; UE:1202, 1252, 1259, 1265, 1279, 1285 | R: Boot-Prämisse `z3-charged-perturbation` (H246) in allen Full-Modell-Zeilen (Full-s12, -s23, -s13, -delta) |
| 2 | **Wörterbuch H263** (Kopie k ↔ Kante gegenüber Ort k) und **„Kopie = Generation“** (H264) | H263, H264, H265 | SL:229 ("H263 selbst bleibt gesetzt"); SL:221–222; B1/B2/B4-Text | R: `copy-edge-dictionary`, `copy-generation`, `node-copy-rule`, `N-hat-placement`, `delta-e-positive` (Full-Zeilen); teilweise in B4 enthalten |
| 3 | **Lesart C1** (Re liest Strom-, Im Feldebene; "Re-Felder mit halber Phase, Ströme als Kommutatoren") und **Prüfgleichung** (H264-Vorzeichen im Re-Sektor) | H432–H435, H446–H452, H506 | SL:163 ("beide Lesarten sind keine neuen Zahlen und werden als Bestand gezählt"), SL:167, SL:223 ("Lesart C1 folgt nicht aus [der Feldgleichung] und bleibt Lesart ohne eigenen Eintrag"); FS:258, 276 | R indirekt: Zeile Full-delta (Vorzeichen δ_CP "derived under S6, S8, B4"); B2-Streichung hängt daran |
| 4 | **Einbettung E2** der Sektoren in die Wandalgebra (16 Einbettungen); Lesart „Umkehr der Faktor-Reihenfolge“ vs. Automorphismus; Paarung der Werte | H281, H546, H557 | UE:102–108 (H546), UE:57 (H557); OP:1584; FS:50, 56 | E (Wand-Bit H540 = „ein g“ nur unter diesen gesetzten Lesarten) |
| 5 | **Kompensator-Kanal** (J_B vs. L8⁻¹R8), λ_H > 0, Beschränktheit α₀ > g (Vorzeichen β > 0 von Z2) | H387–H391 | SL:16 (in Z2 enthalten), SL:92, 99–103, 104 ("Offenes Bit unter Z2: Vorzeichen β ⇔ Kanal des Kompensators ⇔ keine stetige Symmetrie der Kernphase") | R indirekt über Z2/K=⅔ (Koide H227) |
| 6 | **Zuordnung Kern → Triade, W-Vermittler-Setzungen** (ε, χ/g, N = 4, D4→S₄, „L statt R“, Lesart (I)/(II)) | H382–H403 | SL:104–116 ("die W-Setzungen stehen außerhalb der Zählung"); UE:1968 ff., FS:802 ("W-Setzungen stehen außerhalb der Zählung") | E (laut H403 "außerhalb der W-Kette hängt kein Ergebnis an W"); Strang angehalten |
| 7 | **Wand-Setzungen**: u² = 0 ("ruhender Strahl der Wand", kein Seed-Eintrag), Tiefe = β (Alternativlesart ½ ln 3), „Einbahn“, Spiegel-Lesart D1, Wahl von J_B, Normierung, "Summe = 1", einseitige Rate | H374–H377, H478–H490, H492–H493 | SL:81, 195–207 ("u² = 0 bleibt außerhalb der Liste" H479); OP:147 ("kein Seed-Eintrag"); FS:35, 334 | E (½ ln 3 = Alternativlesart; "Register bleibt beim Zählpostulat") |
| 8 | **Restannahmen der Wandkette** (nach H552): Verzweigungs-Lesart (Tiefenrate 2), „eine Rate“ bzw. Ringrate 2 und Meridianrate K⊥ ∈ {1, 2}, Tiefe ½ ln 3 mit u² = 0, Auswahl k = 4 (m_W-Fenster), Drehsinn H540 (Fenster), η nicht gebaut (H543); dazu I1 (Strang-Raum ↔ Paarraum), Ganghöhe π (H283), Rang 1 | H539–H563 | UE:21–50 (v5-r81), UE:85–93 (H548–H550), UE:75–84 (v5-r79); OP:473, 475, 485–493, 1253; FS:50, 56, 62 | E: Register v5.13.0 verzeichnet diese Runden als "explorations; no value, no row" (register_v5_13_0.md) |
| 9 | **Bits H540 (Drehsinn der Wand), H542 (Meridian-Windung z)** – registrierte Bits ohne Zähler in der Seed-Liste | H540, H542 | OP:473, 475 ("H540 bleibt Bit"; "das Bit H542 fiele auf z = 2"); register_v5_13_0.md ("the bit H540, H542"); UE:94–110 | E (Registerzeile: "no value, no row"); Seed-Liste dazu unverändert |
| 10 | **η/ε der „Stelle“** (H543: Anforderungsposten (C) C_req und (T_U); "es fehlt weiter genau eine Zahl ε"); gesetzt: Gleichsetzung der Spiegelstärken, negatives Energievorzeichen der T-Mode, gemeinsames k und m, Rang 1 des Potentials | H543, H558–H563 | UE:21–50, UE:516–544 (k804: "Kinematik-Varianten wären NEUE Setzungen"); OP:485–493 | E (OP1 offen) |
| 11 | **Hand/Klammerungs-Bit und Lesart „Ankunft“** (= Lesart (a) aus H325) | H422–H427 | SL:135–140, S3:37, S6:40 | R: in S3 enthalten (Boot: `delta-e-positive`, H227-Zeilen via S3); als Bit nicht gezählt |
| 12 | **Absolute/relative Hand, „Ladungserhaltung ist Grundsatz“, „Spektralbedingung = Axiom“, CT-003 („geladenes Lepton im Kern“, gesetzt, kein Seed-Eintrag)** – Abgrenzungen, an denen S5-/S7-Streichungen und Achse e₈ hängen | H404–H411 | SL:117–124 | CT-003 "used by no row" (Register-JSON) |
| 13 | **Z2/Z3 für die volle Matrix = Lesart (L)**, Linearität, "M auf der Bahn von C₀", Drehungsform/Tensorteil | H495–H500 | SL:212–217; OP:179–183; FS:296–300; UE:1315, 1321 | R: Full-Modell-Zeilen ("Sache des Autors", "Tabelle nicht geändert") |
| 14 | **„Hintergrund“ und Wahl des Kerns K_c = U_aU_b**; „Symbol = Strom“-Regel; „Kopplung aus Produkten der Generationsfelder“ | H505–H511 | SL:222–228; OP:223; FS:44 | E |
| 15 | **Z1-Nenner liest eingefrorenen Zustand** (T-Regel) | H519, H528 | SL:15, SL:245 | R (in Z1 enthalten) |
| 16 | **Platzhalter/Identifikationen der Register-Zeilen**: CT-004 (H15-mW, H96-Omega-m, H42/H46-s23), CT-001/002 (H102-mtau), V1 (H105-area-steps), H96-Identifikation Ω_M = β² "für heute" (epoch-today), H15-Relation cot θ_W = γ_L, H102-Relation Φ_e = π/4 − γ_M/2, H9-Lesart |U_e2|² = β² | H15, H96, H102, H105 | register_v5_13_0.json (model_state, entries); boot_report_v4.md Z. 41–60, 104–140; UE:1202 | **R** (direkte Prämissen von H15-mW, H96-Omega-m, H102-mtau, H105, H9/H112) – keine Seed-Zeile |
| 17 | **Boot-Kernel-Settings** ohne Seed-Nummer: `brannen-H99` (Brannen-Form beider Sektoren, Sektorzuordnung), `circulant-tree`, `one-field-form`, `share-two-thirds` (= Z4-Anteilslesart), `H138-copies`, `mbb-sign-reading`, `H100-B/C`, `forms-SK`, `mask-W`, `TM2-reading`, `q-to-0-minus`, `twist-every-wall`, `dirac-principle` | – | boot_report_v4.md; register_v5_13_0.json model_state | **R** (u. a. H227-Zeilen, Full-Zeilen, H100-R, H42/H46) |
| 18 | OP5-Sonden-Lauf: Wahlregel (größtes m …), Takt Δ = π/2, Erzeuger W_k, Rückwirkung a³ = J/t, λ, c; „Zeit überall positiv“ | H524–H538 | SL:242–260 ("kein Seed-Eintrag", "gesetzt und nicht aufgenommen"); FS:77, 203, 219–228 | E (OP5-Vergleichslauf, nicht Register) |
| 19 | Leck/Austausch-Parameter (α₀, ω, Γ, σ, Punktquelle-Lesart, Länge ℓ = α/(2Γ)) | H436, H438–H445 | SL:143–158 ("nicht übernommen") | E |
| 20 | Mehrere "diskrete Wahlen" der Landschaft (Kernwinkel, Baumzuordnung, 2 Versatzvorzeichen, B1, B2, Lage, Kante): Kante ⇔ Verschiebung von a₀ um x (kein eigenes Bit); s ⇔ Vorzeichen λ | H347, H417 | SL:130; Ergebnis_H347 Teil B | E (Landschaft, keine Vorhersage) |
| 21 | Stützende Annahmen von S2-Strang: Tiefen-Erzeuger = D (Spiegel-Lesart), "Gewicht 1 je Kernkomponente", Zuordnung der Querrichtungen zur Kugel, Stufe/d = 4 aus Kugel-Setzung | H367–H371, H473 | SL:74–79, 189 | R (in S2 enthalten) |

Anmerkung: Zeilen 16–17 stammen nicht aus Seed_Liste/wiki/Uebergabe, sondern aus Register-JSON und Boot-Report; sie zeigen, dass Register-Zeilen an Prämissen hängen, die die Seed-Liste nicht als eigene Einträge führt (bzw. in S2/Z2/Z4/B4/S11 "mitgezählt" sind). Die Zuordnung Zeile ↔ Seed-Eintrag ist dort nicht ausdrücklich; sie ist hier nicht erraten.

Register-Zeilen (27) und ihr `depends_on`-Schlüssel (JSON): H227 (5 Zeilen: Ordnung, Σm_ν, Massen, m_β, m_ββ), H99/H100 (R), H9, H176 (4 Zeilen), K2-minimal, full-model (Full-s12, -s23, -s13, -delta), H42/H46 (2), H207 (2), H125 (Vorzeichen δ), H96, H112, H15, H102, Koide-H227, H105.

---------------------------------------------------------------------------------------------------

## 4. „X folgt aus Y“ (voll „trägt“) und „X ⇔ Y“ zwischen aktiven Einträgen (Kandidaten für Doppelzählungen)

### 4a. „folgt aus“, Urteil trägt (voll)
- **H357:** B3 folgt aus Z2, Z3 (Größenordnung), S3 und dem Bau von N̂ (S11) → B3 gestrichen.
- **H404:** S7 folgt aus S6 (+ Axiom Spektralbedingung) → S7 gestrichen.
- **H406:** S5 entfällt: G = Erzeuger von D_θ (H345) + Konvention der absoluten Hand (H405) + Ursprung 1 : 2 in Q und G (3 : 1-Aufspaltung); Voraussetzung "unbenutzte relative Hand ist kein Eintrag".
- **H430:** Z₃-Klasse von δ_e / Versatz j = k+1 ("die verdeckte Wahl aus H429 ist hergeleitet") aus Wörterbuch T↔g, Bahn τ = ψ∘g, S8, Ortsreihenfolge H263/H300 → in S3 vermerkt, "keine verdeckte Wahl mehr im Startwert des Massenfits".
- **H451 (trägt, nicht blind):** Versatz-Lesart (Kopplung an Δo) folgt aus Z4 (Anteils-Lesart, linear in o) + S3 (Baum ungestört) → B1 Doppelzählung zu Z5.
- Autorenentscheidungen auf Basis von tt-Urteilen: B2 folgt aus S6 + S8 + Z5/H263 (B4 t = 0) + Prüfgleichung + Lesart C1 (H449 tt; H452 widerlegt nach K4-Wortlaut, H453, H459–H461); S9 ist Doppelzählung zu B4 (H468 tt, H469 widerlegt als Stellung der Ein-Feld-Zeile).
- Ohne Seed-Bezug "trägt" (Dynamik/OP5): H527, H530, H531, H534, H536, H538.
- tt-Kandidaten mit Folgerungs-Charakter: H386 (Z2 = S1 auf dem Kern + β > 0), H474 (Zahl 2 in C1 aus S6 + S1), H482 (C1 samt Gewicht 2 aus „M zählt an der lichtartigen Wand“ = u² = 0), H490 (S2 liest sich als S6 + S1 an Einbahn-Wand), H497 (Z2 ohne Phase in S1/T1 enthalten).

### 4b. „⇔“ / „dieselbe Wahl“ (beide Seiten aktiv oder Teil davon)
1. **Z2 ⇔ Z4-Wert:** "K = λ ⇔ θ = 45°, also Z2 selbst" (H379).
2. **Z2 ⇔ S1 (+ β > 0):** "Z2 = S1 auf dem Kern + Vorzeichen β > 0" (H386); H478 "S1 gilt für den Zustand"; H497 "Z2 in ‚Kernzustand J_B-fest‘ (S1/T1) enthalten"; H547 Kernstrahl eindeutig = Kern fest unter J_B.
3. **Z2 ⇔ C1 (Teil von S2):** "Z2 und C1 dieselbe Bedingung in zwei Lesarten" (H484); H472 "w = 1 selbstdual ⇔ 45°"; H471 "K = ⅔ ⇔ lichtartig in der Ebene (1, J) von S2".
4. **C1 (S2) ⇔ u² = 0 (nicht gezählt):** "eine Aussage" (H482); über H479 hängt unter Spiegel-Lesart auch Z2 daran: "Z2 und u² = 0 zusammen ⇔ Kern ruht an der Wand".
5. **Z2 ⇔ „Kern fair unter Zeitumkehr C“ (= T1)** (H380); **⇔ Kompensator in J_B-Kanal mit λ_H > 0** (H387); **⇔ Kernphase ohne stetige Symmetrie** (H390).
6. **Z1 hängt an S2** (Zählpostulat, SL:15); **γ_DL/γ_ABCK = cosh 2η_sym bleibt Setzung für das Paar (Z1, S2)** (H520); Z1-Nenner = S2-Leiter im eingefrorenen Zustand (H519, Umbenennung).
7. **S2 ⊥ S10:** "nur bei m = 0 verträglich; keine folgt aus der anderen" (H415) – und Z1 betroffen, weil der Bestand β_sym nutzt.
8. **S3-Klammerungs-Bit ⇔ sign(c) (S6) / Vorzeichen des Im-Baums bezüglich I** (H425, H426); "Wahl der Startgeneration ⇔ Wahl des Baums" (H421); S3-Bit ⇔ Z2-Brücke ("Im-Baumwert ⇔ K = ⅔ + Massenordnung + Klammerungs-Bit", H422).
9. **S3 und S11 am selben Punkt** (Re-Baum π/6 auf Rand b = 0; H357/H413); S11-Zweig ⇔ σ_Re = σ_Im (H378), S11-reelle Form ⇔ CP-Bedingung G = 1; S11 ⇔ Träger s (k262, H414); S11-Zweig ≠ σ_rel in B4 (H470).
10. **S4 ⇔ SÂ ⇔ „vierte Richtung n₃ existiert“** (H295, H418); S4 ≠ B2 (H446), S4 ≠ S11 (H378), Lage ≠ δ-Vorzeichen (H419).
11. **B4 ⇔ (Z5/H263) ⇔ relative Orientierung Re gegen Im ⇔ „ein g“** (H454, H460, H461); H546: Wand-Bit H540 = „ein g“ nur unter gesetzten Lesarten (E2 u. a.); B4 = relatives S₃-Element (H466).
12. **B1 ⊂ Z5 (Doppelzählung)** (H450/H451); **S9 ⊂ B4** (H468); **B2 ⊂ {S6, S8, B4, Prüfgleichung, C1}**.
13. **S6 ⇔ „abklingend“ in Spiegel-Lesart** (H485); **S2 = „S6 und S1 an einer Einbahn-Wand“** (H490); Kanal J_B ist keine eigene Setzung neben W′ (H488); u² = 0 ⇔ scharfe Frequenz des Wand-Erzeugers (H489).
14. **Z2/Z4-Rahmen:** Z4 "Kehrwert der Rahmenkonstante" und Z2 gleicher Wert (H379); Z2, Z3 ⇔ ungestörte Form (H495/H496).
15. **S3/S4/B4 in H416/H417:** acht diskrete Wahlen = 85 Klassen; Alternativen bei Z2, S11-Zweig, B2 "Bilder unter einer Symmetrie des Bestands (C bzw. J_B)" (H416) – d. h. die Wahl ist je ein Bit ohne Funktional.
16. **S8 ⇔ B4 (t)**: "t hängt an zwei offenen Lesarten im Re-Sektor (S8 als fester Wert oder Ablesung, Kopie nach Index oder Massenrang)" (H455); H456.

---------------------------------------------------------------------------------------------------

## 5. Drei Dokumente zur Minimalzahl

### 5a. `hilbert_shift_felder_2026_11_24/rueckwaerts_seed_h347/Ergebnis_H347_Rueckwaerts_Seed.md` (02.12.2026, tt, rückwärts bestimmt)
1. Erster Stand: 7 Zahlen (β_sym, K, φ, λ, a₀, m_ℓ-Skala, ν-Skala), 3 Bits (Ebene, Zweig, Ordnung der Neutrinomassen), 10 strukturelle Setzungen (S1 Frame, Zählregel, Bäume, Lage SÂ, Hand von G, c ≠ 0, positive Frequenz, ℂ-linear, S1(H125), HC-Gewichte).
2. Rückrechnung: vier Zahlen (β, K, λ, a₀) bleiben <1 σ von den Bestandswerten; φ und beide Skalen reine Messzahlen.
3. Von den älteren Bits sind s, s_b, Kante Schreibweisen ((λ,a)-Vorzeichen); echte Wahl bleibt nur die Ebene und das Zweig-Bit ("nur die Ebene ist ein Bit, das die zwei Winkel entscheiden").
4. Kein Eintrag fällt, keiner kommt hinzu; "Ein ‚Urseed‘ müsste diese Liste liefern … sie zeigt nicht, woher die Liste kommt."
5. Weggabel: Liste als Maßstab nehmen (Empfehlung) – daraus entstand die Regel in SL:3–5. Aussage zur Minimalzahl: keine; nur "Daten verschieben keinen Wert der vier Bestands-Zahlen".

### 5b. `hilbert_shift_felder_2026_11_24/seed_landschaft_h417/Ergebnis_H417.md` (04.12.2026, tt)
1. Landschaft: 8 offene diskrete Wahlen → 256 Konfigurationen → 85 physikalisch verschiedene Klassen, 72 materiefähig (F0), 24 mit F1 (m_ℓ < m_n − m_p), 4 im Datenfenster (F2); "Unser Seed ist einer von vielen".
2. Welche Wahl wodurch ausgewählt: Kernwinkel (K = ⅓/⅔) durch F0 (K = ⅓ gibt drei gleiche Massen); Re-Versatz durch F0 (= H245); Baumzuordnung nur anthropisch (F1, äußere Zahl); Im-Versatz, Ebene, Zweig, Lage, Kante nur durch Daten (F2).
3. Beobachtung: unter "Kernpotential D4-invariant und stationär" (H392) wäre Z2 "stationär unter D4" umbenannt – "Umbenennung, kein Wegfall".
4. Seed-Liste: "Zahl gleich, kein Eintrag fällt weg"; stetige Zahlen (φ, Skalen, β_sym) und S1, S2, S6, S8, S10 nicht variiert.
5. Aussage zu Minimalzahl: keine; Weggabel "Maß über die Landschaft suchen (S2/S10-Gewichte auf den Bits?)" – ohne Maß keine Vorhersage.

### 5c. Erkundung in Runde v5-r12: `notes/research/v5_r12_seed_liste_elf_auf_neun/` + `hilbert_shift_felder_2026_11_24/seed_ziel_erkundung/` (03.12.2026, ohne Vorab-Notiz, kein Test)
1. Katalog der damals 20 Einträge (7 Z, 2 B, 11 S) mit Tests, ruhenden Strängen, unversuchten Ansätzen und 8 Querverbindungen V1–V8 (S5↔S6/S7, S6↔S7, S9↔B2/S7/S8, S10↔S2/Z1, S3↔S11/Z3/S1, B1↔Z4/Z5, Z5↔S11/S3/S4, Z4↔Z2).
2. Bewertung (README): "Kein Ziel: Z3, Z6, Z7 (Messzahlen). Angehalten: Z2, S4, Tiefe/(k+1)² (Z1/S2 über das Wandbild), W, Higgs." "Die Zahl der Einträge kann nur sinken, wenn ein Eintrag aus den übrigen folgt."
3. Kandidaten in Reihenfolge: S6 ↔ S7 (→ H404 trägt, 11→10), S5 gegen S7 (→ H405/H406, S5 gestrichen, 10→9), Z5 aus S11 + Knotenregel (Beweis „Kopie k ↔ Kante gegenüber k“, H263) – später H450–H454: Z5 nur zu B4 verschoben.
4. Weitere genannte nächste Kandidaten (v5-r12-README): S10 gegen S2/Z1, S3/S11 am Rand b = 0 (→ H413 widerlegt), Brücke Q = ½ − (i/3)G über e₇ → e₈ als Angriff auf S8 (→ H407 widerlegt); I1 (zurückgestellt) trifft bei jeder Z1-Rechnung zu und ist "bei der nächsten Z1-Rechnung als Ausweg vorzulegen".
5. Ergebnis v5-r12: 11 → 9 Setzungen (7 Zahlen, 2 Bits, 9 Setzungen); Urteile H404/H406 hängen an vorab festgelegten Abgrenzungen (sonst "tt", Zahlen 11 bzw. 10).

---------------------------------------------------------------------------------------------------

## Beobachtungen/Warnhinweise für die Verdichtung
- Seed_Liste.md ist seit 08.12.2026 nicht fortgeschrieben; die Wandkette (H539–H563; Bits H540, H542; Stelle H543) ist nur in OP/FS/UE/Register-Notiz, nicht in der Seed-Liste, geführt. Der Stand dort lautet überall "Seed-Liste gleich (6/1/8)".
- Einige Streichungen stehen unter dokumentierten Abgrenzungen (S5, S7: "kein Eintrag, weil …"; B2/S9: "Prüfgleichung + Lesart C1 als Bestand gezählt"). Wer strenger zählt, erhält mehr Einträge (H404, H406-Text; Autorenentscheidung SL:163).
- S3 und B4 bündeln mehrere diskrete Wahlen in einem Eintrag (S3: Baumzuordnung, Versatzvorzeichen, Klammerungs-Bit; B4: t ∈ ℤ₃, relative Orientierung, "ein g").
- Letzte Seed-Liste-Zeilen H530–H538, Punkt 93: alle OP5-Dynamik, kein Eintrag betroffen.
