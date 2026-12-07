# Punkt 61: Warum keine Viertel-Drehung in e₈ (Erkundung)

Teil der Erkundung „Frames im flachen Vier-Sektoren-Bild“, Text in `../Aufbau_Erkundung.md`, Punkt 61.

- `k_kein_w8.py` → `k_kein_w8_out.txt` (numpy/scipy, ca. 6 min): Frequenz-1-Lage von e₀, e₈; Suche bis Länge 5 nach Wörtern, die die Kern-Ebene (e₀, e₈) auf (e₀, e_k)
  bringen (keins); gespiegelte Sechser-Wörter mit den 14 Streben (e_i ± e_{i+8})/√2: W₈ genau mit einer oder drei Streben, ohne Strebe nur W₈².
- `k_kein_w8_b.wl` → `k_kein_w8_b_out.txt`: Wolfram-Gegenprobe (Strebe kein Nullteiler, e₀/e₈ Frequenz 1 für alle 84, ein Wort = W₈ exakt, ein Wort ohne Strebe = −1 auf (e₀, e₈)).

Grenze: Bis Länge 5 vollständig, gespiegelte Wörter der Länge 6 vollständig; allgemeine Nullteiler-Wörter größerer Länge nicht geprüft.
