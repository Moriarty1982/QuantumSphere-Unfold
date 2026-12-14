# Vorab H595 (k868): Phasenformel der Kernwörter in Grad 8 und der Satz „nie bei 45°“

Stand 14.12.2026, vor der Rechnung festgeschrieben. Auftrag des Autors per Karte „Phasenformel Grad 8“
(Kandidat C aus dem Thread zu H592; Voraussetzung PR #968 ist gemergt, 8c703719).
Strang Z2, OP3. Modell: Claude Opus 5.5 (Claude-Code-Cloud-Thread).

## Gegenstand

Die Pleccative-Erkundung (`notes/research/pleccative_h576_erkundung/`, auf main seit PR #971 und #968) gibt
für jedes reine Kernwort der Lage (N) (Felder U_j(A) = cos A·e_(2^j) + sin A·e_(2^j+8), j = 0, 1, 2,
α_j = 2πj/3 − δ), in jeder Klammerung, den Kernstrahl modulo π als

**θ ≡ rπ/3 − 6mδ**, r ∈ ℤ/3, m ganz (nachträglich hergeleitet, nicht blind).

Die Herleitung stützt sich auf die Tabelle der 64 Vorzeichenregeln für Paare und eine Induktion.
Die Zählung in Grad 8 (703 989 Kernwörter, Verteilung auf (m, r)) stammt nur aus einer
Rekursion über diese Tabelle (`check.py`, nachträglich), nicht aus direkten Produkten.
Der Satz „Kernwörter der Lage (N) liegen nie bei 45°“ steht in H570 (blind bis Grad 6, links/rechts genormt).

## Hypothese H595

Eine unabhängige Nachrechnung mit direkten Sedenionen-Produkten aller 429 Klammerungen × 3⁸ Buchstabenfolgen
in Grad 8 (2 814 669 Wörter, freie Phasen) bestätigt (a) Form und (b) Zählung der Phasenformel, und (c) der Satz
„nie bei 45°“ gilt für alle Kernwörter der Lage (N) in Grad 2 bis 8 am Baumwert δ = π/12 und am gemessenen
δ = π/12 − φ (φ = 0,0395773), aber (d) nicht in der Lage (G) (Felder auf einer Fano-Geraden, Indizes 1, 2, 3).

## Was blind ist und was nicht

- **Nicht blind:** Form und Zählung folgen aus dem Beweis bzw. der Rekursion; die Werte stehen vor der Rechnung
  fest. Der Test ist eine **unabhängige zweite Implementierung** (eigene Cayley–Dickson-Multiplikation im Stapel,
  Ablesung der ganzzahligen Winkelkoeffizienten n_j aus freien Phasen, keine Vorzeichentabelle, kein Import aus
  H576 oder der Erkundung). Er kann einen Fehler in Tabelle, Induktion oder Rekursion finden.
- **Von Hand vor der Rechnung:** In Grad ≤ 8 gilt Σ|n_j| ≤ 8, also |Σq| ≤ 4 und |m| ≤ 1. Am Baumwert liegen alle
  Strahlen bei Vielfachen von 30°, nie bei 45° (exakt). Am gemessenen δ (6δ = 76,394°) liegen die Strahlen bei
  0°, 60°, 120°, 76,394°, 136,394°, 16,394°, 103,606°, 163,606°, 43,606°; der nächste zu 45° ist (r, m) = (2, 1)
  bei 43,606° (Abstand 1,394°). Ein Kernwort läge genau bei 45° nur bei 6δ ≡ 75° (mod 60°), also δ ≡ 12,5° (mod 10°).
- **Lage (G):** aus H295/H570 bekannt, dass Kernwörter ab Grad 3 bei 3δ (am Baumwert 45°) liegen; Teil d ist eine
  Kontrolle, dass der Satz von der Lage abhängt, nicht blind.

## Kriterien

- **a (Form):** jedes Kernwort (Anteil außerhalb {e₀, e₈} < 10⁻¹⁰ der Norm) hat ganzzahlige n = (n₀, n₁, n₂) mit
  allen n_j gerade, Σn ≡ 0 (mod 6), |m| ≤ 1, und der direkt berechnete Strahl am Baumwert und am gemessenen δ
  weicht von rπ/3 − 6mδ (mod π) um weniger als 10⁻⁸ rad ab. Erfüllt bei 0 Abweichungen.
- **b (Zählung):** die direkte Zählung je (m, r) ist in Grad 2, 4, 6, 8 gleich der Rekursion
  (Grad 8: (0,0) 504 309, (0,1) = (0,2) 71 136, (±1,0) 23 712, (±1,1) = (±1,2) 2 496; Summe 703 989;
  Grad 6: (0,0) 6 534, (0,1) = (0,2) 432, (±1,0) 144; Grad 4: 105; Grad 2: 3). Ungerade Grade: kein Kernwort.
  Erfüllt bei Gleichheit aller Zahlen.
- **c (45°, Lage N):** kein Kernwort in Grad 1 bis 8 hat am Baumwert oder am gemessenen δ einen Strahl mit
  Abstand < 10⁻⁶ rad zu 45° (mod 180°). Erfüllt, wenn keines.
- **d (Lage G, Kontrolle):** mit Feldern auf e₁, e₂, e₃ gibt es in Grad ≤ 8 Kernwörter, deren Strahl am Baumwert
  bei 45° liegt. Erfüllt, wenn mindestens eines. Dazu werden die Formen n (Klassen) der Lage G gezählt, ohne
  Kriterium (Erkundung).

## Urteil

- a, b, c erfüllt und d erfüllt: **trägt** als Nachrechnung (die Phasenformel ist in Grad 8 unabhängig bestätigt,
  der 45°-Satz ist eine Aussage über die Lage N). Kein Seed-Eintrag fällt dadurch: Z2 (Kern bei 45°) wird von den
  Kernwörtern der Lage N gerade **nicht** getragen.
- a oder b verletzt: Fehler im Beweis oder in der Rekursion, **widerlegt** (Berichtigung zur Erkundung).
- c verletzt: der Satz aus H570 fällt in Grad 8; das wäre ein Kandidat für einen Träger von Z2 (neu zu prüfen).
- d nicht erfüllt: Widerspruch zu H295/H570 (Berichtigung).

## Seed-Liste

Kein Eintrag kann durch a/b sinken. Nur ein unerwartetes Ergebnis in c (Kernwort bei 45° in Lage N) könnte Z2
einen Träger geben. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Vorwissen geprüft

- `notes/research/pleccative_h576_erkundung/README.md`, `check.py`, `output.txt` (Formel, Rekursion, Grad 8/10).
- `notes/research/marken_kopien_h576/` (H576, k849/k849c: 414 und 7794 Wörter, Grad 8 links/rechts genormt
  2466 + 6 × 136 ohne neue Marke).
- H570 (k840, „nie bei 45°“ in Lage N, in G bei −3δ), H293/H295 (Lage N/G, (G) zeigt 3δ = 45° ab Grad 3),
  H291 (Messbarkeits-Satz, Zufallswörter bis Grad 8, nur links genormt).
- Direkte Produkte aller Klammerungen in Grad 8 sind im Bestand nicht gerechnet.

## Frame und Werkzeuge

Rechen-Frame: interne Sedenionen-Algebra (Kern span{e₀, e₈}), keine Übersetzung nach R, M, T, P.
Invariant: Strahl modulo π. Python (numpy, Stapel-Cayley–Dickson, eigene Konvention (a,b)(c,d) = (ac − d̄b, da + bc̄),
die des Bestands); Gegenprobe in Wolfram Language: exakte symbolische Produkte für eine Stichprobe von Wörtern
in Grad 8 (zufällige Klammerung, Buchstaben) mit freien Symbolen α₀, α₁, α₂ und die 45°-Gleichung exakt.
Qiskit nicht geeignet (keine Zustands- oder Messfrage). Skript `k868_test_h595.py`, Ausgabe `k868_out.txt`,
Gegenprobe `k868b_gegenprobe.wl`, `k868b_out.txt`.
