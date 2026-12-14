# Ergebnis H598 (k871): Ist T in der Zeit des Bestands (S6) ein eigenes Feld?

Stand 14.12.2026. Vorab-Notiz `Vorab_H598_T_eigenes_Feld_S6.md`, Commit 257b224b, vor der Rechnung. Modell: Claude Opus 5.5
(Claude-Code-Cloud-Thread, Denktiefe nicht dokumentiert). Auftrag des Autors nach H597: „dann schau mal ob es ein feld ist“.

## Urteil: widerlegt (nach der Vorab-Regel; Teil b nicht blind, Teil a blind)

In der Zeit des Bestands (S6: Zeit = Fluss von G, Einheit I = R(e₈), Energie H_S = I·G) ist T **kein eigenes Feld**. J_B ist
bezüglich I antilinear und lässt H_S fest. H_S ist auf ganz 𝕊 positiv definit. Das J_B-Bild ist ein Zustand desselben Felds mit
derselben positiven Energie (Variante 2, H78/H79, Antiteilchen-Lesart wie H444 C).

## Befunde

- **a (blind, exakt, zwei Werkzeuge):** R8 vertauscht mit L8, aber mit keinem L(eᵢ) und keinem L(e_{i+8}), i = 1…7
  (‖[R8, L]‖ = 6,928 je Einheit). Auf dem Gitter von 721 Punkten in [0, 2π] gilt [R8, L_j(θ)] = 0 nie, Wolfram: für kein θ.
  Mehr noch: der Kommutant der acht Einheiten von D_θ ist bei jedem geprüften θ nur ℝ·1 (Python θ = 0, π/6, 0,7; Wolfram θ = 0
  exakt). Das ist Cl(8) ≅ M₁₆(ℝ), irreduzibel auf 𝕊. **D_θ hat keine innere komplexe Struktur.** Die Minkowski-Lesart x₀ = it
  (H318) braucht ein äußeres ℂ, wie in H270 und H597. Die Zeit von D_θ (∂₀) und die Zeit des Bestands (Fluss von G) sind
  verschiedene Strukturen.
- **b (exakt, nicht blind):** {J_B, R8} = 0 und {J_B, G} = 0, also J_B H_S J_B = H_S. H_S ist symmetrisch mit Eigenwerten ½ (14-fach)
  und 3/2 (2-fach), positiv definit (H404 bestätigt). Dasselbe gilt für X, J_L, C16 und L8: alle lassen H_S fest, keiner kehrt sie um.
  J_B, X, C16 sind I-antilinear, J_L und L8 I-linear.
- **c:** Exakt ausgeschlossen, weil H_S positiv definit ist. Die Zufallssuche (2000 I-invariante V der Dimension 2–8) findet 0
  Zerlegungen, kleinster Eigenwert 0,5. Kontrolle: Eine indefinite Form (H_S·C16 symmetrisiert, Signatur (8, 8)) würde J_B
  umkehren. Sie ist aber nicht die Energie des Bestands.
- **d:** Da a nicht gilt, ist H_I(k) = R8·Σk_jL_j nicht symmetrisch, mit komplexen Eigenwerten. In der äußeren ℂ-Lesart von H597
  ist H_S auf beiden Zweigen ±|k| positiv (kleinster Wert 0,5). Einen negativen Zweig in der Bestandsenergie gibt es nicht.

Python: 10 PASS, 0 FAIL (`k871_out.txt`). Wolfram W1–W8 stimmen überein (`k871b_out.txt`).

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (exakt): die Antilinearität von J_B bezüglich I, die J_B-Geradheit von H_S und das Fehlen einer inneren komplexen
  Struktur, die mit D_θ vertauscht.
- Gesetzt: S6 als Zeit des Bestands (I = R(e₈) bei c > 0) und H_S als Energie. Mit c < 0 ist I = −R8, und das Urteil bleibt gleich.
- Nachträglich, kein Befund: Die Klein-Gruppe teilt sich unter I in I-lineare Elemente (J_L, L8) und I-antilineare Elemente (J_B, X, C16).

## Folgen

- Zusammen mit H596 und H597: Ein T mit negativer Energie gibt es nur unter der gesetzten Lesart H77 B, oder mit einer Energie, die
  nicht H_S ist. In der Zeit des Bestands gibt es kein solches T. **H77 Lesart B steht damit gegen S6.** Das ist als Spannung zu
  führen und in der Seed-Liste vermerkt.
- Der Deckel u² = 0 (H559/H74) braucht T mit negativer Energie. Unter S6 hat er keinen Träger, solange T nicht ein eigenes Feld mit
  anderer Zeit ist.
- Möglicher Folgetest (keine Empfehlung): Welche Zeit nimmt die Stelle (H74/H559)? Ist es ∂₀ von D_θ mit äußerem ℂ (dort ist T
  ein Zweig) oder der Fluss von G (dort ist T kein eigenes Feld)? Gibt es eine Bestandsaussage, die beide Zeiten gleichsetzt?

## Seed-Liste

Gleich (6 Zahlen, 1 Bit, 8 Setzungen). Das T-Vorzeichen hat keine eigene Zeile. Vermerkt wird die Spannung „H77 Lesart B gegen S6“.
u² = 0 bleibt gesetzt. Register v5.13.0 unverändert. OP1–OP5 offen.

## Grenzen

- Nur die Bestandsenergie H_S, also die erste Ordnung des Flusses von G. Eine Energie zweiter Ordnung (E₂) wurde nicht als
  Bestandszeit geprüft.
- Kommutant nur bei drei θ numerisch und bei θ = 0 exakt geprüft. Allgemein folgt er aus der Irreduzibilität von Cl(8).
- Nur reelle Zerlegungen von 𝕊, kein Feld auf mehreren Kopien (zwei Spin-Lifts).
