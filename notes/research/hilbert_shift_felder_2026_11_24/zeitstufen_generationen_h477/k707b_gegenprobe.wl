(* k707b: Gegenprobe zu H477 (exakt). Produkt (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)) wie k253/k703/k707. *)
cj[x_] := Join[{First[x]}, -Rest[x]];
ml[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[ml[a, c] - ml[cj[d], b], ml[d, a] + ml[b, cj[c]]]]];
ev[n_, i_] := UnitVector[n, i + 1];
Lmat[n_, u_] := Transpose[Table[ml[u, ev[n, j]], {j, 0, n - 1}]];
Rmat[n_, u_] := Transpose[Table[ml[ev[n, j], u], {j, 0, n - 1}]];

(* Teil A: Bloecke des Abstiegs, u = e1, n = 2,3,4 *)
Do[Module[{N0 = 2^n, h = 2^(n - 1), X, Xl, C},
   C = DiagonalMatrix[Join[{1}, ConstantArray[-1, h - 1]]];
   Do[X = If[F == "L", Lmat, Rmat][N0, ev[N0, 1]]; Xl = If[F == "L", Lmat, Rmat][h, ev[h, 1]];
    Print["Teil A ", F, " ", n, "->", n - 1, ": b-Block = untere Zeit (I) ", X[[h + 1 ;;, h + 1 ;;]] == Xl,
     ", (II) ", C . X[[h + 1 ;;, h + 1 ;;]] . C == Xl], {F, {"L", "R"}}]], {n, 2, 4}];

(* Teil E: Abschluss der Kopien span{1} + Im A_n (x) (t1, t2), symbolisch *)
Do[Module[{h = 2^n, NN = 2^(n + 1), B, prods, M, cond},
   B = Table[Join[ev[h, a] t1, ev[h, a] t2], {a, 1, h - 1}];
   prods = Flatten[Table[ml[B[[i]], B[[j]]], {i, Length[B]}, {j, Length[B]}], 1];
   (* Bedingung: jedes Produkt liegt in span{1, B}; Rest = Produkt minus Projektion *)
   cond = Union[Flatten[Table[
        Module[{p = prods[[k]], im}, im = Table[If[a == 0, 0, 1], {a, 0, h - 1}];
         (* Komponenten in A_n-Haelfte und zweiter Haelfte je Basisrichtung a: (p_a, p_(a+h)) muss parallel zu (t1, t2) sein *)
         Append[Table[Simplify[p[[a + 1]] t2 - p[[a + h + 1]] t1], {a, 1, h - 1}], p[[h + 1]]]], {k, Length[prods]}]]];
   cond = DeleteCases[Union[Factor /@ cond], 0];
   Print["Teil E A_", n, " -> A_", n + 1, ": Bedingungen ", cond,
    "; Loesungen th in [0, Pi): ", If[cond === {}, "alle", Solve[And @@ Thread[(cond /. {t1 -> Cos[th], t2 -> Sin[th]}) == 0] && 0 <= th < Pi, th]]]],
  {n, 1, 3}];

(* Teil D: Zeitfluss und Automorphismen auf S (so ueber den Wolfram-MCP-Server ausgefuehrt) *)
NS = 16; E1 = IdentityMatrix[NS];
TT = Table[ml[E1[[i]], E1[[j]]], {i, NS}, {j, NS}];
L8 = Lmat[NS, ev[NS, 8]]; R8 = Rmat[NS, ev[NS, 8]]; G = -L8/2 - R8;
autoRes[M_] := Flatten[Table[M . TT[[i, j]] - ml[M[[All, i]], M[[All, j]]], {i, NS}, {j, i, NS}]];
Print["R8^2 = -1: ", R8 . R8 == -E1, "; L8^2 = -1: ", L8 . L8 == -E1];
Do[Module[{M, r, sol},
   M = Simplify[ExpToTrig[MatrixExp[t X[[2]]]]]; r = DeleteCases[Union[Simplify[autoRes[M]]], 0];
   sol = Solve[And @@ Thread[r == 0] && 0 <= t < 4 Pi, t, Reals];
   Print["Teil D ", X[[1]], ": Automorphismus bei t = ", t /. sol]],
  {X, {{"G", G}, {"R8", R8}, {"L8", L8}, {"-2G", -2 G}}}];

(* Teil B: psi = exp(4 Pi/3 G) laesst e8 fest und dreht span{e1, e9} um -120 Grad *)
psi = Simplify[ExpToTrig[MatrixExp[4 Pi/3 G]]];
Print["psi Automorphismus: ", Union[Simplify[autoRes[psi]]] === {0}, "; psi e8 = e8: ", psi[[All, 9]] == E1[[9]],
  "; psi e1 = ", psi[[All, 2]] . Table[Subscript[e, k], {k, 0, 15}], "; psi^3 = 1: ", Simplify[MatrixPower[psi, 3]] == E1];
