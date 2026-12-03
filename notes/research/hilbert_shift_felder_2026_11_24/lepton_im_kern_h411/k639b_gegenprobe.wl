(* H411 (k639b): unabhaengige Wolfram-Gegenprobe zu k639_test_h411.py, Teile A, C-K1, C-K3(b). Exakte Arithmetik. Ohne Urteil. *)
(* Der Evaluator ist zustandslos: jeder Lauf wiederholt den Vorspann. Vor dem Lauf SC = 1 oder -1 setzen (sign(c)). Print-Ausgabe -> k639b_out.txt *)
(* Iop = SC*R(e8) (reelle Matrix; Wolfram-I ist die imaginaere Einheit). E+: Iop v = i v, PE = (1 - i Iop)/2. W+ = Q^L_{+e8}, W- = Q^L_{-e8}. *)
(* ===================== VORSPANN ===================== *)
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
psi = IdentityMatrix[16];
Do[psi[[i + 1, i + 1]] = -1/2; psi[[i + 1, i + 9]] = -Sqrt[3]/2; psi[[i + 9, i + 1]] = Sqrt[3]/2; psi[[i + 9, i + 9]] = -1/2, {i, 1, 7}];
cm[A_, B_] := A.B - B.A;
pr[args__] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {args}]];
zeroQ[M_] := AllTrue[Flatten[Simplify[M]], # === 0 &];
L7 = Lm[e[7]]; R7 = Rm[e[7]];
P0 = DiagonalMatrix[Table[If[MemberQ[{0, 7, 8, 15}, i], 1, 0], {i, 0, 15}]];
QS = Id16/2 - I/6 L7 - I/3 R7;
ev23 = NullSpace[QS[[2 ;; 7, 2 ;; 7]] - (2/3) IdentityMatrix[6]];
V3 = Table[Join[{0}, v, ConstantArray[0, 9]], {v, ev23}];
colsB = Join[V3, (psi.#) & /@ V3, (psi.psi.#) & /@ V3]; basisB = Transpose[colsB];
P3 = Simplify[basisB.PseudoInverse[basisB]]; P3b = Id16 - P0 - P3;
QL[u_] := P0.(Id16/2 - I/2 Lm[u]).P0 + (2/3) P3 + (1/3) P3b;
Pk = DiagonalMatrix[Table[If[MemberQ[{0, 8}, i], 1, 0], {i, 0, 15}]];
Pd = DiagonalMatrix[Table[If[MemberQ[{7, 15}, i], 1, 0], {i, 0, 15}]];
Pcol = Id16 - P0;
specProj[Q_, q_] := Module[{P = Id16}, Do[If[q2 =!= q, P = P.(Q - q2 Id16)/(q - q2)], {q2, {0, 1/3, 2/3, 1}}]; Simplify[P]];
Wsets = {"W+" -> QL[e[8]], "W-" -> QL[-e[8]]};
Iop = SC Rm[e[8]]; PE = (Id16 - I Iop)/2;
Jm = L8.G - Id16/2;                  (* Gamma8 G = 1/2 + J, H288 *)
walls = {"Antikink(Kern)" -> (Id16 + Jm)/2, "Kink(14 Richtungen)" -> (Id16 - Jm)/2};
pr["=== H411 k639b Wolfram, sign(c) = ", SC, " ==="];
(* ---- A ---- *)
pr["A: Spur PE = ", Tr[PE], "; PE Projektor: ", zeroQ[PE.PE - PE], "; J^2 = 1: ", zeroQ[Jm.Jm - Id16], "; Gamma8 G Eigenwerte (3/2, -1/2): ", Sort[Eigenvalues[L8.G]] // Tally // (ToString[#, InputForm] &)];
pr["A: [G,PE]=[J,PE]=[Pk,PE]=[Pd,PE]=[P3,PE]=0: ", AllTrue[{G, Jm, Pk, Pd, P3}, zeroQ[cm[#, PE]] &]];
Do[Module[{PL = ln[[2]], d, g2},
   d = Simplify[Tr[PL]]; g2 = Simplify[-Tr[PL.G.G]/d];
   pr["A: Linie ", ln[[1]], ": Dim ", d, ", |G|^2 = ", g2, " (G^2 = -|G|^2 auf Raum: ", zeroQ[(G.G + g2 Id16).PL], "), G/i = ", Simplify[Tr[PL.G]/d/I]]],
  {ln, {"Kern" -> PE.Pk, "Richtungen" -> PE.Pd, "farbig3" -> PE.P3, "farbig3bar" -> PE.P3b}}];
kv = Sqrt[2] PE.e[0]; dv = Sqrt[2] PE.e[7];
pr["A: <k|k> = ", Simplify[Conjugate[kv].kv], ", <d|d> = ", Simplify[Conjugate[dv].dv], ", <k|d> = ", Simplify[Conjugate[kv].dv]];
Sw = Simplify[Id16 - Outer[Times, kv, Conjugate[kv]] - Outer[Times, dv, Conjugate[dv]] + Outer[Times, kv, Conjugate[dv]] + Outer[Times, dv, Conjugate[kv]]];
pr["A: S unitaer: ", zeroQ[Sw.ConjugateTranspose[Sw] - Id16], "; S vertauscht mit PE: ", zeroQ[cm[Sw, PE]], "; mit P3, P3b: ", zeroQ[cm[Sw, P3]] && zeroQ[cm[Sw, P3b]]];
Module[{Qp = "W+" /. Wsets, Qm = "W-" /. Wsets, nc},
  pr["A: (S Q_W+ S^+ - Q_W-).PE = 0: ", zeroQ[(Sw.Qp.ConjugateTranspose[Sw] - Qm).PE], "; (S Q_W- S^+ - Q_W+).PE = 0: ", zeroQ[(Sw.Qm.ConjugateTranspose[Sw] - Qp).PE]];
  nc = Simplify[Sqrt[Tr[ConjugateTranspose[cm[Sw.PE, G.PE]].cm[Sw.PE, G.PE]]]];
  pr["A: ||[S, G|E+]|| (Frobenius) = ", nc, " = ", N[nc]]];
(* ---- C-K1 ---- *)
pr["K1: [Gamma8 G, Q_W+] = [Gamma8 G, Q_W-] = 0: ", zeroQ[cm[L8.G, "W+" /. Wsets]] && zeroQ[cm[L8.G, "W-" /. Wsets]], "; [Gamma8 G, PE] = 0: ", zeroQ[cm[L8.G, PE]]];
Do[Module[{Q = w[[2]], sums = {}},
   Do[Module[{Pw = wl[[2]], dims, sq, dw},
      dims = Table[{q, Simplify[Tr[PE.Pw.specProj[Q, q]]]}, {q, {0, 1/3, 2/3, 1}}];
      dw = Simplify[Tr[PE.Pw]]; sq = Simplify[Total[q*d & @@@ dims]];
      AppendTo[sums, sq];
      pr["K1 ", w[[1]], " ", wl[[1]], ": E+-Zustaende ", dw, "; (q, Dim) = ", dims, "; Sum q = ", sq, "; JR-Ladung = +-", sq/2]],
    {wl, walls}];
   pr["K1 ", w[[1]], " Wandpaar: Sum q beider Waende = ", Total[sums], " (Spur Q auf E+ = ", Simplify[Tr[PE.Q]], "); gleiche Vorzeichen: +-", Total[sums]/2, "; entgegengesetzt (Kink - Antikink)/2 = ", (sums[[2]] - sums[[1]])/2]],
  {w, Wsets}];
(* ---- C-K3 (b) ---- *)
Do[Module[{v = vv[[2]], pv},
   pv = PE.v;
   pr["K3b ", vv[[1]], ": |PE v|^2 = ", Simplify[Conjugate[pv].pv], "; " , StringRiffle[Table[w[[1]] <> " q-Gewichte {q->w}: " <> ToString[Table[q -> Simplify[Conjugate[pv].specProj[w[[2]], q].pv/(Conjugate[pv].pv)], {q, {0, 1/3, 2/3, 1}}], InputForm], {w, Wsets}], "; "]]],
  {vv, {"1" -> e[0], "e8" -> e[8], "e7" -> e[7], "e15" -> e[15]}}];
pr["K3b: PE e8 = i*SC*PE 1: ", zeroQ[PE.e[8] - I SC PE.e[0]], "; PE e15 = +-i PE e7 (+): ", zeroQ[PE.e[15] - I PE.e[7]], ", (-): ", zeroQ[PE.e[15] + I PE.e[7]]];
pr["Ende k639b, sign(c) = ", SC];
