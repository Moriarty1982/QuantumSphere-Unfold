# Punkt 67: erster Einsatz der Wortsuche für W₈ (Erkundung)

Teil der Erkundung „Frames im flachen Vier-Sektoren-Bild“, Text in `../Aufbau_Erkundung.md`, Punkt 67. Werkzeug: `tools/wortsuche/` (README dort).

- `k_wortsuche_w8.py` → `k_wortsuche_w8_out.txt`, Wörter in `k_wortsuche_w8_woerter.json`: Kürzung des Wortes aus Punkt 63 (18 → 16) und
  Drehungs-Konjugation h·u·h⁻¹ (u zyklisch gedrehtes Wort der Länge 6 für W₁^{±1} oder W₉^{±1}, Konjugator h vollständig bis Länge 5).
- `k_suche_bis8_out.txt`: `python -m wortsuche suche --ziel W8 --min 1 --max 8` (kein W₈ bis Länge 8, 637 s statt ca. 8 h in Punkt 62).
- Wolfram-Gegenprobe `k_wortsuche_w8_b.wl` → `k_wortsuche_w8_b_out.txt` (beide Wörter der Länge 16 symbolisch exakt).
