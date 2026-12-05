(* k691b (H461): exakte Gegenprobe in Wolfram Language, kanonischer Fall (e1,e2,e4), delta und delta0 symbolisch. Aufruf: Evaluator, ein zustandsloser Block (< 60 s). *)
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
e8 = bas[16, 8];
Lm = Transpose[Table[mulr[e8, bas[16, i]], {i, 0, 15}]]; Rm = Transpose[Table[mulr[bas[16, i], e8], {i, 0, 15}]];
Gm = -Lm/2 - Rm;
Imx = rot[Pi/2]; Imx[[1, 1]] = 0; Imx[[9, 9]] = 0; Imx[[9, 1]] = 1; Imx[[1, 9]] = -1;
herm[a_, b_] := a . b + I (Imx . a) . b;
ImF[eps_, d_] := Table[uu[eps 2 Pi m/3 - d, n[[m + 1]]], {m, 0, 2}];
ReF[eps_, j_, s_, d0_] := Table[uu[2 Pi (eps m + j)/3 - s d0, n[[m + 1]]], {m, 0, 2}];
Wsum[R_, Ii_, Op_] := Sum[herm[R[[k]], Op . Ii[[k]]], {k, 1, 3}];
combs = {{1, 1}, {-1, -1}, {1, -1}, {-1, 1}};

(* k692b (H462): exakte Gegenprobe, kanonischer Fall (e1,e2,e4), d (Im) und d0 (Re) symbolisch. Ein zustandsloser Block (< 60 s). *)
Print["C1/Z: W[G], ov = Summe R.I, -(I/2) Summe herm(R,I); symbolisch, j=0,1, s=+-1"];
ov[R_, Ii_] := Sum[R[[k]] . Ii[[k]], {k, 1, 3}];
Do[Print["  ", c, " j=", j, " s=", s, ": W=", FullSimplify[Wsum[ReF[c[[1]], j, s, d0], ImF[c[[2]], d], Gm]], "; ov=", FullSimplify[ov[ReF[c[[1]], j, s, d0], ImF[c[[2]], d]]],
  "; W+(I/2)Sum herm = ", FullSimplify[Wsum[ReF[c[[1]], j, s, d0], ImF[c[[2]], d], Gm] + (I/2) Sum[herm[ReF[c[[1]], j, s, d0][[k]], ImF[c[[2]], d][[k]]], {k, 1, 3}]]],
  {c, combs}, {j, 0, 1}, {s, {1, -1}}];
Print["C1/D2: Spektrum H = -(XI+IX) + J ZZ"];
X1 = {{0, 1}, {1, 0}}; Z1 = {{1, 0}, {0, -1}}; I2 = IdentityMatrix[2];
Hh = -KroneckerProduct[X1, I2] - KroneckerProduct[I2, X1] + JJ KroneckerProduct[Z1, Z1];
Print["  Eigenwerte: ", Simplify[Eigenvalues[Hh]]];
Print["  E0 bei J=|W|=3/2: ", -Sqrt[(3/2)^2 + 4], "; bei J=0: ", -Sqrt[4]];
Print["C5: S_K(R*I), S_K(R*R), S_K(I*I)"];
Do[Module[{R = ReF[c[[1]], 0, 1, d0], Ii = ImF[c[[2]], d], SK},
  SK[A_, B_] := Sum[With[{p = mulr[A[[m]], B[[m]]]}, p[[1]] + I p[[9]]], {m, 1, 3}];
  Print["  ", c, ": S_K(R*I)=", FullSimplify[SK[R, Ii]], "; S_K(R*R)=", FullSimplify[SK[R, R]], "; S_K(I*I)=", FullSimplify[SK[Ii, Ii]]]], {c, combs}];
Print["C3: Massenoperator C = 1 + (A + A^T)/Sqrt[2], A = rot[dd].g; X_kl = herm(R_k, C I_l); tr X, Tr[X^+ X], exakt bei dd = Pi/12 und dd = Pi/6 - 0.0395773407 (numerisch)"];
Do[Module[{dd = Pi/12, A, Cm, R, Ii, Xm, sv},
  A = rot[dd] . g; Cm = IdentityMatrix[16] + (A + Transpose[A])/Sqrt[2];
  R = ReF[c[[1]], 0, 1, Pi/12]; Ii = ImF[c[[2]], Pi/12];
  Xm = Table[herm[R[[k]], Cm . Ii[[l]]], {k, 3}, {l, 3}];
  sv = Sort[N[Sqrt[Abs[Eigenvalues[N[ConjugateTranspose[Xm] . Xm]]]]]];
  Print["  ", c, ": tr X = ", FullSimplify[Tr[Xm]], "; Tr[X^+X] = ", Simplify[Tr[ConjugateTranspose[Xm] . Xm]], "; Singulaerwerte ", N[sv, 8], "; |Eigenwerte X| ", Sort[N[Abs[Eigenvalues[N[Xm]]]]]]]], {c, combs}];
Print["  Spektrum C auf dem Spann (1+Sqrt2 Cos[dd+2Pi k/3], dd=Pi/12): ", Sort[N[1 + Sqrt[2] Cos[Pi/12 + 2 Pi Range[0, 2]/3]]]];
Print["Invarianz: gemeinsames Umbenennen k->-k: W und ov unveraendert"];
Do[Module[{R = ReF[c[[1]], 1, 1, d0], Ii = ImF[c[[2]], d], perm = {1, 3, 2}},
  Print["  ", c, ": ", FullSimplify[Wsum[R[[perm]], Ii[[perm]], Gm] - Wsum[R, Ii, Gm]] === 0, ", ", FullSimplify[ov[R[[perm]], Ii[[perm]]] - ov[R, Ii]] === 0]], {c, combs}];
