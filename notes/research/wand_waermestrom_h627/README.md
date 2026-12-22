# H627 (k902): Gibt ein Wärmestrom über die Wand u² = 0 (zwei Temperaturen) β² oder β?

Vorab `Vorab_H627_Wand_Waermestrom.md` (Commit f30b165), Rechnung `k902_test_h627.py` → `k902_out.txt`, Gegenprobe
`k902b_gegenprobe.wl` → `k902b_out.txt`, Ergebnis `Ergebnis_H627_Wand_Waermestrom.md`, QAM-Akte und MMA-Quittung unter `qam/`.
Urteil: nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b und c nicht erfüllt). Mit zwei Temperaturen an der Wand geben β² und β
nur die drei vorab markierten Identitäten; der Bestand trägt weder zwei Temperaturen noch eine Stromrichtung. Seed-Liste gleich.

Wertevergleich: `vergleich.json` hat 69 Einträge, das Rezept `htest.check` nimmt höchstens 64 an. Die QAM-Akte ist deshalb mit
`vergleich_qam.json` (64 Einträge) erzeugt. Die fünf übrigen (Z_X(1) für T, M, P, W und `a4_L2`) sind getrennt mit demselben Muster und
derselben Toleranz verglichen, ohne Abweichung; sie stehen nicht in der MMA-Quittung.
