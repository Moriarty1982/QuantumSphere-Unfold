# H451 (k681): Versatz gegen Kraft

Vorab: `Vorab_H451.md` (92cae0c3). Ergebnis: `Ergebnis_H451.md` (Urteilsvorschlag: trägt; K1–K4 erfüllt, Vorbehalt: P(o_Baum) = 0 ist Eingabe, nicht Folge der Äquivarianz).

- `k681_versatz_kraft_h451.py` → `k681_out.txt` (Python; importiert k475 und k525).
- `k681b_gegenprobe.wl` → `k681b_out.txt` (Wolfram, exakt; MCP-Evaluator, zwei Blöcke).

Kern: Kraft nur 5./7. Harmonische (nicht affin), Knotenkopie Sägezahn; beide lokal bis O(x³) affin. Affine äquivariante P mit P(o_Baum) = 0: effektiv eindimensional je Zuordnung (12/12), parallel zu L(Δo);
streng äquivariant (b invariant) leer. Ganzes o bei x = 0: Massenfit scheitert im Einzelstart 24/24, mit Mehrfachstart > 20σ von TM1. Kontrolle H261 V1 bestanden. Seed-Liste und Wiki noch nicht angefasst.
