# H505 · Kanten-Wörterbuch aus der Produktregel der Kopien (Urteil: trägt teilweise)

Vorab: `Vorab_H505.md` (Commit ff6d3c7). Ergebnis: `Ergebnis_H505.md`. Produkte orthonormaler Generationsfelder sind exakt Ströme in der dritten Kopie; aus Produkten gebaute Kopplungen enthalten S, T und C stehen in jeder Fassung senkrecht darauf. Neu benannt: „Kopplung aus Produkten der Generationsfelder“ (Bestand: Lesart C1). Seed-Liste gleich, Register unverändert, OP4 offen.

| Datei | Inhalt |
|---|---|
| `k736_woerterbuch_h505.py` | Hauptrechnung (Python/numpy, sympy exakt für die Produktformel); Aufruf `python3 k736_woerterbuch_h505.py > k736_out.txt 2> k736_err.txt` |
| `k736_out.txt`, `k736_err.txt` | Ausgabe (K0–K3), Fehlerausgabe leer |
| `k736b_gegenprobe.wl`, `k736b_out.txt` | Wolfram-Gegenprobe (K1 exakt, K2-Reste); Ausgabe von Hand aus dem Evaluator übertragen, Warnungen getrennt |
| `k736_fundstellen.md` | Stichwortsuche im Bestand: Kommutator/Produkt der Generationsfelder |

Bausteine: k481 (H264), k510 (H293, Lagen N und G±), k732 (S, T, C), k735/PR 790 (Fassungen des gemeinsamen Anteils, von Hand übernommen). Werkzeugwahl: Python für die Zahlen, sympy und Wolfram für exakte Teile; Qiskit nicht einschlägig.
Grenzen: Wörterbuch W ist für den Test gesetzt (K3); Rest auf Gleitkomma-Ebene ≤ 1e-15, exakt (sympy, Wolfram) wo angegeben; `L_Z(u_k)` hat die Norm 2·‖u_k‖ = 1,633 (nicht 2).
Urteil: folgt.
