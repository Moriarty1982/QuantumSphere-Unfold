# H581 (k854): Die Zeitumkehr C auf der Wand, Urbild der Kräuselung und Drehsinn

Stand 12.12.2026. Anschluss an H577 (k850), H575 und H580 (k853). Urteil: **nur umbenannt** (a erfüllt, b und c nicht erfüllt). Teil a exakt und nicht blind, Teil b und c blind.

**Nummern:** Der Test wurde als H578/k851 festgeschrieben (Vorab-Notiz Commit e03fce80 vom 11.12.2026, Rechnung Commit 96993274). Weil H578 während der Rechnung vom offenen PR 948 (Quasikristall, Lichtlinie) belegt wurde, wird er als H581/k854 geführt. Die Dateien wurden nur umbenannt (Ordner, k851* zu k854*); die Ausgaben wurden unter der alten Bezeichnung k851/H578 erzeugt und tragen sie im Text noch. Das Skript wurde nach der Umbenennung nicht neu ausgeführt. Die Vorab-Notiz behält ihren Dateinamen und ist inhaltlich unverändert.

**Doppelung:** H580 (k853, Runde v5-r89) hat dieselbe Frage parallel beantwortet (Art M gegen Art U, nur umbenannt). H581 bestätigt das unabhängig mit komplexen Räumen V_i und V_k und fügt das Urbild der Kräuselung hinzu (siehe Ergebnis).

| Datei | Inhalt |
|---|---|
| `Vorab_H578_Zeitumkehr_Blattwechsel.md` | Vorab-Notiz mit Kriterien und Urteilsregel, vor der Rechnung committet (e03fce80, als H578/k851), unverändert |
| `k854_test_h578.py`, `k854_out.txt` | Rechnung (Python: numpy, sympy exakt), 41 PASS, 0 FAIL |
| `k854_out_lauf1_fehlerhaft.txt`, `k854_out_lauf2_fehlerhaft.txt` | Beschreibungen der zwei fehlerhaften Läufe (Rohausgaben nicht erhalten); bleiben liegen |
| `k854b_gegenprobe.wl`, `k854b_out.txt` | Gegenprobe in Wolfram (H581a, Urbilder Y2 und Y3, Blocksatz für Y1); der Pencil-Versuch ist ohne Aussage |
| `Ergebnis_H581_Zeitumkehr_Drehsinn_Urbild.md` | Ergebnis, Lesart, Bilanz |

Kern: Ad(i) = Ad_d(π) lässt den Drehsinn fest, Ad(j) und Ad(k) kehren ihn um. V_i (C ↦ Ad(i)) und V_k (C ↦ Ad(k)) haben je Dimension 8, dieselbe Kern-Gerade (D1) und gehen durch Vorzeichenoperatoren auf den Klein-Sektoren ineinander über; dasselbe D trägt C als Ad(i) und C·J_L als Ad(k). Berichtigung der Vorab-Handrechnung: „Dreh-Typ erzwingt i ↦ −i“ gilt nur bei reellem Ŝ; bei komplexem Ŝ kommt C ↦ Ad(i) vor (32 Zuordnungen). Fluss von G: Raten 3/2 und ½, relativer Umlaufsinn in V_i und V_k entgegengesetzt, nie die Kräuselung. Urbild der Kräuselung K_w = ad(i)/2 im Spiegel-Typ nur als ad(e_a)/2 mit einer Richtungs-Einheit: untere Hälfte (a = 1 bis 7) genau in den Räumen mit C ↦ Ad(i) (C-gerade), obere Hälfte (a = 9 bis 15) genau in den Räumen mit C ↦ Ad(j), Ad(k) (C-ungerade); in der von L8, R8, C erzeugten Algebra nur im reellen Dreh-Typ (L8 − R8)/2, C-ungerade. Die Paritäts-Konsistenz ist exakt erzwungen. F1 bis F4 (reell, W′, Kopien-Verträglichkeit, Multiplikativitäts-Defekt 4,000000 in beiden) trennen nicht. Lesart „Urbild der Kräuselung“ gesetzt (H550). Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Bit H540 und Z2 gesetzt, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP5 offen. Nächste freie Nummern voraussichtlich H582, k855 (H578 belegt PR 948).
