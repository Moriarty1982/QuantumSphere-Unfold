# H504: Gibt der Bestand einen gemeinsamen Rahmen der Sektoren (S statt T), und schließt er C aus? (06.12.2026)

Anlass: Wahl des Autors vom 06.12.2026, 10:30 MEZ, nach H503 (Karte „Gemeinsamer Rahmen der Sektoren? (H504)“). Urteil **trägt teilweise**: Kein gemeinsamer Rahmen der Sektoren trennt S von T (Kopie = Generation und S8 legen beide Sektoren in die Kopienbasis, das erfüllen alle drei Modelle; der gemeinsame Versatz H273 ist kein gemeinsamer Erzeuger). Das Kanten-Wörterbuch H263 lässt als Trägerbedingung nur S zu, und C kann θ₁₂ und θ₁₃ nicht verschieben. „Nur Ströme“ ist in H263 enthalten; H263 bleibt gesetzt. Seed-Liste gleich, Register unverändert, OP4 offen.

- `Vorab_H504.md` (Commit ef07ef2, vor der Rechnung, unverändert)
- `Ergebnis_H504.md`
- `k735_gemeinsamer_rahmen_h504.py` mit Ausgabe `k735_out.txt` und `k735_err.txt` (leer); Fehlläufe `k735_out_lauf1_fehlerhaft.txt`, `k735_out_lauf2_fehlerhaft.txt` (und zugehörige `_err`-Dateien)
- `k735b_gegenprobe.wl` mit Ausgabe `k735b_out.txt` (von Hand übertragen, mit Warnungen getrennt); `k735_fundstellen.md` (Stichwortsuche und Wortlaut zu K3 (c))
- Werkzeuge: Python (sympy exakt, numpy, scipy) für K0–K3, Wolfram Language für K1 (F1, F2), K3 (a) und K2 (Klassenanteile von X_ν); Qiskit nicht einschlägig.
