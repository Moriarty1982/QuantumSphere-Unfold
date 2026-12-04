(* k661b (H431): unabhaengige Gegenprobe in Wolfram Language, exakt, kanonischer Fall (e1, e2, e4).
   T1: N-hat gegen die Algebra von g, psi, tau, D (exakte Identitaeten), T3: exakte Identitaeten B2 = R K und Hochpraezisions-Zahlen fuer Basis und B2.
   Ausgabe: k661b_out.txt. *)
pr[s___] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
TT = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . TT);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
rot[d_] := Module[{M = IdentityMatrix[16]}, Do[M[[i + 1, i + 1]] = Cos[d]; M[[i + 9, i + 9]] = Cos[d]; M[[i + 9, i + 1]] = Sin[d]; M[[i + 1, i + 9]] = -Sin[d], {i, 1, 7}]; M];
imat = rot[Pi/2] - DiagonalMatrix[Table[If[MemberQ[{0, 8}, i], 1, 0], {i, 0, 15}]];
psi = rot[2 Pi/3]; psib = rot[-2 Pi/3];
tN = {ee[1], ee[2], ee[4]};
(* g wie in k517b *)
img = Association[]; img[0] = ee[0]; img[1] = ee[2]; img[2] = ee[4]; img[4] = ee[1];
prod8[i_, j_] := Module[{v = p[ee[i], ee[j]], k}, k = First[Flatten[Position[v, _?(# != 0 &)]]]; {k - 1, v[[k]]}];
Do[Module[{r = prod8[pair[[1]], pair[[2]]]}, img[r[[1]]] = r[[2]] p[img[pair[[1]]], img[pair[[2]]]]], {pair, {{1, 2}, {1, 4}, {2, 4}}}];
Module[{r = prod8[1, 2], r2}, r2 = prod8[r[[1]], 4]; img[r2[[1]]] = r2[[2]] p[img[r[[1]]], img[4]]];
g8 = Transpose[Table[img[i][[;; 8]], {i, 0, 7}]];
g = ArrayFlatten[{{g8, 0}, {0, g8}}];
isAutM[M_] := And @@ Flatten[Table[Simplify[M . TT[[i, j]] - p[M[[All, i]], M[[All, j]]]] == ConstantArray[0, 16], {i, 16}, {j, 16}]];
pr["g: e1->e2->e4->e1: ", {g . ee[1] == ee[2], g . ee[2] == ee[4], g . ee[4] == ee[1]}, "; Automorphismus: ", isAutM[g], "; g^3 = 1: ", MatrixPower[g, 3] == IdentityMatrix[16]];
tau = psi . g;
pr["=== k661b Gegenprobe (Wolfram): T1, T3 exakt, kanonisch (e1,e2,e4) ==="];
pr["g n_k = n_k+1 (Automorphismus, exakt): ", Table[g . tN[[k]] == tN[[Mod[k, 3] + 1]], {k, 1, 3}], "; Automorphismus: ", isAutM[g], "; g^3 = 1: ", MatrixPower[g, 3] == IdentityMatrix[16]];
tt = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; ss = {{0, 0, 1}, {1, 0, 0}, {0, 1, 0}};
dd3 = DiagonalMatrix[{1, -1, 1}]; rr = {{0, 0, 1}, {0, 1, 0}, {1, 0, 0}};
pr["D S D = T: ", dd3 . ss . dd3 == tt, "; R T R = T^T: ", rr . tt . rr == Transpose[tt]];
cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tt + Exp[-I d] tt . tt);
cN[d_] := -Sqrt[2] Sin[d + Pi/6];
b2N[d_] := Cos[d] Cos[d + Pi/3];
nh[d_, b_] := {{1, b, cN[d]}, {b, 1, -b}, {cN[d], -b, 1}};
chN = Expand[CharacteristicPolynomial[nh[dd, bb], lam]] /. {bb^2 -> b2N[dd]};
chC = Expand[CharacteristicPolynomial[cm[1, dd], lam]];
pr["Charakteristisches Polynom N-hat (b^2 = Cos d Cos(d+Pi/3)) minus das von C(1,d): ", FullSimplify[TrigToExp[chN - chC]]];
pr["b^2 bei d = Pi/6 - x gleich Cos[Pi/6 - x] Sin[x]: ", FullSimplify[b2N[Pi/6 - xx] - Cos[Pi/6 - xx] Sin[xx]] == 0];
pr["Reihe b(x) = Sqrt[Cos[Pi/6 - x] Sin[x]] bei x -> 0+: ", Series[Sqrt[Cos[Pi/6 - xx] Sin[xx]], {xx, 0, 1}, Assumptions -> xx > 0]];
qm = Transpose[{{1, 0, 1}/Sqrt[2], {1, 0, -1}/Sqrt[2], {0, 1, 0}}];
pr["Q^T N-hat Q = diag(1+c) (+) {{1-c, Sqrt2 b},{Sqrt2 b, 1}}: ", Simplify[Transpose[qm] . nh[dd, bb] . qm - {{1 + cN[dd], 0, 0}, {0, 1 - cN[dd], Sqrt[2] bb}, {0, Sqrt[2] bb, 1}}] == ConstantArray[0, {3, 3}], "; det Q = ", Det[qm]];
pr["Zirkulanten-Bedingung (S-Form: Nebendiagonalen (b, c, -b) gleich): Loesungen in b bei Baum d = Pi/6 (c = ", FullSimplify[cN[Pi/6]], "): ", Reduce[bb == cN[Pi/6] && cN[Pi/6] == -bb, bb, Reals], "; D-Form: ", Reduce[-bb == cN[Pi/6] && cN[Pi/6] == bb, bb, Reals]];
pr["Allgemein d: Bedingung b = c = -b nur bei c = 0: ", Reduce[bb == cN[dd] && cN[dd] == -bb && 0 <= dd < Pi, {bb, dd}, Reals]];
pr["R N-hat(b) R = N-hat(-b): ", rr . nh[dd, bb] . rr == nh[dd, -bb], "; N-hat reell: ", Im[nh[dd, bb]] /. {Im[bb] -> 0, Im[dd] -> 0} // Simplify];
(* T3: exakte Identitaeten *)
em[i_, j_] := Table[If[r == i + 1 && s == j + 1, 1, 0], {r, 3}, {s, 3}];
e1m = I (-em[0, 1] + em[1, 0] + em[1, 2] - em[2, 1])/2;
e2m = I (em[0, 1] - em[1, 0] + em[1, 2] - em[2, 1])/(2 Sqrt[3]) - I (em[0, 2] - em[2, 0])/Sqrt[3];
pm[a_] := Cos[a] e1m + Sin[a] e2m;
pr["R E1 R = E1: ", rr . e1m . rr == e1m, "; R E2 R = -E2: ", rr . e2m . rr == -e2m, "; E1, E2 hermitesch: ", ConjugateTranspose[e1m] == e1m && ConjugateTranspose[e2m] == e2m];
pr["P(Pi - a) = -R P(a) R: ", Simplify[pm[Pi - aa] + rr . pm[aa] . rr] == ConstantArray[0, {3, 3}]];
rho0 = Symbol["rho"]; dr = Symbol["dr"];
pr["C(rho,d) + P(Pi-a) = Conjugate[R (C(rho,d) + P(a)) R] (rho, d, a reell): ", Simplify[ComplexExpand[cm[rho0, dr] + pm[Pi - aa] - Conjugate[rr . (cm[rho0, dr] + pm[aa]) . rr]]] == ConstantArray[0, {3, 3}]];
(* Hochpraezisions-Zahlen: Basis und B2 (Massenfit mit FindRoot, Startwerte aus k661) *)
x0 = SetPrecision[0.0395773407, 40];
mE = SetPrecision[{0.51099895, 105.6583755, 1776.93}, 40]; tg = Sqrt[mE]/Sqrt[mE[[3]]];
kap = (2/3) 6 Sqrt[2/3] Sin[x0/2];
pa[ae_] := kap pm[SetPrecision[ae, 40] Degree];
brn[d_] := Table[1 + Sqrt[2] Cos[d + 2 Pi k/3], {k, 0, 2}];
nhn[sb_] := Module[{l = SortBy[brn[Pi/6 - x0], Abs], c0, b0}, c0 = l[[1]] - 1; b0 = sb Sqrt[((l[[2]] - l[[3]])^2 - c0^2)/8]; {{1, b0, c0}, {b0, 1, -b0}, {c0, -b0, 1}}];
srt[M_] := Module[{ev = Eigensystem[M]}, Transpose[SortBy[Transpose[{ev[[1]], Normalize /@ ev[[2]]}], Abs[#[[1]]] &]]];
res[ae_, r_?NumericQ, d_?NumericQ] := Module[{w = Sort[Abs[Eigenvalues[cm[r, d] + pa[ae]]]]}, {w[[1]]/w[[3]] - tg[[1]]/tg[[3]], w[[2]]/w[[3]] - tg[[2]]/tg[[3]]}];
run[sb_, ae_, r0_, d0_] := Module[{sol, rh, dh, ev, vv, un, V, p2, s13, s12, s23, jj, sd},
  sol = FindRoot[res[ae, rh, dh], {{rh, SetPrecision[r0, 35]}, {dh, SetPrecision[d0, 35]}}, WorkingPrecision -> 35, PrecisionGoal -> 20, AccuracyGoal -> 20, MaxIterations -> 100];
  {rh, dh} = {rh, dh} /. sol;
  {ev, vv} = srt[cm[rh, dh] + pa[ae]]; un = Transpose[srt[nhn[sb]][[2]]]; V = ConjugateTranspose[Transpose[vv]] . un;
  p2 = Abs[V]^2; s13 = p2[[1, 3]]; s12 = p2[[1, 2]]/(1 - s13); s23 = p2[[2, 3]]/(1 - s13);
  jj = Im[V[[1, 1]] V[[2, 2]] Conjugate[V[[1, 2]]] Conjugate[V[[2, 1]]]];
  sd = jj/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13));
  {rh, dh, s12, s23, s13, p2[[1, 1]], jj, sd}];
rb = run[1, 148.8661927068, 0.9993003786, -2.314964928206];
r2 = run[-1, 391.1338072932, 0.9993003786, -2.314964928206];
rn = run[-1, 148.8661927068, 0.9993003786, -2.314964928206];
pr["Basis (s_b=+1, a_eff=148.866): rho, delta_e, s12, s23, s13, |Ue1|^2, J, sin dCP = ", N[rb, 12]];
pr["B2    (s_b=-1, a_eff=391.134): rho, delta_e, s12, s23, s13, |Ue1|^2, J, sin dCP = ", N[r2, 12]];
pr["Winkel gleich (max. Diff.): ", N[Max[Abs[rb[[3 ;; 6]] - r2[[3 ;; 6]]]], 5], "; J(B2) + J(Basis) = ", N[rb[[7]] + r2[[7]], 5]];
pr["(s_b=-1, a=Z01): s12, s23, s13, sin dCP = ", N[rn[[{3, 4, 5, 8}]], 8]];
