(* k510b (H293): unabhaengige Gegenprobe in Wolfram Language, exakt/symbolisch in delta.
   Aufruf: wolframscript -file k510b_gegenprobe.wl > k510b_out.txt
   Ausgefuehrt am 29.11.2026 im Wolfram-Cloud-Kern. *)
out = {}; pr[s___] := (AppendTo[out, StringJoin[ToString /@ {s}]]; Print[s]);
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
T = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . T);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
Gm = Transpose[Table[-p[ee[8], ee[k]]/2 - p[ee[k], ee[8]], {k, 0, 15}]];
com[a_, b_] := p[a, b] - p[b, a];
edges = {{0, 1}, {1, 2}, {0, 2}};
jab[{a_, b_}] := Module[{m = ConstantArray[0, {3, 3}]}, m[[a + 1, b + 1]] = I; m[[b + 1, a + 1]] = -I; m];
J = jab /@ edges;
cf[x_, y_] := Table[Tr[ConjugateTranspose[I J[[g]]] . (J[[x]] . J[[y]] - J[[y]] . J[[x]])]/2, {g, 3}];
pairs = Select[Tuples[Range[3], 2], #[[1]] != #[[2]] &];
LRs[d_, trip_] := Module[{U, Y, L, R}, U = Table[uu[2 Pi k/3 - d, trip[[k + 1]]], {k, 0, 2}];
   Y = (com[U[[#[[1]] + 1]], U[[#[[2]] + 1]]]/2) & /@ edges;
   L = Flatten[Table[com[Y[[q[[1]]]], Y[[q[[2]]]]], {q, pairs}]];
   R = Flatten[Table[Sum[(cf @@ q)[[g]] 2 Gm . Y[[g]], {g, 3}], {q, pairs}]]; {L, R}];
e12 = p[ee[1], ee[2]];
trips = {"(N) e1,e2,e4" -> {ee[1], ee[2], ee[4]}, "(G) n2=+n0n1" -> {ee[1], ee[2], e12}, "(G) n2=-n0n1" -> {ee[1], ee[2], -e12}};
pr["k510b (H293): Gegenprobe Wolfram, exakt. e1 e2 = Einheit Nr. ", Position[e12, 1 | -1][[1, 1]] - 1, " mit Vorzeichen ", Total[e12]];
Do[Module[{nm = t[[1]], tr = t[[2]], L, R, r2, lam, sols, mf},
   {L, R} = LRs[d, tr];
   r2 = FullSimplify[1 - (L . R)^2/((L . L) (R . R))]; lam = FullSimplify[(L . R)/(R . R)];
   pr[nm, ": Rest^2(delta) = ", InputForm[r2], ";  L.R/(R.R) = ", InputForm[lam]];
   sols = Sort[d /. Solve[r2 == 0 && 0 <= d < 2 Pi, d]];
   pr["   Nullstellen des Rests in [0, 2 Pi): ", InputForm[sols]];
   pr["   L.R/(R.R) dort (Vorzeichen = sigma, Betrag = lambda): ", InputForm[Table[FullSimplify[lam /. d -> s], {s, sols}]]];
   pr["   bei delta = Pi/12: Komponenten von L - (L.R/R.R) R: ", Union[FullSimplify[(L - lam R) /. d -> Pi/12]]];
   mf = p[p[tr[[2]], tr[[3]]], p[tr[[1]], tr[[3]]]];
   pr["   Moufang-Probe (n1 n2)(n0 n2) = ", If[mf === p[tr[[1]], tr[[2]]], "+", If[mf === -p[tr[[1]], tr[[2]]], "-", "?"]], " n0 n1"]], {t, trips}];
StringRiffle[out, "\n"]
