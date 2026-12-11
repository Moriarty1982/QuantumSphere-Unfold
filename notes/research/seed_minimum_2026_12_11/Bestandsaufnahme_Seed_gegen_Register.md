# Bestandsaufnahme: Seed-Liste gegen die Eingaben des Registers v5.13.0

**Stand:** 11.12.2026. **Erkundung ohne Vorab-Notiz** (kein Test, kein Urteil nach Kriterium). Anlass: Auftrag des Autors vom 11.12.2026, die Zahl
der Input-Parameter und Setzungen des Modells auf ein Minimum zu bringen. Diese Notiz ändert `Seed_Liste.md` nicht; Streichungen und
Umordnungen sind Sache des Autors. Modell: Claude Fable 5.2 (Auswertung); die zwei Auszüge im Anhang und die Rechnung k838 von Claude Sonnet
(Subagenten) bzw. direkt im Thread. Quellen: `qam/recipes/data/register_v5_13_0.json`, `k525_modell.py`, `Seed_Liste.md` (Stand 08.12.2026).

## Frage
Die Seed-Liste führt 6 Zahlen, 1 Bit und 8 Setzungen. Geprüft wird ohne neue Physik: (1) Welche Einträge braucht das Register wirklich?
(2) Welche Eingaben benutzt das Register, die die Liste nicht zählt? (3) Wo zählt die Liste dasselbe zweimal? (4) Welche Reste sind nie getestet?

## Befund 1: Freie Zahlen gibt es drei, alle gemessen
| Eintrag | Was wirklich gesetzt ist | Art |
|---|---|---|
| Z3 φ, Z6 m_τ | zwei gemessene Zahlen; gleichwertig mit m_e und m_μ (φ ist exakt eine Funktion von K und m_e/m_μ; m_τ ist in zwei Zeilen Ausgabe, in den Mischzeilen wirkt die Skala nur über Verhältnisse) | Messung |
| Z7 Δm²₃₁ | gemessene Skala der Neutrinos; alle Neutrinomassen ∝ √Δm²₃₁ | Messung |
| m_Z | geht in m_W ein (Elastizität 1), steht nicht in der Liste; als Einheit der Masse gelesen kein eigener Eintrag | Einheit |
| Z1 β_sym | Wert 0,5494056 wird aus S2 gerechnet; gesetzt ist das Paar der Zählungen (Nenner liest den eingefrorenen Zustand, Verhältnis = Lorentz-Faktor; H519, H520) | Lesart, keine freie Zahl |
| Z2 K | Wert ⅔ folgt aus S1 auf dem Kern (H386); gesetzt ist ein Vorzeichen (β > 0, gleichwertig Kanal des Kompensators) | Bit, keine freie Zahl |
| Z4 λ | Wert ⅔ ist die Rahmenkonstante der drei Kopien (H261, H379); gesetzt ist die Anteils-Lesart | Lesart, keine freie Zahl |

Die drei „gesetzten Zahlen“ sind also Werte, die aus Regeln folgen. Das senkt die Zahl der Einträge nicht (Umordnen zählt nicht), ändert aber, was
ein „Minimum“ heißt: An stetigen freien Größen bleiben nur die drei Messzahlen. Weniger geht nur, wenn eine Skala oder φ hergeleitet wird.

## Befund 2: Einträge, die keine Registerzeile benutzt
- **S10** (Strom bleibt beim Spalten erhalten): in keiner Abhängigkeitszeile des Registers. S10 trägt die Gewichte des HC und die Bornsche Regel
  (H359), also Lesarten und Erkundungen, keine der 27 Vorhersagen. Nach H415 ist S10 mit S2 nur bei m = 0 verträglich.
  Für den Geltungsbereich „Vorhersagen des Registers“ ist S10 entbehrlich (Vorschlag unten).
- **S6, S8** gehen in keine Zahlenzeile ein. Sie tragen die Streichung von B2 und S9 (Vorzeichen von δ_CP, im Register als nicht registrierte
  Aussage geführt) und S7. Sie bleiben nötig, solange das Vorzeichen von δ_CP als Folgerung gilt.
- **S1, S2** wirken nur über Z2 bzw. Z1.

## Befund 3: Was das Register benutzt und die Liste nicht zählt
| Eingabe oder Setzung | Registerzeilen | Art |
|---|---|---|
| Ω_M = β² (H96), „Epoche heute“ | Ω_m | gesetzte Identifikation |
| cot θ_W = γ_L (H15), nachträglich gefunden | m_W | gesetzte Relation |
| Φ_e = π/4 − γ_M/2 (H102), im Scan gefunden | m_τ | gesetzte Relation |
| \|U_e2\|² = β² (H9) | sin²θ₁₂ (H9-Zeile) | gesetzte Lesart |
| Brannen-Form beider Sektoren, Zuordnung H99 (Re = Neutrinos) | alle Lepton-Zeilen | gesetzt; S3 zählt nur die Baumwinkel |
| „nur Ströme“ (H500 bis H511), Wörterbuch H263, Kopie = Generation, Lesart C1, Prüfgleichung, Knotenregel H255 | Zeilen des vollen Modells | gesetzt, „als Bestand gezählt“ |
| x_H176 = 0,04478 (angepasst) | vier Ein-Feld-Zeilen H176 | angepasste Zahl; Zeilen durch das volle Modell abgelöst, stehen aber im Register |
| gemessene sin²θ₁₂, sin²θ₁₃ | m_β, m_ββ (H227), H9, K2-min | Messung als Eingabe |
| Vorzeichen J_CKM | H125-Zeile | Messung (Quarkseite) |
| CT-001, CT-002, CT-004, V1 | m_τ (H102), m_W, Ω_m, H42/H46, H105 | Platzhalter und Setzung |

Die Liste ist damit kein vollständiges Verzeichnis dessen, woran die Vorhersagen hängen. Ein ehrliches Minimum muss entweder diese Posten
mitzählen oder den Geltungsbereich enger fassen (zum Beispiel: „Seed des vollen Lepton-Modells“ getrennt von „Brücken-Relationen zu m_W, Ω_m, m_τ“).
Zwei Namenskollisionen erschweren das Lesen: „S1“ (Seed: Frame-Gleichberechtigung; Register: Setzung aus H125, das frühere S9) und „C1“
(S2: nur die zwei Kern-Moden zählen; B2/B4: Re liest die Strom-, Im die Feldebene).

## Befund 4: Gemessene Winkel in m_β und m_ββ sind nicht nötig (k838)
Die Zeilen m_β und m_ββ benutzen gemessene Winkel (0,307; 0,0220), obwohl das volle Modell eigene Winkel vorhersagt. Rechnung `k838_mbeta_eigene_winkel.py`
(Registerformeln aus k525):

| Größe | Register (gemessene Winkel) | mit \|U_ei\|² des vollen Modells |
|---|---|---|
| m_β | 8,868 meV (Band ± 0,04) | 8,826 meV |
| m_ββ, Majorana-Phasen frei | 1,285 bis 4,004 meV | 1,269 bis 3,970 meV |
| m_ββ, Vorzeichen-Lesart | 3,490 meV | mit voller Matrix U: 3,417 meV (Massenmatrix ∝ N̂ mit Vorzeichen der Wurzeln) bzw. 3,913 meV (∝ N̂², alle Massen positiv) |

m_β verschiebt sich um −0,041 meV, also um eine Bandbreite des Registers. Mit den eigenen Winkeln hingen beide Zeilen nur noch an K, φ, Δm²₃₁ und den
Setzungen des vollen Modells; die gemessenen Winkel fielen als Eingabe weg. Mit der vollen Matrix U legt das Modell auch die Majorana-Phasen fest,
bis auf die Lesart der Vorzeichen (zwei Werte statt eines Bandes). Das ist eine Erkundung: Die Registerzeilen sind eingefroren; eine geänderte
Zeile wäre ein Modellfortschritt für das nächste Register, mit Begründung, Entscheidung des Autors. Grenzen: Formeln des Registers v5.7.0
(Zeilen seither unverändert), keine Gegenprobe in Wolfram, die zwei Lesarten der Massenmatrix sind nicht aus dem Bestand entschieden.

## Befund 5: Gleichwertigkeiten zwischen aktiven Einträgen (aus dem Bestand, kein neues Ergebnis)
- Z2 ⇔ S1 auf dem Kern + Vorzeichen β > 0 (H386, H497, H547). Z2 und der Wert von Z4 treffen sich im ebenen Rahmen (H379).
- Z2 und die Regel C1 in S2 („nur der Kern zählt“) sind nach H472 und H484 dieselbe Bedingung in zwei Lesarten (trägt teilweise; die verbindende
  Viertelphase ist keine Symmetrie).
- S2 liest sich nach H490 als S6 + S1 an einer Einbahn-Wand (trägt teilweise; die Wand ist gesetzt).
- Das Klammerungs-Bit in S3 ⇔ sign(c) aus S6 unter der Lesart „Ankunft“ (H425, H426).
- S8 und B4 hängen im Re-Sektor aneinander (H455, H456).
- B4 bündelt t ∈ ℤ₃ und die relative Orientierung („ein g“, H461); S3 bündelt Baumzuordnung, Versatzvorzeichen und Klammerungs-Bit.
Keine dieser Aussagen ist als „trägt“ beurteilt; nach der Regel der Liste fällt daraus kein Eintrag.

## Befund 6: Was nie getestet wurde
- **Rest hinter Z4:** die Anteils-Lesart (Massen sehen den Überlapp o_k, Ströme den Anteil c_k = ⅔ o_k). H255 hat die duale Rahmenbasis als
  allgemeine Regel geprüft und verworfen (auf N̂ angewandt 55σ daneben); H261 nennt die Asymmetrie Masse gegen Strom „nicht hergeleitet“, H379 prüft
  sie ausdrücklich nicht, H500 führt die Linearität als gesetzt. Ungetestet ist damit nur die Asymmetrie selbst. In Einheiten gelesen: Die Störung
  ist in erster Ordnung eine Drehung im Generationenraum um den Winkel (2/√3)·φ (Frobenius-Norm κ = √(8/3)·‖Δu‖). Kandidat für einen Test: Folgt
  diese Normierung, wenn man die Kantenströme wie in H264/H293 als Kommutatoren der Generationsfelder baut, deren Amplituden die Massenseite schon
  festlegt? Vorgemerkt als H569.
- **Nenner-Lesart hinter Z1** (warum liest der Nenner den eingefrorenen Zustand): getestet (H518 bis H525), alle widerlegt oder umbenannt.
- **Vorzeichen hinter Z2:** getestet (H386 bis H392, H547), offen.

## Vorschläge (Entscheidung des Autors)
1. **Geltungsbereich festlegen und S10 herausnehmen:** S10 als „außerhalb des Registers“ führen (wie die W- und Wand-Setzungen), nicht als
   Seed-Eintrag der Vorhersagen. Zahl: 8 → 7 Setzungen. Das ist eine Abgrenzung, keine Herleitung.
2. **Liste nach Art ordnen:** drei Messzahlen (φ, m_τ, Δm²₃₁; Einheit m_Z), dann Lesarten und Bits, in denen Z1, Z2, Z4 stehen. Zahl gleich,
   aber die Aussage „keine frei angepasste stetige Zahl außer drei Messungen“ wird sichtbar.
3. **Ungezählte Posten aus Befund 3 aufnehmen oder den Bereich teilen:** Lepton-Kern (volles Modell) und Brücken-Relationen (m_W, Ω_m, m_τ aus H102,
   H9) getrennt zählen. Das erhöht die Zahl ehrlich; die vier Ein-Feld-Zeilen mit x_H176 wären als abgelöst zu kennzeichnen.
4. **Im nächsten Register m_β und m_ββ auf die eigenen Winkel umstellen** (Befund 4), mit Begründung „Modellfortschritt“.
5. **Test H569 zu Z4** (Normierung der Ströme aus den Generationsfeldern, siehe Befund 6).

## Seed-Liste
Nicht geändert. **Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Register v5.13.0 unverändert.

## Anhang
- `Anhang_A_Register_Eingaben.md`: jede Registerzeile mit ihren Eingaben, Elastizitäten, Fundstellen.
- `Anhang_B_Seed_Digest.md`: je Eintrag Tests, Urteile, Gleichwertigkeiten, Restform; gestrichene Einträge; Gesetztes ohne Seed-Nummer.
- `k838_mbeta_eigene_winkel.py`, `k838_out.txt`.
