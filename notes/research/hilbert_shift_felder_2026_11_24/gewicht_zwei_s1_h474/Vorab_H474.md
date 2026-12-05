# Vorab H474 · Gewicht 2 aus S1 (Frame-Tausch J_B) und S6

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k704 (Python/sympy), Gegenprobe k704b (Wolfram). Ordner `gewicht_zwei_s1_h474/`.
Modell: Opus. Auftrag des Autors: Karte nach H472, 15:54 MEZ „Gewicht 2 aus S1 (H474)“.

**Umbenennung (05.12.2026, nach der Rechnung):** zuerst als H473/k703 festgeschrieben (Commit 3350799); die Nummer war parallel im Thread „Zeitpfeil“ vergeben (PR #747). Inhalt, Kriterien und Ergebnis unverändert, nur Nummer, Ordner- und Dateinamen auf H474/k704 geändert.

## Frage
S2 zählt je Spin genau zwei Zustände. H363: G hat je Stufe k genau zwei Moden größter Ladung, w₀^k und sein Konjugiertes (w₀ = Kern-Koordinate);
gesetzt bleibt C1 „nur diese zählen“. H472 (Nebenbefund): J_B vertauscht genau diese zwei. Quellenprüfung (Nachbar-Thread): bei Meissner ist die 2
das Vorzeichen von m. **Hypothese (Ansatz 2 des Koordinators):** S6 wählt eine Mode, S1 (J_B) gibt die konjugierte dazu; damit wäre „Gewicht 2“
hergeleitet.

## Vorwissen geprüft
H355 (`gewicht_zwei_h355/`: 2 = Zustände m = ±j, Hopf-Wert verlangt w = 2), H363 (`gewicht_zwei_g_h363/`, k591: zwei Extremale in Dimension 4, 8, 16,
unabhängig von der Hand), H364 (Kern-Moden w₀^k tragen Spin k/2), H365 B (zwei gestreckte Zustände mit eigener Spinlinie), H386/H389 (J_B = L8·C,
auf dem Kern i·z̄), H404 (S6: positive Frequenz, i = sign(c)·R(e₈)), H472 (B1).

## Aufbau
Wandprodukt wie k591, alle Wände −1, Dimension n = 4, 8, 16, äußere Einheit e, G = −½L(e) − R(e), C = diag(1^(n/2), −1^(n/2)), J_B = L(e)·C,
Kern = span{1, e}, w₀ = x₀ + i·x_e. Moden = Polynome f(x); lineares A wirkt als f ↦ f∘A⁻¹; Ladung = Lie-Ableitung längs Gx.
- K1: J_B G J_B⁻¹ = −G oder +G (exakt, alle drei Dimensionen).
- K2: J_B bildet w₀^k auf (Phase)·conj(w₀)^k ab (k = 1…5 in n = 4, k = 1…3 in n = 8); die Extremalen sind eine J_B-Bahn der Länge 2.
- K3: Die zwei Extremalen haben bezüglich derselben komplexen Struktur entgegengesetzte G-Ladung ±3k/2; S6 (positive Frequenz) wählt genau eine.
- K4: Die harmonischen Polynome vom Grad k, die nur vom Kern (x₀, x_e) abhängen, bilden für jedes k ≥ 1 genau den 2-dimensionalen Raum der
  Extremalen (Re, Im w₀^k); für k = 0 ist er 1-dimensional.
- K5 (blind, Kontrolle): Dimension der harmonischen Polynome vom Grad k auf ℝ^m, m = 1…4: Ist das Gewicht nur für m = 2 (Kern-Dimension des
  Bestands) für alle k gleich?
## Urteilsregel
- trägt: K1–K4 und „M zählt nur die Kern-Moden“ folgt aus S1/S6 ohne neue Lesart ⇒ C1 (und damit das Gewicht 2) hergeleitet; S2 verengt.
- trägt teilweise: K1–K5 erfüllt, die Zahl 2 folgt (Kern 2-dimensional, J_B-Bahn), aber „nur Kern-Moden zählen“ bleibt gesetzt (Umbenennung von C1).
- widerlegt: K1 oder K2 verletzt (J_B paart die Extremalen nicht) oder S6 wählt nicht genau eine.
Erwartung (offen): Wenn J_B die Ladung umkehrt (K1 mit −G), paart es jede Ladungsstufe, nicht nur die extremale; dann gibt S1 nur „in Paaren“,
nicht „nur dieses Paar“. Teile K1, K2 sind wegen H472 B1 nicht blind; K4, K5 blind gerechnet.
Seed-Eintrag: S2 (C1). Die Zahl sinkt nicht (S2 bleibt mit Leiter, C2 und dem Rest von C1).
