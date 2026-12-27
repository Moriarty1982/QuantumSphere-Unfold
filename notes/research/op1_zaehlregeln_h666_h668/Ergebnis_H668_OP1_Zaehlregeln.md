---
test: H668
blind: partial
not_blind: ["Zaehlregeln DL/M, ABCK, Casimir/glatt und ihre gamma-Werte (H629/k904), Relationen beta_sym = sqrt((gamma_L-1)/(gamma_L+1)), gamma_L = gamma_M/gamma_T, beta_sym = 0,5494056 (Register) lagen im Bestand vor", "bekannter 0,6-sigma-Fenster-Treffer des DL/M-ABCK-Paars (H98)"]
---

# Ergebnis H668: Zählregeln unter der H666-Bedingung alle generisch; keine liefert β_sym exakt

**27.12.2026. Vorab-Notiz `Vorab_H668_OP1_Zaehlregeln.md` (Commit f09575b4, vor der Rechnung). Skript `k943_op1_zaehlregeln.py`, Ausgabe `k943_out.txt` + `k943_daten.json`; unabhängige Gegenprobe `k943b_gegenprobe.py` (math+Bisektion; Wolfram Engine nicht aktiviert, Grund wie H667), `k943b_out.txt`; `vergleich.json` 6 Werte in Toleranz. Status: H668a–c nach Wortlaut erfüllt — Urteil: **trägt teilweise** (alle drei Zählregeln sind mit der H666-Bedingung verträglich/generisch, aber keine liefert β_sym als exakten Zählwert; OP1 bleibt offen, S2 bleibt gesetzt).**

## Kontrollen

- γ_M, γ_T, γ_P reproduzieren H629 auf 15 Stellen; Residuen < 1e-30; γ_L = 1.86469976 (tex: 1.864700).
- Gegenprobe: γ_L und β_pair stimmen auf 15+ Stellen (rel ≤ 1e-14), 6/6 Vergleichswerte in Toleranz.
- Flächenstörung (Saat 668, 64 Versuche × 3 Regeln): 0/192 gestörte Wurzeln innerhalb 1e-12 eines Katalogwerts (Rationalen q≤100, ln2/(4π√3), π/√3, …) — exakte Werte nur auf Maß-null-Familien, konsistent mit H666. Zufallskontrolle nicht in der Gegenprobe gerechnet (dokumentiert).
- Frame: rahmenfreie Zählungen (Matrix-Zeile „Zählregeln“); das m_W-Fenster [0.545, 0.570] dient nur als Vergleich, nicht als Kriterium; Übersetzung ändert das Urteil nicht.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| a | γ_M=0,23753295796592066, γ_T=0,12738402314094803, γ_P=0,27406685823282999; γ_L=1,86469976460937; β_pair=0,54940564097452899867 | Wurzeln eindeutig, Residuen <1e-30 | erfüllt |
| b | 0/192 gestörte Wurzeln nahe exakten Katalogwerten | Anteil 0 (Maß null, H666) | erfüllt |
| c.1 | \|β_pair − β_sym\| = 4,0975e-8 | > 1e-9 (kein exakter Zählwert) | erfüllt |
| c.2 | β_pair = 0,54940564 im Fenster [0.545, 0.570] | Fenster-Treffer | erfüllt (bekannt, 0.6σ) |
| c.3 | Casimir/ABCK: β = 0,6044682 | > 1e-9 von β_sym entfernt | erfüllt (nur DL/M–ABCK trifft) |

Python 9 PASS, 0 FAIL.

## Warum es trägt / was es nicht leistet

Alle drei Zählregeln (DL/M, ABCK, Casimir/glatt) sind unter der H666-Abschlussbedingung generisch: keine gestörte Wurzel landet auf einem exakten Wert (0/192) — exaktes Nullwerden/Sonderwerte nur auf Maß-null-Familien, konsistent mit v5-r181. Das DL/M–ABCK-Paar liefert γ_L = 1.86469976 und β_pair = 0,5494056410; die Differenz zu β_sym = 0,5494056 beträgt 4,1e-8 — das ist die Rundungsgrenze des Registerwerts (7 Stellen), also der bekannte Fenster-Treffer, keine exakte Lieferung (Kriterium 1e-9 nicht erreicht). Casimir/glatt allein liegt mit β = 0,6045 weit daneben.

## Lesart

Die H666-Bedingung schließt keine der Zählregeln aus, und keine von ihnen leitet β_sym her — der Zählwert des DL/M–ABCK-Paars stimmt mit dem Postulat β_sym bis zur Register-Rundung überein, nicht darüber hinaus. Nachträglich (kein Befund): 4,1e-8 liegt innerhalb der Rundung von β_sym (±5e-8); eine Unterscheidung bräuchte ein Register mit mehr Stellen. OP1 bleibt offen: Herleitung von β_sym aus der Kaskadendynamik nicht geliefert; S2 bleibt gesetzt. Nächste Frage nur mit neuer Vorab-Notiz.

## Seed-Liste

Unverändert (6 Zahlen, 1 Bit, 8 Setzungen). S2 bleibt gesetzt, Z1 hängt an S2. Register v5.16.0 unverändert (keine neue registrierte Vorhersage). OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
