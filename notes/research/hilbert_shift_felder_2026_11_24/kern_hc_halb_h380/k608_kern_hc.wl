(* k608 (Test H380): Ist der Kernanteil 1/2 (Kern bei 45 Grad, Z2) die faire Haelfte eines HC des Bestands?
   Vorab: Vorab_H380.md (Commit 613efd1). Sedenionen mit dem Produkt aus k253/k550. Ausgabe: k608_out.txt *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]]; Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
n = 16; id = IdentityMatrix[n]; z0 = ConstantArray[0, {n, n}];
lop[x_] := Transpose[Table[mul[x, UnitVector[n, j]], {j, n}]];
rop[x_] := Transpose[Table[mul[UnitVector[n, j], x], {j, n}]];
L8 = lop[UnitVector[n, 9]]; R8 = rop[UnitVector[n, 9]];
G = -L8/2 - R8; J = Inverse[L8].R8;
CC = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
KK = Transpose[Table[cj[UnitVector[n, j]], {j, n}]];
S6 = Simplify[MatrixExp[Pi/6 G]]; S3 = Simplify[MatrixExp[Pi/3 G]]; XT = Simplify[S3.CC];
c3 = Cos[2 Pi/3]; s3 = Sin[2 Pi/3]; PSI = IdentityMatrix[n];
Do[PSI[[i, i]] = c3; PSI[[i, 8 + i]] = -s3; PSI[[8 + i, i]] = s3; PSI[[8 + i, 8 + i]] = c3, {i, 2, 8}];
kb = {1, 9}; pl[i_] := {1 + i, 9 + i};
rot[w_] := {{Cos[w], -Sin[w]}, {Sin[w], Cos[w]}}; refl[al_] := {{Cos[2 al], Sin[2 al]}, {Sin[2 al], -Cos[2 al]}};

Print["=== Teil A (exakt, nicht blind) ==="];
Ck = CC[[kb, kb]];
Print["C auf dem Kern = ", Ck, "; volle Konjugation K auf dem Kern = ", KK[[kb, kb]]];
z[k_] := Cos[k] UnitVector[n, 1] + Sin[k] UnitVector[n, 9];
wp = Simplify[Norm[(id + CC).z[k]/2]^2, k \[Element] Reals]; wm = Simplify[Norm[(id - CC).z[k]/2]^2, k \[Element] Reals];
Print["Gewichte des Zeitumkehr-HC auf dem Kern: w+ = ", TrigReduce[wp], ", w- = ", TrigReduce[wm], "; w+ = w- fuer k in [0, pi): ", N[180/Pi Select[k /. Solve[Cos[2 k] == 0 && 0 <= k < Pi, k], NumericQ]], " Grad"];
x = Table[Cos[k] + Cos[d + 2 Pi j/3], {j, 0, 2}];
RKD = 2 ConstantArray[1/3, {3, 3}] - IdentityMatrix[3];
Print["Wurzelraum: <x, R_KD x> = ", FullSimplify[x.RKD.x], "; K - 2/3 = ", FullSimplify[Total[x^2]/Total[x]^2 - 2/3], " (x = sqrt m, R_KD = P_Kern - P_Dublett)"];

Print["=== Teil B1 (blind): Woerter der Laenge <= 3, die den Kern festlassen und dort mit C antikommutieren ==="];
gens = <|"L8" -> L8, "R8" -> R8, "G" -> G, "J" -> J, "C" -> CC, "K" -> KK, "psi" -> PSI, "S6" -> S6, "S3" -> S3, "XT" -> XT|>;
words = Flatten[Table[Tuples[Keys[gens], l], {l, 1, 3}], 1];
res = {};
Do[M = Simplify[Dot @@ (gens /@ w)]; blk = M[[kb, kb]];
 off = Join[Flatten[M[[kb, Complement[Range[16], kb]]]], Flatten[M[[Complement[Range[16], kb], kb]]]];
 If[Simplify[off] == ConstantArray[0, Length[off]] && blk =!= {{0, 0}, {0, 0}} && Simplify[blk.Ck + Ck.blk] == {{0, 0}, {0, 0}}, AppendTo[res, {StringRiffle[w, "."], Simplify[blk]}]], {w, words}];
cls = DeleteDuplicates[res, #1[[2]] == #2[[2]] &];
Print["Treffer: ", Length[res], " Woerter; verschiedene Kernbloecke: ", Length[cls]];
Do[{w, bk} = c; ev = Eigenvalues[bk];
 Print["  ", w, ": Kernblock ", bk, ", det ", Det[bk], ", Eigenwerte ", ev, ", reelle Eigenachsen: ",
  If[AllTrue[N[ev], Im[#] == 0 &], ToString[Sort[Mod[N[ArcTan @@@ N[Eigenvectors[bk]]] 180/Pi, 180]]] <> " Grad", "keine (Drehung, Eigenvektoren 1 -+ i e8)"]], {c, cls}];
Print["Ganze Felder: Involution? Wirkung auf G, J, L8; Kernachse; Richtungsachse (Ebene e1,e9; alle 7 Ebenen gleich?)"];
ax[b2_] := Module[{v = NullSpace[N[b2] - IdentityMatrix[2], Tolerance -> 10^-10]}, If[v == {}, "keine", ToString[Round[Mod[ArcTan @@ First[v], Pi] 180/Pi, 10^-6]] <> " Grad"]];
cand = <|"XT = S(pi/3).C" -> XT, "L8.C" -> L8.CC, "R8.C" -> R8.CC, "J.C" -> J.CC|>;
Do[M = cand[k];
 Print["  ", k, ": M^2 = 1: ", Simplify[M.M] == id, "; M G M = -G: ", Simplify[M.G.M + G] == z0, "; M J M = J: ", Simplify[M.J.M - J] == z0, "; M L8 M = -L8: ", Simplify[M.L8.M + L8] == z0,
  "; Kernachse ", ax[M[[kb, kb]]], "; Richtungsachse ", ax[M[[pl[1], pl[1]]]], "; alle Ebenen gleich: ", And @@ Table[Simplify[M[[pl[i], pl[i]]] - M[[pl[1], pl[1]]]] == {{0, 0}, {0, 0}}, {i, 2, 7}]], {k, Keys[cand]}];

Print["=== Teil B3 (blind): Familie der Zeitumkehrungen T(a,b) = exp(a L8 + b R8).C ==="];
Print["L8, R8 je Ebene blockdiagonal: ", And @@ Flatten[Table[{L8[[pl[i], Complement[Range[16], pl[i]]]] == ConstantArray[0, {2, 14}], R8[[pl[i], Complement[Range[16], pl[i]]]] == ConstantArray[0, {2, 14}]}, {i, 0, 7}]],
 "; Kern: L8 ", L8[[kb, kb]], ", R8 ", R8[[kb, kb]], "; Richtungen: L8 ", Union[Table[L8[[pl[i], pl[i]]], {i, 7}]], ", R8 ", Union[Table[R8[[pl[i], pl[i]]], {i, 7}]]];
Print["Kern: exp(a L8 + b R8) C = Spiegelung an (a+b)/2: ", Simplify[TrigReduce[MatrixExp[aa L8[[kb, kb]] + bb R8[[kb, kb]]].Ck - refl[(aa + bb)/2]]] == {{0, 0}, {0, 0}},
 "; Richtungen: = Spiegelung an (b-a)/2: ", Simplify[TrigReduce[MatrixExp[aa L8[[pl[1], pl[1]]] + bb R8[[pl[1], pl[1]]]].CC[[pl[1], pl[1]]] - refl[(bb - aa)/2]]] == {{0, 0}, {0, 0}}];
chk = Table[Module[{a = RandomReal[{-3, 3}], b = RandomReal[{-3, 3}], M}, M = MatrixExp[a L8 + b R8].CC; {Norm[M.M - id], Norm[M.G.M + G]}], {20}];
Print["20 Zufallspunkte (a,b): max |T^2 - 1| = ", Max[chk[[All, 1]]], ", max |T G T + G| = ", Max[chk[[All, 2]]]];
Print["Spin-Lift-Familie S(t).C: (a,b) = (-t/2, -t), Kernachse -3t/4, Richtungsachse -t/4. Kern bei 45 Grad (mod 90) <=> t = -pi/3 + k 2pi/3; Richtungsachse dann ",
 Sort[Table[Mod[-(-Pi/3 + k 2 Pi/3)/4, Pi] 180/Pi, {k, 0, 5}]], " Grad = Baeume pi/12 + n pi/6"];
Do[M = N[MatrixExp[t G].CC]; Print["   Kontrolle t = ", t, ": Kernachse ", ax[M[[kb, kb]]], ", Richtungsachse ", ax[M[[pl[1], pl[1]]]]], {t, {-Pi/3, Pi/3, Pi}}];
PHI = 0.0395773; d0 = Pi/12 - PHI;
Print["Datenpunkt (Kern 45 Grad, Richtung delta = pi/12 - phi): a + b = pi/2, b - a = 2 delta => (a, b) = ", N[{(Pi/2 - 2 d0)/2, (Pi/2 + 2 d0)/2}, 8], ", b/a = ", N[(Pi/2 + 2 d0)/(Pi/2 - 2 d0), 8], " (Spin-Lift: b/a = 2)"];
Print["Projektoren auf dem Kern: 1/2(1+C) ", (IdentityMatrix[2] + Ck)/2, "; 1/2(1+J) ", (IdentityMatrix[2] + J[[kb, kb]])/2, "; 1/2(1+XT) ", (IdentityMatrix[2] + XT[[kb, kb]])/2, "; 1/2(1+K) ", (IdentityMatrix[2] + KK[[kb, kb]])/2, "; 1/2(1+L8.C) ", (IdentityMatrix[2] + (L8.CC)[[kb, kb]])/2];
zk = {Cos[k], Sin[k]};
Do[Pm = pr[[2]]; Print["  fair unter ", pr[[1]], ": ", If[Simplify[Pm - IdentityMatrix[2]] == {{0, 0}, {0, 0}}, "keine Teilung (Projektor = 1)", ToString[N[180/Pi Select[k /. Solve[Simplify[Norm[Pm.zk]^2 - Norm[(IdentityMatrix[2] - Pm).zk]^2, k \[Element] Reals] == 0 && 0 <= k < Pi, k], NumericQ]]] <> " Grad"]], {pr, {{"1/2(1+C)", (IdentityMatrix[2] + Ck)/2}, {"1/2(1+K)", (IdentityMatrix[2] + KK[[kb, kb]])/2}, {"1/2(1+J)", (IdentityMatrix[2] + J[[kb, kb]])/2}, {"1/2(1+XT)", (IdentityMatrix[2] + XT[[kb, kb]])/2}, {"1/2(1+L8.C)", (IdentityMatrix[2] + (L8.CC)[[kb, kb]])/2}}}];

Print["=== Teil B2 (Bericht): Kern aus dem C-festen Anfang 1 durch einen Schritt ==="];
Print["S(t).1 = ", Simplify[MatrixExp[t G].UnitVector[n, 1]][[kb]], " (Komponenten 1, e8)"];
bsym = 0.5494056;
tabl = {{"S(t), t = pi/6 (feste Gleichung D_pi/6, H322)", 3/2 Pi/6}, {"S(t), t = pi/3", 3/2 Pi/3}, {"S(t), t = 1/2 ln 3 (Stoss 1/2 als tanh p = 1/2)", 3/2 Log[3]/2}, {"Drehung um p = 1/2 ln 3", Log[3]/2},
   {"tan k = m, m = 4/5 (Stoss 1/2 als Staerke, H324)", ArcTan[4/5]}, {"tan k = m, m = 2b/(1+b^2) (M aus R, H324)", ArcTan[2 bsym/(1 + bsym^2)]}, {"tan k = m, m = 1 (voller HC, Lichtpunkt)", ArcTan[1]}, {"tan k = tanh p, p = 1/2 ln 3", ArcTan[1/2]}};
Do[Print["   ", r[[1]], ": Kernwinkel ", N[r[[2]] 180/Pi, 8], " Grad, w+ = ", N[Cos[r[[2]]]^2, 8]], {r, tabl}];

Print["=== Teil C (Daten, Bericht) ==="];
K0 = 0.66666446; dK = 0.00000508; c2[KK0_] := 1/(2 (3 KK0 - 1)); sg = Abs[-3/(2 (3 K0 - 1)^2)] dK;
Print["cos^2 k = 1/(2(3K - 1)) = ", NumberForm[c2[K0], 10], " +- ", NumberForm[sg, 3], "; w+ - 1/2 = ", NumberForm[c2[K0] - 1/2, 4], " (", NumberForm[(c2[K0] - 1/2)/sg, 3], " sigma); Kernwinkel ", NumberForm[ArcCos[Sqrt[c2[K0]]] 180/Pi, 10], " Grad"];
