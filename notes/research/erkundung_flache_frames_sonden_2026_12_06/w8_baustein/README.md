# Punkt 63: W₈ aus Nullteiler-Bausteinen (Erkundung)

Teil der Erkundung „Frames im flachen Vier-Sektoren-Bild“, Text in `../Aufbau_Erkundung.md`, Punkt 63.

- `k_w8_baustein.py` → `k_w8_baustein_out.txt`, `k_w8_baustein_woerter.json` (ca. 6 min): 240 ganzzahlige Elemente aus gespiegelten Sechser-Wörtern; Baustein c mit
  c e₀ = ±e₀, c e_k = ±e₈; W₈ = c W_k c⁻¹ als Wort der Länge 18 für jedes k = 9 … 15 (Wörter für W_k aus `../nullteiler_drehung_zeit_h527/k759c_woerter.json`).
- `k_w8_baustein_b.wl` → `k_w8_baustein_b_out.txt`: Wolfram, exakt: c ganzzahlig, W₉-Wort = W₉, c W₉ c⁻¹ = W₈.

Vorgehen nach Marcs Vorschlag „wie eine Go-Engine“: exakte Teilzüge (Bausteine) als Eröffnungsbibliothek, Zustand = Lage der Ebene (e₀, e_k) unter
vorzeichenbehafteten Permutationen (Breitensuche, 1 Zug genügt). Bewertung/Beschneidung einer Baumsuche waren nicht nötig.
