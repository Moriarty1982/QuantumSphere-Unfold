(* k912b: Wolfram-Gegenprobe zu H637. Gesammelter Code aller Aufrufe des MCP-Werkzeugs WolframLanguageEvaluator
   (zustandsloser Kern, daher wiederholt jeder Block seine Definitionen). Ausgaben: k912b_out.txt. *)

(* ===== Aufruf 1: Formel S6 fuer n = 4..7 ===== *)
Cj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := Which[Length[x] == 1, x y, AllTrue[x, # === 0 &] || AllTrue[y, # === 0 &], ConstantArray[0, Length[x]], True,
  Module[{h = Length[x]/2, a, b, c, d}, a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
   Join[cd[a, c] - cd[Cj[d], b], cd[d, a] + cd[b, Cj[c]]]]];
un[n_, i_] := UnitVector[2^n, i + 1];
Do[m = 2^(n - 3); bad = 0;
  Do[If[cd[un[n, 8 j + 1], un[n, 8 k + 2]] =!= (-1)^DigitCount[BitOr[j, k], 2, 1] un[n, 8 BitXor[j, k] + 3], bad++], {j, 0, m - 1}, {k, 0, m - 1}];
  Print["F_ABWEICHUNGEN_n", n, " = ", bad], {n, 4, 7}]

(* ===== Aufruf 2: n = 4 symbolisch, feste Punkte, Kopien, Bezugsachsen, Teil D ===== *)
conjv[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := Which[Length[x] == 1, x y, AllTrue[x, # === 0 &] || AllTrue[y, # === 0 &], ConstantArray[0, Length[x]], True,
  Module[{h = Length[x]/2, a, b, c, d}, a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
   Join[cd[a, c] - cd[conjv[d], b], cd[d, a] + cd[b, conjv[c]]]]];
emb[p_, v_] := Flatten[Table[Join[{0}, v[[k]] p], {k, Length[v]}]];
v = {t1, t2};
prod = Expand[cd[emb[UnitVector[7, 1], v], emb[UnitVector[7, 2], v]]];
basisV = Table[emb[UnitVector[7, i], v], {i, 7}];
rest = Expand[prod - Sum[(prod . basisV[[i]]) basisV[[i]], {i, 7}] - prod[[1]] UnitVector[16, 1]];
Print["PRODUKT = ", DeleteCases[Thread[Range[0, 15] -> prod], _ -> 0]];
Print["REST_nichtnull = ", DeleteCases[Thread[Range[0, 15] -> (Factor /@ rest)], _ -> 0]];
r1 = Reduce[And @@ Thread[rest == 0] && t1^2 + t2^2 == 1, {t1, t2}, Reals];
Print["ABSCHLUSS = ", r1];
Print["AEQ_abschluss_t2(3t1^2-t2^2)=0 : ", Resolve[ForAll[{t1, t2}, t1^2 + t2^2 == 1, Equivalent[And @@ Thread[rest == 0], t2 (3 t1^2 - t2^2) == 0]], Reals]];
s = Expand[(t1 + I t2)^2]; sre = ComplexExpand[Re[s]]; sim = ComplexExpand[Im[s]];
cre = ComplexExpand[Re[Conjugate[s]^2 - s]]; cim = ComplexExpand[Im[Conjugate[s]^2 - s]];
Print["AEQ_abschluss_conj(s)^2=s : ", Resolve[ForAll[{t1, t2}, t1^2 + t2^2 == 1, Equivalent[And @@ Thread[rest == 0], cre == 0 && cim == 0]], Reals]];
(* Fehlerhafte Form (Solve ueber Reals mit nichtreeller Konstante); Ergebnis verworfen, Ersatz in Aufruf 3 *)
Print["FIX_S = ", Solve[(x - I y)^2 == x + I y, {x, y}, Reals]];
Print["FIX_S_ANZAHL = ", Length[Solve[(x - I y)^2 == x + I y, {x, y}, Reals]]];
fs = Sort[({x, y} /. #) & /@ Solve[(x - I y)^2 == x + I y, {x, y}, Reals], OrderedQ[N[{#1, #2}]] &];
Do[Print["FIX_S_", i - 1, "_RE = ", N[fs[[i, 1]], 15]]; Print["FIX_S_", i - 1, "_IM = ", N[fs[[i, 2]], 15]], {i, Length[fs]}];
fx = Sort[N[x /. Solve[2 x^2 - 1 == x, x], 15]];
Do[Print["FIX_X_", i - 1, " = ", fx[[i]]], {i, 2}];
Do[sk = ComplexExpand[Exp[2 I (i 60 Degree)]]; Print["RE_S_", i, " = ", N[ComplexExpand[Re[sk]], 15]]; Print["IM_S_", i, " = ", N[ComplexExpand[Im[sk]], 15]], {i, 0, 2}];
signs[tr_] := Table[Cos[2 (60 k - tr) Degree], {k, 0, 2}];
red = Reduce[Times @@ signs[u] == 0 && 0 <= u < 180, u, Reals];
zs = Sort[u /. Solve[Times @@ signs[u] == 0 && 0 <= u < 180, u, Reals], Less];
Print["REDUCE = ", red]; Print["Nullstellen = ", zs];
good = Select[zs, Sort[Sign[FullSimplify[signs[#]]]] === {-1, 0, 1} &];
Do[Print["BEZUG_", i - 1, " = ", N[good[[i]], 10]], {i, Length[good]}];
mids = Table[(zs[[i]] + Append[Rest[zs], zs[[1]] + 180][[i]])/2, {i, Length[zs]}];
Print["Mitten_je_einmal = ", Table[Sort[Sign[FullSimplify[signs[m]]]] === {-1, 0, 1}, {m, mids}]];
cls[t_] := With[{a = 2 t Degree}, {Sign[Cos[a]], Sign[Sin[a]]} === {Sign[Cos[-2 a]], Sign[Sin[-2 a]]}];
brk = Union[Flatten[{Range[0, 180, 45/2], Range[0, 180, 45]}]];
len = Total[Table[If[cls[(brk[[i]] + brk[[i + 1]])/2], brk[[i + 1]] - brk[[i]], 0], {i, Length[brk] - 1}]];
Print["ANTEIL_Mass_exakt = ", len/180];
grid = Range[0, 17999]/100;
sg[z_] := If[Abs[z] < 10^-9, 0, Sign[z]];
cnt = Count[grid, t_ /; With[{a = N[2 t Degree]}, sg[Cos[a]] == sg[Cos[-2 a]] && sg[Sin[a]] == sg[Sin[-2 a]]]];
Print["ANTEIL_Paar = ", N[cnt/18000, 10]];

(* ===== Aufruf 3 (KORRIGIERT): feste Punkte von s -> conj(s)^2 ===== *)
eqs = {ComplexExpand[Re[(x - I y)^2 - (x + I y)]] == 0, ComplexExpand[Im[(x - I y)^2 - (x + I y)]] == 0};
Print["GLEICHUNGEN = ", eqs];
sol = Solve[eqs, {x, y}, Reals];
Print["LOESUNGEN = ", InputForm[sol]];
fs = SortBy[({x, y} /. #) & /@ sol, N];
Print["FIX_S_ANZAHL = ", Length[fs]];
Do[Print["FIX_S_", i - 1, "_RE = ", CForm[N[fs[[i, 1]], 16]]]; Print["FIX_S_", i - 1, "_IM = ", CForm[N[fs[[i, 2]], 16]]], {i, Length[fs]}];

(* ===== Aufruf 4: die 3, 15, 255 Geraden exakt ===== *)
conjv[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := Which[Length[x] == 1, x y, AllTrue[x, # === 0 &] || AllTrue[y, # === 0 &], ConstantArray[0, Length[x]], True,
  Module[{h = Length[x]/2, a, b, c, d}, a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
   Join[cd[a, c] - cd[conjv[d], b], cd[d, a] + cd[b, conjv[c]]]]];
un[n_, i_] := UnitVector[2^n, i + 1];
Do[m = 2^(n - 3); R = m/2;
 e12 = cd[un[3, 1], un[3, 2]][[4]];
 M = Table[With[{p = cd[un[n, 8 j + 1], un[n, 8 k + 2]]}, Table[p[[8 l + 4]]/e12, {l, 0, m - 1}]], {j, 0, m - 1}, {k, 0, m - 1}];
 MM[u_, w_] := Table[Expand[u . M[[All, All, l]] . w], {l, m}];
 sig = Tuples[{1, -1}, n - 4];
 A = Table[I^Mod[j, 2] Product[(sig[[s, a - 1]] I)^BitGet[j, a - 1], {a, 2, n - 3}], {s, Length[sig]}, {j, 0, m - 1}];
 Ar = Join[Re[A], Im[A]];
 om = -1/2 + I Sqrt[3]/2;
 al = Rest[Tuples[{0, 1, om, Conjugate[om]}, R]];
 Ainv = Inverse[Ar];
 us = Table[Expand[Ainv . Join[Expand[ComplexExpand[Re[a]]], Expand[ComplexExpand[Im[a]]]]], {a, al}];
 rs = Table[Count[a, z_ /; z =!= 0], {a, al}];
 bad = 0; okn = 0;
 Do[u = us[[i]]; r = rs[[i]]; lam = Sqrt[R/r]; vv = Expand[u lam];
   If[! AllTrue[Expand[MM[vv, vv] - lam vv], # === 0 &] || Expand[vv . vv] =!= 1, bad++];
   If[r == R, okn++], {i, Length[us]}];
 Print["N_", n, " = ", Length[DeleteDuplicates[us, (Expand[#1 - #2] === 0 #1 || Expand[#1 + #2] === 0 #1) &]]];
 Print["OKT_", n, " = ", okn];
 Do[Print["N_", n, "_r", r, " = ", Count[rs, r]]; Print["LAMBDA_", n, "_r", r, " = ", CForm[N[Sqrt[R/r], 16]]], {r, R}];
 Print["G_nichtnull_Reste_n", n, " = ", bad], {n, {4, 5, 6}}]

(* ===== Aufruf 5: Alternator je Klasse r bei n = 6, exakt ===== *)
conjv[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := Which[Length[x] == 1, x y, AllTrue[x, # === 0 &] || AllTrue[y, # === 0 &], ConstantArray[0, Length[x]], True,
  Module[{h = Length[x]/2, a, b, c, d}, a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
   Join[cd[a, c] - cd[conjv[d], b], cd[d, a] + cd[b, conjv[c]]]]];
T = Table[cd[UnitVector[64, i], UnitVector[64, j]], {i, 64}, {j, 64}];
mul[a_, b_] := Expand[b . (a . T)];
om = -1/2 + I Sqrt[3]/2; ob = -1/2 - I Sqrt[3]/2;
A = Table[I^Mod[j, 2] Product[({{1, 1}, {1, -1}, {-1, 1}, {-1, -1}}[[s, a]] I)^BitGet[j, a], {a, 1, 2}], {s, 4}, {j, 0, 7}];
Ar = Join[Re[A], Im[A]];
emb[p_, v_] := Flatten[Table[Join[{0}, v[[k]] p], {k, 8}]];
SeedRandom[637];
Do[al = Join[ConstantArray[1, r - 1], {om}, ConstantArray[0, 4 - r]];
 u = Expand[Inverse[Ar] . Join[ComplexExpand[Re[al]], ComplexExpand[Im[al]]]];
 el[] := Module[{c = RandomInteger[{-5, 5}, 8]}, c[[1]] UnitVector[64, 1] + Sum[c[[i + 1]] emb[UnitVector[7, i], u], {i, 7}]];
 x = el[]; y = el[];
 d = Expand[mul[mul[x, x], y] - mul[x, mul[x, y]]];
 Print["ALT_NULL_n6_r", r, " = ", Boole[AllTrue[d, # === 0 &]]];
 Print["  r=", r, ": Zahl nichtnuller Komponenten ", Count[d, z_ /; z =!= 0], ", u = ", InputForm[u]], {r, 4}]

(* ===== Aufruf 6: HC-Buchstaben und Gruppe ===== *)
conjv[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := Which[Length[x] == 1, x y, AllTrue[x, # === 0 &] || AllTrue[y, # === 0 &], ConstantArray[0, Length[x]], True,
  Module[{h = Length[x]/2, a, b, c, d}, a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
   Join[cd[a, c] - cd[conjv[d], b], cd[d, a] + cd[b, conjv[c]]]]];
e[i_] := UnitVector[16, i + 1];
L8 = Transpose[Table[cd[e[8], e[k]], {k, 0, 15}]]; R8 = Transpose[Table[cd[e[k], e[8]], {k, 0, 15}]];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . C16; XX = R8 . C16; JL = Inverse[L8] . R8;
gens = {L8, R8, C16, JB, XX, JL}; names = {"L8", "R8", "C16", "JB", "X", "JL"};
Do[Print[names[[g]], " 2x2 (i=1..7) = ", Union[Table[gens[[g]][[{i, i + 8}, {i, i + 8}]], {i, 2, 8}]]], {g, 6}];
grp = {IdentityMatrix[16]}; front = grp;
While[front =!= {}, new = Complement[DeleteDuplicates[Flatten[Table[g . a, {a, front}, {g, gens}], 1]], grp]; grp = Join[grp, new]; front = new];
img = DeleteDuplicates[#[[{2, 10}, {2, 10}]] & /@ grp];
lines = DeleteDuplicates[img, #1 === #2 || #1 === -#2 &];
Print["GRUPPE_ORDNUNG_auf_S = ", Length[grp]];
Print["GRUPPE_ORDNUNG_Ebene = ", Length[img]];
Print["GRUPPE_ORDNUNG_Geraden = ", Length[lines]];
cop = Table[{Cos[t Degree], Sin[t Degree]}, {t, {0, 60, 120}}];
perm[a_] := Table[Position[Table[Simplify[(a . cop[[i]])[[1]] cop[[j, 2]] - (a . cop[[i]])[[2]] cop[[j, 1]]] === 0, {j, 3}], True], {i, 3}];
ps = Table[With[{p = perm[g[[{2, 10}, {2, 10}]]]}, If[MemberQ[p, {}], None, Flatten[p] - 1]], {g, grp}];
Print["ELEMENTE_erhaltend = ", Count[ps, Except[None]]];
Print["ELEMENTE_zyklisch = ", Count[ps, {1, 2, 0} | {2, 0, 1}]];
Print["ELEMENTORDNUNGEN_auf_S = ", Sort[Tally[Table[Module[{p = g, o = 1}, While[p =!= IdentityMatrix[16], p = p . g; o++]; o], {g, grp}]]]];
