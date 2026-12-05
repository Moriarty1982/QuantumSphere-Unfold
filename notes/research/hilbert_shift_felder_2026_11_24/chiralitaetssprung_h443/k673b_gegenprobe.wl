(* H443 / k673b: Gegenprobe in Wolfram Language (2 Auswertungen: T1 Pauli-Zerlegung; T3 Stoerungsreihe). Ausgabe in k673b_out.txt *)
(* --- Block 1: T1 (Weyl-Darstellung, kein LeviCivita) --- *)
$Assumptions = {m1 > 0, m2 > 0, x > 0, ss \[Element] Reals, th \[Element] Reals};
s0 = IdentityMatrix[2]; sx = PauliMatrix[1]; sy = PauliMatrix[2]; sz = PauliMatrix[3];
kr[a_, b_] := KroneckerProduct[a, b];
g0 = kr[sx, s0]; gi = {kr[I sy, sx], kr[I sy, sy], kr[I sy, sz]};
gm = Prepend[gi, g0]; (* index 1 = gamma^0 *)
g5 = Simplify[I gm[[1]].gm[[2]].gm[[3]].gm[[4]]];
smn[m_, n_] := I/2 (gm[[m + 1]].gm[[n + 1]] - gm[[n + 1]].gm[[m + 1]]);
Ef = Table[g0.smn[0, i], {i, 1, 3}];
Bf = {g0.smn[2, 3], g0.smn[3, 1], g0.smn[1, 2]};
P = {s0, sx, sy, sz}; Pn = {"I", "X", "Y", "Z"};
dec[M_] := DeleteCases[Flatten[Table[{Pn[[a]] <> "(x)" <> Pn[[b]], Simplify[Tr[kr[P[[a]], P[[b]]].M]/4]}, {a, 4}, {b, 4}], 1], {_, 0}];
Print["g5 = ", dec[g5]];
Do[Print["E", i, " = ", dec[Ef[[i]]], "   B", i, " = ", dec[Bf[[i]]]], {i, 3}];
PL = (IdentityMatrix[4] - g5)/2; PR = (IdentityMatrix[4] + g5)/2;
Print["P_L M P_L, P_R M P_R Null fuer alle E,B: ", AllTrue[Join[Ef, Bf], (Simplify[PL.#.PL] === ConstantArray[0, {4, 4}] && Simplify[PR.#.PR] === ConstantArray[0, {4, 4}]) &]];
U5 = Cos[th] IdentityMatrix[4] + I Sin[th] g5; U5d = Cos[th] IdentityMatrix[4] - I Sin[th] g5;
Print["E+iB -> exp(+2 i th)(E+iB) unter exp(i th g5): ", AllTrue[Table[Simplify[TrigToExp[U5d.(Ef[[i]] + I Bf[[i]]).U5 - Exp[2 I th] (Ef[[i]] + I Bf[[i]])]] === ConstantArray[0, {4, 4}], {i, 3}], TrueQ]];
(* --- Block 2: T3 --- *)
X1 = kr[sx, s0]; Y1 = kr[sy, s0];
XX = kr[sx, sx] + kr[sy, sy]; (* chirale Kopplung XX+YY *)
W16 = Sum[kr[Ef[[i]], Ef[[i]]] + kr[Bf[[i]], Bf[[i]]], {i, 3}];
Wd = Sum[kr[kr[sx, PauliMatrix[i]], kr[sx, PauliMatrix[i]]] + kr[kr[sy, PauliMatrix[i]], kr[sy, PauliMatrix[i]]], {i, 1, 3}];
Print["Sum_i (E_i(x)E_i + B_i(x)B_i) = Sum_i (XX+YY)_chi sigma_i(x)sigma_i (Ordnung c1 s1 c2 s2): ", Simplify[W16 - Wd] === ConstantArray[0, {16, 16}]];
sdot = Sum[kr[PauliMatrix[i], PauliMatrix[i]], {i, 1, 3}];
Print["Eigenwerte sigma1.sigma2: ", Eigenvalues[sdot]];
hx = Normalize[{1, 1}]; hm = Normalize[{1, -1}];
Ux = Transpose[{KroneckerProduct[{1, 1}/Sqrt[2], {1, 1}/Sqrt[2]] // Flatten, KroneckerProduct[{1, 1}/Sqrt[2], {1, -1}/Sqrt[2]] // Flatten, KroneckerProduct[{1, -1}/Sqrt[2], {1, 1}/Sqrt[2]] // Flatten, KroneckerProduct[{1, -1}/Sqrt[2], {1, -1}/Sqrt[2]] // Flatten}];
Hchi = m1 kr[sx, s0] + m2 kr[s0, sx] + x ss XX;
Hb = Simplify[ConjugateTranspose[Ux].Hchi.Ux];
Print["H in X-Basis (++,+-,-+,--) = ", MatrixForm[Hb]];
blk = Hb[[{1, 4}, {1, 4}]];
Print["Block {++,--}: ", blk, " ; Eigenwerte: ", Simplify[Eigenvalues[blk]]];
Eplus = x ss + Sqrt[(m1 + m2)^2 + x^2 ss^2];
Print["Reihe E++ = ", Series[Eplus, {x, 0, 4}] // Simplify];
Print["Koeff x^2 = ", Simplify[SeriesCoefficient[Eplus, {x, 0, 2}]], " ; Grenzwert m2->Inf: ", Limit[SeriesCoefficient[Eplus, {x, 0, 2}], m2 -> Infinity, Assumptions -> m1 > 0]];
blk2 = Hb[[{2, 3}, {2, 3}]]; Print["Mischblock {+-,-+}: ", blk2, " Eigenwerte: ", Simplify[Eigenvalues[blk2]]];
Print["Hermitesch (Hchi - ConjugateTranspose, ComplexExpand): ", Simplify[ComplexExpand[Hchi - ConjugateTranspose[Hchi]]] === ConstantArray[0, {4, 4}]];
(* Hinweis: direkter Test Hchi === ConjugateTranspose[Hchi] gibt False (Conjugate[m1] etc. bleiben symbolisch); nur ComplexExpand-Fassung ist aussagekraeftig *)
