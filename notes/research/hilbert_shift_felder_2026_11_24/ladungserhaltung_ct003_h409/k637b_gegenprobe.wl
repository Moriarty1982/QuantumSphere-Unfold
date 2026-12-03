(* H409 (k637b): unabhaengige Wolfram-Gegenprobe zu k637_test_h409.py. Exakte Arithmetik. Ohne Urteil. *)
(* Der Evaluator ist zustandslos: jeder Lauf (A, C1, C2-G, C2-KGK, C2-psi) wiederholt den Vorspann. Print-Ausgabe -> k637b_out.txt *)
(* ===================== VORSPANN (in jedem Lauf) ===================== *)
conj[x_] := Join[{First[x]}, -Rest[x]];
mulRek[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]];
  h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[mulRek[a, c] - mulRek[conj[d], b], mulRek[d, a] + mulRek[b, conj[c]]]];
nn = 16; e[i_] := UnitVector[nn, i + 1];
Lm[x_] := Transpose[Table[mulRek[x, e[j]], {j, 0, 15}]];
Rm[x_] := Transpose[Table[mulRek[e[j], x], {j, 0, 15}]];
Id16 = IdentityMatrix[16];
L8 = Lm[e[8]]; R8 = Rm[e[8]]; G = -L8/2 - R8;
K = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]]; KGK = K.G.K;
psi = IdentityMatrix[16];
Do[psi[[i + 1, i + 1]] = -1/2; psi[[i + 1, i + 9]] = -Sqrt[3]/2; psi[[i + 9, i + 1]] = Sqrt[3]/2; psi[[i + 9, i + 9]] = -1/2, {i, 1, 7}];
cm[A_, B_] := A.B - B.A;
pr[args__] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {args}]];
fn[M_] := Simplify[Sqrt[Tr[ConjugateTranspose[M].M]]];
zeroQ[M_] := AllTrue[Flatten[Simplify[M]], # === 0 &];
(* su(3)_c: Derivationen von O (8x8) mit D e7 = 0, eingebettet als 1_2 (x) D auf S = O + O e8 *)
mo[x_, y_] := mulRek[x, y]; e8o[i_] := UnitVector[8, i + 1];
dvars = Array[dd, {8, 8}];
deqs = Flatten[Table[dvars.mo[e8o[i], e8o[j]] - mo[dvars.e8o[i], e8o[j]] - mo[e8o[i], dvars.e8o[j]], {i, 0, 7}, {j, 0, 7}]];
deqs = Join[deqs, dvars.e8o[7]];
{dd0, dM} = CoefficientArrays[deqs, Flatten[dvars]];
dNull = NullSpace[dM];
su3 = Table[KroneckerProduct[IdentityMatrix[2], Partition[v, 8]], {v, dNull}];
commEq[gens_] := Join @@ Table[KroneckerProduct[Id16, Transpose[X]] - KroneckerProduct[X, Id16], {X, gens}];
commDim[gens_] := 256 - MatrixRank[commEq[gens]];
(* Hinweis: pr[...] = Print mit InputForm (lineare Brueche statt 2D-Darstellung). *)
(* ===================== LAUF A ===================== *)
pr["=== H409 k637b Wolfram, Teil A ==="];
pr["G antisymmetrisch: ", G == -Transpose[G], "; psi^3 = 1: ", zeroQ[MatrixPower[psi, 3] - Id16]];
pr["G^2 diagonal: ", DiagonalMatrix[Diagonal[G.G]] == G.G, "; Diagonale auf Kern (e0,e8): ", Diagonal[G.G][[{1, 9}]], "; auf Richtungen: ", Union[Diagonal[G.G][[Complement[Range[16], {1, 9}]]]]];
U = MatrixExp[(2 Pi/3) G];
pr["exp((2pi/3)G) + psi = 0 (exakt): ", zeroQ[U + psi], "; exp((2pi/3)G) - psi = 0: ", zeroQ[U - psi]];
pr["exp(2pi G) = -1: ", zeroQ[MatrixExp[2 Pi G] + Id16], "; exp(4pi G) = 1: ", zeroQ[MatrixExp[4 Pi G] - Id16], "; exp((2pi/3 + 2pi)G) = psi: ", zeroQ[MatrixExp[(2 Pi/3 + 2 Pi) G] - psi]];
pr["exp(2(2pi/3)G) = psi^2: ", zeroQ[MatrixExp[2 (2 Pi/3) G] - psi.psi]];
Ut = Simplify[MatrixExp[t G], t \[Element] Reals];
model = IdentityMatrix[16];
model[[{1, 9}, {1, 9}]] = {{Cos[3 t/2], G[[1, 9]]/(3/2) Sin[3 t/2]}, {G[[9, 1]]/(3/2) Sin[3 t/2], Cos[3 t/2]}};
Do[model[[{i + 1, i + 9}, {i + 1, i + 9}]] = {{Cos[t/2], 2 G[[i + 1, i + 9]] Sin[t/2]}, {2 G[[i + 9, i + 1]] Sin[t/2], Cos[t/2]}}, {i, 1, 7}];
pr["exp(tG) allgemein = Drehmodell (Winkel 3t/2 in (e0,e8), t/2 in (e_i,e_(i+8)), i=1..7): ", zeroQ[Simplify[Ut - model]]];
pr["[psi, G] = 0: ", zeroQ[cm[psi, G]], "; [psi, KGK] = 0: ", zeroQ[cm[psi, KGK]]];

(* ===================== LAUF C1 (Kommutant-Dimensionen) ===================== *)
(* Derivationen g2 von O, Stabilisator von e7 = su(3)_c; Dimensionen exakt: *)
pr["Derivationen g2 von O: Dimension ", Length[NullSpace[CoefficientArrays[Flatten[Table[dvars.mo[e8o[i], e8o[j]] - mo[dvars.e8o[i], e8o[j]] - mo[e8o[i], dvars.e8o[j]], {i, 0, 7}, {j, 0, 7}]], Flatten[dvars]][[2]]]]];
pr["Stabilisator von e7 (su(3)_c): Dimension ", Length[su3], "; [su3, G] = [su3, KGK] = [su3, psi] = 0: ", AllTrue[su3, zeroQ[cm[#, G]] && zeroQ[cm[#, KGK]] && zeroQ[cm[#, psi]] &]];
pr["dim Kommutant {su3} = ", commDim[su3], "; {G, su3} = ", commDim[Prepend[su3, G]], "; {KGK, su3} = ", commDim[Prepend[su3, KGK]], "; {G, KGK, su3} = ", commDim[Join[{G, KGK}, su3]],
  "; {psi, su3} = ", commDim[Prepend[su3, psi]], "; {G, psi, su3} = ", commDim[Join[{G, psi}, su3]], "; {G} = ", commDim[{G}], "; {psi} = ", commDim[{psi}]];
(* ===================== VORSPANN 2 (Ladungsbausteine, fuer Lauf C2) ===================== *)
L7 = Lm[e[7]]; R7 = Rm[e[7]];
P0 = DiagonalMatrix[Table[If[MemberQ[{0, 7, 8, 15}, i], 1, 0], {i, 0, 15}]];
QS = Id16/2 - I/6 L7 - I/3 R7;
ev23 = NullSpace[QS[[2 ;; 7, 2 ;; 7]] - (2/3) IdentityMatrix[6]];
V3 = Table[Join[{0}, v, ConstantArray[0, 9]], {v, ev23}];
colsB = Join[V3, (psi.#) & /@ V3, (psi.psi.#) & /@ V3]; basisB = Transpose[colsB];
P3 = Simplify[basisB.PseudoInverse[basisB]]; P3b = Id16 - P0 - P3;
QL[u_] := P0.(Id16/2 - I/2 Lm[u]).P0 + (2/3) P3 + (1/3) P3b;
QR[u_] := P0.(Id16/2 - I/2 Rm[u]).P0 + (2/3) P3 + (1/3) P3b;
refs = {"Q^L_{+e8}" -> QL[e[8]], "Q^L_{-e8}" -> QL[-e[8]], "Q^R_{+e8}" -> QR[e[8]], "Q^R_{-e8}" -> QR[-e[8]]};
(* ===================== LAUF C2 (Suche; vor dem Lauf XNAME = "G", "KGK" oder "psi" setzen; flach, ohne Module) ===================== *)
specSet = {0, 1/3, 2/3, 1}; specMult = {2, 6, 6, 2};
X = Switch[XNAME, "G", G, "KGK", KGK, "psi", psi]; gens = Prepend[su3, X];
pairs = Flatten[Table[{i, j}, {i, 16}, {j, i + 1, 16}], 1]; avars = Array[aa, Length[pairs]];
Amat = ConstantArray[0, {16, 16}];
Do[Amat[[pairs[[m, 1]], pairs[[m, 2]]]] = avars[[m]]; Amat[[pairs[[m, 2]], pairs[[m, 1]]]] = -avars[[m]], {m, Length[pairs]}];
eqs = Flatten[Table[cm[Amat, g], {g, gens}]];
ns = NullSpace[CoefficientArrays[eqs, avars][[2]]];
Ab = Table[Amat /. Thread[avars -> v], {v, ns}]; r = Length[Ab];
pr["--- Suche mit X = ", XNAME, ": reelle antisymmetrische A im Kommutanten von {X, su3}: Dimension ", r, "; abelsch: ", AllTrue[Flatten[Table[zeroQ[cm[Ab[[i]], Ab[[j]]]], {i, r}, {j, r}]], TrueQ]];
Mg = Sum[{1, 3, 7, 19}[[k]] Ab[[k]], {k, r}];
pr["Charakteristisches Polynom von i Mg (Mg = A1 + 3 A2 + 7 A3 + 19 A4): ", Factor[CharacteristicPolynomial[I Mg, x]]];
lams = Union[Eigenvalues[I Mg]];
PJ = Table[Module[{B = Transpose[NullSpace[I Mg - l Id16]]}, Simplify[B.Inverse[ConjugateTranspose[B].B].ConjugateTranspose[B]]], {l, lams}];
mult = Simplify[Tr[#]] & /@ PJ; nw = Length[PJ];
lab = Table[{If[zeroQ[PJ[[j]].P0 - PJ[[j]]], "neutral", If[zeroQ[PJ[[j]].P3 - PJ[[j]]], "3", If[zeroQ[PJ[[j]].P3b - PJ[[j]]], "3bar", "gemischt"]]], mult[[j]], Simplify[Tr[PJ[[j]].X]/mult[[j]]/I]}, {j, nw}];
pr["Gewichtsraeume (Farbe, Dimension, <X>/i): ", lab];
assigns = Select[Tuples[specSet, nw], (Table[Total[mult[[Flatten[Position[#, q]]]]], {q, specSet}] === specMult) &];
sols = {};
Do[Qc = Simplify[Sum[a[[j]] PJ[[j]], {j, nw}]]; If[zeroQ[Conjugate[Qc] - (Id16 - Qc)], AppendTo[sols, {a, Qc}]], {a, assigns}];
pr["Zahl der Loesungen Q = Summe q_j P_j (Spektrum 0(2), 1/3(6), 2/3(6), 1(2), hermitesch, Qbar = 1 - Q): ", Length[sols], " (Zuordnungen mit passender Vielfachheit geprueft: ", Length[assigns], ")"];
Do[a = sols[[k, 1]]; Qs = sols[[k, 2]];
  dist = Table[{rf[[1]], Simplify[Sqrt[Tr[ConjugateTranspose[Qs - rf[[2]]].(Qs - rf[[2]])]]]}, {rf, refs}];
  best = First[SortBy[dist, N[#[[2]]] &]];
  n3 = zeroQ[Qs.P3 - (2/3) P3] && zeroQ[Qs.P3b - (1/3) P3b];
  Nb = Transpose[NullSpace[Qs]]; nk = Dimensions[Nb][[2]]; Mpsi = PseudoInverse[Nb].psi.Nb;
  pr["Loesung ", k, ": q je Gewichtsraum (Reihenfolge wie oben) ", a,
    "; Spektrum ", Sort[Eigenvalues[Qs]], "; 3 -> 2/3, 3bar -> 1/3: ", n3, "; naechste Bestandsladung ", best[[1]], ", Abstand ", best[[2]],
    "; dim ker Q = ", nk, "; psi invariant auf ker Q: ", zeroQ[psi.Nb - Nb.Mpsi], "; psi|ker: ", Eigenvalues[Mpsi]], {k, Length[sols]}];
pr["Anzahl mit 3 -> 2/3, 3bar -> 1/3: ", Count[sols, s_ /; zeroQ[s[[2]].P3 - (2/3) P3] && zeroQ[s[[2]].P3b - (1/3) P3b]]];
(* ===================== LAUF Z (Zusatz: psi-Sektoren der vier Bestandsladungen, Seitenwirkung; nach der Hauptrechnung) ===================== *)
(* benoetigt Vorspann und Vorspann 2 (refs, P0, P3, P3b) *)
pr["=== H409 k637b Wolfram, Zusatz Z ==="];
om = Exp[2 Pi I/3];
ppro[lam_] := Simplify[(Id16 + Conjugate[lam] psi + Conjugate[lam]^2 psi.psi)/3];
specProj[Q_, q_] := Module[{P = Id16}, Do[If[q2 =!= q, P = P.(Q - q2 Id16)/(q - q2)], {q2, {0, 1/3, 2/3, 1}}]; P];
Do[Module[{nm = rf[[1]], Q = rf[[2]]},
  pr["--- ", nm, " ---"];
  Do[pr["psi = ", lamn[[1]], ": nu ", Simplify[Tr[ppro[lamn[[2]]].P0.specProj[Q, 0]]], ", e+ ", Simplify[Tr[ppro[lamn[[2]]].P0.specProj[Q, 1]]], ", u(3, 2/3) ", Simplify[Tr[ppro[lamn[[2]]].P3.specProj[Q, 2/3]]], ", dbar(3bar, 1/3) ", Simplify[Tr[ppro[lamn[[2]]].P3b.specProj[Q, 1/3]]]], {lamn, {{"1", 1}, {"omega", om}, {"omegabar", Conjugate[om]}}}];
  pr["|[Q, L_x]| (x = e7, e8, e15): ", Table[Simplify[Sqrt[Tr[ConjugateTranspose[cm[Q, Lm[e[i]]]].cm[Q, Lm[e[i]]]]]], {i, {7, 8, 15}}], "; |[Q, R_x]|: ", Table[Simplify[Sqrt[Tr[ConjugateTranspose[cm[Q, Rm[e[i]]]].cm[Q, Rm[e[i]]]]]], {i, {7, 8, 15}}]];
  Module[{Nb = Transpose[NullSpace[Q]]},
   pr["dim ker Q = ", Dimensions[Nb][[2]], "; Kern N (Basis): ", Simplify[Transpose[Nb]], "; psi|N: ", Simplify[Eigenvalues[PseudoInverse[Nb].psi.Nb]]]]],
 {rf, refs}];
