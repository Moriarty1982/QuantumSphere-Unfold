me=51099895/10^8; mm=1056583755/10^7;
th[g_]:=(Pi/4-g Log[2]/(2 Pi Sqrt[3]))/3;
vals[r_?NumericQ,g_?NumericQ]:=Sort[N[Table[(1+2 Sqrt[r] Cos[th[g]+2 Pi k/3])^2,{k,0,2}],32],Less];
err[r_?NumericQ,g_?NumericQ]:=With[{v=vals[r,g]},First[v]/v[[2]]-me/mm];
tau[g_?NumericQ]:=Module[{lo=45/100,hi=55/100,mid,s=Sign[err[45/100,g]],v},Do[mid=(lo+hi)/2;If[Sign[err[mid,g]]==s,lo=mid,hi=mid],92];v=vals[(lo+hi)/2,g];mm Last[v]/v[[2]]];
om[g_]:=(g-1)/(g+1);
mz=91188/1000; mw=803625/10000;
gw[w_]:=w/Sqrt[mz^2-w^2];
inverseTau[target_]:=Module[{lo=186/100,hi=187/100,m},Do[m=(lo+hi)/2;If[tau[m]<target,lo=m,hi=m],70];(lo+hi)/2];
gb[b_]:=(1+b)/(1-b);
solar[s_]:=gb[s (1-2248/100000)];
sw=Sqrt[(77/10000)^2+(2/1000 mw/mz)^2];
triples={{"W",gw[mw-sw],gw[mw],gw[mw+sw]},
{"Tau",inverseTau[177684/100],inverseTau[177693/100],inverseTau[177702/100]},
{"DESI",gb[(2975-86)/10000],gb[2975/10000],gb[(2975+86)/10000]},
{"Planck",gb[(315-7)/1000],gb[315/1000],gb[(315+7)/1000]},
{"JUNO",solar[(3036-64)/10000],solar[3036/10000],solar[(3036+64)/10000]}};
Scan[Print[InputForm[N[#,12]]]&,triples];
r=18646997646093726/10^16;
Print[InputForm[N[Table[{row[[1]],(r-row[[3]])/If[r>row[[3]],row[[4]]-row[[3]],row[[3]]-row[[2]]]},{row,triples}],10]]];
Print[N[(triples[[1,3]]-triples[[2,3]])/Sqrt[(triples[[1,4]]-triples[[1,3]])^2+(triples[[2,4]]-triples[[2,3]])^2],10]];
