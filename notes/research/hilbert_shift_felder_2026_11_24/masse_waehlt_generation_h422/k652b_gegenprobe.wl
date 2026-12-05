(* k652b (H422): Wolfram-Gegenprobe, kanonischer (N)-Fall e1,e2,e4, symbolisch in d (= delta). Produkt wie k651b. *)
cj[x_] := Prepend[-Rest[x], First[x]];
mul[x_, y_] := If[Length[x] == 1, x*y,
  Module[{h = Length[x]/2, a, b, c, dd},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; dd = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[cj[dd], b], mul[dd, a] + mul[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1];
u[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
n = {e[1], e[2], e[4]};
U = Table[u[2 Pi k/3 - d, n[[k + 1]]], {k, 0, 2}];
n3 = mul[mul[n[[1]], n[[2]]], n[[3]]];
o8[a_, b_] := mul[Join[a, ConstantArray[0, 8]], Join[b, ConstantArray[0, 8]]][[;; 8]];
frame[n0_, n1_, m_] := Module[{q = o8[n0, n1]}, {UnitVector[8, 1], n0, n1, q, m, o8[n0, m], o8[n1, m], o8[q, m]}];
nn = Map[#[[;; 8]] &, n];
g8 = Transpose[frame[nn[[2]], nn[[3]], nn[[1]]]] . frame[nn[[1]], nn[[2]], nn[[3]]];
g = ArrayFlatten[{{g8, 0}, {0, g8}}];
rotf[a_] := Module[{M = IdentityMatrix[16]},
  Do[M[[i, i]] = Cos[a]; M[[i + 8, i + 8]] = Cos[a]; M[[i + 8, i]] = Sin[a]; M[[i, i + 8]] = -Sin[a], {i, 2, 8}]; M];
psi = rotf[2 Pi/3];
tau = psi . g;
Print["tau^3 = 1: ", Simplify[MatrixPower[tau, 3] == IdentityMatrix[16]]];
(* Massenoperator C = 1 + (e^{I d}tau + inv)/Sqrt2 ; A = rot(d) tau, rot orthogonal => inv = Transpose *)
A = rotf[d] . tau;
Cm = IdentityMatrix[16] + (A + Transpose[A])/Sqrt[2];
Print["[C, tau] (16x16, symbolisch, FullSimplify, Maximum der Eintraege): ", Max[Abs[Flatten[FullSimplify[Cm . tau - tau . Cm]]]]];
Print["[C, tau] == 0: ", FullSimplify[Cm . tau == tau . Cm]];
(* Spann der drei Richtungen: Basis (n_k,0),(0,n_k) *)
B = Transpose[Flatten[Table[{Join[nn[[k]], ConstantArray[0, 8]], Join[ConstantArray[0, 8], nn[[k]]]}, {k, 1, 3}], 1]];
M6 = FullSimplify[Transpose[B] . Cm . B];
Print["Spann C-invariant (Rest): ", FullSimplify[Cm . B - B . M6] // Flatten // Union];
cp = FullSimplify[Factor[CharacteristicPolynomial[M6, x]]];
Print["charakt. Polynom von C auf dem Spann (6x6): ", cp];
Print["Vergleich mit Prod_k (x - (1 + Sqrt2 Cos[d + 2Pi/3 + 2Pi k/3]))^2: ",
  FullSimplify[cp - Product[(x - (1 + Sqrt[2] Cos[d + 2 Pi/3 + 2 Pi k/3]))^2, {k, 0, 2}] // TrigExpand]];
Print["Zahlen: Spektrum bei d = Pi/12 - 0.0395773407 (delta*) : ", N[Sort[Eigenvalues[M6 /. d -> Pi/12 - 0.0395773407]]]];
(* Kopienmassen m_k(d) = 1 + Sqrt2 Cos[2 Pi k/3 - d] *)
Print["Kopienmassen m_k(d) = 1 + Sqrt2 Cos(2Pi k/3 - d), k=0,1,2: ", Table[1 + Sqrt[2] Cos[2 Pi k/3 - d], {k, 0, 2}] // TrigExpand // Simplify];
Print["Werte bei d = 15 Grad: ", Table[FullSimplify[1 + Sqrt[2] Cos[2 Pi k/3 - Pi/12]], {k, 0, 2}], " = ", N[Table[1 + Sqrt[2] Cos[2 Pi k/3 - Pi/12], {k, 0, 2}]]];
Print["m0 - m1 = ", FullSimplify[(1 + Sqrt[2] Cos[-d]) - (1 + Sqrt[2] Cos[2 Pi/3 - d])], "  Nullstellen in (0,Pi/3]: ", Solve[Cos[d] == Cos[2 Pi/3 - d] && 0 < d < Pi/2, d]];
Print["m1 - m2 = ", FullSimplify[Sqrt[2] (Cos[2 Pi/3 - d] - Cos[4 Pi/3 - d])], "  Nullstelle d = 0: ", FullSimplify[(Cos[2 Pi/3 - d] - Cos[4 Pi/3 - d]) /. d -> 0]];
Print["Ordnung m0>m1>m2 auf (0, 60 Grad): Test an 7 Punkten: ", Table[With[{m = Table[1 + Sqrt[2] Cos[2 Pi k/3 - x Degree], {k, 0, 2}] // N}, m[[1]] > m[[2]] > m[[3]]], {x, {1, 10, 15, 30, 45, 59, 59.999}}]];
(* Woerter, Kernwinkel *)
w[key_] := Switch[key,
  "(U0U1)U2", mul[mul[U[[1]], U[[2]]], U[[3]]],
  "U2(U1U0)", mul[U[[3]], mul[U[[2]], U[[1]]]],
  "(U2U1)U0", mul[mul[U[[3]], U[[2]]], U[[1]]],
  "U0(U1U2)", mul[U[[1]], mul[U[[2]], U[[3]]]],
  "A[U0,U1,U2]", mul[mul[U[[1]], U[[2]]], U[[3]]] - mul[U[[1]], mul[U[[2]], U[[3]]]],
  "A[U2,U1,U0]", mul[mul[U[[3]], U[[2]]], U[[1]]] - mul[U[[3]], mul[U[[2]], U[[1]]]]];
keys = {"(U0U1)U2", "U2(U1U0)", "(U2U1)U0", "U0(U1U2)", "A[U0,U1,U2]", "A[U2,U1,U0]"};
Do[
  Module[{W = w[key], L, R},
   L = mul[n3, W]; R = mul[W, n3];
   Print[key, ": n3.W Kern (1, e8) = ", FullSimplify[{L[[1]], L[[9]]}], "; Rest ausserhalb Kern: ", FullSimplify[Delete[L, {{1}, {9}}]] // Flatten // Union];
   Print["   cos^2 Kernwinkel (n3.W) = ", FullSimplify[L[[1]]^2/(L[[1]]^2 + L[[9]]^2)], "; bei d = 15, 12.732385 (= 15 Grad - phi), 30 Grad: ",
     N[(L[[1]]^2/(L[[1]]^2 + L[[9]]^2)) /. d -> # Degree] & /@ {15, 12.732385, 30}];
   Print["   n3.W Kernwinkel (Grad, mod 180) bei 15 / 12.732385 / 30 Grad: ", Mod[N[ArcTan[L[[1]], L[[9]]]/Degree /. d -> # Degree], 180] & /@ {15, 12.732385, 30}];
   Print["   W.n3 Kern (1, e8) = ", FullSimplify[{R[[1]], R[[9]]}]];
   Print["   cos^2 = 1/2 Loesungen d in (0, Pi/3): ", Quiet@Solve[L[[1]]^2/(L[[1]]^2 + L[[9]]^2) == 1/2 && 0 < d < Pi/3, d]];
  ], {key, keys}];
Print["(U0U1)U2 + Konjugat von U2(U1U0) = 0 : ", FullSimplify[w["(U0U1)U2"] + cj[w["U2(U1U0)"]] == ConstantArray[0, 16]], "; (U0U1)U2 - Konjugat = 0 : ", FullSimplify[w["(U0U1)U2"] - cj[w["U2(U1U0)"]] == ConstantArray[0, 16]]];
Print["Ende k652b."];
