(* k738b: Wolfram-Gegenprobe zu k738 (H507): (A) L(Ua)L(Ub) und (B) L(Ua)L(Ub)-L(UaUb) in Lage (N), delta = Pi/12, exakt.
   Cayley-Dickson wie k738: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)); U_k = (cos th n_k, sin th n_k), th = 2 Pi k/3 - delta, n = e1,e2,e4 (Index 1,2,4 von 0..7). *)
conj[x_List] := Prepend[-Rest[x], First[x]];
mul[x_List, y_List] := If[Length[x] == 1, {x[[1]] y[[1]]},
  Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
Lm[x_] := Transpose[Table[mul[x, e[j]], {j, 0, 15}]];
delta = Pi/12;
ns = {e[1][[;; 8]], e[2][[;; 8]], e[4][[;; 8]]};
U = Table[With[{th = 2 Pi k/3 - delta}, Join[Cos[th] ns[[k + 1]], Sin[th] ns[[k + 1]]]], {k, 0, 2}];
Um = Transpose[U];
comp[Op_] := Simplify[Transpose[Um] . Op . Um];
Pi3 = Table[If[i == Mod[j + 1, 3], 1, 0], {i, 0, 2}, {j, 0, 2}];   (* Pi e_j = e_(j+1) *)
Print["Gram: ", Simplify[Transpose[Um] . Um] // MatrixForm];
opA[a_, b_] := Lm[U[[a + 1]]] . Lm[U[[b + 1]]];
opL[a_, b_] := Lm[mul[U[[a + 1]], U[[b + 1]]]];
opB[a_, b_] := opA[a, b] - opL[a, b];
Do[
 Module[{M = comp[opA[a, b]], ML = comp[opL[a, b]], MB = comp[opB[a, b]]},
  Print["(", a, ",", b, ") A: ", M, "  Traeger: ", Position[M, x_ /; x =!= 0, {2}, Heads -> False]];
  Print["      L(UaUb): ", ML, "  B: ", MB, "  Symm. A: ", Simplify[M + Transpose[M]] === ConstantArray[0, {3, 3}]]],
 {a, 0, 2}, {b, 0, 2}];
(* Aequivarianz *)
res[opf_] := Max @ Flatten @ Table[Abs[N[comp[opf[Mod[a + 1, 3], Mod[b + 1, 3]]] - Pi3 . comp[opf[a, b]] . Transpose[Pi3], 30]], {a, 0, 2}, {b, 0, 2}];
Print["Aequivarianz-Rest max|M[Op_(a+1,b+1)] - Pi M[Op_ab] Pi^T| (absolut): A = ", res[opA], ", L(UaUb) = ", res[opL], ", B = ", res[opB]];
(* Zerlegung von A(0,1): antisymm. Kante {0,1}; Ablesung S-Anteil siehe k738 (Python); hier: Kompression exakt *)
Print["M[A(0,1)] exakt: ", MatrixForm[comp[opA[0, 1]]], "  Normquadrat: ", Simplify[Total[Flatten[comp[opA[0, 1]]]^2]]];
