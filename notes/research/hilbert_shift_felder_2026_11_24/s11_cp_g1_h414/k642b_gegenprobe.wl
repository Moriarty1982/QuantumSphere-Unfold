(* k642b (Gegenprobe zu k642, Test H414): exakt in Wolfram Language.
   Teile: (1) Sedenionen: Vertauschung der Kandidaten Z mit G, R(e8), L(e7), D_theta (symbolisch in theta);
          (2) Fixpunkte m = G m* G^T fuer G = +-1 in der A-invarianten Form;
          (3) induzierte G in der Z3-Eigenbasis (Ue^dagger G Ue^*), Vertraeglichkeit mit T;
          (4) b^2 und reelle Loesungen bei delta = pi/6 -+ phi (signierte Brannen-Wurzeln).
   Aufruf: Inhalt in den Evaluator geben; Print-Ausgaben stehen in k642b_out.txt. *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, x y, h = n/2; a = x[[1 ;; h]]; b = x[[h + 1 ;;]]; c = y[[1 ;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1];
Lop[i_] := Transpose[Table[mul[e[i], e[k]], {k, 0, 15}]];
Rop[i_] := Transpose[Table[mul[e[k], e[i]], {k, 0, 15}]];
L8 = Lop[8]; R8 = Rop[8]; Gop = -L8/2 - R8;
Cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
jcd = {1, 1, 1, 1, -1, -1, -1, -1};
CDO = DiagonalMatrix[Join[jcd, jcd]];
K0 = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]];
Print["(1) Z G Z^T = g G, Z R8 Z^T = zeta R8, Z L7 Z^T = z7 L7 (Z orthogonal, Z^T = Z^-1):"];
Do[nm = pr[[1]]; Z = pr[[2]]; Print[nm, ": ZGZ=G ", Z.Gop.Transpose[Z] == Gop, "; ZGZ=-G ", Z.Gop.Transpose[Z] == -Gop,
   "; ZR8Z=R8 ", Z.R8.Transpose[Z] == R8, "; ZR8Z=-R8 ", Z.R8.Transpose[Z] == -R8,
   "; ZL7Z=L7 ", Z.Lop[7].Transpose[Z] == Lop[7], "; ZL7Z=-L7 ", Z.Lop[7].Transpose[Z] == -Lop[7]],
  {pr, {{"1", IdentityMatrix[16]}, {"C", Cm}, {"CD_O", CDO}, {"CD_O C", CDO.Cm}, {"K0", K0}}}];
Print["(1b) D_theta-Kovarianz symbolisch (theta reell): Z L(u_i(t)) Z^T = s_i L(u_i(thp t)), u_i(t) = cos t e_i + sin t e_(i+8)"];
Lu[i_, t_] := Cos[t] Lop[i] + Sin[t] Lop[i + 8];
Print["C: x_i-Vorzeichen +, thp = -1: ", And @@ Table[Simplify[Cm.Lu[i, t].Cm - Lu[i, -t]] == ConstantArray[0, {16, 16}], {i, 1, 7}]];
Print["CD_O: s_i = (+,+,+,-,-,-,-), thp = +1: ", And @@ Table[Simplify[CDO.Lu[i, t].CDO - jcd[[i + 1]] Lu[i, t]] == ConstantArray[0, {16, 16}], {i, 1, 7}]];
Print["K0: K0 L(e_i) K0 = -R(e_i) (i>0)? ", And @@ Table[K0.Lop[i].K0 == -Rop[i], {i, 1, 15}], "; Rest K0 L(u_1(t)) K0 -+ L(u_1(+-t)) nicht null: ",
  Simplify[K0.Lu[1, t].K0 - Lu[1, t]] =!= ConstantArray[0, {16, 16}]];
Print["Z = 1, Z = C, CD_O commutieren/antikommutieren mit L8: ", {Cm.L8.Cm == -L8, CDO.L8.CDO == L8}];
(* (2) Fixpunkte *)
Print["(2) A-invariante komplex-symmetrische Form m = {{f,b,c},{b,d,-b},{c,-b,f}}, f,d,b,c komplex"];
mm = {{f1 + I f2, b1 + I b2, c1 + I c2}, {b1 + I b2, d1 + I d2, -(b1 + I b2)}, {c1 + I c2, -(b1 + I b2), f1 + I f2}};
Do[Print["G = ", g, ": Loesung von m = G m* G^T: ",
   Solve[Thread[Flatten[Im[ComplexExpand[mm - g Conjugate[mm] g]]] == 0], {f2, d2, b2, c2}]] , {g, {1, -1}}];
Print["G = diag(e^{i a1}, e^{i a2}, e^{i a3}): m = D R D, D = diag(e^{i a_k/2}); A-vertraeglich nur a1 = a3. Messneutral nur G = e^{i a} 1 (Python, k642 Teil A3)."];
(* (3) Z3-Eigenbasis *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; A = {{0, 0, -1}, {0, 1, 0}, {-1, 0, 0}};
w = Exp[2 Pi I/3];
es = Eigensystem[T];
ord = Flatten[Table[Position[es[[1]], v][[1]], {v, {1, w, w^2}}]];
Ue = Transpose[(Normalize /@ es[[2]])[[ord]]];
Print["Eigenwerte von T in der Reihenfolge (1, w, w^2): ", es[[1]][[ord]] // Simplify, "; Ue unitaer: ", Simplify[ConjugateTranspose[Ue].Ue] == IdentityMatrix[3]];
Gm[g_] := FullSimplify[ConjugateTranspose[Ue].g.Conjugate[Ue]];
A21 = A; A23 = {{0, 0, 1}, {0, 1, 0}, {1, 0, 0}}; A6 = {{1, 0, 0}, {0, 0, -1}, {0, -1, 0}}; A4 = {{-1, 0, 0}, {0, 0, -1}, {0, 1, 0}};
Do[nm = pr[[1]]; g = pr[[2]]; Print["G = ", nm, " = ", g, ";  G' = Ue^+ G Ue^* = ", Gm[g], ";  G T G^-1 = T: ", g.T.Inverse[g] == T,
   ";  G T G^-1 = T^-1: ", g.T.Inverse[g] == Inverse[T], ";  G A G^-1 = A: ", g.A.Inverse[g] == A],
  {pr, {{"+1", IdentityMatrix[3]}, {"-1", -IdentityMatrix[3]}, {"A21 (= A von N-hat, R#21, M = refl rho)", A21}, {"A23 (R#23, M = refl rho)", A23}, {"A6 (R#6, M = C)", A6}, {"A4 (R#4, M = C)", A4}}}];
Print["Dimension {A-invariante komplex-symmetrische m mit m = G m* G^T}: G = A21 (linear A-Invarianz zusaetzlich): ",
  Solve[Thread[Flatten[Join[Re[ComplexExpand[mm - A21.Conjugate[mm].Transpose[A21]]], Im[ComplexExpand[mm - A21.Conjugate[mm].Transpose[A21]]]]] == 0], {f2, d2, b2, c2}]];
(* (4) b^2 und reelle Loesungen *)
x = 395773407/10^10;
roots[d_] := Table[1 + Sqrt[2] Cos[d + 2 Pi k/3], {k, 0, 2}];
b2of[d_] := Module[{r = roots[d], rs, a, c}, rs = SortBy[N[r, 40], Abs]; a = Total[rs]/3; c = rs[[1]] - a; ((rs[[2]] - rs[[3]])^2 - c^2)/8];
Print["b^2 bei delta = pi/6 - phi: ", N[b2of[Pi/6 - x], 12], ";  bei delta = pi/6 + phi: ", N[b2of[Pi/6 + x], 12]];
Print["geschlossen cos(d) cos(d + pi/3): ", N[Cos[Pi/6 - x] Cos[Pi/6 - x + Pi/3], 12], ", ", N[Cos[Pi/6 + x] Cos[Pi/6 + x + Pi/3], 12]];
Print["b^2 am Baum d = pi/6 exakt: ", Simplify[Cos[Pi/6] Cos[Pi/6 + Pi/3]]];
realSol[d_] := Block[{rs = SortBy[N[roots[d], 40], Abs], r0, r1, r2, ff, cc, bb, sol},
  {r0, r1, r2} = rs;
  sol = Solve[{ff + cc == r0, (ff - cc) + ff == r1 + r2, (ff - cc) ff - 2 bb^2 == r1 r2}, {ff, cc, bb}];
  sol];
(* Block auf span{(1,0,-1)/sqrt2,(0,1,0)}: M u = ((f-c)u ... ) Spur 2f - c, Det (f-c) f - 2 b^2 *)
Do[Print["delta = ", pr[[1]], ": reelle Loesungen (signierte Wurzeln, f = d, w-Bedingung): ", Chop[realSol[pr[[2]]], 10^-12]], {pr, {{"pi/6 - phi", Pi/6 - x}, {"pi/6 + phi", Pi/6 + x}}}];
Print["Pruefung Block-Formel gegen Eigenwerte (delta = pi/6 - phi): ",
  Block[{sol = realSol[Pi/6 - x][[1]], M, ff, bb, cc}, M = {{ff, bb, cc}, {bb, ff, -bb}, {cc, -bb, ff}} /. sol; Sort[N[Eigenvalues[M]]] - Sort[N[roots[Pi/6 - x]]] // Chop]];
