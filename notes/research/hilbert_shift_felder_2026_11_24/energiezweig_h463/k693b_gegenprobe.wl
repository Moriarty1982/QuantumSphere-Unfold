(* k693b (H463) Gegenprobe in Wolfram Language: Energie je Zweig als Funktion von J (= x), exakt/symbolisch. Kein LeviCivita. *)
Print["k693b Gegenprobe H463"];
sx = PauliMatrix[1]; sy = PauliMatrix[2]; sz = PauliMatrix[3]; id = IdentityMatrix[2];
(* D1 H440: H = -G (XI + IX) + J ZZ *)
H440 = -G (KroneckerProduct[sx, id] + KroneckerProduct[id, sx]) + J KroneckerProduct[sz, sz];
Print["D1 H440 Eigenwerte (G>0, J reell): ", Simplify[Eigenvalues[H440], Assumptions -> G > 0 && Element[J, Reals]]];
(* D2 H443 Block {|++>,|-->} *)
blk[M_, s_, x_] := {{M + s x, -s x}, {-s x, -M + s x}};
Print["D2 H443 Block Eigenwerte: ", Simplify[Eigenvalues[blk[M, s, x]], Assumptions -> M > 0 && Element[s, Reals] && Element[x, Reals]]];
Epp[M_, s_, x_] := s x + Sqrt[M^2 + s^2 x^2]; Emm[M_, s_, x_] := s x - Sqrt[M^2 + s^2 x^2];
avgA = Simplify[(3 Epp[M, 1, x] + Epp[M, -3, x])/4, Assumptions -> M > 0 && Element[x, Reals]];
avgC1 = Simplify[(3 Emm[M, 1, x] + Emm[M, -3, x])/4, Assumptions -> M > 0 && Element[x, Reals]];
Print["Z-a Spinmittel E++ = ", avgA, "; Z-c1 Spinmittel E-- = ", avgC1, "; Summe (Spiegelsymmetrie): ", Simplify[avgA + avgC1]];
(* Vorzeichen DE = E(x) - E(0), x > 0 *)
Print["Z-a DE (M=2, x=3/2) = ", Simplify[(avgA /. {M -> 2, x -> 3/2}) - (avgA /. {M -> 2, x -> 0})], " = ", N[(avgA /. {M -> 2, x -> 3/2}) - (avgA /. {M -> 2, x -> 0})]];
Print["Z-c1 DE (M=2, x=3/2) = ", Simplify[(avgC1 /. {M -> 2, x -> 3/2}) - (avgC1 /. {M -> 2, x -> 0})], " = ", N[(avgC1 /. {M -> 2, x -> 3/2}) - (avgC1 /. {M -> 2, x -> 0})]];
Print["Z-b DE (G=1, J=3/2) = ", Simplify[(-Sqrt[J^2 + 4 G^2] /. {J -> 3/2, G -> 1}) - (-Sqrt[J^2 + 4 G^2] /. {J -> 0, G -> 1})]];
(* Vorzeichenbeweis: d^2/dx^2 an x=0 und Monotonie fuer x > 0 *)
Print["Z-a: D[avgA,x] = ", Simplify[D[avgA, x], Assumptions -> M > 0 && x > 0], "  >0 fuer x>0: ", Simplify[D[avgA, x] > 0, Assumptions -> M > 0 && x > 0]];
Print["Z-b: D[-Sqrt[J^2+4G^2], J] < 0 fuer J>0: ", Resolve[ForAll[{J, G}, Element[J, Reals] && Element[G, Reals] && J > 0 && G > 0, D[-Sqrt[J^2 + 4 G^2], J] < 0], Reals]];
(* D3 H444 Lesart A (D = 0): Sektor {|+->,|-+>} *)
blkA[s_, x_] := {{-s x, s x}, {s x, -s x}};
Print["D3 H444 Lesart A Eigenwerte: Triplett ", Eigenvalues[blkA[1, x]], ", Singulett ", Eigenvalues[blkA[-3, x]]];
Print["Z-c2 Spinmittel tiefstes Niveau bei x = 1: ", (3 Min[Eigenvalues[blkA[1, 1]]] + Min[Eigenvalues[blkA[-3, 1]]])/4, " (Triplett -2, Singulett 0 bei x=1; also -3/2 x, fuer x=3/2: ", (3 Min[Eigenvalues[blkA[1, 3/2]]] + Min[Eigenvalues[blkA[-3, 3/2]]])/4, ")"];
(* D4 voller 16x16-Operator, m1=m2=1, x = 1/2, exakte Eigenwerte *)
k4[a_, b_, c_, d_] := KroneckerProduct[a, b, c, d];
H0 = k4[sx, id, id, id] + k4[id, sx, id, id];
SS = k4[id, id, sx, sx] + k4[id, id, sy, sy] + k4[id, id, sz, sz];
Wop = (k4[sx, sx, id, id] + k4[sy, sy, id, id]) . SS;
Hf = H0 + (1/2) Wop;
ev = Sort[Eigenvalues[Hf], Less];
Print["D4 16x16 Eigenwerte (exakt), x = 1/2: ", ev];
lev[{s_, mult_}] := Join[ConstantArray[s/2 + Sqrt[4 + s^2/4], mult], ConstantArray[s/2 - Sqrt[4 + s^2/4], mult], ConstantArray[-s/2 + Sqrt[s^2/4], mult], ConstantArray[-s/2 - Sqrt[s^2/4], mult]];
exp = Sort[Flatten[Map[lev, {{1, 3}, {-3, 1}}]], Less];
Print["D4 Formel-Niveaus: ", exp];
Print["D4 max Abweichung gegen Formel: ", Max[Abs[Simplify[ev - exp]]], "  exakt gleich: ", FullSimplify[ev - exp] === ConstantArray[0, 16]];
