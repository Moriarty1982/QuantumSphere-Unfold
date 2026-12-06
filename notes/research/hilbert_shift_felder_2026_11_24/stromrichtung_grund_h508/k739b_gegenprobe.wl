(* k739b: Wolfram-Gegenprobe zu k739 (H508): Lage (N), delta = Pi/12, exakt.  K0: Kompression von L(u_thab(na x nb)) = L(UaUb); K1: Strom J_ab(theta) = <U_a, L(u_theta(e_mu)) U_b>, mu=1..7, plus L(e8). *)
conj[x_List] := Prepend[-Rest[x], First[x]];
mul[x_List, y_List] := If[Length[x] == 1, {x[[1]] y[[1]]},
  Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
Lm[x_] := Transpose[Table[mul[x, e[j]], {j, 0, 15}]];
delta = Pi/12;
ns = {e[1][[;; 8]], e[2][[;; 8]], e[4][[;; 8]]};
U = Table[With[{th = 2 Pi k/3 - delta}, Join[Cos[th] ns[[k + 1]], Sin[th] ns[[k + 1]]]], {k, 0, 2}];
uu[th_, q_] := Join[Cos[th] q, Sin[th] q];
Um = Transpose[U]; comp[Op_] := Simplify[Transpose[Um] . Op . Um];
Do[ If[a != b, With[{c = 3 - a - b},
  Module[{nab = mul[PadRight[ns[[a + 1]], 16], PadRight[ns[[b + 1]], 16]][[;; 8]], thab = 2 Pi c/3 + 2 delta, v},
   v = uu[thab, nab];
   Print["K0 (", a, ",", b, "): n_a x n_b = ", nab, ", theta_ab = ", thab, "; |U_aU_b - u(theta_ab,n_a x n_b)| = ", Norm[Simplify[mul[U[[a + 1]], U[[b + 1]]] - v]],
     "; Kompression-Differenz = ", Simplify[comp[Lm[v]] - comp[Lm[mul[U[[a + 1]], U[[b + 1]]]]]] // Flatten // Union]]]],
 {a, 0, 2}, {b, 0, 2}];
Do[ If[a != b, With[{c = 3 - a - b},
  Module[{nab = mul[PadRight[ns[[a + 1]], 16], PadRight[ns[[b + 1]], 16]][[;; 8]], thab = 2 Pi c/3 + 2 delta, J, par, perp, J8},
   J = Table[Simplify[U[[a + 1]] . Lm[uu[th, Table[If[i == mu, 1, 0], {i, 8}]]] . U[[b + 1]]], {mu, 2, 8}];   (* mu = 1..7 *)
   J8 = Simplify[U[[a + 1]] . Lm[e[8]] . U[[b + 1]]];
   par = Simplify[J . nab[[2 ;; 8]]]; perp = Simplify[J - par nab[[2 ;; 8]]];
   Print["K1 (", a, ",", b, "): J(theta) = ", J, "; Anteil senkrecht zu n_a x n_b = ", perp // Union, "; J_8 = ", J8, "; |J|^2 = ", Simplify[J . J],
     "; theta_ab = ", thab, "; Verlauf J_par - (-/+)Cos[theta - theta_ab] = ", Simplify[par + Cos[th - thab]], " | ", Simplify[par - Cos[th - thab]],
     "; d|J|^2/dtheta bei theta_ab = ", Simplify[D[J . J, th] /. th -> thab], "; Maximum von |J|^2 bei: ", Solve[D[J . J, th] == 0 && 0 <= th < Pi, th]]]]],
 {a, 0, 2}, {b, 0, 2}];
