(* k732b (Test H501): unabhaengige Wolfram-Gegenprobe zu K1 (Loesungsmenge von (A)), K2 ((B-i), (B-ad), (A)), K3 (Paritaeten unter K, Paarungs-Dimensionen).
   Unabhaengig implementiert: Aequivarianter Raum wird hier direkt als Nullraum eines linearen Systems fuer zwei hermitesche spurfreie 3x3-Matrizen A1 = L(w1), A2 = L(w2)
   bestimmt (Zuordnung Z01 als Zahlenmatrizen aus k732: gt (linear), gs (antilinear)); keine Basis L_S/L_T/L_C aus Python, die Linien werden hier aus den Eigenwerten/Struktur gewonnen.
   HINWEIS: Ausgabe von Hand nach k732b_out.txt uebertragen (Wolfram-Evaluator, ein Aufruf je Abschnitt). *)
T = {{0,0,1},{-1,0,0},{0,-1,0}};
gt = {{0,0,-1},{1,0,0},{0,1,0}}; gs = {{1,0,0},{0,0,-1},{0,-1,0}};
Sc = Transpose[Table[UnitVector[3, Mod[k+1,3]+1], {k,0,2}]]; Rr = Transpose[Table[UnitVector[3, Mod[-k,3]+1], {k,0,2}]];
Dsp = {{1,1},{-1,1},{0,-2}}; pinv = Inverse[Transpose[Dsp].Dsp].Transpose[Dsp];
Sd = pinv.Sc.Dsp; Rd = pinv.Rr.Dsp;
(* spurfreie hermitesche Basis (8): Gell-Mann *)
gm = {{{0,1,0},{1,0,0},{0,0,0}},{{0,-I,0},{I,0,0},{0,0,0}},{{1,0,0},{0,-1,0},{0,0,0}},{{0,0,1},{0,0,0},{1,0,0}},{{0,0,-I},{0,0,0},{I,0,0}},{{0,0,0},{0,0,1},{0,1,0}},{{0,0,0},{0,0,-I},{0,I,0}},{{1,0,0},{0,1,0},{0,0,-2}}/Sqrt[3]};
x = Array[xx, {2,8}]; A[k_] := Sum[x[[k,j]] gm[[j]], {j,8}];
Lw[w_] := w[[1]] A[1] + w[[2]] A[2];
eqs = Flatten[Join[
  Table[Lw[Sd.UnitVector[2,j]] - gt.Lw[UnitVector[2,j]].Transpose[gt], {j,2}],
  Table[Lw[Rd.UnitVector[2,j]] - gs.Conjugate[Lw[UnitVector[2,j]]].Transpose[gs], {j,2}]]];
(* x reell: Re/Im trennen *)
eqs = DeleteCases[Flatten[{ComplexExpand[Re[eqs]], ComplexExpand[Im[eqs]]}], 0];
(* Zirkulant-Anteil null: HS-Produkt mit T+T^T und i(T-T^T) *)
circ = {T + Transpose[T], I (T - Transpose[T])};
eqs = Join[eqs, Flatten[Table[{ComplexExpand[Re[Tr[ConjugateTranspose[c].A[k]]]], ComplexExpand[Im[Tr[ConjugateTranspose[c].A[k]]]]}, {c,circ},{k,2}]]];
vars = Flatten[x];
M = Normal[CoefficientArrays[eqs, vars]][[2]];
ns = NullSpace[M];
Print["K0/K3: Dimension des aequivarianten Raums (Z01, Dublett -> spurfreies Herm(3) ohne Zirkulant-Anteil) = ", Length[ns]];
(* allgemeine Kopplung mit Parametern c1,c2,c3 *)
cc = {c1,c2,c3};
sol = vars -> (cc.ns);
Lg[k_] := Simplify[A[k] /. Thread[vars -> cc.ns]];
U = I (T - T.T);   (* = sqrt3 n.L in Original-Basis, Eigenwerte 0, +-Sqrt[3] *)
Print["Eigenwerte U~ = ", Eigenvalues[U]];
com[a_,b_] := a.b - b.a;
(* K1: i[L1,L2] = f U~,  i[U~,L_j] = J_1j L1 + J_2j L2 *)
Jm = Array[JJ, {2,2}];
EA = Flatten[{I com[Lg[1],Lg[2]] - f U, I com[U,Lg[1]] - Jm[[1,1]] Lg[1] - Jm[[2,1]] Lg[2], I com[U,Lg[2]] - Jm[[1,2]] Lg[1] - Jm[[2,2]] Lg[2]}];
EA = DeleteDuplicates[DeleteCases[Flatten[{ComplexExpand[Re[EA]], ComplexExpand[Im[EA]]}], 0]];
vs = Join[{f}, Flatten[Jm]];
Do[
  Print["K1 Karte ", sub, ": ", Solve[(EA /. sub) == 0, Join[Complement[{c1,c2,c3}, sub[[All,1]]], vs], Reals]],
  {sub, {{c1->1}, {c1->0, c2->1}, {c1->0, c2->0, c3->1}}}];
(* Linien identifizieren: Eigenbasis-Klassen von n.L zu den Loesungen (a,b,c) *)
(* K3: Konjugation: Paritaet je Basisvektor des Nullraums (reell/imaginaer der Eintraege) *)
Do[Print["K3 Nullraumvektor ", i, ": Re-Anteil Norm ", N[Norm[Flatten[Re[Lg[1] /. Thread[cc -> UnitVector[3,i]]]]]], "  Im-Anteil Norm ", N[Norm[Flatten[Im[Lg[1] /. Thread[cc -> UnitVector[3,i]]]]]]], {i,3}];
(* K3 Paarungen conj(L(u)) = eps L(q u): Dimension *)
S3 = {{"1", IdentityMatrix[2]}, {"S", Sd}, {"S2", Sd.Sd}, {"R", Rd}, {"RS", Rd.Sd}, {"RS2", Rd.Sd.Sd}};
Do[
  Module[{q = pr[[2]], eqp, Mm},
   eqp = Flatten[Table[ Conjugate[Lw[UnitVector[2,j]]] - eps Lw[q.UnitVector[2,j]], {j,2}] /. Thread[vars -> cc.ns]];
   eqp = DeleteCases[Flatten[{ComplexExpand[Re[eqp]], ComplexExpand[Im[eqp]]}], 0];
   Mm = If[eqp === {}, {}, Normal[CoefficientArrays[eqp, cc]][[2]]];
   Print["K3 Paarung q=", pr[[1]], " eps=", eps, ": Dimension ", If[Mm === {}, 3, 3 - MatrixRank[Mm]]]],
  {pr, S3}, {eps, {1, -1}}];
(* K2 (B-i): P_k = L(w_k) + m U~, zyklisch i[P_a,P_b] = l P_c; wk = pinv e_k *)
wk = Table[pinv.UnitVector[3,k], {k,3}];
Pk = Table[wk[[k,1]] Lg[1] + wk[[k,2]] Lg[2] + m U, {k,3}];
EB = Flatten[Table[I com[Pk[[a]], Pk[[b]]] - l Pk[[cidx]], {{a,b,cidx}, {{1,2,3},{2,3,1},{3,1,2}}}]];
EB = DeleteDuplicates[DeleteCases[Flatten[{ComplexExpand[Re[EB]], ComplexExpand[Im[EB]]}], 0]];
Do[Print["K2 (B-i) Karte ", sub, ": ", Solve[(EB /. sub) == 0, Join[Complement[{c1,c2,c3}, sub[[All,1]]], {m, l}], Reals]], {sub, {{c1->1}, {c1->0,c2->1}, {c1->0,c2->0,c3->1}}}];
EBa = Flatten[Table[com[Pk[[a]], Pk[[b]]] - l com[U, Pk[[cidx]]], {{a,b,cidx}, {{1,2,3},{2,3,1},{3,1,2}}}]];
EBa = DeleteDuplicates[DeleteCases[Flatten[{ComplexExpand[Re[EBa]], ComplexExpand[Im[EBa]]}], 0]];
Do[Print["K2 (B-ad) Karte ", sub, ": ", Solve[(EBa /. sub) == 0, Join[Complement[{c1,c2,c3}, sub[[All,1]]], {m, l}], Reals]], {sub, {{c1->1}, {c1->0,c2->1}, {c1->0,c2->0,c3->1}}}];
(* K2 (A): m = 0 *)
EA0 = DeleteDuplicates[DeleteCases[Flatten[{ComplexExpand[Re[EB /. m -> 0]], ComplexExpand[Im[EB /. m -> 0]]}], 0]];
Print["K2 (A) m=0: Loesungen (c1,c2,c3,l) mit l != 0: ", Reduce[Join[Thread[EA0 == 0], {l != 0, Element[{c1,c2,c3,l}, Reals], c1^2 + c2^2 + c3^2 > 0}], {c1,c2,c3,l}, Reals]];
