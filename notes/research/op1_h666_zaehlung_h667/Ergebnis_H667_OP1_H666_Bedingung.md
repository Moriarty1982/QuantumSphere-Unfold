---
test: H667
blind: partial
not_blind: ["Ring-Zaehlgleichung, 36 Gleichungen je Drehsinn und naechste Wurzeln (3,3077/3,4984) aus H629/v5-r146 lagen im Repo vor", "gamma_T/M/P aus H629 bekannt"]
---

# Ergebnis H667: H666-Abschlussbedingung auf der OP1-Ring-Zaehlgleichung — verträglich, selektiert nichts

**26.12.2026. Vorab-Notiz `Vorab_H667_OP1_H666_Bedingung.md` (Commit 2f639ab3, vor der Rechnung). Skript `k942_op1_h666.py`, Ausgabe `k942_out.txt` + `k942_daten.json`; unabhaengige Gegenprobe `k942b_gegenprobe.py` (math + Bisektion; Wolfram Engine in dieser Umgebung nicht aktiviert), Ausgabe `k942b_out.txt`; Vergleich `vergleich.json` (6 Werte, alle innerhalb Toleranz). Status: H667a–d nach Wortlaut erfuellt — Urteil: **traegt teilweise** (die H666-Abschlussbedingung ist mit der gesetzten Zaehlfamilie vertraglich, aber sie waehlt kein k und leitet beta_sym nicht her).**

## Kontrollen

- Wurzelzahl reproduziert H629 exakt: 36 Wurzeln bei s=+1, 20 bei s=−1 (16 Gleichungen ohne Wurzel in (0,5; 12]), 56 gesamt; Residuen < 1e-30 (max 8,25e-35).
- Abschneidefehler A2 < 1e-30 (max 9,96e-34).
- gamma_T/M/P stimmen mit H629 auf 15 Stellen ueberein (Gegenprobe auf 16 Stellen).
- Stoerungs-Monte-Carlo (Saat 667, N=64 Familien, delta in [−1e-3; 1e-3] auf gamma_T/M/P): 3584 gestoerte Gleichungen, 0 mit |k*−n| < 1e-8. Die Zufallskontrolle ist nicht in der Gegenprobe gerechnet (dokumentiert).
- Frame: rahmenfreie Algebra und Zahlen (Matrix-Zeile „Zaehlregeln“); die Uebersetzung nach M aendert das Urteil nicht (nur beta wird verglichen, kein m_W-Fenster im Kriterium).

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| a.1 Wurzelzahl | 36 (s=+1) / 20 (s=−1), 56 gesamt | = H629 | erfuellt |
| a.2 Residuen | max 8,25e-35 | < 1e-30 | erfuellt |
| a.3 min \|k*−n\| | 0,00615548 (s=+1, A2, g=1, Z, P; k*=1,99384452417974871) | > 1e-8 | erfuellt — kein exaktes Nullwerden |
| b.1 Kontrolle | min \|k*−n\| in (1e-3; 1e-1) | Sensitivitaet | erfuellt |
| c.1 Stoerung | 0 / 3584 mit \|k*−n\| < 1e-8 | Anteil 0 | erfuellt — Mass null, konsistent mit H666 |
| d.1 k=4 | min \|F(4)\| = 0,123909 ueber alle 72 Gleichungen | > 1e-8 | erfuellt — k=4 nicht selektiert |

Python 8 PASS, 0 FAIL. Gegenprobe (unabhaengig): n_roots=56, min_dist=0,006155475820, min_abs_F_at_k4=0,123909154384, gammas gleich — 6/6 Vergleichswerte innerhalb Toleranz.

## Warum es traegt / was es nicht leistet

Die H666-Abschlussbedingung „kein exaktes Nullwerden fast ueberall“ (v5-r181) uebertraegt auf die gesetzte Ring-Zaehlfamilie: keine der 72 Gleichungen hat eine Wurzel innerhalb 1e-8 einer ganzen Zahl, und unter kleinen Stoerungen der gamma-Werte bleibt der Anteil exakten Nullwerdens 0 — exakt wie die Mass-null-Aussage von H666 vorhersagt. Gleichzeitig selektiert die Familie kein k (insbesondere nicht k=4; min |F(4)| = 0,124), und die naechste Wurzel liegt bei k* = 1,9938 (Abstand 6,2e-3 zu n=2), nicht bei einem aus der Holonomie motivierten Wert.

## Lesart

Die Zaehlfamilie ist unter der H666-Bedingung „generisch“ (kein exaktes Nullwerden), aber sie waehlt nichts: OP1 bleibt an den Zaehlregeln haengen, die Herleitung von beta_sym aus der Kaskadendynamik bleibt offen. Die H666-Bedingung schliesst keinen Zaehlwert aus und bestaetigt keinen. NachfolgendeMDBemerkung (kein Befund): der naechste Wurzelabstand 6,2e-3 ist Groessenordnung wie die Abstaende in H629 (3,3077/3,4984 zu k=3/4) — die Familie naehert sich ganzen Zahlen an, trifft sie aber nie exakt. Naechste Frage nur mit neuer Vorab-Notiz.

## Seed-Liste

Unveraendert (6 Zahlen, 1 Bit, 8 Setzungen). S2 bleibt gesetzt, beta_sym Zaehlpostulat. Register v5.16.0 unverändert (keine neue registrierte Vorhersage). OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
