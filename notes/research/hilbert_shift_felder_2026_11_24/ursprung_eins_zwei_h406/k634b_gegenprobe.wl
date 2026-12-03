(* H406 (k634b): Wolfram-Gegenprobe zu k634_test_h406.py. Teil A exakt (symbolisch in alpha, beta), Furey-Leiter und Verflechtung auf O exakt, C(2) fuer einen Fall (exakte Rang-/Mitgliedschaftstests). N vor Sort. *)
conj[x_] := Join[{First[x]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, With[{h = Length[x]/2},
  Join[mul[x[[;; h]], y[[;; h]]] - mul[conj[y[[h + 1 ;;]]], x[[h + 1 ;;]]], mul[y[[h + 1 ;;]], x[[;; h]]] + mul[x[[h + 1 ;;]], conj[y[[;; h]]]]]]];
bas[i_] := UnitVector[16, i + 1];
Lop[x_] := Transpose[Table[mul[x, bas[i]], {i, 0, 15}]];
Rop[x_] := Transpose[Table[mul[bas[i], x], {i, 0, 15}]];
L8 = Lop[bas[8]]; R8 = Rop[bas[8]]; G = -L8/2 - R8;
L7S = Lop[bas[7]]; R7S = Rop[bas[7]];
L7 = L7S[[1 ;; 8, 1 ;; 8]]; R7 = R7S[[1 ;; 8, 1 ;; 8]];
Id8 = IdentityMatrix[8]; Id16 = IdentityMatrix[16]; Z8 = ConstantArray[0, {8, 8}];
Print["== Teil A: Struktur =="];
Print["O: [L7,R7]==0: ", L7 . R7 - R7 . L7 === Z8, "; L7^2 == -1: ", L7 . L7 === -Id8, "; S: [L8,R8]==0: ", L8 . R8 - R8 . L8 === ConstantArray[0, {16, 16}], "; L8^2 == -1: ", L8 . L8 === -Id16];
P7 = DiagonalMatrix[{1, 0, 0, 0, 0, 0, 0, 1}]; P8 = DiagonalMatrix[Join[{1}, ConstantArray[0, 7], {1}, ConstantArray[0, 7]]];
Print["O: (L7-R7).P == 0 auf span{1,e7}: ", (L7 - R7) . P7 === Z8, "; (L7+R7).(1-P) == 0: ", (L7 + R7) . (Id8 - P7) === Z8, "; S: (L8-R8).P8 == 0: ", (L8 - R8) . P8 === ConstantArray[0, {16, 16}], "; (L8+R8).(1-P8) == 0: ", (L8 + R8) . (Id16 - P8) === ConstantArray[0, {16, 16}]];
(* symbolisch in alpha, beta *)
QO[a_, b_] := Id8/2 - (I/6) (a L7 + b R7);
QS[a_, b_] := Id16/2 - (I/6) (a L8 + b R8);
Print["Eigenwerte Q(alpha,beta) auf O, symbolisch (mit Vielfachheit): ", Tally[Eigenvalues[QO[\[Alpha], \[Beta]]] // Simplify]];
Print["Eigenwerte Q(alpha,beta) auf S, symbolisch (mit Vielfachheit): ", Tally[Eigenvalues[QS[\[Alpha], \[Beta]]] // Simplify]];
Print["Q-Bedingung (O): Menge {1/2 +- (a+b)/6} = {0,1} und {1/2 +- (a-b)/6} = {1/3,2/3}: Loesungen (alpha,beta) reell: ", Solve[{(\[Alpha] + \[Beta])^2 == 9, (\[Alpha] - \[Beta])^2 == 1}, {\[Alpha], \[Beta]}, Reals]];
Print["Kern:Richtungen 3:1 (Betrag), Menge: ", Reduce[(\[Alpha] + \[Beta])^2 == 9 (\[Alpha] - \[Beta])^2 && \[Alpha] != \[Beta], {\[Alpha], \[Beta]}, Reals]];
Print["Kern:Richtungen -3:+1 (vorzeichenbehaftet, bezueglich L): ", Reduce[(\[Alpha] + \[Beta]) == -3 (\[Alpha] - \[Beta]) && \[Alpha] != \[Beta], {\[Alpha], \[Beta]}, Reals]];
(* Eigenwerte von -(aL8+bR8) auf Kern und Richtungen, exakt *)
M = -(\[Alpha] L8 + \[Beta] R8);
Print["-(aL8+bR8) auf span{1,e8}: ", Simplify[M[[{1, 9}, {1, 9}]]], " = c_Kern L8|Kern mit c_Kern = ", Simplify[M[[1, 9]]/L8[[1, 9]]], "; auf Richtungen (e1,e9): ", Simplify[M[[{2, 10}, {2, 10}]]], " = c_Dir L8 mit c_Dir = ", Simplify[M[[2, 10]]/L8[[2, 10]]]];
(* Identitaet *)
J7 = Inverse[L7] . R7; J8 = Inverse[L8] . R8;
Print["Q(e7) == 1/2 - (i/3)(1/2)L7(1+2J7): ", QO[1, 2] === Id8/2 - (I/3) (1/2) L7 . (Id8 + 2 J7), "; Q(e8) == 1/2 - (i/3)(1/2)L8(1+2J8): ", QS[1, 2] === Id16/2 - (I/3) (1/2) L8 . (Id16 + 2 J8), "; G == -L8(1/2+J8): ", G === -L8 . (Id16/2 + J8), "; Q(e8)-1/2 == (i/3) G: ", QS[1, 2] - Id16/2 === (I/3) G];
Print["J7^2 == 1: ", J7 . J7 === Id8, "; J8^2 == 1: ", J8 . J8 === Id16];
Print["== Teil A2: Furey-Leiter und Verflechtung auf O =="];
prodIdx[i_, j_] := With[{v = mul[bas[i], bas[j]]}, {First@Flatten@Position[v, _?(# != 0 &)] - 1, Total[v]}];
Lo[i_] := Lop[bas[i]][[1 ;; 8, 1 ;; 8]];
al = Table[With[{ks = prodIdx[7, a]}, (Lo[a] + I ks[[2]] Lo[ks[[1]]])/2], {a, 4, 6}];
Nop = Total[ConjugateTranspose[#] . # & /@ al];
Print["alpha_a^2 == 0: ", And @@ (# . # === Z8 & /@ al), "; {alpha_a, alpha_b^dag} == delta_ab: ", And @@ Flatten@Table[al[[a]] . ConjugateTranspose[al[[b]]] + ConjugateTranspose[al[[b]]] . al[[a]] === If[a == b, Id8, Z8], {a, 3}, {b, 3}]];
Print["N == 3/2 - (i/2)L7 - i R7: ", Nop === 3 Id8/2 - (I/2) L7 - I R7, "; Q = N/3 == Q(e7): ", Nop/3 === QO[1, 2], "; Eigenwerte N: ", Sort[Eigenvalues[Nop]]];
(* Verflechtung, Partner e_a e7 (wie e_(i+8) = e_i e8 auf S) *)
eqs = Flatten@Table[With[{ks = prodIdx[a, 7], X = x1 L7 + x2 R7}, X . Lo[a] - Lo[a] . X - ks[[2]] Lo[ks[[1]]]], {a, 1, 6}];
Print["Loesung X = x1 L7 + x2 R7 mit [X,L(e_a)] = L(e_a e7), a=1..6: ", Solve[Thread[eqs == 0], {x1, x2}]];
eqs2 = Flatten@Table[With[{ks = prodIdx[7, a], X = x1 L7 + x2 R7}, X . Lo[a] - Lo[a] . X - ks[[2]] Lo[ks[[1]]]], {a, 1, 6}];
Print["Loesung bei Partner e7 e_a: ", Solve[Thread[eqs2 == 0], {x1, x2}]];
Print["S: X = x1 L8 + x2 R8 mit [X,L(e_i)] = L(e_(i+8)), i=1..7: ", Solve[Thread[Flatten@Table[(x1 L8 + x2 R8) . Lop[bas[i]] - Lop[bas[i]] . (x1 L8 + x2 R8) - Lop[bas[i + 8]], {i, 1, 7}] == 0], {x1, x2}]];
Print["Schur: G8 := -(1/2)L7 - R7 erfuellt [G8, alpha_a] == -I alpha_a (a=1..3): ", And @@ Table[(-L7/2 - R7) . al[[a]] - al[[a]] . (-L7/2 - R7) === I al[[a]] || (-L7/2 - R7) . al[[a]] - al[[a]] . (-L7/2 - R7) === -I al[[a]], {a, 3}], "; Werte: ", Table[Simplify[(-L7/2 - R7) . al[[a]] - al[[a]] . (-L7/2 - R7) - I al[[a]]] === Z8, {a, 3}], "; G8 == -i(N - 3/2)?: ", -L7/2 - R7 === -I (Nop - 3 Id8/2) || -L7/2 - R7 === I (Nop - 3 Id8/2), "; G8 == i(N-3/2): ", -L7/2 - R7 === I (Nop - 3 Id8/2)];
Print["== Teil C(2) =="];
(* S: Algebra von {G,L8,R8} ist kommutativ; Dimension aus Rang von {1,G,L8,R8,L8.R8,G.G,...} *)
Vec[m_] := Flatten[m];
alg = {Id16, G, L8, R8, L8 . R8, G . G, G . L8, G . R8};
Print["Rang {1,G,L8,R8,G^2,G L8,G R8,L8 R8} (S): ", MatrixRank[Vec /@ alg], "; plus L(e7)_S: ", MatrixRank[Vec /@ Append[alg, L7S]], "; plus R(e7)_S: ", MatrixRank[Vec /@ Append[alg, R7S]]];
(* O: R7 als Linearkombination der Worte Grad <= 2 in L(e_i) *)
words = Join[{Id8}, Table[Lo[i], {i, 1, 7}], Flatten[Table[Lo[i] . Lo[j], {i, 1, 7}, {j, i + 1, 7}], 1]];
sol = LinearSolve[Transpose[Vec /@ words], Vec[R7]];
Print["O: R(e7) == Linearkombination der Worte Grad <=2 in L(e_i) (exakt): ", Vec[R7] === Transpose[Vec /@ words] . sol, "; Anzahl Worte ", Length[words]];
Print["Rang der Worte Grad<=2 (O): ", MatrixRank[Vec /@ words], "; Rang der Worte Grad<=1: ", MatrixRank[Vec /@ Join[{Id8}, Table[Lo[i], {i, 1, 7}]]], "; R7 in Grad<=1 enthalten: ", MatrixRank[Vec /@ Join[{Id8}, Table[Lo[i], {i, 1, 7}], {R7}]] == MatrixRank[Vec /@ Join[{Id8}, Table[Lo[i], {i, 1, 7}]]]];
