(* H570 (k840b): Gegenprobe exakt. Sedenionen (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)). *)
cj[x_] := Prepend[-Rest[x], First[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1]; id = IdentityMatrix[16];
L8 = Transpose[Table[mul[e[8], e[k]], {k, 0, 15}]]; R8 = Transpose[Table[mul[e[k], e[8]], {k, 0, 15}]];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; JB = L8 . C16; JL = Inverse[L8] . R8; X = R8 . C16; G = -L8/2 - R8;
Print["A1 X = JB.JL: ", X == JB . JL, "; kommutieren: ", JB . JL == JL . JB, "; Quadrate 1: ", {JB . JB, X . X, JL . JL} == {id, id, id}];
pr[a_, b_] := (id + a JB) . (id + b JL)/4;
Print["A1 Raenge e++, e-+, e+-, e--: ", MatrixRank /@ {pr[1, 1], pr[-1, 1], pr[1, -1], pr[-1, -1]}, "; Summen: ",
  {(id + JB)/2 == pr[1, 1] + pr[1, -1], (id + X)/2 == pr[1, 1] + pr[-1, -1], (id + JL)/2 == pr[1, 1] + pr[-1, 1]}];
v45 = (e[0] + e[8])/Sqrt[2]; Print["A1 e++ = Strahl 45 Grad: ", pr[1, 1] == Outer[Times, v45, v45], "; Mittel der Gruppe = e++: ", (id + JB + X + JL)/4 == pr[1, 1]];
kv = Cos[th] e[0] + Sin[th] e[8]; dfc[p_, g_] := (p . p)^2 - (p . g . p)^2;
Print["A2 Kern-Defekte (J_B, X, J_L, C16): ", FullSimplify[{dfc[kv, JB] - Cos[2 th]^2, dfc[kv, X] - Cos[2 th]^2, dfc[kv, JL], dfc[kv, C16] - Sin[2 th]^2}]];
u[t_, q_] := Join[Cos[t] Take[q, 8], Sin[t] Take[q, 8]]; fl[d_, tr_] := Table[u[2 Pi k/3 - d, tr[[k + 1]]], {k, 0, 2}];
TN = {e[1], e[2], e[4]}; TG = {e[1], e[2], mul[e[1], e[2]]};
Print["B1 d_k - cos^2(2 delta + 2 Pi k/3), (N) und (G): ", FullSimplify[Table[dfc[fl[d, tr][[k + 1]], JB] - Cos[2 d + 2 Pi k/3]^2, {tr, {TN, TG}}, {k, 0, 2}]],
  "; 16 Prod d_k - cos^2 6 delta: ", FullSimplify[16 Product[Cos[2 d + 2 Pi k/3]^2, {k, 0, 2}] - Cos[6 d]^2]];
kang[w_] := {w[[1]], w[[9]], Simplify[w . w - w[[1]]^2 - w[[9]]^2]};
Print["C1 (G) Grad 3, (U0 U1) U2 am Baum {w0, w8, Rest ausserhalb Kern}: ", FullSimplify[kang[mul[mul[#[[1]], #[[2]]], #[[3]]] &[fl[Pi/12, TG]]]]];
Print["C1 (N) Grad 3, (U0 U1) U2 am Baum: ", FullSimplify[kang[mul[mul[#[[1]], #[[2]]], #[[3]]] &[fl[Pi/12, TN]]]]];
Print["C1 (N) Grad 2, U0 U0 und Grad 4 (U0 U1)(U0 U1) am Baum: ", FullSimplify[{kang[mul[#[[1]], #[[1]]]], kang[mul[mul[#[[1]], #[[2]]], mul[#[[1]], #[[2]]]]]} &[fl[Pi/12, TN]]]];
Print["C1 (G) Grad 3 bei allgemeinem delta: Tan des Kernwinkels = ", FullSimplify[(#[[2]]/#[[1]]) &[kang[mul[mul[#[[1]], #[[2]]], #[[3]]] &[fl[d, TG]]]]]];
(* C2: kopienweise t_k = t0 - 4 Pi k/3, exakt *)
Ut[t_] := MatrixExp[t G]; JBt[t_] := Ut[t] . JB . Transpose[Ut[t]];
Print["C2 kopienweise, Summe der Defekte bei t0 allgemein: ", FullSimplify[Sum[dfc[fl[d, TN][[k + 1]], JBt[t0 - 4 Pi k/3]], {k, 0, 2}]]];
Print["C2 Kernblock von J_B,t0: ", FullSimplify[JBt[t0][[{1, 9}, {1, 9}]]]];
