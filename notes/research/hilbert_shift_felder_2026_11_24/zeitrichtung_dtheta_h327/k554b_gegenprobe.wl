(* k554b: Gegenprobe zu k554 (Test H327), Wolfram Language, exakt und symbolisch; eigenes Produkt, eigene Fassung der Teile *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16]; id = IdentityMatrix[16]; zero = ConstantArray[0, {16, 16}];
Do[ll[a] = Transpose[Table[mul[ee[[a + 1]], ee[[k]]], {k, 16}]]; rr[a] = Transpose[Table[mul[ee[[k]], ee[[a + 1]]], {k, 16}]], {a, 1, 15}];
g = -ll[8]/2 - rr[8]; t8 = -ll[8] . rr[8];
cc0 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; k0 = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]];
lu[i_, th_] := Cos[th] ll[i] + Sin[th] ll[i + 8];
ss[t_] := MatrixExp[t g];
Print["=== Teil A ==="];
Print["[G, L8] = 0: ", g . ll[8] == ll[8] . g];
sth = Simplify[ss[th]]; smth = Simplify[ss[-th]];
Print["S(th) L(e_i) S(-th) = L(u_i(+th)) fuer i = 1..7: ", Table[Simplify[sth . ll[i] . smth - lu[i, th]] == zero, {i, 7}]];
Print["S(th) L(e_i) S(-th) = L(u_i(-th)) fuer i = 1..7: ", Table[TrueQ[Simplify[sth . ll[i] . smth - lu[i, -th]] == zero], {i, 7}]];
Print["S(th) L(e8) S(-th) = L(e8): ", Simplify[sth . ll[8] . smth - ll[8]] == zero];
Print["=== Teil B ==="];
a8 = ll[8] . g;
Print["L8 G = 1/2 + T8: ", a8 == id/2 + t8, "; Diagonale ", Diagonal[a8]];
f0 = Array[q, 16];
fell = Simplify[ss[c x0] . MatrixExp[c x8 a8] . f0];
Print["elliptisch: d0 f + L8 d8 f = 0 fuer f = S(c x0) exp(c x8 (1/2 + T8)) F0, F0 allgemein: ", Simplify[D[fell, x0] + ll[8] . D[fell, x8]] == ConstantArray[0, 16]];
fmin = Simplify[ss[c t] . MatrixExp[-I c x8 a8] . f0];
Print["Minkowski (d0 = -i d_t): -i d_t f + L8 d8 f = 0 fuer f = S(c t) exp(-i c x8 (1/2 + T8)) F0: ", Simplify[-I D[fmin, t] + ll[8] . D[fmin, x8]] == ConstantArray[0, 16]];
pp = (id - I rr[8])/2; pm = (id + I rr[8])/2;
phase[v_, j_] := FullSimplify[(ss[c t] . MatrixExp[-I c x8 a8] . v)[[j]]/v[[j]]];
Print["I = +i: Kern ", InputForm[phase[pp . ee[[1]], 1]], ", Richtungen ", InputForm[phase[pp . ee[[2]], 2]]];
Print["I = -i: Kern ", InputForm[phase[pm . ee[[1]], 1]], ", Richtungen ", InputForm[phase[pm . ee[[2]], 2]]];
pol = (id - I ll[8]) . ee[[1]];
Print["Polarisation H318 (1 - i e8): R8.pol = i pol: ", rr[8] . pol == I pol];
Print["=== Teil C ==="];
sym = {};
Do[Module[{z = zz[[2]], s0 = sg[[1]], s8 = sg[[9]]},
   If[s0 == eps && s8 z . ll[8] . z == eps ll[8],
    (* Bedingung s_i Z L(u_i(th)) Z = eps L(u_i(thp th)) fuer alle th, getrennt nach cos- und sin-Anteil *)
    Do[If[And @@ Table[sg[[i + 1]] z . ll[i] . z == eps ll[i] && sg[[i + 1]] z . ll[i + 8] . z == eps thp ll[i + 8], {i, 7}],
      AppendTo[sym, {zz[[1]], sg, eps, thp, Which[z . g . z == g, 1, z . g . z == -g, -1, True, 0]}]], {thp, {1, -1}}]]],
  {zz, {{"1", id}, {"C", cc0}, {"K0", k0}, {"C K0", cc0 . k0}}}, {sg, Tuples[{1, -1}, 9]}, {eps, {1, -1}}];
Print["Symmetrien: ", Length[sym]];
Do[Print["  Z = ", s[[1]], "; Vorzeichen (x0, x1..x7, x8) ", s[[2]], "; D -> ", s[[3]], " D; theta -> ", s[[4]], " theta; G -> ", s[[5]], " G; Fluss c -> ", s[[2, 1]] s[[5]], " c"], {s, sym}];
Print["K0 L(a) K0 = -R(a) fuer a = 1..15: ", And @@ Table[k0 . ll[a] . k0 == -rr[a], {a, 15}]];
