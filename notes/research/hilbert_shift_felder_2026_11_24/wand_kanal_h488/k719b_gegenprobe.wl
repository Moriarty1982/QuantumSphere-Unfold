(* k719b (Test H488): unabhaengige exakte Gegenprobe zu k719 in Wolfram Language. Vorab: Vorab_H488.md. Kein Urteil.
   Cayley-Dickson-Produkt wie k709b (Formel aus k494/k495), alles andere neu gebaut. Aufruf: wolframscript -file k719b_gegenprobe.wl *)
conj[x_List] := If[Length[x] == 1, x, With[{h = Length[x]/2}, Join[conj[Take[x, h]], -Drop[x, h]]]];
mul[x_List, y_List, gs_List] := If[Length[x] == 1, x*y,
  With[{h = Length[x]/2, g = Last[gs], rest = Most[gs]},
   With[{a = Take[x, h], b = Drop[x, h], c = Take[y, h], d = Drop[y, h]},
    Join[mul[a, c, rest] + g mul[conj[d], b, rest], mul[d, a, rest] + mul[b, conj[c], rest]]]]];
U[n_, k_] := UnitVector[n, k + 1];
Lm[u_, gs_] := Transpose[Table[mul[u, U[2^Length[gs], k], gs], {k, 0, 2^Length[gs] - 1}]];
Rm[u_, gs_] := Transpose[Table[mul[U[2^Length[gs], k], u, gs], {k, 0, 2^Length[gs] - 1}]];
sig = {{0, 1}, {1, 0}}; Id2 = IdentityMatrix[2];
Proj[M_] := With[{ns = NullSpace[M]}, If[ns === {}, ConstantArray[0, {2, 2}], With[{v = First[ns]}, Simplify[Outer[Times, v, v]/(v . v)]]]];
K3[JR_, M_] := Module[{p, q, r, s, J, lin, inv, orth},
  J = {{p, q}, {r, s}}; lin = Flatten[JR . M - M . J] == ConstantArray[0, Length[Flatten[M]]];
  inv = Flatten[J . J - Id2] == {0, 0, 0, 0}; orth = Flatten[Transpose[J] . J - Id2] == {0, 0, 0, 0};
  {"alle Involutionen:", Simplify[J /. Solve[lin && inv, {p, q, r, s}]], "orthogonale:", Simplify[J /. Solve[lin && inv && orth, {p, q, r, s}]]}];
run[name_, gs_, sidx_, Eus_] := Module[{n = 2^Length[gs], S, LS, RS, JR, io, e0, ep, em, K2, ph, M, P, res},
  Print["\n=== ", name, " ==="];
  e0 = U[n, 0]; S = U[n, sidx]; LS = Lm[S, gs]; RS = Rm[S, gs]; JR = Inverse[LS] . RS;
  io = Transpose[{e0, S}]; ep = (e0 + S)/2; em = (e0 - S)/2;
  Print["K1: L(S)|Kern == sigma: ", Transpose[io] . LS . io == sig, "; R(S)|Kern == sigma: ", Transpose[io] . RS . io == sig,
   "; JR|Kern == 1: ", Transpose[io] . JR . io == Id2, "; Spektrum JR: ", Tally[Eigenvalues[JR]], "; JR^2==1: ", JR . JR == IdentityMatrix[n]];
  Do[ M = Lm[u, gs] . io; P = Proj[M]; ph = io . P + M;
   Print["K2 u=", u, ": Rang L_u|Kern=", MatrixRank[M],
     "; Rest(+sigma)=", Simplify[(IdentityMatrix[n]/2 + JR) . ph - ph . (Id2/2 + sig)] == ConstantArray[0, {n, 2}],
     "; Rest(-sigma)=", Simplify[(IdentityMatrix[n]/2 + JR) . ph - ph . (Id2/2 - sig)] == ConstantArray[0, {n, 2}]];
   Print["K3 u=", u, ": ", K3[JR, M]], {u, Eus}];];
(* eine Wand *)
gs1 = {1, -1}; i1 = U[4, 2]; ep1 = (U[4, 0] + U[4, 1])/2; em1 = (U[4, 0] - U[4, 1])/2;
np1 = mul[mul[em1, i1, gs1], ep1, gs1]; nm1 = mul[mul[ep1, i1, gs1], em1, gs1];
Print["n+ = ", np1, ", n- = ", nm1];
{A, B} = {a, b};
run["eine Wand", gs1, 1, {np1, nm1, a np1 + b nm1}];
(* drei Waende, Muster (1,1,1) und (-1,-1,1) *)
Do[ With[{n = 8, S = U[8, 4]}, With[{G = -Lm[S, g]/2 - Rm[S, g]},
   With[{Em = NullSpace[G + IdentityMatrix[8]/2], Ep = NullSpace[G - IdentityMatrix[8]/2]},
    Print["\nMuster ", g, ": dim E(-1/2)=", Length[Em], ", dim E(+1/2)=", Length[Ep]];
    run["drei Waende " <> ToString[g], g, 4, {c1 Em[[1]] + c2 Em[[2]] + c3 Em[[3]], c1 Ep[[1]] + c2 Ep[[2]] + c3 Ep[[3]],
       Em[[1]] + 2 Em[[2]] - Em[[3]] + 3 Ep[[1]] - Ep[[2]] + Ep[[3]]}]]]], {g, {{1, 1, 1}, {-1, -1, 1}}}];
(* K5 *)
Do[ With[{gs = ConstantArray[-1, Log2[n]], h = n/2}, 
   Module[{dirs = Complement[Range[0, n - 1], {0, h}], mk},
    mk[c_] := Transpose[Table[mul[U[n, q], U[n, 0], gs] + c mul[U[n, q], U[n, h], gs], {q, dirs}]];
    Print["\nK5 n=", n, ": dim Richtungsraum ", Length[dirs], "; Rang x(1+e): ", MatrixRank[mk[1]], ", x(1-e): ", MatrixRank[mk[-1]],
      ", x(1+ie): ", MatrixRank[mk[I]], ", x(1-ie): ", MatrixRank[mk[-I]]]]], {n, {8, 16}}];
