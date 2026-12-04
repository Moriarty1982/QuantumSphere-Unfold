# H438 / k668: J_B-Sprung als Austausch M <-> T (Rechnung und Gegenprobe)
- `Vorab_H438.md`: Vorab-Notiz (unveraendert). Ergebnis: `Ergebnis_H438.md`, Urteil **widerlegt** (K1, K2 erfuellt; K3, K4 verfehlt).
- `k668_jb_sprung_h438.py`: Hauptrechnung T1-T5 (numpy, sympy; qiskit nur als Bloch-Kontrolle der Kugel-Drehungen). Aufruf im Ordner: `python3 k668_jb_sprung_h438.py | tee k668_out.txt`. Ausgabe: `k668_out.txt`.
- `k668b_gegenprobe.wl`: unabhaengige Gegenprobe in Wolfram Language (T1 symbolisch, Kugel-Matrizen, T2 Bilanz, T3 Vorzeichentabelle, T4, T5). Die vorliegende Ausgabe `k668b_out.txt` entstand ueber den Wolfram-MCP-Evaluator (Print-Zeilen woertlich; Warnung `Symbol::undefined2` ist ein Lint-Hinweis, der Nullrest `-Abs'[1]` ein unausgewerteter Ausdruck mit Wert -1).
- Konvention T3: Impuls auf A := dS_A (Aenderung des Feldimpulses der Sonde); positiv laengs e (A -> B) = Anziehung.
- Voraussetzungen Python: `pip install numpy sympy qiskit`.
