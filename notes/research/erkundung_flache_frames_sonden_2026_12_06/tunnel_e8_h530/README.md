# H530: Weg zu e₈ als Tunnelweg im OP5-Sonden-Lauf

Marcs Idee (07.12.2026): Die Natur wählt den Weg zu e₈ (Drehung e₀ → e₈, Zeit in der Kernphase) nur, wenn alle anderen Verbindungen zu sind (Tunneln).
Vorab `Vorab_H530.md` (Commit d4cd17e), Ergebnis `Ergebnis_H530.md` (trägt, mit Einschränkungen; WKB-Form nicht vorhanden).
Skript `k762_tunnel_e8_h530.py` → `k762_out.txt` (Daten `k762_daten.json`); Gegenprobe Wolfram `k762b_gegenprobe.wl` → `k762b_out.txt`;
Nachträge `k762c_nachtrag.py` → `k762c_out.txt` (T-Lesart Δ = π/4, Laufzeiten, Rang von W₈, Teildrehung fein) und `k762d_regel_min.py` → `k762d_out.txt`
(Nebenregel; die Zeile „Regel min“ in `k762_out.txt` hat die Regel nicht übergeben).
Werkzeuge: Python (scipy, Propagator auf Gitter), Wolfram (NDSolve, ein Treffer); Qiskit nicht nötig (keine Schaltung).
