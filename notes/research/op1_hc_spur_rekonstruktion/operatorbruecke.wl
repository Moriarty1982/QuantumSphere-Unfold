d = j (j + 1) - m^2;
Print[Factor[d - m] == (j - m) (j + m + 1) // FullSimplify];
Print[Factor[d + m] == (j + m) (j - m + 1) // FullSimplify];
Print[Factor[d^2 - m^2]];
Print[FullSimplify[(d /. m -> j) == j]];
Print[Table[With[{v = Table[{m, j (j + 1) - m^2}, {m, -j, j}]}, {j, Select[v, Last[#] == j &], Select[v, Last[#] == 1/2 &]}], {j, 1/2, 3, 1/2}]];
Print[FullSimplify[2 Exp[-2 Pi g Sqrt[(1/2) (1/2+1)]] /. g -> Log[2]/(Pi Sqrt[3])]];
