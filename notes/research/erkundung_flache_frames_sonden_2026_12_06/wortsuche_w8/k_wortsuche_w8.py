# Erkundung Punkt 64: erster Einsatz der Wortsuche (tools/wortsuche) für das kürzeste Wort für W8
# Aufruf aus dem Repo-Wurzelordner: python3 notes/research/erkundung_flache_frames_sonden_2026_12_06/wortsuche_w8/k_wortsuche_w8.py
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, *[os.pardir] * 4))
sys.path.insert(0, os.path.join(REPO, "tools", "wortsuche"))
from wortsuche.algebra import W, inverses_wort, parse_wort, wort_name   # noqa: E402
from wortsuche.exakt import gleich_ziel                                   # noqa: E402
from wortsuche.suche import MatrixSuche                                   # noqa: E402
from wortsuche.woerter import Guckloch                                    # noqa: E402
from wortsuche.zuege import drehungs_konjugation                          # noqa: E402

zeilen = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    zeilen.append(s)


# 1) Wort der Länge 18 aus Punkt 63 kürzen
W9 = parse_wort("Q[L(e1-e10)] Q[L(e1+e10)] Q[L(e2+e11)] Q[R(e2+e11)] Q[R(e1+e10)] Q[R(e1-e10)]")
c = parse_wort("Q[L(e1-e10)] Q[L(e1-e11)] Q[L(e2-e9)] Q[R(e2-e9)] Q[R(e1-e11)] Q[R(e1-e10)]")
w18 = c + W9 + inverses_wort(c)
k = Guckloch().kuerzen(w18)
p(f"1) c·W9·c⁻¹ Länge {len(w18)} -> gekürzt {len(k)} (Q_R(a) Q_R(a)⁻¹ an der rechten Naht), exakt W8: {gleich_ziel(k, W(8))}")
p("   ", wort_name(k))
# 2) alle Wörter der Länge 6 für W1^{±1} und W9^{±1} (Bahnvertreter), zyklisch gedreht, Konjugator h bis Länge 5
dw = []
for kk in (9, 1):
    erg = MatrixSuche({"W": W(kk), "Wi": W(kk, True)}).suche(6)
    p(f"2) Wörter der Länge 6 für W{kk}^(±1): {len(erg.treffer)} Bahnvertreter")
    dw += [(w, 0, kk) if nm == "W" else (w, kk, 0) for w, nm in erg.treffer]
r = drehungs_konjugation(8, dw, max_a=3, max_b=2, bericht=p)
p(f"3) kürzestes Wort h·u·h⁻¹ (u zyklisch gedrehtes Drehwort, |h| ≤ 5): Länge {r[0][0]}, exakt bestätigt {len(r)} Beispiele")
for L, w, s in r[:3]:
    p("   ", wort_name(w))
json.dump({"w8_laenge16_aus_p63": wort_name(k).split(" "),
           "w8_laenge16_drehkonjugation": [wort_name(w).split(" ") for _, w, _ in r[:5]]},
          open(os.path.join(HIER, "k_wortsuche_w8_woerter.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(HIER, "k_wortsuche_w8_out.txt"), "w", encoding="utf-8").write("\n".join(zeilen) + "\n")
