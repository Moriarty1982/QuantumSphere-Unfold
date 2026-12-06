# Ergebnis H508 · Der Strom der Feldgleichung zwischen zwei Generationen zeigt genau in die Stromrichtung n_a × n_b und ist bei θ_ab am größten; eine Regel „Symbol = Strom“ fehlt im Bestand

Datum 06.12.2026. Anlass: Wahl des Autors nach H507 (06.12.2026, 12:05 MEZ, Karte „Grund für die Stromrichtung (H508)“). Vorab `Vorab_H508.md` (Commit 7e22205 auf dem
Thread-Zweig, vor der Rechnung; unverändert). Rechnung `k739_stromrichtung_h508.py` mit Ausgabe `k739_out.txt` und `k739_err.txt` (leer; Python, numpy, etwa 12 s),
Gegenprobe `k739b_gegenprobe.wl` mit Ausgabe `k739b_out.txt` (Wolfram Language über den Wolfram-Evaluator, exakt, von Hand übertragen; (N) bei δ = π/12, K0 und K1),
Fundstellen `k739_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: Sonnet-Subagent. H508 gehört zu keiner Runde
(nächste v5-r32).

## Urteil: trägt teilweise (Klausel „K1 erfüllt, Regel nur als Lesart“)
- **K1 erfüllt, exakt.** Der bilineare Strom der Feldgleichung J^μ_ab(θ) = ⟨U_a, Γ_μ(θ) U_b⟩ liegt für jedes θ ganz in der Richtung n_a × n_b (senkrechter Anteil und
  J₈ exakt null) und ist J_ab(θ) = −cos(θ − θ_ab)·(n_a × n_b). Sein Betrag ist bei θ_ab = 2πc/3 + 2δ (mod π) am größten. Das gilt in (N), (G+), (G−), für δ = π/12 und
  π/12 − φ, für L und R gleich (Wolfram exakt für (N), δ = π/12).
- **K2 nicht erfüllt.** Die Kopplung selbst legt die Richtung fest, den Winkel nicht: Nur k in span{n₀×n₁, n₁×n₂, n₂×n₀} koppelt (Rang 3, Kern 5-dim. mit e₈), und
  k = n_a × n_b koppelt für **jedes** θ auf der Kante {a, b} mit derselben Kopplung (S 2/3, Ũ 1/3), nur mit Faktor cos(θ − θ_ab). Äquivarianz lässt jeden gemeinsamen
  Versatz D zu.
- **K3:** Eine Regel „Symbol/Impuls in Stromrichtung“, minimale Kopplung oder „Symbol = Strom“ steht nicht im Bestand. Vorhanden ist nur die Lesart „Kopplung an einen
  Noether-Strom des Kopienkreises“ (H258 :32–34, dort für ∂o/∂δ, nicht für das Bilinear). H390 vermerkt ausdrücklich „kein Noether-Satz“.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K0 | U_aU_b = u(θ_ab, n_a × n_b) (Rest ≤ 7,8·10⁻¹⁶, alle Lagen, beide δ, 6 Paare); Kompression von L(u_θab(n_a×n_b)) = Kompression von L(U_aU_b) (≤ 2,2·10⁻¹⁶). | exakt, Wolfram 0 |
| K1 (i) | Anteil von J außerhalb n_a × n_b: 0 (L und R); J₈ = 0. | exakt, Wolfram 0 |
| K1 (ii) | |J_ab|(θ) = |cos(θ − θ_ab)|, A = 1 (Fit-Rest ≤ 1,2·10⁻¹⁵). | exakt, Wolfram |
| K1 (iii) | Maximum bei θ_ab mod π, Abweichung ≤ 5·10⁻¹⁴° (Wolfram 0). (N), π/12: θ_ab = 90°, 30°, 150° (mod 180°). | exakt |
| K2 | Unterraum der koppelnden k = Spann der drei Stromrichtungen (in (N) e₃, e₆, −e₅); Rang 3, an drei θ Rang 2. k = n_a × n_b: Träger Kante {a, b} bei jedem θ, S 2/3, Ũ 1/3, T, C ≤ 10⁻³⁰; Faktor cos(θ − θ_ab), null nur bei θ_ab + 90°. T, C ≤ 7·10⁻³⁰ für alle 12 000 Zufallspunkte. Familie mit Versatz D äquivariant für jedes D (≤ 1,5·10⁻¹⁵). | gerechnet |
| K3 | Keine Regel; Lesart H258; Winkel 2δ Rechenidentität (H505 :23); Versatz 3δ nachträglich, nicht untersucht (H505 :41–42); Phase −2δ der Ströme „Beobachtung“ (H293 :57–59). | Wortlaut |

## Was das heißt
1. **Strom und Produkt sind dasselbe.** Nachträglich (Kontrolle im Skript, Rest 4,4·10⁻¹⁶): ⟨U_a, L(x) U_b⟩ = ⟨x, U_a Ū_b⟩. Der Strom der Feldgleichung zwischen a und b
   ist die Projektion des Symbols auf das Produkt U_a Ū_b = −U_aU_b. Darum zeigt er genau in n_a × n_b und ist bei der Kopie von U_aU_b (θ_ab) am größten. K1 ist damit
   eine Identität der Algebra, kein neues Prinzip; sie verbindet aber zwei bisher getrennte Bilder: die Kopplung L(U_aU_b) aus H507 ist das Symbol der Feldgleichung,
   ausgewertet am Strom J_ab selbst.
2. **Was die Kopplung schon von sich aus festlegt:** die Richtung. Kein anderes k koppelt die Generationsfelder (H506 war der Fall k im Raum der Felder). Die Stromrichtung
   ist also keine Wahl, sobald überhaupt gekoppelt wird.
3. **Was offen bleibt:** der Winkel θ_ab, also der Versatz 3δ gegen das Feld U_c. Er folgt nur, wenn man fordert, dass die Feldgleichung mit ihrem eigenen Strom koppelt
   (Symbol = Strom, „minimale Kopplung“). Dann ist θ_ab der Winkel größter Kopplung. Diese Regel steht nicht im Bestand; die Lesart H258 kommt ihr am nächsten.
4. OP4 bleibt offen und wird nicht als geschlossen dargestellt.

## Hergeleitet / gesetzt / nur umbenannt / rückwärts bestimmt / nicht blind
- Hergeleitet (exakt): J_ab(θ) = −cos(θ − θ_ab)(n_a × n_b); Richtung der Kopplung aus „koppelt überhaupt“; Strom = Projektion auf U_aŪ_b.
- Gesetzt: Kompression als Lesart der Kopplung, S8 (A ↦ iA), Lage (N) (S4); für θ_ab zusätzlich die Regel „Symbol = Strom“ (nicht im Bestand).
- Nur umbenannt: C1 ⇔ „Feldgleichung koppelt an ihren eigenen Strom“ (nachträglich).
- Rückwärts bestimmt: nichts.
- Nicht blind: K0. Blind: K1, K2, K3.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt, keiner kommt hinzu. Register unverändert.

## Grenzen
- Wolfram nur für (N) bei δ = π/12 (K0, K1); (G±), δ = π/12 − φ, R-Variante und K2 nur in Python.
- K2: „Familie über c“ als (θ + 2π/3, k zyklisch) gelesen; bei anderer Definition könnte die Äquivarianz enger sein.
- Fundstellen durch Stichwortsuche; andere Schreibweisen nicht ausgeschlossen.

## Mögliche nächste Frage (nicht gerechnet)
Lässt sich „Feldgleichung koppelt an ihren eigenen Strom“ als Wirkung schreiben (Term ⟨J, J⟩ bzw. Strom-Strom-Kopplung im Sinn einer Selbstwechselwirkung), und liefert
eine solche Wirkung den Faktor und das Vorzeichen der Kopplung (Stärke Z4 bleibt dabei gesetzt)?
