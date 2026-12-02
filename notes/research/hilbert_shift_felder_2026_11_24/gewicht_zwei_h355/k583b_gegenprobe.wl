(* k583b / H355: unabhaengige Gegenprobe zu k583 (Wolfram Language). Ausgabe: k583b_out.txt *)
wp = 30; km = 300;
gl[k_] := (k + 1)/2; cas[k_] := Sqrt[k (k + 2)/3];
gam[fl_, W_, B_] := Module[{a = N[fl /@ Range[km], wp], ww = N[W /@ Range[km], wp]}, x /. FindRoot[ww . (B^(-x a)) == 1, {x, 3/2}, WorkingPrecision -> wp]];
bB[g_] := Sqrt[(g - 1)/(g + 1)];
wand[u2_, s_] := Which[u2 == 0, s, u2 > 0, Tanh[Sqrt[u2] s]/Sqrt[u2], True, Tan[Sqrt[-u2] s]/Sqrt[-u2]];
out = Reap[
  (* Teil A, symbolisch *)
  Sow[{"A: Summe glatt", Simplify[Sum[w q^(k + 1), {k, 1, Infinity}]]}];
  Sow[{"A: gamma = 2 (q = 1/u) verlangt w =", Solve[Simplify[(w q^2/(1 - q)) /. q -> 1/u] == 1, w]}];
  Sow[{"A: mit w = u", Solve[((w q^2/(1 - q)) /. {q -> 1/u, w -> u}) == 1, u]}];
  Sow[{"A: Ueberlapp, beta^2 =", Solve[w b2/(1 - b2) == 1, b2], "Hopf bei w =", Solve[(w b2/(1 - b2) /. b2 -> 1/3) == 1, w]}];
  (* Teil B1 *)
  seiten[W_, B_] := Module[{gs = gam[gl, W, B], gc = gam[cas, W, B]}, {gs, gc, bB[gc], ArcTanh[1/gs], bB[gc] - ArcTanh[1/gs]}];
  Sow[{"B1 V1 w=3/2,3,4 {gs,gC,betaB,Tiefe,D}", N[seiten[Function[k, #], #], 8] & /@ {3/2, 3, 4}}];
  Sow[{"B1 V2 w=3/2,3,4", N[seiten[Function[k, #], 2], 8] & /@ {3/2, 3, 4}}];
  Sow[{"B1 V3 w=3/2,3", N[seiten[Function[k, 2], #], 8] & /@ {3/2, 3}}];
  Sow[{"B1 V3 w=4: gamma_s, gamma_C", N[{gam[gl, Function[k, 2], 4], gam[cas, Function[k, 2], 4]}, 8]}];
  h = 10^-5;
  d1[x_] := seiten[Function[k, x], x][[5]]; d2[x_] := seiten[Function[k, x], 2][[5]]; d3[x_] := seiten[Function[k, 2], x][[5]];
  Sow[{"B1 Steigungen bei 2 (V1,V2,V3)", N[(#[2 + h] - #[2 - h])/(2 h) & /@ {d1, d2, d3}, 6]}];
  nst[d_] := Module[{f}, f[x_?NumericQ] := d[SetPrecision[x, wp]]; x /. FindRoot[f[x], {x, 1.99, 2.01}, WorkingPrecision -> 15]];
  Sow[{"B1 Nullstellen (V1,V2,V3)", N[nst /@ {d1, d2, d3}, 10]}];
  (* Teil B2 *)
  dk[x_] := Module[{s = seiten[Function[k, x], x]}, {s[[3]], s[[4]], wand[1 - x^2/4, s[[4]]], s[[3]] - wand[1 - x^2/4, s[[4]]]}];
  Sow[{"B2 w=3/2,2,3,4 {betaB, Tiefe, Zahl, D_K}", N[dk /@ {3/2, 2, 3, 4}, 8]}];
  Sow[{"B2 Steigung D_K bei 2", N[(dk[2 + h][[4]] - dk[2 - h][[4]])/(2 h), 6]}];
  (* Teil C *)
  zae = {{Function[k, 2], 2}, {Function[k, k + 1], 2}, {Function[k, 4], 2}, {Function[k, 4], 4}, {Function[k, 1], 2},
     {Function[k, If[OddQ[k], k + 1, 2]], 2}, {Function[k, If[OddQ[k], 2, k + 1]], 2}};
  Sow[{"C Z1..Z7 {gamma_C, beta_B, gamma_glatt, beta_glatt}", Table[With[{gc = gam[cas, z[[1]], z[[2]]], gs = gam[gl, z[[1]], z[[2]]]}, N[{gc, bB[gc], gs, bB[gs]}, 9]], {z, zae}]}];
  (* Teil D *)
  dicke[n_, m_] := Normalize[Total[UnitVector[2^n, FromDigits[#, 2] + 1] & /@ Permutations[Join[ConstantArray[1, m], ConstantArray[0, n - m]]]]];
  ent[n_, m_] := Module[{v = ArrayReshape[dicke[n, m], {2, 2^(n - 1)}], r}, r = v . Transpose[v]; -Total[If[# > 10^-12, # Log2[#], 0] & /@ Eigenvalues[N[r]]]];
  Sow[{"D Produktzustaende fuer 2j = 2..6", Table[Count[Table[ent[n, m], {m, 0, n}], e_ /; Abs[e] < 10^-10], {n, 2, 6}]}];
][[2, 1]];
Scan[Print, out]; out
