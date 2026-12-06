# Ergebnis H510 · Als festes Feld genommen gibt der Kern K_c = U_aU_b genau die reine Strom-Kopplung; der Bestand führt die Kerne aber nicht als eigene Felder

Datum 06.12.2026. Anlass: Wahl des Autors nach H509 (06.12.2026, 17:36 MEZ, Karte „Strom als Hintergrund (H510)“). Vorab `Vorab_H510.md` (Commit 6882442 auf dem
Thread-Zweig, vor der Rechnung; unverändert). Rechnung `k741_strom_hintergrund_h510.py` mit Ausgabe `k741_out.txt` und `k741_err.txt` (leer; Python, numpy, etwa 8 s),
Gegenprobe `k741b_gegenprobe.wl` mit Ausgabe `k741b_out.txt` (Wolfram Language über den Wolfram-Evaluator, exakt bei (N), δ = π/12; von Hand übertragen),
Fundstellen `k741_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: Sonnet-Subagent. H510 gehört zu keiner Runde
(nächste v5-r32).

## Urteil: trägt teilweise (Klausel „M1 rechnerisch, Bestand führt die Quelle nicht als eigenes Feld“; dazu M3 nur Unterdrückung)
- **M1 rechnerisch erfüllt.** Der Kern K_c = Y_ab = ½[U_a, U_b] (H295, H242) ist exakt u(θ_ab, n_a × n_b) = U_aU_b (Rest ≤ 9·10⁻¹⁶, alle Lagen, beide δ, Wolfram 0).
  L(K_c) auf den Generationsfeldern ist genau Teil 1 aus H509 (Faktor +1, Rest ≤ 5,6·10⁻¹⁷): S 2/3, Ũ 1/3, T, C < 10⁻³², äquivariant. Als fester Vektor hängt K_c nicht
  von den Amplituden ab; als Hintergrund genommen fällt Teil 2 weg, und es bleibt die reine Strom-Kopplung.
- **Aber:** K_c ist aus U_a und U_b gebildet. Gewichtet man ihn mit den Amplituden (c̄_a c_b), ist man exakt wieder bei der Hesse aus H509 mit T und C. Der Bestand führt die
  Kerne nur als Definition und Einbettung (H242, r76.6), ohne eigene Gleichung und ohne Variation (K4). Eine Hintergrund- oder Mittelfeld-Regel für Ströme steht nicht im Bestand.
- **M2 nicht erfüllt:** Keine Größe aus der dritten Generation allein zeigt in n_a × n_b bei θ_ab (bester Überlapp in (N) 0,707, in (G±) 0,966 = cos 15° bzw. 0,990; nie 1).
- **M3:** Ist der Strom über N gleich gebaute Beiträge summiert, nimmt ‖Teil 2‖/‖Teil 1‖ exakt wie 1/N ab (Exponent −1,000). Bei N = 16 (Zahl der Zustände im W1-Strom)
  bleiben T 0,04 und C 0,025 (Brannen komplex) bzw. T 2,6·10⁻⁵, C 3,9·10⁻⁴ (ω-Zustand). Unterdrückung, kein Verschwinden.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K0 | k740 reproduziert (Rest 2·10⁻¹⁴); k512 hat dieselben Konventionen; K_aK_b = ℓ·exp(6δ·2G)K_c (Rest 1,4·10⁻¹⁵; ℓ = +1 in (N), −1 in (G±)). | exakt |
| K1 (i) | K_c = u(θ_ab, n_a × n_b) = U_aU_b, Faktor +1. | exakt, Wolfram 0 |
| K1 (ii) | L(K_c) komprimiert = Teil 1 (R_ab), S 2/3, Ũ 1/3, T, C < 10⁻³², Π-äquivariant (≤ 1,2·10⁻¹⁶). | exakt |
| K1 (iii) | K_c fest (amplitudenfrei); mit c̄_a c_b gewichtet = H509-Hesse (T 0,29, C 0,18 im Brannen-Zustand). | exakt |
| K2 | Katalog bis 1444 Produkte: kein Überlapp 1; (N) 0,707; (G±) 0,966 bzw. 0,990. Benannte Operatoren in (N) 0 (n_a × n_b ⟂ n_c). | gerechnet, Wolfram (N) |
| K3 | Hesse = N·Teil 1 + Teil 2, Verhältnis ∝ 1/N exakt; N = 16 siehe oben. | exakt |
| K4 | H242: Kerne als Definition/Einbettung, keine Gleichung; H264/H293: Herleitung fehlt; Hintergrund nur als offene Frage (H509); Kondensate ohne Generationsbezug; `Winkelbindung.md:3` Modellannahme. | Wortlaut |

## Was das heißt
1. **Die reine Strom-Kopplung hat eine genaue Form:** Die Generationen a und b koppeln über das feste Kern-Objekt K_c = U_aU_b, und zwar so, als wäre K_c ein eigenes Feld,
   das man in der Variation festhält. Dann ist die Kopplung genau „Symbol = Strom“ aus H508, nur S + Ũ, äquivariant, mit dem richtigen Winkel θ_ab.
2. **Was gesetzt bleibt:** dass K_c ein eigener Freiheitsgrad ist (nicht mit den Amplituden der Generationen variiert). H242 hat die Kerne den Sektoren zugeordnet, aber
   keine eigene Gleichung gegeben. Die Frage verschiebt sich damit auf: Haben die Kerne eine eigene Dynamik?
3. **Viele Zustände helfen nur teilweise:** Mit 16 Beiträgen (W1-Strom) wird der störende Teil um 1/16 kleiner, verschwindet aber nicht.
4. OP4 bleibt offen und wird nicht als geschlossen dargestellt.

## Hergeleitet / gesetzt / nur umbenannt / rückwärts bestimmt / nicht blind
- Hergeleitet (exakt): K_c = U_aU_b = u(θ_ab, n_a × n_b); L(K_c) = Teil 1; Unterdrückung ∝ 1/N.
- Gesetzt: K_c als festgehaltener Hintergrund (eigener Freiheitsgrad), Hermitesche Form aus H509, endlicher Operatorkatalog in M2.
- Nur umbenannt: „Symbol = Strom“ ⇔ „Kern K_c als eigenes Feld“ (nachträglich).
- Rückwärts bestimmt: nichts.
- Nicht blind: K0, K3 in der Form. Blind: K1, K2, K4.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt, keiner kommt hinzu. Register unverändert.

## Grenzen
- Wolfram nur für (N), δ = π/12 (K1 (i), K2 bestes O).
- M2: endlicher Katalog, ohne Operatoren mit stetigem Winkel (etwa exp(a·G)); ein solcher könnte den Überlapp in (G±) auf 1 bringen, ist aber kein Ein-Generationen-Bild ohne Winkelwahl.
- K4 durch Stichwortsuche; Synonyme wie „frozen“, „spectator“ nicht systematisch gesucht.

## Mögliche nächste Frage (nicht gerechnet)
Haben die Kerne K_c im Bestand eine eigene Gleichung, etwa als Felder der Kern-Geraden mit der Relation K_aK_b = ℓ·exp(6δ·2G)K_c als Bewegungsgleichung oder Zwangsbedingung,
sodass sie unabhängig von den Generationsamplituden variieren?
