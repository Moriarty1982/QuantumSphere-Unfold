(* k705b Gegenprobe zu H475 (Wolfram, exakt), Dimension 4; L(e), R(e) wie k704b (Wandprodukt, Waende -1), Kern span{x0, x2}. *)
lm = {{0, 0, -1, 0}, {0, 0, 0, 1}, {1, 0, 0, 0}, {0, -1, 0, 0}}; rm = {{0, 0, -1, 0}, {0, 0, 0, -1}, {1, 0, 0, 0}, {0, 1, 0, 0}};
gm = -lm/2 - rm; cm = DiagonalMatrix[{1, 1, -1, -1}]; jb = lm.cm; jl = Inverse[lm].rm;
dst = {{0, 0, 0, 0}, {0, 0, 0, -1}, {0, 0, 0, 0}, {0, 1, 0, 0}}; (* Stabilisator des Kerns: Drehung x1 <-> x3 *)
xs = {x0, x1, x2, x3};
Print["Kontrolle: jl = ", jl, "  [dst,lm] = ", dst.lm - lm.dst, "  [dst,rm] = ", dst.rm - rm.dst];
harm[k_] := Module[{mons, cs, p, eqs, sol}, mons = MonomialList[Total[xs]^k, xs] /. a_Integer b_ :> b; cs = Array[c, Length[mons]];
  p = cs.mons; eqs = DeleteCases[Flatten[CoefficientRules[Expand[Sum[D[p, {v, 2}], {v, xs}]], xs][[All, 2]]], 0];
  sol = If[eqs === {}, {}, Solve[Thread[eqs == 0], cs]]; Expand[p /. If[sol === {}, {}, First[sol]]]];
dimWith[p_, conds_] := Module[{vars, eqs}, vars = Cases[Variables[p], _c];
  eqs = DeleteCases[Flatten[Table[CoefficientRules[Expand[cond], xs][[All, 2]], {cond, conds}]], 0];
  Length[vars] - If[eqs === {}, 0, MatrixRank[D[eqs, {vars}]]]];
sub[m_] := Thread[xs -> m.xs];
Do[p = harm[k];
  Print["k=", k, " dim H_k=", dimWith[p, {}], " c2(J_L)=", dimWith[p, {(p /. sub[jl]) - p}], " c4(Stab)=", dimWith[p, {Grad[p, xs].(dst.xs)}],
   " c3+c7=", dimWith[p, {(p /. sub[jb]) - p, (p /. sub[cm]) - p}], " c2+c4=", dimWith[p, {(p /. sub[jl]) - p, Grad[p, xs].(dst.xs)}]], {k, 1, 4}];
(* Ladungsspektrum: G-Lie-Ableitung auf H_1 und H_2; |q| = Betrag der Eigenwerte *)
Do[p = harm[k]; vars = Cases[Variables[p], _c]; basis = Table[p /. Thread[vars -> UnitVector[Length[vars], i]], {i, Length[vars]}];
  mons = MonomialList[Total[xs]^k, xs] /. a_Integer b_ :> b;
  coeff[f_] := Coefficient[Expand[f], #] & /@ mons;
  B = Transpose[coeff /@ basis]; img = Transpose[coeff[Grad[#, xs].(gm.xs)] & /@ basis];
  M = LeastSquares[B, img]; Print["k=", k, " |q| = ", Sort[Abs[Eigenvalues[M]]]], {k, 1, 2}];
(* Kern-Mode w0^k hat |q| = 3k/2; Richtungsmode mit |q| = 1/2 bei k=1 *)
Print["Ladung x1 + I x3 (Richtung): ", Simplify[(Grad[x1 + I x3, xs].(gm.xs))/(x1 + I x3)], " / ", Simplify[(Grad[x1 - I x3, xs].(gm.xs))/(x1 - I x3)]];
