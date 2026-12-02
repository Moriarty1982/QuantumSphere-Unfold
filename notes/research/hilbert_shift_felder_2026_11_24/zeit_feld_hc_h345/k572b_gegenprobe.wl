(* k572b: Gegenprobe zu k572 (Test H345), exakt. Unabhaengig aufgebaut. *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1];
Lm[i_] := Transpose[Table[mul[e[i], e[j]], {j, 0, 15}]];
Rm[i_] := Transpose[Table[mul[e[j], e[i]], {j, 0, 15}]];
L8 = Lm[8]; R8 = Rm[8]; G = -L8/2 - R8; id = IdentityMatrix[16]; T8 = -L8 . R8; A8 = L8 . G;
out = {};
Block[{Print = (AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {##}]] &)},
 Print["== Grundkontrollen =="];
 Print["L8 G = 1/2 + T8: ", A8 === id/2 + T8, " | L8 = T8 R8: ", L8 === T8 . R8, " | Diagonale T8: ", Diagonal[T8]];
 Print["== Teil A =="];
 S[t_] := MatrixExp[t G];
 f0 = Join[{2, 1, -3, 2, 5, -1, 4, 3}, ConstantArray[0, 8]];
 Ap[x0_, x8_] := a S[c x0] . MatrixExp[c x8 A8] . f0; Bm[x0_, x8_] := b S[-c x0] . MatrixExp[-c x8 A8] . f0;
 f = Ap[x0, x8] + Bm[x0, x8];
 Print["D_theta f = d0 f + L8 d8 f (homogen in x_i): ", FullSimplify[D[f, x0] + L8 . D[f, x8]] === ConstantArray[0, 16]];
 pk = DiagonalMatrix[ReplacePart[ConstantArray[0, 16], {1 -> 1, 9 -> 1}]]; pd = id - pk;
 zK = FullSimplify[((pk . Ap[x0, x8]) . (pk . Ap[x0, x8]) - (pk . Bm[x0, x8]) . (pk . Bm[x0, x8]))/((pk . Ap[x0, x8]) . (pk . Ap[x0, x8]) + (pk . Bm[x0, x8]) . (pk . Bm[x0, x8])) /. b -> a];
 zD = FullSimplify[((pd . Ap[x0, x8]) . (pd . Ap[x0, x8]) - (pd . Bm[x0, x8]) . (pd . Bm[x0, x8]))/((pd . Ap[x0, x8]) . (pd . Ap[x0, x8]) + (pd . Bm[x0, x8]) . (pd . Bm[x0, x8])) /. b -> a];
 Print["z(x8) aus dem reellen Feld (a = b): Kern ", zK, " ; Richtungen ", zD];
 Print["Verschiebung: Ap(x8 + s) = Exp[c s (1/2 + T8)] Ap(x8): ", FullSimplify[Ap[x0, x8 + s] - MatrixExp[c s A8] . Ap[x0, x8]] === ConstantArray[0, 16],
  " ; Eigenwerte von 1/2 + T8: ", Tally[Eigenvalues[A8]]];
 Print["== Teil B =="];
 Jh = -I R8; Pp = (id + Jh)/2; Pm = (id - Jh)/2;
 Kp = Sqrt[(1 + m)/2] Pp + Sqrt[(1 - m)/2] Pm; Km = Sqrt[(1 - m)/2] Pp + Sqrt[(1 + m)/2] Pm;
 Print["Kp^+ Kp + Km^+ Km = 1: ", FullSimplify[ConjugateTranspose[Kp] . Kp + ConjugateTranspose[Km] . Km, 0 < m < 1] === id];
 psi = Kp . f0;
 Print["Gewicht p(+) auf reellem F0: ", FullSimplify[Conjugate[psi] . psi/(f0 . f0), 0 < m < 1]];
 Print["Im(Kp F0)/|Re| gegen -eps R8 F0 mit eps = (Sqrt[1+m]-Sqrt[1-m])/(Sqrt[1+m]+Sqrt[1-m]): ",
  FullSimplify[(Sqrt[(1 + m)/2] - Sqrt[(1 - m)/2])/(Sqrt[(1 + m)/2] + Sqrt[(1 - m)/2]) - Tanh[ArcTanh[m]/2], 0 < m < 1] === 0,
  " ; Kp F0 = ((s1+s2)/2) F0 - I ((s1-s2)/2) R8 F0: ", FullSimplify[psi - ((Sqrt[(1 + m)/2] + Sqrt[(1 - m)/2])/2 f0 - I (Sqrt[(1 + m)/2] - Sqrt[(1 - m)/2])/2 R8 . f0), 0 < m < 1] === ConstantArray[0, 16]];
 Print["R8 F0 senkrecht auf F0: ", (R8 . f0) . f0 === 0, " ; R8 F0 in der zweiten Haelfte: ", (R8 . f0)[[;; 8]] === ConstantArray[0, 8]];
 Print["z nach K+ : ", FullSimplify[(Conjugate[psi] . (Jh . psi))/(Conjugate[psi] . psi), 0 < m < 1]];
 Print["== Teil C =="];
 zz[k_] := Tanh[k mu]; mm = Tanh[mu];
 step[P_] := Module[{Q = <||>}, KeyValueMap[Function[{k, w}, Q[k + 1] = Lookup[Q, k + 1, 0] + w (1 + mm zz[k])/2; Q[k - 1] = Lookup[Q, k - 1, 0] + w (1 - mm zz[k])/2], P]; Q];
 P = <|0 -> 1|>; ok = True; okp = True;
 Do[P = step[P];
  KeyValueMap[Function[{k, w}, Module[{u = (n + k)/2, d = (n - k)/2, bp, bm}, bp = Binomial[n, u] ((1 + mm)/2)^u ((1 - mm)/2)^d; bm = Binomial[n, u] ((1 - mm)/2)^u ((1 + mm)/2)^d;
      ok = ok && (FullSimplify[w - (bp + bm)/2] === 0); okp = okp && (FullSimplify[bp/(bp + bm) - (1 + zz[k])/2] === 0)]], P], {n, 1, 6}];
 Print["Kette = Gemisch zweier Binomialverteilungen, symbolisch in mu, n = 1..6: ", ok, " ; (1+z)/2 = bedingte Wahrscheinlichkeit des Zweigs: ", okp];
 Print["Gewichte als Doob-Transformation: (1 + m z_k)/2 - Cosh[(k+1) mu]/(2 Cosh[mu] Cosh[k mu]) = ", FullSimplify[(1 + Tanh[mu] Tanh[k mu])/2 - Cosh[(k + 1) mu]/(2 Cosh[mu] Cosh[k mu])]];
 Print["== Teil D =="];
 Print["[Kp, S(th)] = 0: ", FullSimplify[Kp . S[th] - S[th] . Kp] === 0 id];
 Print["== Teil E =="];
 gen[MB_] := Module[{X = Array[x, {16, 16}], eqs, sol, vars},
   eqs = Flatten[Join[Table[X . MB[[i]] - MB[[i]] . X - MB[[i + 8]], {i, 1, 7}], {X . MB[[8]] - MB[[8]] . X}]];
   vars = Flatten[X]; sol = Solve[Thread[eqs == 0], vars];
   {Length[sol], X /. First[sol]}];
 LB = Table[Lm[i], {i, 1, 15}]; RB = Table[Rm[i], {i, 1, 15}];
 {nl, XL} = gen[LB]; freeL = Variables[XL];
 Print["Linksmultiplikation: Loesungen ", nl, " ; freie Parameter: ", Length[freeL], " ; X - G = ", If[Length[freeL] == 1, FullSimplify[(XL - G)/freeL[[1]]] === id, "?"], " (Vielfaches der Eins)"];
 {nr, XR} = gen[RB]; freeR = Variables[XR]; Kc = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]];
 Print["Rechtsmultiplikation: freie Parameter: ", Length[freeR], " ; X - K G K Vielfaches der Eins: ", If[Length[freeR] == 1, FullSimplify[(XR - Kc . G . Kc)/freeR[[1]]] === id, "?"]];
 unit[A_] := -A . Inverse[MatrixPower[Transpose[A] . A, 1/2]];
 Print["Polar-Einheit von G = R8: ", unit[G] === R8, " ; von K G K = -L8: ", unit[Kc . G . Kc] === -L8, " ; K R8 K = -L8: ", Kc . R8 . Kc === -L8];
 Print["== Teil F =="];
 beta = 5494056/10^7; mM = 2 beta/(1 + beta^2);
 Print["c sigma Richtungen = ArcTanh[m] = ", N[ArcTanh[mM], 8], " ; Kern = ", N[ArcTanh[mM]/3, 8], " ; 2 ArcTanh[beta] = ", N[2 ArcTanh[beta], 8]];
];
StringRiffle[out, "\n"]
