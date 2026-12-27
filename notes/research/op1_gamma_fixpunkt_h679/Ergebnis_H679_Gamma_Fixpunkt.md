---
test: H679
blind: partial
not_blind: ["r23.4(a)/r28.2(c)-Werte (alpha=pi/6: 0,0006/0,40/0,86/1,0000; Hopf 1/2) lagen vor", "H671/v5-r186-Befund (alpha=pi/6 widerlegt, naechster artanh(1/2) |d|=9,946e-5) lag vor", "Register v5.16.0, Ziele beta_sym/gamma_L/eta_M (Z1, H668) lagen vor", "Autor-Wahl Kandidat 1 von 3 („alle drei“)"]
---

# Ergebnis H679: Kaskaden-Attraktor erreicht γ_L/η_M/β_sym nicht an ausgezeichnetem (θ, α) — 0 Treffer; 2D-Minimum nur 6,1e-8 an nicht ausgezeichnetem Winkel

**27.12.2026. Vorab-Notiz `Vorab_H679_Gamma_Fixpunkt.md` (Commit 4bc80d62, vor der Rechnung). Skript `k954_op1_gamma_fixpunkt.py` (float), Ausgabe `k954_out.txt` + `k954_daten.json`; unabhängige Gegenprobe `k954b_gegenprobe.py` (eigene Bisektion, andere Zufallssaat; Wolfram Engine nicht aktiviert, dokumentiert), `k954b_out.txt`; `vergleich.json` 10/10 in Toleranz (2D-Minima exakt gleich). Status: H679a/b/c nach Wortlaut — Urteil: **widerlegt** (kein Treffer an ausgezeichnetem (θ,α); OP1 bleibt global offen).**

## Kontrollen

- K0: r23.4(a) reproduziert (α=π/6: 0,0006/0,40/0,86/1,0000), Hopf b∞ = 0,5 auf 1e-12, H671-Min an ausgezeichnetem θ reproduziert (9,9497e-5 am Hopf-Punkt; H671: 9,946e-5). PASS.
- Gegenprobe: 10/10 in Toleranz.
- Frame: M-Lesarten der Readouts; Attractor des offenen Systems.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H679a (direkt) | 0 Treffer auf 7 θ × 4 α × 6 Readouts × Ziele | ≥1 Treffer bei 5e-8 | nicht erfüllt |
| H679b (invers) | 0 θ*-Treffer an ausgezeichnetem Winkel über 2000 α | θ* innerhalb 1e-6 rad | nicht erfüllt |
| H679b 2D-min | R1: 6,098e-8 bei θ=0,4386, α=0,3051 (nicht ausgezeichnet); R5 γ_L: 2,750e-7; R4 η: 8,734e-8 | Bericht | knapp über 5e-8, nicht ausgezeichnet |
| H679c | min\|γ_A−γ_L\| = 2,750e-7, min\|η_A−η_M\| = 8,734e-8, beide bei θ=0,4386, α=0,3051 | argmin ausgezeichnet? | nein |
| K1 Zufall | 0 Treffer (k954) bzw. 1 (k954b, andere Saat) auf 16 nonzero Register-Werte, 120000 Readouts, erwartet ~3,84 | Bericht | Zufallsniveau |

## Warum es nicht trägt / was es leistet

Der Attractor b∞(θ,α) = sin²θ/(1−cos²θ·cos2α) überstreicht als Kontinuum zwar Werte nahe β_sym (2D-Min 6,1e-8, gitterbegrenzt; im Kontinuum ist b∞ = β_sym lösbar), aber an keinem ausgezeichneten (θ,α) — weder direkt (H679a) noch invers (θ*(α) landet nie innerhalb 1e-6 rad an einem ausgezeichneten Winkel, H679b). Die γ_L-Frage ist damit scharf: γ_L = 1,8646997646 wird vom Attractor nicht an ausgezeichnetem Winkel erreicht (min 2,75e-7). H671s Befund (α=π/6) verallgemeinert sich auf die α-Ebene.

## Lesart

Z1/S2 bleiben gesetzt; Register v5.16.0 unverändert. OP1 lokal geschlossen im erklärten Rahmen (v5-r184), global offen — die Kaskade liefert γ_L nicht an ausgezeichnetem (θ,α). OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
