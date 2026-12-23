# Gegenlesen 2 (Angriff) zu `beweis_v5_r158.tex`

Gegenleser: Modell-Instanz (Claude Opus 5.6), kein Mensch. Eigene Implementierung, die k916-Skripte und das andere Gegenlesen
wurden nicht gelesen. Skript `gegenlesen_2_pruefung.py`, Ausgabe `gegenlesen_2_out.txt` (166 PASS, 0 FAIL, etwa 7 min).

**Ergebnis: kein Fehler, keine Lücke, kein Gegenbeispiel gefunden.** Vier Kleinigkeiten (unten).

## Gerechnet (exakt in ganzen Zahlen, außer wo „float“ steht)

1. **Implementierung:** |xy| = |x||y| in A_3, e_x e_y = ±e_{x⊕y} für k = 0..6, 336 geordnete Nullteilerpaare e_i ± e_j in A_4.
2. **Lemmata 4 bis 8, k = 0..6** (Lemma 7 ab k = 1): je 6000 Tripel (1500 zufällig, 4500 bösartig: 0, reell, Basis, u, Anteile längs u,
   e_i ± e_j, abhängige und konjugierte Paare; ab k = 4 dazu 600 echte Nullteilerpaare). Alle Aussagen, (*) in allen vier Fällen und
   die Blockformel aus Lemma 8 (direkt in A_{k+1}) ohne Verletzung.
   Voraussetzungen nötig: mit w ∉ D brechen 7(c), (d) ab k = 1 und 7(e) ab k = 2; 5(c) bricht ohne „b rein“ ab k = 2, p² = −|p|² ohne
   „p rein“ ab k = 1.
3. **Zwischengleichungen von (B), k = 2..6**, mit |a|² mitskaliert: a(au) = −|a|²u, (a,u,u) = 0, (a,u,b′) = u(ab′) − (ab′)u,
   Orthogonalität von H, ax ∈ D und xa = −ax auf H^⊥, (a,x,u) = −2u(ax), (a,x,ã) = −2u(a(ax)),
   (a,x,b) = 2u(s a(ax) − q ax), ⟨a(ax),ax⟩ = 0: alle ohne Verletzung, auch in den je über 300 Fällen mit ax = 0, a, x ≠ 0
   (k = 4, 5, 6). Mit x ∈ D statt x ∈ H^⊥ ist (a,x,u) = −2u(ax) falsch, H^⊥ ist also nötig.
   Aus ab′ ∈ span{1,u}, (a,a,b) = 0 und b ⟂ 1, a folgt b ∈ span{ã, u}: der Lösungsraum ist für 89, 265, 191 Elemente a ∈ D
   (n = 3, 4, 5) exakt 2-dimensional und gleich span{ã, u}.
4. **Gegenbeispielsuche zu (B):**
   - Für festes a ist b ↦ S_{a,b} linear, ein exakter Rang erfasst also alle b zugleich. Kern immer genau span{1, a} für 105, 281, 175
     reine a (n = 3, 4, 5; alle Basiselemente, alle bzw. bei n = 5 120 der e_i ± e_j, Quaternionen-Tripel, Zufall). Kontrolle n = 2: Kern ganz A_2,
     das Verfahren findet also Gegenbeispiele, wo es sie gibt.
   - Der kleinste Singulärwert von S_{a,b} taugt nicht als Maß, weil S(1) = S(a) = S(b) = 0 stets gilt; gemessen ist ‖S‖_F².
     Minimiert über orthonormale a, b (float, 10/40/12 Starts): 16,0; 16,0; 8,0 für n = 3, 4, 5, nie nahe 0. Lokale Suche, keine Schranke.
   - Familie b = −sã + qu mit |s|, |q| ≤ 3: exakt ‖S‖_F² = 4(q²|a|²(2ⁿ−4) + s² Σ_{H^⊥}|a(ax)|²); kleinster normierter Wert 16, 48, 112.
5. **(A), direkt in A_{n+1}:** 3700, 52 276, 13 200 Paare (n = 3, 4, 5), davon 1048, 1024, 621 alternativ, 0 Abweichungen in beiden
   Richtungen. Darin 0, 552, 323 abhängige, nicht alternative Paare. Kontrolle n = 2: 356 Abweichungen, n ≥ 3 ist also nötig.
6. **Folgerung 9 (float):** 3 von 3, 9 von 15, 27 von 255 Kopien (n = 4, 5, 6) bestehen aus alternativen Elementen, alle mit vollem Träger;
   3^{n−3} bestätigt. Die Affinität der Phase habe ich nicht eigens gerechnet.

## Logik, Schritt für Schritt von Hand nachgerechnet

- **Lemma 4:** Der Induktionsschritt braucht beide Gleichungen für A_k; die zweite folgt auf jeder Stufe aus der ersten. In Ordnung.
- **Lemma 5:** Die Reduktion auf reine x, y stimmt (reelle Einträge fallen heraus; x = (a,b) rein heißt nur a rein, b beliebig).
  (b) und (c) werden im Schritt nur für A_k benutzt. Alle vier Fälle von (*) stimmen; der vierte braucht nur, dass d′b′ + b′d′ reell ist.
- **Lemma 6:** stimmt, auch für die Orthonormalbasis mit 1, a, ã, u.
- **Lemma 7, 8:** Formeln und Konjugationen von Hand bestätigt; kein Gebrauch außerhalb der Voraussetzungen (in (B) liegen a, b′, x, ax in D).
- **(B):** a ∈ V mit a ⟂ u existiert auch, wenn u ∈ V; S_{v,w} = 0 auf ganz V folgt aus Bilinearität und S_{w,v} = −S_{v,w}. q = 0 und
  s = 0 sind beide abgedeckt. Es wird nirgends durch ax geteilt oder Nullteilerfreiheit benutzt. Der Widerspruch ist 4 gegen
  2ⁿ ≥ 8; für n = 2 ist H = A_2 und es gibt keinen Widerspruch, wie es sein muss. Der Fall n = 3 läuft ohne Sonderweg.
- **(A):** Die Fälle a = 0 und b = 0 sind abgedeckt, beide Richtungen vollständig.
- **Hilfsmittel:** nur Verdopplungsformel, Lemma v5-r155.3 (samt „Consequences“ am Ende seines Beweises), lineare Algebra. Alternativität
  von 𝕆 (F1) kommt in (A) und (B) nicht vor.
- **Folgerung 9:** v5-r157 benutzt den zitierten Satz nur im Induktionsschritt, für p⊗w, p⊗w′ mit imaginären Einträgen und j ≥ 3; das ist
  genau (A). Die Definition von „alternative element“ ist dieselbe. Der Oktonionen-Schritt ist (B) für n = 3. F1 bleibt für den
  Anfang j = 3 nötig, das steht so im Text.

## FEHLER
Keine gefunden.

## LÜCKEN
Keine gefunden.

## KLEINIGKEITEN (ohne Einfluss auf die Gültigkeit)
1. Lemma 5(b): „applied to x+z, x and z“ sagt nicht, dass y der feste mittlere Eintrag ist; besser (x+z, y, x+z) = 0 ausschreiben.
2. (B), „The form of b“: b′ ∈ D gilt, weil b rein ist und der Anteil längs u abgezogen wird; ein halber Satz würde helfen.
3. (B), Schluss: „So s a(ax) = q ax. Taking the inner product with ax“: benutzt wird ⟨a(ax), ax⟩ = 0; das kann man hinschreiben.
4. (B) ist in Morenos Arbeit ein Schritt des Beweises, nach der Beschreibung in v5-r157 nicht der Wortlaut von Theorem 3.3.
   Die Überschrift „Moreno's Theorem 3.3“ passt also nur zu (A). Morenos Arbeit selbst habe ich nicht eingesehen.

## Nicht geprüft
- Morenos Originaltext und die Literatur; ob der Beweis neu ist.
- n ≥ 6 für die Gegenbeispielsuche und n = 7 für die Folgerung; dort trägt nur der Beweis.
- Die übrigen Teile von v5-r157 und v5-r155 (nur der Abschnitt „Alternative elements“ und Lemma v5-r155.3 gelesen).
- Keine formale Prüfung (Lean).
