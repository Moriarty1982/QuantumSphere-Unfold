(* k589b / H361: Gegenprobe in Wolfram Language (exakt): Clifford-Relationen, dim Der, Teil D. Standardmuster (alle Waende -1). *)
cj[x_] := If[Length[x] == 1, x, Join[{x[[1]]}, -Rest[x]]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
tab[n_] := Module[{dim = 2^n, e}, e = IdentityMatrix[dim]; Table[mul[e[[i]], e[[j]]], {i, dim}, {j, dim}]];
lm[t_, a_] := Transpose[t[[a]]];
Do[Module[{t = tab[n], gen}, gen = Table[lm[t, 2^i + 1], {i, 0, n - 1}];
   Print["C: n = ", n, " Antikommutatoren null: ", And @@ Flatten[Table[gen[[i]] . gen[[j]] + gen[[j]] . gen[[i]] == 0 gen[[1]], {i, n}, {j, i + 1, n}]],
    "  Quadrate -1: ", And @@ Table[gen[[i]] . gen[[i]] == -IdentityMatrix[2^n], {i, n}],
    If[n >= 3, "  Casimir der Bilinearen: " <> ToString[Union[Eigenvalues[-(1/4) (gen[[1]] . gen[[2]] . gen[[1]] . gen[[2]] + gen[[2]] . gen[[3]] . gen[[2]] . gen[[3]] + gen[[3]] . gen[[1]] . gen[[3]] . gen[[1]])]], InputForm], ""]]], {n, 2, 5}];
der[n_] := Module[{t = tab[n], dim = 2^n, dd, eqs}, dd = Array[x, {dim, dim}];
   eqs = Flatten[Table[dd . t[[i, j]] - Sum[dd[[k, i]] t[[k, j]], {k, dim}] - Sum[dd[[k, j]] t[[i, k]], {k, dim}], {i, dim}, {j, dim}]];
   dim^2 - MatrixRank[Normal[CoefficientArrays[eqs, Flatten[dd]][[2]]]]];
Print["B: dim Der(O) = ", der[3], "  dim Der(S) = ", der[4]];
bet[ks_, nk_] := Module[{gg}, gg = g0 /. FindRoot[Sum[2*2^(-g0 Sqrt[k (k + 2)/(nk (nk + 2))]), {k, ks}] == 1, {g0, 18/10}, WorkingPrecision -> 25]; {N[gg, 9], N[Sqrt[(gg - 1)/(gg + 1)], 9]}];
Print["D1: ", bet[{1, 3}, 1], "  D2: ", bet[{1, 2}, 1], "  D3: ", bet[Range[6], 1], "  D4: ", bet[{2, 4, 6}, 2]];
Print["D Vergleich k<=8,10,12: ", bet[Range[8], 1], bet[Range[10], 1], bet[Range[12], 1]];
