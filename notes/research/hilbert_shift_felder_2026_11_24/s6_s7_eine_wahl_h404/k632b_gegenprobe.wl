(* H404 (k632b): Gegenprobe in Wolfram Language, exakt. Teile A (Eindeutigkeit) und C (Minkowski-Fall, symbolisch in c, s, t, x8).
   Ausfuehrung: Code als Ganzes an einen Wolfram-Kernel geben (hier: MCP-Werkzeug WolframLanguageEvaluator); stateless, keine Dateipfade.
   Sedenionen wie k629/k554 (Cayley-Dickson mit mul(x,y) = (ac - conj(d) b, d a + b conj(c))). *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y,
  With[{h = Length[x]/2},
   With[{a = x[[;; h]], b = x[[h + 1 ;;]], c = y[[;; h]], d = y[[h + 1 ;;]]},
    Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]]]];
e[k_] := UnitVector[16, k + 1];   (* e[k] = Sedenion-Einheit e_k, k = 0..15 *)
L8 = Transpose[Table[mul[e[8], e[k]], {k, 0, 15}]];
R8 = Transpose[Table[mul[e[k], e[8]], {k, 0, 15}]];
Id = IdentityMatrix[16];
G = -(1/2) L8 - R8;
T8 = -L8 . R8; A8 = L8 . G;
Print["Vorpruefung: L8^2 = -1: ", L8 . L8 == -Id, "; R8^2 = -1: ", R8 . R8 == -Id, "; [L8,R8] = 0: ", L8 . R8 == R8 . L8, "; [G,R8] = 0: ", G . R8 == R8 . G, "; [G,L8] = 0: ", G . L8 == L8 . G, "; G antisymmetrisch: ", Transpose[G] == -G];
Print["A8 = L8 G = 1/2 + T8: ", A8 == Id/2 + T8];
(* ---------------- Teil A ---------------- *)
Print["--- A: Eindeutigkeit exakt ---"];
Print["Nullraum von G (Dim): ", Length[NullSpace[G]], "; Eigenwerte von -G.G: ", Tally[Eigenvalues[-G . G]]];
absG = MatrixFunction[Sqrt, -G . G]; Jpol = G . MatrixFunction[1/Sqrt[#] &, -G . G];
Print["|G| = sqrt(-G^2): Eigenwerte ", Tally[Eigenvalues[absG]], "; G = Jpol.|G|: ", G == Jpol . absG, "; Jpol = -R8: ", Jpol == -R8, "; Jpol = +R8: ", Jpol == R8, "; Jpol = +-L8: ", Jpol == L8 || Jpol == -L8];
H = R8 . G;
Print["H = R8.G = |G| symmetrisch positiv: ", H == Transpose[H], ", H == absG: ", H == absG, "; Eigenwerte ", Tally[Eigenvalues[H]], "; G = -R8 H: ", G == -R8 . H];
Print["Jpol^2 = -1: ", Jpol . Jpol == -Id, "; Jpol orthogonal: ", Jpol . Transpose[Jpol] == Id, "; [Jpol,G] = 0: ", Jpol . G == G . Jpol, "; [Jpol,|G|] = 0: ", Jpol . absG == absG . Jpol];
(* Dimension des Kommutanten von G in M16(R) *)
basisM = Flatten[Table[Normal[SparseArray[{i, j} -> 1, {16, 16}]], {i, 16}, {j, 16}], 1];
commMap = Transpose[Table[Flatten[B . G - G . B], {B, basisM}]];
Print["Dimension des Kommutanten von G in M16(R): ", Length[NullSpace[commMap]], " (erwartet 2*1^2 + 2*7^2 = 100 = gl(1,C) + gl(7,C))"];
(* Struktursatz: J orthogonal, J^2 = -1, [J,G] = 0  =>  K := -Jpol.J ist symmetrische Involution mit [K,|G|] = 0 und -J.G = K.|G| *)
Print["Algebraische Kette (exakt geprueft an Beispielen unten): -J.G = -J.Jpol.|G| = K.|G| mit K = -J.Jpol; K^2 = 1, K = K^T, [K,|G|] = 0; K.|G| >= 0 <=> K >= 0 <=> K = 1 <=> J = Jpol."];
(* Exakte Beispiele J = Jpol.K mit K = 1 - 2 P (P Projektor auf eine J0-komplexe Gerade bzw. mehrere), rationale Vektoren in Richtungen bzw. Kern *)
dirsIdx = Complement[Range[16], {1, 9}];
mkK[vs_] := Module[{P = ConstantArray[0, {16, 16}]},
  Do[With[{w = Jpol . v}, P = P + (Outer[Times, v, v] + Outer[Times, w, w])/(v . v)], {v, vs}]; Id - 2 P];
vK = {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0}; (* Kern-Vektor e0 *)
vD1 = {0, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0}; vD2 = {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0};
cases = {{"K = 1 (J = Jpol)", {}}, {"Kern gespiegelt", {vK}}, {"eine Richtungsgerade gespiegelt", {vD1}}, {"zwei Richtungsgeraden gespiegelt", {vD1, vD2}}, {"Kern + Richtungsgerade", {vK, vD1}}};
Do[With[{K = mkK[cs[[2]]]},
  With[{J = Jpol . K},
   Print[cs[[1]], ": J^2=-1 ", J . J == -Id, ", orthogonal ", J . Transpose[J] == Id, ", [J,G]=0 ", J . G == G . J,
    "; -J.G symmetrisch ", -J . G == Transpose[-J . G], ", kleinster Eigenwert von -J.G: ", Min[Eigenvalues[-J . G]], ", von +J.G: ", Min[Eigenvalues[J . G]], "; J == Jpol: ", J == Jpol, ", J == -Jpol: ", J == -Jpol]]], {cs, cases}];
(* Abhaengigkeit von sign(c): X = s a G, a > 0 symbolisch *)
Print["sign(c): X = s a G mit a > 0 symbolisch, s = +-1:"];
Do[With[{X = s a G}, Module[{Jc = FullSimplify[X . MatrixFunction[1/Sqrt[#] &, FullSimplify[-X . X]], a > 0]},
  Print["  s = ", s, ": Jpol(X) == s Jpol(G): ", FullSimplify[Jc - s Jpol, a > 0] == ConstantArray[0, {16, 16}], "; = ", If[s == 1, "-R8", "+R8"], ": ", FullSimplify[Jc - (-s R8), a > 0] == ConstantArray[0, {16, 16}]]]], {s, {1, -1}}];
(* acht Erzeuger *)
K0 = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]]; KGK = K0 . G . K0;
Print["acht Erzeuger: Nullraum-Dim, Polarteil in {+-R8, +-L8}:"];
Do[With[{X = p[[2]]}, With[{Jp = X . MatrixFunction[1/Sqrt[#] &, -X . X]},
  Print["  ", p[[1]], ": Nullraum ", Length[NullSpace[X]], ", Polarteil = ", Which[Jp == R8, "+R8", Jp == -R8, "-R8", Jp == L8, "+L8", Jp == -L8, "-L8", True, "anders"], "; Spektrum R8.X: ", Tally[Eigenvalues[R8 . X]], "; L8.X: ", Tally[Eigenvalues[L8 . X]]]]],
 {p, {{"+G", G}, {"-G", -G}, {"+KGK", KGK}, {"-KGK", -KGK}, {"+L8", L8}, {"-L8", -L8}, {"+R8", R8}, {"-R8", -R8}}}];
(* ---------------- Teil C ---------------- *)
Print["--- C: Minkowski-Fall exakt, symbolisch in c, t, x8 ---"];
(* Spektralprojektoren von G: G v = -i w v, w in {3/2, -3/2, 1/2, -1/2} *)
ws = {3/2, -3/2, 1/2, -1/2};
Pw[w_] := Module[{lam = -I w}, Fold[#1 . (G - (-I #2) Id)/(lam - (-I #2)) &, Id, DeleteCases[ws, w]]];
Print["Summe der Projektoren = 1: ", FullSimplify[Sum[Pw[w], {w, ws}]] == Id, "; Raenge: ", Table[w -> Tr[Pw[w]], {w, ws}], "; G.Pw = -i w Pw: ", And @@ Table[FullSimplify[G . Pw[w] - (-I w) Pw[w]] == ConstantArray[0, {16, 16}], {w, ws}]];
Print["I = R8: R8.Pw = +i Pw fuer w = 3/2, 1/2: ", And @@ Table[FullSimplify[R8 . Pw[w] - I Pw[w]] == ConstantArray[0, {16, 16}], {w, {3/2, 1/2}}], "; R8.Pw = -i Pw fuer w = -3/2,-1/2: ", And @@ Table[FullSimplify[R8 . Pw[w] + I Pw[w]] == ConstantArray[0, {16, 16}], {w, {-3/2, -1/2}}]];
kernProj = DiagonalMatrix[Table[If[k == 1 || k == 9, 1, 0], {k, 16}]]; dirProj = Id - kernProj;
Print["L8 Kern = R8 Kern, L8 Richtungen = -R8 Richtungen: ", L8 . kernProj == R8 . kernProj, ", ", L8 . dirProj == -R8 . dirProj, "; A8 = 3/2 (Kern), -1/2 (Richtungen): ", A8 == 3/2 kernProj - 1/2 dirProj];
(* f_{c,s}(t,x8) = sum_{w,sec} e^{-i c w t} e^{-i c s a_sec x8} P_w Q_sec F0 *)
f0 = Array[F0, 16];
fcs[c_, s_, t_, x_] := Sum[Exp[-I c w t] Exp[-I c s a x] (Pw[w] . (Q . f0)), {w, ws}, {Q, {kernProj, dirProj}}, {a, {If[Q === kernProj, 3/2, -1/2]}}];
Print["f = S(ct) exp(-i c s x8 A8) F0 stimmt mit MatrixExp ueberein (c=1/3, t=2, x=5, s=+-1): ", Table[Chop[N[fcs[1/3, s, 2, 5] - MatrixExp[(1/3) 2 G] . MatrixExp[-I (1/3) s 5 A8] . f0 /. F0[k_] :> k]] == ConstantArray[0, 16], {s, {1, -1}}]];
Do[Print["Gleichung -i d_t f + s L8 d_x f = 0 fuer s = ", s, " (symbolisch c, t, x): Residuum = 0: ",
   FullSimplify[-I D[fcs[c, s, t, x], t] + s L8 . D[fcs[c, s, t, x], x]] == ConstantArray[0, 16]], {s, {1, -1}}];
Print["Gegenprobe falsche Kopplung (Welle mit s' = -s): Residuum nicht null: ", FullSimplify[-I D[fcs[c, -1, t, x], t] + 1 L8 . D[fcs[c, -1, t, x], x]] =!= ConstantArray[0, 16]];
(* Frequenz bezueglich d_t: Omega = c w (Konvention e^{-i Omega t}); Anteil Omega > 0 *)
Pj[J_, sg_] := (Id - sg I J)/2;
Do[With[{sgn = sgn}, 
  Module[{Ppos = Sum[Pw[w], {w, Select[ws, sgn # > 0 &]}]},
   Print["c ", If[sgn > 0, "> 0", "< 0"], ": Ppos (Omega = c w > 0) = P(J = +i) mit J = sign(c) R8: ", FullSimplify[Ppos - Pj[sgn R8, +1]] == ConstantArray[0, {16, 16}],
    "; mit fester Einheit +R8: ", FullSimplify[Ppos - Pj[R8, +1]] == ConstantArray[0, {16, 16}], " (Frobenius-Abstand ", Sqrt[Tr[Transpose[Conjugate[Ppos - Pj[R8, +1]]] . (Ppos - Pj[R8, +1])]], ")",
    "; mit J = -sign(c) R8 (Vorab-Konvention: J+ = sign(c) G/|G|): ", FullSimplify[Ppos - Pj[-sgn R8, +1]] == ConstantArray[0, {16, 16}], " (Abstand ", Sqrt[Tr[Transpose[Conjugate[Ppos - Pj[-sgn R8, +1]]] . (Ppos - Pj[-sgn R8, +1])]], ")",
    "; mit L8-Einheit: Abstand ", Sqrt[Tr[Transpose[Conjugate[Ppos - Pj[sgn L8, +1]]] . (Ppos - Pj[sgn L8, +1])]]]]], {sgn, {1, -1}}];
(* C4: homogene ebene Wellen ohne S(ct): L8 v = -i (Om/k) v. Joint-Eigenraeume (L8, R8) *)
Print["C4: Dimensionen der gemeinsamen Eigenraeume (L8 = a i, R8 = b i) in C^16: ", Table[{a, b} -> Tr[Pj[a L8, +1] . Pj[b R8, +1]], {a, {1, -1}}, {b, {1, -1}}] // Flatten];
Print["   und davon im Kern: ", Table[{a, b} -> Tr[kernProj . Pj[a L8, +1] . Pj[b R8, +1]], {a, {1, -1}}, {b, {1, -1}}] // Flatten];
Print["   Om = +1, k = +1: L8 v = -i v: Kern hat R8 = -i (I = -i), Richtungen R8 = +i (I = +i); Om = +1, k = -1: umgekehrt."];
Print["Ende k632b."];
