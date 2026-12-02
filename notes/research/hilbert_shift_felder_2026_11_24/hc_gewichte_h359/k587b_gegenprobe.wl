(* k587b: Gegenprobe zu k587 (Test H359), Wolfram Language, exakt/symbolisch. *)
out = {}; pr[x__] := AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {x}]];
w = (Tanh[eta] - Tanh[eta - mu])/(Tanh[eta + mu] - Tanh[eta - mu]);
pr["A1: w - (1 + tanh(mu) tanh(eta))/2 = ", FullSimplify[TrigToExp[w - (1 + Tanh[mu] Tanh[eta])/2]]];
np = nA Exp[2 k] + nB Exp[-2 k]; nm = nA Exp[-2 k] + nB Exp[2 k];
pr["A2: Norm-Anteil - (1 + m z)/2 = ", FullSimplify[np/(np + nm) - (1 + Tanh[2 k] (nA - nB)/(nA + nB))/2]];
sc = Solve[{cp Exp[2 k] + cm Exp[-2 k] == 1, cp Exp[-2 k] + cm Exp[2 k] == 1}, {cp, cm}];
pr["A3: c+^2, c-^2 = ", FullSimplify[{cp, cm} /. sc[[1]]], " ; minus 1/(2 cosh 2k): ", FullSimplify[TrigToExp[({cp, cm} /. sc[[1]]) - 1/(2 Cosh[2 k])]]];
pr["A4: Determinante der Norm-Gleichungen = ", FullSimplify[Exp[4 k] - Exp[-4 k]], " (null nur bei k = 0)"];
ws = Cosh[s (eta + mu)]/(2 Cosh[s eta] Cosh[s mu]);
drift = ws Tanh[eta + mu] + (1 - ws) Tanh[eta - mu] - Tanh[eta];
pr["A5: Drift des Stroms fuer die Familie s bei s = 1: ", FullSimplify[TrigToExp[drift /. s -> 1]], " ; bei s = 0, eta = 0.3, mu = 0.6: ", N[drift /. {s -> 0, eta -> 0.3, mu -> 0.6}], " ; bei s = 2: ", N[drift /. {s -> 2, eta -> 0.3, mu -> 0.6}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]]; Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1];
L8 = Transpose[Table[mul[e[8], e[k]], {k, 0, 15}]]; R8 = Transpose[Table[mul[e[k], e[8]], {k, 0, 15}]];
G = -L8/2 - R8; A8 = L8 . G;
pr["B0: L8^2 = -1: ", L8 . L8 == -IdentityMatrix[16], " ; [L8, R8] = 0: ", L8 . R8 == R8 . L8, " ; A8 diagonal: ", Diagonal[A8], " ", A8 == DiagonalMatrix[Diagonal[A8]]];
vars = Array[mm, {16, 16}]; eqs = Flatten[L8 . vars + vars . L8];
ns = NullSpace[Normal[CoefficientArrays[eqs, Flatten[vars]][[2]]]];
pr["B1: Dimension der M mit L8 M + M L8 = 0: ", Length[ns]];
mats = Partition[#, 16] & /@ ns;
pr["B2: Rang der symmetrischen Teile: ", MatrixRank[Flatten /@ ((# + Transpose[#])/2 & /@ mats)], " ; der antisymmetrischen: ", MatrixRank[Flatten /@ ((# - Transpose[#])/2 & /@ mats)]];
comm = NullSpace[Transpose[Flatten[# . G - G . #] & /@ mats]];
pr["B3: Dimension der M im Raum, die mit G vertauschen: ", Length[comm]];
pr["C1: Eigenwerte von 2 cosh(2 c sigma A8) (A8 diagonal): ", Union[FullSimplify[2 Cosh[2 cs Diagonal[A8]]]]];
StringRiffle[out, "\n"] <> "\nMeldungen: " <> ToString[$MessageList]
