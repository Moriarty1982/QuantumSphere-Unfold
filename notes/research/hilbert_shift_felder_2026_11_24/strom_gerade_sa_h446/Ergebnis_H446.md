# Ergebnis H446 · Ist die Ebenen-Zuordnung hinter B2 dieselbe Wahl wie SÂ?

Datum 04.12.2026. Vorab: `Vorab_H446.md` (Commit 261b4c0d, vor der Rechnung). Rechnung `k676_strom_gerade_sa_h446.py` → `k676_out.txt`,
Gegenprobe `k676b_gegenprobe.wl` → `k676b_out.txt` (Commit 14218ff3). Python und Wolfram stimmen in allen gegengerechneten Größen überein
(T1 Phasen, Rest, σ; Lage a(x)); `k676b_out.txt` ist an markierten Stellen gekürzt, Wolfram meldet nur `Symbol::undefined2` für lokale Namen.

## Urteil: trägt teilweise (schwach); Kernfrage verneint

Nach dem Vorab-Kriterium „trägt teilweise“: Das −G aus H437 lässt sich im Vorzeichen σ als Lage „Gerade“ mit +G lesen, aber T4 zeigt s_b
unabhängig von der Lage und T5(d) zeigt, dass jede Fano-Gerade gleich wirkt. **B2 hängt nicht an SÂ.** Die Vermutung, B2 und S4 seien eine Wahl,
ist damit ausgeschlossen. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde

**T1 Äquivalenz.** In allen 1344 (N)-Fällen liegen die Ströme J_k exakt in Feldform auf n'_k = n_{k+1} × n_{k+2} (Betrag 2, Phasen +30°, +150°,
−90°; Assoziator 0 auf n', 2 auf n). Re-Felder auf n' mit +G (Phasen −30°, +90°, −150°) treffen J ohne Etikett **nicht** (Rest 0,866). Rest 0 gegen
J geben nur (−G, g, j = 0) und, gegen die umgekehrte Reihenfolge −J, (+G, g, j = 2). Die H437-Paarung (n, −G) und (n', +G) unterscheiden sich um
die konstante Phase 60°: A = e^{iπ/3}·P ist ℂ-linear, aber P ist kein Automorphismus. Übereinstimmung gibt es nur im Vorzeichen der Prüfgleichung
bei der Feldphase ±π/12: (n', +π/12) und (n, −π/12) haben beide σ = −1. Bei der Re-Phase π/6 selbst ist die Prüfgleichung an der Feldebene nicht
lösbar (λ = 0), das Vorzeichen dort ohne Aussage.

**T2 Ebene.** Feldebene: Rest |cos 6δ_ν| (1 bei x = 0, 0,972 bei x = φ), für n und n' und beide Vorzeichen nie lösbar (nicht blind, H293).
Stromebene (K-Relation H295): Re auf einer Geraden erfüllt sie exakt für jedes x (Rest ~1e-16; +G: q = +1, −G: q = −1; bei x ≠ 0
p = −cos 3φ_K, q = +sin 3φ_K). **Re auf den Richtungen n (keine Gerade) hat an der Stromebene Rest 1.** Mit der Setzung „Prüfgleichung gilt in
beiden Sektoren“ folgt also: Im-Sektor Feldebene bei π/12 in Lage (N), Re-Sektor Stromebene in Lage (G). Die Ebenen-Zuordnung ist damit eine
Zuordnung der Lagen je Sektor, nicht frei neben ihnen.

**T3 Gesamtkette** (48 Konfigurationen: Ebene F/S, κ = 1/2, s_Re = ±1, g/g⁻¹, j = 0, 1, 2). Vier exakte Z01-Treffer (a = −31,1338°,
da/dx = −½), alle mit s_b = +1 (Basis, sin δ_CP = −0,980). Unter +G zwei: (F, κ = 2, g⁻¹, j = 0) und (S, κ = 1, g, j = 0); die zweite ist die
k664-Lesart. **Der Partner (s_b = −1) ist in keiner Konfiguration ein exakter Treffer**; Nachbarn im Toleranzband 0,01 nur bei den ±120°-Zeilen.
j_Re = 0 ist in den Treffern eindeutig, aber an die Reihenfolge (g oder g⁻¹) gebunden, die mit der Ebene wechselt.

**T4 Gegenstück ¬SÂ.** In den 336 (G)-Fällen ist n'_k = ±n_k (168 mit (+,+,+), 168 mit (−,−,−)); Ströme und Felder liegen auf derselben Geraden.
Lage a(φ) ist in allen 48 Konfigurationen identisch mit (N) (auf 1e-9), also auch s_b. (N) und (G) unterscheiden sich nur in σ.

**T5 Fallen.** (a) S6: Im (N, +π/12) σ = +1, Re auf der Geraden bei +π/12 σ = −1; gleiches σ in beiden Sektoren verlangt δ < 0 im Re-Sektor, also
−G. (b) Gemischte Paarung (Phase mit L, Algebra mit R) dreht σ in allen Fällen (−1 für (N), +1 für (G)), keine Lücke. (c) Kopie k ↔ Kante k gibt
(g, −G, j = 2) bzw. (g, −G, j = 1) und Lage Z01 + 120° bzw. + 240°; Antikommutator 0. (d) Alle 7 Fano-Geraden geben σ = −1 bei +π/12 und dieselbe
Lage a(φ); nur die Strom-Gerade (2 der 336 Geraden-Tripel) hat Rest 0 gegen J. Für σ zählt nur ℓ = −1, nicht welche Gerade.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** (1) Unter „Prüfgleichung in beiden Sektoren“ liegt der Re-Sektor an der Stromebene notwendig auf einer Fano-Geraden (Lage (G)),
  der Im-Sektor an der Feldebene in Lage (N) (mit S4). Die Ebenen-Zuordnung aus H435 und die Lage je Sektor sind dieselbe Angabe. (2) Die Lage a(φ)
  und damit s_b hängen nicht an der Lage der Generationen und nicht an der gewählten Geraden. (3) Kein exakter Z01-Treffer gibt den B2-Partner.
- **Gesetzt bleibt:** S4 (SÂ), H264 (Strom ↔ Kommutator), S8, die Prüfgleichung als Kriterium in beiden Sektoren, die Reihenfolge (g oder g⁻¹)
  gekoppelt an die Ebene, und damit B2.
- **Nachträglich:** Das −G aus H437 ist im Vorzeichen σ dasselbe wie die Lage (G) mit +G (H293 T5(c)), aber nicht in den Phasen (60° Versatz).
  Die vier Z01-Treffer geben alle die Basis; der Partner braucht wie in H434 einen Spiegel beider Sektoren.
- Nicht blind: T2 Feldebene, das Vorzeichen in T1. Nur in Python: s_b-Fit, die Zählungen 1344/336, T5(b). s_b ist rückwärts aus den Winkeln bestimmt.

## Was B2 jetzt ist
B2 ist von S4 getrennt. Offen bleiben die Reihenfolge der Re-Ströme (g gegen g⁻¹, mit der Ebene gekoppelt) und die Klasse j, die in den Treffern
an der Reihenfolge hängt. Die Ebenen-Zuordnung selbst ist auf „Re-Sektor auf einer Geraden“ zurückgeführt und kein eigener Rest mehr, sobald die
Prüfgleichung in beiden Sektoren gelten soll; welche Gerade, legt der Bestand nicht fest (nur die Strom-Gerade trifft J).
