(* k700b (H470), Wolfram-Gegenprobe zu k700 (05.12.2026), exakt (ohne N, ohne LeviCivita, ohne das geschuetzte Symbol E).
   Definitionen = k606 (H378, zweig_lage_h378/k606_zweig_lage.wl) ohne Maschinengenauigkeit: mulg, T, p, Lm, Rm, Gm, com, edges, J, pairs, cf, LR; slx = sl aus k606 (exakt).
   Feld wie k700/k691 (Re_f, Im_f): fld[eps, j, s, d, trip] = u(2 Pi (eps m + j)/3 - s d, n_m).  Der Kern ist zustandslos: der Definitionsblock steht in jedem Aufruf neu.
   Aufrufe (je < 60 s, ueber mcp__Wolfram__WolframLanguageEvaluator; Ausgaben in k700b_out.txt):
     1  Definitionen + zeitmessende Vorprobe
     2  K1 exakt symbolisch in d: 4 Konfigurationen (N kanonisch, N (e3,e1,-e5), G (e1,e2,e3), G (-e6,e4,e2)) x eps = +-1 x j = 0,1,2 x s = +-1 (48 Zeilen)
     3  Konfigurationenzahl und Geraden; Zeitprobe
     4-5  G, alle 336 Konfigurationen x eps = +-1 (j = 0, s = +1) bei d = Pi/12 exakt
     6-8  N, alle 1344 Konfigurationen x eps = +-1 (j = 0, s = +1) bei d = Pi/12 exakt (je 336)
     9  K2 exakt symbolisch in x: Produkt sigma*lambda_Re * sigma*lambda_Im fuer alle 4 (eps_R, eps_I), beide Re-Zweige pi/6 -+ x, Lage N und G
   Qiskit nicht einschlaegig. *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
T = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . T);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
Lm = Transpose[Table[p[ee[8], ee[k]], {k, 0, 15}]]; Rm = Transpose[Table[p[ee[k], ee[8]], {k, 0, 15}]];
Gm = -Lm/2 - Rm;
com[a_, b_] := p[a, b] - p[b, a];
edges = {{0, 1}, {0, 2}, {1, 2}};
J = Table[Module[{m = ConstantArray[0, {3, 3}]}, m[[e[[1]] + 1, e[[2]] + 1]] = I; m[[e[[2]] + 1, e[[1]] + 1]] = -I; m], {e, edges}];
pairs = Select[Tuples[Range[3], 2], #[[1]] != #[[2]] &];
cf = Association[Table[q -> Table[Tr[ConjugateTranspose[I J[[g]]] . (J[[q[[1]]]] . J[[q[[2]]]] - J[[q[[2]]]] . J[[q[[1]]]])]/2, {g, 3}], {q, pairs}]];
LR[U_] := Module[{Y, L, R}, Y = (com[U[[#[[1]] + 1]], U[[#[[2]] + 1]]]/2) & /@ edges;
   L = Flatten[Table[com[Y[[q[[1]]]], Y[[q[[2]]]]], {q, pairs}]];
   R = Flatten[Table[Sum[cf[q][[g]] (2 Gm) . Y[[g]], {g, 3}], {q, pairs}]]; {L, R}];
slx[U_] := Module[{L, R, lr, rr, ll}, {L, R} = LR[U]; lr = L . R; rr = R . R; ll = L . L; {lr/rr, 1 - lr^2/(ll rr)}];
fld[eps_, j_, s_, d_, trip_] := Table[uu[2 Pi (eps m + j)/3 - s d, trip[[m + 1]]], {m, 0, 2}];
idx[v_] := First[Position[v, x_ /; x != 0]][[1]] - 1;
lines = Union[Flatten[Table[If[a != b, {Sort[{a, b, idx[p[ee[a], ee[b]]]}]}, {}], {a, 7}, {b, 7}], 2]];
noncol = Complement[Subsets[Range[7], {3}], lines];
cases[trips_] := Flatten[Table[MapThread[#1 ee[#2] &, {sg, perm}], {t, trips}, {perm, Permutations[t]}, {sg, Tuples[{1, -1}, 3]}], 2];
cN = cases[noncol]; cG = cases[lines];
(* Aufruf 2: K1 symbolisch in d *)
trips = {{"N (e1,e2,e4)", 1, {ee[1], ee[2], ee[4]}}, {"N (e3,e1,-e5)", 1, {ee[3], ee[1], -ee[5]}}, {"G (e1,e2,e3)", -1, {ee[1], ee[2], ee[3]}}, {"G (-e6,e4,e2)", -1, {-ee[6], ee[4], ee[2]}}};
Do[Module[{nm = tr[[1]], l = tr[[2]], t3 = tr[[3]], rs},
   rs = Table[Module[{r = slx[fld[eps, j, s, d, t3]]}, {eps, j, s, FullSimplify[r[[1]] - 2 l Sin[6 s d]], FullSimplify[r[[2]] - Cos[6 d]^2]}], {eps, {1, -1}}, {j, 0, 2}, {s, {1, -1}}];
   Print["K1 exakt symbolisch in d, ", nm, " (l = ", l, "): alle {eps,j,s,Abw. sigma*lambda gegen 2 l Sin[6 s d], Abw. Rest^2 gegen Cos[6 d]^2} = ", Flatten[rs, 2]]], {tr, trips}];
(* Aufruf 3 *)
Print["Geraden ", lines, "; Konfigurationen (N),(G) = ", {Length[cN], Length[cG]}];
(* Aufrufe 4-8: alle Konfigurationen bei d = Pi/12 exakt *)
chk[tr_, l_, eps_, s_] := Module[{r = slx[fld[eps, 0, s, Pi/12, tr]]}, {Simplify[r[[1]] - 2 l Sin[6 s Pi/12]], Simplify[r[[2]] - Cos[6 Pi/12]^2]}];
(* Beispiel Aufruf 4:  out = Table[chk[tr, -1, eps, 1], {tr, cG[[1 ;; 168]]}, {eps, {1, -1}}]; Tally[Flatten[out, 2]]   (Aufruf 5: cG[[169 ;; 336]]; 6-8: cN[[1 ;; 336]], [[337 ;; 672]], [[673 ;; 1008]], [[1009 ;; 1344]] mit l = 1) *)
(* Aufruf 9: K2 symbolisch in x *)
trN = {ee[1], ee[2], ee[4]}; trG = {ee[1], ee[2], ee[3]};
sgp[eR_, jR_, sR_, dR_, eI_, sI_, dI_, trip_] := {FullSimplify[slx[fld[eR, jR, sR, dR, trip]][[1]]], FullSimplify[slx[fld[eI, 0, sI, dI, trip]][[1]]]};
tab = Table[Module[{a = sgp[eR, 0, 1, Pi/6 - br2 x, eI, 1, Pi/12 - x, tr[[2]]]}, {tr[[1]], "Re-Zweig " <> If[br2 == 1, "pi/6 - x", "pi/6 + x"], "eps_R", eR, "eps_I", eI, "sigma_rel", eR eI, "Produkt sigma*lambda_Re * sigma*lambda_Im", FullSimplify[a[[1]] a[[2]]]}],
    {tr, {{"N", trN}, {"G", trG}}}, {br2, {1, -1}}, {eR, {1, -1}}, {eI, {1, -1}}];
Do[Print[r], {r, Flatten[tab, 3]}];
Print["Kontrolle: 4 Sin[6 (Pi/6 - x)] Sin[6 (Pi/12 - x)] -> ", FullSimplify[4 Sin[6 (Pi/6 - x)] Sin[6 (Pi/12 - x)]], " ; Re-Zweig Pi/6 + x: ", FullSimplify[4 Sin[6 (Pi/6 + x)] Sin[6 (Pi/12 - x)]]];
