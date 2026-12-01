# H257 (k474): Diagnose, warum Vorzeichen, Stärke und 2/3 der θ₁₂-Störung nicht schließen

Auftrag des Autors nach H254–H256 („suche noch nach dem grund wieso die letzten werte nicht schließen“). **Trägt teilweise**, mit klarem Grund:
(1) Wirkungen aus Invarianten eines Sektors sind bei festen Massen blind für jede Störung in G_anti (exakt). (2) Die Restsymmetrie am Baum ist
σ = (0↔2)∘K; sie tauscht das Vorzeichen s_b von N̂, nicht x. (3) N̂ enthält die Knotenkopie nur als b = √(o₀ sin x): analytische Kopplungen der
Massenmatrizen geben e₂ ∝ √x und Lagen bei ±76° bis ±93°, nie −30°. Linear in x steht die Information nur auf der Kopien-Ebene; deshalb musste jede
Runde ein Wörterbuch Kopie ↔ Kante und ein Vorzeichen setzen.

| Datei | Inhalt |
|---|---|
| `Vorab_H257_Diagnose_Schliessen.md` | Vorab-Notiz (Commit cdda22b) |
| `k474_test_h257.py` → `k474_out.txt` | Hauptrechnung D1–D3 (Python, bindet k471 ein) |
| `k474b_gegenprobe.wl` → `k474b_out.txt` | Wolfram-Gegenprobe (exakt) |
| `k474c_nachtrag.py` → `k474c_out.txt` | Nachtrag (nachträglich): Skalierung analytischer Kopplungen |
| `Ergebnis_H257_Diagnose_Schliessen.md` | Ergebnis, Weggabel |

Aufruf aus diesem Ordner: `python3 k474_test_h257.py > k474_out.txt` (numpy, scipy).
