Get[FileNameJoin[{DirectoryName[$InputFileName],"tau_oktant_uhr_verschiebung_dual.wl"}]];
gg=18636622498890612923572383628970029/10^34;
gref=18646997646093725635278574167571967/10^34;
Print[FullSimplify[3-4/(1+t^2)==3-2 (2/(1+t^2))]];
Print[Table[With[{j=3-2 g},With[{f=occProb[j,9]},N[{g,2/g-1,j,f,mt[f],(mt[f]-177693/100)/(9/100)},15]]],{g,{1,gg,gref,2}}]];
