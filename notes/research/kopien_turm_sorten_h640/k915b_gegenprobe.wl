pr[n_, v_] := Print[n <> " = " <> ToString[v, InputForm]];
(* Vorzeichentabelle von A_7 durch Verdopplung: e_x e_y = S[[x+1,y+1]] e_{BitXor[x,y]} *)
dbl[s_] := Module[{m = Length[s], c},
  c = Table[If[j == 1, 1, -1], {j, m}];
  ArrayFlatten[{{s, Transpose[s]},
    {s . DiagonalMatrix[c], -Transpose[s] . DiagonalMatrix[c]}}]];
S = Developer`ToPackedArray[Nest[dbl, {{1}}, 7]];
dim = 128;
idx = Table[BitXor[i, j] + 1, {i, 0, dim - 1}, {j, 0, dim - 1}];
sgnL = Table[S[[BitXor[i, j] + 1, j + 1]], {i, 0, dim - 1}, {j, 0, dim - 1}];
Lm[u_] := Partition[u[[Flatten[idx]]], dim] sgnL;
(* Browns Abbildungen; jede Matrix ist (P + Sqrt[3] Q)/4 mit ganzzahligen P, Q *)
genPQ[type_, t_] := Module[{h = 2^(t - 1), P, Q, o, a, b, c},
  P = ConstantArray[0, {dim, dim}]; Q = P;
  Do[o = j 2^t;
    Do[a = o + x + 1; b = o + h + x + 1; c = If[x == 0, 1, -1];
      If[type == "eps",
        P[[a, a]] = 4; P[[b, b]] = -4,
        (* a' = (a + 3 conj a + r3 (b - conj b))/4,  b' = (b + 3 conj b - r3 (a - conj a))/4 *)
        P[[a, a]] = 1 + 3 c; Q[[a, b]] = 1 - c;
        P[[b, b]] = 1 + 3 c; Q[[b, a]] = -(1 - c)],
      {x, 0, h - 1}],
    {j, 0, dim/2^t - 1}];
  {Developer`ToPackedArray[P], Developer`ToPackedArray[Q]}];
genList = Flatten[Table[{{"eps", t}, {"psi", t}}, {t, 4, 7}], 1];
gens = genPQ @@@ genList;
(* Bahnen: kleinste Marke entlang der Permutationen *)
orbitLabels[perms_] := Module[{lab = Range[Length[First[perms]]], old, new},
  While[True, old = lab;
    Do[new = MapThread[Min, {lab, lab[[p]]}]; new[[p]] = MapThread[Min, {new[[p]], new}];
      lab = new, {p, perms}];
    lab = lab[[lab]];
    If[lab === old, Break[]]];
  lab];
(* Aufruf 1 *)
viol = Table[Module[{P, Q, x, sg, tg, lp, lq, A, B, bad = 0},
  {P, Q} = g;
  Do[lp = Lm[P[[All, x]]]; lq = Lm[Q[[All, x]]];
    A = lp . P + 3 lq . Q; B = lp . Q + lq . P;
    tg = idx[[x]]; sg = S[[x]];
    A = A - 4 Transpose[sg Transpose[P[[All, tg]]]];
    B = B - 4 Transpose[sg Transpose[Q[[All, tg]]]];
    bad += Total[Unitize[Total[Unitize[A] + Unitize[B]]]],
    {x, 1, dim}];
  bad], {g, gens}];
pr["b1_verletzungen_summe", Total[viol]];
(* Paare (P, Q, Nenner) *)
mm[{p1_, q1_, d1_}, {p2_, q2_, d2_}] := {p1 . p2 + 3 q1 . q2, p1 . q2 + q1 . p2, d1 d2};
eqm[{p1_, q1_, d1_}, {p2_, q2_, d2_}] := d2 p1 == d1 p2 && d2 q1 == d1 q2;
mats = Append[#, 4] & /@ gens;
one = {IdentityMatrix[dim], ConstantArray[0, {dim, dim}], 1};
ordok = Table[Module[{e = mats[[2 i - 1]], p = mats[[2 i]], p2, p3, epe, r1, r2, r3},
  p2 = mm[p, p]; p3 = mm[p2, p]; epe = mm[mm[e, p], e];
  r1 = eqm[mm[e, e], one] && ! eqm[e, one];
  r2 = eqm[p3, one] && ! eqm[p, one];
  r3 = eqm[epe, p2];
  {Boole[r1 && r3], Boole[r2 && r3]}], {i, 4}];
pr["b1_ordnungen_ok", Total[Flatten[ordok]]];
pr["b1_vertauschen_verletzt", Count[
  Flatten[Table[If[genList[[i, 2]] != genList[[j, 2]] && i < j,
    Boole[eqm[mm[mats[[i]], mats[[j]]], mm[mats[[j]], mats[[i]]]]], Nothing], {i, 8}, {j, 8}]], 0]];
(* Aufruf 2 *)
tpl = IntegerDigits[Range[4^8 - 1], 4, 8]; nk = Length[tpl]; (* Codes 0,1,2,3 = 0,1,w,conj w; Nummer = FromDigits[z,4] *)
sig = Table[1 - 2 BitGet[s, j], {s, 0, 7}, {j, 0, 2}];
pc = Table[DigitCount[a, 2, 1], {a, 0, 15}];
sgnchi = Table[Product[If[BitGet[a, j + 1] == 1, sig[[s, j + 1]], 1], {j, 0, 2}], {s, 8}, {a, 0, 15}];
(* 2 Re((-I)^p z) = p + q r3, Zeile: Code, Spalte: p mod 4 *)
tabp = {{0, 0, 0, 0}, {2, 0, -2, 0}, {-1, 0, 1, 0}, {-1, 0, 1, 0}};
tabq = {{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 1, 0, -1}, {0, -1, 0, 1}};
contrib[tab_, s_] := Developer`ToPackedArray[Table[sgnchi[[s, a + 1]] tab[[c + 1, Mod[pc[[a + 1]], 4] + 1]], {c, 0, 3}, {a, 0, 15}]];
ucp = Sum[contrib[tabp, s][[tpl[[All, s]] + 1]], {s, 8}];
ucq = Sum[contrib[tabq, s][[tpl[[All, s]] + 1]], {s, 8}];
rows = Join[ucp, ucq, 2];
index = AssociationThread[rows -> Range[nk]];
pr["kopien_verschieden", Length[index]];
cols = Table[8 a + 2, {a, 0, 15}]; rest = Complement[Range[dim], cols];
bad = 0;
perms = Table[Module[{Pg, Qg, A, B, keys, img, leak, ok},
  {Pg, Qg} = gens[[g]];
  A = ucp . Transpose[Pg[[All, cols]]] + 3 ucq . Transpose[Qg[[All, cols]]];
  B = ucq . Transpose[Pg[[All, cols]]] + ucp . Transpose[Qg[[All, cols]]];
  leak = Unitize[Total[Unitize[A[[All, rest]]] + Unitize[B[[All, rest]]], {2}]];
  keys = Join[A[[All, cols]], B[[All, cols]], 2];
  ok = Unitize[Total[Unitize[Mod[keys, 4]], {2}]];
  img = Lookup[index, Quotient[keys, 4], 0];
  img = MapThread[If[#2 + #3 > 0, 0, #1] &, {img, leak, ok}];
  bad += Count[img, 0];
  Developer`ToPackedArray[img]], {g, 8}];
pr["b1_bilder_keine_kopie", bad];
(* Regel aus Teil 2; Spalte s+1 gehoert zu sigma mit Bits s *)
omul[z_, e_] := (1 - Unitize[z]) 0 + Unitize[z] (Mod[z - 1 + e, 3] + 1);
conjc[z_] := z /. {2 -> 3, 3 -> 2};
rule[{"psi", 4}] := omul[tpl, ConstantArray[2, {nk, 8}]];
rule[{"psi", t_}] := omul[tpl, ConstantArray[Mod[-sig[[All, t - 4]], 3], nk]];
rule[{"eps", 4}] := Developer`ToPackedArray[conjc[tpl[[All, Table[7 - s + 1, {s, 0, 7}]]]]];
rule[{"eps", t_}] := tpl[[All, Table[BitXor[s, 2^(t - 5)] + 1, {s, 0, 7}]]];
pred = Table[rule[g] . (4^Range[7, 0, -1]), {g, genList}];
pr["b5_abweichungen_teil2", Total[Table[Total[Unitize[perms[[g]] - pred[[g]]]], {g, 8}]]];
lab = orbitLabels[perms];
reps = Union[lab]; len = Lookup[Counts[lab], reps];
rk = Total[Unitize[tpl], {2}]; rr = rk[[reps]];
pr["b2_bahnen_n7", Length[reps]];
Do[pr["b3_bahnen_n7_r" <> ToString[r], Count[rr, r]], {r, 8}];
ans = {{24}, {36}, {216}, {54, 108, 162, 648}, {648, 1296}, {324, 648, 1296}, {648, 1296}, {81, 162, 324, 648, 1296}};
Do[Do[pr["b4_n7_r" <> ToString[r] <> "_len" <> ToString[L], Count[Pick[len, rr, r], L]],
  {L, Union[ans[[r]], Pick[len, rr, r]]}], {r, 8}];
Do[pr["b4_n7_verschiedene_laengen_r" <> ToString[r], Length[Union[Pick[len, rr, r]]]], {r, 8}];
std = FromDigits[ConstantArray[1, 8], 4];
orb = Flatten[Position[lab, lab[[std]]]];
pr["b6_bahn_standard", Length[orb]];
affine = Sort[Flatten[Table[FromDigits[Table[Mod[a1 + {a2, a3, a4} . sig[[s]], 3] + 1, {s, 8}], 4],
  {a1, 0, 2}, {a2, 0, 2}, {a3, 0, 2}, {a4, 0, 2}]]];
pr["b6_affin_gleich_bahn", Boole[Length[Union[affine]] == 81 && affine === Sort[orb]]];
pr["b5_gruppenordnung_n7", GroupOrder[PermutationGroup[PermutationCycles /@ perms]]];
(* alternative Elemente: x = 16 e1(x)u = p + q r3; (x x) y = x (x y) fuer alle y <=> L_{xx} = L_x.L_x *)
alt[k_] := Module[{p, q, lp, lq, xp, xq},
  p = ConstantArray[0, dim]; q = p; p[[cols]] = ucp[[k]]; q[[cols]] = ucq[[k]];
  lp = Lm[p]; lq = Lm[q];
  xp = lp . p + 3 lq . q; xq = lp . q + lq . p;
  Lm[xp] == lp . lp + 3 lq . lq && Lm[xq] == lp . lq + lq . lp];
al = alt /@ reps;
pr["b6_alternative_bahnen", Count[al, True]];
pr["b6_alternative_kopien", Total[Pick[len, al, True]]];
(* Aufruf 3: abstrakt; Codes 0,1,2,3 = 0,1,w,conj w; s = -1 konjugiert *)
act[z_, s_, e_] := If[z == 0, 0, Mod[If[s == 1, z - 1, 1 - z] + e, 3] + 1];
qlist[k_] := Table[1 - 2 BitGet[m, j], {m, 0, 2^(k - 1) - 1}, {j, 0, k - 2}]; (* Spalte j+1 = sigma_(j+2) *)
absPerms[k_] := Module[{d = k - 1, nq = 2^(k - 1), Z, W, q, tab, apply, num},
  q = qlist[k];
  Z = IntegerDigits[Range[4^nq - 1], 4, nq]; W = 4^Range[nq - 1, 0, -1];
  tab[s_, e_] := Developer`ToPackedArray[Table[act[z, s, e], {z, 0, 3}]];
  apply[s_, taum_, ex_] := Transpose[Table[tab[s, ex[[i]]][[Z[[All, BitXor[i - 1, taum] + 1]] + 1]], {i, nq}]] . W;
  Join[{apply[1, 0, ConstantArray[2, nq]]},
    Table[apply[1, 0, Mod[-q[[All, b - 1]], 3]], {b, 2, k}],
    {apply[-1, nq - 1, ConstantArray[0, nq]]},
    Table[apply[1, 2^(b - 2), ConstantArray[0, nq]], {b, 2, k}]]];
Do[Module[{perms = absPerms[k], lab, reps, nq = 2^(k - 1), rr},
  lab = orbitLabels[perms]; reps = Union[lab];
  pr["abstrakt_bahnen_k" <> ToString[k], Length[reps]];
  If[k == 4, rr = Total[Unitize[IntegerDigits[reps, 4, nq]], {2}];
    Do[pr["abstrakt_bahnen_k4_r" <> ToString[r], Count[rr, r]], {r, 8}]]], {k, 1, 4}];
(* Burnside: alle 6^k Elemente; Fixbelegungen je Stelle bzw. Paar durch Ausprobieren *)
single = Association[Flatten[Table[{s, e} -> Count[Range[0, 3], z_ /; z == act[z, s, e]], {s, {1, -1}}, {e, 0, 2}]]];
pair = Association[Flatten[Table[{s, e1, e2} -> Count[Tuples[Range[0, 3], 2], {z1_, z2_} /; z1 == act[z2, s, e1] && z2 == act[z1, s, e2]],
  {s, {1, -1}}, {e1, 0, 2}, {e2, 0, 2}]]];
expo[k_, a_] := Module[{q = qlist[k]}, Table[Mod[a[[1]] + Rest[a] . q[[i]], 3], {i, 2^(k - 1)}]];
fixsum[k_] := Module[{nq = 2^(k - 1), tot = 0, ex},
  Do[ex = expo[k, a];
    Do[Do[tot += If[taum == 0, Product[single[{s, ex[[i]]}], {i, nq}],
        Product[With[{j = BitXor[i - 1, taum] + 1}, If[j > i, pair[{s, ex[[i]], ex[[j]]}], 1]], {i, nq}]],
      {taum, 0, nq - 1}], {s, {1, -1}}],
    {a, Tuples[Range[0, 2], k]}];
  tot];
Do[With[{f = fixsum[k]},
  pr["fixpunktsumme_k" <> ToString[k], f];
  pr["burnside_sorten_k" <> ToString[k], f/6^k - 1]], {k, 1, 5}];
(* Kontrolle: direktes Durchzaehlen aller Tupel je Element *)
Do[Module[{nq = 2^(k - 1), all, tot = 0, ex, img},
  all = Tuples[Range[0, 3], nq];
  Do[ex = expo[k, a];
    Do[Do[tot += Count[all, z_ /; z == Table[act[z[[BitXor[i - 1, taum] + 1]], s, ex[[i]]], {i, nq}]],
      {taum, 0, nq - 1}], {s, {1, -1}}],
    {a, Tuples[Range[0, 2], k]}];
  pr["fixpunktsumme_direkt_k" <> ToString[k], tot]], {k, 1, 3}];
(* Aufruf 4: zweiter Weg ueber Traegerklassen unter den Verschiebungen *)
zweiter[k_] := Module[{nq = 2^(k - 1), q, maps, imgs, canon, subsets, reps, total = 0, full = 0},
  q = Table[Prepend[Table[1 - 2 BitGet[m, j], {j, 0, k - 2}], 1], {m, 0, nq - 1}];
  (* Traeger als Bitmaske; imgs[[tau+1, S]] = tau S *)
  subsets = Range[2^nq - 1];
  imgs = Table[Sum[BitGet[subsets, p] 2^BitXor[p, t], {p, 0, nq - 1}], {t, 0, nq - 1}];
  canon = MapThread[Min, imgs, 1];
  reps = Union[canon];
  Do[Module[{pts, stab, B, sum, contr, n},
    pts = Flatten[Position[Reverse[IntegerDigits[S0, 2, nq]], 1]] - 1;
    n = Length[pts];
    stab = Select[Range[0, nq - 1], imgs[[# + 1, S0]] == S0 &];
    B = q[[pts + 1]];
    sum = Sum[Module[{Pm, M},
      Pm = Table[Boole[pts[[j]] == BitXor[pts[[i]], t]], {i, n}, {j, n}];
      M = Join[s Pm - IdentityMatrix[n], B, 2];
      3^(n - MatrixRank[M, Modulus -> 3])], {t, stab}, {s, {1, -1}}];
    contr = sum/(2 Length[stab]);
    If[! IntegerQ[contr], Print["NICHT GANZZAHLIG: ", {k, S0, contr}]];
    total += contr; If[n == nq, full += contr]], {S0, reps}];
  {total, full, Length[reps]}];
Do[pr["zweiter_weg_k" <> ToString[k], zweiter[k][[1]]], {k, 1, 4}];
res5 = zweiter[5];
pr["stufe8_zweiter_weg", res5[[1]]];
pr["stufe8_zweiter_weg_r16", res5[[2]]];
pr["stufe8_klassen", res5[[3]]];
