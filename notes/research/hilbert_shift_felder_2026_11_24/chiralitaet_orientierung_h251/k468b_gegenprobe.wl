(* k468b: Gegenprobe zu H251 (exakt). Aufruf: wolframscript -file k468b_gegenprobe.wl > k468b_out.txt
   Produkt: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)) wie k464b *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
n = 16; e[i_] := UnitVector[n, i + 1];
L[i_] := Transpose[Table[mul[e[i], e[k]], {k, 0, n - 1}]]; R[i_] := Transpose[Table[mul[e[k], e[i]], {k, 0, n - 1}]];
G = -L[8]/2 - R[8]; S[t_] = MatrixExp[t G] // FullSimplify;
u[t_, p_] := Join[{0}, Cos[t] p, {0}, Sin[t] p]; p1 = UnitVector[7, 1];
F[t_] = FullSimplify[S[t] . (e[0] + u[0, p1])];
Kt = Table[If[MemberQ[{1, 9}, j], F[t][[j]], 0], {j, n}]; Dr = F[t] - Kt;
Print["A1 L(e8): Kern - exp(-3t/2 L8).1 = ", Max[Abs[FullSimplify[Kt - MatrixExp[-3 t/2 L[8]] . e[0], t \[Element] Reals]]],
  ";  Richtung - exp(+t/2 L8).u0 = ", Max[Abs[FullSimplify[Dr - MatrixExp[t/2 L[8]] . u[0, p1], t \[Element] Reals]]]];
Print["A2 R(e8): Kern - exp(-3t/2 R8).1 = ", Max[Abs[FullSimplify[Kt - MatrixExp[-3 t/2 R[8]] . e[0], t \[Element] Reals]]],
  ";  Richtung - exp(-t/2 R8).u0 = ", Max[Abs[FullSimplify[Dr - MatrixExp[-t/2 R[8]] . u[0, p1], t \[Element] Reals]]]];
Print["A  R8 u_t - u_(t+Pi/2) = ", Max[Abs[FullSimplify[R[8] . u[t, p1] - u[t + Pi/2, p1]]]], ";  L8 u_t - u_(t-Pi/2) = ", Max[Abs[FullSimplify[L[8] . u[t, p1] - u[t - Pi/2, p1]]]]];
Print["C  E_i = L_i L_(8+i): E_i u_t(e_i) - u_(t+Pi/2)(e_i), E_i 1 + e8, E_i e8 - 1, E_i^2 + 1 (i = 1..7, Maximalbetrag): ",
  Table[{Max[Abs[FullSimplify[L[i] . L[8 + i] . u[t, UnitVector[7, i]] - u[t + Pi/2, UnitVector[7, i]]]]],
    Max[Abs[L[i] . L[8 + i] . e[0] + e[8]]], Max[Abs[L[i] . L[8 + i] . e[8] - e[0]]], Max[Abs[L[i] . L[8 + i] . L[i] . L[8 + i] + IdentityMatrix[n]]]}, {i, 1, 7}]];
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; w = Exp[2 Pi I/3];
v[k_] := Module[{uu = First[NullSpace[T - w^k IdentityMatrix[3]]]}, uu = uu/Norm[uu]; FullSimplify[uu Exp[-I Arg[uu[[1]]]]]];
Fc = Transpose[Table[v[k], {k, 0, 2}]]; Par = IdentityMatrix[3][[All, {1, 3, 2}]]; Ph[d_] := Exp[I d] T + Exp[-I d] T . T;
tri[FF_] := Module[{M = ConjugateTranspose[Fc] . FF . Ph[d] . ConjugateTranspose[FF] . Fc}, FullSimplify[M[[1, 2]] M[[2, 3]] M[[3, 1]], d \[Element] Reals]];
Print["A3 P01 P12 P20: F: ", tri[Fc], ";  F': ", tri[Fc . Par]];
