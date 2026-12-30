# v5-r230: H716 — φ-Provenienz-Sonde (Herkunft des Messwerts φ und des Massenkanalwerts 6φ)

Runde v5-r230 des Quantum Sphaera Companion (30.12.2026). Test H716 (k991/k991b), Autor „weiter“.
Vorab-Notiz vor der Rechnung committet und gepusht (b23d2ffc). Auslöser-Check: H96 weiterhin
datenblockiert (DR3 nicht erschienen; siehe H715).

## Befund

**H716: trägt (Provenienz-Sonde).**

- **K0 + Numerik:** Register exakt (27/15/21, 14/3/3/1, 44 set-Items, 7 β-LB; φ-Zeile eine der
  3 measured). δ_e = π/12 − φ = 0,2222220471 liegt **+0,445σ** an H158d δ_exp = 0,2222217 ± 7,8e-7.
  6φ = 0,2374640442; γ_H102 = 2(π/4 − 3δ_e) = 0,2374640442, **|diff| = 0 exakt** — H102 ist
  algebraisch identisch mit γ = 6φ. Bogen-Wert 0,2374638 = 6·Z3(7 Dezimalen) exakt
  (Rundungsdifferenz 2,44e-7, im c-Fenster H706).
- **11/11 Fundstellen** mit Zitaten; **Provenienz-Graph 10/10 Knoten** klassifiziert
  (3 measured: m_e/m_μ, δ_e, φ; 3 set: Brannen-Form r4, γ=6φ-Bindung = d3/P8, K = postulate J
  [extern entlastet H708]; 1 definition: x := π/12 − δ_e, k525 (h); 3 derived: π/12-Zweig
  [H168a symbolisch + H547 J_B-Invarianz], Neutrino-Kreuzprobe δ_ν = π/6 − x [H168b,
  Identität 1e-12], 6φ).
- **Antwort:** Der Wert 6φ wird **ohne γ** extrahiert (H168b-Zitat γ-frei: nur Massen, K,
  Brannen-Form, π/12-Zweig); die **Bindung γ = 6φ ist genau d3/P8** (k525 (s)/H102; H711).
  **Neue offene Kante: die c-Wahl** (warum der geladene Sektor bei c = 1 den Zweig π/12 nimmt,
  H168/H167 — π/12 ist doppelt gestützt, die Wahl nicht).
- **Namens-Kollision dokumentiert:** Register-„Z3“ = Wörterbuch (formerly Z5, a₀ = 30°, Bit B4),
  Bogen-„Z3“ = φ — zwei verschiedene Objekte.

## Dateien

- `rounds/v5_r230_round.tex` — Tex-Runde (outline 228, guards 0, lokaler Build candidate-built,
  0 LaTeX-Fehler).
- Test-Ordner: `../op1_phi_provenienz_h716/` (Vorab, Skript k991, Gegenprobe k991b,
  vergleich991.json 20/20, Ergebnis, QAM-Receipt b2ac2166c6847d65 / Record D2F6F271, continue).

## Guards

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5,
C6/T2 offen — kein OP wird als geschlossen dargestellt; nichts veröffentlicht; keine neue
Λ-Rechnung (OP5-Sperre).
