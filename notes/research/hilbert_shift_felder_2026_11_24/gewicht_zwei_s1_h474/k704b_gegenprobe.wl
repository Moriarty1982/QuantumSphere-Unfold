(* k704b Gegenprobe zu H474 (Wolfram, exakt), Dimension 4; L(e), R(e) aus k704 (Wandprodukt, Waende -1). *)
lm = {{0, 0, -1, 0}, {0, 0, 0, 1}, {1, 0, 0, 0}, {0, -1, 0, 0}}; rm = {{0, 0, -1, 0}, {0, 0, 0, -1}, {1, 0, 0, 0}, {0, 1, 0, 0}};
gm = -lm/2 - rm; cm = DiagonalMatrix[{1, 1, -1, -1}]; jb = lm.cm;
Print["K1 jb.gm.jb^-1 + gm = ", jb.gm.Inverse[jb] + gm, "  jb^2 = ", jb.jb];
xs = {x0, x1, x2, x3}; w0 = x0 + I x2; w0b = x0 - I x2;
lie[f_] := Expand[Grad[f, xs].(gm.xs)];
sub = Thread[xs -> Inverse[jb].xs];
Do[Print["k=", k, " Ladung ", Simplify[lie[w0^k]/w0^k], ", ", Simplify[lie[w0b^k]/w0b^k], "  JB w0^k/w0b^k = ", Simplify[(w0^k /. sub)/w0b^k]], {k, 1, 5}];
Do[cs = Array[c, k + 1, 0]; p = Sum[cs[[i + 1]] u^i v^(k - i), {i, 0, k}]; eq = DeleteCases[Flatten[CoefficientList[D[p, {u, 2}] + D[p, {v, 2}], {u, v}]], 0];
 Print["K4 k=", k, " dim = ", (k + 1) - If[eq === {}, 0, MatrixRank[D[eq, {cs}]]]], {k, 0, 6}];
Print["K5 ", Table[Table[Binomial[k + m - 1, m - 1] - If[k >= 2, Binomial[k + m - 3, m - 1], 0], {k, 0, 5}], {m, 1, 4}]];
