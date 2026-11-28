(* k464b: Gegenprobe zu H247 (exakt/symbolisch). Aufruf: wolframscript -file k464b_gegenprobe.wl > k464b_out.txt
   Produkt: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)) *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y,
   Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
n = 16; e[i_] := UnitVector[n, i + 1]; id = IdentityMatrix[n];
L[i_] := Transpose[Table[mul[e[i], e[k]], {k, 0, n - 1}]];
R[i_] := Transpose[Table[mul[e[k], e[i]], {k, 0, n - 1}]];
Lt[t_, i_] := Cos[t] L[i] + Sin[t] L[8 + i];
G = -L[8]/2 - R[8];
Print["A  Erzeuger G = -L8/2 - R8: [G, L_i] - L_(8+i), [G, L_(8+i)] + L_i, [G, L8] (Maximalbetrag, exakt): ",
  Max[Abs[Flatten[Table[{G . L[i] - L[i] . G - L[8 + i], G . L[8 + i] - L[8 + i] . G + L[i]}, {i, 1, 7}]]]], ", ",
  Max[Abs[Flatten[G . L[8] - L[8] . G]]]];
S[t_] = MatrixExp[t G] // FullSimplify;
Print["A  Verflechtung S(t) L_i S(t)^T - L_t(i) symbolisch in t (i = 1..7): ",
  Max[Abs[Flatten[Table[FullSimplify[S[t] . L[i] . Transpose[S[t]] - Lt[t, i]], {i, 1, 7}]]]]];
Print["A2 S(2 Pi) + 1 = 0: ", Max[Abs[Flatten[S[2 Pi] + id]]], ";  S(4 Pi) - 1 = 0: ", Max[Abs[Flatten[S[4 Pi] - id]]]];
Print["A3 Eigenwerte von G/I: ", Sort[Eigenvalues[G]/I]];
aut[M_] := Max[Abs[Flatten[Table[M . mul[e[i], e[j]] - mul[M . e[i], M . e[j]], {i, 0, 15}, {j, 0, 15}]]]];
Print["A4 Automorphismus-Defekt: S(4Pi/3): ", aut[S[4 Pi/3]], ", -S(2Pi/3): ", aut[-S[2 Pi/3]], ", S(2Pi/3): ", aut[S[2 Pi/3]],
  ";  S(2Pi/3)^3 + 1: ", Max[Abs[Flatten[MatrixPower[S[2 Pi/3], 3] + id]]]];
Print["A4 S(Pi/3) auf dem Kern: 1 -> ", (S[Pi/3] . e[0])[[{1, 9}]], ", e8 -> ", (S[Pi/3] . e[8])[[{1, 9}]]];
(* Teil B *)
K[i_, j_] := Lt[b, i] . Lt[a, j] + Lt[b, j] . Lt[a, i];
Print["B  K_ii + 2[Cos(a-b) - Sin(a-b) L_i L_(8+i)] = 0 symbolisch: ",
  Max[Abs[Flatten[Table[FullSimplify[K[i, i] + 2 (Cos[a - b] id - Sin[a - b] L[i] . L[8 + i])], {i, 1, 7}]]]]];
Print["B  E_1 = E_2 ? ", (-L[1] . L[9]) === (-L[2] . L[10]), ";  K_12 = 0 ? ", FullSimplify[K[1, 2]] === ConstantArray[0, {16, 16}],
  ";  K_12 Beispielwert (Betragsmaximum): ", Max[Abs[Flatten[FullSimplify[K[1, 2]]]]]];
(* Teil C *)
u[t_, p_] := Join[{0}, Cos[t] p, {0}, Sin[t] p];
p1 = UnitVector[7, 1]; F[t_] = FullSimplify[S[t] . (e[0] + u[0, p1])];
Print["C  F(t) = S(t)(1 + u_0(p)): Skalar ", F[t][[1]], ", e8-Teil ", F[t][[9]], ", Ueberlapp mit Kopie k: ",
  Table[FullSimplify[F[t] . u[2 Pi k/3, p1]], {k, 0, 2}]];
ak[d_, k_] := Cos[3 d] + Cos[d + 2 Pi k/3];
Kd[d_] = FullSimplify[Sum[ak[d, k]^2, {k, 0, 2}]/Sum[ak[d, k], {k, 0, 2}]^2];
Print["C  Koide der starren Familie: K(d) = ", Kd[d], ";  K(Pi/12) = ", FullSimplify[Kd[Pi/12]],
  ";  Wurzeln bei Pi/12 mal Sqrt2 minus Brannen: ", FullSimplify[Table[Sqrt[2] ak[Pi/12, k] - (1 + Sqrt[2] Cos[Pi/12 + 2 Pi k/3]), {k, 0, 2}]]];
Print["C  Kern bei 45 Grad fest: K = ", FullSimplify[Sum[(1/Sqrt[2] + Cos[d + 2 Pi k/3])^2, {k, 0, 2}]/Sum[1/Sqrt[2] + Cos[d + 2 Pi k/3], {k, 0, 2}]^2]];
Print["C  Leck: 42 Sin[3t]^2 - 168 Cos[3t/2]^2 Sin[3t/2]^2 = ", FullSimplify[42 Sin[3 t]^2 - 168 Cos[3 t/2]^2 Sin[3 t/2]^2]];
Print["N3 Sin[Pi/2 - 6f]^2 + Sin[Pi - 6f]^2 = ", FullSimplify[Sin[Pi/2 - 6 f]^2 + Sin[Pi - 6 f]^2]];
Print["N1 L8 u_t(p) - u_(t-Pi/2)(p) = ", Max[Abs[FullSimplify[L[8] . u[t, p1] - u[t - Pi/2, p1]]]]];
