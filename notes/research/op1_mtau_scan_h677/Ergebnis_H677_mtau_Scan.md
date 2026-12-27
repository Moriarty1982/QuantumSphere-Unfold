---
test: H677
blind: partial
not_blind: ["H675/v5-r190 fixierte den 2sigma-Schnitt m_W∩m_tau = [0,5491262780; 0,5493880890] und die Kandidaten-Tabelle (beta_sym ausserhalb, ln3/2 innerhalb)", "H319-Korridore lagen vor", "Register v5.16.0 lag vor", "ln3/2 = artanh(1/2) = beta_W der E4-Lesart (H633/H673) war bekannt", "Autor-Wahl Kandidat 3 ('danach kandidat 3')"]
---

# Ergebnis H677: Der m_τ-Korridor ist registerweit leer — nur ln3/2, Fixpunkt und 2^(1−γ_L) liegen darin, β_sym nicht

**27.12.2026. Vorab-Notiz `Vorab_H677_mtau_Scan.md` (Commit e1fa1579, vor der Rechnung). Skript `k952_op1_mtau_scan.py` (mpmath 40), Ausgabe `k952_out.txt` + `k952_daten.json`; unabhängige Gegenprobe `k952b_gegenprobe.py` (float + Bisektion, eigene Registersammlung; Wolfram Engine nicht aktiviert, dokumentiert), `k952b_out.txt`; `vergleich.json` 7/7 in Toleranz. Status: H677a/b nach Wortlaut — Urteil: **widerlegt** (kein derived Register-Wert im m_τ-Korridor; der Korridor ist registerweit leer; OP1 bleibt global offen).**

## Kontrollen

- K0: Korridor reproduziert H675 exakt: [0,549126277972388; 0,549388089049725] (H675: [0,549126277972; 0,54938808905]); z_τ(β_sym) = 2,268394419 (H675: 2,2684). PASS.
- Gegenprobe: 7/7 in Toleranz.
- Frame: M (β ist M-Wert; Korridor aus m_τ-Ablesung in M); kein Transportfaktor.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H677a | 0 von 83 Register-Werten (entries/model_state/dependencies/not_registered) im Korridor; 0 derived | ≥1 derived im Korridor für „trägt“ | nicht erfüllt |
| H677b | im Korridor: ln3/2 = 0,549306144334, Fixpunkt = 0,549315451920, 2^(1−γ_L) = 0,549160679313; β_sym = 0,5494056410 und β_pair = 0,549405640975 **nicht** darin | Bericht | ln3/2 nicht der einzige, aber β_sym außerhalb |
| K1 Zufall | erwartet ~1,1e-5 Register-Werte im Korridor (Breite 2,62e-4 über Spanne 2018), beobachtet 0 | Bericht | konsistent mit leer |

Python PASS (K0).

## Warum es nicht trägt / was es leistet

Der 2σ-m_τ-Korridor in β ist registerweit leer: keine der 83 numerischen Register-Werte (inkl. aller derived/set/measured/post_hoc/not_registered) liegt in [0,5491263; 0,5493881] — auch kein derived Wert, also keine Herleitung im Korridor. Von den ausgezeichneten Strukturwerten liegen nur ln3/2, der Fixpunkt und 2^(1−γ_L) darin — genau die drei H675-Überlebenden; β_sym und β_pair liegen oberhalb der Korridor-Kante (z_τ = +2,27σ). Damit ist die H675-Spannung vollständig quantifiziert: β_sym steht außerhalb des m_τ-2σ-Korridors, und nichts Registriertes liegt darin.

## Lesart

Z1/S2 bleiben gesetzt; Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. OP1 lokal geschlossen im erklärten Rahmen (v5-r184), global offen — mit der scharfen Fassung: β_sym = m_W-Optimum, aber registerweit kein Wert im m_τ-Korridor außer den drei nicht registrierten Kandidaten. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
