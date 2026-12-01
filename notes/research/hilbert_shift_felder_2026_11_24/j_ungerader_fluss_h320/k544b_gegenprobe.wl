(* k544b: Gegenprobe zu H320 (k544), Wolfram Language, exakt, eigenes Cayley-Dickson-Produkt. *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1];
L[x_] := Transpose[Table[mul[x, e[k]], {k, 0, 15}]];
L8 = L[e[8]]; id = IdentityMatrix[16];
pv = Array[p, 7]; u[th_] := Join[{0}, Cos[th] pv, {0}, Sin[th] pv];
Lu[th_] := L[u[th]];
(* J3: Kern 1 <-> e8, Richtungen w -> L8 . wbar *)
wbar = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
pd = DiagonalMatrix[Join[{0}, ConstantArray[1, 7], {0}, ConstantArray[1, 7]]];
kern = SparseArray[{{9, 1} -> 1, {1, 9} -> 1}, {16, 16}] // Normal;
J3 = kern + pd . L8 . wbar . pd;
Print["J3^2 = 1: ", J3 . J3 == id, "; orthogonal: ", Transpose[J3] . J3 == id, "; Det: ", Det[J3]];
Print["J3 L8 J3^-1 + L8 = 0: ", Simplify[J3 . L8 . Inverse[J3] + L8] == ConstantArray[0, {16, 16}]];
Print["J3 L8 L(u_th) J3^-1 - L8 L(u_-th) = 0 (allgemeines p, th): ", Simplify[J3 . L8 . Lu[th] . Inverse[J3] - L8 . Lu[-th]] == ConstantArray[0, {16, 16}]];
Print["J3 L(u_th) J3^-1 + L(u_-th) = 0 (allgemeines p, th): ", Simplify[J3 . Lu[th] . Inverse[J3] + Lu[-th]] == ConstantArray[0, {16, 16}]];
Print["Folge: J3 (a L8 + b L8 L(u_th)) J3^-1 = -a L8 + b L8 L(u_-th); Symbol a + b L(u) + c L8 -> a - b L(u_-th) - c L8"];
C16 = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]]; R8 = Transpose[Table[mul[e[k], e[8]], {k, 0, 15}]];
J1 = L8 . C16; J2 = R8 . C16; J4 = kern + pd;
basis = Join[{id, L8}, Table[L[e[i]], {i, Join[Range[7], Range[9, 15]]}], Table[L8 . L[e[i]], {i, Join[Range[7], Range[9, 15]]}]];
A = Transpose[Flatten /@ basis];
rest[X_] := Module[{co = LeastSquares[A, Flatten[X]]}, {Norm[A . co - Flatten[X]], co[[2]]}];
Print["J1, J2, J4 auf L8: {Rest der Zerlegung, Koeffizient von L8}: ", Table[rest[JJ . L8 . Inverse[JJ]], {JJ, {J1, J2, J4}}]];
Print["J3 auf L8: ", rest[J3 . L8 . Inverse[J3]]];
Print["Kern z -> i zbar fuer J1..J4 (Bild von x + y e8): ", Table[(JJ . (x e[0] + y e[8]))[[{1, 9}]], {JJ, {J1, J2, J3, J4}}]];
(* Teil A *)
Print["A feste Punkte von a (1+t^2)/2 - c t: ", t /. Solve[a (1 + t^2)/2 - c t == 0, t], "; c = a: ", Factor[a (1 + t^2)/2 - a t]];
ts[v_] := (1 - Sqrt[1 - v^2])/v;
Print["A t* = tanh(artanh(v)/2): ", FullSimplify[ts[v] - Tanh[ArcTanh[v]/2], 0 < v < 1], "; 2 t*/(1+t*^2) - v: ", FullSimplify[2 ts[v]/(1 + ts[v]^2) - v, 0 < v < 1]];
Print["A Fenster in v_m: ", N[{2 #/(1 + #^2) & /@ {0.549074, 0.549784}, 2 #/(1 + #^2) &[0.5494056410], 2 #/(1 + #^2) &[Log[3]/2]}, 7]];
(* Teil C *)
phi = 0.0395773;
cands = {1/2, 1/Sqrt[3], 1/Sqrt[2], 2/3, Sqrt[2/3], Sqrt[3]/2, 3/4, Log[2], Tanh[1], 2 Sqrt[2]/3, Cos[Pi/6 - phi], Cos[Pi/12 - phi]};
Print["C beta = t*(v_m): ", N[ts /@ cands, 6]];
Print["C im Fenster: ", (0.549074 <= N[ts[#]] <= 0.549784) & /@ cands];
