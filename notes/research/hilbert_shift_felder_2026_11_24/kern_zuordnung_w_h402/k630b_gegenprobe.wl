(* H402 k630b: Wolfram-Gegenprobe (exakt) zu k630_test_h402.py. B: M = L8.G auf S, Eigenraeume, invariante 4-dim Teilraeume, Hadamard-Basiswechsel.
   C: Bruecke M + kappa J_B (nur Kern und natuerlich auf S), kappa symbolisch geloest. Sedenionen wie k512/k628/k629. Aufruf: ueber den MCP-Evaluator (zustandslos), Ausgabe in k630b_out.txt. *)
conj[x_] := Join[{x[[1]]}, -x[[2 ;;]]];
mulr[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, x*y,
   h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulr[a, c] - mulr[conj[d], b], mulr[d, a] + mulr[b, conj[c]]]]];
bs[i_] := UnitVector[16, i + 1];
Lmat[x_] := Transpose[Table[mulr[x, bs[i]], {i, 0, 15}]];
Rmat[x_] := Transpose[Table[mulr[bs[i], x], {i, 0, 15}]];
L8 = Lmat[bs[8]]; R8 = Rmat[bs[8]]; G = -L8/2 - R8;
Cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; JB = L8 . Cm;
idxS = Join[{1, 9}, Flatten[Table[{n + 1, n + 9}, {n, {1, 2, 4}}]]];
sub[M_] := M[[idxS, idxS]];
Ms = sub[L8 . G]; Gs = sub[G]; JBs = sub[JB];
Print["=== B ==="];
Print["M|S symmetrisch: ", Ms == Transpose[Ms], "; [M,G]=0: ", Ms . Gs == Gs . Ms, "; M|S = ", MatrixForm[Ms] // InputForm];
Print["Eigenwerte M|S: ", Sort[Eigenvalues[Ms], Greater], "; Kernblock: ", Ms[[1 ;; 2, 1 ;; 2]], "; Richtungsblock = -1/2 Einheit: ", Ms[[3 ;;, 3 ;;]] == -IdentityMatrix[6]/2];
Print["(e0+-e8)/Sqrt2 Eigenvektoren zu 3/2: ", Ms . {1, 1, 0, 0, 0, 0, 0, 0} == 3/2 {1, 1, 0, 0, 0, 0, 0, 0}, " ", Ms . {1, -1, 0, 0, 0, 0, 0, 0} == 3/2 {1, -1, 0, 0, 0, 0, 0, 0}];
(* invariante 4-dim V: Kernrichtung u(phi) + 3 Richtungen: Spektrum; V mit Kern: Spektrum *)
u = {Cos[phi], Sin[phi], 0, 0, 0, 0, 0, 0}; gs = {UnitVector[8, 3], UnitVector[8, 5], UnitVector[8, 7]};
Vb = Transpose[Join[{u}, gs]];
Print["M|V (a=1), V = (u(phi), e1, e2, e4): ", FullSimplify[Transpose[Vb] . Ms . Vb], "; invariant: ", FullSimplify[Ms . Vb - Vb . (Transpose[Vb] . Ms . Vb)] == ConstantArray[0, {8, 4}]];
VK = Transpose[{UnitVector[8, 1], UnitVector[8, 2], UnitVector[8, 3], UnitVector[8, 5]}];
Print["V = Kern + (e1,e2), Spektrum: ", Eigenvalues[Transpose[VK] . Ms . VK], "  (3/2,3/2,-1/2,-1/2) ~ (3,3,-1,-1)"];
Hh = {{1, 1, 1, 1}, {1, 1, -1, -1}, {1, -1, 1, -1}, {1, -1, -1, 1}}/2;
Print["Hadamard H^T diag(3,-1,-1,-1) H = J4 - 1: ", Transpose[Hh] . DiagonalMatrix[{3, -1, -1, -1}] . Hh == ConstantArray[1, {4, 4}] - IdentityMatrix[4]];
cv = {1, 1, 1, 1}/2; Mv = DiagonalMatrix[{3/2, -1/2, -1/2, -1/2}];
Print["Gleichvektor c=(1,1,1,1)/2 in (u,g1,g2,g3): Anteil im 3-Raum ", (cv[[1]])^2, "; <c|2M|c> = ", 2 cv . Mv . cv, "; M c = lambda c? ", Mv . cv == (cv . Mv . cv) cv];
Print["Kernanteil der Hadamard-Moden: ", Table[Hh[[1, k]]^2, {k, 4}]];
Print["=== C: Bruecke M + kappa J_B ==="];
Print["J_B|S symmetrisch, Quadrat 1: ", JBs == Transpose[JBs], " ", JBs . JBs == IdentityMatrix[8], "; J_B|Kern = sigma_x: ", JBs[[1 ;; 2, 1 ;; 2]] == {{0, 1}, {1, 0}}, "; J_B G J_B = -G auf S: ", JBs . Gs . JBs == -Gs, "; Kern<->Richtungen-Block von J_B: ", JBs[[1 ;; 2, 3 ;;]] == ConstantArray[0, {2, 6}]];
Print["[J_B, G] = -2 G J_B != 0 (Norm Frobenius, 2 Faelle): ", Norm[JBs . Gs - Gs . JBs, "Frobenius"], " ; Kern-nur-Variante: ", Module[{K = ArrayFlatten[{{JBs[[1 ;; 2, 1 ;; 2]], 0}, {0, ConstantArray[0, {6, 6}]}}]}, Norm[K . Gs - Gs . K, "Frobenius"]]];
(* Eigenwerte: Kern-Block und Richtungsblock symbolisch *)
solveVariant[name_, Kk_, Kd_] := Module[{ek, ed, sels, sols, dre, rest},
  ek = Eigenvalues[Ms[[1 ;; 2, 1 ;; 2]] + kap Kk]; ed = Eigenvalues[Ms[[3 ;;, 3 ;;]] + kap Kd];
  Print["-- ", name, ": Kern-Eigenwerte ", ek, "; Richtungs-Eigenwerte ", ed];
  sels = Subsets[Range[6], {2}];
  sols = {}; dre = {};
  Do[Module[{v = Join[ek, ed[[s]]]},
    Do[rest = Delete[v, i];
      With[{sd = Solve[rest[[1]] == rest[[2]] && rest[[1]] == rest[[3]], kap, Reals], sx = Solve[v[[i]] + 3 rest[[1]] == 0 && rest[[1]] == rest[[2]] && rest[[1]] == rest[[3]], kap, Reals]},
       If[sd =!= {}, dre = Join[dre, sd]]; If[sx =!= {}, sols = Join[sols, sx]]], {i, 4}]], {s, sels}];
  Print["   exakte Loesungen (x,y,y,y) mit x=-3y (kappa): ", DeleteDuplicates[sols]];
  Print["   Dreier-Entartung (drei Eigenwerte gleich, x beliebig): kappa = ", DeleteDuplicates[dre]];
  DeleteDuplicates[dre]];
Kkern = JBs[[1 ;; 2, 1 ;; 2]]; Kdir = JBs[[3 ;;, 3 ;;]];
k1 = solveVariant["J_B nur Kern", Kkern, ConstantArray[0, {6, 6}]];
k2 = solveVariant["J_B natuerlich auf S", Kkern, Kdir];
(* Werte bei den Dreier-Entartungen *)
Print["Werte bei Dreier-Entartung (nur Kern): "];
Do[Module[{k = kv[[2]], ekv, edv, v},
  ekv = Eigenvalues[Ms[[1 ;; 2, 1 ;; 2]] + k Kkern]; edv = Eigenvalues[Ms[[3 ;;, 3 ;;]]];
  Print["  kappa = ", k, ": Kern ", Sort[ekv, Greater], ", W = ", Sort[edv, Greater][[1 ;; 2]], " -> Einzel:Dreier = ", (Max[ekv])/(edv[[1]])]], {kv, k1}];
Print["Werte bei Dreier-Entartung (natuerlich auf S): "];
Do[Module[{k = kv[[2]], ekv, edv},
  ekv = Eigenvalues[Ms[[1 ;; 2, 1 ;; 2]] + k Kkern]; edv = Eigenvalues[Ms[[3 ;;, 3 ;;]] + k Kdir];
  Print["  kappa = ", k, ": Kern ", Sort[ekv, Greater], ", Richtungen ", Sort[edv, Greater]]], {kv, k2}];
Print["kappa=1, lambda=-1: M + J_B - 1 auf V = Kern + zwei J_B=+1-Richtungen: Spektrum ", Module[{T = Ms + JBs - IdentityMatrix[8], w, ev}, ev = Eigenvalues[T]; Sort[ev, Greater]], " (S gesamt)  ; 3-Eigenvektor ", Eigenvectors[Ms[[1 ;; 2, 1 ;; 2]] + Kkern][[1]], " (45 Grad, Sondengewicht 0)"];
