---
test: H669
blind: partial
not_blind: ["Register v5.16.0, Seed-Liste, H667/H668-Befunde, r59-OP5-Template lagen vor", "Frame Horizon (H105/V1) im ersten Lauf nachträglich gesehen — Nachtrag in der Vorab-Notiz vor dem zweiten Lauf, dieser Punkt nicht blind"]
---

# Ergebnis H669: OP1 im erklärten Rahmen lokal geschlossen (r59-Sinne); Restdefekte = 13 gesetzte Annahmen

**27.12.2026. Vorab-Notiz `Vorab_H669_OP1_Restdefekt.md` (Commit e6beeb66, Nachtrag 6300a96f vor dem zweiten Lauf). Skript `k944_op1_restdefekt.py`, Ausgabe `k944_out.txt` + `k944_daten.json`; unabhängige Gegenprobe `k944b_gegenprobe.py`, `k944b_out.txt`; `vergleich.json` 6 Werte in Toleranz. Status: H669a–d nach Wortlaut erfüllt — Urteil: **trägt teilweise** (OP1 lokal geschlossen im erklärten Rahmen; global offen).**

## Kontrollen

- Ketten: 27/27 entries lösen `depends_on` auf die 15 dependency blocks auf, 0 dangling; 15/15 blocks mit frame/derived/set/measured/post_hoc; 21/21 model_state mit kind+class+source.
- Nachtrag (dokumentiert): Frames der blocks sind {M, Horizon} — Horizon nur bei H105 via setting V1; Kriterium d.1 entsprechend präzisiert, vor dem zweiten Lauf in der Vorab-Notiz festgehalten.
- Gegenprobe: eigene JSON-Auswertung, 6/6 Werte in Toleranz (27/15/21 counts, 13 set, |diff|=2,547096e-11, 44 set in deps).
- Frame: Buchführungsinventur, kein Rechen-Frame; Frame-Angaben nur auf Deklariertheit geprüft.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| a | 27 entries / 15 deps / 21 model_state, 0 dangling | Ketten vollständig | erfüllt |
| b | Klassen: 1 β-Kette (computed from postulate), 13 set standalone, 3 measured, 4 derived-other; 44 set in dep blocks; alle set mit source | rückverfolgbar | erfüllt |
| c.1 | \|β_register − β_pair(H668)\| = 2,547e-11 | < 1e-9 | erfüllt (dieselbe Zählkette) |
| c.2 | \|β_Z1(7 Stellen) − β_pair\| = 4,097e-8 | ≤ 5e-8 (Rundungsgrenze) | erfüllt |
| d | Frames {M, Horizon} | deklariert | erfüllt |

Python 8 PASS, 0 FAIL.

## Restdefekt-Liste (die 13 standalone-Setzungen)

K=2/3 (Postulat J), Brannen-Form + H99-Sektorzuordnung, N-hat real (Re-Sektor), one-field mixing + circulant/tree-level, theta_12-Korrektur nur aus G_anti, Wörterbuch copy↔edge, copy=generation, share 2/3 (Massen o_k, Ströme c_k), sign bit S-A-hat, Achsenkonvention F, Platzhalter CT-001/002/004 + S1 + V1, Seed-Liste (6/1/8) als Buchführung. Dazu 1 β-Kette (S2 → β_sym, γ_L, γ_M/γ_T/γ_P), 3 measured, 4 derived.

## Lesart

Im erklärten Rahmen — Frame M (plus Horizon via V1 für H105), Zählregel S2 mit C1, Readout γ_L = γ_M/γ_T — folgt jede der 27 Registerzeilen aus der Abhängigkeitskette, deren Wurzel das model_state ist; β_sym ist dort der Zählwert (Konsistenz zu H668: 2,5e-11 zur register-computed-Zahl, 4,1e-8 zur 7-stelligen Z1-Rundung). Damit ist OP1 **lokal geschlossen im r59-Sinne**: keine offene Klasse innerhalb des erklärten Rahmens; die Restdefekte sind genau die 13 gelisteten Setzungen, alle mit source. **Global offen** bleibt die Herleitung von β_sym aus der Kaskadendynamik jenseits der Register-Präzision; die H666-Abschlussbedingung (kein exaktes Nullwerden fast überall) wird mitgeführt. Nachträglich (kein Befund): Horizon/V1 ist der einzige non-M-Frame in den Ketten.

## Seed-Liste

Unverändert (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.16.0 unverändert. OP1 bleibt global offen; OP1–OP5, C5, C6/T2 werden nicht als geschlossen dargestellt — die lokale Schließung ist eine Aussage über den erklärten Rahmen, keine globale.
