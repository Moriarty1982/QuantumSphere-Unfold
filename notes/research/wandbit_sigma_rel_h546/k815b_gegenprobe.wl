(* k815b (H546): exakte Wolfram-Gegenprobe zu k815, Schritte 2-4 (alle 16 Einbettungen x F1..F5, Ad(i)); sigma_rel exakt fuer E1, E2.
   Konvention wie k498: i = {{0,-1},{1,0}}, j = diag(1,-1), k = j.i.  Ausfuehrung: Wolfram-MCP-Kernel (wolframscript lokal nicht installiert). *)
I2 = IdentityMatrix[2]; Mi = {{0, -1}, {1, 0}}; Mj = {{1, 0}, {0, -1}}; Mk = Mj . Mi;
Print["Relationen: ", {Mi.Mi + I2, Mj.Mj - I2, Mk.Mk - I2, Mj.Mi - Mk, (Mi + Mj).(Mi + Mj)}];
basis = Transpose[{Flatten[I2], Flatten[Mi], Flatten[Mj], Flatten[Mk]}];
coords[m_] := LinearSolve[basis, Flatten[m]];
opm[f_] := Transpose[coords[f[#]] & /@ {I2, Mi, Mj, Mk}];
Ep = (I2 + Mj)/2; Em = (I2 - Mj)/2; Fp = (I2 + Mk)/2; Fm = (I2 - Mk)/2;
pairs = {{"1", "j", I2, Mj}, {"j", "1", Mj, I2}, {"1", "k", I2, Mk}, {"k", "1", Mk, I2}, {"e+", "e-", Ep, Em}, {"e-", "e+", Em, Ep}, {"f+", "f-", Fp, Fm}, {"f-", "f+", Fm, Fp}};
emb = Flatten[Table[
   {pr[[1]] <> "," <> pr[[2]] <> " " <> side,
    Transpose[Table[Module[{ci = v[[1]] I2 + v[[2]] Mi, cr = v[[3]] I2 + v[[4]] Mi},
        coords[If[side == "links", ci.pr[[3]] + cr.pr[[4]], pr[[3]].ci + pr[[4]].cr]]], {v, IdentityMatrix[4]}]]},
   {pr, pairs}, {side, {"links", "rechts"}}], 1];
Print["Anzahl Einbettungen ", Length[emb], ", Dets: ", Union[Det[#[[2]]] & /@ emb]];
fops = {"F1 Ad(j)" -> (Mj.#.Inverse[Mj] &), "F2 Ad(k)" -> (Mk.#.Inverse[Mk] &), "F3 Adj" -> (Tr[#] I2 - # &), "F4 Transp" -> (Transpose[#] &), "F5 id" -> (# &), "Ad(i)" -> (Mi.#.Inverse[Mi] &)};
btype[b_] := Which[b === ConstantArray[0, {2, 2}], {"Z", 0},
   b === {{b[[1, 1]], -b[[2, 1]]}, {b[[2, 1]], b[[1, 1]]}}, {"L", b[[1, 1]] + I b[[2, 1]]},
   b === {{b[[1, 1]], b[[1, 2]]}, {b[[1, 2]], -b[[1, 1]]}}, {"A", b[[1, 1]] + I b[[1, 2]]}, True, {"M", 0}];
classify[M_] := Module[{A = M[[1 ;; 2, 1 ;; 2]], B = M[[1 ;; 2, 3 ;; 4]], Cc = M[[3 ;; 4, 1 ;; 2]], Dd = M[[3 ;; 4, 3 ;; 4]], ta, tb, tc, td},
  {ta, tb, tc, td} = First /@ (btype /@ {A, B, Cc, Dd});
  Which[tb == "Z" && tc == "Z",
   Which[M === IdentityMatrix[4] || M === -IdentityMatrix[4], "T", ta == "A" && td == "A", "G", Sort[{ta, td}] == {"A", "L"}, "E", ta == "L" && td == "L", "L", True, "O"],
   ta == "Z" && td == "Z" && MemberQ[{"L", "A"}, tb] && MemberQ[{"L", "A"}, tc], "S(" <> tb <> "," <> tc <> ")", True, "O"]];
ind[Eb_, F4_] := Inverse[Eb].F4.Eb;
Print["Tabelle (Einbettung, F1..F5, Ad(i)):"];
tab = Table[{e[[1]], Table[classify[ind[e[[2]], opm[f[[2]]]]], {f, fops}]}, {e, emb}];
Do[Print[t[[1]], " ", t[[2]]], {t, tab}];
cE = Count[Flatten[tab[[All, 2, 1 ;; 5]]], "E"];
Print["Klasse E (F1..F5): ", cE, " von 80; Klassenzaehlung F1..F5: ", Tally[Flatten[tab[[All, 2, 1 ;; 5]]]]];
Do[Module[{Eb = emb[[idx, 2]], name = If[idx == 1, "E2 (1,j) links", "E1 (e+,e-) links"]}, Print[name, ": E-Matrix = ", Eb];
  Do[Print[name, " ", f[[1]], " ", classify[ind[Eb, opm[f[[2]]]]], " ", ind[Eb, opm[f[[2]]]]], {f, fops}]], {idx, {1, 9}}];
(* sigma_rel exakt *)
w3 = Exp[2 Pi I/3];
copies[cI_, cR_, eI_, eR_] := Table[{cI w3^(eI k), cR w3^(eR k)}, {k, 0, 2}];
applyM[M_, cps_] := Table[Module[{v = M.{Re[c[[1]]], Im[c[[1]]], Re[c[[2]]], Im[c[[2]]]}}, {v[[1]] + I v[[2]], v[[3]] + I v[[4]]}], {c, cps}];
wsum[cps_] := Sum[Conjugate[c[[2]]] c[[1]], {c, cps}];
sigw[cps_] := Module[{w = Simplify[Abs[wsum[cps]]^2], n = Simplify[9 Abs[cps[[1, 1]]]^2 Abs[cps[[1, 2]]]^2]},
  If[Simplify[n] == 0, 0, If[Simplify[w - n] == 0, 1, If[Simplify[w] == 0, -1, 9]]]];
dirof[cs_] := Module[{r = Table[Simplify[cs[[Mod[k + 1, 3] + 1]]/cs[[k + 1]]], {k, 0, 2}]},
  If[AllTrue[r, Simplify[# - w3] == 0 &], 1, If[AllTrue[r, Simplify[# - w3^-1] == 0 &], -1, 0]]];
sigd[cps_] := Module[{a = dirof[cps[[All, 1]]], b = dirof[cps[[All, 2]]]}, If[a != 0 && b != 0, a b, 0]];
cI0 = 1 + 2 I; cR0 = 3 - I;
Do[Module[{Eb = emb[[idx, 2]]},
  Do[Module[{M = ind[Eb, opm[f[[2]]]]},
    Print[If[idx == 1, "E2", "E1"], " ", f[[1]], " Klasse ", classify[M], " sigma_rel (eps_R,eps_I)->(vorher, |w|, Drehsinn): ",
     Table[Module[{cp = copies[cI0, cR0, eI, eR]}, {eR, eI} -> {eR eI, sigw[applyM[M, cp]], sigd[applyM[M, cp]]}], {eR, {1, -1}}, {eI, {1, -1}}] // Flatten]],
   {f, fops}]], {idx, {1, 9}}];
(* u^2 in E2 *)
u2[cp_] := Module[{ci = cp[[1]], cr = cp[[2]], u}, u = (Re[ci] I2 + Im[ci] Mi) + (Re[cr] I2 + Im[cr] Mi).Mj; ComplexExpand[u.u]];
Do[Print["u^2 eps_R=", eR, ": ", Simplify /@ (u2 /@ copies[cI0, cR0, 1, eR]), "  Frobenius^2: ", Simplify[Total[Flatten[#^2]] & /@ (u2 /@ copies[cI0, cR0, 1, eR])]], {eR, {1, -1}}];
