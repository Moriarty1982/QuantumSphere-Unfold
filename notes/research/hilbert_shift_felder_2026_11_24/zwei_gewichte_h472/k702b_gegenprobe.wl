(* k702b Gegenprobe zu H472 (Wolfram). Summe bis k = 120 (Restterme < 1e-60). *)
p[w_?NumericQ] := Module[{s = (1 - w)^2, x}, 2 x /. FindRoot[Sum[2 x^(Sqrt[(kk + 1)^2 - s]/Sqrt[4 - s]), {kk, 1, 120}] == 1, {x, 0.26}]];
Print["p(w) w=0,0.5,1,1.5,2,2.5: ", p /@ {0, 1/2, 1, 3/2, 2, 5/2}];
tab = Table[p[w], {w, -0.9, 2.9, 0.1}]; Print["min p Scan: ", Min[tab]];
Print["K(0,1), K(1,0), K(1,1): ", {(1 + (1 - p[0])/p[1])/3, (1 + (1 - p[1])/p[0])/3, (1 + (1 - p[1])/p[1])/3}];
Print["Paar: ", Simplify[{k + 2 - w, -(k + w)} - {k + (2 - w), -(k + 2 - (2 - w))}]];
jm = {{1, 0}, {0, -1}}; im = {{0, -1}, {1, 0}}; D0 = jm/2; P0 = (jm.im - im)/2; K0 = -im - P0;
Print["sl2: ", {D0.P0 - P0.D0 + P0, D0.K0 - K0.D0 - K0, P0.K0 - K0.P0 - 2 D0}];
Print["Weyl i: ", {im.D0.Inverse[im] + D0, im.P0.Inverse[im] - K0}];
Print["i.C = ", im.jm, " Eigen ", Eigensystem[im.jm]];
g0[w_] := {(1 - w)/2, 1/2}; sq[{a_, b_}] := {a^2 + b^2, 2 a b};
Print["g0 idempotent w=0,1,3/2,2: ", Table[sq[g0[w]] == g0[w], {w, {0, 1, 3/2, 2}}], " Norm: ", Table[g0[w][[1]]^2 - g0[w][[2]]^2, {w, {0, 1, 3/2, 2}}]];
