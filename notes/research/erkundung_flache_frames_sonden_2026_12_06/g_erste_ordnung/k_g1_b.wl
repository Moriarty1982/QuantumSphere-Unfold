(* Punkt 94: g(t) in erster Ordnung in C, exakt mit Ci/Si. g1 = m_B8(x) + i [F, m(x)]_B8, F = C̄ I0 + D Ic + E/2 Is *)
S = {{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
tau = {0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
A = S/Sqrt[15]; Cm = DiagonalMatrix[tau]/4; Id = IdentityMatrix[16];
Cb = (Cm - A.Cm.A)/2; Dm = (Cm + A.Cm.A)/2; Em = Cm.A - A.Cm;
cm[X_, Y_] := X.Y - Y.X;
Print["Symmetrisch C̄, D, E: ", {SymmetricMatrixQ[Cb], SymmetricMatrixQ[Dm], SymmetricMatrixQ[Em]}];
Table[Print["B = e", b, ": [C̄,D]_B8 = ", cm[Cb,Dm][[b+1,9]], ", [C̄,E/2]_B8 = ", Simplify[cm[Cb,Em/2][[b+1,9]]], ", [D,E/2]_B8 = ", Simplify[cm[Dm,Em/2][[b+1,9]]], "; m_B8: C̄ ", Cb[[b+1,9]], ", D ", Dm[[b+1,9]], ", E/2 ", Em[[b+1,9]]/2], {b, {1, 10, 15}}];
Ic = Integrate[Cos[2 (s - 1/2)]/s^3, {s, 1/2, t}, Assumptions -> t > 1/2];
Is = Integrate[Sin[2 (s - 1/2)]/s^3, {s, 1/2, t}, Assumptions -> t > 1/2];
Print["I_c(t) = ", FullSimplify[Ic, t > 1/2] // InputForm];
Print["I_s(t) = ", FullSimplify[Is, t > 1/2] // InputForm];
I0 = 2 - 1/(2 t^2); x = t - 1/2;
img = Simplify[(cm[Cb,Dm] (I0 Cos[2x] - Ic) + cm[Cb,Em/2] (I0 Sin[2x] - Is) + cm[Dm,Em/2] (Ic Sin[2x] - Is Cos[2x]))[[2,9]]];
Print["Im g1(t) = ", img // InputForm];
Print["Re g1 = m_B8 = ", FullSimplify[(Cb + Dm Cos[2x] + Em/2 Sin[2x])[[2,9]]]];
Do[Print["t = ", tt, ": Im g1 = ", N[img /. t -> tt, 8]], {tt, {1, 2, 2.42}}]
