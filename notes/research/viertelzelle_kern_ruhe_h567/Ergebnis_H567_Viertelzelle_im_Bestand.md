# Ergebnis H567 (k836): Die Viertelzelle steht im Bestand als Lage der Kern-Achse, nicht als Folge der Kette

**11.12.2026. Vorab-Notiz `Vorab_H567_Viertelzelle_im_Bestand.md` (Commit 923b9708, vor der Rechnung, unverändert). Skript `k836_test_h567.py`, Ausgabe `k836_out.txt` (64 PASS, 0 FAIL). Der erste Lauf (1 FAIL durch einen Skriptfehler) ist als `k836_out_lauf1_fehlerhaft.txt` behalten. Gegenprobe `k836b_gegenprobe.wl`, Ausgabe `k836b_out.txt` (Wolfram, Teile a, b und c; stimmt überein).**

**Urteil: nur umbenannt** nach der Urteilsregel der Vorab-Notiz (nur a erfüllt). Im Kern nicht blind: Die Erwartung der Vorab-Notiz ist eingetroffen. Blind waren die Vollständigkeit der Lösungsmenge über alle (ℓ, κ, χ, s) und der Fall DW an der gedrehten Wand.

## Befunde
**H567a erfüllt (exakt).** An der gekräuselten Wand u(θ) = s·i + cos θ·j + sin θ·k ruht ein reeller Kern-Strahl unter dem Wörterbuch D(χ) genau bei θ ≡ χ ± π/2 (mod 2π). Das ist eine Viertelzelle und eine Dreiviertelzelle hinter der Stelle, an der die Spiegelrichtung auf der Kern-Achse liegt. Der Strahl ist dort 45° oder 135°, und K = 1/(3 cos²κ) = ⅔ exakt für beide. Grund: det v_κ = cos 2κ, für cos 2κ ≠ 0 ist v invertierbar und u v = 0 erzwingt u = 0, was nie gilt (u ≠ 0 für jedes θ). Bei κ = 45° bzw. 135° ist die Summe der Eintragsquadrate F = 4·(1 ± s·sin(χ − θ)) und hat genau eine Nullstellenklasse mod 2π.

| s | Strahl 45° | Strahl 135° |
|---|---|---|
| +1 | θ = χ + π/2 | θ = χ − π/2 |
| −1 | θ = χ − π/2 | θ = χ + π/2 |

Die Monodromie Ad_d(π) tauscht die zwei Ruhestellen und die zwei Strahlen (Ad_d(π) u(θ) = u(θ + π), Ad_d(π) v_κ = v_{−κ}, a5.1 bis a5.3). Unter DW (komplexe Einheit am e₈-Anteil) und unter D2 (e₈ ↦ i) ruht nirgends ein reeller Strahl, weil det v = 1 ist (a3, a4). Gitterkontrolle (θ, χ, κ in Vielfachen von π/12, 27 648 Tripel, mpmath 40 Stellen): 192 Lösungen, genau die vorhergesagten (24 χ × 2 s × 4 κ); unter DW und D2 null. Das ist H479 K2 an der gedrehten Wand: „Viertelzelle“ heißt „Kern-Achse quer zur Spiegelrichtung“, also die Wahl des Wörterbuchs (D1 gegen D3 ist genau eine Viertelzelle).

**H567b nicht erfüllt.** d(π) wirkt auf keinem Bestandsraum als −1.

| Raum | −1 zuerst bei | +1 zuerst bei | Ordnung von d(π) |
|---|---|---|---|
| Strang (2×2) | 2π (ganze Zelle) | 4π | 4 |
| Paar span{CC, AA} | nie | 2π (ganze Zelle) | 2 (σ_x) |
| Sym² (3-dim) | nie | 2π (ganze Zelle) | 2 |
| Kern-Ebene, L_d, χ = 0 und π/2 | 2π (ganze Zelle) | 4π | Ebene bei π nicht invariant |
| Kern-Ebene, Ad_d, χ = 0 und π/2 | nie | 2π (ganze Zelle) | 2 |

Der Versatz ½ aus H270 (S(2π) = −1) steht an der ganzen Zelle: d(2π) = −1 auf dem Strang, +1 auf dem Paarraum. Die halbe Zelle ist die Monodromie (Strang Ordnung 4, Paarraum σ_x). Die Ablesung B aus H565 („Halbverschiebung nach zwei Umläufen“) liest also die Monodromie, nicht den Versatz aus H270. Die in H565 als Lesart gesetzte Kopplung „OP2 und OP3 sind eine Bedingung“ gilt im Bestand so nicht: Kern-Ruhe (Viertelzelle) und Seitentausch (halbe Zelle) hängen zusammen, der Versatz ½ von OP2 ist eine dritte Stufe (ganze Zelle). Das ist eine Präzisierung zu H565, dessen Urteil bleibt.

**H567c nicht erfüllt.** cos(m·τ₀ − χ) ist für m = 1 bis 4 und χ ∈ {0, π/2} exakt ungleich null (cos τ₀ = −7/11, sin τ₀ = −6√2/11):

| m | χ = 0 (D1) | χ = π/2 (D3) |
|---|---|---|
| 1 | −7/11 | −6√2/11 |
| 2 | −23/121 | 84√2/121 |
| 3 | 1169/1331 | −450√2/1331 |
| 4 | −13583/14641 | −3864√2/14641 |

Zur Einordnung (kein Kriterium, kein Fenster): kleinster Abstand von m·τ₀/2π mod 1 zu den Ruhestellen in Zellen für m = 1 bis 4: 0,030438 (χ = 0, m = 2) und 0,060876 (χ = π/2, m = 4); für m = 1 bis 28: 0,0064976 (χ = 0, m = 16) und 0,0054725 (χ = π/2, m = 25). Die zweite Alternative des Kriteriums (eine Bestandsgleichung, die die Lage χ der Kern-Achse gegen die Spiegelrichtung festlegt) wurde im Bestand gesucht und nicht gefunden: D1 ist die gesetzte Spiegel-Lesart aus H276 (Fundstellen: `Ergebnis_H479.md`, `Vorab_H479.md`, `Ergebnis_H550`, k787 P1).

## Lesart: hergeleitet, gesetzt, nur umbenannt
- **Hergeleitet (exakt):** die Lösungsmenge von L_{u(θ)} v_κ = 0 in (θ, κ) für beide s und jedes χ; der Ausschluss unter DW und D2; die Wirkung von d(θ) auf Strang, Paarraum, Sym² und Kern-Ebene; die Nicht-Gleichheit in c.
- **Gesetzt:** das Wörterbuch D(χ) samt χ (Spiegel-Lesart), W′ selbst, die Viertelzelle je Umlauf aus H565 (rückwärts bestimmt).
- **Nur umbenannt:** Z2 als „Kern steht eine Viertelzelle hinter der Spiegelrichtung“.
- **Nachträglich (kein Befund):** Im Band-Bild hieße x = n/2 + ¼, dass der Kopf im Vier-Takt abwechselnd an einer ausgeglichenen Stelle und an einer Ruhestelle (45°, dann 135°) liest; vier Umläufe bringen ihn zurück, passend zu den vier Umläufen aus H551. Die Kette selbst hat 4 + c Zellen und tut das nicht.

## Abweichungen von der Vorab-Notiz
Keine im Urteil. Vermerk: d(θ) dreht in der Konvention von k820 als exp(−θ·i/2); die Vorab-Notiz schrieb exp(θ·i/2). Das ändert nur den Drehsinn der Zählung, nicht die Lösungsmenge (Gegenprobe a0 in `k836_out.txt`). L_d(2π) = −1 auf der Kern-Ebene ist trivial (d(2π) = −1). Lauf 1 hatte 1 FAIL durch einen Skriptfehler, Endstand 64 PASS, 0 FAIL.

## Kontrollen und Grenzen
Frame und Versatz: rahmenfreie Wandalgebra, Rechnung in Wandeinheiten, keine Abbildung nach M, das m_W-Fenster geht in keines der Kriterien ein. Werkzeuge: exakte lineare Algebra (sympy), invariant gegen Frame-Wahl; keine Lehrbuchformel mit Frame-Bezug. Die Lösungsmenge ist für die Wörterbücher D(χ), DW und D2 geprüft; ein weiteres Wörterbuch wäre eine neue Setzung. Strang Z2 ist seit 03.12.2026 vom Autor angehalten; dieser Test ist der gewählte Anschluss an H565, keine Wiederaufnahme. Ein HDL-Vergleich entfällt (`RUN_TAPE` nicht geändert, kein endlicher Auswahl-Ablauf).

## Bilanz
- **Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen), kein Eintrag gesenkt; Z2 bleibt; `Seed_Liste.md` nicht geändert. Restannahmen der Wandkette unverändert. Register v5.13.0 unverändert. OP1, OP2 und OP3 offen.
- **Rollen:** Hypothese, Kriterium, Vorwissen, Urteil: Claude Fable 5.2; Rechnung, Gegenprobe und Notizen: Claude Sonnet (Subagent).
- H567 ist in keiner Runde; die Runde v5-r82 baut ein paralleler Thread (H561 bis H566), eine spätere Runde wäre v5-r83.
- Nächste freie Nummern: H568, k837 (H569 und k839 hat ein paralleler Thread reserviert, k838 ist vergeben; vor Vergabe gegen main und offene PRs prüfen).
