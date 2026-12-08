mz=91188/1000; ainv=127952/1000; sw=23121/100000; as=1179/10000;
aa={(3/5)(1-sw)ainv,sw ainv,1/as}; bs={41/10,-19/6,-7};
mu0=170232900977107 10^2; d0=910799375528304/10^18;
run[mu_]:=aa-bs Log[mu/mz]/(2 Pi);
cross[i_,j_]:=mz Exp[2 Pi (aa[[i]]-aa[[j]])/(bs[[i]]-bs[[j]])];
Print[N[run[mu0],14]];
Print[Table[With[{en=cross[i[[1]],i[[2]]]},N[{i,en,en/mu0,d0 en/mu0},14]],{i,{{1,2},{1,3},{2,3}}}]];
