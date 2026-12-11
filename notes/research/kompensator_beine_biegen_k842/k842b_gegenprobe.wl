(* k842b Gegenprobe (Wolfram, exakt): Bieger K, Kernachse, Feld-Stellungen, Biegung *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mr[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]]; Join[mr[a, c] - mr[cj[d], b], mr[d, a] + mr[b, cj[c]]]]];
e = IdentityMatrix[16];
L8 = Transpose[Table[mr[e[[9]], e[[k]]], {k, 16}]]; R8 = Transpose[Table[mr[e[[k]], e[[9]]], {k, 16}]];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; JB = L8 . C16; G = -L8/2 - R8; K = (L8 + R8)/2;
di = Complement[Range[16], {1, 9}];
Print["K auf Richtungen = 0: ", K[[di, di]] == ConstantArray[0, {14, 14}], " ; K im Kern = ", K[[{1, 9}, {1, 9}]], " ; [K,G]=0: ", K . G == G . K];
U = MatrixExp[t G + s K]; Jts = FullSimplify[U . JB . Transpose[U]];
blk = FullSimplify[Jts[[{1, 9}, {1, 9}]]]; ax[tt_, ss_] := Pi/4 - 3 tt/2 + ss;
Print["Kernblock = Spiegelung mit Achse 45 Grad - 3t/2 + s: ", FullSimplify[blk == {{Cos[2 ax[t, s]], Sin[2 ax[t, s]]}, {Sin[2 ax[t, s]], -Cos[2 ax[t, s]]}}]];
Print["Richtungsblock haengt nicht von s ab: ", FullSimplify[D[Jts[[di, di]], s]] == ConstantArray[0, {14, 14}]];
u[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
F[k_] := u[2 Pi k/3 - d, e[[{2, 3, 5}[[k + 1]]]]];
tk[k_] := 2 d + 3 Pi/2 - 4 Pi k/3;
Print["Feld k einseitig geschlossen bei t_k = 2 delta + 270 Grad - 240 Grad k, Rest: ", Table[Union[FullSimplify[(Jts /. {t -> tk[k], s -> 0}) . F[k] - F[k]]], {k, 0, 2}]];
Print["Kernachse der Feld-Beine (mod Pi): ", Table[FullSimplify[Mod[ax[tk[k], 0] + 3 d, Pi]], {k, 0, 2}], " + (-3 d)"];
Print["Biegung s_k = 3 d - k Pi/3 legt die Achsen auf (mod Pi): ", Table[FullSimplify[Mod[ax[tk[k], 3 d - k Pi/3], Pi]], {k, 0, 2}]];
