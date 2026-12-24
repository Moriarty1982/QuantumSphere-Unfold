(* k924b, Gegenprobe zu H649 (Teile A, B, C3), eigene Umsetzung. Ein Aufruf, Ausgabe: k924b_out.txt. *)
zeilen = {};
aus[name_, wert_] := AppendTo[zeilen, name <> " = " <> ToString[wert, InputForm]];
fmt[x_] := With[{r = Round[x*10^6]}, If[Divisible[r, 10^6], ToString[r/10^6], ToString[N[r/10^6], InputForm]]];
ausS[name_, s_String] := AppendTo[zeilen, name <> " = " <> s];

(* Cayley-Dickson: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)), Vorzeichen auf Basisindizes *)
kz[x_] := If[x == 0, 1, -1];
sg[0, 0, 0] = 1;
sg[n_, x_, y_] := sg[n, x, y] = Module[{h = 2^(n - 1), a, c},
   a = Mod[x, h]; c = Mod[y, h];
   Which[
    x < h && y < h, sg[n - 1, a, c],
    x < h, sg[n - 1, c, a],
    y < h, sg[n - 1, a, c] kz[c],
    True, -kz[c] sg[n - 1, c, a]]];
sm = Table[sg[5, i, j], {i, 0, 31}, {j, 0, 31}];
mulv[u_, v_] := Module[{res = ConstantArray[0, 32], k},
   Do[Do[k = BitXor[i - 1, j - 1] + 1;
      res[[k]] += sm[[i, j]] u[[i]] v[[j]], {j, Flatten[Position[v, Except[0], {1}, Heads -> False]]}],
    {i, Flatten[Position[u, Except[0], {1}, Heads -> False]]}];
   Expand[res]];
e[x_] := UnitVector[32, x + 1];

(* Browns Abbildungen aus der Definition, mit Hebung blockweise *)
re[a_] := a UnitVector[Length[a], 1];
im[a_] := a - re[a];
brown["psi", a_, b_] := Join[re[a] - im[a]/2 + Sqrt[3]/2 im[b], re[b] - Sqrt[3]/2 im[a] - im[b]/2];
brown["eps", a_, b_] := Join[a, -b];
heb[art_, t_, v_] := Expand[Flatten[(brown[art, Take[#, 2^(t - 1)], Drop[#, 2^(t - 1)]] &) /@ Partition[v, 2^t]]];
namen = {{"psi", 4}, {"eps", 4}, {"psi", 5}, {"eps", 5}};
nm[{a_, t_}] := a <> "_" <> ToString[t];
mat = Table[Transpose[Table[heb[g[[1]], g[[2]], e[x]], {x, 0, 31}]], {g, namen}];

(* A: Automorphismus auf allen 32 x 32 Basisprodukten, Ordnungen, Gruppe *)
Do[With[{M = mat[[k]]},
   aus["a_verletzungen_" <> nm[namen[[k]]],
    Count[Flatten[Table[mulv[M[[All, x + 1]], M[[All, y + 1]]] === Expand[sm[[x + 1, y + 1]] M[[All, BitXor[x, y] + 1]]],
       {x, 0, 31}, {y, 0, 31}]], False]]], {k, 4}];
id = IdentityMatrix[32];
prod[a_, b_] := Expand[a . b];
Do[aus["a_ordnung_" <> nm[namen[[k]]], Length[NestWhileList[prod[mat[[k]], #] &, mat[[k]], # =!= id &, 1, 50]]], {k, 4}];
gruppe = {id}; front = {id};
While[front =!= {} && Length[gruppe] < 200,
  neu = Complement[DeleteDuplicates[Flatten[Table[prod[m, x], {m, mat}, {x, front}], 1]], gruppe];
  gruppe = Join[gruppe, neu]; front = neu];
aus["a_ordnung_sigma5_matrizen", Length[gruppe]];

(* Kopien: alle reellen u != 0 in R^4 mit (e1 x u)(e2 x u) = (e1 e2) x u *)
emb[i_, u_] := Expand[Sum[u[[k + 1]] e[8 k + i], {k, 0, 3}]];
uu = {u0, u1, u2, u3};
s12 = sm[[2, 3]];
gl = Thread[Expand[mulv[emb[1, uu], emb[2, uu]] - s12 emb[3, uu]] == 0] /. True -> Nothing;
loes = DeleteCases[uu /. Solve[gl, uu, Reals], {0, 0, 0, 0}];
aus["a_kopien", Length[loes]];
f[k_] := {Cos[2 Pi k/3], Sin[2 Pi k/3]};
pkt = Flatten[Table[{a, b}, {a, 0, 2}, {b, 0, 2}], 1];
ok9 = Table[Flatten[Outer[Times, f[p[[1]]], f[p[[2]]]]], {p, pkt}];
findU[u_, liste_] := Flatten[Position[N[liste], w_ /; VectorQ[w] && Norm[w - N[u]] < 10^-9, {1}, Heads -> False]];
idx9 = Table[findU[v, loes], {v, ok9}];
aus["a_kopien_oktonionisch", Length[DeleteDuplicates[Flatten[idx9]]]];
alle = N[loes];
(* Bild jeder Kopie: g(e_i x u) = e_i x u' fuer i = 1..7 und g(1) = 1 *)
permVon[M_] := Table[Module[{imgs, u2, ziel},
    imgs = Table[N[M] . N[emb[i, loes[[c]]]], {i, 1, 7}];
    u2 = Table[imgs[[1]][[8 k + 2]], {k, 0, 3}];
    ziel = findU[u2, alle];
    If[Length[ziel] == 1 && Max[Abs[Table[imgs[[i]] - N[emb[i, loes[[ziel[[1]]]]]], {i, 1, 7}]]] < 10^-9 &&
      Norm[N[M][[All, 1]] - N[e[0]]] < 10^-9, ziel[[1]], 0]], {c, Length[loes]}];
perms = permVon /@ gruppe;
aus["a_bilder_keine_kopie", Count[Flatten[perms], 0]];
aus["a_ordnung_auf_kopien", Length[DeleteDuplicates[perms]]];
ids = Flatten[idx9];
kopieVon[p_] := ids[[3 p[[1]] + p[[2]] + 1]];
punktVon[c_] := pkt[[First[FirstPosition[ids, c]]]];
gitter = Table[Module[{bild}, bild = Table[punktVon[p[[kopieVon[q]]]], {q, pkt}];
    Module[{sa, sb}, sa = Table[bild[[3 a + 1, 1]], {a, 0, 2}]; sb = Table[bild[[b + 1, 2]], {b, 0, 2}];
     If[bild === Table[{sa[[q[[1]] + 1]], sb[[q[[2]] + 1]]}, {q, pkt}], {sa, sb}, $Failed]]], {p, perms}];
aus["a_getrennt", Boole[FreeQ[gitter, $Failed]]];
aus["a_faktor_a_ordnung", Length[DeleteDuplicates[gitter[[All, 1]]]]];
aus["a_faktor_b_ordnung", Length[DeleteDuplicates[gitter[[All, 2]]]]];

(* B: Bahnen auf den 84 Tripeln *)
tripel = Subsets[ids, {3}];
aus["b_tripel", Length[tripel]];
act[p_, m_] := Sort[p[[m]]];
bahnen = DeleteDuplicates[Table[Union[Table[act[p, m], {p, perms}]], {m, tripel}]];
aus["b_bahnen", Length[bahnen]];
ausS["b_laengen", StringRiffle[ToString /@ Sort[Length /@ bahnen], " "]];
typ[m_] := Module[{pts = punktVon /@ m, za, sb},
   za = Sort[Table[Count[pts[[All, 1]], a], {a, 0, 2}]]; sb = Sort[Table[Count[pts[[All, 2]], b], {b, 0, 2}]];
   Which[za == {0, 0, 3}, "Zeile", sb == {0, 0, 3}, "Spalte", za == {1, 1, 1} && sb == {1, 1, 1}, "Transversale",
    za == {0, 1, 2} && sb == {0, 1, 2}, "Ecke", za == {0, 1, 2}, "Paar_in_Zeile_plus_freier_Punkt",
    True, "Paar_in_Spalte_plus_freier_Punkt"]];
bahnen = SortBy[bahnen, typ[First[#]] &];
Do[With[{t = typ[First[o]], m = First[o]},
   aus["b_len_" <> t, Length[o]];
   aus["b_stab_" <> t, Count[perms, p_ /; act[p, m] === Sort[m]]]], {o, bahnen}];

(* C3 *)
tens = N[Table[If[k == BitXor[i, j], sm[[i + 1, j + 1]], 0], {i, 0, 31}, {j, 0, 31}, {k, 0, 31}]];
mul[x_, y_] := Developer`ToPackedArray[Flatten[Table[y . sl, {sl, x . tens}], 1]];
raum[c_] := raum[c] = With[{u = N[loes[[c]]]/Norm[N[loes[[c]]]]},
    Join[{N[e[0]]}, Table[Sum[u[[k + 1]] N[e[8 k + i]], {k, 0, 3}], {i, 1, 7}]]];
rg[m_] := Count[SingularValueList[m, Tolerance -> 0], s_ /; s > 10^-8];
onb[m_] := Module[{u, s, v}, {u, s, v} = SingularValueDecomposition[m, Min[Dimensions[m]]];
   Transpose[v][[1 ;; Count[Diagonal[s], x_ /; x > 10^-8]]]];
dimAlg[m_] := Module[{b = onb[m], b2},
   While[True, b2 = onb[Join[b, mul[b, b]]]; If[Length[b2] == Length[b], Return[Length[b]]]; b = b2]];
ass[x_, y_, z_] := Total[Flatten[(mul[mul[x, y], z] - mul[x, mul[y, z]])^2]];
c3[m_] := c3[m] = Module[{cs, r, V},
    cs = SortBy[m, punktVon]; r = raum /@ cs; V = N[loes[[cs]]];
    <|"dim_summe" -> rg[Join @@ r],
     "schnitte" -> Table[16 - rg[Join[r[[p[[1]]]], r[[p[[2]]]]]], {p, {{1, 2}, {1, 3}, {2, 3}}}],
     "rang" -> rg[V], "dim_algebra" -> dimAlg[Join @@ r], "assoz" -> fmt[ass @@ r],
     "assoz6" -> fmt[Total[ass @@@ Permutations[r]]]|>];
Do[With[{t = typ[First[o]], r = c3[First[SortBy[o, Sort[punktVon /@ #] &]]]},
   Do[ausS["c3_" <> t <> "_" <> k, ToString[r[k]]], {k, {"dim_summe", "rang", "dim_algebra", "assoz", "assoz6"}}];
   ausS["c3_" <> t <> "_schnitte", StringRiffle[ToString /@ r["schnitte"], " "]]], {o, bahnen}];
inv[m_] := Values[KeyDrop[c3[m], "assoz"]];
aus["c3_konstant_je_bahn_ohne_einzelreihenfolge", Boole[AllTrue[bahnen, Length[DeleteDuplicates[inv /@ #]] == 1 &]]];
werte[t_] := DeleteDuplicates[inv /@ First[Select[bahnen, typ[First[#]] == t &]]];
aus["c3_werte_transversalen", Length[werte["Transversale"]]];
aus["c3_werte_zeilen", Length[werte["Zeile"]]];
aus["c3_werte_spalten", Length[werte["Spalte"]]];
aus["c3_zeile_ungleich_spalte", Boole[Sort[werte["Zeile"]] =!= Sort[werte["Spalte"]]]];
Print[StringRiffle[zeilen, "\n"]];
