# Vorab-Notiz H622: Vierter Kanal mit imaginärer Masse als Abfluss des Rests

**Stand:** 21.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Gründe unten).

Anlass: Fragen des Autors vom 21.12.2026.
- 23:31: „… fast so als ob Energie aus dem Universum abfließt“
- 23:35: „was passiert wenn wir doch mal irgendwie 4 Teilchengenerationen annehmen würden?“
- 23:36: „naja, es könnten imaginäre Massen sein“
- 23:37: „dann prüfe das mal“

Vorlauf ist die Bestandsaufnahme `Suchorte_der_OPs_2026_12_21.md` (Projektdateien, Vorschlag T-e). H621 ist frei gelassen, weil der parallele Suchlauf-Thread (k894/k895) diese Nummer für seinen nächsten Test angekündigt hat. Dieser Test bekommt deshalb **H622**, das Skript **k896**.

## Vorwissen geprüft
- **H339 (k566, widerlegt):** Für eine vierte Generation fehlt der Platz in der Algebra. Bei drei Kopienphasen ist Rest² ≥ 17/18, und zwar unabhängig von der Masse; die Phasensymmetrie hat die Ordnung 3. H339 hat **nur reelle Massen** geprüft, schwer und extrem leicht. Ein „vierter Kanal“ ist hier deshalb kein Generationsfeld, sondern ein angekoppeltes Kontinuum.
- **H340 (widerlegt):** Ein steriles Teilchen hat keinen Platz.
- **H74:** Die T-Mode hat negative Energie. Bei direkter Kopplung ist M–T instabil, Wachstumsrate ε/2ω, die Gesamtenergie bleibt erhalten.
- **H76:** Ohne ausgezeichneten Rahmen zerfällt das Vakuum über die Gravitation unbeschränkt.
- **H77:** Das Tachyonbild einer Wirkung ist mit fortgesetzter Kinematik zu bilden.
- **H79:** In der zweiten Lesart ist T stabil und zerfällt nicht.
- **H596:** Negative Energie braucht T als eigenen Freiheitsgrad.
- **H436, H438, H440–H445 (Leck M↔T):** Das Leck ist eine Dualitätsdrehung, alles bleibt exakt erhalten; es gibt keinen Verlustkanal.
- **H312:** Der HC läuft kohärent hin und zurück.
- **H416, H559:** Im Bestand gibt es keine Dämpfung.
- **Punkt 76 (OP5-Lauf):** unitär.
- **H600–H608 (Strafe):** Die Strafe ist ein hermitescher Term.
- **H605:** Hinter sin θ* = 1/(4λ) werden die Frequenzen komplex. Sie treten paarweise auf und geben keinen Verlust mit festem Vorzeichen.
- **H562:** Der Kettenpunkt liegt bei k/m = 1,344369.
- **H607/H608:** λ = ¼ ist der Punkt der vollen Stabilität, λ = ½ steht für „Verstimmung = Frequenz“.
- **H519:** Der Bestand hat keine eigene Zählung an einem kosmologischen Horizont.
- **Repo-Suche:** Einen Lindblad-Ansatz, einen nicht-hermiteschen Ansatz oder einen Kanal mit auslaufender Randbedingung gibt es nicht. Gesucht wurde nach „Lindblad“, „nicht-hermitesch“, „auslaufend“ und „Gamow“; Treffer gab es nur in der Frame-Werkzeug-Matrix (`wkb_gamow`) und in einer Methodennotiz zu OP3.
- **Seed-Eintrag, den der Test senken könnte:** Z3 (φ, Messzahl). Das geht nur, wenn Teil c trägt und der Abfluss ohne freien Parameter φ bzw. den Rest gibt.
- **These im Gesamtbild:** T9 (Λ/Vakuum) und T8 (Massen) werden nur am Rand berührt.

## Aufbau
Eine M-Mode x mit Frequenz ω₀ ist punktförmig an einen Kanal φ in d Raumdimensionen gekoppelt. Der Kanal hat imaginäre Masse (m² < 0, T-Bild unter z ↦ iz, also die Tachyon-Abbildung und nicht die Zeitumkehr):

L = ½ẋ² − ½ω₀²x² + ∫dᵈy [½φ̇² − ½(∇φ)² + ½m²φ²] − g x φ(0).

Wird der Kanal mit retardierter, also auslaufender Randbedingung herausgerechnet, folgt

ω² = ω₀² − g² G_d(ω), mit G_d(ω) = ∫dᵈq/(2π)ᵈ 1/(q² − m² − ω² − i0) und Q = √(ω² + m²).

Die Randbedingung „retardiert“ ist die Wahl „positive Frequenz bzw. Zeitrichtung“ aus S6.

- Im G_d = π S_{d−1} Q^{d−2} / (2(2π)ᵈ). Für d = 1 ist das 1/(2Q), für d = 2 ist es 1/4, für d = 3 ist es Q/(4π).
- In führender Ordnung ist die Abklingrate Γ = g² Im G_d/(2ω₀).
- Dimensionslos: g² = g̃² ω₀^{4−d} und μ = m/ω₀, damit Γ/ω₀ = g̃² Ĩ_d(μ)/2.
- Exakt wird ω für d = 1 als komplexe Wurzel von ω² − ω₀² − g² i/(2√(ω² + m²)) = 0 bestimmt, für d = 3 mit dem endlichen Teil G_3 = iQ/(4π).
- **Kontrolle reelle Masse:** m² > 0, Q = √(ω² − m²); unter der Schwelle ω₀ < m gibt es keinen Abfluss.
- **Zeitbereich:** Für d = 1 gibt es eine Gitter-Simulation (Spektralmethode, große Box, Laufzeit vor der Reflexion). Kanalmoden mit |q| < m werden einmal entfernt (Variante „Schnitt“) und einmal behalten. Gemessen werden die Abklingrate von x, die Gesamtenergie von Mode plus Kanal und das Wachstum des Kanals selbst.

Skripte:
- `k896_imaginaere_masse.py` (Python mit mpmath und numpy), Ausgabe `k896_out.txt`.
- `k896b_gegenprobe.wl` (Wolfram, exakte Wurzeln, Im G_d), Ausgabe `k896b_out.txt`.

## Frame und Versatz
- Werkzeug `raten_lebensdauern` bzw. `wkb_gamow` (Rechen-Frame R, Vergleich in M, Rate ×0,8355558, gesetzt).
- Verglichen wird nur das Verhältnis Γ/ω₀. Rate und Frequenz übersetzen mit demselben Zeitfaktor, das Verhältnis ist also invariant. Die offene Wahl cosh η gegen γ_L wirkt sich darauf nicht aus.
- Der Kanal steht in T. Die Übersetzung M → T ist m ↦ im (Tachyon-Abbildung, gesetzt).
- Die Lesart „Abklingen je Bogenmaß ↔ Phasendefizit“ ist gesetzt, ein Wörterbuch.

## Hypothesen und Kriterien
- **H622a (Abfluss ohne Schwelle; analytisch, nicht blind).**
  - Für m² < 0 hat die exakte Wurzel bei allen ω₀/|m| ∈ {0,1; 0,5; 1; 2; 5} und g̃ ∈ {½, 1} den Imaginärteil Im ω < 0.
  - Die Kontrolle m² > 0 hat für ω₀ < m den Imaginärteil Im ω = 0 (auf 10⁻²⁰).
  - Die Zeitsimulation (d = 1, Schnitt) trifft die exakte Abklingrate auf 5 %.
  - Die Gesamtenergie bleibt bis zur Reflexion auf 10⁻⁶ relativ erhalten.
  - Erfüllt, wenn alle vier Punkte gelten.
- **H622b (Kanal selbst stabil; Fundstelle, nicht blind).**
  - Ohne Schnitt wachsen die Kanalmoden mit |q| < m mit der Rate √(m² − q²) ≤ |m|. Die Simulation bestätigt das Wachstum auf 5 %.
  - Erfüllt nur, wenn eine Bestandsstelle den Schnitt |q| ≥ |m| oder eine andere Stabilisierung mit m² < 0 festlegt.
  - Erwartet: nicht erfüllt. H79 stabilisiert T, aber nicht als Kanal mit m² < 0.
- **H622c (Größe des Rests; blind bis auf die genannten Werte).**
  - Feste Kandidatenliste mit 3 · 2 · 4 = 24 Werten:
    - d ∈ {1, 2, 3}
    - g̃ ∈ {½, 1} (= 2λ für λ = ¼, ½)
    - μ ∈ {1 (Mode in Ruhe), 1/1,344369 (Kettenpunkt H562), β_sym = 0,5494056, 1/γ_L = 0,5362794}
  - Zielwerte: φ = 0,0395773; 3φ = 0,118732; Rest 0,012376; β_sym − ½ = 0,0494056.
  - Ein Treffer liegt vor bei einer relativen Abweichung ≤ 10⁻³. Gerechnet wird mit der exakten Wurzel, (−Im ω)/Re ω, für d = 2 in führender Ordnung (der Realteil hängt dort vom Schnitt ab).
  - Erfüllt, wenn mindestens ein Treffer vorliegt **und** das Nullmodell p < 0,01 gibt.
  - Nullmodell: 20 000 Sätze aus je 24 Zufallswerten, g̃ ∈ U[0,25; 1,25], μ ∈ U[0,3; 1,5], d wie in der Liste. p ist der Anteil der Sätze mit mindestens so vielen Treffern. Saat 622.
  - Nicht blind sind die führenden Werte für d = 1 mit g̃ ∈ {½, 1} und μ ∈ {1; 0,74385}: Sie wurden beim Entwurf von Hand überschlagen (0,0442; 0,0502; 0,177; 0,201), kein Treffer. Alle anderen 20 Werte sind blind.
- **Vorzeichen (Zusatz, ohne Urteil):** Ein Kanal gibt Γ > 0, also überall dasselbe Vorzeichen. Beobachtet sind gemischte Vorzeichen: Die Lepton-Phasen liegen unter ihren Sollwerten, β − ½ liegt darüber. Notiert wird, ob ein einzelner Abflusskanal beides erklären kann.

## Urteil, vorab festgelegt
- **trägt:** a, b und c sind erfüllt. Dann fiele Z3 als Messzahl; die Entscheidung darüber liegt beim Autor.
- **trägt teilweise:** a ist erfüllt, dazu b oder c.
- **widerlegt:** a ist nicht erfüllt, oder a allein ist erfüllt. Dann ist der Abfluss nur ein Mechanismus mit gesetzter Randbedingung und gesetzter Stärke und ohne Bestandsgrund.

## Folge, vorab festgelegt
- **Bei „widerlegt“:** Imaginäre Massen geben einen echten Abfluss nur mit gesetzter auslaufender Randbedingung. Sie liefern aber weder die Größe des Rests noch einen stabilen Kanal. Das Ergebnis heißt nicht, dass ein Abfluss über einen kosmologischen Horizont ausgeschlossen ist (Ort C, nicht gerechnet).
- **Seed-Liste:** In jedem Fall außer „trägt“ bleibt sie gleich (6 Zahlen, 1 Bit, 8 Setzungen).
