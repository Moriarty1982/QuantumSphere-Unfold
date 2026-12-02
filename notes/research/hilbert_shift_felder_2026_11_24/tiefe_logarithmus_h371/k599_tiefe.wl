(* H371 / k599, Hauptrechnung in Wolfram Language.
   Konforme sl(2) laengs der Tiefe e8 fuer die flache H270-Gleichung auf R^4 (Tripel T plus e8):
   D = E + w, P8 = d/dx8, K8 = 2 x8 (E + w) - r^2 d/dx8 + c xslash.Gamma8 (Spinor) bzw. ohne Spinterm (Skalar).
   Sedenionen per Cayley-Dickson wie qam/recipes/hs_tower.py. *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
conj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := If[Length[x] == 1, x y,
   Module[{h = Length[x]/2, a, b, c, d},
    {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
    Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]]];
nf = 16; e[i_] := UnitVector[nf, i + 1];
L[i_] := L[i] = Transpose[Table[cd[e[i], e[j]], {j, 0, nf - 1}]];
cc = DiagonalMatrix[Table[Boole[MemberQ[{0, 8}, i]], {i, 0, nf - 1}]]; aa = IdentityMatrix[nf] - cc;
say["WL", $Version];
vars = {y1, y2, y3, y4}; r2 = Total[vars^2];
mons[n_] := mons[n] = Times @@ (vars^#) & /@ Reverse@Sort@Select[Tuples[Range[0, n], 4], Total[#] == n &];
gam[t_] := L /@ Append[t, 8];
Dirac[t_][psi_] := Module[{g = gam[t]}, Sum[g[[m]].D[psi, vars[[m]]], {m, 4}]];
xsl[t_][psi_] := Module[{g = gam[t]}, Sum[vars[[m]] g[[m]].psi, {m, 4}]];
eul[f_] := Sum[vars[[m]] D[f, vars[[m]]], {m, 4}];
(* wachsende Loesungen vom Grad n als 16-Vektoren von Polynomen *)
sols[t_, n_] := Module[{dimP = Length[mons[n]], ns, g = gam[t]},
   ns = NullSpace[Normal@Sum[KroneckerProduct[g[[m]], SparseArray[Transpose[
          Table[Module[{p = D[mon, vars[[m]]]}, Lookup[Association[CoefficientRules[p, vars]],
             Key /@ (Exponent[#, vars] & /@ mons[n - 1]), 0]], {mon, mons[n]}]]]], {m, 4}]];
   Table[Table[Sum[v[[i dimP + j]] mons[n][[j]], {j, dimP}], {i, 0, 15}], {v, ns}]];
zeroQv[v_] := AllTrue[Together[v], (# === 0) &];
(* A. Skalar: K8 erhaelt harmonische Funktionen genau fuer w = 1 *)
Ks[w_][f_] := 2 y4 (eul[f] + w f) - r2 D[f, y4];
lap[f_] := Sum[D[f, {x, 2}], {x, vars}];
harmSample = {y1 y2, y1^2 - y4^2, y1 y2 y3, y1^3 - 3 y1 y4^2, y1 y2 y3 y4, y1^4 - 6 y1^2 y2^2 + y2^4};
say["A: w mit Laplace(K8^(w) h) = 0 fuer harmonische Stichproben (Grad 2..4)",
  Solve[Thread[Flatten[CoefficientList[Expand[lap[Ks[w][#]]], vars] & /@ harmSample] == 0], w]];
(* B. Spinor: w, c so, dass K8 Loesungen auf Loesungen abbildet *)
Ksp[t_, w_, c_][psi_] := 2 y4 (eul /@ psi + w psi) - r2 D[psi, y4] + c (xsl[t][L[8].psi]);
Module[{t = {1, 2, 3}, eqs},
  eqs = Flatten[Table[CoefficientList[Expand[#], vars] & /@ Dirac[t][Ksp[t, w, c][psi]], {n, 1, 2}, {psi, sols[t, n]}]];
  say["B: (w, c) mit D(K8 psi) = 0 fuer alle Loesungen n=1,2, Tripel {1,2,3}", Solve[Thread[DeleteDuplicates[eqs] == 0], {w, c}]]];
(* B'. Spinterm aufgeteilt: xslash.Gamma8 = -x8 + Sum_a x_a Gamma_a Gamma_8, also K8^sp = 2 x8 (E + 3/2) - r^2 d8 + Sum_a x_a Gamma_a Gamma_8 *)
say["B': L(e8).L(e8) = -1", L[8].L[8] == -IdentityMatrix[16]];
(* C. Wirkt die sl(2) des Feldes auf den Kernkomponenten wie die skalare mit einem Gewicht w'? *)
kel[t_, n_][psi_] := xsl[t][psi]/r2^(n + 2);
Cdiff[t_, wp_][psi_] := Together[cc.Ksp[t, 2, 1][psi] - (Ks[wp] /@ (cc.psi))];
Module[{res},
  res = Table[Module[{eqs},
      eqs = Flatten[Table[Numerator[Together[#]] & /@ Cdiff[t, wq][psi], {n, 1, 2}, {psi, sols[t, n]}]];
      eqs = DeleteDuplicates[Flatten[CoefficientList[#, vars] & /@ eqs]];
      {t, Solve[Thread[eqs == 0], wq]}], {t, {{1, 2, 3}, {1, 2, 4}, {3, 5, 6}}}];
  say["C: wachsender Zweig, n = 1, 2: w' mit C K8^sp psi = K8^(w') (C psi)", res]];
Module[{t = {1, 2, 3}, eqs},
  eqs = Flatten[Table[Numerator[Together[#]] & /@ Cdiff[t, wq][kel[t, n][psi]], {n, 0, 1}, {psi, If[n == 0, IdentityMatrix[16], sols[t, n]]}]];
  eqs = DeleteDuplicates[Flatten[CoefficientList[#, vars] & /@ eqs]];
  say["C: abfallender Zweig (Kelvin), n = 0, 1, Tripel {1,2,3}: w'", Solve[Thread[eqs == 0], wq]]];
(* Mischung: Anteil von A psi in C K8^sp psi *)
Module[{t = {1, 2, 3}, mix},
  mix = Table[Together[cc.(Sum[vars[[a]] L[t[[a]]].L[8], {a, 3}].(aa.psi))], {psi, sols[t, 1]}];
  say["C: Mischterm C Sum_a x_a Gamma_a Gamma_8 A psi ungleich null (n=1)?", ! AllTrue[Flatten[mix], (# === 0) &]]];
(* D. sl(2)-Relationen auf Loesungen und Einteilung der Elemente *)
Dsp[psi_] := eul /@ psi + 3/2 psi; Psp[psi_] := D[psi, y4]; Kf[t_][psi_] := Ksp[t, 2, 1][psi];
Module[{t = {1, 2, 3}, chk},
  chk = Table[{zeroQv[Dsp[Psp[psi]] - Psp[Dsp[psi]] + Psp[psi]], zeroQv[Dsp[Kf[t][psi]] - Kf[t][Dsp[psi]] - Kf[t][psi]],
      zeroQv[Psp[Kf[t][psi]] - Kf[t][Psp[psi]] - 2 Dsp[psi]]}, {n, 1, 2}, {psi, sols[t, n]}];
  say["D: Einzelpruefung je Relation (alle Loesungen)", Map[AllTrue[#, TrueQ] &, Transpose[Flatten[chk, 1]]]];
  say["D: [D,P] = -P, [D,K] = K, [P,K] = 2D auf allen Loesungen n=1,2 (Tripel {1,2,3})", AllTrue[Flatten[chk], TrueQ]]];
(* Strukturkonstanten -> Killing-Form B(X,X) fuer X = a D + b P + c K *)
ad[{a_, b_, c_}] := Module[{}, (* Basis (D, P, K); [D,P] = -P, [D,K] = K, [P,K] = 2D; Spalten = Bilder *)
   a {{0, 0, 0}, {0, -1, 0}, {0, 0, 1}} + b {{0, 0, 2}, {1, 0, 0}, {0, 0, 0}} + c {{0, -2, 0}, {0, 0, 0}, {-1, 0, 0}}];
killing[v_] := Tr[ad[v].ad[v]];
say["D: Killing-Form B(aD+bP+cK) (symbolisch)", Expand[killing[{a, b, c}]]];
say["D: B(D), B(P), B(P+K), B(P-K)", {killing[{1, 0, 0}], killing[{0, 1, 0}], killing[{0, 1, 1}], killing[{0, 1, -1}]}];
say["D: Signatur der Killing-Form", Sign[Eigenvalues[D[killing[{a, b, c}], {{a, b, c}, 2}]/2]]];
