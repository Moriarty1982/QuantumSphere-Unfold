# v4.10.0-r80: Datiertes Register des Modellstands und seiner Vorhersagen für Version v5.7.0 (Stand 29.11.2026)

Register-Runde ohne Rechnung, Nachfolger von r75 (v5.6.0, 28.11.2026). r75 bleibt sichtbar und unverändert; für Messungen vor der Veröffentlichung
von v5.7.0 bleibt r75 der Test. Übernimmt die Änderung von r76 (Zweigvorzeichen als Folge von √m ≥ 0 und N̂ reell) und das Ergebnis des θ₁₂-Strangs
H246–H269 (Runden r77, r78). Keine Messung nach dem 28.11.2026 benutzt, kein r75-Wert verschoben. Kompakte Tabelle: `register_v5_7_0.md` (englisch).

| Teil | Inhalt |
|---|---|
| r80.1 | Regel des Autors (28.11.2026) wiederholt; Nachfolge r75 → r80 |
| r80.2 | Eingaben: φ gemessen (Vorzeichen folgt); β_sym aus Zählpostulat; K = ⅔ unter J; Brannen/H99 gesetzt; N̂ reell gesetzt (H173); Zweigvorzeichen Folge (r76.9); neu: G_anti (H246), Wörterbuch Kopie↔Kante (H263), „Kopie = Generation“ (H264/H265), Anteil ⅔ (H261), Vorzeichenbit offen (H268/H269), Vorzeichen von sin δ im vollen Modell nicht festgelegt |
| r80.3 | Vorhersagetabelle mit Spalte „chg“ (=, ch., new, wd.); neue Zeilen mit Kriterium „> 3σ“, in r80 festgelegt |
| r80.3a | Welche Lesart welche ist (θ₁₂: H9 / H176 / minimal K₂ / volles Modell; θ₁₃; θ₂₃; δ_CP) – schließen sich aus |
| r80.4 | Abhängigkeiten (H227 mit r76-Änderung; minimal K₂; volles Modell; H208-Zeile zurückgezogen) |
| r80.5 | Jede geänderte Zeile mit Begründung (Modellfortschritt oder Fehler) |

## Geänderte Zeilen gegenüber r75

| Zeile | r75 (v5.6.0) | r80 (v5.7.0) | Begründung |
|---|---|---|---|
| Zweigvorzeichen (r75.2, H227 „gesetzt“) | Setzung des Autors | Folge von √m ≥ 0 und N̂ reell | Modellfortschritt (r76.9, H245) |
| sin²θ₁₂ Strukturlesart H206–H208 | ≈ 0,318–0,3195; 0,3155 mit Zusatzterm und \|sin δ\| ≈ 1; Kriterium JUNO ≈ 0,3036 mit maximaler CP | nur Minimalvorhersage K₂: 0,3195 (κ an θ₁₃ gepinnt, k463) bzw. 0,3198 (Stärke tan φ, k417) | Fehler: H208 suchte nur Einzelrichtungen und Paare (H246) |
| θ₁₂–CP-Korrelation, Boden 0,3155 | Vorhersage | zurückgezogen | Fehler im Suchraum (H246) |
| sin²θ₁₂ volles Modell | — | 0,30405 (k478, k480) | Modellfortschritt (H254–H269; H261 trägt, H263 Z01) |
| sin²θ₁₃ volles Modell | — (nur H176, H207) | 0,02180, Vorhersage statt Eingabe der Strangstufe (Regel iv) | Modellfortschritt (H261) |
| sin²θ₂₃ volles Modell | — | 0,49449 | Modellfortschritt |
| δ_CP volles Modell | — | \|δ\| = 101,5°, Vorzeichen offen; mit H125 ≈ 258,5° | Modellfortschritt; Vorzeichen nicht festgelegt (H265, H268) |
| übrige Zeilen | wie gedruckt | unverändert (H227 bleibt: NO, Σm_ν 59,30 ± 0,24 meV, m 0,379/8,808/50,11 meV, m_β 8,87, m_ββ 1,29–4,00 meV) | — |

Hinweis: In `qam/recipes/data/register_corrections.json` ist die H246-Korrektur (`C-H246-theta12-fork`) als „model progress“ eingetragen; r80 führt sie
nach Auftrag als **Fehler** (zu kleiner Suchraum). Beim Nachziehen von QAM abgleichen.

Quellen: Ausgaben `k417_out.txt` (H207), `k463_out.txt`, `k463c_out.txt` (H246), `k478_out.txt` (H261), `k480_out.txt` (H263), `k485_out.txt` (H268)
unter `notes/research/hilbert_shift_felder_2026_11_24/`; Ergebnis-Notizen H252, H258, H264, H265, H269. Jede Zahl gegen die Ausgabedatei geprüft.
Rundentext: `rounds/v4100_r80_round.tex` (noch nicht an die Schichtdatei angehängt). Keine Rechnung, kein Qiskit, kein HDL/MMA-Vergleich.
Guard-Prüfung `tools/qs.py guards`: 0 Kandidaten. Guards unverändert, OP1–OP5, C5, C6/T2 offen.
