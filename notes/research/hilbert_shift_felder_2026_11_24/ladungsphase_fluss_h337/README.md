# H337 (k564): Legt die Feldgleichung die relative Ladungsphase χ zweier Quarkfelder fest?

Auftrag des Autors vom 01.12.2026 (Weggabel H336, Option 1). Urteil nach der Vorab-Regel: **trägt teilweise**; in der Sache für die
Quarkzahlen **negativ**. OP3 und OP4 bleiben offen, Register und Festschreibung H333 unverändert.

| Datei | Inhalt |
|---|---|
| `Vorab_H337_Ladungsphase_Fluss.md` | Vorab-Notiz (Commit e285ba8; teilweise nicht blind) |
| `k564_test_h337.py`, `k564_out.txt` | Python: G gegen J_c, Produkt a·S(t)a, 22 Abbildungen des Bestands, Kontrolle |
| `k564b_gegenprobe.wl`, `k564b_out.txt` | Wolfram, exakt und symbolisch (auch für den Nachtrag) |
| `k564c_nachtrag_zwei_winkel.py`, `k564c_out.txt` | Nachtrag: Fluss und Ladungsdrehung zusammen, Wirkung des Tauschs auf das Produkt |
| `Ergebnis_H337_Ladungsphase_Fluss.md` | Ergebnis mit Bilanz H335 bis H337 |

Aufruf aus diesem Ordner: `python k564_test_h337.py > k564_out.txt`, `python k564c_nachtrag_zwei_winkel.py > k564c_out.txt`.

Kurz: Der Fluss von G dreht nur den Kern des Produkts (a·S(t)a = −cos(t/2) + sin(t/2)·e₈, K_q = ⅓); eine Ladungsphase erzeugt keine
Abbildung des Bestands. Allgemein K_q = ⅓ + tan²χ/(6cos²(t/2)); der Tausch hält t/2 bei 45° fest und lässt χ frei, und χ ist dann der
Winkel θ aus k376. Auf den Quark-Bildern gilt G = ½·σ·J_c. Es fehlt ein Term mit der Ladung in der Feldgleichung.
