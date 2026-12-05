(* k682b (H452): unabhaengige Gegenprobe in Wolfram Language, exakt. Ausgabe: k682b_out.txt
   Teil (1) Definitionen (in jedem Aufruf des zustandslosen Kernels vorangestellt; ausgefuehrt in drei Aufrufen unter 60 s: (A) Teil 1+2, (B1) Teil 1 ohne G2/Lm/Rm/cf/formS + Teil 3, (B2) nur pr + Teil 4), Teil (2) = A: Rest^2(delta), lam(delta) symbolisch, Nullstellen in [0, 2 Pi) exakt (K1);
   Teil (3) = B: Phasen der Stufen Strom (K) und Strom des Stroms (K2) symbolisch in allgemeinen Feldphasen a, b, c; Steigungen; exakte Tabelle Sektor x Stufe (Brueche von Pi). *)
(* ===== (1) Definitionen ===== *)
pr[s___] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
ee[i_] := UnitVector[16, i + 1];
p[x_, y_] := mulg[x, y];
com[a_, b_] := p[a, b] - p[b, a];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
crs[a_, b_] := (p[a, b] - p[b, a])/2;
nprime[tr_] := Table[Module[{d = crs[tr[[Mod[k + 1, 3] + 1]], tr[[Mod[k + 2, 3] + 1]]]}, d/Norm[d]], {k, 0, 2}];
Lm = Transpose[Table[p[ee[8], ee[i]], {i, 0, 15}]]; Rm = Transpose[Table[p[ee[i], ee[8]], {i, 0, 15}]];
G2 = 2 (-1/2 Lm - Rm);
cf = {{0, 1} -> {0, 0, 1}, {0, 2} -> {0, -1, 0}, {1, 0} -> {0, 0, -1}, {1, 2} -> {1, 0, 0}, {2, 0} -> {0, 1, 0}, {2, 1} -> {-1, 0, 0}};
fieldY[W_] := {(1/2) com[W[[1]], W[[2]]], (1/2) com[W[[2]], W[[3]]], (1/2) com[W[[1]], W[[3]]]};
lsrs[Y_] := Module[{Ls, Rs}, Ls = Table[com[Y[[r[[1, 1]] + 1]], Y[[r[[1, 2]] + 1]]], {r, cf}];
   Rs = Table[Sum[r[[2, g + 1]] (G2 . Y[[g + 1]]), {g, 0, 2}], {r, cf}]; {Ls, Rs}];
formS[Y_] := Module[{Ls, Rs, lam, rest}, {Ls, Rs} = lsrs[Y]; lam = Simplify[TrigReduce[Total[Flatten[Ls*Rs]]]/Total[Flatten[Rs*Rs]]];
   rest = Simplify[TrigReduce[Total[Flatten[(Ls - lam Rs)^2]]]/Total[Flatten[Ls^2]]]; {lam, rest}];
tN = {ee[1], ee[2], ee[4]}; tG = {ee[1], ee[2], ee[3]};
Wf[d_, tr_] := Table[uu[2 Pi k/3 - d, tr[[k + 1]]], {k, 0, 2}];
(* ===== (2) A ===== *)
pr["=== k682b A: Pruefgleichung Y = 1/2 [W_a, W_b], symbolisch in delta (g, j = 0, +G) ==="];
Do[Module[{res = formS[fieldY[Wf[d, tr[[2]]]]], zs},
  pr["  ", tr[[1]], ": lam = ", res[[1]], "; Rest^2 = ", res[[2]]];
  zs = Sort[DeleteDuplicates[d /. Solve[Cos[6 d] == 0 && 0 <= d < 2 Pi, d]]];
  pr["  Nullstellen von Rest^2 in [0, 2 Pi): ", zs];
  pr["  Anzahl ", Length[zs], "; gleich Pi/12 + (Pi/6) n, n = 0..11: ", zs === Table[Pi/12 + n Pi/6, {n, 0, 11}]];
  pr["  lam an den Nullstellen: ", Union[Simplify[res[[1]] /. d -> #] & /@ zs]]], {tr, {{"N (e1,e2,e4)", tN}, {"Gerade (e1,e2,e3)", tG}}}];
pr["  Ausserhalb (Beispiele): Rest^2 bei Pi/24 = ", Simplify[Cos[6 Pi/24]^2], ", bei Pi/6 = ", Cos[6 Pi/6]^2, ", bei Pi/48 = ", Simplify[Cos[6 Pi/48]^2]];
(* ===== (3) B ===== *)
pr["=== k682b B1: Strom K_k = 1/2 [W_k+1, W_k+2] (Stufe 1) und Strom des Stroms K2_k = 1/2 [K_k+1, K_k+2] (Stufe 2), allgemeine Phasen, Richtungen N ==="];
n1 = nprime[tN]; n2 = nprime[n1];
Wg = {uu[a, tN[[1]]], uu[b, tN[[2]]], uu[c, tN[[3]]]};
K1 = Table[(1/2) com[Wg[[Mod[k + 1, 3] + 1]], Wg[[Mod[k + 2, 3] + 1]]], {k, 0, 2}];
cs[Y_, d_] := {Simplify[TrigReduce[Y[[;; 8]] . d[[;; 8]]]], Simplify[TrigReduce[Y[[9 ;;]] . d[[;; 8]]]], Simplify[Norm[Y - Join[(Y[[;; 8]] . d[[;; 8]]) d[[;; 8]], (Y[[9 ;;]] . d[[;; 8]]) d[[;; 8]]]]]};
Do[pr["  Stufe 1, k = ", k, ": (Re, Im, Rest) entlang n'_k = ", cs[K1[[k + 1]], n1[[k + 1]]]], {k, 0, 2}];
pr["  => Phase p1_k = -(Summe der beiden anderen Feldphasen), Betrag 1, Rest 0."];
Kg = {uu[-(b + c), n1[[1]]], uu[-(a + c), n1[[2]]], uu[-(a + b), n1[[3]]]};
K2 = Table[(1/2) com[Kg[[Mod[k + 1, 3] + 1]], Kg[[Mod[k + 2, 3] + 1]]], {k, 0, 2}];
Do[pr["  Stufe 2, k = ", k, ": (Re, Im, Rest) entlang n''_k = ", cs[K2[[k + 1]], n2[[k + 1]]]], {k, 0, 2}];
pr["  => Phase p2_k = -(Summe der beiden Stufe-1-Phasen); mit a = -d, b = 2 Pi/3 - d, c = 4 Pi/3 - d (k = 0):"];
pr["     p1_0 = ", Simplify[-(b + c) /. {b -> 2 Pi/3 - d, c -> 4 Pi/3 - d}], "; p1_1 = ", Simplify[-(a + c) /. {a -> -d, c -> 4 Pi/3 - d}], "; p1_2 = ", Simplify[-(a + b) /. {a -> -d, b -> 2 Pi/3 - d}]];
pr["     p2_0 = ", Simplify[(b + c + a + c) /. {a -> -d, b -> 2 Pi/3 - d, c -> 4 Pi/3 - d} /. d -> d], " (mod 2 Pi: Steigung -4 bei -(p1_1 + p1_2) = (a+c) + (a+b))"];
(* ===== (4) exakte Tabelle ===== *)
pr["=== k682b B2: exakte Tabelle Sektor x Stufe l (Steigung |a_l| = 2^l; Phase |a_l| delta = +-tau mod 2 Pi/3 (Klasse) bzw. mod 2 Pi (streng); delta in [0, 2 Pi); Pruefgleichung 12 delta = ungerade) ==="];
tau = <|"Im" -> 1/12, "Re" -> 1/6|>;
PGs = Table[(2 n + 1)/12, {n, 0, 11}];
solv[l_, t_, mod_, sgs_] := Select[Table[m/768, {m, 0, 1535}], Function[r, AnyTrue[sgs, IntegerQ[(2^l r - # t)/mod] &]]];
Do[Do[Module[{S = solv[l, tau[sec], 2/3, {1, -1}], Sp, Sk, Sm},
   Sp = Intersection[S, PGs]; Sk = DeleteDuplicates[Mod[Sp, 1/(3 2^(l - 1))]];
   pr["  ", sec, " l=", l, " (Klasse, +-): Phase allein ", Length[S], " Loesungen; mit Pruefgleichung ", Length[Sp], " Loesungen, ", Length[Sk], " Klassen mod Periode (Pi/", 3 2^(l - 1), "): delta/Pi = ", Sp]], {l, 0, 4}], {sec, {"Im", "Re"}}];
pr["  Nur Vorzeichen +: "];
Do[Do[Module[{S = solv[l, tau[sec], 2/3, {1}], Sp},
   Sp = Intersection[S, PGs];
   pr["  ", sec, " l=", l, " (Klasse, +): ", Length[Sp], " Loesungen, ", Length[DeleteDuplicates[Mod[Sp, 1/(3 2^(l - 1))]]], " Klassen; delta/Pi = ", Sp]], {l, 0, 4}], {sec, {"Im", "Re"}}];
Do[Do[Module[{S = solv[l, tau[sec], 2, {1}], Sp},
   Sp = Intersection[S, PGs];
   pr["  ", sec, " l=", l, " (streng, +): ", Length[Sp], " Loesungen; delta/Pi = ", Sp]], {l, 0, 4}], {sec, {"Im", "Re"}}];
