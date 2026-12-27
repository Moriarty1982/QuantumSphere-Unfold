---
test: H672
blind: partial
not_blind: ["Hopf-Kette S^15->S^8->S^4->S^2 und Fasern lagen im Bestand vor (cascade_endpoint, thm:hopf)", "Hopf-Wert 1/sqrt(3) und beta_sym=sin(theta_H/2) lagen im Bestand vor (H352)", "Register-Readouts (H668) und Register-Werte lagen im Bestand vor", "artanh(1/2)=0,549306 im m_W-Korridor (H271) und als naechster Kaskaden-Wert (H671) nachtraeglich bekannt — Schranke nicht gelockert", "Autor-Wahl Kandidat 3"]
---

# Ergebnis H672: Die Hopf-Kette liefert β_sym nicht als direkte Zählung

**27.12.2026. Vorab-Notiz `Vorab_H672_Hopf_Kette.md` (Commit 9e018856, vor der Rechnung). Skript `k947_op1_hopf_kette.py`, Ausgabe `k947_out.txt` + `k947_daten.json`; unabhängige Gegenprobe `k947b_gegenprobe.py` (math, andere Code-Struktur; Wolfram Engine nicht aktiviert, dokumentiert), `k947b_out.txt`; `vergleich.json` 8/8 in Toleranz. Status: H672a nach Wortlaut erfüllt — Urteil: **widerlegt** (kein Generator der Hopf-Kette trifft β_sym/γ_L/η innerhalb ±5e-8; OP1 bleibt global offen).**

## Kontrollen

- K0: Hopf-Wert 1/√3 = 0,5773502692 erscheint mit |d| = 0,0279447 zu β_sym (H352: 0,0279448); 1/√2 mit |d| = 0,1577. Beide ohne Treffer — Schranke konsistent. PASS.
- Gegenprobe: 8/8 Werte in Toleranz (n_generators, Hopf-Werte, H672a_hits, best1, K1).
- Frame: Zählregeln (Matrix 2.2, belegt) + Kaskaden-Attraktor (offen, H671); Hopf-Wert liest in R (r61.1(b)); Zählverhältnisse sind invariant, Vergleich in M. Übersetzung ändert das Urteil nicht.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H672a | 0 Treffer von 84 Generatoren; nächster β = √((15/8−1)/(15/8+1)) = 0,5516772844, \|d\| = 2,272e-3 | ≤ 5e-8 gegen β_sym/γ_L/η | nicht erfüllt |
| K0 | 1/√3, |d| = 0,0279447 (H352 bestätigt) | Kontrolle | PASS |
| K1 | 1 Treffer (nur 0-Artefakt ln 1 = 0 vs Register-0) von 84×17, erwartet ~9,5e-6 | Bericht | Artefakt, kein Befund |

Python PASS (K0), H672a_hits=0.

## Warum es nicht trägt / was es leistet

Die 84 Generatoren aus den Hopf-Zahlen F = {1,2,3,4,7,8,15} (Fasern S¹,S³,S⁷; Basen S²,S⁴,S⁸,S¹⁵) mit den eigenen Lesarten des Bestands (H668-Readout √((γ−1)/(γ+1)), H352-sin-Lesart, Hopf-Wert 1/√a, γ = a, η = ln a) treffen β_sym/γ_L/η nicht innerhalb der Register-Rundung ±5e-8. Der nächste Wert ist √((15/8−1)/(15/8+1)) = 0,55168 (|d| = 2,3e-3, ~45 000× die Rundung). Die Zufallskontrolle zeigt nur den 0-Randartefakt (ln 1 = 0 vs Register-Eintrag 0) — bei 5e-8 ist jeder echte Treffer ~10⁵× über dem Erwartungswert. Die Hopf-Kette ist damit als **direkte** β-Quelle widerlegt; die Hopf-Lücke (H352: Casimir-Fläche √(j(j+1)) vs j+½) bleibt die erklärende Lesart des Abstands 1/√3 ↔ β_sym.

## Lesart

OP1 bleibt global offen (Hopf-Kette liefert β_sym nicht direkt; Kaskaden-Attraktor an ausgezeichneten Winkeln ebenfalls nicht, H671); lokal geschlossen im erklärten Rahmen (v5-r184). S2/Z1 bleiben gesetzt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
