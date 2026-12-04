(* k660b (H430): unabhaengige Gegenprobe in Wolfram Language, exakt, kanonischer Fall (e1, e2, e4), c > 0, delta_R = Pi/12 (=15 Grad).
   T1: g, psi, tau, Kopien-Massen, Spektrum, Elektron auf F, Phase d (g-Form) und delta* (tau-Form); T2: Uebersetzung in die Matrix Cmat(1, d) von k525.
   Ausgabe: k660b_out.txt (Print-Ausgaben des Wolfram-Dienstes). *)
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
dR = Pi/12;
U = Table[uu[2 Pi k/3 - dR, tN[[k + 1]]], {k, 0, 2}];
pr["=== k660b Gegenprobe (Wolfram): T1, T2 exakt, kanonisch (e1,e2,e4) ==="];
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
pr["tau^k U_0 - U_k (k=1,2), exakt: ", Simplify[TrigReduce[{tau . U[[1]] - U[[2]], tau . tau . U[[1]] - U[[3]]}]] == ConstantArray[0, {2, 16}], "; imat auf Richtungen = rot[Pi/2]: ", imat . uu[0, ee[1]] == uu[Pi/2, ee[1]]];
(* Kopien-Phasen und Massen *)
pr["H325-Ablesung der Kopie 0 bezueglich I: ArcTan[U0.u(0,n0), U0.(I u(0,n0))] = ", FullSimplify[ArcTan[U[[1]] . uu[0, tN[[1]]], U[[1]] . (imat . uu[0, tN[[1]]])]], " (=-Pi/12, Vorzeichen -1)"];
amp = Table[FullSimplify[1 + Sqrt[2] Cos[2 Pi k/3 - dR]], {k, 0, 2}];
pr["Kopien-Massen amp_k = 1 + Sqrt2 Cos(2Pi k/3 - Pi/12), k = 0,1,2: ", amp, " = ", N[amp, 8]];
(* Massen-Operatoren auf dem Spann (n_k, I n_k) *)
B6 = Transpose[Flatten[Table[{n, Join[ConstantArray[0, 8], n[[;; 8]]]}, {n, tN}], 1]];
cop[X_, dd_] := Module[{A = rot[dd] . X}, IdentityMatrix[16] + (A + Transpose[A])/Sqrt[2]];
M6g[dd_] := Simplify[Transpose[B6] . cop[g, dd] . B6];
pr["Spann invariant unter C_g(d): ", Simplify[cop[g, dd] . B6 - B6 . M6g[dd]] == ConstantArray[0, {16, 6}]];
pr["Charakteristisches Polynom von C_g(d) auf dem Spann minus Produkt (x - 1 - Sqrt2 Cos[d + 2Pi b/3])^2: ", Simplify[TrigReduce[Expand[CharacteristicPolynomial[M6g[dd], x] - Product[(x - 1 - Sqrt[2] Cos[dd + 2 Pi b/3])^2, {b, 0, 2}]]]]];
(* Elektron auf F: F = (e1+e2+e4)/Sqrt3, Eigenwert 1 + Sqrt2 Cos d *)
F = (tN[[1]] + tN[[2]] + tN[[3]])/Sqrt[3];
pr["g F = F: ", g . F == F, "; C_g(d) F = (1 + Sqrt2 Cos d) F: ", Simplify[cop[g, dd] . F - (1 + Sqrt[2] Cos[dd]) F] == ConstantArray[0, 16]];
sol = Union[Mod[#, 2 Pi] & /@ (dd /. Solve[1 + Sqrt[2] Cos[dd] == amp[[3]] && 0 <= dd < 2 Pi, dd])];
pr["Elektron-Kopie (leichteste, k = 2): amp_2 = ", amp[[3]], "; Loesungen von 1 + Sqrt2 Cos d = amp_2 in [0, 2Pi): d = ", sol, " = ", sol 180/Pi, " Grad"];
spekOK[dd_] := Simplify[TrigReduce[Expand[Product[(x - (1 + Sqrt[2] Cos[dd + 2 Pi b/3])), {b, 0, 2}] - Product[(x - amp[[k]]), {k, 1, 3}]]]] == 0;
pr["Spektrum von C_g(d) = Kopien-Massen fuer d = 3Pi/4: ", spekOK[3 Pi/4], "; d = 5Pi/4: ", spekOK[5 Pi/4], "; zur Kontrolle d = Pi/12: ", spekOK[Pi/12], ", d = -Pi/12: ", spekOK[-Pi/12], ", d = Pi/4: ", spekOK[Pi/4]];
(* S8-Vorzeichen: Ablesung -Pi/12 < 0 => Matrix delta_e in (-Pi, 0): d = 5Pi/4 = -3Pi/4 *)
dsel = 5 Pi/4;
pr["Gewaehlt (Spektrum, Elektron auf F, S8-Vorzeichen -): d = ", dsel, " = ", N[dsel 180/Pi], " Grad = -(dR + 2Pi/3) mod 2Pi: ", FullSimplify[Mod[dsel + dR + 2 Pi/3, 2 Pi]] == 0];
(* tau-Form: delta* = d - 2Pi/3 *)
dstar = dsel - 2 Pi/3;
pr["tau-Form: delta* = d - 2Pi/3 = ", dstar, " = ", N[dstar 180/Pi], " Grad; C_tau(delta*) = C_g(d) exakt: ", Simplify[TrigReduce[cop[tau, dstar] - cop[g, dsel]]] == ConstantArray[0, {16, 16}],
  "; d - delta* = ", FullSimplify[dsel - dstar], "; mit taub = psibar g: delta*b = d + 2Pi/3 = ", dsel + 2 Pi/3, ", C_taub(delta*b) = C_g(d): ", Simplify[TrigReduce[cop[psib . g, dsel + 2 Pi/3] - cop[g, dsel]]] == ConstantArray[0, {16, 16}]];
pr["delta* = -dR + 2Pi/3 mod 2Pi: ", FullSimplify[Mod[dstar + dR - 2 Pi/3, 2 Pi]] == 0, "; der Kandidat delta* = +dR = Pi/12 (d = 3Pi/4 = 135 Grad) ist die andere Loesung: C_tau(Pi/12) = C_g(3Pi/4): ", Simplify[TrigReduce[cop[tau, Pi/12] - cop[g, 3 Pi/4]]] == ConstantArray[0, {16, 16}]];
(* T2: Matrix Cmat(1,d) = D Mc D mit Mc komplexe 3x3-Darstellung *)
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; dmat = DiagonalMatrix[{1, -1, 1}]; smat = {{0, 0, 1}, {1, 0, 0}, {0, 1, 0}};
cmk[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm . tm);
mc[dd_] := Module[{M6 = M6g[dd]}, Table[M6[[2 j + 1, 2 k + 1]] + I M6[[2 j + 2, 2 k + 1]], {j, 0, 2}, {k, 0, 2}]];
pr["T = D S D^-1: ", tm == dmat . smat . dmat, "; D Mc(d) D - Cmat(1,d) = 0 (exakt, symbolisch in d): ", Simplify[ExpToTrig[dmat . mc[dd] . dmat - cmk[1, dd]]] == ConstantArray[0, {3, 3}]];
pr["Matrix delta_e = d = ", dsel, " = ", N[dsel 180/Pi], " Grad (= -3Pi/4, Klasse 227,36 mit Stoerung, Datenklasse fuer s = -1); Brannen-Eigenwerte 1 + Sqrt2 Cos(d + 2Pi j/3), j = 0,1,2: ", FullSimplify[Table[1 + Sqrt[2] Cos[dsel + 2 Pi j/3], {j, 0, 2}]], " = ", N[Table[1 + Sqrt[2] Cos[dsel + 2 Pi j/3], {j, 0, 2}], 6]];
pr["Platz -> j (e, mu, tau) = (0, 2, 1); Platz -> Kopie k nach Rang (e, mu, tau) = (2, 1, 0); j - k mod 3 = ", Mod[{0, 2, 1} - {2, 1, 0}, 3]];
pr["Spiegel (c<0, dR = -Pi/12): d' = -d = ", Mod[-dsel, 2 Pi], " = ", N[Mod[-dsel, 2 Pi] 180/Pi], " Grad; Kopie-Massen 1 + Sqrt2 Cos(2Pi k/3 + Pi/12): ", Table[FullSimplify[1 + Sqrt[2] Cos[2 Pi k/3 + Pi/12]], {k, 0, 2}], "; Elektron-Kopie k = 1; Platz -> j (e,mu,tau) = ", {0, 1, 2}, " -> j - k mod 3 = ", Mod[{0, 1, 2} - {1, 2, 0}, 3]];
