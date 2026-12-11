(* H576 (k849b): Gegenprobe in Wolfram Language. Formen der Kernwoerter der Lage (N) mit freien Phasen; exakter Kernwinkel eines Beispiels. *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mr[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mr[a, c] - mr[cj[d], b], mr[d, a] + mr[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1];
u[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
dirs = {e[1], e[2], e[4]};
flds[al_] := Table[u[al[[k]], dirs[[k]]], {k, 3}];
left[l_] := Fold[mr[#1, #2] &, First[l], Rest[l]];
right[l_] := Fold[mr[#2, #1] &, Last[l], Reverse[Most[l]]];
(* 1. exakt, symbolisch: Wort 012012 linksgenormt *)
al = {a0, a1, a2}; F = flds[al];
w = Simplify[left[F[[{1, 2, 3, 1, 2, 3}]]]];
Print["Wort 012012 (links): Richtungsanteile null: ", Simplify[Delete[w, {{1}, {9}}]] === ConstantArray[0, 14],
  " ; Kern = ", FullSimplify[{w[[1]], w[[9]]}],
  " ; tan(Winkel) - tan(2(a2 - a0)) = ", FullSimplify[w[[9]]/w[[1]] - Tan[2 (a2 - a0)]]];
(* 2. Zaehlung der Formen, Grad 2, 4, 6, links- und rechtsgenormt, ein Phasensatz mit 40 Stellen *)
SeedRandom[576]; an = RandomReal[{0, 2 Pi}, 3, WorkingPrecision -> 40]; Fn = flds[an];
forms = Join[{{0, 0, 0}}, Flatten[Table[If[a != b, 2 (UnitVector[3, a] - UnitVector[3, b]), Nothing], {a, 3}, {b, 3}], 1], {{2, 2, 2}, {-2, -2, -2}}];
cls[wd_] := Module[{k2 = wd[[1]]^2 + wd[[9]]^2, n2 = wd . wd, ang, hit},
   If[n2 < 10^-30 || k2/n2 < 1 - 10^-20, Return["-"]];
   ang = ArcTan[wd[[1]], wd[[9]]];
   hit = Select[forms, Abs[Mod[ang - # . an + Pi/2, Pi] - Pi/2] < 10^-20 &];
   If[hit === {}, "keine Form", First[hit]]];
res = Flatten[Table[With[{l = Fn[[idx]]}, {cls[left[l]], cls[right[l]]}], {n, {2, 4, 6}}, {idx, Tuples[Range[3], n]}], 2];
Print["Formen (Grad 2, 4, 6; links-/rechtsgenormt): ", KeySort[Counts[DeleteCases[res, "-"]]]];
(* 3. Marken am symmetrischen Punkt *)
sym[d_] := Table[2 Pi (k - 1)/3 - d, {k, 3}];
Print["Marken (Grad) am Baum und allgemein in delta: ", Table[f -> Mod[Simplify[f . sym[dl]]*180/Pi, 180], {f, Rest[forms]}]];
