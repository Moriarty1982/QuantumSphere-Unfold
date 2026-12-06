# Ergebnis H505 · Produkte orthonormaler Generationsfelder sind von selbst Ströme: aus ihnen gebaut fallen T und C in jeder Fassung

Datum 06.12.2026. Anlass: Wahl des Autors nach H504 (06.12.2026, 11:02 MEZ, Karte „Wörterbuch H263 herleiten (H505)“). Vorab `Vorab_H505.md` (Commit ff6d3c7 auf dem
Thread-Zweig, vor der Rechnung; unverändert). Rechnung `k736_woerterbuch_h505.py` mit Ausgabe `k736_out.txt` und `k736_err.txt` (leer; Python, numpy, sympy),
Gegenprobe `k736b_gegenprobe.wl` mit Ausgabe `k736b_out.txt` (Wolfram Language über den Wolfram-Evaluator, von Hand übertragen), Fundstellen `k736_fundstellen.md`.
Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: Sonnet-Subagent. Bezug auf den Nachtrag zu H504 in PR 790 (k735c–e,
inzwischen gemergt als e0a2fc1). H505 gehört zu keiner Runde (nächste Runde v5-r32).

## Urteil: trägt teilweise (Klausel „K2 braucht eine neu benannte Eingabe“)
- **K1 trägt exakt.** Für orthonormale Generationsrichtungen ist jedes Produkt zweier verschiedener Generationsfelder U_a U_b ohne Kernteil, rein antisymmetrisch
  (U_a U_b = −U_b U_a) und liegt in genau einer Ebene, der dritten Kopie. Das Produkt eines Feldes mit sich selbst ist −1, für alle drei Generationen gleich.
- **K2 trennt in jeder Fassung.** Der Bildraum der Produkte unter dem Wörterbuch ist span{1, J₀₁, J₁₂, J₀₂}. S liegt darin (Rest 0), T und C stehen senkrecht
  auf ihm (relativer Rest 1,000000), auch nach Hinzunahme aller Zirkulanten (1, T + T², Ũ). Die Einschränkung aus PR 790 (Fassung „nur mŨ“ oder „spurfrei“)
  ist für Kopplungen aus Produkten nicht nötig.
- **Neu benannte Eingabe:** „Die Kopplung ist aus Produkten der Generationsfelder gebaut“ (dazu das Wörterbuch W als lineare Übertragung der Produktteile). Der
  Bestand führt nur die engere Lesart „Kantenströme sind Kommutatoren“ (H264, H293, r78, r82), und H264 vermerkt selbst, dass ihre Herleitung aus der Feldgleichung
  fehlt. Neu ist: Die Wahl „Kommutator statt Produkt“ ist keine Wahl, denn für orthonormale Felder sind beide gleich (½[U_a, U_b] = U_a U_b).

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K0 | Formel H264 Rest 1,8·10⁻¹⁴ (6 Paare × 200); Y_ab = ½[U_a, U_b] gegen u(2πc/3 + 2δ, n_a n_b) Rest ≤ 8·10⁻¹⁶; σ bei π/12 wie k510 ((N) +1, (G±) −1). Allgemeine Produktformel u(θ_a, p) u(θ_b, q) = −(p·q)(cos(θ_a − θ_b) + sin(θ_b − θ_a) e₈) + u(−(θ_a + θ_b), p × q), sympy und Wolfram exakt 0. | exakt |
| K1 (a), a ≠ b | Lagen (N), (G+), (G−), δ ∈ {0, π/12, π/12 − φ}: Kernteil 0, U_aU_b + U_bU_a = 0, symmetrischer Nicht-Kern-Teil ≤ 9·10⁻¹⁷, Ebenen-Rest ≤ 9·10⁻¹⁷. Ebene: θ = −(θ_a + θ_b) = 2πc/3 + 2δ (mod π), c die dritte Kopie. | exakt, Wolfram gleich; δ = 0 nicht blind, δ ≠ 0 blind |
| K1 (b), a = b | U_k² = −1 für alle k (Unterschied ≤ 1,1·10⁻¹⁶), kein Nicht-Kern-Teil. | exakt, blind |
| K1 (c), Kontrolle | Nicht orthogonale Einheitsvektoren: symmetrischer Kernteil bei a ≠ b im Mittel 0,57 (höchstens 0,87); nicht normierte: Kernteil 3,1, Unterschied der Selbstprodukte über k 5,7. Die Befunde (a), (b) hängen also an der Orthonormalität. | numerisch |
| K2 Bildraum | Auftretende Bilder: 1, J₀₁, J₁₂, J₀₂ (reell 4-dimensional; komplex gleich). Nicht aufgetreten: Kantenbetrag, Orts-Kopplung, Ũ, T + T² (e₈ kommt bei orthonormalen Feldern nicht vor). | gerechnet |
| K2 Reste (relativ, für alle k gleich) | (i) Bildraum: S 0, T 1, C 1. (ii) mit Ũ; mit {1, Ũ}; spurfrei {J, T + T², Ũ}; alle Zirkulanten: jeweils S 0, T 1, C 1. (iii) S₃-äquivariant, nur J der Kante gegenüber k: S 1/√3, T 1, C 1; mit einem gemeinsamen Zirkulanten, der Ũ enthält: S 0 (Koeffizient √2, m = −0,4714), T 1, C 1. Diagnose mit der Basis aus PR 790: erst Kantenbetrag und Orts-Kopplung zusammen nehmen T und C auf. | exakt, Wolfram gleich |
| K3 Eingaben | Kopie = Generation (H265), orthonormale Richtungen (H298), Kopplung aus Produkten der Felder (neu benannt), Wörterbuch W (Produktteil der Kante ↦ 2×2-Block, Kern ↦ Zirkulante, e₈ ↦ Ũ nach S8). | Bericht |
| Fundstellen | Kantenströme als Kommutatoren: H264 (Ergebnis Z. 32–33: „eine Lesart; ihre Herleitung aus der Feldgleichung fehlt“), H293, H295, H497, r78 (`v4100-post-release-layers.tex:11352`), r82 (12496–12497). Kein Satz, dass die Matrix-Kopplung aus Produkten gebaut ist. | Wortlaut |

## Was das heißt
1. **Der Grund, warum nur Ströme auftreten, liegt in der Algebra der Kopien.** Zwei orthonormale Generationsfelder haben ein Produkt ohne symmetrischen Teil: Es ist
   von selbst ein Strom und sitzt in der dritten Kopie, also auf der Kante gegenüber. Das Selbstprodukt ist für alle Generationen −1 und gibt nur einen gemeinsamen
   Anteil. Einen symmetrischen Kantenteil (Kantenbetrag) oder eine Kopplung, die je Ort verschieden ist, kann ein Produkt nicht erzeugen. Genau diese zwei Bausteine
   brauchen T und C (PR 790: T = ⅓ Kantenbetrag + ⅔ Orts-Kopplung, C umgekehrt).
2. **Die Fassung aus PR 790 ist damit erklärt, nicht gesetzt.** Unter Produkten der Felder fallen T und C in jeder Fassung, auch mit allen Zirkulanten.
3. **Das Wörterbuch H263 und „nur Ströme“ hängen jetzt an einer Aussage:** Die Kopplung der Kopien an die Massenmatrix ist aus Produkten der Generationsfelder gebaut.
   Der Bestand hat sie in der engeren Form „Kantenströme sind Kommutatoren“ (Lesart C1), ohne Herleitung aus der Feldgleichung.
4. **Die Orthonormalität ist nötig** (K1 (c)) und stammt aus H298, wo die Prüfgleichung mit Kommutator-Strömen formuliert ist. Für orthonormale Felder sind Kommutator
   und Produkt gleich; der Schluss ist darum in sich stimmig, aber nicht unabhängig von C1 gewonnen.
5. **Nachträglich, nicht im Kriterium:** Der Strom der Kante {a, b} liegt in der dritten Kopie bei 2πc/3 + 2δ, das Feld der Generation c bei 2πc/3 − δ. Der Abstand ist
   3δ, am Registerbaum δ = π/12 also 45°, der Kernwinkel aus H295 („(G) zeigt 3δ = 45°“). Nicht weiter untersucht.
6. Offen bleiben die Orientierung (L/R, H264 (b)), Linearität, Stärke (Z4) und B4. OP4 bleibt offen.

## Hergeleitet / gesetzt / nur umbenannt / rückwärts bestimmt / nicht blind
- Hergeleitet (exakt): allgemeine Produktformel; Antisymmetrie und Lage des Produkts verschiedener orthonormaler Felder; Selbstprodukt −1; Bildraum und Reste von S, T, C.
- Gesetzt: Kopplung aus Produkten der Felder (neu benannt, Bestand nur als Kommutator-Lesart), Wörterbuch W, dazu Kopie = Generation (aus H265), Orthonormalität (H298).
- Nur umbenannt: „nur Ströme“ ⇔ „Kopplung aus Produkten orthonormaler Generationsfelder“; die Fassungsfrage aus PR 790 entfällt.
- Rückwärts bestimmt: nichts.
- Nicht blind: K0, K1 (a) bei δ = 0. Blind: K1 (a) bei δ ≠ 0, K1 (b), K1 (c), K2.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt, keiner kommt hinzu. „Nur Ströme“ und das Wörterbuch H263 bleiben ohne eigenen Eintrag;
beide folgen aus der Aussage „Kopplung aus Produkten der Generationsfelder“, die als Lesart C1 im Bestand steht, nicht aus der Feldgleichung. Register unverändert.

## Grenzen
- Nur bilineare Produkte zweier Felder; Produkte mit Kerneinschub (etwa e₈ U_a U_b) oder höhere Produkte nicht geprüft.
- Wörterbuch W linear und als Test-Eingabe gesetzt; die Normierung ‖L_Z(u_k)‖ = 1,633 (u_k = Dd^T e_k wie k735), Reste relativ.
- Die Basis aus PR 790 ist von Hand übernommen; PR 790 ist als e0a2fc1 auf main.
- Kein Fehllauf mit anderen Zahlen; ein erster Lauf mit kosmetischen Altlasten (gleiche Zahlen) wurde überschrieben.

## Mögliche nächste Frage (nicht gerechnet)
Gibt die Feldgleichung (D_θ mit G) die Kopplung der Kopien als Produkt zweier Generationsfelder her, zum Beispiel als Term zweiter Ordnung im Feld, sodass Lesart C1 hergeleitet wäre?
