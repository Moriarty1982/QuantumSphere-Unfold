(* k657b (H427): Wolfram-Gegenprobe zu k657, exakt im kanonischen Fall (e1,e2,e4). T1 und T3. Definitionen (Produkt, Fluss, Pruefgleichung loes, Mischungsmodell) wie k552b (H325), loes um Konventionsfaktor cfs erweitert. Ohne Urteil. *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16];
lm[v_] := Transpose[Table[mul[v, ee[[k]]], {k, 16}]]; rm[v_] := Transpose[Table[mul[ee[[k]], v], {k, 16}]];
l8 = lm[ee[[9]]]; r8 = rm[ee[[9]]]; g = -l8/2 - r8;
cc0 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
uu[ph_, q_] := Join[Cos[ph] q[[;; 8]], Sin[ph] q[[;; 8]]];   (* wie k656b: q = Richtungsvektor der Kopie *)
ss[t_] := MatrixExp[t g];
com[a_, b_] := mul[a, b] - mul[b, a];
edges = {{1, 2}, {2, 3}, {1, 3}};
jm = Table[Module[{mm = ConstantArray[0, {3, 3}]}, mm[[e[[1]], e[[2]]]] = I; mm[[e[[2]], e[[1]]]] = -I; mm], {e, edges}];
cf[x_, y_] := Table[Re[Tr[ConjugateTranspose[I jm[[gg]]] . (jm[[x]] . jm[[y]] - jm[[y]] . jm[[x]])]]/2, {gg, 3}];
loes[u_, ialg_, cfs_] := Module[{yy, out = {}, lsv, rsv, lam},
   yy = Table[com[u[[e[[1]]]], u[[e[[2]]]]]/2, {e, edges}];
   Do[lsv = Flatten[Table[If[x != y, com[yy[[x]], yy[[y]]], Nothing], {x, 3}, {y, 3}]];
    rsv = Flatten[Table[If[x != y, cfs sg Sum[cf[x, y][[gg]] (ialg . yy[[gg]]), {gg, 3}], Nothing], {x, 3}, {y, 3}]];
    lam = Simplify[(lsv . rsv)/(rsv . rsv)];
    If[Simplify[lsv - lam rsv] == 0 lsv && lam > 0, AppendTo[out, {sg, lam}]], {sg, {1, -1}}]; out];
phi = 0.0395773407`30; kK = 2/3; me = 0.51099895`30; mmu = 105.6583755`30; mtau = 1776.93`30;
tt = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; t2 = tt . tt;
em[i_, j_] := SparseArray[{{i, j} -> 1}, {3, 3}] // Normal;
k2 = I (-em[1, 2] + em[2, 1] + em[2, 3] - em[3, 2])/Sqrt[2]; e1 = k2/Sqrt[2];
e2 = I (em[1, 2] - em[2, 1] + em[2, 3] - em[3, 2])/(2 Sqrt[3]) - I (em[1, 3] - em[3, 1])/Sqrt[3];
cm[rho_, d_] := IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] tt + Exp[-I d] t2);
br[d_] := Table[1 + Sqrt[6 kK - 2] Cos[d + 2 Pi k/3], {k, 0, 2}];
nhat[dn_] := Module[{l = SortBy[N[br[dn], 30], Abs], cq, bq}, cq = l[[1]] - 1; bq = Sqrt[((l[[2]] - l[[3]])^2 - cq^2)/8]; {{1, bq, cq}, {bq, 1, -bq}, {cq, -bq, 1}}];
esort[mat_] := Module[{v, w, o}, {v, w} = Eigensystem[N[mat, 30]]; o = Ordering[Abs[v]]; w = Orthogonalize[w[[o]]]; {v[[o]], Transpose[w]}];
kap = (2/3) 6 Sqrt[2/3] Sin[phi/2]; a0 = -30 Degree - phi/2;
pp[s_] := s kap (Cos[a0] e1 + Sin[a0] e2);
tgt = Sqrt[{me, mmu}/mtau];
fit[pmat_, sgn_] := Module[{f, sol, r, d},
   f[r_?NumericQ, d_?NumericQ] := Module[{ev = Sort[Abs[Eigenvalues[N[cm[r, d] + pmat, 30]]]]}, ev[[;; 2]]/ev[[3]] - tgt];
   sol = FindRoot[f[r, d] == {0, 0}, {{r, 1}, {d, sgn (Pi/12 - phi + 2 Pi/3)}}, WorkingPrecision -> 25, MaxIterations -> 200];
   {r, d} /. sol];
ang[s_, sgn_] := Module[{rd, ue, un, v, p2, s13, s12, s23, jar, sd, cd, c12, c23, pmat = pp[s]},
   rd = fit[pmat, sgn]; ue = esort[cm[rd[[1]], rd[[2]]] + pmat][[2]]; un = esort[nhat[Pi/6 - phi]][[2]];
   v = ConjugateTranspose[ue] . un; p2 = Abs[v]^2; s13 = p2[[1, 3]]; s12 = p2[[1, 2]]/(1 - s13); s23 = p2[[2, 3]]/(1 - s13);
   jar = Im[v[[1, 1]] v[[2, 2]] Conjugate[v[[1, 2]]] Conjugate[v[[2, 1]]]];
   sd = jar/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13)); c12 = Sqrt[1 - s12]; c23 = Sqrt[1 - s23];
   cd = (p2[[2, 1]] - s12 c23^2 - c12^2 s23 s13)/(2 Sqrt[s12 c12^2 s23 c23^2 s13]);
   {N[s12, 8], N[s13, 8], N[p2[[1, 1]], 6], N[sd, 8], N[Mod[ArcTan[cd, sd]/Degree, 360], 7]}];
t = {ee[[2]], ee[[3]], ee[[5]]}; tp = {t[[1]], t[[3]], t[[2]]};
fld[dl_, tt_] := Table[uu[2 Pi k/3 - dl, tt[[k + 1]]], {k, 0, 2}];
n3f[tt_] := mul[mul[tt[[1]], tt[[2]]], tt[[3]]];
ordc[1] = {0, 1, 2}; ordc[-1] = {0, 2, 1};
cos2[dl_, sc_, tt_] := Module[{U = fld[dl, tt], o = ordc[sc], v},
  v = mul[n3f[tt], mul[mul[U[[o[[1]] + 1]], U[[o[[2]] + 1]]], U[[o[[3]] + 1]]]]; FullSimplify[v[[1]]^2/(v[[1]]^2 + v[[9]]^2)]];
rd[ia_, U_, tt_, k_] := FullSimplify[ArcTan[uu[2 Pi k/3, tt[[k + 1]]] . U[[k + 1]], U[[k + 1]] . (ia . uu[2 Pi k/3, tt[[k + 1]]])]/Degree];
Print["=== T1: Treffer der Kette und H325-Ablesung (Teil C) ==="];
Print["cos^2: (c=+, d=+Pi/12) ", cos2[Pi/12, 1, t], "; (c=-, d=-Pi/12) ", cos2[-Pi/12, -1, t], "; (c=+, d=-Pi/12) ", cos2[-Pi/12, 1, t], "; (c=-, d=+Pi/12) ", cos2[Pi/12, -1, t]];
Do[Module[{dl = sc Pi/12, U = fld[sc Pi/12, t]},
   Print["c = ", sc, ", delta_R = ", dl/Degree, " Grad: d_k bezueglich R8 (k=0,1,2): ", Table[rd[r8, U, t, k], {k, 0, 2}],
     "; bezueglich sign(c) R8: ", Table[rd[sc r8, U, t, k], {k, 0, 2}],
     "; Fluss S(2 delta) u(2Pi k/3,n_k) = U_k: ", And @@ Table[FullSimplify[ss[2 dl] . uu[2 Pi k/3, t[[k + 1]]] - U[[k + 1]]] == ConstantArray[0, 16], {k, 0, 2}]]],
  {sc, {1, -1}}];
Print["=== T3: sigma, S8-Konsistenz, sin delta_CP. Spalten: sin2 th12, sin2 th13, |U_e1|^2, sin delta_CP (Flavor-i), delta_CP ==="];
Do[Module[{tt = If[sc == 1, t, tp], U = fld[sc Pi/12, If[sc == 1, t, tp]]},
  Do[Module[{ia = fi r8, sg, dd, sd8},
    sg = loes[U, ia, cfs][[1, 1]]; dd = rd[ia, U, tt, 0]; sd8 = Sign[dd];
    Print["c=", sc, ", Flavor-i = ", If[fi == 1, "+R8", "-R8"], ", Konv ", If[cfs == 1, "(i)", "(ii)"], ", Lage (N): sigma=", sg, ", d(Flavor-i)=", dd, ", S8 sign delta_e=", sd8,
      ", s*sign=", sg sd8, "; Daten (sign delta_e=s=sigma): ", ang[sg, sg], "; S8: ", ang[sg, sd8]]],
   {fi, {1, -1}}, {cfs, {1, -1}}]],
  {sc, {1, -1}}];
Print["Ende k657b."];
