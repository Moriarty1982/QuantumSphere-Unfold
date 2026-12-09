Get[FileNameJoin[{DirectoryName[$InputFileName],"tau_oktant_uhr_verschiebung_dual.wl"}]];
gh=18636622498890612923572383628970029/10^34;
gr=18646997646093725635278574167571967/10^34;
out[g_]:=2/(1+1/(4 g^2));
Print[Factor[4 x^2 (x-2)+x]];
Print[FullSimplify[out[1+Sqrt[3]/2]]];
Print[Table[With[{j=3-2 g},With[{f=occProb[j,9]},N[{g,100 (g/gh-1),100 (g/gr-1),j,mt[f],(mt[f]-177693/100)/(9/100)},15]]],{g,{out[gh],out[gr],1+Sqrt[3]/2}}]];
Print[N[Table[With[{a=ArcTan[Sqrt[(g-1)/(g+1)]]},2/(1+Cos[2 (Pi/6+a)]^2)],{g,{gh,gr}}],16]];
