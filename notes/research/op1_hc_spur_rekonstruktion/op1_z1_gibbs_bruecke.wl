ak[k_]:=Sqrt[k(k+2)/3];
z[x_?NumericQ]:=Sum[2 Exp[-x ak[k]],{k,1,160}];
root=x/.FindRoot[z[x]==1,{x,13/10},WorkingPrecision->24];
mom[j_]:=Sum[2 ak[k]^j Exp[-root ak[k]],{k,1,160}];
a1=mom[1]; var=mom[2]-a1^2;
g=root/Log[2]; eta=ArcCosh[g]/2;
curv=-var/a1;
coef=Sqrt[4 Log[2] Sinh[2 eta]/(-curv)];
Print[N[{root,a1,var,curv,g,eta,coef},16]];
