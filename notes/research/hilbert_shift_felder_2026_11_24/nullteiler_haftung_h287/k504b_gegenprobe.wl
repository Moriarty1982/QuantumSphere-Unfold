(* k504b: Gegenprobe zu H287. Eigenes Wandprodukt (Listen, exakt), wie k452: (a, b)(c, d) = (ac + g conj(d) b, d a + b conj(c)),
   Vorzeichenfolge innerste Wand zuerst.
   Aufruf: wolframscript -file k504b_gegenprobe.wl (keine Argumente). Ausgabe: k504b_out.txt
   Gelaufen am 29.11.2026 ueber den Wolfram-Language-Evaluator in zwei Bloecken (W1-W2, W3-W5). *)
cj[x_] := Prepend[-Rest[x], First[x]];
mul[x_, y_, gs_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d, g = Last[gs], in = Most[gs]},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c, in] + g mul[cj[d], b, in], mul[d, a, in] + mul[b, cj[c], in]]]];
ee[n_, i_] := UnitVector[n, i + 1];
lm[u_, gs_] := Transpose[Table[mul[u, ee[Length[u], j], gs], {j, 0, Length[u] - 1}]];

(* W1: drei Waende, alle acht Muster, symbolisch *)
uv = Prepend[Array[a, 7], 0];
res = Table[Module[{l = lm[uv, gs], u2 = Expand[mul[uv, uv, gs]]}, {gs, Union[Flatten[Expand[l . l - u2[[1]] IdentityMatrix[8]]]], Union[Rest[u2]]}], {gs, Tuples[{1, -1}, 3]}];
Print["W1 drei Waende, alle acht Muster, u imaginaer mit sieben Symbolen: L_u.L_u - u^2 Einheit (verschiedene Eintraege) und Vektorteil von u^2: ", res[[All, 2 ;; 3]]];
Print["   u^2 je Muster: ", Table[{gs, Expand[mul[uv, uv, gs]][[1]]}, {gs, Tuples[{1, -1}, 3]}]];

(* W2: Sedenionen *)
s4 = {-1, -1, -1, -1};
x = ee[16, 1] + ee[16, 10]; y = ee[16, 4] - ee[16, 15];
lx = lm[x, s4]; ly = lm[y, s4]; mm = lx . ly;
Print["W2 Sedenionen: x y = ", Union[mul[x, y, s4]], "; L_x + Transpose = ", Union[Flatten[lx + Transpose[lx]]], "; Rang L_x, L_x^2: ", {MatrixRank[lx], MatrixRank[lx . lx]},
  "; Eigenwerte von L_x (Haeufigkeit): ", Tally[Eigenvalues[lx]]];
Print["   M = L_x L_y: Raenge M, M^2, M^3: ", MatrixRank /@ {mm, mm . mm, mm . mm . mm}, "; Spur ", Tr[mm]];
Print["   charakteristisches Polynom von M: ", CharacteristicPolynomial[mm, t], "; von L_x: ", Factor[CharacteristicPolynomial[lx, t]]];

(* W3: alle Paare *)
tt = Table[mul[ee[16, i], ee[16, j], s4], {i, 0, 15}, {j, 0, 15}];
lmf[u_] := Transpose[u . tt];
zd = Flatten[Table[{a, b, s}, {a, 1, 15}, {b, a + 1, 15}, {s, {1, -1}}], 2];
vec[{a_, b_, s_}] := ee[16, a] + s ee[16, b];
ls = AssociationMap[lmf[vec[#]] &, zd];
pairs = Select[Tuples[zd, 2], AllTrue[ls[#[[1]]] . vec[#[[2]]], # == 0 &] &];
st = Tally[Table[Module[{m = ls[p[[1]]] . ls[p[[2]]]}, {MatrixRank[m], MatrixRank[m . m], Max[Abs[m . m . m]], Tr[m]}], {p, pairs}]];
Print["W3 alle Paare von Basis-Nullteilern mit x y = 0: ", Length[pairs], " geordnete Paare, ", Length[Union[pairs[[All, 1]]]], " Nullteiler; {Rang M, Rang M^2, max|M^3|, Spur} (Haeufigkeit): ", st];
st2 = Tally[Table[Module[{m = ls[p[[1]]] . ls[p[[2]]] - ls[p[[2]]] . ls[p[[1]]], q = ls[p[[1]]] + ls[p[[2]]]}, {MatrixRank[m], MatrixRank[m . m], MatrixRank[q], MatrixRank[q . q]}], {p, pairs}]];
Print["   Kontrolle [L_x, L_y] und L_x + L_y: {Rang, Rang des Quadrats, Rang, Rang des Quadrats} (Haeufigkeit): ", st2];

(* W4: vier Waende mit einem Spiegel aussen *)
sm = {-1, -1, -1, 1};
t2 = Table[mul[ee[16, i], ee[16, j], sm], {i, 0, 15}, {j, 0, 15}];
u1 = ee[16, 1] + ee[16, 8]; u2 = ee[16, 1] + ee[16, 2] + ee[16, 8] + ee[16, 11];
Do[Module[{l = Transpose[u . t2], sq = mul[u, u, sm]},
  Print["W4 Muster (-,-,-,+), u = ", u, ": u^2 = ", Union[sq], "; Rang L, L^2, L^3: ", MatrixRank /@ {l, l . l, l . l . l}, "; charakteristisches Polynom: ", Factor[CharacteristicPolynomial[l, t]]]], {u, {u1, u2}}];

(* W5: Teil E *)
s2 = {1, -1};
q = {q0, v1, v2, v3};
nq = Expand[mul[q, cj[q], s2]][[1]];
l2 = Transpose[Table[mul[q, ee[4, j], s2], {j, 0, 3}]];
vv = Expand[mul[{0, v1, v2, v3}, {0, v1, v2, v3}, s2]][[1]];
Print["W5 Zwei-Wand-Algebra (+,-): N(q0 + v) = ", nq, "; v^2 = ", vv, "; Det L_u = ", Factor[Det[l2]], "; Lesart tanh(q0 p0)/q0 bei q0 = 0.01, 0.03, 0.0648, 0.1, 0.3: ",
  N[Table[Tanh[qq Log[3]/2]/qq, {qq, {1/100, 3/100, 648/10000, 1/10, 3/10}}], 6]];
