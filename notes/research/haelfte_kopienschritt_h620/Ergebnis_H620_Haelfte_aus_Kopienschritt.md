---
test: H620
blind: partial
not_blind: [Teil a stand analytisch fest (v5-r136 und I9-Erkundung vom 21.12.2026), Erzeuger D vor dem zweiten Lauf durch D + Z ersetzt (Nachtrag der Vorab-Notiz; bis dahin lag nur Teil a vor), Nachtrag k893c nachträglich ohne Vorab-Kriterium]
---
# Ergebnis H620: Die Hälfte der Paarüberlappung kennzeichnet den Kopienschritt nicht in der vorab festgelegten Form; die zwei Wandrichtungen hängen ohne Kopienschritt zusammen

**21.12.2026. Vorab-Notiz `Vorab_H620_Haelfte_aus_Kopienschritt.md` (Commit 6c5540b, Nachtrag vor dem zweiten Lauf Commit 15507da).
Skript `k893_test_h620.py`, Ausgabe `k893_out.txt` (abgebrochener erster Lauf: `k893_out_lauf1_abgebrochen.txt`); Gegenprobe
`k893b_gegenprobe.wl`, Ausgabe `k893b_out.txt`; Nachtrag `k893c_nachtrag.py`, Ausgabe `k893c_out.txt`.
Status: H620a erfüllt (nicht blind), H620b nicht erfüllt, H620c nicht erfüllt.**

Urteil: widerlegt (nach Wortlaut der Vorab-Regel, Teil b nicht erfüllt; Mangel der Vorab-Notiz siehe unten).

## Kontrollen

- Python 6 PASS, 2 FAIL (die zwei FAIL sind die Kriterien b und c1, keine Rundungsschwellen: alle Treffer liegen auf 10⁻¹⁵ bei ½).
- Wolfram (15.0.1, MCP-Kernel, Matrizen neu aufgebaut) stimmt in allen verglichenen Größen überein: exakte Werte r(U) = r(U⁻¹) = r(U²) = −½,
  r(D̃) = −1, r(T̂) = −1/15, r(T̂U) = 1/30, r(U D̃ U⁻¹) = ½, r(B U B U⁻¹) = −½, Gram-Matrix und Rang 2; Zählungen der Wortsuche
  3352 / 5978 Wörter, 202 / 1304 Treffer, 714 / 1292 Wandtausch-Wörter (Wertevergleich in `vergleich.json`).
- Zufallskontrolle (2000 Haar-Matrizen, Saat 620): 0 Treffer mit ||r| − ½| < 10⁻³, größtes |r| 0,372, Median 0,046. Geht nicht ins Urteil ein.
- Frame: nur Skalarprodukte im H512-Modenraum, keine Übersetzung nach M; die Übersetzung kann das Urteil nicht ändern, weil keine vorkommt.
- Krypto-/Zufallscheck: nicht gelaufen (keine Folge, kein Zahlentreffer nach Suche außer dem unten genannten Beinahe-Treffer).
- Offengelegt: erster Lauf abgebrochen (D nicht orthogonal, auf dem Kern null); Wolfram-Vorläufe in der 60-s-Grenze bzw. am
  geschützten Symbol `Dt` gescheitert, keine Zahl daraus verwendet.

## Ergebnis

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| a (nicht blind) | U⊗U ist auf Sym²(span(f, l)) die Drehung um 2π/3 in der Ebene {f⊙l, (ff − ll)/√2} und die Eins auf (ff + ll)/√2; r(U) = r(U⁻¹) = −½; ψ₀ + ψ₁ + ψ₂ = 0, Gram-Matrix Rang 2 mit Nebendiagonale −½ | alle Gleichungen exakt | erfüllt (zwei Werkzeuge) |
| b (blind) | 202 von 3352 Wörtern mit e ≡ 0 (mod 3) haben \|r\| = ½ (kürzeste: U D̃ U⁻¹, B U B U⁻¹); kein U-freies Wort hat \|r\| = ½ (0 von 1364); bei e ≢ 0: 1304 von 5978 | kein Wort mit e ≡ 0 hat \|r\| = ½ | **nicht erfüllt** |
| c1 (blind) | A₋E₄ = k·A₊ΩE₄ lösen 1292 Wörter mit e ≢ 0 **und** 714 mit e ≡ 0; kürzestes: Ω = D̃ allein, k = diag(−1, 1), exakt | nur Wörter mit e ≢ 0 | nicht erfüllt |
| c2 (blind) | Suche (Kopienschritt, copy step, Wandrichtung, HC-Port mit Kopie): keine Bestandsstelle außerhalb der I9-Erkundung ordnet Wandrichtungen oder Ports verschiedenen Kopien zu (H571, H576, k842 behandeln Kernphasen der Generationen) | eine Fundstelle | nicht erfüllt |

## Warum es scheitert

- **Mangel der Vorab-Notiz (Teil b):** Die Exponentensumme e ist in der Gruppe der Erzeuger keine wohldefinierte Größe.
  B, C und D̃ kehren den Kopienschritt um: B U B = C U C = D̃ U D̃ = U⁻¹ (exakt, zwei Werkzeuge). Damit ist U D̃ U⁻¹ = U² D̃,
  ein Wort mit e = 0, aber mit zwei wirksamen Schritten. Das war vor der Rechnung nicht bedacht; das Kriterium ist nach Wortlaut verfehlt.
- **Teil c:** Die zwei Wandrichtungen gehen durch den Selektor D̃ auseinander hervor (D̃ V = V X, Tausch der zwei HC-Ports), ohne
  Kopienschritt. Für dieses Wort ist r(D̃) = −1: die Paarzustände der zwei Wandrichtungen sind bis auf das Vorzeichen gleich,
  ihre Überlappung hat den Betrag 1 und nicht ½. Die Hälfte entsteht also nicht aus dem Wechsel der Wandrichtung.

## Lesart

- **Hergeleitet (exakt):** Teil a; die Konjugationsregeln B U B = C U C = D̃ U D̃ = U⁻¹; der Wandtausch A₋E₄ = diag(−1, 1)·A₊D̃E₄ mit r(D̃) = −1.
- **Nachträglich (k893c, ohne Vorab-Kriterium, kein Befund der Vorab-Regel):** Zählt man die wirksame Schrittzahl e′ (Vorzeichen
  des Schritts wechselt hinter jedem B, C, D̃), dann gilt auf allen T-freien Wörtern bis Länge 5: |r| ∈ {0, ½, 1}; |r| = ½ tritt
  nur bei e′ ≢ 0 (mod 3) auf (1290 Wörter; 1272 weitere mit e′ ≢ 0 haben r = 0), bei e′ ≡ 0 nur 0 (678) oder 1 (665). In dieser
  berichtigten Form wäre Teil b auf den T-freien Wörtern erfüllt. Für Wörter mit T̂ ist e′ nicht erklärt (T̂ U T̂⁻¹ ist weder U
  noch U⁻¹); 216 davon haben |r| = ½. Beinahe-Treffer ohne U: |r| = 113/225 = 0,50222 (8 Wörter), Abstand 0,0022, keine Identität.
  Eine Prüfung dieser Form als Test braucht eine neue Vorab-Notiz.
- **Gesetzt bleibt:** dass die zwei Messalternativen sich um einen wirksamen Kopienschritt unterscheiden (bedingter H571-Schritt),
  die Wahl des Paars ψ = f⊙l, die Lesart von r als Restkohärenz zweier Zeiger und das Lorentz-Wörterbuch artanh r.
- **Nur umbenannt:** „Hälfte“ als „wirksame Kopienklasse ≢ 0“ (Teil a zusammen mit dem Nachtrag); das stand der Sache nach schon in
  `i9_hc_relative.md` und `i9_hc_parity.md`.
- **Seed-Liste:** gleich geblieben (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.16.0 unverändert. OP1 bis OP5 offen; für OP5 folgt keine Messvorschrift.
- **Mögliche nächste Frage (nicht gerechnet):** Gibt es im Bestand einen Grund, dass die Wand den Kopienschritt bedingt auslöst
  (ein Schritt in genau einer Alternative)? Der Wandtausch D̃ selbst kehrt den Schritt nur um (D̃ U D̃ = U⁻¹).
