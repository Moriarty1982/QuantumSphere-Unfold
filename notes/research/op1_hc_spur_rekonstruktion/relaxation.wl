d = j (j + 1) - m^2;
Print[Factor[d-j]];
Print[FullSimplify[(d-1/2) - ((j-m)(j+m) + j-1/2)]];
Print[Table[With[{spin = k/2, ms = Range[-k/2,k/2]}, {k/2, Count[(spin^2-#^2)& /@ ms,0], Count[(spin (spin+1)-#^2-1/2)& /@ ms,0]}], {k,1,6}]];
