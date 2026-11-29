(* k489b: Wolfram-Gegenprobe zu H272 (k489, k489c). Exakt/symbolisch. *)
(* A1: charakteristisches Polynom gerade in s *)
S = {{0, 0, 1}, {1, 0, 0}, {0, 1, 0}};
Cm = IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] S + Exp[-I d] Transpose[S]);
L = Table[-I LeviCivitaTensor[3][[k]], {k, 3}];
P = v0 L[[1]] + v1 L[[2]] + (-v0 - v1) L[[3]];
cp = FullSimplify[Det[lam IdentityMatrix[3] - Cm - s P]];
Print["A1 ungerader Teil in s: ", FullSimplify[(cp - (cp /. s -> -s))/2]];
Pf = v0 L[[1]] + v1 L[[2]] + v2 L[[3]];
cpf = FullSimplify[Det[lam IdentityMatrix[3] - Cm - s Pf]];
Print["A1 mit Umlauf-Anteil, ungerader Teil: ", Factor[FullSimplify[(cpf - (cpf /. s -> -s))/2]]];
(* Sedenionen per Cayley-Dickson *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y,
   Module[{h = Length[x]/2, a, b, c, dd}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; dd = y[[h + 1 ;;]];
    Join[mul[a, c] - mul[cj[dd], b], mul[dd, a] + mul[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1];
u[ph_, n_] := Join[Cos[ph] n[[;; 8]], Sin[ph] n[[;; 8]]];
Lm[x_] := Transpose[Table[mul[x, e[k]], {k, 0, 15}]];
Rm[x_] := Transpose[Table[mul[e[k], x], {k, 0, 15}]];
G = -Lm[e[8]]/2 - Rm[e[8]];
(* C2: Kopienprodukt gegen Kern *)
e12 = mul[e[1], e[2]];
Do[
  n = {e[1], e[2], tau e12};
  X = Table[u[2 Pi k/3 + psi, n[[k + 1]]], {k, 0, 2}];
  kap = Cos[3 psi] e[0] + Sin[3 psi] e[8];
  Print["C2 tau = ", tau, ": (X0X1)X2 + tau kappa = ", Union[FullSimplify[mul[mul[X[[1]], X[[2]]], X[[3]]] + tau kap]],
   ";  X0(X1X2) + tau conj kappa = ", Union[FullSimplify[mul[X[[1]], mul[X[[2]], X[[3]]]] + tau (Cos[3 psi] e[0] - Sin[3 psi] e[8])]]];
  F = Table[(2/3) Cos[dl + 2 Pi k/3] u[2 Pi k/3, n[[k + 1]]], {k, 0, 2}];
  Print["C3 tau = ", tau, ": <kappa45,(F0F1)F2> + tau (2/3)^3 Cos[3 dl]/(4 Sqrt2) = ",
   FullSimplify[((e[0] + e[8])/Sqrt[2]) . mul[mul[F[[1]], F[[2]]], F[[3]]] + tau (2/3)^3 Cos[3 dl]/(4 Sqrt[2])]],
  {tau, {1, -1}}];
Print["Kern mitgedreht: MatrixExp[theta G].1 - (Cos[3 theta/2], -Sin[3 theta/2] e8) = ",
  Union[FullSimplify[MatrixExp[theta G] . e[0] - (Cos[3 theta/2] e[0] - Sin[3 theta/2] e[8])]]];
(* B1/C1: Spiegel *)
LE = Table[Lm[e[i]], {i, 0, 15}]; I16 = IdentityMatrix[16];
blk[i_, ep_] := KroneckerProduct[Transpose[LE[[i + 1]]], I16] - ep KroneckerProduct[I16, LE[[i + 1]]];
sys[ep_] := Join[blk[8, 1], Sequence @@ Table[blk[i, ep[[i]]], {i, 7}], Sequence @@ Table[blk[8 + i, ep[[i]]], {i, 7}]];
nulldim[ep_] := 256 - MatrixRank[sys[ep]];
Print["B1 exakt: nur Richtung 3: ", nulldim[{1, 1, -1, 1, 1, 1, 1}], ";  alle sieben: ", nulldim[{-1, -1, -1, -1, -1, -1, -1}],
  ";  keine: ", nulldim[{1, 1, 1, 1, 1, 1, 1}], ";  Richtungen 1 und 2: ", nulldim[{-1, -1, 1, 1, 1, 1, 1}]];
pat = Tuples[{1, -1}, 7];
dims = Table[256 - MatrixRank[sys[p], Modulus -> 1000003], {p, pat}];
sol = Pick[pat, Positive[dims]];
Print["C1 (Rang modulo 1000003): Muster mit Loesung: ", Length[sol], ";  Dimensionen: ", Union[Pick[dims, Positive[dims]]]];
Print["C1 Muster: ", StringJoin /@ (sol /. {1 -> "+", -1 -> "-"})];
ns = NullSpace[sys[{-1, -1, -1, -1, -1, -1, -1}]];
Th = Transpose[Partition[ns[[1]], 16]]; Th = Th/Th[[9, 1]];
Print["Gesamtspiegelung = L(e8): ", Th === LE[[9]], ";  vertauscht mit G: ", Th . G === G . Th];
J = DiagonalMatrix[Join[{1}, ConstantArray[-1, 7], {1}, ConstantArray[-1, 7]]];
Print["J L(e1) J = +-L(e1): ", J . LE[[2]] . J === LE[[2]] || J . LE[[2]] . J === -LE[[2]]];
