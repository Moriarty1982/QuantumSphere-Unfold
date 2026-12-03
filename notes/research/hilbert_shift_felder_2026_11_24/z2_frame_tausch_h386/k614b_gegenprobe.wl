(* k614b (Gegenprobe zu k614, Test H386): unabhaengige Wolfram-Rechnung, exakt wo moeglich. Vorab: Vorab_H386.md.
   Teile A1, A3, B1, B2, B3 (kleiner Stichprobenlauf). Sedenionen: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)). Ausgabe: k614b_out.txt (Print-Zeilen in Reihenfolge) *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]]; Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
n = 16; id = IdentityMatrix[n];
lop[x_] := Transpose[Table[mul[x, UnitVector[n, j]], {j, n}]];
rop[x_] := Transpose[Table[mul[UnitVector[n, j], x], {j, n}]];
L8 = lop[UnitVector[n, 9]]; R8 = rop[UnitVector[n, 9]];
G = -L8/2 - R8; Jm = Inverse[L8].R8;
CC = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
KK = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]];
kb = {1, 9}; dr = Complement[Range[16], kb];
JB = L8.CC; J63a = L8.KK; J63b = R8.KK;
blk[M_, s_] := M[[s, s]];
Print["=== A1 ==="];
Print["L8^2 = -1: ", L8.L8 == -id, "; [L8,R8] = 0: ", L8.R8 == R8.L8, "; G|Kern = ", blk[G, kb], "; J|Kern = ", blk[Jm, kb]];
Do[Print[nm[[1]], ": Kernblock ", blk[nm[[2]], kb], ", Eigenwerte ", Eigenvalues[blk[nm[[2]], kb]], ", Eigenvektor(+1) ", Eigenvectors[blk[nm[[2]], kb]][[1]], "; J^2 = 1 auf S: ", Simplify[nm[[2]].nm[[2]]] == id, "; Kern invariant: ", nm[[2]][[dr, kb]] == ConstantArray[0, {14, 2}]],
  {nm, {{"JB = L8.C", JB}, {"J63a = L8.K", J63a}, {"J63b = R8.K", J63b}}}];
Print["Kernbloecke gleich (JB, J63a, J63b): ", blk[JB, kb] == blk[J63a, kb] == blk[J63b, kb]];
Print["J63a - JB: Spalten ungleich Null bei Basisvektor e_i, i = ", Select[Range[0, 15], (Norm[N[(J63a - JB)[[All, # + 1]]]] > 0) &], "; J63b - JB: ", Select[Range[0, 15], (Norm[N[(J63b - JB)[[All, # + 1]]]] > 0) &]];
(* oktonionische Lesart U = e_i: Block auf {1, e_i} *)
Print["Oktonionische Lesart L_i.K auf span{1,e_i}, i = 1, 7: ", Table[lop[UnitVector[n, i + 1]].KK[[{1, i + 1}, {1, i + 1}]] // MatrixForm // ToString, {i, {1, 7}}], "; Block ", Table[(lop[UnitVector[n, i + 1]].KK)[[{1, i + 1}, {1, i + 1}]], {i, {1, 7}}]];
Print["Antilinearitaet auf S (i := L8): {JB, L8} = 0: ", JB.L8 + L8.JB == 0*id, "; {J63a, L8} = 0: ", J63a.L8 + L8.J63a == 0*id];
Print["=== A3 ==="];
Clear[a, b, c, m0, m1, c31, c13, t];
V[t_] := 1/2 m0 Cos[t]^2 + 1/2 m1 Sin[t]^2 + a Cos[t]^4 + b Cos[t]^2 Sin[t]^2 + c Sin[t]^4 + c31 Cos[t]^3 Sin[t] + c13 Cos[t] Sin[t]^3;
Print["V'(pi/4) = ", Factor[Simplify[D[V[t], t] /. t -> Pi/4]], "; V''(pi/4) = ", Factor[Simplify[D[V[t], {t, 2}] /. t -> Pi/4]]];
Print["J-symmetrisch (m1 = m0, c = a, c13 = c31): V' = ", Simplify[D[V[t], t] /. t -> Pi/4 /. {m1 -> m0, c -> a, c13 -> c31}], "; V'' = ", Factor[Simplify[D[V[t], {t, 2}] /. t -> Pi/4 /. {m1 -> m0, c -> a, c13 -> c31}]], "; V''(0) bei c31 = 0: ", Factor[Simplify[D[V[t], {t, 2}] /. t -> 0 /. {m1 -> m0, c -> a, c13 -> 0, c31 -> 0}]]];
Print["=== B1 ==="];
tst[M_, s_] := Module[{P = IdentityMatrix[16][[All, s]], Mi = Inverse[M]}, {Simplify[Transpose[P].M.G.Mi.P - Transpose[P].G.P] == 0*Transpose[P].G.P, Simplify[Transpose[P].M.G.Mi.P + Transpose[P].G.P] == 0*Transpose[P].G.P}];
Do[Print[nm[[1]], " (Kern, Richtungen, ganz S): {J G J^-1 = +G, J G J^-1 = -G} = ", tst[nm[[2]], kb], ", ", tst[nm[[2]], dr], ", ", tst[nm[[2]], Range[16]]],
  {nm, {{"JB = L8.C", JB}, {"J63a = L8.K", J63a}, {"J63b = R8.K", J63b}, {"R8.C", R8.CC}}}];
Print["Kern symbolisch: JB.G.JB = ", Simplify[blk[JB.G.Inverse[JB], kb]], " = -G|Kern = ", -blk[G, kb]];
Print["JB S(t) JB^-1 = S(-t) (t = 7/10, exakt Reihenkontrolle numerisch, Rest): ", Norm[N[JB.MatrixExp[7/10 G].Inverse[JB] - MatrixExp[-7/10 G], 20]]];
(* D_theta: J_B L(u_th(e_i)) J_B^-1 = -L(u_(-th)(e_i)) ? *)
Lu[th_, i_] := Cos[th] lop[UnitVector[n, i + 1]] + Sin[th] lop[UnitVector[n, 9 + i]];
Print["J_B L(u_th(e_i)) J_B^-1 + L(u_(-th)(e_i)) = 0 fuer i = 1..7, th symbolisch: ", AllTrue[Range[1, 7], Simplify[JB.Lu[th, #].Inverse[JB] + Lu[-th, #]] == 0*id &]];
Print["J63a analog (J L(u_th) J^-1 + L(u_-th) = 0 fuer alle i = 1..7?): ", AllTrue[Range[1, 7], (Simplify[J63a.Lu[th, #].Inverse[J63a] + Lu[-th, #]] === ConstantArray[0, {16, 16}]) &]];
Print["=== B2 ==="];
z = {phi, chi};
Ck = {{1, 0}, {0, -1}}; L8k = blk[L8, kb]; Gk = blk[G, kb]; JBk = blk[JB, kb]; Jk = blk[Jm, kb];
q[M_] := Expand[z.M.z];
invs = {{"|z|^4", Expand[(phi^2 + chi^2)^2]}, {"<z,G^2 z>^2", Expand[q[Gk.Gk]^2]}, {"<z,Cz>^2", Expand[q[Ck]^2]}, {"<z,JB z>^2", Expand[q[JBk]^2]},
  {"(3/2 (phi^2-chi^2))^2 [R_KD]", Expand[(3/2 (phi^2 - chi^2))^2]}, {"<z,J z>^2", Expand[q[Jk]^2]}, {"<z,L8 z>^2", Expand[q[L8k]^2]}, {"|z|^2<z,JB z>", Expand[(phi^2 + chi^2) q[JBk]]}};
Do[Module[{Q = inv[[2]], Qt, cf, v2}, cf = {Coefficient[Q, phi, 4], Coefficient[Coefficient[Q, phi, 3], chi, 1], Coefficient[Coefficient[Q, phi, 2], chi, 2], Coefficient[Coefficient[Q, phi, 1], chi, 3], Coefficient[Q, chi, 4]};
  Qt = Q /. {phi -> Cos[t], chi -> Sin[t]}; v2 = Simplify[D[Qt, {t, 2}] /. t -> Pi/4];
  Print[inv[[1]], ": (c40,c31,c22,c13,c04) = ", cf, "; V'(pi/4) = ", Simplify[D[Qt, t] /. t -> Pi/4], "; V''(pi/4) = ", v2, "; 2a - b = ", 2 cf[[1]] - cf[[3]]]], {inv, invs}];
Print["alpha |z|^4 + beta <z,Cz>^2: 2a - b = ", Simplify[2 Coefficient[Expand[al (phi^2 + chi^2)^2 + be q[Ck]^2], phi, 4] - Coefficient[Coefficient[Expand[al (phi^2 + chi^2)^2 + be q[Ck]^2], phi, 2], chi, 2]], "; <z,JB z>^2 == |z|^4 - <z,Cz>^2: ", Expand[q[JBk]^2 - ((phi^2 + chi^2)^2 - q[Ck]^2)] == 0];
Print["=== B3 ==="];
Print["JB = L8.C auf S: Eigenwerte (+1, -1) Zahl: ", Count[Eigenvalues[JB], 1], ", ", Count[Eigenvalues[JB], -1], "; Kern: ", Eigenvalues[blk[JB, kb]], "; Richtungen +1 / -1: ", Count[Eigenvalues[blk[JB, dr]], 1], ", ", Count[Eigenvalues[blk[JB, dr]], -1]];
betaF[nA_, nB_] := Module[{x, y, A, B, V, H, rhs, cs, sol},
  x = Array[xx, nA]; y = Array[yy, nB]; A = x.x; B = y.y; V = lA A^2 + ka A B + lB B^2;
  H = D[V, {Join[x, y], 2}]; rhs = Expand[1/2 Tr[H.H]];
  cs = CoefficientRules[rhs, Join[x, y]]; (* Zuordnung ueber Auswertung an Testpunkten *)
  {Coefficient[rhs /. Thread[Join[x, y] -> Join[{p}, ConstantArray[0, nA - 1], ConstantArray[0, nB]]], p, 4],
   Coefficient[rhs /. Thread[Join[x, y] -> Join[{p}, ConstantArray[0, nA - 1], {p}, ConstantArray[0, nB - 1]]], p, 4] - Coefficient[rhs /. Thread[Join[x, y] -> Join[{p}, ConstantArray[0, nA - 1], ConstantArray[0, nB]]], p, 4] - Coefficient[rhs /. Thread[Join[x, y] -> Join[ConstantArray[0, nA], {p}, ConstantArray[0, nB - 1]]], p, 4],
   Coefficient[rhs /. Thread[Join[x, y] -> Join[ConstantArray[0, nA], {p}, ConstantArray[0, nB - 1]]], p, 4]}];
Do[Print["beta(", nm[[1]], ",", nm[[2]], ") = ", Factor /@ betaF[nm[[1]], nm[[2]]]], {nm, {{1, 1}, {1, 2}, {1, 7}}}];
flowK[nA_, nB_, l0_, r0_] := Module[{bt = betaF[nA, nB], sol, tend, ya, yk, yb, ev},
  sol = Quiet@NDSolve[{la'[s] == -(bt[[1]] /. {lA -> la[s], ka -> ke[s], lB -> lb[s]}), ke'[s] == -(bt[[2]] /. {lA -> la[s], ka -> ke[s], lB -> lb[s]}), lb'[s] == -(bt[[3]] /. {lA -> la[s], ka -> ke[s], lB -> lb[s]}),
     la[0] == l0, ke[0] == r0 l0, lb[0] == l0, WhenEvent[ke[s] + 2 Sqrt[Max[la[s] lb[s], 0]] <= 0, "StopIntegration"], WhenEvent[la[s] <= 0, "StopIntegration"], WhenEvent[lb[s] <= 0, "StopIntegration"]},
    {la, ke, lb}, {s, 0, 10000}, MaxSteps -> Infinity, AccuracyGoal -> 12, PrecisionGoal -> 10];
  tend = ((la /. sol[[1]])["Domain"])[[1, 2]]; {ya, yk, yb} = {(la /. sol[[1]])[tend], (ke /. sol[[1]])[tend], (lb /. sol[[1]])[tend]};
  {tend, (1 + Sqrt[ya/yb])/3, ya, yk, yb}];
Do[Module[{res = {}},
  Do[AppendTo[res, flowK[nm[[1]], nm[[2]], l0, r0]], {l0, {1/10, 3/10, 1/2}}, {r0, {-1/2, -1, -3/2}}];
  Print["Stichprobe (", nm[[1]], ",", nm[[2]], ") 9 Starts auf der Tausch-Linie: K = ", N[res[[All, 2]], 8], "; Endzeit tau: ", N[res[[All, 1]], 4]]; ], {nm, {{1, 1}, {1, 2}, {1, 7}}}];
Print["FERTIG"];
