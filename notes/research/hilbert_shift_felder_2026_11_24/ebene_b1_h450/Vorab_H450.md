# Vorab H450 (k680): Folgt das Bit B1 (Ebene) aus Z5 (Wörterbuch H263)?

**Datum:** 05.12.2026, vor der Rechnung festgeschrieben. **Auftrag:** Marc, Karte „Letztes Bit B1 (Ebene) angehen“ (nach v5-r21).
**Seed-Liste:** Der Test könnte **B1** senken (dann 7 Zahlen, 0 Bits, 9 Setzungen). Er kann keine Zahl erhöhen.

## Was B1 ist (aus dem Bestand)
Im Rechenmodell `abhaengigkeiten_modellgroessen_k525/k525_modell.py` (`full_model`, Schalter `plane`) liegt die θ₁₂-Störung
P = s·κ·(cos a·E1 + sin a·E2) mit a = −a₀ + edge·x/2 in der Ebene span{E1, E2} ⊂ G_anti (E1 = K₂/√2). „Ohne Ebene“ (`plane=False`)
heißt a = 0, also P ∥ K₂ (die massenerhaltende Richtung aus H206). H347: mit freien λ, a₀ verlangen (θ₁₂, θ₁₃) die Ebene (ohne sie
bester Rest 2,48 σ). Seed-Liste: „B1 Ebene, gesetzt; von (θ₁₂, θ₁₃) verlangt“.

## Hypothese
B1 ist kein eigener Eintrag, sondern in Z5 (a₀ = 30°, Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“, H263) und der Versatz-Lesart
von Z4 (H261, Kopplung an Δo = o(π/6 − x) − o(π/6)) enthalten:
1. G_anti zerfällt unter der Orts-S₃ in Dublett ⊕ Vorzeichen-Darstellung; span{E1, E2} ist genau das Dublett, der Umlauf-Strom
   die Vorzeichen-Darstellung.
2. Δo liegt im Kopien-Dublett (oder sein Singulett-Anteil wird von jeder äquivarianten Kopplung vernichtet, Schur).
3. Jede der 12 S₃-äquivarianten Kopplungen (H258) bildet Δo in die Ebene ab (Umlauf-Anteil 0).
4. Das Wörterbuch H263 wählt Z01 mit a = −30° − x/2 ≢ 0 (mod 180°); „Ebene aus“ (a ≡ 0) ist mit Z5 unverträglich und gehört,
   falls überhaupt, zu einer anderen Zuordnung oder zu einem anderen Prinzip (Massenerhaltung erster Ordnung, H206).

## Vorwissen geprüft
- H205/H206 (`winkel_in_ebene_h206`): Ebene ⊥ v₀; K₂ einzige massenerhaltende Richtung; θ₁₂ dort +2,5 σ (TM1-Problem).
- H254–H256: Wörterbuch Kopie ↔ Kante, W2 (ganzes o) = K₂ im Wortlaut, W2Δ (Versatz) = Fensterlage.
- H258 (`kopien_freiheitsgrad_h258`): 12 Zuordnungen, je eindimensionale äquivariante Kopplung **ohne Umlauf**; Geraden auf Vielfachen
  von 30°; mit der Baum-Restsymmetrie verträglich nur 0° und ±90°; ohne Abzug des Baums +57,73° (K₂, Stärke √6).
- H261 (`staerke_anteil_h261`): Versatz-Lesart, Anteil ⅔. H263 (`kopie_kante_h263`): nur gleichförmige Vorzeichen umlauffrei, exakt Z01,
  a = −31,1338°; ungleichförmige Klassen haben Umlauf-Anteil ≠ 0.
- H347 (`rueckwaerts_seed_h347`): Ebene von den Daten verlangt. H417 (`seed_landschaft_h417`): „Ebene aus“ gibt im Datenfenster zwei
  Klassen mit δ_CP 91,1° bzw. 268,9° (χ² 8,99).
- **Nicht blind:** Punkte 3 und 4 folgen weitgehend aus H258/H263 (Umlauf 0, Lage −30° − x/2). **Blind/neu:** die exakte
  S₃-Zerlegung mit Gleichsetzung Ebene = Dublett in der k525-Konvention (Punkt 1), Punkt 2 exakt für alle x, und die Zuordnung der
  k525-Variante „Ebene aus“ zu den 12 Geraden (welche Zuordnung, falls eine, gibt a ≡ 0, und mit welcher Stärke).

## Rechnung
- `k680_ebene_b1_h450.py` (Python, k525- und k475-Maschinerie importiert) → `k680_out.txt`.
- `k680b_gegenprobe.wl` (Wolfram, exakt) → `k680b_out.txt`: Zerlegung, Projektoren, Δo-Summe symbolisch, Lagen der 12 Geraden.
- Teile: A Zerlegung G_anti (Projektor auf Dublett = Projektor auf span{E1,E2}, exakt); B Δo-Summe für allgemeines x; C Lage und Umlauf
  der 12 äquivarianten Kopplungen in k525-Konvention (a mod 180°); D Vergleich `plane=False` mit der/den Zuordnung(en) bei a ≡ 0
  (Richtung, Stärke, Winkel); E Kontrolle: `full_model` mit a₀ = 30°, edge = −1 gleich P aus H263 (Z01).

## Kriterien (vor der Rechnung)
- **K1** Ebene = Dublett exakt (Projektoren gleich, Wolfram symbolisch 0).
- **K2** Δo im Dublett für alle x, oder Singulett-Anteil von jeder äquivarianten Kopplung exakt vernichtet.
- **K3** Alle 12 äquivarianten Kopplungen umlauffrei (exakt).
- **K4** Unter Z5 (H263, beide globalen Vorzeichen) gibt keine Kopplung a ≡ 0 (mod 180°); Kontrolle E stimmt auf 10⁻¹⁰.
- **K5** Die Kopplung an Δo (statt an o) steckt in Z4/H261 und ist kein weiterer, ungezählter Eintrag (Prüfung am Text von H261/H263 und
  der Seed-Liste).

## Urteil (Regel)
- **trägt:** K1–K5 erfüllt. Dann folgt B1 aus Z5 und Z4 ohne neue Wahl; Vorschlag an den Autor, B1 zu streichen (Zahl 7/0/9).
- **trägt teilweise:** K1–K4 erfüllt, K5 nicht (B1 folgt nur mit einer Lesart, die keine Zeile der Seed-Liste trägt; diese Lesart
  wird dann benannt und B1 durch sie ersetzt, Zahl gleich).
- **widerlegt:** K3 oder K4 verletzt (eine mit Z5 verträgliche Kopplung verlässt die Ebene oder liegt auf a ≡ 0). Dann ist B1 von Z5
  unabhängig.
- Liegt das Ergebnis vor der Rechnung analytisch fest (Schur), wird das im Ergebnis offen gesagt; ein „trägt“ wäre dann eine
  Bereinigung der Buchführung (Doppelzählung), keine neue Herleitung, und wird so benannt.
