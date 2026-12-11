# Ergebnis H561 (k830): Auch mit Wandprofil ist die Wandkette kein Lösungstyp der Feldgleichung D_θ

**11.12.2026. Vorab-Notiz `Vorab_H561_Wandprofil_in_der_Feldgleichung.md` (Commit f6d36f4b, vor der Rechnung; Teil a im Kern nicht blind,
Teil b und c blind, siehe Vorab-Notiz). Skript `k830_test_h561.py`, Ausgabe `k830_out.txt`. Gegenprobe `k830b_gegenprobe_kurz.wl`, Ausgabe
`k830b_out.txt` (Wolfram, von Hand übertragen). Zwei fehlerhafte erste Läufe sind als `k830_out_lauf1_fehlerhaft.txt` und
`k830_out_lauf2_fehlerhaft.txt` aufbewahrt (Wurzelsuche ohne Gebietsgrenzen bzw. gerundete Wurzel); die Kriterien blieben unverändert.**

**Urteil: trägt teilweise nach dem Wortlaut der Vorab-Regel** (H561a erfüllt, H561b erfüllt, H561c nicht erfüllt). Für die Wandkette selbst
ist der Befund negativ: Ein Wandprofil gibt der Feldgleichung eine Wand-Bedingung, aber nicht die Zahlen der Kette. Auch mit Profil ist die
Kette kein Lösungstyp von D_θ.

## Befunde
**Teil a (erfüllt; im 16-dimensionalen Raum numerisch, Reste ≤ 2,3·10⁻¹⁴; im 2×2-Bild exakt mit Wolfram).** Der 12-dimensionale Unterraum U
hängt nicht vom Profil Θ(ρ) ab (der Θ′-Term vertauscht mit P_U für jedes Θ′, Rest 7,4·10⁻¹⁵; U unabhängig von ω und von |κ|). Auf U gilt
M(ρ) = (ω + iΘ′(ρ)/2)·J_m + (κ/2)·I_w (Vorzeichen s = +1; die Gegenform s = −1 ist falsch). Der Θ′-Term ist −Θ′·G, und auf U ist G = ½·L₈. Das
Profil der Tiefe steht also als ortsabhängiger Imaginärteil der Frequenz in der Wandalgebra. det M|_U = (((2ω + iΘ′)² − κ²)/4)⁶, der
H554-Faktor. Der Drehoperator S(θ) wirkt auf U als diag(e^{−iθ/2}, e^{+iθ/2}), S(2π) = −1. Der 4-dimensionale Rest und der Kern tragen keine
Wand: M|_Rest bleibt im Scan (ω ∈ (0,2; 3), κ ∈ (0,5; 6), Θ′ ∈ (−6; 6)) invertierbar (min |det| = 0,0518), G hat keinen Kern. Wolfram (2×2):
M² = diag(−κ²/4 + (ω + iΘ′/2)², …), det M = −((2ω + iΘ′)² − κ²)/4, passend zum Faktor aus H554.

**Teil b (erfüllt, mit zwei Einschränkungen; siehe Lesart).**
- *P1 (scharfer Knick, geschlossen, zählt in keinem Kriterium).* Zweigwechsel bei Δ = 2·arctan(μ/ω): 0,9273 für κ² = 5 und π/2 für κ² = 8
  (ω = 1), exakt auch in Wolfram (T_bb = 0, dort T_aa = 4/√5 bzw. √2). Die Reflexion ist T_ba ∝ sin(Δ/2) und verschwindet nur bei Δ ≡ 0 (mod 2π).
  Am Null-Punkt κ = 2ω läuft die P1-Lösung gegen Δ = 0 (Δ = 1,171; 0,620; 0,282; 0,089 für κ = 2,4; 2,1; 2,02; 2,002 bei ω = 1).
- *Bedingung A (Lesart A: wörtlich „Reflexionskoeffizient null“).* Für kein Profil eine Lösung mit Δ ≢ 0: 0 Nullstellen bei P2, P3 und P4
  (summiert über die vier abgesuchten (ω, κ)).
- *Bedingung B (Lesart B: Zweigwechsel, links nur die eine Außenwelle, rechts nur die andere).* Nullstellen mit Δ ≢ 0 (mod 2π): P2 22, P3 2, P4 2.
  Für ω > κ/2 (Außenlösungen e^{±λρ}) keine beidseitig abklingende Lösung in den abgesuchten Fällen (P1, P2, P3, P4; kleinster Betrag am Raster
  0,66 bei ω = 1, κ = 1,5; 0,78 bei ω = 2, κ = 2,5).
- *W2 (Rang 1, Übertragung im Feld f parabolisch).* In der zentrierten Form (D1): P2 20, P3 1, P4 2 Nullstellen; in der rohen Vorab-Form (D2, Übertragung
  über das ganze Intervall): P2 2, P3 2, P4 0. Bei P3 und P4 hängt D2 von der Intervalllänge ab (die P3-Nullstelle bei Δ = 3,55545 verschwindet bei
  L/L₀ = 1,1 und 1,3), D1 nicht (Nullstellen bei Δ = 10,70850 für P3 bzw. 2,73406 für P4 bleiben für L/L₀ = 1, 1,1, 1,3).
- *Zählung.* Unter B und W2 haben alle drei Profile P2 bis P4 Lösungen mit Δ ≢ 0 und κ ≠ 2ω (gefunden bei κ/(2ω) ∈ {1,118; 1,324; 1,414; 1,667}, nie
  bei 1). Wortgetreu (A oder rohes W2) sind es 2 von 3 (P2 und P3 über D2; P3 dort nicht intrinsisch).
- *Kodimension.* An allen 40 untersuchten Nullstellen hat die Jacobi-Matrix [Re F; Im F] Rang 2: Kodimension 2 (eine komplexe Gleichung in vier reellen
  Parametern). Bei festem (ω, κ) sind die Lösungen isolierte Punkte in den zwei Profilparametern.

**Teil c (nicht erfüllt).** Bei ω = 1, κ² ∈ {5, 8}, K_ρ = 2:
- *c1 (Rampe, d = ½ ln 3 = 0,5493).* Kein Treffer (Schwelle 10⁻⁶). Für κ² = 5: |r| = 5,40 (A), 0,603 (A2), 1,66 (B), 0,185 (B2); relative Diskriminante
  0,0196 (D2) bzw. 0,0026 (D1). Für κ² = 8: |r| = 1,87; 0,500; 2,00; 0,534; relative Diskriminante 0,126 (D2) bzw. 0,0044 (D1). Wolfram bestätigt:
  |T_ba/T_bb| = 5,3965 und |T_ab/T_aa| = 0,6029 (κ² = 5), 1,8711 und 0,5005 (κ² = 8).
- *c2 (Rampe, d frei in (0,05; 4π]).* 0 Nullstellen in allen Lesarten (auch nicht bei Δ ≡ 0 mod 2π), Zufallserwartung 0. Wolfram (NMinimize): κ² = 5:
  min |T_bb| = 0,0805, min |T_aa| = 1,0987, min |T_ba| = 0,1117; κ² = 8: 0,2756; 1,0487; 0,0707. Also keine Nullstelle bei K_ρ = 2 für irgendeine Tiefe.
- *c3 (P3, P4 mit w ∈ {1, ½ ln 3}, Δ frei in (0, 2π)).* 0 Nullstellen, Zufallserwartung 0, kein Treffer bei Δ ∈ {ln 3, |τ₀|, 2π − |τ₀|, π}.
- Summe der Zufallserwartung c2 + c3 = 0 (Kriterium ≤ 0,05 wäre erfüllt, aber ohne Treffer in c1 bis c3 gilt H561c nicht). Die Zufallserwartung ist null,
  weil mit einem freien Parameter (d bei der Rampe, Δ bei P3 und P4) eine Kodimension-2-Bedingung überbestimmt ist: strukturell, kein Zufallsbefund.
- Die Lösungen der Rampe bei ω = 1 liegen bei K_ρ = ±0,2138 (κ² = 5, d = 7,9296) und ±0,8128 (κ² = 8, d = 3,8425), nicht bei 2 (Wolfram: 7,9296160 /
  0,21376545 und 3,8424543 / 0,81281769).

**Bericht (Teil d, kein Kriterium).**
- Form 2·arctan wie bei τ₀ = −2·arctan(3/√2); μ/ω = 3/√2 hieße aber κ² = 22ω², das ist kein Punkt der Kette. Kein Treffer.
- ω frei bei K_ρ = 2 (Rampe, ω < κ/2): Lösungen bei ω ≈ 0,24 bis 0,93 (z. B. (d, ω) = (1,98; 0,926) bei κ² = 5 in D1, (2,667; 0,626) bei κ² = 8 in B2). Zählt nicht.
- Elliptische Lesart (reelle Rate a statt iω, a = 1): Außenlösung rein oszillierend, Jordan-Block nur bei κ = 0 und K_ρ = 2a. „Reflexionsfrei“ hat dort
  Kurven d = nπ/χ mit χ² = (a − K/2)² + κ²/4 (764 bzw. 691 Nullstellen, Abweichung ≤ 1,3·10⁻¹⁴), an denen die Rampe trivial wirkt (T_φ = ±1); kein Jordan-Block.

## Lesart
- **Hergeleitet (numerisch im 16-dimensionalen Raum, exakt im 2×2-Bild mit Wolfram):** Teil a; die Lösungsmenge von W1-B und W2 für drei Profile
  (Kodimension 2); der Befund c.
- **Gesetzt:** W1 und W2 als Abbilder von „Wand“, die vier Profile, x₀ = it, V1, θ nur von der Tiefe abhängig, Moden konstant in ℓ und m.
- **Nachträglich (kein Befund):** (1) Die Unterscheidung der Lesarten A und B. Die Vorab-Notiz nannte W1 unscharf: Wörtlich „Reflexionskoeffizient null“
  (A) hat für kein Profil eine Lösung mit Δ ≢ 0 (bei P1 exakt: Reflexion ∝ sin(Δ/2)). Die Handformel der Vorab-Notiz, Δ = 2·arctan(μ/ω), gehört zur
  Bedingung „Zweigwechsel“ (B); für ω > κ/2 ist das die beidseitig abklingende Lösung. Das ist eine Berichtigung zur Benennung der Vorab-Notiz; die
  Kriterien wurden nicht geändert, beide Lesarten sind gerechnet und berichtet. (2) Die Unterscheidung D1 (zentriert) und D2 (roh) bei W2: In der
  wörtlichen Form (rohe Übertragung über das Intervall) ist W2 bei P3 und P4 nicht intrinsisch (Abhängigkeit von der Intervalllänge); zentriert ist es
  unabhängig davon.
- **Folgerung:** Ein Wandprofil in D_θ liefert eine echte Wand-Bedingung (Kodimension 2: isolierte Punkte in den Profilparametern), aber an keiner Zahl
  der Kette. Die Tiefenrate 2 und die Tiefe ½ ln 3 werden nicht ausgezeichnet; die Rampe bei ω = 1 hat ihre Lösungen bei K_ρ ≠ 2.

## Bilanz
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); `Seed_Liste.md` nicht geändert. Register v5.13.0 unverändert.
- **Innerhalb der Feldgleichung D_θ** ist damit der letzte offene Kandidat geprüft. H554, H556, H558 und H561 zusammen: D_θ trägt die Wandalgebra
  (sechsfach, auch mit ortsabhängigem Imaginärteil der Frequenz), aber nicht die Kette, weder mit linearem Winkel noch mit Profil. Restannahmen der
  Wandkette unverändert (Verzweigungs-Lesart, „eine Rate“ bzw. Ringrate 2 und Meridianrate, Tiefe ½ ln 3 mit u² = 0, Auswahl k = 4, Drehsinn H540, η nicht gebaut).
- **Offen außerhalb:** der Grund für ε (H559, H560) und die Messvorschriften V8 und V10 (Experiment). H543 und OP1 bleiben offen, OP1 bis OP5 offen.
- Nächste freie Nummern: H562, k831 (H558 bis H561 noch in keiner Runde; nächste Runde v5-r82).

## Kontrollen und Grenzen
Frame und Versatz wie in der Vorab-Notiz: rahmenfrei in 𝕊 und in der Wandalgebra, Wandeinheiten (ω = 1), x₀ = it; kein Vergleich mit Messwerten, das
m_W-Fenster geht in kein Kriterium ein. Grenzen: Raster bei P3 und P4 grob (96 × 10), „leer“ gilt nur im abgesuchten Bereich; ω > κ/2 nur an wenigen
Punkten; vier Profile, zwei Breiten, nur V1. Teil a ist im vollen Raum nur numerisch geprüft (die lange Wolfram-Datei `k830b_gegenprobe.wl`, Sedenionen-Teil, wurde
nicht ausgeführt; ausgeführt wurde `k830b_gegenprobe_kurz.wl`, 2×2-Bild); die Wolfram-Ausgabe ist von Hand übertragen. Die zwei fehlerhaften ersten Läufe
sind aufbewahrt und nicht in die Auswertung eingegangen.

**Modelle:** Hypothese, Kriterien, Gegenprobe und Urteil: Claude Fable 5.2; Rechnung k830 und Buchführung: Claude Sonnet (Subagenten); Denktiefe nicht dokumentiert.

**Nachprüfung zu c2 (nach dem Lauf, eigene kurze Rechnung, kein neues Kriterium).** Die Ausgabe nennt für die zentrierte Form von W2 bei K_ρ = 2 ein kleinstes |F| von 1,6·10⁻⁹ (κ² = 5) bzw. 2,8·10⁻⁹ (κ² = 8), obwohl keine Nullstelle gelistet ist. Das ist der Rand des abgesuchten Bereichs bei d = 0,05: Für d → 0 geht die Übertragung gegen die Einheit, die relative Diskriminante fällt dort glatt gegen null (7·10⁻²⁰ bei d = 0,001) und steigt mit d monoton an (1·10⁻⁷ bei d = 0,1; 7·10⁻⁵ bei 0,3; 2,6·10⁻³ bei ½ ln 3; 0,08 bei d = 1). Es gibt dort keine Nullstelle bei endlicher Tiefe und keinen Treffer.
