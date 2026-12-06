# Ergebnis H511 · Die Kern-Relation legt als eigene Gleichung die Kerne nicht fest: Nur die Winkelsumme ist bestimmt, und allgemein gibt es Lösungen außerhalb der Stromrichtung

Datum 06.12.2026. Anlass: Wahl des Autors nach H510 (06.12.2026, 17:47 MEZ, Karte „Eigene Gleichung der Kerne (H511)“). Vorab `Vorab_H511.md` (Commit bfe9d4a auf dem
Thread-Zweig, vor der Rechnung; unverändert). Rechnung `k742_kern_gleichung_h511.py` mit Ausgabe `k742_out.txt` und `k742_err.txt` (leer; Python, numpy, scipy, etwa 3 min),
Gegenprobe `k742b_gegenprobe.wl` mit Ausgabe `k742b_out.txt` (Wolfram Language über den Wolfram-Evaluator, exakt bei (N), δ = π/12; von Hand übertragen),
Fundstellen `k742_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: Sonnet-Subagent. H511 gehört zu keiner Runde
(nächste v5-r32).

## Urteil: widerlegt (Klausel „E1 hat eine Lösungsfamilie, die nicht in Stromrichtung liegt“; K1 nicht erfüllt)
- **Im Kopien-Feld-Ansatz** X_c = u(θ_c, q_c) löst jede gefundene Lösung (2000 von 2000 Starts, alle vier Fälle ℓ = ±1, δ = π/12 und π/12 − φ) die Gleichung mit einem
  quaternionischen Richtungstripel. Festgelegt ist aber **nur die Winkelsumme** θ₀ + θ₁ + θ₂ (90° mod 180° bei π/12, 76,394° bei π/12 − φ); zwei Winkel bleiben frei, dazu
  die G₂-Richtungswahl (lokale Dimension 13, davon 11 G₂-Bahn). Die Kerne K_c aus H295/H510 liegen in dieser Familie, sind aber ein Punkt unter vielen (Wolfram: verschobene
  Winkel (ε₁, ε₂, −ε₁ − ε₂) lösen exakt, andere Winkelsumme nicht).
- **Allgemein** (X_c ∈ 𝕊, ‖X_c‖ = 1) gibt es eine Familie (lokale Dimension 16), deren Lösungen keine Kopien-Felder sind, also nicht in Stromrichtung liegen; aus ihnen
  lassen sich keine Generationsfelder rekonstruieren (E2: 0 Lösungen).
- **E2:** Selbst zu K_c sind die Generationsfelder nicht eindeutig (in (N) eine stetige Familie, in (G) zwei Tripel). ℓ und Lage passen zusammen (ℓ = +1 ↔ (N), −1 ↔ (G)),
  aber nur für das gemeinsam gewählte Paar; ℓ legt die Lage hier nicht selbst fest.
- **E3:** Festgehaltenes X gibt nur Teil 1 (T, C ≤ 10⁻³³), aber das gilt für **jedes** feste X, auch einen Zufallsvektor. Die Unabhängigkeit ist nur gesetzt; als Hilfsgröße
  eliminiert (X = gX(c)) kommt exakt H509 zurück.
- **K4:** „Biquaternion kernel“ nur als Definition (`v470/10_sphaera_and_physics.tex:126`, `v480-post-release-layers.tex:780–815`); H242-Einbettung und H295-Relation nur
  als hergeleitete Identitäten. Keine Feld-, Bewegungs-, Wirkungs- oder Zwangsgleichung für eigene Kerne.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K0 | K_c löst E1 bei passendem ℓ (Rest ≤ 2,2·10⁻¹⁵, Wolfram 0); falsches ℓ Rest 2 (exakt). Hubbard-Stratonovich mit freiem X = H509-Hesse (7,3·10⁻¹⁶). | exakt |
| K1 (a) | Kopien-Felder: Familie, lokale Dim 13 (G₂ 11 + 2 Winkel), Winkelsumme fest, Richtungen quaternionisch; K_c in der Familie. | gerechnet, Wolfram Stichproben |
| K1 (b) | allgemein: Familie lokale Dim 16, keine Lösung ein Kopien-Feld (obere Halbnorm 0,05–0,999). | gerechnet |
| K2 | X = K_c(N): stetige Familie von U-Tripeln (Lage (N)); X = K_c(G): 2 Tripel; Nicht-K-Lösungen: keine U. | gerechnet (40 Starts je X) |
| K3 | Festes X: nur Teil 1 (auch Zufallsvektor); eliminiertes X: H509. | exakt |
| K4 | nur Definition und Identitäten, keine Kern-Gleichung. | Wortlaut |

## Was das heißt
1. **Die Kern-Relation ist eine Bedingung an die Summe, nicht an die einzelnen Kerne.** Sie ist dieselbe Schlussregel wie in H242 (Phasensumme ≡ 0 mod π), um 6δ verschoben.
   Die Einzelwinkel, und damit der Versatz 3δ jedes Kerns gegen sein Generationsfeld, folgen aus ihr nicht.
2. **Eigene Kerne bringen den Winkel nicht.** Der Winkel θ_ab kommt nur daher, dass K_c aus U_a und U_b gebildet ist (H510). Nimmt man die Kerne als eigene Felder, ist dieser
   Zusammenhang gerade gekappt, und die Gleichung allein ersetzt ihn nicht.
3. **Festhalten ist billig:** Jedes festgehaltene Feld gibt nur Teil 1. Die reine Strom-Kopplung braucht also nicht nur „Hintergrund“, sondern genau K_c = U_aU_b; beides
   zusammen ist die Setzung.
4. Die Kette H504–H511 („nur Ströme“) endet damit bei: reine Strom-Kopplung ⇔ Symbol der Feldgleichung am Produkt-Kern K_c = U_aU_b, als Hintergrund gehalten. Gesetzt sind
   „Hintergrund“ und die Wahl genau dieses Kerns; der Bestand gibt keine Gleichung, die beides erzwingt.
5. OP4 bleibt offen und wird nicht als geschlossen dargestellt.

## Hergeleitet / gesetzt / nur umbenannt / rückwärts bestimmt / nicht blind
- Hergeleitet: Winkelsumme der Kerne fest, Einzelwinkel frei (numerisch, Wolfram an Stichproben); Kopien-Feld-Lösungen quaternionisch; Hubbard-Stratonovich-Rückfall (exakt).
- Gesetzt: Ansatz Kopien-Feld bzw. allgemein, Normierung, Symmetrie-Katalog.
- Nur umbenannt: „Kern als eigenes Feld“ ⇔ „Hintergrund“ (H510) ohne neue Gleichung.
- Rückwärts bestimmt: nichts.
- Nicht blind: K0, K3 in der Form. Blind: K1, K2, K4.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). S4 (Lage) nicht berührt: ℓ legt die Lage nicht selbst fest. Register unverändert.

## Grenzen
- Lösungsfamilien nur über Zufallsstarts (je 2000) und Tangentialrang; weitere Zweige nicht ausgeschlossen. E2 nur 40 Starts je X.
- Wolfram nur Stichproben bei (N), δ = π/12.
- K4 durch Stichwortsuche.

## Mögliche nächste Frage (nicht gerechnet)
Die Kette ist an einem Endpunkt: Die reine Strom-Kopplung braucht die Setzung „Symbol am Produkt-Kern als Hintergrund“. Naheliegend ist jetzt, die Befunde H503–H511 als
Runde festzuhalten; eine neue Rechnung bräuchte eine neue Zutat (etwa eine Dynamik der Kerne über die Feldgleichung D_θ selbst).
