# Ergebnis H507 · Der Zwei-Kopien-Term L(U_a)L(U_b) koppelt in der Lage der Daten äquivariant und nur über Ströme, steht aber nur als Struktur im Bestand

Datum 06.12.2026. Anlass: Wahl des Autors nach H506 (06.12.2026, 11:51 MEZ, Karte „Zwei-Kopien-Term suchen (H507)“). Vorab `Vorab_H507.md` (Commit 5cb05ee auf dem
Thread-Zweig, vor der Rechnung; unverändert). Rechnung `k738_zwei_kopien_h507.py` mit Ausgabe `k738_out.txt` und `k738_err.txt` (leer; Python, numpy, sympy),
Gegenprobe `k738b_gegenprobe.wl` mit Ausgabe `k738b_out.txt` (Wolfram Language über den Wolfram-Evaluator, exakt, von Hand übertragen; (N) bei δ = π/12), Fundstellen
`k738_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: Sonnet-Subagent. H507 gehört zu keiner Runde (nächste v5-r32).

## Urteil: trägt teilweise (Klausel „erfüllt, steht aber nur als Struktur im Bestand“)
- **(A) L(U_a)L(U_b) koppelt in (N)** (und ebenso in (G±)): Die Kompression sitzt genau auf der Kante {a, b}, ist antisymmetrisch und äquivariant unter dem
  Kopien-Umlauf τ = ψ∘g (Rest ≤ 2,5·10⁻¹⁶). Die Dublett-Summe gibt S 5/9 und Ũ 4/9, T und C < 10⁻³¹. Das Kriterium „koppelt in (N)“ ist erfüllt.
- **Im Bestand steht L_x L_y aber nur als Struktur** (Leck-Scherung für Nullteiler x·y = 0, H287/H289), nicht als Term einer Feldgleichung oder Wirkung. H287 sagt
  wörtlich, dass ein Produkt L_x L_y als Erzeuger der Feldregel „nicht im Bestand“ steht.
- (B) Assoziator-Operator und (C) Antikommutator zweier Kopien-Feldgleichungen komprimieren zu null; (C) Kommutator fällt bei k = n auf (A) zurück. (D) Die Wirkung W1
  ist eine Ein-Feld-Wirkung ohne Generationsindex.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K0 | τ U_k = U_{k+1} in allen Lagen und beiden δ (Rest ≤ 8·10⁻¹⁶; τ³ = 1, Automorphismus-Defekt ≤ 7·10⁻¹⁶); in den Koordinaten der U_k ist Π die zyklische Permutation ohne Vorzeichen. Werte von k737 für L(U_a)L(U_b) reproduziert (Abweichung 0). | exakt |
| K1 (A) | Kompression von L(U_a)L(U_b), a ≠ b: nur Einträge (a, b), (b, a) = ∓1, ‖H‖² = 2; S 2/3, Ũ 1/3, T, C < 10⁻³²; a = b: −1 (Eins). Gleich in (N), (G+), (G−) und für δ = π/12, π/12 − φ. | exakt, Wolfram gleich ((N)) |
| K1 (B) | L(U_a)L(U_b) − L(U_aU_b): Kompression 0. L(U_aU_b) allein ist auf den Generationsfeldern gleich (A). | exakt, Wolfram gleich |
| K1 (C) | Bei k = n_a, k′ = n_b: {H_θa, H_θb} = 0, [H_θa, H_θb] = 2·(A). Mit Zufallsimpulsen: Antikommutator mit T- und C-Anteilen (z. B. T 0,26, C 0,51), Kommutator S + Ũ; dort nicht äquivariant (Rest 2 bis 5). | gerechnet |
| K2 | Äquivarianz (A), L(U_aU_b), [H_a, H_b] (k = n) mit Π zyklisch: Rest ≤ 2,5·10⁻¹⁶. Dublett-Summe Σ_c ⟨u, u_c⟩ Op (Kante gegenüber c und Kante durch c): äquivariant (≤ 5·10⁻¹⁶); allgemeines J: S 0,5556, Ũ 0,4444, T, C < 10⁻³¹; orthogonales J: S 0,4444, Rest 0,111. Mit der Zirkulanten-Matrix km.T statt Π nicht äquivariant (1,4 bis 3,3). | exakt, Wolfram gleich ((N)) |
| K3 | (A) nur als Scherung für Nullteiler (H287 :16, :18); H287 :55: „Dass ein Durchgang durch zwei Wände (ein Produkt L_x L_y) Erzeuger der Feldregel sein darf, steht nicht im Bestand.“ (B) Assoziator nur als Abbildung bei x·y = 0 und als konstante Energie (H289). (C) kein Kreuzterm, D_θ je Kopie (H270). (D) W1 Ein-Feld-Wirkung ohne Generationsindex. | Wortlaut |

## Was das heißt
1. **Ein Zwei-Kopien-Term liefert genau die Kopplung, die H506 fehlte.** L(U_a)L(U_b) verbindet in der Lage der Daten die Generationen a und b, nur auf ihrer Kante,
   äquivariant unter dem Kopien-Umlauf und nur über Ströme (mit Ũ als gemeinsamem Anteil). T und C treten nicht auf.
2. **Auf den Generationsfeldern ist der Zwei-Kopien-Term ein Ein-Kopien-Term.** Weil der Assoziator dort verschwindet, gilt L(U_a)L(U_b) = L(U_aU_b). U_aU_b liegt in der
   dritten Kopie bei 2πc/3 + 2δ in der vierten Richtung n_a × n_b (H505). Nachträglich, nicht im Kriterium: Die Kopplung ist also das Symbol L(V) der Feldgleichung D_θ,
   aber mit V in der Richtung des Stroms, nicht in der Richtung eines Generationsfeldes. H506 hatte V nur im Raum der Generationsfelder genommen.
3. **Was fehlt:** Der Bestand nennt weder L_x L_y als Term noch eine Feldgleichung, deren Symbol in der Stromrichtung (vierte Richtung, Kopie um 3δ gegen das Feld versetzt)
   auf die Generationsfelder wirkt. Lesart C1 bleibt damit Lesart; sie hat jetzt aber eine genaue Form im Bestand der Algebra: L(U_aU_b) auf den Generationsfeldern.
4. Mit Zufallsimpulsen bringt der Antikommutator zweier Kopien-Feldgleichungen T und C herein; nur bei Impulsen entlang der Generationsrichtungen (k = n) verschwindet er.
5. OP4 bleibt offen und wird nicht als geschlossen dargestellt.

## Hergeleitet / gesetzt / nur umbenannt / rückwärts bestimmt / nicht blind
- Hergeleitet (exakt): Kompression, Träger und Äquivarianz von (A); Assoziator null auf den Generationsfeldern; (C) bei k = n.
- Gesetzt: die Kompression als Lesart der Kopplung, S8 (A ↦ iA), Impulse k = n in (C).
- Nur umbenannt: C1 ⇔ „Symbol der Feldgleichung in der Stromrichtung, auf die Generationsfelder gewirkt“ (nachträglich).
- Rückwärts bestimmt: nichts.
- Nicht blind: K0. Blind: K1, K2, K3.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt, keiner kommt hinzu. Register unverändert.

## Grenzen
- Wolfram nur für (A), L(U_aU_b), (B) in (N) bei δ = π/12; (C) und die Zerlegung nur in Python.
- (C) mit Zufallsimpulsen je Paar eigene Ziehung, Äquivarianz dort nicht definiert.
- Fundstellen durch Stichwortsuche; andere Schreibweisen nicht ausgeschlossen.

## Mögliche nächste Frage (nicht gerechnet)
Gibt es im Bestand einen Grund, dass die Feldgleichung der Kopie c in der Stromrichtung n_a × n_b (um 3δ gegen das Feld versetzt) auf die Generationsfelder a und b wirkt,
etwa über die Kern-Gerade der Ströme (H295) oder den 45°-Kern (3δ = 45° bei δ = π/12)?
