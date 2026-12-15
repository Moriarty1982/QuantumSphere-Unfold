# Ergebnis H610 (k883): Die Koch-Kräuselung als Zählart (OP1)

15.12.2026. Vorab-Notiz `Vorab_H610_Koch_Kraeuselung_Zaehlart.md` (Commit cd2e8d31, vor der Rechnung). Rechnung `k883_test_h610.py` → `k883_out.txt`
(2 PASS, 2 FAIL), Wolfram-Gegenprobe `k883b_gegenprobe.wl` → `k883b_out.txt` (W1–W4, stimmt überein). Modell: Claude Opus 5.5 (Cloud-Thread).

**Urteil: Nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b1, b2 und c nicht erfüllt).**

## Befunde
- **Ausgangspunkt (Vorwissen, Moran-Erkundung):** Die Zählregel ist schon eine nicht ganze Dimension: γ_L = D_M = 1,864700 ist die Hausdorff-Dimension
  des Moran-Fraktals mit zwei Kopien je SU(2)-Skala. Die Idee „Zählart mit nicht ganzer Dimension“ steht also im Bestand; neu ist nur die
  Koch-Kräuselung der Fläche selbst.
- **K1 Einbettung (a erfüllt):** Auf einer Koch-Fläche der Dimension d_K = 1 + log 4/log 3 = 2,261860 passt w = 2 (Σ 2 r^{d_K} = 0,671123), w = 3
  nicht (Σ 3 r^{d_K} = 1,006685; D(w = 3) = 2,268794 liegt 0,006935 über d_K). Die Koch-Fläche reproduziert die Regel von M (Gewicht 2), wie die
  glatte Fläche, nur mit engerem Abstand zur Drei-Kopien-Regel. Keine neue Zahl.
- **K2 gekräuseltes Spektrum (b1 nicht erfüllt):** Mit dem Maß a(j)^e, e ∈ {D_K/2, D_K, 1/D_K, 2/D_K}, und g ∈ {2, 2j + 1} trifft keine der acht
  Varianten das Fenster A (β ∈ [0,549070; 0,549780]). Nächste: e = D_Koch mit g = 2j + 1 (P-Gewichte): D = 1,859970, β = 0,548354, 0,000716 unter
  dem Fensterrand. Zufallskontrolle (2000 Dimensionen in [1, 2], Saat 610): mittlere Trefferzahl 0,017, Anteil mit ≥ 1 Treffer 0,014.
- **K3 Koch als Regel:** D_Koch gibt β = 0,340253, 1 + D_Koch gibt β = 0,621975, beide weit außerhalb.
- **b2 nicht erfüllt:** keine exakte Identität β = ½ ln 3 oder D = γ_L. Die einzigen exakten Beziehungen sind die bekannten Umschreibungen
  D_Koch · log₂ 3 = 2 und ln 2/D_Koch = ½ ln 3 (W1), also D_Koch = 2/D_lin mit der Sierpinski-Dimension des linearen Spektrums (Moran-Erkundung).
  Zu β = ½ ln 3 gehörte D = 1,864251, keine Koch-Lesart erzeugt diese Zahl.
- **c nicht erfüllt:** Der Bestand liest die Punktierungen als Moran-Fraktal auf einer glatten Fläche (Erkundung, Lesart) und die Wand als Schraube
  (H280/H283); keine Stelle liest Horizont, Punktierungsrand oder Wand als fraktal gekräuselte Fläche. `thm:fractal` schließt eine fraktale Dimension
  ausdrücklich aus.

## Nachträglich (kein Befund)
Die Koch-Fläche liegt knapp unter der Schwelle für drei Kopien je Skala (Σ 3 r^{d_K} = 1,0067, D(3) − d_K = 0,0069); eine Fläche mit d ≥ 2,2688 trüge
drei Kopien. Ohne Vorab-Kriterium, kein Treffer.

## Hergeleitet / gesetzt
Hergeleitet (exakt bzw. numerisch): K1-Packsummen, K2-Dimensionen, Identitäten W1. Gesetzt: Koch-Fläche als Horizont, Maß a^e, Packbedingung für
nicht ganzes d (heuristisch), β² = (D − 1)/(D + 1) als Ablesung. Nichts rückwärts bestimmt.

## Seed-Liste
Gleich (6 Zahlen, 1 Bit, 8 Setzungen). Zählpostulat (Gewicht 2, Casimir-Fläche) bleibt gesetzt, β_sym bleibt Zählpostulat, ½ ln 3 Alternativlesart,
Register v5.14.0 unverändert, OP1–OP5 offen.

## Möglicher Folgetest
Welche Fläche trägt drei Kopien (d ≥ 2,2688), und gibt es dafür einen Frame im Bestand? Oder: Kräuselung nur des Punktierungsrands in der Zählung von
P (nächste Variante 0,0007 unter dem Fenster) mit eigener Vorab-Notiz.

## Nachtrag 15.12.2026: Berichtigung zu Kriterium c
Der Satz, im Bestand gebe es keine selbstähnliche bzw. fraktale Struktur, war zu weit gefasst. Der Bestand enthält Julia-Mengen (k249, `op5_pairing_readout_2026_11_18/Julia_Frames.md`, v470/14–15 `prop:holographic-julia-boundary-principle`) und die selbstähnliche Kaskade `thm:fractal`, beide als Randauslese bzw. Diagnose, nicht als Zählregel. Kriterium c bleibt in der Sache nicht erfüllt, das Urteil bleibt. Siehe H611 (`notes/research/julia_dimension_zaehlung_h611/`). Hinweis des Autors.
