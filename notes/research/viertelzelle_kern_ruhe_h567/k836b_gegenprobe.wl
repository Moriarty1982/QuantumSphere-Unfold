(* k836b - Gegenprobe zu k836 (H567), Wolfram Language, unabhaengig geschrieben *)
$Assumptions = {th, q, ch} \[Element] Reals;
ii = {{0, 1}, {-1, 0}}; jj = {{1, 0}, {0, -1}}; kk = jj . ii; id = IdentityMatrix[2];
d[t_] := Cos[t/2] id - Sin[t/2] ii;
u[t_, s_] := s ii + Cos[t] jj + Sin[t] kk;
nn[c_] := Cos[c] jj + Sin[c] kk;
v[q_, c_] := Cos[q] id + Sin[q] nn[c];
Print["kk = ", kk, "  Ad_d(t) j = ", FullSimplify[d[t] . jj . Inverse[d[t]] /. t -> th]];
Print["a0: u^2=0: ", FullSimplify[u[th, 1] . u[th, 1]], " ", FullSimplify[u[th, -1] . u[th, -1]],
  "; d(2pi)=", d[2 Pi], "; d(pi)^2=", d[Pi] . d[Pi]];
(* a1: F und Nullstellen fuer mehrere chi per Reduce *)
Do[
  F = FullSimplify[Total[Flatten[u[th, s] . v[q, ch]]^2]];
  Print["a1 s=", s, " chi=", ch, " F=", F];
  sol = Reduce[Flatten[u[th, s] . v[q, ch]] == {0, 0, 0, 0} && 0 <= th < 2 Pi && 0 <= q < Pi, {th, q}, Reals];
  Print["   Reduce Loesungen (theta in [0,2pi), kappa in [0,pi)): ", sol],
  {s, {1, -1}}, {ch, {0, Pi/2, Pi/3}}];
Print["a1 allgemein chi: Det v = ", FullSimplify[Det[v[q, ch]]]];
(* Gitter *)
grid = Select[Tuples[{{1, -1}, Range[0, 23], Range[0, 23], Range[0, 23]}],
  Module[{s, x, t, qq}, {s, x, t, qq} = #;
    Max[Abs[N[Flatten[u[t Pi/12, s] . v[qq Pi/12, x Pi/12]], 30]]] < 10^-20] &];
Print["a1 Gitter: Anzahl Loesungen = ", Length[grid], " (erwartet 192)"];
pred = Flatten[Table[If[Mod[q, 12] == 3, {s, x, Mod[x + 6 s, 24], q}, {s, x, Mod[x - 6 s, 24], q}],
  {s, {1, -1}}, {x, 0, 23}, {q, {3, 9, 15, 21}}], 2];
Print["a1 Gitter = vorhergesagte Menge: ", Sort[grid] === Sort[pred]];
Print["a2 K = ", {1/(3 Cos[Pi/4]^2), 1/(3 Cos[3 Pi/4]^2)}];
(* a3 DW *)
Print["a3 det(cos q + I sin q n(chi)) = ", FullSimplify[Det[Cos[q] id + I Sin[q] nn[ch]]]];
gridDW = Select[Tuples[{{1, -1}, Range[0, 23], Range[0, 23], Range[0, 23]}],
  Module[{s, x, t, qq}, {s, x, t, qq} = #;
    Max[Abs[N[Flatten[u[t Pi/12, s] . (Cos[qq Pi/12] id + I Sin[qq Pi/12] nn[x Pi/12])], 30]]] < 10^-20] &];
Print["a3 Gitter DW Loesungen: ", Length[gridDW]];
Print["a4 D2: det = ", FullSimplify[Det[Cos[q] id + Sin[q] ii]]];
(* a5 *)
Print["a5 Ad_d(pi)u(t)=u(t+pi): ", FullSimplify[d[Pi] . u[th, 1] . Inverse[d[Pi]] - u[th + Pi, 1]],
  FullSimplify[d[Pi] . u[th, -1] . Inverse[d[Pi]] - u[th + Pi, -1]]];
Print["a5 Ad_d(pi) v_q = v_-q: ", FullSimplify[d[Pi] . v[q, ch] . Inverse[d[Pi]] - v[-q, ch]]];
(* b Kern-Ebene *)
Do[
  Do[
   Print["b chi=", ch, " theta=", t, ": L_d(1)=", d[t], "  L_d(n)=", FullSimplify[d[t] . nn[ch]],
     "  Ad_d(1)=", id, "  Ad_d(n)=", FullSimplify[d[t] . nn[ch] . Inverse[d[t]]]],
   {t, {Pi/2, Pi, 2 Pi, 4 Pi}}],
  {ch, {0, Pi/2}}];
Print["b Strang d(t): ", Table[Simplify[d[t]], {t, {Pi/2, Pi, 2 Pi, 4 Pi}}]];
cc = {1, 1}/Sqrt[2]; aa = {1, -1}/Sqrt[2];
CC = KroneckerProduct[cc, cc]; AA = KroneckerProduct[aa, aa];
cc2 = Flatten[CC]; aa2 = Flatten[AA]; s3 = Flatten[(KroneckerProduct[cc, aa] + KroneckerProduct[aa, cc])/Sqrt[2]];
bas = {cc2, aa2, s3};
Do[Y = KroneckerProduct[d[t], d[t]];
  M = Simplify[Table[bas[[a]] . Y . bas[[b]], {a, 3}, {b, 3}]];
  inv = Simplify[Y . Transpose[bas] - Transpose[bas] . M] === ConstantArray[0, {4, 3}];
  inv2 = Simplify[Y . Transpose[bas][[All, 1 ;; 2]] - Transpose[bas][[All, 1 ;; 2]] . M[[1 ;; 2, 1 ;; 2]]] === ConstantArray[0, {4, 2}];
  Print["b Paar t=", t, " Sym2-Matrix=", M, " Sym2 invariant=", inv, " span{CC,AA} invariant=", inv2],
  {t, {Pi/2, Pi, 2 Pi, 4 Pi}}];
(* c *)
tau = -2 ArcTan[3/Sqrt[2]];
Print["c cos tau0 = ", FullSimplify[Cos[tau]], "  sin tau0 = ", FullSimplify[Sin[tau]]];
Do[Print["c chi=", ch, " m=", m, " cos(m tau0 - chi) = ", FullSimplify[Cos[m tau - ch]], " = ", N[Cos[m tau - ch], 20],
  "  exakt null: ", FullSimplify[Cos[m tau - ch]] === 0], {ch, {0, Pi/2}}, {m, 1, 4}];
Do[Print["c chi=", ch, " min Abstand m=1..28: ",
  First@SortBy[Table[{N[Min[Abs[Mod[m tau/(2 Pi) - #, 1, -1/2]] & /@ {ch/(2 Pi) + 1/4, ch/(2 Pi) - 1/4}], 15], m}, {m, 28}], First]], {ch, {0, Pi/2}}];
