(* k541b: Gegenprobe zu H317, exakt. Eigenes Wandprodukt (rekursiv), Kern z = c + s e symbolisch, Richtung n mit freien Koeffizienten. *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_, gs_] := If[Length[x] == 1, x*y,
   Module[{h = Length[x]/2, a, b, c, d, g = Last[gs], in = Most[gs]},
    a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c, in] + g*mul[cj[d], b, in], mul[d, a, in] + mul[b, cj[c], in]]]];
lop[x_, gs_] := Transpose[Table[mul[x, UnitVector[Length[x], j], gs], {j, Length[x]}]];
test[gs_] := Module[{dim = 2^Length[gs], nv, e, one, z, n2, ziel, ms, res},
   nv = Join[{0}, Array[v, dim/2 - 1], ConstantArray[0, dim/2]];
   e = UnitVector[dim, dim/2 + 1]; one = UnitVector[dim, 1];
   z = c*one + s*e;
   n2 = Simplify[mul[nv, nv, gs][[1]]];
   ziel = n2*(c^2 - Last[gs]*s^2);
   ms = {lop[mul[nv, z, gs], gs], lop[mul[z, nv, gs], gs], lop[nv, gs].lop[z, gs], lop[z, gs].lop[nv, gs]};
   res = Table[Expand[m.m - ziel*IdentityMatrix[dim]] === ConstantArray[0, {dim, dim}], {m, ms}];
   {gs, n2, res}];
Print["Teil B exakt: M^2 == n^2 (c^2 - e^2 s^2) * 1 fuer E1, E2, E3, E4 (allgemeines inneres n, allgemeine c, s)"];
Do[Print[test[Join[in, {go}]]], {nw, 2, 4}, {in, Tuples[{1, -1}, nw - 1]}, {go, {1, -1}}];
Print["Teil A: Hoehenlinie"];
t[S_] := A Tan[Sqrt[A B] S]/Sqrt[A B];
Print[Series[t[I S] - I t[S], {S, 0, 7}] // Simplify];
Print["exakt: t(iS) = ", FullSimplify[t[I S], A > 0 && B > 0 && S > 0]];
Print["J_B: w = 1/t, w' = ", Simplify[D[1/tt[S], S] /. tt'[S] -> A + B tt[S]^2 /. tt[S] -> 1/w]];
Print["gamma_L-Bild mal gamma_L: ", Simplify[((1 - b2)/(1 + b2))*((1 + b2)/(1 - b2))]];
Print["Teil C"];
me = 51099895069/10^11; mmu = 1056583755/10^7; mtau = 177693/100;
kk[m_] := (me + mmu + m)/(Sqrt[me] + Sqrt[mmu] + Sqrt[m])^2;
K0 = kk[mtau]; dK = (kk[mtau + 9/100] - kk[mtau - 9/100])/2;
Print["K = ", N[K0, 12], " +- ", N[dK, 4], "; K - 2/3 = ", N[K0 - 2/3, 6]];
c2 = 1/(6 (K0 - 1/3)); cos2k = 2 c2 - 1;
Print["cos 2kappa = ", N[cos2k, 8], "; kappa = ", N[ArcCos[Sqrt[c2]]/Degree, 12]];
p0 = Log[3]/2;
Print["beta(q2 = -cos2k) = ", N[Tanh[Sqrt[-cos2k] p0]/Sqrt[-cos2k], 12], "; beta(q2 = +cos2k) = ", N[Tanh[Sqrt[cos2k] p0]/Sqrt[cos2k], 12], "; p0 = ", N[p0, 12]];
Print["K fuer q2 = -0.0018005 bei q2 = -cos2k: ", N[1/3 + 1/(6 ((18005/10^7 + 1)/2)), 10], "; Abstand in sigma: ", N[(1/3 + 1/(6 ((18005/10^7 + 1)/2)) - K0)/dK, 6]];
Print["K fuer q2 = -0.0018005 bei q2 = +cos2k: ", N[1/3 + 1/(6 ((-18005/10^7 + 1)/2)), 10], "; Abstand in sigma: ", N[(1/3 + 1/(6 ((-18005/10^7 + 1)/2)) - K0)/dK, 6]];
