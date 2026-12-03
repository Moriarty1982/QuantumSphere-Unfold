(* H395 k623b: Wolfram-Gegenprobe zu k623 (Einheiten g = 1). Zustandslos; Ausgabe in k623b_out.txt.
   Sedenionen (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)); Kern = span{e0,e8}. *)
cj[x_List] := Prepend[-Rest[x], First[x]];
mulS[x_List, y_List] /; Length[x] == 1 := {x[[1]] y[[1]]};
mulS[x_List, y_List] := Module[{h = Length[x]/2, a, b, c, d},
  a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
  Join[mulS[a, c] - mulS[cj[d], b], mulS[d, a] + mulS[b, cj[c]]]];
eU = IdentityMatrix[16];
LL[i_] := Transpose[Table[mulS[eU[[i + 1]], eU[[k]]], {k, 1, 16}]];
RR[i_] := Transpose[Table[mulS[eU[[k]], eU[[i + 1]]], {k, 1, 16}]];
L8 = LL[8]; R8 = RR[8]; C16 = DiagonalMatrix[Join[Table[1, 8], Table[-1, 8]]];
JB16 = L8.C16; X16 = R8.C16; JL16 = Inverse[L8].R8; G16 = -L8/2 - R8;
kb[M_] := M[[{1, 9}, {1, 9}]];
Print["Kernbloecke J_B, X, C, J_L, L8, G: ", kb /@ {JB16, X16, C16, JL16, L8, G16}];
Print["L8^2=-1: ", L8.L8 == -IdentityMatrix[16], " ; J_B=sigma_x: ", kb[JB16] == {{0, 1}, {1, 0}}, " ; X|K=J_B|K: ", kb[X16] == kb[JB16], " ; J_L|K=1: ", kb[JL16] == IdentityMatrix[2]];
Om[w_List, K_List] := Module[{wc = Conjugate[w]},
  {{0, 1, w[[1]], w[[2]]}, {1, 0, w[[1]], w[[2]]}, {wc[[1]], wc[[1]], K[[1, 1]], K[[1, 2]]}, {wc[[2]], wc[[2]], K[[2, 1]], K[[2, 2]]}}];
sx = {{0, 1}, {1, 0}}; sz = {{1, 0}, {0, -1}}; Kc = {{1, 0}, {0, 1}}; iL8 = I kb[L8];
Print["--- A: Charpoly (lam) und Eigenwerte ---"];
Do[Print[nm[[1]], " w=", nm[[2]], ": charpoly ", Factor[CharacteristicPolynomial[Om[nm[[2]], nm[[3]]], lam]], " ; EW ", Sort[N[Eigenvalues[Om[nm[[2]], nm[[3]]]]], Re[#1] < Re[#2] &]],
 {nm, {{"J_B", {1, 1}, sx}, {"J_B", {1, -1}, sx}, {"J_B", {1, 0}, sx}, {"C", {1, 1}, sz}, {"C", {Sqrt[2], 0}, sz}, {"C", {1, 0}, sz},
  {"J_L", {1, 1}, Kc}, {"J_L", {1, -1}, Kc}, {"J_L", {Sqrt[2], 0}, Kc}, {"iL8", {1, -I}, iL8}, {"iL8", {1, I}, iL8}, {"iL8", {1, 1}, iL8},
  {"L8", {1, 1}, kb[L8]}, {"G", {1, 1}, kb[G16]}}}];
Print["eps(w) fuer J_B: ", Simplify[({w0, w8}.sx.{w0, w8})/(w0^2 + w8^2), Assumptions -> Element[{w0, w8}, Reals]],
  " ; eps=1 & |w|^2=2: ", Solve[{(2 w0 w8)/(w0^2 + w8^2) == 1, w0^2 + w8^2 == 2}, {w0, w8}, Reals]];
Print["--- B: [Omega,S']=0, Omega(⊥⊥=J_B, w=(w0,w8)), S'=diag(e,e,S) ---"];
Gk = kb[G16]; Us = {Pi -> MatrixExp[Pi Gk], 2 Pi/3 -> MatrixExp[2 Pi/3 Gk], Pi/2 -> MatrixExp[Pi/2 Gk]};
Do[Module[{S = s[[2]], Sp, cm, eqs, sol},
  Sp = {{ee, 0, 0, 0}, {0, ee, 0, 0}, {0, 0, S[[1, 1]], S[[1, 2]]}, {0, 0, S[[2, 1]], S[[2, 2]]}};
  Do[cm = Om[{w0, w8}, sx].(Sp /. ee -> e1) - (Sp /. ee -> e1).Om[{w0, w8}, sx];
   eqs = DeleteCases[Flatten[Simplify[cm]], 0];
   Print[s[[1]], " e=", e1, ": Eintraege ungleich 0: ", If[eqs === {}, "keine -> alle w", Quiet[Solve[eqs == 0, {w0, w8}]]], " ; Kommutator mit J_B-Block verletzt: ", Simplify[sx.S - S.sx] =!= {{0, 0}, {0, 0}}],
   {e1, {1, -1}}]],
 {s, {"J_B" -> sx, "C" -> sz, "J_L" -> Kc, "L8|K" -> kb[L8], "U_pi" -> Simplify[MatrixExp[Pi Gk]], "U_2pi/3" -> Simplify[MatrixExp[2 Pi/3 Gk]], "U_pi/2" -> Simplify[MatrixExp[Pi/2 Gk]]}}];
Print["--- B2: Invarianz unter Permutationen der Moden (A,B,e0,e8) ---"];
Omg = {{dA, gAB, a0, a8}, {gAB, dB, b0, b8}, {a0, b0, d0, gp}, {a8, b8, gp, d8}};
pm[pl_List] := Table[If[pl[[j]] == i, 1, 0], {i, 1, 4}, {j, 1, 4}];
inv[ps_List, extra_List : {}] := Module[{eq},
  eq = DeleteCases[Flatten[Table[Omg - p.Omg.Transpose[p], {p, ps}]], 0];
  Solve[Join[eq, extra] == 0, {gAB, gp, a0, a8, b0, b8, dA, dB, d0, d8}]];
Pi1 = pm[{3, 4, 1, 2}]; Pi3 = pm[{2, 1, 4, 3}];
Print["(i): ", Omg /. First[inv[{Pi1}]]];
Print["(iii): ", Omg /. First[inv[{Pi3}]]];
Print["(i)+(iii): ", Omg /. First[inv[{Pi1, Pi3}]]];
Print["(ii) S4: ", Omg /. First[inv[pm /@ Permutations[{1, 2, 3, 4}]]]];
Print["(i)+w gleich: ", Omg /. First[inv[{Pi1}, {a0 - b0, a8 - b8}]]];
Print["(iii)+w gleich: ", Omg /. First[inv[{Pi3}, {a0 - b0, a8 - b8}]]];
Print["--- B3: Spin-Triade gegen Kern ---"];
H3 = {{0, 1, Sqrt[2]}, {1, 0, Sqrt[2]}, {Sqrt[2], Sqrt[2], 1}};
Print["H382-Matrix Charpoly: ", Factor[CharacteristicPolynomial[H3, lam]], " ; Eigenvektor 3: ", Normalize[First[NullSpace[H3 - 3 IdentityMatrix[3]]]]];
Ok = Om[{1, 1}, sx]; v3 = Normalize[First[NullSpace[Ok - 3 IdentityMatrix[4]]]];
Print["Kern Omega(J_B,(1,1)) Charpoly: ", Factor[CharacteristicPolynomial[Ok, lam]], " ; Eigenvektor 3: ", v3, " ; Gewichte A,B,Kern-Summe: ", {v3[[1]]^2, v3[[2]]^2, v3[[3]]^2 + v3[[4]]^2}];
Vm = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1/Sqrt[2]}, {0, 0, 1/Sqrt[2]}};
Print["V^T Omega V = H382-Matrix: ", Simplify[Transpose[Vm].Ok.Vm] == H3, " ; Omega V = V (V^T Omega V): ", Simplify[Ok.Vm - Vm.(Transpose[Vm].Ok.Vm)] == ConstantArray[0, {4, 3}], " ; Omega q (q=(0,0,1,-1)/Sqrt2) = ", Ok.{0, 0, 1, -1}/Sqrt[2]];
Print["FERTIG"];
