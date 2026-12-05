(* k672b Gegenprobe zu k672 (H442): T1, T2 (lineare Suche ueber Clifford-Basis), T4 symbolisch. Wolfram Language.
   Ausgefuehrt in drei Bloecken (Block 1 = T1, Block 2 = T2, Block 3 = T4) ueber den MCP-Evaluator (zustandslos, daher Definitionen je Block).
   Hinweis: im Evaluator ist LeviCivita nicht definiert; B_i = sigma^{23}, sigma^{31}, sigma^{12} explizit. *)

(* ===== Block 1: T1 ===== *)
sx = PauliMatrix[1]; sy = PauliMatrix[2]; sz = PauliMatrix[3]; s0 = IdentityMatrix[2]; zz = ConstantArray[0, {2, 2}];
blk[p_, q_, r_, s_] := ArrayFlatten[{{p, q}, {r, s}}];
repr[name_] := Module[{g0, gs, g5},
  g0 = If[name === "Dirac", blk[s0, zz, zz, -s0], blk[zz, s0, s0, zz]];
  gs = Join[{g0}, Table[blk[zz, sg, -sg, zz], {sg, {sx, sy, sz}}]];
  g5 = I gs[[1]] . gs[[2]] . gs[[3]] . gs[[4]];
  {gs, g5}];
smn[gs_, m_, n_] := I/2 (gs[[m]] . gs[[n]] - gs[[n]] . gs[[m]]);
forms[gs_] := Module[{g0 = gs[[1]]},
  Join[Table[g0 . smn[gs, 1, i + 1], {i, 3}], {g0 . smn[gs, 3, 4], g0 . smn[gs, 4, 2], g0 . smn[gs, 2, 3]}]];
pa = Array[xa, 4]; pb = Array[yb, 4];
psi = pa + I pb; psic = pa - I pb;
bil[p_, pc_, am_] := Table[Expand[pc . aa . p], {aa, am}];
Print["=== T1 ==="];
Do[
 {gs, g5} = repr[name]; am = forms[gs];
 Print[name, ": g5^2 = 1: ", g5 . g5 == IdentityMatrix[4], "; A_a hermitesch: ", And @@ (HermitianMatrixQ /@ am)];
 c = Cos[t]; s = Sin[t];
 uu = c IdentityMatrix[4] + I s g5; uc = c IdentityMatrix[4] - I s g5;
 b0 = bil[psi, psic, am]; b1 = bil[uu . psi, uc . psic, am];
 rp = Join[Table[b1[[i]] - (Cos[2 t] b0[[i]] - Sin[2 t] b0[[i + 3]]), {i, 3}], Table[b1[[i + 3]] - (Cos[2 t] b0[[i + 3]] + Sin[2 t] b0[[i]]), {i, 3}]];
 rm = Join[Table[b1[[i]] - (Cos[2 t] b0[[i]] + Sin[2 t] b0[[i + 3]]), {i, 3}], Table[b1[[i + 3]] - (Cos[2 t] b0[[i + 3]] - Sin[2 t] b0[[i]]), {i, 3}]];
 rp = Simplify[Expand[TrigExpand[rp]] /. Cos[t]^2 -> 1 - Sin[t]^2];
 rm = Simplify[Expand[TrigExpand[rm]] /. Cos[t]^2 -> 1 - Sin[t]^2];
 Print[name, ": E'+iB' = exp(+2 i t)(E+iB): Nullreste ", rp, " -> exakt: ", AllTrue[rp, # === 0 &], "; exp(-2 i t) exakt: ", AllTrue[rm, # === 0 &]],
 {name, {"Dirac", "chiral"}}];

(* ===== Block 2: T2 (linear) ===== *)
sx = PauliMatrix[1]; sy = PauliMatrix[2]; sz = PauliMatrix[3]; s0 = IdentityMatrix[2]; zz = ConstantArray[0, {2, 2}];
blk[p_, q_, r_, s_] := ArrayFlatten[{{p, q}, {r, s}}];
g0 = blk[s0, zz, zz, -s0];
gs = Join[{g0}, Table[blk[zz, sg, -sg, zz], {sg, {sx, sy, sz}}]];
g5 = I gs[[1]] . gs[[2]] . gs[[3]] . gs[[4]];
smn[m_, n_] := I/2 (gs[[m]] . gs[[n]] - gs[[n]] . gs[[m]]);
am = Join[Table[g0 . smn[1, i + 1], {i, 3}], {g0 . smn[3, 4], g0 . smn[4, 2], g0 . smn[2, 3]}];
basis = Join[{IdentityMatrix[4]}, gs, {g5}, Table[gs[[m]] . g5, {m, 4}], Flatten[Table[gs[[m]] . gs[[n]], {m, 4}, {n, m + 1, 4}], 1]];
names = Join[{"1"}, Table["g" <> ToString[m - 1], {m, 4}], {"g5"}, Table["g" <> ToString[m - 1] <> "g5", {m, 4}],
   Flatten[Table["s" <> ToString[m - 1] <> ToString[n - 1], {m, 4}, {n, m + 1, 4}]]];
Print["=== T2 (linear; Clifford-Basis x exp(i t g5), t=k Pi/8; Pruefung mit 40-stelliger Zahlenarithmetik, Toleranz 1e-30) ==="];
Print["Basisgroesse ", Length[basis], ", Rang ", MatrixRank[Flatten /@ basis]];
tgt[s1_, s2_] := Join[Table[s1 am[[i + 3]], {i, 3}], Table[s2 am[[i]], {i, 3}]];
ok[mm_, s1_, s2_] := AllTrue[Flatten[Table[Chop[N[ConjugateTranspose[mm] . am[[j]] . mm - tgt[s1, s2][[j]], 40], 10^-30], {j, 6}]], # == 0 &];
Do[
 hits = Flatten[Table[
    With[{mm = basis[[ai]] . (Cos[k Pi/8] IdentityMatrix[4] + I Sin[k Pi/8] g5)}, If[ok[mm, s1, s2], {names[[ai]], k}, Nothing]],
    {ai, 16}, {k, 0, 7}], 1];
 Print["linear Ziel (E'=", s1, " B, B'=", s2, " E): Treffer ", Length[hits], " ", hits],
 {s1, {1, -1}}, {s2, {1, -1}}];

(* ===== Block 3: T4 ===== *)
xm = PauliMatrix[1]; zm = PauliMatrix[3]; i2 = IdentityMatrix[2];
Print["=== T4 ==="];
hh = -g1 KroneckerProduct[xm, i2] - g2 KroneckerProduct[i2, xm] + jj KroneckerProduct[zm, zm];
Print["Eigenwerte: ", Eigenvalues[hh]];
e0 = -Sqrt[jj^2 + (g1 + g2)^2];
Print["charpoly(E0) Nullrest: ", Simplify[CharacteristicPolynomial[hh, lam] /. lam -> e0]];
ser = Normal[Series[e0, {jj, 0, 4}]] // Simplify; Print["Reihe: ", ser];
Print["J^2-Koeff: ", Simplify[Coefficient[ser, jj, 2]], "; J^4-Koeff: ", Simplify[Coefficient[ser, jj, 4]]];
Print["G1=G2: J^2-Koeff = ", Simplify[Coefficient[ser, jj, 2] /. g2 -> g1]];
Print["G2->0: ", Normal[Series[e0 /. g2 -> 0, {jj, 0, 2}]], "; Verhaeltnis ours/(-1/(2 G1)) = ", Simplify[Coefficient[ser, jj, 2]/(-1/(2 g1)) /. g2 -> 0]];
Print["Verhaeltnis allgemein ours/KG = ", Simplify[Coefficient[ser, jj, 2]/(-1/(2 g1))]];
Print["G2->oo: Limit E0+G1+G2 = ", Limit[e0 + g1 + g2, g2 -> Infinity, Assumptions -> {g1 > 0, jj > 0}], "; Limit J^2-Koeff = ", Limit[Coefficient[ser, jj, 2], g2 -> Infinity, Assumptions -> g1 > 0]];
