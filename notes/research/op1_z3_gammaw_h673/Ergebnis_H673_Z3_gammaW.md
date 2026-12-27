---
test: H673
blind: partial
not_blind: ["gamma_W = 0,2374758275 (E4, beta_W = ln3/2) und gamma_Z lagen im Bestand vor (k908/H633)", "Z3 = 0,0395773407, sigma_phi = 1,6e-6 (v5-r03) bzw. 7,8e-7 (H494) lagen vor", "H670-Befund d_Z = 7,1785sigma lag vor", "H633-Vorschlag 'Z3 ~ gamma_W/6 mit Zufallskontrolle' war namentlich vorgeschlagen", "Autor-Wahl Kandidat 1"]
---

# Ergebnis H673: Z3 ≈ γ_W/6 numerisch getroffen (1,23σ), aber nicht registergetragen

**27.12.2026. Vorab-Notiz `Vorab_H673_Z3_gammaW.md` (Commit b2e84e96, vor der Rechnung). Skript `k948_op1_z3_gammaw.py` (mpmath 40 Stellen), Ausgabe `k948_out.txt` + `k948_daten.json`; unabhängige Gegenprobe `k948b_gegenprobe.py` (math, Wolfram Engine nicht aktiviert, dokumentiert), `k948b_out.txt`; `vergleich.json` 9/9 in Toleranz. Status: H673a/b nach Wortlaut — Urteil: **trägt teilweise** (a erfüllt: d_W = 1,2274σ ≤ 3; b nicht erfüllt: γ_W nicht im Register, Zählgleichung um 4,72e-4 verletzt). Z3 bleibt Messzahl, γ_W bleibt E4 (nicht registriert); OP1 lokal geschlossen (v5-r184), global offen.**

## Kontrollen

- K0: reproduziert H633/H670 — γ_W = 0,23747582754909263393 (H633: 0,2374758275), d_Z = 7,178518807 (H670: 7,1785), γ* = 6·Z3 = 0,2374640442, S(γ_L(β_W))−1 = +4,7248e-4 (H633: ~4,7e-4), S(γ_L(β_Z))−1 = −1,2e-10. PASS.
- Gegenprobe: 9/9 in Toleranz.
- Frame: Zählregeln (Matrix 2.2), H102-Identität in M; σ_φ primär 1,6e-6, sekundär 7,8e-7 gerechnet — Urteil nach primär; mit sekundärem σ läge d_W bei 2,52σ (immer noch ≤ 3, aber am Rand).

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H673a | x_W = γ_W/6 = 0,0395793045915; d_W = 1,2274σ (sek. 2,5178σ); d_Z = 7,1785σ | d_W ≤ 3σ | erfüllt |
| H673b | γ_W nicht im Register; \|S(γ_L(β_W))−1\| = 4,7248e-4 | registriert UND \|S−1\| ≤ 1e-9 | nicht erfüllt |
| K1 | p2 = 4,5e-4; p_obs = 2,5e-4; 8×p_obs = 2,0e-3 (Saat 673, N=20 000, [0,035;0,045]) | Bericht (H633 c: p ≤ 0,05) | Treffer unter Null selten, aber γ_W ist eine von Hand gewählte Lesart |

Python PASS (K0), a=True, b=False.

## Warum es teilweise trägt / was es nicht leistet

Z3 ≈ γ_W/6 trifft numerisch: x_W = 0,0395793046 liegt nur 1,23σ (σ_φ = 1,6e-6) neben Z3 = 0,0395773407 — deutlich näher als der Zählwert x_Z (7,18σ, H670). Die Zufallskontrolle zeigt: Ein zufälliger x-Wert in [0,035; 0,045] landet mit p_obs = 2,5e-4 innerhalb d_W von Z3 (8 Vergleiche: 0,2 %) — der Treffer ist also selten, aber γ_W = γ_L(ln3/2)·γ_T ist gerade die eine von Hand gewählte E4-Lesart (β_W = ln3/2 = artanh ½), die die Zählgleichung um 4,7e-4 verletzt und nicht registriert ist. Register-Trägerschaft (b) fehlt damit; nach Vorab-Regel zählt das nicht als Herleitung. γ_W/6 ist eine bemerkenswerte numerische Nähe (Koide-Punkt γ* = 6·Z3 = 0,2374640 liegt zwischen γ_W und γ_Z), aber kein registergetragener Befund.

## Lesart

Z3 bleibt Messzahl, γ_W bleibt E4 (nicht registriert, verletzt Zählgleichung), P8 bleibt gesetzte Relation. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. OP1 lokal geschlossen im erklärten Rahmen (v5-r184), global offen. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
