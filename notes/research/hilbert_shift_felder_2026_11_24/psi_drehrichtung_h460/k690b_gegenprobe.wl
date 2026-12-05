(* k690b (H460): exakte Gegenprobe in Wolfram Language, kanonischer Fall (e1,e2,e4), delta symbolisch. Aufruf: Evaluator, ein zustandsloser Block. *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mulr[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]]; h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[mulr[a, c] - mulr[conj[d], b], mulr[d, a] + mulr[b, conj[c]]]];
bas[n_, i_] := UnitVector[n, i + 1];
o8[a_, b_] := mulr[a, b];
frame[n0_, n1_, m_] := Module[{q = o8[n0, n1]}, {bas[8, 0], n0, n1, q, m, o8[n0, m], o8[n1, m], o8[q, m]}];
autom[src_, dst_] := Transpose[frame @@ dst] . (frame @@ src);
both[P_] := ArrayFlatten[{{P, 0}, {0, P}}];
rot[d_] := Module[{M = IdentityMatrix[16]}, Do[M[[i + 1, i + 1]] = Cos[d]; M[[i + 9, i + 9]] = Cos[d]; M[[i + 9, i + 1]] = Sin[d]; M[[i + 1, i + 9]] = -Sin[d], {i, 1, 7}]; M];
uu[th_, q_] := Join[Cos[th] q, Sin[th] q];
e1 = bas[8, 1]; e2 = bas[8, 2]; e4 = bas[8, 4]; n = {e1, e2, e4};
g8 = autom[{e1, e2, e4}, {e2, e4, e1}]; g = both[g8]; gi = Transpose[g];
PSI = rot[2 Pi/3]; tp = PSI . g; tm = PSI . gi;
U0 = uu[-d, e1];
orb[t_, k_] := Simplify[MatrixPower[t, k] . U0];
H293[k_] := uu[2 Pi k/3 - d, n[[Mod[k, 3] + 1]]];
Print["g n_k = n_k+1: ", And @@ Table[g8 . n[[k]] === n[[Mod[k, 3] + 1]], {k, 1, 3}], "; g^3 = 1: ", MatrixPower[g, 3] === IdentityMatrix[16]];
Print["sigma=+1: tau^k U0 == H293_k (k=1,2): ", Table[Simplify[orb[tp, k] - H293[k]] === ConstantArray[0, 16], {k, 1, 2}]];
Print["sigma=-1: tau^k U0 == u(2Pi k/3 - d, n_(-k)) (Phase +, Richtung rueckwaerts = H293-Felder des Tripels (n0,n2,n1), k=1,2): ", Table[Simplify[orb[tm, k] - uu[2 Pi k/3 - d, n[[Mod[-k, 3] + 1]]]] === ConstantArray[0, 16], {k, 1, 2}]];
Print["sigma=-1: tau^k U0 == H293_k (Etikett wie gegeben, k=1,2) [erwartet False]: ", Table[Simplify[orb[tm, k] - H293[k]] === ConstantArray[0, 16], {k, 1, 2}]];
Print["Umbenennung: tau_(++)^-k U0 == U_-k: ", Table[Simplify[MatrixPower[Inverse[tp], k] . U0 - H293[-k]] === ConstantArray[0, 16], {k, 1, 2}], "; (psi^-1 g^-1) = tau_(++)^-1: ", Inverse[PSI] . gi === Inverse[tp]];
A8 = autom[{e1, e2, e4}, {e1, e4, e2}]; A = both[A8];
Print["Automorphismus A (n1<->n2): A g A^T == g^T: ", Simplify[A . g . Transpose[A] - gi] === ConstantArray[0, {16, 16}], "; [A,psi]=0: ", Simplify[A . PSI - PSI . A] === ConstantArray[0, {16, 16}], "; A tau+ A^T == tau-: ", Simplify[A . tp . Transpose[A] - tm] === ConstantArray[0, {16, 16}]];
e8 = bas[16, 8];
Lm = Transpose[Table[mulr[e8, bas[16, i]], {i, 0, 15}]]; Rm = Transpose[Table[mulr[bas[16, i], e8], {i, 0, 15}]];
Gm = -Lm/2 - Rm;
Print["[A,G]=0 (G = -L(e8)/2 - R(e8), Sedenionen): ", Simplify[A . Gm - Gm . A] === ConstantArray[0, {16, 16}], "; [g,G]=0: ", Simplify[g . Gm - Gm . g] === ConstantArray[0, {16, 16}]];
Print["A F+_k == F-_k (k=1,2): ", Table[Simplify[A . orb[tp, k] - orb[tm, k]] === ConstantArray[0, 16], {k, 1, 2}]];
Cop[X_, x_] := Module[{Aa = rot[x] . X}, IdentityMatrix[16] + (Aa + Transpose[Aa])/Sqrt[2]];
dirs = Complement[Range[16], {1, 9}];
Do[Module[{c1 = Cop[g, x][[dirs, dirs]], c2 = Cop[gi, x][[dirs, dirs]], lam = Symbol["l"]},
  Print["x = ", x/Degree, " Grad: charpoly C_g == charpoly C_g^-1 (14 Richtungen): ", Simplify[CharacteristicPolynomial[c1, lam] - CharacteristicPolynomial[c2, lam]] === 0,
   "; Eigenwerte C_g: ", Sort[N[DeleteDuplicates[Chop[N[Eigenvalues[c1]]]]]], "; C_g^-1: ", Sort[N[DeleteDuplicates[Chop[N[Eigenvalues[c2]]]]]]]], {x, {3 Pi/4, 5 Pi/4}}];
Print["Gleichheit C_tau(delta*=x-2pi/3) == C_g(x), sigma=+1 und -1 (x = 5Pi/4): ", Module[{x = 5 Pi/4, ds = 5 Pi/4 - 2 Pi/3}, {Simplify[(IdentityMatrix[16] + (rot[ds] . tp + Transpose[rot[ds] . tp])/Sqrt[2]) - Cop[g, x]] === ConstantArray[0, {16, 16}], Simplify[(IdentityMatrix[16] + (rot[ds] . tm + Transpose[rot[ds] . tm])/Sqrt[2]) - Cop[gi, x]] === ConstantArray[0, {16, 16}]}]];
