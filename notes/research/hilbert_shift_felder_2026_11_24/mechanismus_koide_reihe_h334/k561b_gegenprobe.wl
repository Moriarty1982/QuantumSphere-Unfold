(* k561b: Gegenprobe zu k561 (Erkundung H334), Wolfram Language, exakt; eigene Fassung von Teil A und Teil C *)
formen = {#, 1 - #, 1/# - 1, # - 1/3, # - 2/3, 1/(3 # - 1), 3 # - 1, 1/(3 #), 2/(3 #) - 1, #/(1 - #)} &;
namen = {"K", "1-K", "1/K-1", "K-1/3", "K-2/3", "T", "rho^2", "cos^2", "cos2theta", "n"};
reihe = {2/3, 3/4, 8/9};
Print["=== Teil A ==="];
Do[Print["  ", namen[[i]], ": ", InputForm[(formen /@ reihe)[[All, i]]]], {i, 10}];
labels = {{"|Q|", {1, 1/3, 2/3}}, {"Q^2", {1, 1/9, 4/9}}, {"1/|Q|", {1, 3, 3/2}}, {"t", {0, 1, 2}}, {"t^2", {0, 1, 4}}};
ger[ks_] := Flatten[Table[Module[{y = (formen /@ ks)[[All, i]], x = lb[[2]]},
     If[(y[[2]] - y[[1]]) (x[[3]] - x[[1]]) == (y[[3]] - y[[1]]) (x[[2]] - x[[1]]), {{namen[[i]], lb[[1]]}}, {}]], {i, 10}, {lb, labels}], 2];
Print["=== Teil C ==="];
Print["Geraden der echten Reihe: ", InputForm[ger[reihe]]];
frs = Union[Select[Flatten[Table[p/q, {q, 2, 12}, {p, 1, q - 1}]], 2/3 < # < 1 &]];
paare = Select[Tuples[frs, 2], #[[1]] < #[[2]] &];
cnt = Length[ger[{2/3, #[[1]], #[[2]]}]] & /@ paare;
Print["Brueche: ", Length[frs], "; Paare: ", Length[paare], "; Paare mit mindestens einer Geraden: ", Count[cnt, x_ /; x >= 1]];
Print["Paare mit T ueber t: ", InputForm[Select[paare, MemberQ[ger[{2/3, #[[1]], #[[2]]}], {"T", "t"}] &]]];
Print["=== Regel ==="];
Print["T = 1 - t/5 fuer t = 0, 1, 2 gibt K = ", InputForm[Table[(1 + 1/(1 - t/5))/3, {t, 0, 2}]]];
