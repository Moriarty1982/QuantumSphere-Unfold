(* H410 (k638b): unabhaengige Wolfram-Gegenprobe zu k638_test_h410.py, Teile A und C. Exakte Arithmetik. Ohne Urteil. *)
(* Der Evaluator ist zustandslos: jeder Lauf wiederholt den Vorspann. Vor dem Lauf SC = 1 oder -1 setzen (sign(c)). Print-Ausgabe -> k638b_out.txt *)
(* I = SC*R(e8) (reelle Matrix Iop; das Wolfram-I ist die imaginaere Einheit). E+ : Iop v = i v, Projektor PE = (1 - i Iop)/2. *)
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

Pk = DiagonalMatrix[Table[If[MemberQ[{0, 8}, i], 1, 0], {i, 0, 15}]];
Pd = DiagonalMatrix[Table[If[MemberQ[{7, 15}, i], 1, 0], {i, 0, 15}]];
Pcol = Id16 - P0;
om = Exp[2 Pi I/3];
ppro[lam_] := Simplify[(Id16 + Conjugate[lam] psi + Conjugate[lam]^2 psi.psi)/3];
specProj[Q_, q_] := Module[{P = Id16}, Do[If[q2 =!= q, P = P.(Q - q2 Id16)/(q - q2)], {q2, {0, 1/3, 2/3, 1}}]; Simplify[P]];
Iop = SC Rm[e[8]]; PE = (Id16 - I Iop)/2;
pr["=== H410 k638b Wolfram, sign(c) = ", SC, " ==="];
pr["R8^2 = -1: ", zeroQ[Rm[e[8]].Rm[e[8]] + Id16], "; Spur PE = ", Simplify[Tr[PE]], "; PE Projektor: ", zeroQ[PE.PE - PE], "; [G,R8] = 0: ", zeroQ[cm[G, Rm[e[8]]]], "; [L8,R8] = 0: ", zeroQ[cm[Lm[e[8]], Rm[e[8]]]]];
pr["Spur PE.Pk, PE.Pd, PE.Pcol: ", Simplify[Tr[PE.Pk]], ", ", Simplify[Tr[PE.Pd]], ", ", Simplify[Tr[PE.Pcol]], "; [Pk,PE]=[Pd,PE]=[Pcol,PE]=[P3,PE]=[P3b,PE]=[psi,PE]=[G,PE]=0: ", AllTrue[{Pk, Pd, Pcol, P3, P3b, psi, G}, zeroQ[cm[#, PE]] &]];
expected = {{"neutral", 0} -> 1, {"neutral", 1} -> 1, {"3", 2/3} -> 3, {"3bar", 1/3} -> 3};
Do[Module[{nm = rf[[1]], Q = rf[[2]], A, ReQ, QI, rows, cnt, lesarten},
  A = Simplify[(Q - Conjugate[Q])/(2 I)]; ReQ = Simplify[(Q + Conjugate[Q])/2];
  QI = Simplify[Id16/2 + Iop.A];
  pr["--- ", nm, " (sign(c) = ", SC, ") ---"];
  pr["Re Q = 1/2: ", zeroQ[ReQ - Id16/2], "; A reell antisymmetrisch: ", zeroQ[A + Transpose[A]] && zeroQ[Im[A]], "; [Q,I] = 0: ", zeroQ[cm[Q, Iop]], "; [A,I] = 0: ", zeroQ[cm[A, Iop]], "; [Q_I,I] = 0: ", zeroQ[cm[QI, Iop]], "; (Q_I - Q).PE = 0: ", zeroQ[(QI - Q).PE]];
  lesarten = {{"Lesart (2) Q mit aeusserem i", Q}, {"Lesart (1) Q_I = 1/2 + I A", QI}};
  Do[Module[{Qx = ls[[2]], rows, cnt, spec},
    spec = Sort[Flatten[Table[ConstantArray[q, Simplify[Tr[PE.specProj[Qx, q]]]], {q, {0, 1/3, 2/3, 1}}]]];
    pr[ls[[1]], ": Spektrum auf E+ (Summe 8): ", spec, "; [Qx,PE] = 0: ", zeroQ[cm[Qx, PE]]];
    rows = {};
    Do[Module[{PJ, d, g2},
      PJ = Simplify[PE.bl[[2]].co[[2]].specProj[Qx, q]]; d = Simplify[Tr[PJ]];
      If[d =!= 0,
       g2 = Simplify[-Tr[PJ.G.G]/d];
       AppendTo[rows, {bl[[1]], co[[1]], q, d, g2, zeroQ[(G.G + g2 Id16).PJ], Table[Simplify[Tr[PJ.ppro[l[[2]]]]], {l, {{"1", 1}, {"w", om}, {"wbar", Conjugate[om]}}}]}]]],
     {bl, {{"Kern", Pk}, {"Richt", Pd}, {"farbig", Pcol}}}, {co, {{"neutral", P0}, {"3", P3}, {"3bar", P3b}}}, {q, {0, 1/3, 2/3, 1}}];
    Do[pr["   Block ", r[[1]], ", Farbe ", r[[2]], ", q = ", r[[3]], ", Dim ", r[[4]], ", |G|^2 = ", r[[5]], " (G^2 = -|G|^2 exakt auf Raum: ", r[[6]], "), psi-Dim (1, w, wbar): ", r[[7]]], {r, rows}];
    pr["   Summe der Dimensionen: ", Total[rows[[All, 4]]]];
    cnt = Normal[GroupBy[rows, {#[[2]], #[[3]]} &, Total[#[[All, 4]]] &]];
    pr["   Teilcheninhalt (Farbe, q) -> Zahl: ", cnt, "; = eine Generation: ", Sort[Normal[cnt]] === Sort[expected]];
    Module[{PN = specProj[Qx, 0], dimcap},
     dimcap = Simplify[Tr[PE.PN]];
     pr["   ker Qx cap E+: Dimension ", dimcap, "; [PN,PE] = 0: ", zeroQ[cm[PN, PE]], "; psi-Dim (1, w, wbar) auf N cap E+: ", Table[Simplify[Tr[PE.PN.ppro[l]]], {l, {1, om, Conjugate[om]}}], "; |G|^2 auf N cap E+: ", If[dimcap === 0, "-", Simplify[-Tr[PE.PN.G.G]/dimcap]]]]],
   {ls, lesarten}]],
 {rf, refs}];
pr["Ende k638b, sign(c) = ", SC];
