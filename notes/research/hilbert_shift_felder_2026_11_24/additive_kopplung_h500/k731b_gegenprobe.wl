(* HINWEIS: Das Skript wurde im Wolfram-Evaluator in drei getrennten Aufrufen (K1; K2; K3) mit kleinen Anpassungen ausgefuehrt (NumericQ-Schutz, Secant, K2 mit theta_seed als Zahl). Diese Datei ist die zusammengefuehrte Fassung; als Ganzes nicht erneut ausgefuehrt. *)
(* k731b (Test H500): Wolfram-Gegenprobe zu K1, K2 (Kernzahlen) und K3 (Dimensionen exakt). Ausgabe nach k731b_out.txt (von Hand uebertragen, siehe dort). *)
ClearAll[Em, Tm, E1m, E2m, Cm, HSm, lam, circP, ch]
Em[i_, j_] := Normal[SparseArray[{i, j} -> 1, {3, 3}]];
Tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
E1m = I (-Em[1, 2] + Em[2, 1] + Em[2, 3] - Em[3, 2])/2;
E2m = I (Em[1, 2] - Em[2, 1] + Em[2, 3] - Em[3, 2])/(2 Sqrt[3]) - I (Em[1, 3] - Em[3, 1])/Sqrt[3];
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] Tm + Exp[-I d] Tm.Tm);
HSm[a_, b_] := Tr[ConjugateTranspose[a].b];
lam[th_?NumericQ] := Sort[Table[1 + Sqrt[2] Cos[th + 2 Pi k/3], {k, 0, 2}], Abs[#1] < Abs[#2] &];
cb = {IdentityMatrix[3], Tm, Tm.Tm}/Sqrt[3];
circP[M_] := Sum[HSm[b, M] b, {b, cb}];
ratio = SetPrecision[51099895/10^8, 60]/SetPrecision[1056583755/10^7, 60];
rf[x_?NumericQ] := (lam[x][[1]]/lam[x][[2]])^2 - ratio;
th = x /. FindRoot[rf[x], {x, 2222/10000, 2223/10000}, WorkingPrecision -> 60, Method -> "Secant"];
phi = Pi/12 - th;
Print["theta_seed = ", N[th, 25], "  phi_seed = ", N[phi, 25]];
kap = 2/3*6*Sqrt[2/3] Sin[phi/2]; a = -Pi/6 - phi/2;
P = kap (Cos[a] E1m + Sin[a] E2m);
rho = Sqrt[1 - kap^2/3];
detS = Times @@ lam[th];
de = d /. FindRoot[Re[Det[Cm[rho, d] + P]] - detS, {d, N[132.6375 Degree, 60], N[132.64 Degree, 60]}, WorkingPrecision -> 60, Method -> "Secant"];
MA = Cm[rho, de] + P;
C0 = Cm[1, 2 Pi/3 + th];
Print["K1 kappa = ", N[kap, 20], "  rho = ", N[rho, 25], "  delta_e/Grad = ", N[de/Degree, 20]];
eA = Sort[Re[Eigenvalues[MA]]]; e0 = Sort[Re[Eigenvalues[C0]]];
Print["K1(i) max|ev(M_A)-ev(C0)| = ", N[Max[Abs[eA - e0]], 5], "   ev(M_A) = ", N[eA, 20]];
Print["K1(ii) max|charged(M_A) - P| = ", N[Max[Abs[(MA - circP[MA]) - P]], 5], "   max|circ(M_A) - C(rho,de)| = ", N[Max[Abs[circP[MA] - Cm[rho, de]]], 5]];
(* K1(iii): Kubik-Wurzeln in delta *)
f[d_?NumericQ] := Re[Det[Cm[rho, d] + P]] - detS;
roots = Sort[Table[d /. FindRoot[f[d], {d, N[s Degree, 40], N[(s + 0.1) Degree, 40]}, WorkingPrecision -> 40, Method -> "Secant"], {s, {12.7, 107.3, 132.6, 227.4, 252.7, 347.3}}]];
Print["K1(iii) 6 Loesungen delta/Grad = ", N[roots/Degree, 12], "  Spektrumsabw. max = ", N[Max[Table[Max[Abs[Sort[Re[Eigenvalues[Cm[rho, r] + P]]] - e0]], {r, roots}]], 5]];
(* K2 *)
Pn[t_] := t P;
XofP[Pt_, C_] := Module[{ev, V, U, Pc, Xt}, {ev, V} = Eigensystem[C]; U = Transpose[Normalize /@ V]; Pc = ConjugateTranspose[U].Pt.U;
  Xt = Table[If[m == n, 0, -I Pc[[m, n]]/(ev[[n]] - ev[[m]])], {m, 3}, {n, 3}]; U.Xt.ConjugateTranspose[U]];
XA[MAt_, C_] := Module[{l0, V0, lA, VA, ph, W, X, sol, U0, UA},
  {l0, V0} = Eigensystem[C]; {lA, VA} = Eigensystem[MAt];
  U0 = Transpose[Normalize /@ V0]; UA = Transpose[Normalize /@ VA];
  (* Reihenfolge nach aufsteigendem Eigenwert *)
  U0 = U0[[All, Ordering[Re[l0]]]]; UA = UA[[All, Ordering[Re[lA]]]];
  Do[UA[[All, j]] = UA[[All, j]] Exp[-I Arg[Conjugate[U0[[All, j]]].UA[[All, j]]]], {j, 3}];
  W[p_] := UA.DiagonalMatrix[Exp[I p]].ConjugateTranspose[U0];
  X[p_] := Module[{Y = -I MatrixLog[W[p]]}, (Y + ConjugateTranspose[Y])/2];
  sol = FindRoot[{Re[Tr[X[{p1, p2, p3}]]] == 0, Re[HSm[Tm, X[{p1, p2, p3}]]] == 0, Im[HSm[Tm, X[{p1, p2, p3}]]] == 0}, {{p1, 0}, {p2, 0}, {p3, 0}}, WorkingPrecision -> 30];
  X[{p1, p2, p3} /. sol]];
Print["K2:  t, kappa_t, ||X_A - X||/kappa_t^2, ||charged(M_D)-P||/kappa_t^2, ||circ(M_D)-circ(M_A)||/kappa_t^2"];
Do[
  Pt = Pn[t]; kt = t kap; rt = Sqrt[1 - kt^2/3];
  dt = d /. FindRoot[Re[Det[Cm[rt, d] + Pt]] - Re[Det[C0]], {d, N[132.7 Degree, 40]}, WorkingPrecision -> 40];
  MAt = Cm[rt, dt] + Pt;
  X1 = XofP[Pt, C0]; MD = MatrixExp[I X1].C0.MatrixExp[-I X1];
  XAt = XA[MAt, C0];
  nrm[A_] := Sqrt[Abs[HSm[A, A]]];
  Print[t, "  ", N[kt, 10], "  ", N[nrm[XAt - X1]/kt^2, 10], "  ", N[nrm[(MD - circP[MD]) - Pt]/kt^2, 10], "  ", N[nrm[circP[MD] - circP[MAt]]/kt^2, 8], "   delta_t/Grad = ", N[dt/Degree, 12], "  ||X1|| = ", N[nrm[X1], 10]],
  {t, {1, 1/2, 1/4}}];
(* K3: exakte Dimensionen je Zuordnung, Hom(Dublett -> Ziel) *)
perms = Permutations[{1, 2, 3}];
gms = Flatten[Table[Module[{g = ConstantArray[0, {3, 3}]}, Do[g[[perm[[i]], i]] = sg[[i]], {i, 3}]; g], {perm, perms}, {sg, Tuples[{1, -1}, 3]}], 1];
gms = Select[gms, #[[1, 1]] =!= 0 || True &];
actf[g_, K_, M_] := g.If[K, Conjugate[M], M].Transpose[g];
Tn = Tm; fam = {Tn, Tn.Tn, -Tn, -Tn.Tn};
grp = {};
Do[If[AnyTrue[fam, # === actf[g, K, Tn] &] && AllTrue[{g}, True &], AppendTo[grp, {g, K}]], {g, gms}, {K, {False, True}}];
(* globales Vorzeichen: g und -g wirken gleich; auf Vertreter mit g[[perm[[1]],1]] = +1 reduzieren *)
grp = DeleteDuplicatesBy[grp, {#[[2]], actf[#[[1]], #[[2]], Tn], actf[#[[1]], #[[2]], Em[1, 2] + Em[2, 1]], actf[#[[1]], #[[2]], I (Em[1, 2] - Em[2, 1])]} &];
Print["K3 Ortsgruppe Elemente (bis aufs globale Vorzeichen) = ", Length[grp]];
Jm[a_, b_] := I (Em[a, b] - Em[b, a]);
JA = {Jm[1, 2], Jm[2, 3], Jm[1, 3]};
vecm[M_] := Join[Flatten[Re[M]], Flatten[Im[M]]];
sym5 = {Em[1, 2] + Em[2, 1], Em[2, 3] + Em[3, 2], Em[1, 3] + Em[3, 1], DiagonalMatrix[{1, -1, 0}], DiagonalMatrix[{1, 1, -2}]};
cs = Tm + Transpose[Tm]; ca = I (Tm - Transpose[Tm]);
cc = Table[Total[cs*s, 2], {s, sym5}];
nsc = NullSpace[{cc}];
bgs = Table[Sum[v[[i]] sym5[[i]], {i, 5}], {v, nsc}];
bcirc = {cs, ca};
banti = {I (-Em[1, 2] + Em[2, 1] + Em[2, 3] - Em[3, 2]), I (Em[1, 2] - Em[2, 1] + Em[2, 3] - Em[3, 2] - 2 Em[1, 3] + 2 Em[3, 1])};
repm[g_, K_, basis_] := Module[{B = Transpose[vecm /@ basis]}, Transpose[Table[PseudoInverse[B].vecm[actf[g, K, b]], {b, basis}]]];
Sc = Table[If[i == Mod[j, 3] + 1, 1, 0], {i, 3}, {j, 3}]; Rr = Table[If[i == Mod[-j + 3, 3] + 1, 1, 0], {i, 3}, {j, 3}];
Dd = {{1, 1}, {-1, 1}, {0, -2}}; Sd = PseudoInverse[Dd].Sc.Dd; Rd = PseudoInverse[Dd].Rr.Dd;
homdim[Mt_, Ms_] := Module[{n = Length[Mt], L, vars, eqs},
  L = Table[l[i, j], {i, n}, {j, 2}]; vars = Flatten[L];
  eqs = Flatten[{L.Sd - Mt.L, L.Rd - Ms.L}];
  Length[NullSpace[Normal[CoefficientArrays[eqs, vars][[2]]]]]];
rep3[g_, K_] := Transpose[Table[LeastSquares[Transpose[Flatten[Im[#]] & /@ JA], Flatten[Im[actf[g, K, J]]]], {J, JA}]];
ordn[M_] := Module[{P = IdentityMatrix[3], n = 0}, While[n < 6, n++; P = P.M; If[P === IdentityMatrix[3], Return[n]]]];
pairs = {};
Do[
  If[ordn[rep3[gt[[1]], gt[[2]]]] == 3 && ordn[rep3[gs[[1]], gs[[2]]]] == 2 && rep3[gs[[1]], gs[[2]]].rep3[gt[[1]], gt[[2]]].rep3[gs[[1]], gs[[2]]] === rep3[gt[[1]], gt[[2]]].rep3[gt[[1]], gt[[2]]], AppendTo[pairs, {gt, gs}]],
  {gt, grp}, {gs, grp}];
Print["K3 zulaessige Zuordnungen = ", Length[pairs]];
Do[
  {gt, gs} = pairs[[n]];
  Print["Z", IntegerString[n - 1, 10, 2], ": Hom(D->zirkulant, G_anti, G_sym) = ",
    homdim[repm[gt[[1]], gt[[2]], #], repm[gs[[1]], gs[[2]], #]] & /@ {bcirc, banti, bgs}, "  Stroeme-Ziel (k475) = ", homdim[rep3[gt[[1]], gt[[2]]], rep3[gs[[1]], gs[[2]]]]],
  {n, Length[pairs]}];
