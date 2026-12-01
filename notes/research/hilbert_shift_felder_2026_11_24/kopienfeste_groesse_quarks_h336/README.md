# H336 (k563): Welche kopienfeste Größe der Quarks ersetzt K?

Auftrag des Autors vom 01.12.2026 (Weggabel H335, Option 1). Urteil: **trägt teilweise**. OP3 und OP4 bleiben offen, Register und
Festschreibung H333 unverändert, keine Vorhersage für Quarks.

| Datei | Inhalt |
|---|---|
| `Vorab_H336_Kopienfeste_Groesse_Quarks.md` | Vorab-Notiz (Commit be3c22f; teilweise nicht blind) |
| `k563_test_h336.py`, `k563_out.txt` | Python: ψ-feste Formen, Produkt zweier farbiger Felder, K_q auf tauschfesten Feldern, Ladung |
| `k563_out_lauf1_fehlerhaft.txt` | erster Lauf; Teil C zählte auf einem zu groben Gitter und meldete K3 fälschlich „erfüllt“ |
| `k563b_gegenprobe.wl`, `k563b_out.txt` | Wolfram, exakt und symbolisch |
| `Ergebnis_H336_Kopienfeste_Groesse_Quarks.md` | Ergebnis mit Bilanz H335/H336 |

Aufruf aus diesem Ordner: `python k563_test_h336.py > k563_out.txt`.

Kurz: Das Sedenionen-Produkt zweier Felder desselben Quark-Bilds liegt im Leptonblock und hat einen kopienfesten Kern. Für tauschfeste
Felder ist a·b = −cos χ + sin χ·d ohne e₈-Anteil, also K_q = ⅓ + tan²χ/6. χ ist die relative Ladungsphase der zwei Felder und bleibt
frei. Keine Zahl für K_d, K_u; Up und Down werden nicht getrennt.
