"""Wolfram-Gegenprobe: erzeugt ein .wl-Skript, das ein Wort symbolisch (MatrixExp, exakt) gegen das Ziel prüft.

Die Multiplikationsregel ist dieselbe wie in den Gegenproben der Erkundung (``k_w8_baustein_b.wl``).
"""
from __future__ import annotations

import numpy as np

from .algebra import erzeuger

KOPF = r"""(* Wortsuche: Wolfram-Gegenprobe (automatisch erzeugt) *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mult[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mult[a, c] - mult[conj[d], b], mult[d, a] + mult[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
LL = Table[Transpose[Table[mult[e[k], e[j]], {j, 0, 15}]], {k, 0, 15}];
RR = Table[Transpose[Table[mult[e[j], e[k]], {j, 0, 15}]], {k, 0, 15}];
Lz[{i_, j_, s_}] := (LL[[i + 1]] + s LL[[j + 1]])/Sqrt[2]; Rz[{i_, j_, s_}] := (RR[[i + 1]] + s RR[[j + 1]])/Sqrt[2];
qcache = <||>;
Q[side_, z_, ex_] := Lookup[qcache, Key[{side, z, ex}],
   qcache[{side, z, ex}] = Simplify[MatrixExp[ex Pi/2 If[side == "L", Lz[z], Rz[z]]]]];
W[k_] := Module[{m = IdentityMatrix[16]}, m[[All, 1]] = 0; m[[All, k + 1]] = 0; m[[k + 1, 1]] = 1; m[[1, k + 1]] = -1; m];
ev[w_] := Fold[Simplify[TrigExpand[#1 . #2]] &, IdentityMatrix[16], Q @@ # & /@ w];
"""


def wort_wl(wort) -> str:
    gs = erzeuger()
    teile = []
    for a in wort:
        g = gs[a]
        i, j, s = g.z
        teile.append(f'{{"{g.seite}", {{{i}, {j}, {s}}}, {g.e}}}')
    return "{" + ", ".join(teile) + "}"


def matrix_wl(m) -> str:
    m = np.asarray(m, dtype=np.int64)
    return "{" + ", ".join("{" + ", ".join(str(int(v)) for v in row) + "}" for row in m) + "}"


def skript(woerter: dict, ziele: dict) -> str:
    """woerter: name -> Wort, ziele: name -> ganzzahlige Matrix (gleiche Namen)."""
    out = [KOPF]
    for name, w in woerter.items():
        out.append(f"w = {wort_wl(w)};")
        out.append(f"t = {matrix_wl(ziele[name])};")
        out.append(f'Print["{name}: Länge ", Length[w], ", Wort == Ziel (exakt): ", ev[w] == t];')
    return "\n".join(out) + "\n"
