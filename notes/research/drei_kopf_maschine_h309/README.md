# H309: Rotierende Drei-Kopf-Maschine auf dem Spinorband (k533)

Test vom 30.11.2026 zu Marcs Gedankenexperiment (Ebene aus Spinorlinien, drei Qubits als Schreib-/Leseköpfe, Drehung als Schleife wie
bei der Z3). Überwiegend nicht blind. Urteile: Lage der Generationen trägt teilweise, Paket V trägt teilweise, die Vermutung zu den
zwei Fällen (Lesen/Lesen, Schreiben/Lesen) trägt. Register unverändert.

| Datei | Inhalt |
|---|---|
| `Vorab_H309_Drei_Kopf_Maschine.md` | Vorab-Notiz (Commit 742b552): drei Klassen von Größen, Störungen P1–P6, Kriterien |
| `k533_test_h309.py`, `k533_out.txt` | Python: Ausnahmelagen unter Störung, Raster, Rollen, Kegel, Fälle LL/LS/SL, Regel 110 |
| `k533_out_lauf1_fehlerhaft.txt` | Lauf 1 mit Gitterfehler in der Auswertung (offengelegt) |
| `k533b_gegenprobe.wl`, `k533b_out.txt` | Wolfram: Winkel exakt, Zopfgruppe/Burau, Kegel, Rastertypen, Perioden, Regel 110 |
| `Ergebnis_H309_Drei_Kopf_Maschine.md` | Ergebnis |

```sh
python notes/research/drei_kopf_maschine_h309/k533_test_h309.py > notes/research/drei_kopf_maschine_h309/k533_out.txt
```
