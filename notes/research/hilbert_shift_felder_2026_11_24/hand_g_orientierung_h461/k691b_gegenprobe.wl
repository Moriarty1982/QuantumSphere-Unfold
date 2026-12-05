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
Print["G2: W[G] = Summe herm(R_m, G I_m), symbolisch in d, d0, s, j"];
Do[Print["  (eps_R,eps_I)=", c, " j=", j, " s=", s, ": W[G] = ", FullSimplify[Wsum[ReF[c[[1]], j, s, d0], ImF[c[[2]], d], Gm]]], {c, combs}, {j, 0, 1}, {s, {1, -1}}];
Print["  W[L]/W[G] bei (+,+): ", FullSimplify[Wsum[ReF[1, 0, 1, d0], ImF[1, d], Lm]/Wsum[ReF[1, 0, 1, d0], ImF[1, d], Gm]], "; W[R]/W[G]: ", FullSimplify[Wsum[ReF[1, 0, 1, d0], ImF[1, d], Rm]/Wsum[ReF[1, 0, 1, d0], ImF[1, d], Gm]]];
Print["G3: Kernanteil S_K = Summe Kern(R_m I_m) und Richtungsanteil sum_{a!=b} (14 Komponenten)"];
dirI = Complement[Range[16], {1, 9}];
Do[Module[{R = ReF[c[[1]], 1, 1, d0], Ii = ImF[c[[2]], d], SK, SD},
  SK = Sum[With[{p = mulr[R[[m]], Ii[[m]]]}, p[[1]] + I p[[9]]], {m, 1, 3}];
  SD = Sum[If[a != b, mulr[R[[a]], Ii[[b]]][[dirI]], 0], {a, 1, 3}, {b, 1, 3}];
  Print["  ", c, ": S_K = ", FullSimplify[SK], "; S_D == 0: ", FullSimplify[SD] === ConstantArray[0, 14], "; Norm^2 S_D = ", FullSimplify[SD . SD]]], {c, combs}];
Print["Invarianz: gemeinsames A (n1<->n2) und gemeinsames Umbenennen k->-k, W[G] und S_K, (+,-) und (+,+):"];
A8 = autom[{e1, e2, e4}, {e1, e4, e2}]; A = both[A8];
Do[Module[{R = ReF[c[[1]], 1, 1, d0], Ii = ImF[c[[2]], d], perm = {1, 3, 2}},
  Print["  ", c, ": A: ", FullSimplify[Wsum[A . # & /@ R, A . # & /@ Ii, Gm] - Wsum[R, Ii, Gm]] === 0, "; Umbenennen beide: ", FullSimplify[Wsum[R[[perm]], Ii[[perm]], Gm] - Wsum[R, Ii, Gm]] === 0, "; nur Re umbenannt (Etikettpaarung): W = ", FullSimplify[Wsum[R[[perm]], Ii, Gm]]]], {c, combs}];
Print["G1: gemeinsamer Operator: tau_(a,b) = psi^a g^b; Bahn tau^k F_0 == F_k (k=1,2) fuer Im(eps), Re(eps) (j=0,s=1):"];
Do[Module[{tau = rot[a 2 Pi/3] . MatrixPower[g, b]},
  Print["  (a,b)=", {a, b}, ": Im eps=+1,-1: ", Table[And @@ Table[Simplify[MatrixPower[tau, k] . ImF[e, d][[1]] - ImF[e, d][[k + 1]]] === ConstantArray[0, 16], {k, 1, 2}], {e, {1, -1}}],
   "; Re eps=+1,-1: ", Table[And @@ Table[Simplify[MatrixPower[tau, k] . ReF[e, 0, 1, d0][[1]] - ReF[e, 0, 1, d0][[k + 1]]] === ConstantArray[0, 16], {k, 1, 2}], {e, {1, -1}}]]], {a, {1, -1}}, {b, {1, -1}}];
