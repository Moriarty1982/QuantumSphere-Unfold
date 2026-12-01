# H335 (k562): Was macht der Frame-Tausch der Feldgleichung auf dem farbigen Block?

Auftrag des Autors vom 01.12.2026 (Weggabel H334, Option 2; offene Frage aus k376). Urteil: **trägt teilweise**. OP3 und OP4 bleiben offen,
Register und Festschreibung H333 unverändert, keine Vorhersage für Quarks.

| Datei | Inhalt |
|---|---|
| `Vorab_H335_Frame_Tausch_Quarks.md` | Vorab-Notiz (Commit d268bf0; teilweise nicht blind) |
| `k562_test_h335.py`, `k562_out.txt` | Python: Tausche X = ψ^k S(θ₀) C und J3 auf den drei Bildräumen, feste Achsen, K, Ladung Q_* |
| `k562b_gegenprobe.wl`, `k562b_out.txt` | Wolfram, exakt |
| `k562c_nachtrag_ladung_kopien.py`, `k562c_out.txt` | Nachtrag: komplexe Struktur der Ladung, Achsen aller 18 Involutionen, K unter dem Kopienwechsel |
| `Ergebnis_H335_Frame_Tausch_Quarks.md` | Ergebnis |

Aufruf aus diesem Ordner: `python k562_test_h335.py > k562_out.txt`, `python k562c_nachtrag_ladung_kopien.py > k562c_out.txt`.

Kurz: Der Tausch ist auf dem farbigen Block nicht gebrochen (exakte Spiegelung auf jedem Bild). Er hält K bei den Leptonen fest, weil der
Kern unter dem Kopienwechsel ψ fest ist. Die Quark-Bilder haben keinen solchen Anteil; ihr „Kernbild“ dreht ψ um 120°, und die feste Achse
hängt an der Kopie (45°, 105°, 165°). Eine Zahl für K_d, K_u folgt nicht, und der Tausch vertauscht mit der Ladung, trennt also Up und Down
nicht. Berichtigt die Begründung von H178 (J² = −1 gilt in 𝕊 für keinen der Tausche).
