(* k913b: Wolfram-Gegenprobe zu H638. Gesammelter Code der Aufrufe des MCP-Werkzeugs WolframLanguageEvaluator
   (zustandsloser Kern mit Zeitgrenze je Aufruf, daher wiederholt jeder Block seine Definitionen). Ausgaben: k913b_out.txt. *)

(* ===== Aufruf 1: c1, n = 4..7 und Tafelkontrolle ===== *)
s[x_, y_, 1] = 1;
s[x_, y_, nn_] := s[x, y, nn] = Module[{h = nn/2, c}, c[k_] := If[k == 0, 1, -1];
  Which[x < h && y < h, s[x, y, h], x < h, s[y - h, x, h], y < h, c[y] s[x - h, y, h], True, -c[y - h] s[y - h, x - h, h]]];
mk[v_, w_] := If[Length[v] == 1, {v w, v w}, Module[{h = Length[v]/2, v1, v2, w1, w2, p, q, r, t},
  v1 = Take[v, h]; v2 = Drop[v, h]; w1 = Take[w, h]; w2 = Drop[w, h];
  p = mk[v1, w1]; q = mk[w2, v2]; r = mk[w2, v1]; t = mk[v2, w1];
  {Join[p[[1]] - q[[1]], -r[[1]] - t[[1]]], Join[p[[2]] + q[[2]], r[[2]] - t[[2]]]}]];
pc[a_] := DigitCount[a, 2, 1];
Cj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d}, a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
  Join[cd[a, c] - cd[Cj[d], b], cd[d, a] + cd[b, Cj[c]]]]];
Do[nn = 2^n; bad = 0; Do[If[cd[UnitVector[nn, x + 1], UnitVector[nn, y + 1]] =!= s[x, y, nn] UnitVector[nn, BitXor[x, y] + 1], bad++], {x, 0, nn - 1}, {y, 0, nn - 1}]; Print["c1_tafelkontrolle_abw_n", n, " = ", bad], {n, 1, 5}];
SeedRandom[638];
run[n_] := Module[{nn = 2^n, m = 2^n/8, dev = 0, devM = 0, devK = 0, mm, kk, x, y, k, v},
  Do[{mm, kk} = mk[UnitVector[m, a + 1], UnitVector[m, b + 1]];
    If[mm =!= (-1)^pc[BitOr[a, b]] UnitVector[m, BitXor[a, b] + 1] || mm =!= mk[UnitVector[m, b + 1], UnitVector[m, a + 1]][[1]], devM++];
    Do[x = 8 a + i; y = 8 b + j; k = BitXor[x, y];
      (* linke Seite: ein Term s e_k; rechte Seite als Liste der Nichtnull-Eintraege *)
      If[{{k, s[x, y, nn]}} =!= If[i == j,
          DeleteCases[Table[{8 c, -kk[[c + 1]]}, {c, 0, m - 1}], {_, 0}],
          DeleteCases[Table[{8 c + BitXor[i, j], s[i, j, 8] mm[[c + 1]]}, {c, 0, m - 1}], {_, 0}]], dev++], {i, 7}, {j, 7}], {a, 0, m - 1}, {b, 0, m - 1}];
  Do[v = RandomInteger[{-9, 9}, m]; If[mk[v, v][[2]] =!= (v . v) UnitVector[m, 1], devK++], {50}];
  Print["c1_abw_struktur_n", n, " = ", dev]; Print["c1_abw_M_formel_symmetrie_n", n, " = ", devM];
  Print["c1_abw_Kvv_n", n, " = ", devK]; Print["c1_faelle_struktur_n", n, " = ", 49 m^2]];
Do[run[n]; Print["zeit ", TimeUsed[]], {n, 4, 7}];

(* ===== Aufruf 2: c1, n = 8 ===== *)
s[x_, y_, 1] = 1;
s[x_, y_, nn_] := s[x, y, nn] = Module[{h = nn/2, c}, c[k_] := If[k == 0, 1, -1];
  Which[x < h && y < h, s[x, y, h], x < h, s[y - h, x, h], y < h, c[y] s[x - h, y, h], True, -c[y - h] s[y - h, x - h, h]]];
mk[v_, w_] := If[Length[v] == 1, {v w, v w}, Module[{h = Length[v]/2, v1, v2, w1, w2, p, q, r, t},
  v1 = Take[v, h]; v2 = Drop[v, h]; w1 = Take[w, h]; w2 = Drop[w, h];
  p = mk[v1, w1]; q = mk[w2, v2]; r = mk[w2, v1]; t = mk[v2, w1];
  {Join[p[[1]] - q[[1]], -r[[1]] - t[[1]]], Join[p[[2]] + q[[2]], r[[2]] - t[[2]]]}]];
pc[a_] := DigitCount[a, 2, 1];
SeedRandom[638];
n = 8; nn = 256; m = 32; dev = 0; devM = 0; devK = 0;
Do[{mm, kk} = mk[UnitVector[m, a + 1], UnitVector[m, b + 1]];
  If[mm =!= (-1)^pc[BitOr[a, b]] UnitVector[m, BitXor[a, b] + 1] || mm =!= mk[UnitVector[m, b + 1], UnitVector[m, a + 1]][[1]], devM++];
  nzK = DeleteCases[Table[{8 c, -kk[[c + 1]]}, {c, 0, m - 1}], {_, 0}];
  nzM = DeleteCases[Table[{8 c, mm[[c + 1]]}, {c, 0, m - 1}], {_, 0}];
  Do[x = 8 a + i; y = 8 b + j;
    If[{{BitXor[x, y], s[x, y, nn]}} =!= If[i == j, nzK, ({#[[1]] + BitXor[i, j], s[i, j, 8] #[[2]]} & /@ nzM)], dev++], {i, 7}, {j, 7}], {a, 0, m - 1}, {b, 0, m - 1}];
Do[v = RandomInteger[{-9, 9}, m]; If[mk[v, v][[2]] =!= (v . v) UnitVector[m, 1], devK++], {50}];
Print["c1_abw_struktur_n8 = ", dev]; Print["c1_abw_M_formel_symmetrie_n8 = ", devM];
Print["c1_abw_Kvv_n8 = ", devK]; Print["c1_faelle_struktur_n8 = ", 49 m^2]; Print["zeit ", TimeUsed[]];

(* ===== Aufruf 3: c2, n = 4..8 ===== *)
mk[v_, w_] := If[Length[v] == 1, {v w, v w}, Module[{h = Length[v]/2, v1, v2, w1, w2, p, q, r, t},
  v1 = Take[v, h]; v2 = Drop[v, h]; w1 = Take[w, h]; w2 = Drop[w, h];
  p = mk[v1, w1]; q = mk[w2, v2]; r = mk[w2, v1]; t = mk[v2, w1];
  {Join[p[[1]] - q[[1]], -r[[1]] - t[[1]]], Join[p[[2]] + q[[2]], r[[2]] - t[[2]]]}]];
pc[a_] := DigitCount[a, 2, 1];
chi[n_] := Table[I^pc[a] Product[If[BitGet[a, j] == 1, sg[[j]], 1], {j, 1, n - 4}], {sg, Tuples[{1, -1}, n - 4]}, {a, 0, 2^(n - 3) - 1}];
Do[m = 2^(n - 3); r = m/2; X = chi[n];
  mt = Table[mk[UnitVector[m, a], UnitVector[m, b]][[1]], {a, m}, {b, m}];
  d1 = Sum[Count[Flatten[mt . X[[k]] - Conjugate[Outer[Times, X[[k]], X[[k]]]]], z_ /; z =!= 0], {k, r}];
  d2 = Count[Flatten[Table[(-1)^pc[a - 1] X[[k, a]] - Conjugate[X[[k, a]]], {k, r}, {a, m}]], z_ /; z =!= 0];
  d3 = Count[Flatten[Re[Transpose[X] . Conjugate[X]] - r IdentityMatrix[m]], z_ /; z =!= 0];
  Print["c2_abw_mult_n", n, " = ", d1]; Print["c2_abw_dagger_n", n, " = ", d2]; Print["c2_abw_gram_n", n, " = ", d3];
  Print["zeit ", TimeUsed[]], {n, 4, 8}];

(* ===== Aufruf 4: c3, n = 4, 5 (Solve) und Dimension n = 4..6 ===== *)
mk[v_, w_] := If[Length[v] == 1, {v w, v w}, Module[{h = Length[v]/2, v1, v2, w1, w2, p, q, r, t},
  v1 = Take[v, h]; v2 = Drop[v, h]; w1 = Take[w, h]; w2 = Drop[w, h];
  p = mk[v1, w1]; q = mk[w2, v2]; r = mk[w2, v1]; t = mk[v2, w1];
  {Join[p[[1]] - q[[1]], -r[[1]] - t[[1]]], Join[p[[2]] + q[[2]], r[[2]] - t[[2]]]}]];
pc[a_] := DigitCount[a, 2, 1];
chi[n_] := Table[I^pc[a] Product[If[BitGet[a, j] == 1, sg[[j]], 1], {j, 1, n - 4}], {sg, Tuples[{1, -1}, n - 4]}, {a, 0, 2^(n - 3) - 1}];
w3 = {0, 1, (-1 + I Sqrt[3])/2, (-1 - I Sqrt[3])/2};
stdmon[g_, vars_] := Module[{lead, seen, stack, e, f, cnt = 0},
  lead = (First[Keys[CoefficientRules[#, vars, "DegreeReverseLexicographic"]]]) & /@ g;
  seen = <|ConstantArray[0, Length[vars]] -> True|>; stack = {ConstantArray[0, Length[vars]]};
  While[stack =!= {} && cnt < 5000, e = Last[stack]; stack = Most[stack];
    If[! AnyTrue[lead, Min[e - #] >= 0 &], cnt++;
      Do[f = e + UnitVector[Length[vars], i]; If[! KeyExistsQ[seen, f], seen[f] = True; AppendTo[stack, f]], {i, Length[vars]}]]]; cnt];
Do[t0 = TimeUsed[]; m = 2^(n - 3); r = m/2; vars = Array[u, m, 0];
  mt = Table[mk[UnitVector[m, a], UnitVector[m, b]][[1]], {a, m}, {b, m}];
  eqs = Expand[Table[Sum[mt[[a, b, c]] vars[[a]] vars[[b]], {a, m}, {b, m}] - vars[[c]], {c, m}]];
  gb = GroebnerBasis[eqs, vars, MonomialOrder -> DegreeReverseLexicographic];
  Print["c3_dim_n", n, " = ", stdmon[gb, vars]];
  Print["zeit_gb_s_n", n, " = ", TimeUsed[] - t0];
  If[n < 6,
    sols = vars /. Solve[Thread[eqs == 0], vars];
    X = chi[n];
    codes = Table[Table[Module[{z = X[[k]] . sol, hit}, hit = Select[Range[4], PossibleZeroQ[z - w3[[#]]] &]; If[Length[hit] == 1, hit[[1]], -1]], {k, r}], {sol, sols}];
    Print["c3_loesungen_n", n, " = ", Length[sols]];
    Print["c3_reell_n", n, " = ", Count[sols, sol_ /; AllTrue[sol, Abs[Im[N[#, 40]]] < 10^-30 &]]];
    Print["c3_komponenten_ausserhalb_n", n, " = ", Count[Flatten[codes], -1]];
    Print["c3_verschiedene_tupel_n", n, " = ", Length[DeleteDuplicates[codes]]];
    Print["c3_vorhergesagt_n", n, " = ", 4^r]], {n, 4, 6}];

(* ===== Aufruf 5: c3, Idealprobe z^4 - z und Einsetzen der Vorhersage, n = 4..6 ===== *)
mk[v_, w_] := If[Length[v] == 1, {v w, v w}, Module[{h = Length[v]/2, v1, v2, w1, w2, p, q, r, t},
  v1 = Take[v, h]; v2 = Drop[v, h]; w1 = Take[w, h]; w2 = Drop[w, h];
  p = mk[v1, w1]; q = mk[w2, v2]; r = mk[w2, v1]; t = mk[v2, w1];
  {Join[p[[1]] - q[[1]], -r[[1]] - t[[1]]], Join[p[[2]] + q[[2]], r[[2]] - t[[2]]]}]];
pc[a_] := DigitCount[a, 2, 1];
chi[n_] := Table[I^pc[a] Product[If[BitGet[a, j] == 1, sg[[j]], 1], {j, 1, n - 4}], {sg, Tuples[{1, -1}, n - 4]}, {a, 0, 2^(n - 3) - 1}];
Do[m = 2^(n - 3); r = m/2; vars = Array[u, m, 0];
  mt = Table[mk[UnitVector[m, a], UnitVector[m, b]][[1]], {a, m}, {b, m}];
  eqs = Expand[Table[Sum[mt[[a, b, c]] vars[[a]] vars[[b]], {a, m}, {b, m}] - vars[[c]], {c, m}]];
  gb = GroebnerBasis[eqs, vars, MonomialOrder -> DegreeReverseLexicographic];
  red[p_] := Expand[PolynomialReduce[p, gb, vars, MonomialOrder -> DegreeReverseLexicographic][[2]]];
  X = chi[n];
  bad = Count[Table[Module[{z = X[[k]] . vars, q}, q = Expand[z^4 - z];
      red[q /. Complex[a_, b_] :> a] === 0 && red[Expand[(q - (q /. Complex[a_, b_] :> a))/I] /. Complex[a_, b_] :> a] === 0], {k, r}], False];
  Print["c3_ideal_abw_z4_minus_z_n", n, " = ", bad];
  tre = {0, 2, -1, -1}; tim = {0, 0, 1, -1};
  pred = Table[(tre[[c]] . Re[X] + s3 (tim[[c]] . Im[X]))/(2 r), {c, Tuples[Range[4], r]}];
  Print["c3_ideal_vorhergesagt_n", n, " = ", Length[DeleteDuplicates[pred]]];
  Print["c3_ideal_erfuellt_n", n, " = ", Count[pred, p_ /; AllTrue[eqs /. Thread[vars -> p], PolynomialRemainder[#, s3^2 - 3, s3] === 0 &]]];
  Print["zeit ", TimeUsed[]], {n, 4, 6}];

(* ===== Aufruf 6: c3, n = 6: Solve auf der Groebner-Basis ===== *)
mk[v_, w_] := If[Length[v] == 1, {v w, v w}, Module[{h = Length[v]/2, v1, v2, w1, w2, p, q, r, t},
  v1 = Take[v, h]; v2 = Drop[v, h]; w1 = Take[w, h]; w2 = Drop[w, h];
  p = mk[v1, w1]; q = mk[w2, v2]; r = mk[w2, v1]; t = mk[v2, w1];
  {Join[p[[1]] - q[[1]], -r[[1]] - t[[1]]], Join[p[[2]] + q[[2]], r[[2]] - t[[2]]]}]];
pc[a_] := DigitCount[a, 2, 1];
chi[n_] := Table[I^pc[a] Product[If[BitGet[a, j] == 1, sg[[j]], 1], {j, 1, n - 4}], {sg, Tuples[{1, -1}, n - 4]}, {a, 0, 2^(n - 3) - 1}];
m = 8; r = 4; vars = Array[u, m, 0];
mt = Table[mk[UnitVector[m, a], UnitVector[m, b]][[1]], {a, m}, {b, m}];
eqs = Expand[Table[Sum[mt[[a, b, c]] vars[[a]] vars[[b]], {a, m}, {b, m}] - vars[[c]], {c, m}]];
gb = GroebnerBasis[eqs, vars, MonomialOrder -> DegreeReverseLexicographic];
sols = vars /. Solve[Thread[gb == 0], vars];
Print["c3_loesungen_n6 = ", Length[sols]];
w3 = N[{0, 1, (-1 + I Sqrt[3])/2, (-1 - I Sqrt[3])/2}, 50];
num = N[sols, 50];
Print["c3_reell_n6 = ", Count[num, s_ /; Max[Abs[Im[s]]] < 10^-40]];
X = chi[6];
vals = num . Transpose[X];
dist = Map[Min[Abs[# - w3]] &, vals, {2}];
codes = Map[First[Ordering[Abs[# - w3], 1]] &, vals, {2}];
Print["c3_komponenten_ausserhalb_n6 = ", Count[Flatten[dist], d_ /; d >= 10^-40]];
Print["c3_verschiedene_tupel_n6 = ", Length[DeleteDuplicates[codes]]];
tre = {0, 2, -1, -1}; tim = {0, 0, 1, -1};
pred = Table[(tre[[c]] . Re[X] + Sqrt[3] (tim[[c]] . Im[X]))/(2 r), {c, Tuples[Range[4], r]}];
key[l_] := Round[N[l, 30], 10^-12];
pairs = DeleteDuplicates[Transpose[{Flatten[SortBy[sols, key]], Flatten[SortBy[pred, key]]}]];
Print["c3_mengen_abw_exakt_n6 = ", Count[pairs, p_ /; RootReduce[p[[1]] - p[[2]]] =!= 0] + Abs[Length[sols] - Length[pred]]];
Print["zeit ", TimeUsed[]];

(* ===== Aufruf 7: c5 Typ, n = 4..6 ===== *)
s[x_, y_, 1] = 1;
s[x_, y_, nn_] := s[x, y, nn] = Module[{h = nn/2, c}, c[k_] := If[k == 0, 1, -1];
  Which[x < h && y < h, s[x, y, h], x < h, s[y - h, x, h], y < h, c[y] s[x - h, y, h], True, -c[y - h] s[y - h, x - h, h]]];
tre = {0, 2, -1, -1}; tim = {0, 0, 1, -1};
pc[a_] := DigitCount[a, 2, 1];
chi[n_] := Table[I^pc[a] Product[If[BitGet[a, j] == 1, sg[[j]], 1], {j, 1, n - 4}], {sg, Tuples[{1, -1}, n - 4]}, {a, 0, 2^(n - 3) - 1}];
Do[nn = 2^n; m = nn/8; r0 = m/2; d = 2 r0; X = chi[n];
  (* t[i,j][[c,a,b]]: Koeffizient von e_(8c + i xor j) in e_(8a+i) e_(8b+j) *)
  Do[t[i, j] = Table[If[BitXor[a, b] == c, s[8 a + i, 8 b + j, nn], 0], {c, 0, m - 1}, {a, 0, m - 1}, {b, 0, m - 1}], {i, 0, 7}, {j, 0, 7}];
  pr[u_, v_, i_, j_] := Module[{T = t[i, j], f}, f[a_, b_] := (T . b) . a; {f[u[[1]], v[[1]]] + 3 f[u[[2]], v[[2]]], f[u[[1]], v[[2]]] + f[u[[2]], v[[1]]]}];
  codes = Rest[Tuples[Range[4], r0]];
  tab = 0; xx = 0; xxy = 0; az = 0; azf = 0; oct = 0; cnt = <||>; vals = <||>; lines = {};
  Do[r = Count[c, x_ /; x > 1]; cnt[r] = Lookup[cnt, r, 0] + 1;
    u = {tre[[c]] . Re[X], tim[[c]] . Im[X]}; AppendTo[lines, u];
    z = Table[pr[u, u, i, j], {i, 7}, {j, 7}]; good = True;
    Do[want = If[i == j, {-d d r/r0 UnitVector[m, 1], ConstantArray[0, m]}, d s[i, j, 8] u];
      If[z[[i, j]] =!= want, tab++; good = False], {i, 7}, {j, 7}];
    sq = z[[1, 1]];
    If[sq[[2]] =!= ConstantArray[0, m] || Rest[sq[[1]]] =!= ConstantArray[0, m - 1], xx++];
    cc = -sq[[1, 1]]/d^2; vals[r] = Union[Lookup[vals, r, {}], {1/cc}];
    Do[If[pr[u, z[[1, j]], 1, BitXor[1, j]] =!= -d d u, xxy++], {j, 2, 7}];
    (* Alternator (x x) y - x (x y), y = E_2; x y liegt im Block 3 *)
    a1 = pr[sq, u, 0, 2]; a2 = pr[u, z[[1, 2]], 1, 3];
    zero = (a1 === a2); If[zero, az++]; If[zero =!= (r == r0), azf++];
    If[r == r0 && good, oct++], {c, codes}];
  Print["c5_idempotente_geprueft_n", n, " = ", Length[codes]];
  Print["c5_verschiedene_n", n, " = ", Length[DeleteDuplicates[lines]]];
  Print["c5_abw_tafel_n", n, " = ", tab]; Print["c5_abw_xx_n", n, " = ", xx]; Print["c5_abw_x_xy_n", n, " = ", xxy];
  Print["c5_alternator_null_n", n, " = ", az]; Print["c5_alternator_falsch_n", n, " = ", azf]; Print["c5_oktonionisch_n", n, " = ", oct];
  Print["c5_werte_Rr_anzahl_n", n, " = ", Length[Union @@ Values[vals]]];
  Do[Print["c5_Rr_n", n, "_r", r, " = ", StringRiffle[ToString[#, InputForm] & /@ vals[r], ", "]]; Print["c5_anzahl_geprueft_n", n, "_r", r, " = ", cnt[r]], {r, Sort[Keys[cnt]]}];
  Print["c5_summe_geraden_n", n, " = ", Length[codes]];
  Print["zeit ", TimeUsed[]], {n, 4, 6}];

(* ===== Aufruf 8: c5 Produktregel, n = 4..6 ===== *)
mk[v_, w_] := If[Length[v] == 1, {v w, v w}, Module[{h = Length[v]/2, v1, v2, w1, w2, p, q, r, t},
  v1 = Take[v, h]; v2 = Drop[v, h]; w1 = Take[w, h]; w2 = Drop[w, h];
  p = mk[v1, w1]; q = mk[w2, v2]; r = mk[w2, v1]; t = mk[v2, w1];
  {Join[p[[1]] - q[[1]], -r[[1]] - t[[1]]], Join[p[[2]] + q[[2]], r[[2]] - t[[2]]]}]];
pc[a_] := DigitCount[a, 2, 1];
chi[n_] := Table[I^pc[a] Product[If[BitGet[a, j] == 1, sg[[j]], 1], {j, 1, n - 4}], {sg, Tuples[{1, -1}, n - 4]}, {a, 0, 2^(n - 3) - 1}];
tre = {0, 2, -1, -1}; tim = {0, 0, 1, -1};
Do[m = 2^(n - 3); r0 = m/2; d = 2 r0; X = chi[n];
  mt = Table[mk[UnitVector[m, a], UnitVector[m, b]][[1]], {a, m}, {b, m}];
  all = Tuples[Range[4], r0]; codes = Rest[all];
  a = tre[[#]] & /@ codes; b = tim[[#]] & /@ codes;
  P = a . Re[X]; Q = b . Im[X];
  g[A_, B_] := Table[A . mt[[All, All, c]] . Transpose[B], {c, m}];
  wp = g[P, P] + 3 g[Q, Q]; wq = g[P, Q] + g[Q, P];
  bad = 0;
  Do[lre = Sum[Re[X][[k, c]] {wp[[c]], wq[[c]]}, {c, m}]; lim = Sum[Im[X][[k, c]] {wp[[c]], wq[[c]]}, {c, m}];
    rre = d^2 (Outer[Times, a[[All, k]], a[[All, k]]] - 3 Outer[Times, b[[All, k]], b[[All, k]]]);
    rim = -d^2 (Outer[Times, a[[All, k]], b[[All, k]]] + Outer[Times, b[[All, k]], a[[All, k]]]);
    bad += Total[Unitize[{4 lre[[1]] - rre, lre[[2]], lim[[1]], 4 lim[[2]] - rim}], 3], {k, r0}];
  allP = (tre[[#]] & /@ all) . Re[X]; allQ = (tim[[#]] & /@ all) . Im[X];
  set = AssociationThread[Join[d allP, d allQ, 2], ConstantArray[True, Length[all]]];
  rows = Flatten[Transpose[Join[wp, wq], {3, 1, 2}], 1];
  Print["c5_paare_n", n, " = ", Length[rows]];
  Print["c5_produktregel_verletzt_n", n, " = ", bad];
  Print["c5_produkt_ausserhalb_n", n, " = ", Count[rows, x_ /; ! KeyExistsQ[set, x]]];
  Print["c5_produkt_null_n", n, " = ", Count[rows, x_ /; x === ConstantArray[0, 2 m]]];
  Print["zeit ", TimeUsed[]], {n, 4, 6}];

(* ===== Aufruf 9: c6, Ableitungen und Kommutant n = 3..5 (n = 6 in diesem Aufruf abgebrochen) ===== *)
s[x_, y_, 1] = 1;
s[x_, y_, nn_] := s[x, y, nn] = Module[{h = nn/2, c}, c[k_] := If[k == 0, 1, -1];
  Which[x < h && y < h, s[x, y, h], x < h, s[y - h, x, h], y < h, c[y] s[x - h, y, h], True, -c[y - h] s[y - h, x - h, h]]];
prodT[x_, y_, nn_] := s[x, y, nn] UnitVector[nn, BitXor[x, y] + 1];
lm[a_] := Transpose[Table[prodT[a, y, 8], {y, 0, 7}]];
rm[a_] := Transpose[Table[prodT[y, a, 8], {y, 0, 7}]];
br[a_, b_] := a . b - b . a;
ds = Flatten[Table[br[lm[i], lm[j]] + br[lm[i], rm[j]] + br[rm[i], rm[j]], {i, 1, 7}, {j, i + 1, 7}], 1];
derivBad[n_, dl_] := Module[{nn = 2^n, pt, bad = 0, B},
  pt = Table[prodT[x, y, nn], {x, 0, nn - 1}, {y, 0, nn - 1}];
  Do[B = KroneckerProduct[IdentityMatrix[nn/8], D0];
    Do[If[B . pt[[x, y]] =!= B[[All, x]] . pt[[All, y]] + B[[All, y]] . pt[[x]], bad++], {x, nn}, {y, nn}], {D0, dl}]; bad];
Print["c6_anzahl_ableitungen = ", Length[ds]];
Print["c6_abw_ableitung_n3 = ", derivBad[3, ds]];
Print["c6_dim_g2 = ", MatrixRank[Flatten /@ ds]];
Print["c6_abw_ableitung_n4 = ", derivBad[4, ds]];
Do[nn = 2^n; id = IdentityMatrix[nn, SparseArray];
  mat = Join @@ Table[B = SparseArray[KroneckerProduct[IdentityMatrix[nn/8], D0]];
     (* vec_zeilenweise(X B - B X) *)
     KroneckerProduct[id, Transpose[B]] - KroneckerProduct[B, id], {D0, ds}];
  Print["c6_kommutant_dim_n", n, " = ", nn^2 - MatrixRank[mat, Modulus -> 10007]];
  Print["zeit ", TimeUsed[]], {n, 3, 6}];

(* ===== Aufruf 10: c6, Kommutant n = 6 und Kern ===== *)
s[x_, y_, 1] = 1;
s[x_, y_, nn_] := s[x, y, nn] = Module[{h = nn/2, c}, c[k_] := If[k == 0, 1, -1];
  Which[x < h && y < h, s[x, y, h], x < h, s[y - h, x, h], y < h, c[y] s[x - h, y, h], True, -c[y - h] s[y - h, x - h, h]]];
prodT[x_, y_, nn_] := s[x, y, nn] UnitVector[nn, BitXor[x, y] + 1];
lm[a_] := Transpose[Table[prodT[a, y, 8], {y, 0, 7}]];
rm[a_] := Transpose[Table[prodT[y, a, 8], {y, 0, 7}]];
br[a_, b_] := a . b - b . a;
ds = Flatten[Table[br[lm[i], lm[j]] + br[lm[i], rm[j]] + br[rm[i], rm[j]], {i, 1, 7}, {j, i + 1, 7}], 1];
nn = 64; id = IdentityMatrix[nn, SparseArray];
mat = Join @@ Table[B = SparseArray[KroneckerProduct[IdentityMatrix[8], D0]];
   KroneckerProduct[id, Transpose[B]] - KroneckerProduct[B, id], {D0, ds}];
(* Zusammenhangskomponenten des Spalten-Graphen: Rang je Komponente (mod 10007) *)
rows = DeleteDuplicates[Select[mat["AdjacencyLists"] , # =!= {} &]];
nzrows = DeleteDuplicates[DeleteCases[Map[Function[i, i], Range[Length[mat]]], _?(False &)]];
ents = GatherBy[Most[ArrayRules[mat]], #[[1, 1]] &];
rowl = DeleteDuplicates[Map[Sort[{#[[1, 2]], #[[2]]} & /@ #] &, ents]];
comps = ConnectedComponents[Graph[Range[nn^2], Flatten[Map[Function[r, UndirectedEdge[r[[1, 1]], #] & /@ Rest[r[[All, 1]]]], rowl]]]];
compOf = Association[Flatten[MapIndexed[Function[{c, k}, # -> k[[1]] & /@ c], comps]]];
byComp = GroupBy[rowl, compOf[#[[1, 1]]] &];
rk = Total[KeyValueMap[Function[{k, rs}, Module[{cols = comps[[k]], pos}, pos = AssociationThread[cols, Range[Length[cols]]];
   MatrixRank[SparseArray[Flatten[MapIndexed[Function[{r, i}, {i[[1]], pos[#[[1]]]} -> #[[2]] & /@ r], rs]], {Length[rs], Length[cols]}], Modulus -> 10007]]], byComp]];
Print["c6_kommutant_dim_n6 = ", nn^2 - rk];
Print["zeit ", TimeUsed[]];
(* Kern von HS(6) *)
core = Range[0, 56, 8];
closedBad = Count[Flatten[Table[! MemberQ[core, BitXor[x, y]], {x, core}, {y, core}]], True];
cc = Table[s[x, y, 64] Boole[BitXor[x, y] == z], {x, core}, {y, core}, {z, core}];
pr[a_, b_] := Sum[a[[i]] b[[j]] cc[[i, j]], {i, 8}, {j, 8}];
e = IdentityMatrix[8];
as = Table[pr[cc[[i, j]], e[[k]]] - pr[e[[i]], cc[[j, k]]], {i, 8}, {j, 8}, {k, 8}];
z8 = ConstantArray[0, 8];
Print["c6_kern_dim = ", Length[core]];
Print["c6_kern_abw_abschluss = ", closedBad];
Print["c6_kern_abw_alternativ_links = ", Count[Flatten[Table[as[[i, j, k]] + as[[j, i, k]] =!= z8, {i, 8}, {j, 8}, {k, 8}]], True]];
Print["c6_kern_abw_alternativ_rechts = ", Count[Flatten[Table[as[[i, j, k]] + as[[i, k, j]] =!= z8, {i, 8}, {j, 8}, {k, 8}]], True]];
Print["c6_kern_nicht_assoziative_tripel = ", Count[Flatten[as, 2], v_ /; v =!= z8]];
Print["c6_kern_nicht_annulliert = ", Total[Table[Count[Flatten[KroneckerProduct[IdentityMatrix[8], D0][[All, core + 1]]], x_ /; x != 0], {D0, ds}]]];
Print["zeit ", TimeUsed[]];
