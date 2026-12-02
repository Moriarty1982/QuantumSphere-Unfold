(* H367 / k595, Hauptrechnung in Wolfram Language.
   Querimpulse des H270-Symbols auf S^3 = SU(2) quantisiert: p_a -> 2 J_R,a
   (Einheitsradius, -Laplace = 4 J^2 = k(k+2)). Sedenionen per Cayley-Dickson,
   Konvention wie qam/recipes/hs_tower.py: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)). *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
conj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := If[Length[x] == 1, x y,
   Module[{h = Length[x]/2, a, b, c, d},
    {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
    Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]]];
n = 16; e[i_] := UnitVector[n, i + 1];
L[i_] := L[i] = Transpose[Table[cd[e[i], e[j]], {j, 0, n - 1}]];
id16 = IdentityMatrix[n];
say["WL", $Version];
say["Clifford {L_mu,L_nu}+2 delta, mu,nu=1..8, max abs",
  Max[Abs[Flatten[Table[L[m].L[v] + L[v].L[m] + 2 KroneckerDelta[m, v] id16, {m, 8}, {v, 8}]]]]];
cc = DiagonalMatrix[Table[Boole[MemberQ[{0, 8}, i]], {i, 0, n - 1}]]; aa = id16 - cc;
say["C L_a L_b C = 0 fuer a!=b in 1..7",
  AllTrue[Flatten[Table[If[a != b, cc.L[a].L[b].cc == 0 id16, True], {a, 7}, {b, 7}]], TrueQ]];
(* Spin-Matrizen fuer j = k/2 *)
spin[k_] := Module[{j = k/2, m, jp},
   m = Table[j - s, {s, 0, k}];
   jp = Table[If[r == c - 1, Sqrt[j (j + 1) - m[[c]] (m[[c]] + 1)], 0], {r, k + 1}, {c, k + 1}];
   {(jp + ConjugateTranspose[jp])/2, (jp - ConjugateTranspose[jp])/(2 I), DiagonalMatrix[m]}];
(* Fano-Geraden der Oktaven in dieser Konvention: e_a e_b = +- e_c *)
prodIdx[a_, b_] := First@Flatten@Position[cd[e[a], e[b]], _?(# != 0 &)] - 1;
triples = Subsets[Range[7], {3}];
lineQ[t_] := prodIdx[t[[1]], t[[2]]] == t[[3]];
say["Anzahl Tripel, davon Geraden", {Length[triples], Count[triples, _?lineQ]}];
ham[t_, k_, p8_, js_] := N@Sum[KroneckerProduct[I L[t[[r]]], 2 js[[r]]], {r, 3}] +
   p8 KroneckerProduct[I L[8], IdentityMatrix[k + 1]];
zeroQ[m_] := Max[Abs[Flatten[N[m]]]] < 10^-9;
spec[m_] := Sort[Tally[Round[Chop[Eigenvalues[N[m]], 10^-9], 10^-6]]];
analyse[t_, k_, p8_, js_] := Module[{h, h2, cK, aK, bbd, bdb, aha},
   h = ham[t, k, p8, js]; h2 = h.h;
   cK = KroneckerProduct[cc, IdentityMatrix[k + 1]]; aK = KroneckerProduct[aa, IdentityMatrix[k + 1]];
   bbd = cK.h.aK.h.cK; bdb = aK.h.cK.h.aK; aha = aK.h2.aK;
   <|"H2minpoly" -> zeroQ[(h2 - (k^2 + p8^2) IdentityMatrix[16 (k + 1)]).(h2 - ((k + 2)^2 + p8^2) IdentityMatrix[16 (k + 1)])],
     "H2spec" -> spec[h2],
     "BBdag==k(k+2)C" -> zeroQ[bbd - k (k + 2) cK],
     "CH2C==(k(k+2)+p8^2)C" -> zeroQ[cK.h2.cK - (k (k + 2) + p8^2) cK],
     "BdagB spec" :> spec[bdb], "AH2A spec" :> spec[aha]|>];
(* 1. Volle Durchmusterung: alle Tripel, beide Orientierungen, k=0..4, p8=0,1,3 *)
res = Flatten[Table[
    Module[{js = spin[k], tt = If[o == 1, t, t[[{2, 1, 3}]]], r},
     r = analyse[tt, k, p8, js];
     {lineQ[t], k, r["H2minpoly"], r["BBdag==k(k+2)C"], r["CH2C==(k(k+2)+p8^2)C"]}],
    {t, triples}, {o, 1, 2}, {k, 0, 4}, {p8, {0, 1, 3}}], 3]; (* maschinengenau, Toleranz 1e-9 *)
say["Faelle gesamt", Length[res]];
say["alle: H2 hat Minimalpolynom (x-k^2-p8^2)(x-(k+2)^2-p8^2)", AllTrue[res[[All, 3]], TrueQ]];
say["alle: BB^dag = k(k+2) C", AllTrue[res[[All, 4]], TrueQ]];
say["alle: C H^2 C = (k(k+2)+p8^2) C", AllTrue[res[[All, 5]], TrueQ]];
(* 2. Spektren je Klasse (Gerade / keine Gerade), p8 = 0 und 1 *)
Do[Module[{t = SelectFirst[triples, lineQ[#] == lq &], r},
   Do[r = analyse[t, k, p8, spin[k]];
    Print["Gerade=", lq, " T=", t, " k=", k, " p8=", p8,
     " | H^2: ", r["H2spec"], " | B^dag B: ", r["BdagB spec"], " | A H^2 A: ", r["AH2A spec"]],
    {k, 0, 3}, {p8, {0, 1}}]], {lq, {True, False}}];
(* 3. Kontrolle: J_L statt J_R (Vorzeichen der Kommutatoren umgekehrt) *)
jl[k_] := -Transpose /@ spin[k];
say["J_L-Variante, Gerade, k=1..3: BB^dag = k(k+2) C und Minimalpolynom",
  Table[With[{r = analyse[SelectFirst[triples, lineQ], k, 1, jl[k]]}, {r["BBdag==k(k+2)C"], r["H2minpoly"]}], {k, 1, 3}]];
(* 4. Kontrolle H366: kommutierende Impulse mit |p_perp|^2 = k(k+2) *)
Module[{t = SelectFirst[triples, lineQ], k = 2, q, h, bb},
  q = {2, 2, 0}; (* |q|^2 = 8 = k(k+2) *)
  h = Sum[q[[r]] I L[t[[r]]], {r, 3}] + 3 I L[8];
  bb = cc.h.aa.h.cc;
  say["c-Zahl-Kontrolle k=2: BB^dag - 8 C == 0", bb - 8 cc == 0 id16];
  say["c-Zahl-Kontrolle: Spektrum H^2 (nur |p|^2 = 17)", spec[h.h]]];
(* 5. Wo liegt (k+1)^2 ? Gewichtete Mittel der Dirac-Zweige *)
say["Kern-Mittel der Zweige: (k^2 (k+2) + (k+2)^2 k)/(2k+2) - k(k+2)",
  Simplify[(k^2 (k + 2) + (k + 2)^2 k)/(2 k + 2) - k (k + 2)]];
say["(k+1)^2 - k(k+2)", Expand[(k + 1)^2 - k (k + 2)]];
