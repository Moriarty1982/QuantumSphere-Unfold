# H258 (k475): Kopien-Amplituden als eigener Freiheitsgrad

Marcs Wahl nach H257 („2.“). Die Kopien-Amplituden o_k koppeln über eine S₃-äquivariante lineare Abbildung an die Kantenströme des geladenen Sektors.
**Trägt teilweise:** Die Wurzel aus H257 ist weg (beide Anteile linear in x), Schur legt die Kopplung bis auf eine Konstante fest. Die Lage hängt aber an der
Zuordnung der beiden Dreier-Symmetrien (12 Möglichkeiten, Geraden alle 30°, 2 im Fenster: −30° ∓ x/2). Ganzes o gibt genau K₂ im Wortlaut (H254), Versatz
unter Z01 genau W2Δ. Baum-Symmetrie wählt gegen das Fenster; Stärke wieder mit Rahmenfaktor 2/3. Offene Prinzipien (Strom-Kopplung, Zuordnung) für Fable.

| Datei | Inhalt |
|---|---|
| `Vorab_H258_Kopien_Freiheitsgrad.md` | Vorab-Notiz (Commit c5742dc) |
| `k475_test_h258.py` → `k475_out.txt` | Hauptrechnung (Python, bindet k471 ein) |
| `k475b_gegenprobe.wl` → `k475b_out.txt` | Wolfram-Gegenprobe (exakt) |
| `Ergebnis_H258_Kopien_Freiheitsgrad.md` | Ergebnis, Prinzipien für Fable, Weggabel |

Aufruf aus diesem Ordner: `python3 k475_test_h258.py > k475_out.txt` (numpy, scipy).
