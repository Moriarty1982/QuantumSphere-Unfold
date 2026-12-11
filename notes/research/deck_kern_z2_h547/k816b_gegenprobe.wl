(* k816b: Wolfram-Gegenprobe zu k816 (H547), exakt. Schritte 1-3 und 6. Aufruf: wolframscript -file k816b_gegenprobe.wl *)
conj[x_] := Prepend[-Rest[x], First[x]];
mul[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]];
  h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]];
E16 = IdentityMatrix[16]; Id = E16;
Lm[i_] := Transpose[Table[mul[E16[[i + 1]], E16[[k]]], {k, 1, 16}]];
Rm[i_] := Transpose[Table[mul[E16[[k]], E16[[i + 1]]], {k, 1, 16}]];
L8 = Lm[8]; R8 = Rm[8];
Cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . Cm; XX = R8 . Cm; JL = Inverse[L8] . R8; G = -L8/2 - R8;
Z = ConstantArray[0, {16, 16}];
ac[A_, B_] := A . B + B . A;
Print["V0: L8^2+1=0: ", L8 . L8 + Id == Z, "; [L8,R8]=0: ", L8 . R8 == R8 . L8, "; JB^2=1: ", JB . JB == Id, "; JL^2=1: ", JL . JL == Id,
  "; Kern JB=sx: ", JB[[{1, 9}, {1, 9}]] == {{0, 1}, {1, 0}}, "; Kern JL=1: ", JL[[{1, 9}, {1, 9}]] == IdentityMatrix[2], "; Kern Cm=sz: ", Cm[[{1, 9}, {1, 9}]] == {{1, 0}, {0, -1}},
  "; JB G JB^-1 = -G: ", JB . G . JB == -G];
Print["Eigenwerte JB (+1,-1): ", Count[Eigenvalues[JB], 1], ",", Count[Eigenvalues[JB], -1], "; JL: ", Count[Eigenvalues[JL], 1], ",", Count[Eigenvalues[JL], -1]];
(* Schritt 1 *)
rel[name_, i_, j_, k_] := Module[{ep = (Id + j)/2, em = (Id - j)/2},
  Print["S1 ", name, ": i^2=-1: ", i . i == -Id, "; j^2=1: ", j . j == Id, "; k^2=1: ", k . k == Id, "; {i,j}=0: ", ac[i, j] == Z, "; {i,k}=0: ", ac[i, k] == Z, "; {j,k}=0: ", ac[j, k] == Z,
   "; k=+i.j: ", k == i . j, "; k=-i.j(=j.i): ", k == -i . j, "; k e+ k^-1 = e-: ", k . ep . Inverse[k] == em, "; i e+ i^-1 = e-: ", i . ep . Inverse[i] == em]];
rel["(L8,Cm,JB)", L8, Cm, JB]; rel["(R8,Cm,X)", R8, Cm, XX]; rel["(-L8,Cm,JB) k776-Konv.", -L8, Cm, JB];
Print["S1 J_L: [JL,Cm]=0: ", JL . Cm == Cm . JL, "; JL e+ JL^-1 = e+: ", JL . ((Id + Cm)/2) . JL == (Id + Cm)/2, "; = e-: ", JL . ((Id + Cm)/2) . JL == (Id - Cm)/2, "; Kern JL: ", JL[[{1, 9}, {1, 9}]]];
Print["S1 L8 e_a=-e_(a+8) (a=1..7): ", And @@ Table[L8[[All, a + 1]] == -E16[[a + 9]], {a, 1, 7}], "; L8 e0=e8: ", L8[[All, 1]] == E16[[9]],
  "; R8 e_a=+e_(a+8): ", And @@ Table[R8[[All, a + 1]] == E16[[a + 9]], {a, 1, 7}], "; R8 e0=e8: ", R8[[All, 1]] == E16[[9]]];
(* Schritt 2 *)
d[th_] := Cos[th/2] Id - Sin[th/2] L8;
res2 = Table[{t, FullSimplify[d[t] . Cm . d[-t] - (Cos[t] Cm - Sin[t] JB)] == Z, FullSimplify[d[t] . JB . d[-t] - (Cos[t] JB + Sin[t] Cm)] == Z}, {t, {Pi/2, Pi, 1/3, 2}}];
Print["S2 Ad_d (theta=Pi/2,Pi,1/3,2): {theta, AdC, AdJB} ", res2];
Print["S2 d(Pi) = -L8: ", FullSimplify[d[Pi]] == -L8, "; d(Pi/2) = (1-L8)/Sqrt2: ", FullSimplify[d[Pi/2]] == (Id - L8)/Sqrt[2], "; d(Pi/2)^2 = d(Pi): ", FullSimplify[d[Pi/2] . d[Pi/2]] == d[Pi]];
Print["S2 d(Pi) Cm d^-1 = -Cm: ", d[Pi] . Cm . d[-Pi] == -Cm, "; d(Pi) JB d^-1 = -JB: ", d[Pi] . JB . d[-Pi] == -JB];
Print["S2 Kernblock d(Pi/2): ", FullSimplify[d[Pi/2][[{1, 9}, {1, 9}]]], "; d(Pi): ", d[Pi][[{1, 9}, {1, 9}]], "; Kern G: ", G[[{1, 9}, {1, 9}]], "; Richtungen G = L8/2: ", G[[2 ;; 8, 2 ;; 8]] == L8[[2 ;; 8, 2 ;; 8]]/2 ];
Print["S2 S(t)=exp(tG)=(cos(t/2)-sin(t/2)L8)(cos t - sin t R8); Kern: -> exp(-3t/2 L8): d(th)=S(t) <=> t=th/3; Richtungen (G=+L8/2): t' = -th. Exakt: Kern ", FullSimplify[(Cos[t/2] IdentityMatrix[2] - Sin[t/2] {{0, -1}, {1, 0}}) . (Cos[t] IdentityMatrix[2] - Sin[t] {{0, -1}, {1, 0}}) - (Cos[3 t/2] IdentityMatrix[2] - Sin[3 t/2] {{0, -1}, {1, 0}}), Assumptions -> Element[t, Reals]]];
(* Schritt 3 *)
ord[M_] := Module[{n = 1, P = M}, While[P != Id && n < 64, P = P . M; n++]; n];
Print["S3 Ordnung JB: ", ord[JB], "; X: ", ord[XX], "; d(Pi)(=-L8): ", ord[-L8]];
Print["S3 Kernblock-Eigenvektoren JB: ", Eigensystem[{{0, 1}, {1, 0}}], "; d(Pi)|Kern=-L8|Kern: Eigenwerte ", Eigenvalues[{{0, 1}, {-1, 0}}]];
Print["S3 dim ker(M-1), dim ker(M+1) auf S: JB ", Length[NullSpace[JB - Id]], ",", Length[NullSpace[JB + Id]], "; X ", Length[NullSpace[XX - Id]], ",", Length[NullSpace[XX + Id]], "; -L8 ", Length[NullSpace[-L8 - Id]], ",", Length[NullSpace[-L8 + Id]]];
Print["S3 M Cm M^-1: JB -> -Cm: ", JB . Cm . JB == -Cm, "; JB JB JB = JB; -L8: Cm -> -Cm: ", L8 . Cm . Inverse[L8] == -Cm, "; JB -> -JB: ", L8 . JB . Inverse[L8] == -JB];
Print["S3 K(t)=1/(3cos^2 t) bei t=0, Pi/4, -Pi/4, Pi/2: ", {1/(3 Cos[0]^2), 1/(3 Cos[Pi/4]^2), 1/(3 Cos[-Pi/4]^2), "ComplexInfinity (cos=0)"}];
(* Schritt 4 *)
Bp = {1, 1}/Sqrt[2]; Bm = {1, -1}/Sqrt[2]; Bb = Transpose[{Bp, Bm}];
Print["S4 JB in B+-Basis: ", Simplify[Transpose[Bb] . {{0, 1}, {1, 0}} . Bb], "; d(Pi)|Kern in B+-Basis: ", Simplify[Transpose[Bb] . {{0, 1}, {-1, 0}} . Bb]];
(* Schritt 6 *)
F[al_] := Table[Cos[al] E16[[a + 1]] + Sin[al] L8[[All, a + 1]], {a, 1, 7}];
img[M_, al_] := Table[M . v, {v, F[al]}];
phase[M_, al_] := Module[{im = img[M, al], hit = {}, b},
  Do[b = kk Pi/12; If[And @@ Table[Simplify[im[[a]] == Cos[b] E16[[a + 1]] + Sin[b] L8[[All, a + 1]]] || Simplify[im[[a]] == -(Cos[b] E16[[a + 1]] + Sin[b] L8[[All, a + 1]])], {a, 1, 7}], AppendTo[hit, 15 kk]], {kk, 0, 11}]; hit];
Do[Print["S6 Tripel ", tr, " Grad (Auftrag-Phase, exp(al L8)): ", ToString[Map[Function[p, {p[[1]], Table[{a, phase[p[[2]], a Degree]}, {a, tr}]}], {{"JB", JB}, {"X", XX}, {"Cm", Cm}, {"d(Pi)=-L8", -L8}, {"d(Pi/2)", d[Pi/2]}}], InputForm]],
  {tr, {{0, 60, 120}, {30, 90, 150}, {15, 75, 135}}}];
