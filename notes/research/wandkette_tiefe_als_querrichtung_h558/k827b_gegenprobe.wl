(* k827b: Wolfram-Gegenprobe zu k827 (Test H558): Tiefe der Wandkette als dritte Querrichtung, omega frei.
   Eigenstaendige Sedenion-Implementierung (Cayley-Dickson), exakt/symbolisch. Aufruf: wolframscript -file k827b_gegenprobe.wl > k827b_out.txt
   Konvention wie k825/k827: M = L8 . ( I w 1 + (Kr L(n1) + K L(n2) + Kp L(n3)) . G ),  G = -L8/2 - R8, n_i in e1..e7 (zweite Haelfte 0). *)
conj[x_List] := Join[{x[[1]]}, -Rest[x]];
mul[x_List, y_List] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, {x[[1]] y[[1]]},
   h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]]];
ev[i_] := UnitVector[16, i + 1];
LB = Table[Transpose[Table[mul[ev[i], ev[j]], {j, 0, 15}]], {i, 0, 15}];
RB = Table[Transpose[Table[mul[ev[j], ev[i]], {j, 0, 15}]], {i, 0, 15}];
L8 = LB[[9]]; R8 = RB[[9]];
G = -L8/2 - R8;
Jop = -L8 . R8;
Id16 = IdentityMatrix[16];
Print["J^2 - 1 = 0: ", Simplify[Jop . Jop - Id16] === ConstantArray[0, {16, 16}]];
nn[i_] := UnitVector[8, i + 1];
Lh[n_List] := Sum[n[[i]] LB[[i]], {i, 1, 8}];
Mm[w_, kr_, k_, kp_, n1_, n2_, n3_] := L8 . (I w Id16 + (kr Lh[n1] + k Lh[n2] + kp Lh[n3]) . G);
ass[n1_, n2_, n3_] := Module[{x1 = Join[n1, ConstantArray[0, 8]], x2 = Join[n2, ConstantArray[0, 8]], x3 = Join[n3, ConstantArray[0, 8]]},
  mul[mul[x1, x2], x3] - mul[x1, mul[x2, x3]]];
kap2 = kr^2 + k^2 + kp^2;
mu1 = w^2 - kap2/4; mu2 = w^2 + 3 kap2/4;
Print["=== Assoziatoren (0 = assoziatives Tripel) ==="];
Print["Assoziator e1,e2,e3: ", ass[nn[1], nn[2], nn[3]] // Norm];
Print["Assoziator e1,e2,e4: ", ass[nn[1], nn[2], nn[4]] // Norm];
(* Teil a: symbolisch fuer die Tripel (e1,e2,e3) und (e1,e2,e4) *)
Do[
 Module[{M, M2, Z, cp, d2},
  M = Mm[w, kr, k, kp, nn[t[[1]]], nn[t[[2]]], nn[t[[3]]]];
  M2 = Expand[M . M];
  Print["=== Tripel ", t, " ==="];
  Z = Expand[(M2 - mu1 Id16) . (M2 - mu2 Id16)];
  Print["Minimalpolynom: (M^2 - mu1)(M^2 - mu2) == 0 : ", Simplify[Z] === ConstantArray[0, {16, 16}]];
  Print["Spur M^2 = ", Factor[Tr[M2]], "  erwartet 12 mu1 + 4 mu2 = ", Factor[Expand[12 mu1 + 4 mu2]]];
  Print["Spur M   = ", Expand[Tr[M]]];
  (* charakteristisches Polynom von M^2, mit Zeitlimit; sonst numerische Stuetzstellen *)
  cp = TimeConstrained[Factor[CharacteristicPolynomial[M2, x]], 240, $Failed];
  If[cp === $Failed,
   Print["CharacteristicPolynomial symbolisch: Zeitlimit; Stuetzstellen:"];
   Do[Print["  (w,kr,k,kp)=", s, ": ", Factor[CharacteristicPolynomial[(M2 /. Thread[{w, kr, k, kp} -> s]), x]]], {s, {{1, 2, 2, 1}, {3/2, 2, 2, 1}, {2, 1, 3, 1}}}],
   Print["CharacteristicPolynomial[M^2,x] = ", cp];
   Print["  gleich (x-mu1)^12 (x-mu2)^4 : ", Simplify[cp - (x - mu1)^12 (x - mu2)^4] === 0]];
  d2 = TimeConstrained[Factor[Det[M]], 240, $Failed];
  If[d2 === $Failed, Print["Det[M] symbolisch: Zeitlimit"], Print["Det[M] faktorisiert = ", d2]];
  Print["Det[M]^2 - mu1^12 mu2^4 (Stuetzstelle (w,kr,k,kp)=(7/5,2,3,1)) = ", Simplify[(Det[M] /. {w -> 7/5, kr -> 2, k -> 3, kp -> 1})^2 - (mu1^12 mu2^4 /. {w -> 7/5, kr -> 2, k -> 3, kp -> 1})]];
  Print["Det[M] bei (kr,k,kp)=(2,2,1), w symbolisch: ", Factor[Det[M /. {kr -> 2, k -> 2, kp -> 1}]]];
  Print["Det[M] bei (kr,k,kp)=(2,2,2), w symbolisch: ", Factor[Det[M /. {kr -> 2, k -> 2, kp -> 2}]]];
  ],
 {t, {{1, 2, 3}, {1, 2, 4}}}];
(* Teil b: Nullpunkte, Rang von M und M.M *)
Print["=== Teil b: Nullpunkte ==="];
Do[
 Module[{M, rM, rM2, rM3},
  M = Mm[pt[[1]], pt[[2]], pt[[3]], pt[[4]], nn[t[[1]]], nn[t[[2]]], nn[t[[3]]]];
  rM = MatrixRank[M]; rM2 = MatrixRank[M . M]; rM3 = MatrixRank[M . M . M];
  Print["Tripel ", t, " (w,Kr,K,Kp)=", pt, ": Rang M = ", rM, ", Rang M^2 = ", rM2, ", Rang M^3 = ", rM3,
    "; dim ker M^k (k=1,2,3) = ", {16 - rM, 16 - rM2, 16 - rM3}, "; Det M = ", Det[M]]],
 {t, {{1, 2, 3}, {1, 2, 4}, {1, 2, 5}, {1, 3, 6}}},
 {pt, {{3/2, 2, 2, 1}, {Sqrt[3], 2, 2, 2}, {1, 2, 0, 0}, {1, 2, 2, 1}, {1, 2, 2, 2}}}];
(* Teil c3: Skalierung exakt *)
Print["=== Teil c3: Skalierung M(lam w, lam K) = lam M(w,K) ==="];
Print[Simplify[Mm[lam w, lam kr, lam k, lam kp, nn[1], nn[2], nn[4]] - lam Mm[w, kr, k, kp, nn[1], nn[2], nn[4]]] === ConstantArray[0, {16, 16}]];
(* Teil c1/c2: Spektrum von M am Nullpunkt, Rest-Eigenwerte *)
Print["=== Teil c1: Eigenwerte von M an den Nullpunkten (exakt) ==="];
Print["(3/2;2,2,1) e1,e2,e4: ", Tally[Eigenvalues[Mm[3/2, 2, 2, 1, nn[1], nn[2], nn[4]]]]];
Print["(Sqrt3;2,2,2) e1,e2,e4: ", Tally[Eigenvalues[Mm[Sqrt[3], 2, 2, 2, nn[1], nn[2], nn[4]]]]];
(* Teil d: 2x2-Wandalgebra *)
Print["=== Teil d ==="];
jj = DiagonalMatrix[{1, -1}]; ii = {{0, 1}, {-1, 0}};
Print["u_eff^2 bei w=3/2, K_rho=2: ", MatrixForm[(3/2 jj + 2/2 ii) . (3/2 jj + 2/2 ii)], "  (9/4 - K_rho^2/4 = ", 9/4 - 4/4, ")"];
Print["Det M bei w=1, (2,2,1), e1,e2,e3: ", Det[Mm[1, 2, 2, 1, nn[1], nn[2], nn[3]]]];
Print["Det M bei w=1, (2,2,2), e1,e2,e3: ", Det[Mm[1, 2, 2, 2, nn[1], nn[2], nn[3]]]];
Print["Det M bei w=1, (2,0,0): ", Det[Mm[1, 2, 0, 0, nn[1], nn[2], nn[3]]]];
Print["Fertig."];
