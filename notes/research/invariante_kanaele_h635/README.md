# H635 (k910): Eine invariante Größe durch die Kanäle führen und die Spuren vergleichen

Vorab `Vorab_H635_Invariante_Kanaele.md` (Commit cd2026c, vor der Rechnung), Rechnung `k910_test_h635.py` → `k910_out.txt` mit
Grafik `k910_spuren.png`, Gegenprobe `k910b_gegenprobe.wl` → `k910b_out.txt` (Commit bebc990), Ergebnis
`Ergebnis_H635_Invariante_Kanaele.md` und Nachtrag `k910c_nachtrag_h635.py` → `k910c_out.txt` mit Grafik `k910c_spuren_fluss.png`
(Commit b014ca3), Bestandsstellen zu Teil e `k910_bestand.txt`, Wertevergleich `vergleich.json` (79 Paare), QAM-Akte und MMA-Quittung unter `qam/`.
Die Quittung vergleicht höchstens 64 Werte (`htest.check`), deshalb nutzt sie den Auszug `vergleich_akte.json` (alle b_C, b_S, K und
b_y von S01 bis S05); die 15 übrigen Paare (b_y von S06 bis S20) stehen nur in `vergleich.json` und wurden getrennt nachgeprüft (gleich).
Urteil: nur umbenannt nach Wortlaut der Vorab-Regel (a erfüllt, b und e nicht erfüllt). Idee des Autors vom 22.12.2026.
Seed-Liste gleich.
