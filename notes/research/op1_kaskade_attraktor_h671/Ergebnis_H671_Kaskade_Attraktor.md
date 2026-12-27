---
test: H671
blind: partial
not_blind: ["r28.2(c)/r23.4(a)-Attraktorwerte und Hopf-Punkt lagen im Bestand vor", "Register-Werte (Z1 beta_sym, gamma_L, eta) lagen im Bestand vor", "artanh(1/2) = 0,5493061 vs beta_sym = 0,5494056 fiel beim Festlegen der Readouts nachtraeglich auf (R6 aufgenommen, Schranke nicht gelockert)", "Autor-Wahl Kandidat 2"]
---

# Ergebnis H671: Die Kaskade liefert β_sym nicht an einem ausgezeichneten Winkel

**27.12.2026. Vorab-Notiz `Vorab_H671_Kaskade_Attraktor.md` (Commit f7946ff5, vor der Rechnung). Skript `k946_op1_kaskade.py`, Ausgabe `k946_out.txt` + `k946_daten.json`; unabhängige Gegenprobe `k946b_gegenprobe.py` (math + eigene Bisektion; Wolfram Engine in dieser Umgebung nicht aktiviert, dokumentiert), `k946b_out.txt`; `vergleich.json` 14/14 in Toleranz. Status: H671a/b nach Wortlaut erfüllt — Urteil: **widerlegt** (kein Readout des r28.2(c)-Attraktors trifft β_sym/γ_L/η innerhalb ±5e-8 an einem ausgezeichneten Winkel; OP1 bleibt global offen).**

## Kontrollen

- K0: r23.4(a) reproduziert — b∞(α=π/6) bei θ = 1°/30°/60°/89,9° = 0,000609/0,400000/0,857143/0,999998 (r23.4(a): 0,0006/0,40/0,86/1,0000); Hopf-Punkt sin²θ=1/3: b∞ = 0,5 auf 1e-12. PASS.
- Gegenprobe: 14/14 Werte in Toleranz (b∞-Werte 1e-12, R6-Abdiff 1e-6, θ*-Werte 1e-9).
- Frame: Attractor als M-Lesart (Matrix-Zeile „Kaskaden-Attraktor“, Status offen, + „Feldenergie E/B-Anteile“ belegt); α = π/6 festgesetzt wie r23.4(a); Vergleich erst in M. Übersetzung ändert das Urteil nicht (keine Frame-Alternative trifft ebenfalls).

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| a (K1) | 0 Treffer; nächster: R6 am Hopf-Punkt artanh(½) = 0,549306144334, \|d\| = 9,946e-5 zu β_sym | ≤ 5e-8 an θ ∈ {Hopf, π/6, π/12} | nicht erfüllt |
| b (K2) | θ*(R6→β_sym) = 35,268419° vs Hopf 35,264386°: min\|Δθ\| = 7,03e-5 rad; alle anderen Readouts θ* fern ausgezeichnet | ≤ 1e-6 rad | nicht erfüllt |
| K3 | 3 Treffer auf 16 nonzero Register-Werte (erwartet ~2,4); 43 inkl. 0-Randartefakt | Bericht | Zufallsniveau |

Python PASS (K0), K1_hits=0, K2_hits=0.

## Warum es nicht trägt / was es leistet

Die geschlossene Form b∞(θ) = 2u/(1+u) (u = sin²θ, α = π/6) ist streng monoton in θ, überstreicht also ganz (0,1) — **jeder** β-Wert ist durch Wahl von θ erreichbar; das ist der Generizitäts-Punkt, warum K2 allein kein Befund wäre. Entscheidend ist K1: an keinem ausgezeichneten Winkel (Hopf-Punkt sin²θ = 1/3, π/6, π/12) trifft irgendein Readout β_sym/γ_L/η innerhalb der Register-Rundung ±5e-8. Die nächste Annäherung ist artanh(½) = 0,5493061 vs β_sym = 0,5494056 (Abweichung 9,9e-5 ≈ 2000× die Rundung) — kein Treffer, kein Befund. K3 bestätigt Zufallsniveau (3 vs ~2,4 erwartet ohne 0-Rand). Die Kaskadendynamik liefert β_sym also **nicht** an einem ausgezeichneten Winkel.

## Lesart

OP1 bleibt global offen (Herleitung von β_sym aus der Kaskadendynamik nicht geliefert); lokal geschlossen im erklärten Rahmen (v5-r184). S2/Z1 bleiben gesetzt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
