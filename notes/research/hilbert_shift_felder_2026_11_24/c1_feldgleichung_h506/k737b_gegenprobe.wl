(* k737b (Gegenprobe H506): K1 fuer (N) und (G+) bei delta = Pi/12 exakt, K2 fuer G. Wolfram Language, exakt. *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := Module[{n = Length[x], h},
  If[n == 1, {x[[1]] y[[1]]},
   h = n/2; With[{a = x[[;; h]], b = x[[h + 1 ;;]], c = y[[;; h]], d = y[[h + 1 ;;]]},
    Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]]]];
ev[i_] := UnitVector[16, i + 1];
Lm[x_] := Transpose[Table[mul[x, ev[k]], {k, 0, 15}]];
Rm[x_] := Transpose[Table[mul[ev[k], x], {k, 0, 15}]];
uu[th_, q_] := Join[Cos[th] q, Sin[th] q];
imag8[i_] := Join[UnitVector[8, i + 1], ConstantArray[0, 8]][[;; 8]];
nv[i_, s_ : 1] := s*UnitVector[8, i + 1];
d = Pi/12;
Ufield[trip_] := Table[uu[2 Pi k/3 - d, trip[[k + 1]]], {k, 0, 2}];
lagen = <|"(N) e1,e2,e4" -> {nv[1], nv[2], nv[4]}, "(G+) e1,e2,e3" -> {nv[1], nv[2], nv[3]}|>;
(* Matrixseite: Umlauf T, Zirkulanten, Eigenbasis, abc *)
Tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
CS = Tm + Tm . Tm; UT = I (Tm - Tm . Tm);
eps = Table[LeviCivitaSymbol[a, b, c], {a, 3}, {b, 3}, {c, 3}];
Lk = Table[-I eps[[k]], {k, 3}];
nh = {1, 1, 1}/Sqrt[3]; e1v = {1, -1, 0}/Sqrt[2]; e2v = Cross[nh, e1v];
Lx = Sum[e1v[[k]] Lk[[k]], {k, 3}]; Ly = Sum[e2v[[k]] Lk[[k]], {k, 3}];
Lp = Lx + I Ly; Lmn = Lx - I Ly;
v0 = nh; vp = Lp . v0/Sqrt[2]; vm = Lmn . v0/Sqrt[2];
VB = Transpose[{v0, vp, vm}]; Dm = DiagonalMatrix[{1, -1, 1}];
eb[M_] := ConjugateTranspose[VB] . (Dm . M . Dm) . VB;
abcF[A_] := Module[{B = Simplify[eb[A]], r},
  r = B; r[[2, 1]] = 0; r[[1, 3]] = 0; r[[3, 2]] = 0;
  {B[[2, 1]], B[[1, 3]], B[[3, 2]], Max[Abs[N[Flatten[r]]]]}];
transfer[M_] := (M + Transpose[M])/2 + I (M - Transpose[M])/2;
compress[Op_, U_] := Simplify[Table[U[[a]] . Op . U[[b]], {a, 3}, {b, 3}]];
hs[A_, B_] := Tr[ConjugateTranspose[A] . B];
circCoef[H_] := Simplify[{hs[IdentityMatrix[3], H]/Sqrt[3], hs[CS, H]/Sqrt[hs[CS, CS]], hs[UT, H]/Sqrt[hs[UT, UT]]}];
Do[
 U = Ufield[lagen[name]];
 Print["=== Lage ", name, ", delta = Pi/12 ==="];
 Do[
  Mc = compress[Lm[U[[c + 1]]], U]; H = transfer[Mc];
  Print["L(U_", c, "): M_c = ", Mc // MatrixForm, "  antisymm. (M+M^T=0): ", Simplify[Mc + Transpose[Mc]] === ConstantArray[0, {3, 3}]];
  Print["   H = Msym + i Manti = ", Simplify[H] // MatrixForm];
  Print["   Zirkulanten-Koeff (1, T+T^2, U~): ", circCoef[H], "  |.|^2-Summe: ", Simplify[Total[Abs[circCoef[H]]^2]], "  ||H||^2 = ", Simplify[hs[H, H]]];
  Print["   abc(H) = ", Simplify[abcF[H][[;; 3]]] // N, ", Rest = ", abcF[H][[4]]];
  R = Simplify[H - Sum[circCoef[H][[j]] {IdentityMatrix[3]/Sqrt[3], CS/Sqrt[hs[CS, CS]], UT/Sqrt[hs[UT, UT]]}[[j]], {j, 3}]];
  Print["   abc(H - Zirk.) = ", Simplify[abcF[R][[;; 3]]] // N, ", Rest = ", abcF[R][[4]], ", |a-b| = ", N[Abs[Simplify[abcF[R][[1]] - abcF[R][[2]]]]], ", |c| = ", N[Abs[abcF[R][[3]]]]],
  {c, 0, 2}],
 {name, Keys[lagen]}];
(* K2: G = -L(e8)/2 - R(e8), Kompression fuer beide Lagen *)
Gop = -Lm[ev[8]]/2 - Rm[ev[8]];
Print["Kovarianz: Max|[G,L(e_i)] - L(e_(i+8))|, i=1..7: ", Max[Table[Max[Abs[Flatten[Gop . Lm[ev[i]] - Lm[ev[i]] . Gop - Lm[ev[i + 8]]]]], {i, 1, 7}]]];
Do[U = Ufield[lagen[name]];
 Print["K2 G, Lage ", name, ": Kompression = ", compress[Gop, U], "; S(Pi/6): ", compress[MatrixExp[N[Pi/6] N[Gop]], N[U]] // MatrixForm],
 {name, Keys[lagen]}];
Print["Fertig."];
