# H309, H310: Rotierende Drei-Kopf-Maschine auf dem Spinorband (k533, k534)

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

## H310: Spirale und Übergabe durch die Drehung (k534)

Urteile: Übergabe an den anderen Lesekopf trägt teilweise (gibt es immer, der Umkreis bestimmt Zahl und Alter der Kanäle; gehalten
werden die Daten nur in Fenstern), Spirale für V_∞ trägt teilweise (braucht Länge je Zelle und eine Naht).

| Datei | Inhalt |
|---|---|
| `Vorab_H310_Spirale_Uebergabe.md` | Vorab-Notiz (Commit 9274d8e) mit Nachtrag vor k534c |
| `k534_test_h310.py`, `k534_out.txt` | Kanäle aus Gleichung und Bahnschnitten, Raster-Maschine, Regel 110 auf Windungen |
| `k534_out_lauf1.txt` | Lauf 1 (Bit-Umdrehung an einer Stelle ohne Kopf, offengelegt) |
| `k534b_gegenprobe.wl`, `k534b_out.txt` | Wolfram: Gleichung, Zahl der Kanäle, Schwellen, wachsender Ring |
| `k534c_resonanz.py`, `k534c_out.txt` | Zusatz (Erkundung): Abtastung Umkreis × Vorschub × Zeitschritt |
| `Ergebnis_H310_Spirale_Uebergabe.md` | Ergebnis mit Bilanz der Setzungen H309/H310 |

```sh
python notes/research/drei_kopf_maschine_h309/k533_test_h309.py > notes/research/drei_kopf_maschine_h309/k533_out.txt
```
