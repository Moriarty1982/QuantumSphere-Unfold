(* Nachtrag nach der Hauptrechnung k657, vervollstaendigt T4 der Vorab-Notiz (B2-Zweig fehlte) *)
(* k657d: Nachtrag nach der Hauptrechnung k657, vervollstaendigt T4 der Vorab-Notiz (B2-Zweig fehlte). Wolfram-Gegenprobe Basis und B2-Zweig im kanonischen Fall; Modell aus k657b (30 Stellen) mit Parametern sb und a0. Definitionen (Produkt, Fluss, Pruefgleichung loes, Mischungsmodell) wie k552b (H325), loes um Konventionsfaktor cfs erweitert. Ohne Urteil. *)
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
nhat[dn_, sb_] := Module[{l = SortBy[N[br[dn], 30], Abs], cq, bq}, cq = l[[1]] - 1; bq = Sqrt[((l[[2]] - l[[3]])^2 - cq^2)/8]; {{1, sb bq, cq}, {sb bq, 1, -sb bq}, {cq, -sb bq, 1}}];
esort[mat_] := Module[{v, w, o}, {v, w} = Eigensystem[N[mat, 30]]; o = Ordering[Abs[v]]; w = Orthogonalize[w[[o]]]; {v[[o]], Transpose[w]}];
kap = (2/3) 6 Sqrt[2/3] Sin[phi/2];
pp[s_, a0x_] := s kap (Cos[-a0x Degree - phi/2] e1 + Sin[-a0x Degree - phi/2] e2);
tgt = Sqrt[{me, mmu}/mtau];
fit[pmat_, sgn_] := Module[{f, sol, r, d},
   f[r_?NumericQ, d_?NumericQ] := Module[{ev = Sort[Abs[Eigenvalues[N[cm[r, d] + pmat, 30]]]]}, ev[[;; 2]]/ev[[3]] - tgt];
   sol = FindRoot[f[r, d] == {0, 0}, {{r, 1}, {d, sgn (Pi/12 - phi + 2 Pi/3)}}, WorkingPrecision -> 25, MaxIterations -> 200];
   {r, d} /. sol];
ang[s_, sgn_, sb_, a0x_] := Module[{rd, ue, un, v, p2, s13, s12, s23, jar, sd, cd, c12, c23, pmat = pp[s, a0x]},
   rd = fit[pmat, sgn]; ue = esort[cm[rd[[1]], rd[[2]]] + pmat][[2]]; un = esort[nhat[Pi/6 - phi, sb]][[2]];
   v = ConjugateTranspose[ue] . un; p2 = Abs[v]^2; s13 = p2[[1, 3]]; s12 = p2[[1, 2]]/(1 - s13); s23 = p2[[2, 3]]/(1 - s13);
   jar = Im[v[[1, 1]] v[[2, 2]] Conjugate[v[[1, 2]]] Conjugate[v[[2, 1]]]];
   sd = jar/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13)); c12 = Sqrt[1 - s12]; c23 = Sqrt[1 - s23];
   cd = (p2[[2, 1]] - s12 c23^2 - c12^2 s23 s13)/(2 Sqrt[s12 c12^2 s23 c23^2 s13]);
   {N[s12, 8], N[s13, 8], N[p2[[1, 1]], 6], N[sd, 8], N[Mod[ArcTan[cd, sd]/Degree, 360], 7]}];
a0B2 = -180 - 30 - phi/Degree;
Print["Kanonisch c=+1, Flavor-i = +R8, (i) von links, Lage (N): sigma = -1, S8 sign delta_e = -1 (k657/k657b). Spalten: sin2 th12, sin2 th13, |U_e1|^2, sin dCP, dCP"];
Print["a0' (B2) = -180 - a0 - x = ", N[a0B2, 10], " Grad"];
Print["Basis (s_b=+1, a0=30): ", ang[-1, -1, 1, 30]];
Print["B2    (s_b=-1, a0'):    ", ang[-1, -1, -1, a0B2]];
Print["Kontrolle sign delta_e = +1, s = +1: Basis ", ang[1, 1, 1, 30], "; B2 ", ang[1, 1, -1, a0B2]];
Print["Ende k657d."];
