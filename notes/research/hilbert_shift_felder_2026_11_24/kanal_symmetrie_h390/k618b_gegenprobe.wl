(* H390 k618b: Wolfram-Gegenprobe, exakt/symbolisch. Reelle 16x16-Matrizen auf R^16, reelles Skalarprodukt.
   Konstruktion wie ../ein_kompensator_messung_h389/k617b_gegenprobe.wl; J_B = L8.C16, X = R8.C16, J_L = L8^-1.R8, G = -L8/2 - R8, Kern = {e0,e8}.
   Ausgefuehrt ueber das MCP-Werkzeug WolframLanguageEvaluator in drei Aufrufen (Teil 1: Kommutatoren; Teil 2: symbolisch in t, a; Teil 3: Klassifikation mit
   rationalen Parametern); der Evaluator ist zustandslos, deshalb steht der Vorspann hier einmal und gilt fuer alle drei Teile. Ausgabe: k618b_out.txt. *)
conj[x_List] := Join[{First[x]}, -Rest[x]];
cd[x_List, y_List] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]];
  h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]];
n = 16; e[i_] := UnitVector[n, i + 1];
Lm[i_] := Transpose[Table[cd[e[i], e[k]], {k, 0, n - 1}]];
Rm[i_] := Transpose[Table[cd[e[k], e[i]], {k, 0, n - 1}]];
L8 = Lm[8]; R8 = Rm[8]; Id = IdentityMatrix[n];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . C16; X = R8 . C16; JL = Inverse[L8] . R8; G = -L8/2 - R8;
CB = (Id + JB)/2; CL = (Id + JL)/2; CX = (Id + X)/2;
zero[M_] := (M === ConstantArray[0, Dimensions[M]]);
ker = {1, 9};
chs = <|"J_B" -> JB, "X" -> X, "J_L" -> JL|>; gens = <|"G" -> G, "L8" -> L8, "R8" -> R8|>;
(* ================= Teil 1 *)
Print["W0 Konstruktion exakt: L8^2+1=0 ", zero[L8 . L8 + Id], "; R8^2+1=0 ", zero[R8 . R8 + Id], "; JB^2=1 ", zero[JB . JB - Id], "; X^2=1 ", zero[X . X - Id], "; JL^2=1 ", zero[JL . JL - Id], "; X=JB.JL ", zero[X - JB . JL], "; G, L8, R8 antisymmetrisch ", {zero[G + Transpose[G]], zero[L8 + Transpose[L8]], zero[R8 + Transpose[R8]]}];
Print["W0b Kernbloecke: JB=", JB[[ker, ker]], " X=", X[[ker, ker]], " JL=", JL[[ker, ker]], " G=", G[[ker, ker]], " L8=", L8[[ker, ker]], " R8=", R8[[ker, ker]]];
Do[M = chs[m]; A = gens[g];
  Print["W1 ", m, " / ", g, ": [M,A]=0 ", zero[M . A - A . M], "; {M,A}=0 ", zero[M . A + A . M], "; ||[M,A]||_F = ", Norm[M . A - A . M, "Frobenius"], "; ||{M,A}||_F = ", Norm[M . A + A . M, "Frobenius"]],
  {m, Keys[chs]}, {g, Keys[gens]}];
Do[M = chs[m]; c1 = Flatten[M . L8 - L8 . M]; c2 = Flatten[M . R8 - R8 . M];
  Print["W1b ", m, ": Rang von {[M,L8],[M,R8]} = ", MatrixRank[{c1, c2}], " -> Nullraum der Erzeuger a L8 + b R8 hat Dimension ", 2 - MatrixRank[{c1, c2}]], {m, Keys[chs]}];
Print["W1c Spuren: J_B ", Tr[JB], ", X ", Tr[X], ", J_L ", Tr[JL], " -> Eigenraeume (+1,-1): J_B ", {Count[Eigenvalues[JB], 1], Count[Eigenvalues[JB], -1]}, ", J_L ", {Count[Eigenvalues[JL], 1], Count[Eigenvalues[JL], -1]}];
(* ================= Teil 2: symbolisch. L8^2 = R8^2 = -1, [L8,R8] = 0 => e^{aA} = Cos a + Sin a A; e^{tG} = e^{-t L8/2} e^{-t R8} *)
ex[A_, s_] := Cos[s] Id + Sin[s] A;
UGf[tt_] := ex[L8, -tt/2] . ex[R8, -tt];
UG = UGf[t]; UL = ex[L8, a]; UR = ex[R8, a];
Print["W2 Kontrolle e^{tG}: UG(0)=1: ", zero[UGf[0] - Id], "; d/dt UG = G UG: ", zero[Simplify[D[UG, t] - G . UG]]];
Print["W2 Orthogonal: ", {zero[Simplify[Transpose[UG] . UG - Id]], zero[Simplify[Transpose[UL] . UL - Id]], zero[Simplify[Transpose[UR] . UR - Id]]}];
Print["W2 Kern e^{tG}: ", Simplify[UG[[ker, ker]]], "; e^{aL8}: ", Simplify[UL[[ker, ker]]], "; e^{aR8}: ", Simplify[UR[[ker, ker]]]];
Do[M = chs[m]; Ct = Transpose[UG] . M . UG;
   Print["W2 e^{tG}^T ", m, " e^{tG} == ", m, " e^{2tG}: ", zero[Simplify[Ct - M . (ex[L8, -t] . ex[R8, -2 t])]], "; invariant: ", zero[Simplify[Ct - M]]], {m, Keys[chs]}];
Do[M = chs[m]; Ct = Transpose[UL] . M . UL;
   Print["W2 e^{aL8}^T ", m, " e^{aL8} == ", m, " e^{2aL8}: ", zero[Simplify[Ct - M . ex[L8, 2 a]]], "; invariant: ", zero[Simplify[Ct - M]]], {m, Keys[chs]}];
Do[M = chs[m]; Ct = Transpose[UR] . M . UR;
   Print["W2 e^{aR8}^T ", m, " e^{aR8} == ", m, " e^{2aR8}: ", zero[Simplify[Ct - M . ex[R8, 2 a]]], "; invariant: ", zero[Simplify[Ct - M]]], {m, Keys[chs]}];
Do[Print["W2 Kern e^{tG}^T ", m, " e^{tG} = ", Simplify[Transpose[UG[[ker, ker]]] . chs[m][[ker, ker]] . UG[[ker, ker]]]], {m, {"J_B", "J_L"}}];
Do[Print["W2 Kern e^{aL8}^T ", m, " e^{aL8} = ", Simplify[Transpose[UL[[ker, ker]]] . chs[m][[ker, ker]] . UL[[ker, ker]]]], {m, {"J_B", "J_L"}}];
rot[th_] := {{Cos[th], -Sin[th]}, {Sin[th], Cos[th]}};
Print["W3 Kern e^{tG} == Drehung(-3t/2): ", zero[Simplify[UG[[ker, ker]] - rot[-3 t/2]]], " (Winkel pro t = -3/2)"];
Print["W3 Kern e^{aL8} == Drehung(+a): ", zero[Simplify[UL[[ker, ker]] - rot[a]]], "; e^{aR8}: ", zero[Simplify[UR[[ker, ker]] - rot[a]]]];
z0 = {1, 1}/Sqrt[2]; zt = Simplify[UG[[ker, ker]] . z0];
Print["W3 z(t) = ", zt];
Print["W3 <z,J_B z> = ", Simplify[zt . JB[[ker, ker]] . zt], "; <J_B>^2 = ", Simplify[(zt . JB[[ker, ker]] . zt)^2], "; <X> = ", Simplify[zt . X[[ker, ker]] . zt], "; <J_L> = ", Simplify[zt . JL[[ker, ker]] . zt], "; <C_B> = ", Simplify[zt . CB[[ker, ker]] . zt]];
Print["W3 d/dt <J_B>^2 = ", Simplify[D[(zt . JB[[ker, ker]] . zt)^2, t]], "; d/dt <J_L> = ", Simplify[D[zt . JL[[ker, ker]] . zt, t]]];
za = Simplify[UL[[ker, ker]] . z0];
Print["W3 e^{aL8} z0: <J_B> = ", Simplify[za . JB[[ker, ker]] . za], "; <J_L> = ", Simplify[za . JL[[ker, ker]] . za]];
Print["W3 Periode: Kern e^{tG} bei t=2Pi/3: ", Simplify[UG[[ker, ker]] /. t -> 2 Pi/3], "; <J_B>^2 bei t=Pi/3: ", Simplify[(zt . JB[[ker, ker]] . zt)^2 /. t -> Pi/3], "; bei t=Pi/6: ", Simplify[(zt . JB[[ker, ker]] . zt)^2 /. t -> Pi/6]];
Print["W3b Auf S: e^{tG}=1 bei t=2Pi/3: ", zero[Simplify[UGf[2 Pi/3] - Id]], "; t=2Pi: ", zero[Simplify[UGf[2 Pi] - Id]], "; t=4Pi: ", zero[Simplify[UGf[4 Pi] - Id]], " (Eigenwerte von G: ", Union[Eigenvalues[G]], ")"];
(* ================= Teil 3: Klassifikation exakt, rationale Parameter *)
basis = {Id, JB, X, JL};
gram = Table[Tr[Transpose[b1] . b2], {b1, basis}, {b2, basis}];
Print["W4 Gram-Matrix der Klein-Basis (Spur): ", MatrixForm[gram], "; det = ", Det[gram]];
chL = {{"J_B", JB}, {"X", X}, {"J_L", JL}, {"C_B", CB}, {"C_L", CL}, {"C_X", CX}};
Do[
 U = Switch[u, "e^{tG} t=1/3", UGf[1/3], "e^{tG} t=7/5", UGf[7/5], "e^{aL8} a=2/5", ex[L8, 2/5], "e^{aR8} a=2/5", ex[R8, 2/5], "C16", C16, "J_B", JB, "X", X, "J_L", JL];
 Do[M = chM[[2]]; Ct = Simplify[Transpose[U] . M . U];
   inv = zero[Simplify[Ct - M]];
   cvec = Inverse[gram] . Table[Tr[Transpose[b] . Ct], {b, basis}];
   rest = Simplify[Ct - Total[cvec basis]];
   cov = zero[rest];
   Print["W4 ", chM[[1]], " unter ", u, ": ", If[inv, "invariant", If[cov, "kovariant, Koeff (1,JB,X,JL) = " <> ToString[Simplify[cvec]], "gebrochen"]]],
   {chM, chL}],
 {u, {"e^{tG} t=1/3", "e^{tG} t=7/5", "e^{aL8} a=2/5", "e^{aR8} a=2/5", "C16", "J_B", "X", "J_L"}}];
Print["FERTIG"];
