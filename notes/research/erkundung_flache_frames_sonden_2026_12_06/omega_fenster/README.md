# Punkt 57: ω-Fenster der stetigen Drehung (Erkundung)

Abtastung von ω X_k (H526) im OP5-Sonden-Lauf, ω = −1 … +1, k = 9–15. Ergebnis in `../Aufbau_Erkundung.md`, Punkt 57.

- `k_omega_fenster.py` → `k_omega_fenster_out.txt` (287 Läufe; Aufruf `python3 k_omega_fenster.py <ω-Liste> <k-Liste> <Ausgabename>`)
- `k_omega_verteilung.py` → `k_omega_verteilung_out.txt` (Histogramme der t₀, Fenster bis 20)
- `k_omega_ueberlapp.py` → `k_omega_ueberlapp_out.txt` (Überlapp von X_k mit S, Frequenzen von A(ω))

Kein Lauf bleibt bis t = 20 positiv; negatives ω verlängert bis Median ≈ 4 (vereinzelt 7), positives verkürzt.
