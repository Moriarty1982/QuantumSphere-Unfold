# H583 (k856) · Kann die Meridian-Lesart den Schub als Drehung deuten? Ergebnis

12.12.2026. Vorab `Vorab_H583.md` (Commit d26a62e9, vor der Rechnung, unverändert). Rechnung
`k856_test_h583.py` → `k856_out.txt` (Python/numpy, Sedenionen Cayley–Dickson wie k852, Algebra
auf V exakt klassifiziert). Gegenprobe `k856b_gegenprobe.wl` liegt bereit; lokale Wolfram Engine
weiterhin nicht aktiviert (Lizenz) — Lauf offen wie bei k855b. Strang Z2 (OP3).

## Urteil: trägt nicht (Schub bleibt gesetzte Zutat; Randscheibe und Meridian bleiben verschiedene Großkreise)

- **(a) nicht erfüllt:** Die Bestands-Algebra eingeschränkt auf V = span{e0,e8} ist ganz M₂(ℝ)
  (Dimension 4, Basis I, σ_x, σ_z, σ_xσ_z). e^{θx} ist genau dann orthogonal (Drehung), wenn x
  schiefsymmetrisch ist; der schiefsymmetrische Anteil ist 1-dimensional = span{Jm},
  Jm = [[0,−1],[1,0]] = G_dial|_V. Es gibt also **nur Drehungen um die b₃-Achse** — keine um b_C
  oder b_S. Numerischer Check (2000 Zufallselemente × 241 Winkel): 0 Treffer für eine Drehung
  der Algebra mit R → M (b₃ bleibt erhalten, M hat b₃ = sin 2α ≠ 0).
- **(b) nicht erfüllt:** In den vollen Sedenionen ist G e1 = −0,5·e9 = −(e1 e8)/2 ≠ 0 und
  G(e1 e8) = 0,5·e1 ≠ 1,5·e1 = e1·(G e8): i = L_{e1} macht G nicht ℂ-linear. Das äußere i ist
  kein Algebra-Element. **Berichtigung zur H582-Notiz:** der dortige Klammerwert „G e1 = 0“ ist
  numerisch nicht korrekt; richtig ist G e1 = −(e1 e8)/2. Die Schlussfolgerung (Komplexifizierung
  formal, äußeres i) bleibt unverändert.
- **(c) bestätigt (Geometrie-Kontrolle):** Randscheibe (b₃ = 0) und Meridian (b_S = 0) sind
  Großkreise durch R = (1,0,0) und C(R) = (−1,0,0). Der Schub R → M = (cos 2α, 0, sin 2α) ist
  eine Drehung um die **b_S-Achse** um −2α = −57,5693°; A → M (Route-2-Punkt → M) wäre eine
  Drehung um die b_C-Achse um +90°. Beides nicht im Bestand. Kontrolle: e^{αG_dial} hält R auf
  der Randscheibe (b₃ = 0 bleibt); der Boost-Typ e^{θσ_x} bewegt R in b_S-Richtung (b₃ = 0 bleibt).

## Bilanz

Der Schub lässt sich in der Meridian-Lesart **nicht** als Drehung lesen: es fehlt jede Drehung
um b_C oder b_S im Bestand. Der Schub bleibt die gesetzte Maske r66.2(b) mit der gesetzten
Entphasung r66.4(b); Z2 bleibt eigenes Bit („Kern-Zustand ist Ausgang der HC-Messung im
J_B-Kanal“, H579) neben der Meridian-Lesart (k852c). Randscheibe und Meridian bleiben zwei
verschiedene Großkreise — die H582-Folgefrage ist beantwortet (nein). Seed-Liste unverändert
(6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP3 offen. Nichts rückwärts bestimmt.

## Offene Stellen

- Vollständiger Wolfram-Lauf `k856b_gegenprobe.wl` (Engine nicht aktiviert; nachholen wie k855b).
- Mess-Watch (aus Erkundung PR #957): FCC-ee m_W ±1 MeV löst die ~7-MeV-Intervall-Spreizung von
  β_sym; DESI Σm_ν-Bound nähert sich 0,059 eV (Refutationsschwelle H227); BESIII m_τ ±0,04 MeV.
