(* k556b: Gegenprobe zu k556 (Test H329), Wolfram Language; Teil A exakt und symbolisch, Teil B und C mit 30 Stellen; eigenes Produkt *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16]; id = IdentityMatrix[16];
Do[ll[a] = Transpose[Table[mul[ee[[a + 1]], ee[[k]]], {k, 16}]]; rr[a] = Transpose[Table[mul[ee[[k]], ee[[a + 1]]], {k, 16}]], {a, 1, 15}];
pplus = (id - I rr[8])/2;
col = {1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14};
feld[ka_, de_, n_, k_] := Module[{ph = 2 Pi k/3 - de}, Cos[ka] ee[[1]] + Sin[ka] ee[[9]] + Cos[ph] ee[[n[[k + 1]] + 1]] + Sin[ph] ee[[n[[k + 1]] + 9]]];
lese[n_, k_, v_] := v[[1]] + v[[n[[k + 1]] + 1]];
Print["=== Teil A ==="];
Do[Module[{n = lag[[2]], tab},
   tab = Flatten[Table[{sd, c, k, Simplify[lese[n, k, If[sd == "L", ll[c], rr[c]] . feld[ka, de, n, k]] /. de -> 2 Pi k/3 - ph]}, {sd, {"L", "R"}}, {c, col}, {k, 0, 2}], 2];
   Print[lag[[1]], ": von Null verschieden: ", Length[Select[tab, #[[4]] =!= 0 &]], " von ", Length[tab]];
   Do[Print["  ", t[[1]], "(e", t[[2]], "), k = ", t[[3]], ": b = ", InputForm[t[[4]]]], {t, Select[tab, #[[4]] =!= 0 &]}]],
  {lag, {{"(N)", {1, 2, 4}}, {"(G)", {1, 2, 3}}}}];
Print["(ka = Kernwinkel, Re z = Cos[ka], Im z = Sin[ka]; ph = phi_k)"];
Print["=== Teil B ==="];
data = {{"Up PDG", {216/100000, 12730/10000, 1724/10}}, {"Down PDG", {470/100000, 935/10000, 4183/1000}}, {"Up MZ", {704/100000000, 356/100000, 967/1000}}, {"Down MZ", {154/10000000, 306/1000000, 1630/100000}}};
ziele = {#[[1]], #[[2, 2]]/#[[2, 1]], #[[2, 3]]/#[[2, 2]]} & /@ data;
Print["Koide-Werte: ", {#[[1]], N[Total[#[[2]]]/Total[Sqrt[#[[2]]]]^2, 6]} & /@ data];
eing = {{"ImDaten", Pi/4, 2222/10000}, {"ImBaum", Pi/4, Pi/12}, {"ReDaten", Pi/4, 480/1000}, {"ReBaum", Pi/2, Pi/6}};
wahl[n_] := Join[{{"R(n_k)", Table[rr[n[[k]]], {k, 3}]}, {"L(n_k)", Table[ll[n[[k]]], {k, 3}]}},
   Flatten[Table[{{"R(e" <> ToString[n[[j]]] <> ") alle", ConstantArray[rr[n[[j]]], 3]}, {"L(e" <> ToString[n[[j]]] <> ") alle", ConstantArray[ll[n[[j]]], 3]}}, {j, 3}], 1]];
wz[kop_, ka_, de_, n_, ms_] := Sort[Table[Module[{f = feld[ka, de, n, k], a, b, fp, aa, bb},
     a = lese[n, k, f]; b = lese[n, k, ms[[k + 1]] . f]; fp = pplus . f; aa = lese[n, k, fp]; bb = lese[n, k, ms[[k + 1]] . fp];
     N[Switch[kop, "L1+", Abs[a + b], "L1-", Abs[a - b], "L2", Abs[a + I b], "L3a", Abs[a b], "L3b", Sqrt[Abs[a b]], "L4+", Abs[aa + bb], "L4-", Abs[aa - bb]], 30]], {k, 0, 2}]];
kop = {"L1+", "L1-", "L2", "L3a", "L3b", "L4+", "L4-"};
alle = Flatten[Table[Module[{w = wz[kp, e[[2]], e[[3]], lag[[2]], wl[[2]]], m},
     m = w^2; {lag[[1]], wl[[1]], e[[1]], kp, w, If[Total[w] > 10^-12, Total[m]/Total[w]^2, Indeterminate], If[m[[1]] > 10^-14, m[[2]]/m[[1]], Infinity], If[m[[2]] > 10^-14, m[[3]]/m[[2]], Infinity]}],
    {lag, {{"(N)", {1, 2, 4}}, {"(G)", {1, 2, 3}}}}, {wl, wahl[lag[[2]]]}, {e, eing}, {kp, kop}], 3];
tr[z_, t1_, t2_] := z[[7]] =!= Infinity && z[[8]] =!= Infinity && Abs[Log[z[[7]]/t1]] <= Log[2] && Abs[Log[z[[8]]/t2]] <= Log[2];
Print["Kombinationen: ", Length[alle]];
Print["Treffer an den echten Zielen: ", Total[Table[Count[alle, z_ /; tr[z, zi[[2]], zi[[3]]]], {zi, ziele}]]];
Print["Kombinationen mit 2/3 < K < 1: ", Count[alle, z_ /; NumericQ[z[[6]]] && 2/3 + 10^-9 < z[[6]] < 1 - 10^-9]];
Print["Werte von K darin: ", InputForm[N[Union[Round[Select[alle, NumericQ[#[[6]]] && 2/3 + 10^-9 < #[[6]] < 1 - 10^-9 &][[All, 6]], 10^-4]]]]];
Print["Zeile (N), R(n_k), ImDaten: ", InputForm[{#[[4]], N[Round[#[[5]], 10^-5]], N[Round[#[[6]], 10^-4]]} & /@ Select[alle, #[[1]] == "(N)" && #[[2]] == "R(n_k)" && #[[3]] == "ImDaten" &]]];
Print["=== Teil C ==="];
ctrl = Total[Flatten[Table[If[{s1, s2} == {0, 0}, 0, Count[alle, z_ /; tr[z, zi[[2]] 10^s1, zi[[3]] 10^s2]]], {zi, ziele}, {s1, -2, 2}, {s2, -2, 2}]]];
Print["Treffer an den 96 verschobenen Zielen: ", ctrl];
Print["=== Teil D ==="];
Print["T = 2/(6 (K - 1/3)): ", InputForm[{#[[1]], N[2/(6 (Total[#[[2]]]/Total[Sqrt[#[[2]]]]^2 - 1/3)), 6]} & /@ data]];
