(* k736b (Gegenprobe zu k736, Test H505): K1 exakt (symbolische theta, delta, symbolische Vektoren) und K2-Reste fuer S, T, C (Fassungen (i), (ii)). Ohne Urteil.
   Eingabe: exakte L_Z(e_j) (j=1,2) aus der sympy-Fassung von k735c/k732 (EXc, normiert ||L(e_j)||=2), von Python exportiert; sonst unabhaengig. *)
conjS[x_] := Join[{First[x]}, -Rest[x]];
smul[x_List, y_List] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[{x[[1]]*y[[1]]}]]; h = n/2;
  a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[smul[a, c] - smul[conjS[d], b], smul[d, a] + smul[b, conjS[c]]]];
uF[th_, q_] := Join[Cos[th] q, Sin[th] q];
ps = Join[{0}, Array[pp, 7]]; qs = Join[{0}, Array[qq, 7]];
Pex = smul[uF[ta, ps], uF[tb, qs]];
cr = smul[ps, qs]; cr[[1]] = 0;
pq = ps . qs;
pred = uF[-(ta + tb), cr]; pred[[1]] += -pq Cos[ta - tb]; pred[[9]] += -pq Sin[tb - ta];
Print["K1 exakt allgemein: Rest aller 16 Komponenten: ", Union[Simplify[Expand[Pex - pred]]]];
(* Lagen: n = e_i; (N) e1,e2,e4; (G+) e1,e2,e3 (e1 e2 = +e3); (G-) e1,e2,-e3 *)
bas[i_] := UnitVector[16, i + 1];
Lagen = <|"N" -> {bas[1], bas[2], bas[4]}, "G+" -> {bas[1], bas[2], bas[3]}, "G-" -> {bas[1], bas[2], -bas[3]}|>;
Do[
 trip = Lagen[ln];
 U = Table[uF[2 Pi k/3 - del, Take[trip[[k + 1]], 8]], {k, 0, 2}];
 Print["Lage ", ln, ":"];
 Do[
  P = smul[U[[a + 1]], U[[b + 1]]]; Pba = smul[U[[b + 1]], U[[a + 1]]];
  kern = Simplify[{P[[1]], P[[9]]}];
  If[a != b,
   anti = Simplify[Expand[P + Pba]]; thc = -(2 Pi a/3 - del + 2 Pi b/3 - del);
   nab = Take[smul[trip[[a + 1]], trip[[b + 1]]], 8];
   predP = Join[Cos[thc] nab, Sin[thc] nab];
   Print["  (", a, ",", b, ") Kern = ", kern, "; U_aU_b + U_bU_a = ", Union[anti], "; Rest gegen u(-(ta+tb), na nb): ", Union[Simplify[P - predP]]],
   Print["  (", a, ",", a, ") Kern = ", kern, "; Nicht-Kern = ", Union[Simplify[ReplacePart[P, {1 -> 0, 9 -> 0}]]]]],
  {a, 0, 2}, {b, 0, 2}], {ln, Keys[Lagen]}];
(* ---------------- K2 exakt ---------------- *)
LS1 = {{0, 0, -I}, {0, 0, I}, {I, -I, 0}};
LS2 = {{0, -2/3*3^(1/2)*I, (1/3)*3^(1/2)*I}, {(2/3)*3^(1/2)*I, 0, (1/3)*3^(1/2)*I}, {-1/3*3^(1/2)*I, -1/3*3^(1/2)*I, 0}};
LT1 = {{-2/3*3^(1/2), 0, -1/3*3^(1/2)}, {0, (2/3)*3^(1/2), -1/3*3^(1/2)}, {-1/3*3^(1/2), -1/3*3^(1/2), 0}};
LT2 = {{-2/3, 2/3, 1/3}, {2/3, -2/3, -1/3}, {1/3, -1/3, 4/3}};
LC1 = {{-1/3*6^(1/2), 0, (1/3)*6^(1/2)}, {0, (1/3)*6^(1/2), (1/3)*6^(1/2)}, {(1/3)*6^(1/2), (1/3)*6^(1/2), 0}};
LC2 = {{-1/3*2^(1/2), -2/3*2^(1/2), -1/3*2^(1/2)}, {-2/3*2^(1/2), -1/3*2^(1/2), (1/3)*2^(1/2)}, {-1/3*2^(1/2), (1/3)*2^(1/2), (2/3)*2^(1/2)}};
Ls = <|"S" -> {LS1, LS2}, "T" -> {LT1, LT2}, "C" -> {LC1, LC2}|>;
Dd = {{1/Sqrt[2], 1/Sqrt[6]}, {-1/Sqrt[2], 1/Sqrt[6]}, {0, -2/Sqrt[6]}};
LZ[z_, k_] := Dd[[k + 1, 1]] Ls[z][[1]] + Dd[[k + 1, 2]] Ls[z][[2]];
Print["||L_Z(e_j)||_HS: ", Table[Simplify[Sqrt[Tr[ConjugateTranspose[m] . m]]], {z, Keys[Ls]}, {m, Ls[z]}]];
jm[a_, b_] := Module[{M = ConstantArray[0, {3, 3}]}, M[[a + 1, b + 1]] = I; M[[b + 1, a + 1]] = -I; M];
Tn = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; T2 = Tn . Tn; One = IdentityMatrix[3];
CS = Tn + T2; UT = I (Tn - T2);
vecm[M_] := Join[Flatten[Re[M]], Flatten[Im[M]]];
hsr[A_, B_] := Simplify[vecm[A] . vecm[B]];
restrel[P_, mats_] := Module[{G, rhs, c, res},
  G = Table[hsr[x, y], {x, mats}, {y, mats}]; rhs = Table[hsr[x, P], {x, mats}];
  c = PseudoInverse[G] . rhs // Simplify; res = vecm[P] - Sum[c[[i]] vecm[mats[[i]]], {i, Length[mats]}];
  Simplify[Sqrt[Simplify[res . res]]/Sqrt[hsr[P, P]]]];
Bm = {One, jm[0, 1], jm[1, 2], jm[0, 2]};   (* aus K1: aufgetretene Bilder, Kopie 1 der Lagen, delta /= 0 *)
Fass = <|"(i) B" -> Bm, "(ii-a) B + U~" -> Append[Bm, UT], "(ii-c) spurfrei: J's + {T+T^2, U~}" -> Join[Rest[Bm], {CS, UT}],
   "(ii-d) B + {1,T+T^2,U~}" -> Join[Bm, {CS, UT}]|>;
Do[Print[fn, " (Zeilen S,T,C; Spalten k=0,1,2; relativer Rest): ", Table[Table[restrel[LZ[z, k], Fass[fn]], {k, 0, 2}], {z, Keys[Ls]}]], {fn, Keys[Fass]}];
opp[k_] := Complement[{0, 1, 2}, {k}];
Do[{zn, zm} = pr; Print["(iii) kantenweise J_opp(k) + ", zn, ": ", Table[Table[restrel[LZ[z, k], Join[{jm @@ opp[k]}, zm]], {k, 0, 2}], {z, Keys[Ls]}]],
 {pr, {{"keine", {}}, {"U~", {UT}}, {"{1,U~}", {One, UT}}, {"{T+T^2,U~}", {CS, UT}}, {"{1,T+T^2,U~}", {One, CS, UT}}}}];
