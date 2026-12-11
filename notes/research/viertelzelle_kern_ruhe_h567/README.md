# H567 (k836): Steht die Viertelzelle aus H565 im Bestand?

Stand 11.12.2026. Anschluss an H565, H479, H551 und H270. Urteil: **nur umbenannt** (nur a erfüllt; im Kern nicht blind). Alles exakt.

| Datei | Inhalt |
|---|---|
| `Vorab_H567_Viertelzelle_im_Bestand.md` | Vorab-Notiz mit Kriterien und Urteilsregel, vor der Rechnung committet (923b9708) |
| `k836_test_h567.py`, `k836_out.txt` | Rechnung (Python, sympy exakt, mpmath), 64 PASS, 0 FAIL |
| `k836_out_lauf1_fehlerhaft.txt` | erster Lauf mit 1 FAIL durch Skriptfehler, aufbewahrt |
| `k836b_gegenprobe.wl`, `k836b_out.txt` | Gegenprobe in Wolfram (Teile a, b, c) |
| `err.txt` | Fehlerausgabe des Laufs (leer) |
| `Ergebnis_H567_Viertelzelle_im_Bestand.md` | Ergebnis, Lesart, Bilanz |

Kern: An der gekräuselten Wand ruht ein reeller Kern-Strahl unter D(χ) genau bei θ ≡ χ ± π/2 (45° oder 135°, K = ⅔), unter DW und D2 nirgends (a erfüllt). d(π) wirkt auf keinem Bestandsraum als −1; der Versatz ½ steht an der ganzen Zelle, die halbe Zelle ist die Monodromie (b nicht erfüllt). Die Kette trifft die Ruhestellen für m = 1 bis 4 nicht und keine Bestandsstelle legt χ fest (c nicht erfüllt). Die Viertelzelle ist damit die Wahl des Wörterbuchs (H479 K2). Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 bis OP3 offen. Nächste freie Nummern: H568, k837.
