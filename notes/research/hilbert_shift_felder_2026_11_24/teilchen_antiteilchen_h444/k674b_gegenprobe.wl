(* k674b (H444) Gegenprobe in Wolfram Language. Bloecke 1-3 einzeln ausgefuehrt (stateless Kernel, jeder Block wiederholt die Basisdefinitionen). *)
(* Basis (jeder Block) *)
X = PauliMatrix[1]; Y = PauliMatrix[2]; Z = PauliMatrix[3]; I2 = IdentityMatrix[2];
kr = KroneckerProduct;
g0 = kr[X, I2]; gi = Table[kr[I Y, PauliMatrix[i]], {i, 3}]; gam = Prepend[gi, g0];
sm[m_, n_] := I/2 (gam[[m + 1]].gam[[n + 1]] - gam[[n + 1]].gam[[m + 1]]);
Ef = Table[g0.sm[0, i], {i, 3}]; jk = {{2, 3}, {3, 1}, {1, 2}}; Bf = Table[g0.sm[jk[[i, 1]], jk[[i, 2]]], {i, 3}];
Print["E_i = -Y(x)s_i: ", And @@ Table[Ef[[i]] == -kr[Y, PauliMatrix[i]], {i, 3}], "; B_i = X(x)s_i: ", And @@ Table[Bf[[i]] == kr[X, PauliMatrix[i]], {i, 3}]];

(* ---- T1 symbolisch ---- *)
Clear[m1, m2, x, s];
Hchi = m1 kr[X, I2] + m2 kr[I2, X] + x s (kr[X, X] + kr[Y, Y]);
Ux = {{1, 1}, {1, -1}}/Sqrt[2]; U4 = kr[Ux, Ux];
Hxb = Simplify[ConjugateTranspose[U4].Hchi.U4];
Print["H in X-Basis: ", MatrixForm[Hxb]];
sec = Hxb[[{2, 3}, {2, 3}]]; Print["Mischsektor: ", sec // MatrixForm, "; Kopplung zu |++>,|-->: ", Hxb[[{2, 3}, {1, 4}]]];
ev = Eigenvalues[sec]; Print["Eigenwerte Mischsektor: ", Simplify[ev, Assumptions -> {Element[{m1, m2, x, s}, Reals]}]];
Print["Differenz zur Formel -s x +- Sqrt[(m1-m2)^2+s^2 x^2] (als Mengen): ",
  FullSimplify[Sort[ev /. {m1 -> 3, m2 -> 1, x -> 1/5, s -> 1}] - Sort[{-s x + Sqrt[(m1 - m2)^2 + s^2 x^2], -s x - Sqrt[(m1 - m2)^2 + s^2 x^2]} /. {m1 -> 3, m2 -> 1, x -> 1/5, s -> 1}]]];
Print["Gleichmasse m1=m2=m: ", Simplify[Eigenvalues[sec /. m2 -> m1], Assumptions -> {m1 > 0, x > 0, s \[Element] Reals}]];
(* Spinteil: sigma1.sigma2 *)
sdot = Sum[kr[PauliMatrix[i], PauliMatrix[i]], {i, 3}]; Print["Eigenwerte s1.s2: ", Eigenvalues[sdot]];
(* Vollcheck 16x16: Spektrum aus (4x4 chi mit s=1) x3 und s=-3 *)
op16[c1_, s1_, c2_, s2_] := kr[c1, s1, c2, s2];
W16 = Sum[op16[-Y, PauliMatrix[i], -Y, PauliMatrix[i]] + op16[X, PauliMatrix[i], X, PauliMatrix[i]], {i, 3}];
H16 = Simplify[(m1 op16[X, I2, I2, I2] + m2 op16[I2, I2, X, I2]) + x W16];
chk = H16 /. {m1 -> 3, m2 -> 1, x -> 1/5};
spec16 = Sort[N[Eigenvalues[chk], 15]];
specchi = Sort[N[Join[Flatten[Table[Eigenvalues[(Hchi /. {m1 -> 3, m2 -> 1, x -> 1/5, s -> 1})], {3}]], Eigenvalues[Hchi /. {m1 -> 3, m2 -> 1, x -> 1/5, s -> -3}]], 15]];
Print["16x16 Spektrum gegen chi-Bloecke (3x s=1, 1x s=-3): max Abweichung ", Max[Abs[spec16 - specchi]]];
Print["Reihe oberer Zweig E=-s x+Sqrt[D^2+s^2x^2]: ", Series[-s x + Sqrt[Dd^2 + s^2 x^2], {x, 0, 2}]];
(* ---- T2 ---- *)
Cc = I gam[[3]]; Print["Cc = i g2 = ", MatrixForm[Cc], "; Cc = -Y(x)s_y: ", Cc == -kr[Y, Y], "; Cc symmetrisch: ", Cc == Transpose[Cc], "; Cc.Cc = 1: ", Cc.Cc == IdentityMatrix[4]];
Print["Cc Conjugate[g^mu] Cc^-1 = -g^mu (mu=0..3): ", Table[Simplify[Cc.Conjugate[gam[[k]]].Inverse[Cc]] == -gam[[k]], {k, 4}]];
cn[M_] := Transpose[ConjugateTranspose[Cc].M.Cc];
sgn[M_] := Which[cn[M] == M, "+M", cn[M] == -M, "-M", True, "weder"];
Print["c-Zahl-Bilinear des Cc-Bilds: 1: ", sgn[IdentityMatrix[4]], "; g0: ", sgn[g0], "; E_i: ", Table[sgn[Ef[[i]]], {i, 3}], "; B_i: ", Table[sgn[Bf[[i]]], {i, 3}], "; Sigma_i: ", Table[sgn[kr[I2, PauliMatrix[i]]], {i, 3}]];
opc[M_] := Cc.Conjugate[M].Inverse[Cc];
Print["(Cc^+ M Cc)^T == Cc M* Cc^-1: ", And @@ (Table[cn[M] == opc[M], {M, Join[Ef, Bf, {g0}]}])];
Print["Hole-Abbildung -Cc O* Cc^-1: g0 -> ", -opc[g0] == g0, " (= +g0); E_i -> -E_i: ", Table[-opc[Ef[[i]]] == -Ef[[i]], {i, 3}], "; B_i -> -B_i: ", Table[-opc[Bf[[i]]] == -Bf[[i]], {i, 3}]];
(* symbolische Zustaende: phi = beliebig, <psi^c|E|psi^c> = <phi|E|phi> *)
phi = Array[a, 4]; psic = Cc.Conjugate[phi];
Print["Symbolisch: <psi^c|E_i|psi^c> - <phi|E_i|phi> (ComplexExpand, a_k = u_k + I w_k): ",
  Table[Simplify[ComplexExpand[Conjugate[psic].Ef[[i]].psic - Conjugate[phi].Ef[[i]].phi, Array[a, 4]]], {i, 3}]];
Print["Symbolisch: B_i: ", Table[Simplify[ComplexExpand[Conjugate[psic].Bf[[i]].psic - Conjugate[phi].Bf[[i]].phi, Array[a, 4]]], {i, 3}], "; g0: Summe (c-Zahl-Bilinear + Original) = ", Simplify[ComplexExpand[Conjugate[psic].g0.psic + Conjugate[phi].g0.phi, Array[a, 4]]]];
(* Zwei-Paar: Cc-Modell Hc = H0 - W *)
Hh[M_] := -opc[M];
HC = m1 kr[X, I2, IdentityMatrix[4]] + m2 kr[IdentityMatrix[4], Hh[g0]] + x Sum[kr[Ef[[i]], Hh[Ef[[i]]]] + kr[Bf[[i]], Hh[Bf[[i]]]], {i, 3}];
(* Ordnung: kr[(c1 s1),(c2 s2)] = kr[c1,s1,c2,s2] *)
HA = m1 kr[X, I2, IdentityMatrix[4]] + m2 kr[IdentityMatrix[4], g0] + x Sum[kr[Ef[[i]], Ef[[i]]] + kr[Bf[[i]], Bf[[i]]], {i, 3}];
HA0 = m1 kr[X, I2, IdentityMatrix[4]] + m2 kr[IdentityMatrix[4], g0];
Print["H_C(Hole-Abbildung) == H0 - W symbolisch: ", Simplify[HC - (HA0 - (HA - HA0))] === ConstantArray[0, {16, 16}]];
(* Cc-Sektor Eigenwerte |++>,|--> *)
Hc4 = Simplify[ConjugateTranspose[U4].(m1 kr[X, I2] + m2 kr[I2, X] - x s (kr[X, X] + kr[Y, Y])).U4];
Print["Cc-Sektor {|++>,|-->}: ", Hc4[[{1, 4}, {1, 4}]] // MatrixForm, "; Eigenwerte: ", Simplify[Eigenvalues[Hc4[[{1, 4}, {1, 4}]]], Assumptions -> {m1 > 0, m2 > 0, x > 0, s \[Element] Reals}]];
Print["Reihe Cc ++-Zweig (m1=m2=m->M=2m): ", Series[-s x + Sqrt[M^2 + s^2 x^2], {x, 0, 2}]];
(* ---- T3 symbolisch: A, m1=m2=m, Spin uu (s=1): Sektor {|+->,|-+>} ---- *)
Clear[m, x, t];
Hs = {{-x, x}, {x, -x}}; (* aus Block T1 mit D=0, s=1 *)
U = MatrixExp[-I Hs t]; psi = U.{1, 0};
Xs1 = {{0, 1}, {1, 0}}; (* X1 in Sektorbasis |+->,|-+>: X1 = diag(+1,-1) *) 
X1 = {{1, 0}, {0, -1}}; X2 = -X1;
b1 = Simplify[ComplexExpand[Conjugate[psi].X1.psi]]; b2 = Simplify[ComplexExpand[Conjugate[psi].X2.psi]];
Print["<B1_z> = <X1> = ", b1, "; <B2_z> = <X2> = ", b2, "; u1 = ", Simplify[b1^2], "; u2 = ", Simplify[b2^2], "; B1+B2 = ", Simplify[b1 + b2], "; u_sum(roh) = ", Simplify[(b1 + b2)^2], "; u_sum(Feld-) = ", Simplify[(b1 - b2)^2]];
Print["E_i im Sektor: <Y1> = 0 exakt, weil Y1 |+-> -> |--> ausserhalb des Sektors: ", Simplify[ConjugateTranspose[U4].kr[Y, I2].U4][[{2, 3}, {2, 3}]]];
