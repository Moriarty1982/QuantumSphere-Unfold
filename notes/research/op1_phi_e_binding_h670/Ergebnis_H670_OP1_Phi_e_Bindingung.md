---
test: H670
blind: partial
not_blind: ["H102/H494/H633-Befunde, Z3, sigma_phi, gamma_M (H668) und die m_tau-Formel (k908) lagen im Bestand vor", "H632-Folge war namentlich vorgeschlagen"]
---

# Ergebnis H670: Der Zählwert trägt die Φ_e–γ_M-Bindung nicht (7,18σ); keine Herleitung ersetzt sie

**27.12.2026. Vorab-Notiz `Vorab_H670_OP1_Phi_e_Bindingung.md` (Commit c3183bae, vor der Rechnung). Skript `k945_op1_phi_e.py`, Ausgabe `k945_out.txt` + `k945_daten.json`; unabhängige Gegenprobe `k945b_gegenprobe.py` (math, Gitter-Wurzelsuche), `k945b_out.txt`; `vergleich.json` 6 Werte in Toleranz. Status: H670a–c nach Wortlaut erfüllt — Urteil: **trägt teilweise** (die H102-Bindung x = γ_M/6 wird vom Zählwert nicht getragen und von keiner derived Φ_e ersetzt; P8 bleibt gesetzte Relation, Z3 Messzahl; OP1 lokal geschlossen nach v5-r184, global offen).**

## Kontrollen

- Die drei Lesarten reproduzieren H633/H494: m_τ(Zählwert) = 1777,13409906927 MeV (z = 2,2678σ), m_τ(γ_W) = 1776,99726011885 (z = 0,7473σ), m_τ(Φ_e=K) = 1776,96650951666 (z = +0,4057σ); Zusatzlesart m_τ(6·Z3) = 1776,9690 (z = 0,4336σ).
- Gegenprobe: m_τ-Werte stimmen auf 1e-10 MeV, d_sigma auf 1e-8, 6/6 in Toleranz.
- Frame: M (H102 ist Im-Sektor-Aussage in M); PDG-Massen wie k525/k908; σ_φ = 1,6e-6 (v5-r03).

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| a | z = 2,2678σ / 0,7473σ / +0,4057σ | ±0,005σ zu H633/H494 | erfüllt |
| b | x = γ_M/6 = 0,0395888263276534; \|Z3 − x\| = 1,1485628e-5 → d = 7,1785σ | d > 3σ | erfüllt — Bindung nicht getragen |
| c | 0 derived Werte innerhalb 1e-6 von Z3 oder π/4 − γ_M/2 im Register | 0 Treffer | erfüllt — keine Ersetzung |

Python 5 PASS, 0 FAIL.

## Warum es trägt / was es nicht leistet

Der Zählwert γ_M (H668) setzt x = γ_M/6 = 0,0395888263 — das liegt 7,18σ (σ_φ = 1,6e-6) neben der Messzahl Z3 = 0,0395773407. Also trägt der Zählwert die H102-Bindung (P8: Φ_e = π/4 − γ_M/2) nicht. Und im gesamten Register (model_state + entries + not_registered) findet sich kein derived Wert in der Nähe von Z3 oder π/4 − γ_M/2 — keine Herleitung von Φ_e ersetzt die Bindung. Die H494-Lesarten bleiben, was sie waren: ohne Zählung sitzt der Selbstbezug Φ_e = K besser (+0,41σ), mit Zählwert 2,27σ — ein Lesartenvergleich, kein Befund (H632).

## Lesart

P8 bleibt ungezählte gesetzte Relation (Scan-Fund), Z3 bleibt Messzahl — genau wie H633 festhielt. Für OP1 ändert sich nichts: β_sym bleibt Zählwert im erklärten Rahmen (v5-r184), die globale Herleitung bleibt offen; die H666-Abschlussbedingung wird mitgeführt. Nachträglich (kein Befund): die 7,18σ hängen an σ_φ = 1,6e-6; mit σ_φ = 7,8e-7 (H158d) wären es ~14,7σ. Nächste Frage nur mit neuer Vorab-Notiz (Vorschlag aus H633: Z3 ≈ γ_W/6 mit Zufallskontrolle).

## Seed-Liste

Unverändert (6 Zahlen, 1 Bit, 8 Setzungen). P8 bleibt gesetzt, Z3 Messzahl. Register v5.16.0 unverändert. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
