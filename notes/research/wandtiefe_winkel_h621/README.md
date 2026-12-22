# H621 (k898): Wandtiefe ½ ln 3 als Winkel am Wandkontakt

Vorab `Vorab_H621_Wandtiefe_als_Winkel.md` (Commit ace167e), Rechnung `k898_test_h621.py` → `k898_out.txt` (Wortlänge 3) und
`k898_out_len2.txt` (Wortlänge 2, Vergleichslauf zur Gegenprobe), Gegenprobe `k898b_gegenprobe.wl` → `k898b_out.txt`, nachträglich
`k898c_out_len4.txt` und `k898c_nachtrag_winkelspektrum.py` → `k898c_out.txt`, Ergebnis `Ergebnis_H621_Wandtiefe_als_Winkel.md`,
QAM-Akte und MMA-Quittung unter `qam/`.
Urteil: widerlegt (nach Wortlaut der Vorab-Regel). Die halbe Tiefe H = √3·Z + Q trägt √3, gibt aber zwischen Messalternativen des
Paars keine 60°: der Schub ändert das Gewicht Kern gegen Schale, der Kopienschritt dreht das Paar. Seed-Liste gleich.

Zur Gegenprobe: FullSimplify ließ Sech[Log[3]/2] im ersten Aufruf stehen; ein zweiter Aufruf bestätigt √3/2 (in `k898b_out.txt`).
