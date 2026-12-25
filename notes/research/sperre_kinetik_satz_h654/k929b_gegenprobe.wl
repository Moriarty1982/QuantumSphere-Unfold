(* k929b: Wolfram-Gegenprobe zu H654. Zustandsloser Wolfram-Evaluator, ein Block je Aufruf. Ausgaben wörtlich in k929b_out.txt.
   Die Warnung "Symbol::undefined2" (globale Symbole) kam bei jedem Aufruf und ist ohne Belang. *)

(* ===== Block 1: Teil a symbolisch ===== *)
(* Teil a: n=2, m=1, q symbolisch *)
uv={u1,u2}; vv={v1,v2};
M={{m11,mx+I my},{mx-I my,m22}}; H={{h11,hx+I hy},{hx-I hy,h22}}; P={{p11,px+I py},{px-I py,p22}}; Cm=DiagonalMatrix[{c1,c2}];
J=vv.Cm.uv; sig=J/t;
cal=vv.(M+gam H).uv + J/(kap t^3) + Tr[P.P]/(2 mu sig^q) + lam sig Tr[H.H];
K=Tr[P.P]/(2 mu sig^q); V=lam sig Tr[H.H];
g=1/(kap t^3)-q K/(t sig)+lam Tr[H.H]/t;
G=M+gam H+g Cm;
udot=-I G.uv; vdot=I vv.G;
Hdot=P/(mu sig^q); Pdot=-2 lam sig H-gam Outer[Times,uv,vv];
grad[d_,x_,y_]:={{D[cal,d[[1]]],(D[cal,x]+I D[cal,y])/2},{(D[cal,x]-I D[cal,y])/2,D[cal,d[[2]]]}};
GP=grad[{p11,p22},px,py]; GH=grad[{h11,h22},hx,hy];
r1=Simplify[D[cal,{vv}]-(G.uv)];
r2=Simplify[GP-Hdot]; r3=Simplify[-GH-Pdot];
comps[A_]:={A[[1,1]],A[[2,2]],(A[[1,2]]+A[[2,1]])/2,(A[[1,2]]-A[[2,1]])/(2 I)};
dt[f_]:=D[f,{uv}].udot+D[f,{vv}].vdot;
r4=Simplify[dt[vv.uv]];
j=I vv.((M+gam H).Cm-Cm.(M+gam H)).uv;
r5=Simplify[dt[J]-j];
dcal=dt[cal]+D[cal,{{h11,h22,hx,hy}}].comps[Hdot]+D[cal,{{p11,p22,px,py}}].comps[Pdot]+D[cal,t];
r6=Simplify[dcal-(-3 J/(kap t^4)+(q K-V)/t)];
{r1,r2,r3,r4,r5,r6}

(* ===== Block 2: Teil d, s = -1 (q = 1/3), Variante n3, Datensatz 1 ===== *)
M0={{0.080335559594173989,0.072794824883643583 + I*(0.0061127136957421285),-0.0083869990240857187 + I*(0.10655837947262609)},{0.072794824883643583 - I*(0.0061127136957421285),-0.082290334181481267,0.11221109106703572 + I*(-0.062447257113704274)},{-0.0083869990240857187 - I*(0.10655837947262609),0.11221109106703572 - I*(-0.062447257113704274),-0.13959488169552906}};
Cm=DiagonalMatrix[{-1/4,0,1/4}];
uT={{0.31332720229714389 + I*(-0.037587319113383519),-0.16027610937689063 + I*(-0.68374228059026465)},{-0.3197852492296494 + I*(-0.81322192617863176),-0.16435343627967203 + I*(-0.15439586010641462)},{-0.53339452939245247 + I*(0.30273566610310759),-0.40206597389630416 + I*(-0.23444194351562633)}};
HT={{-0.36689670509782796,-0.23782095647336163 + I*(0.18606040289551434),-0.13609851290951328 + I*(0.28295562181359085)},{-0.23782095647336163 - I*(0.18606040289551434),-0.17579477187625672,-0.11027477815268266 + I*(-0.41680755768344463)},{-0.13609851290951328 - I*(0.28295562181359085),-0.11027477815268266 - I*(-0.41680755768344463),0.054866087650176136}};
q=1/3; T=1; lam=1/2; mu=1; gam=1; kap=1; eps=10^-4;
jv[u_,H_]:=Re[I Total[Conjugate[u] (((M0+gam H).Cm-Cm.(M0+gam H)).u),2]];
jT=jv[uT,HT]; rhoT=uT.ConjugateTranspose[uT];
U=Array[uu,{3,2}]; Hs=Array[hh,{3,3}]; Rs=Array[rr,{3,3}];
Ux=Map[#[x]&,U,{2}]; Hx=Map[#[x]&,Hs,{2}]; Rx=Map[#[x]&,Rs,{2}]; s=ss[x]; t=T+x^3;
G=x^2/(kap t^3)-q x^(5-3q) Re[Total[Conjugate[Rx] Rx,2]]/(2 mu t Abs[s]^(q+1))+x^2 lam Re[Total[Conjugate[Hx] Hx,2]]/t;
j=I Total[Conjugate[Ux] (((M0+gam Hx).Cm-Cm.(M0+gam Hx)).Ux),2];
eqs=Join[Thread[Flatten[D[Ux,x]]==Flatten[-3 I (x^2 (M0+gam Hx).Ux+G Cm.Ux)]],
 Thread[Flatten[D[Hx,x]]==Flatten[3 x^(5-3q) Rx/(mu Sign[s] Abs[s]^q)]],
 {ss'[x]==(3 Re[j]/t-3 s-3 x^3 s/t)/x},
 Thread[Flatten[D[Rx,x]]==Flatten[(-3 Rx-3 gam Ux.ConjugateTranspose[Ux]-6 lam x^3 s Hx)/x]]];
run[vz_]:=Module[{ic,sol},ic=Join[Thread[(Flatten[Ux]/.x->vz eps)==Flatten[uT]],Thread[(Flatten[Hx]/.x->vz eps)==Flatten[HT]],{ss[vz eps]==jT/T},Thread[(Flatten[Rx]/.x->vz eps)==Flatten[-gam rhoT]]];
 sol=First[NDSolve[Join[eqs,ic],Flatten[{U,Hs,{ss},Rs}],{x,vz eps,vz 6/10},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},PrecisionGoal->13,AccuracyGoal->15,MaxSteps->10^7]];
 Table[With[{um=Table[uu[i,k][vz xa]/.sol,{i,3},{k,2}]},{vz xa,Re[Total[Conjugate[um] (Cm.um),2]]}],{xa,{2/10,4/10,6/10}}]];
Print["jT = ",CForm[jT]];
Print[Map[CForm,Join[run[-1],run[1]],{2}]//InputForm]

(* ===== Block 3: Teil d, s = 0 (q = 1), Variante n3, Datensatz 1 ===== *)
M0={{0.080335559594173989,0.072794824883643583 + I*(0.0061127136957421285),-0.0083869990240857187 + I*(0.10655837947262609)},{0.072794824883643583 - I*(0.0061127136957421285),-0.082290334181481267,0.11221109106703572 + I*(-0.062447257113704274)},{-0.0083869990240857187 - I*(0.10655837947262609),0.11221109106703572 - I*(-0.062447257113704274),-0.13959488169552906}};
Cm=DiagonalMatrix[{-1/4,0,1/4}];
uT={{-0.55480694521869056 + I*(-0.21831262591171233),0.32014599936042765 + I*(-0.45716759338350088)},{-0.097741084314917903 + I*(-0.21314062985906426),0.50238575925143414 + I*(0.59890956275364537)},{0.24227520430502983 + I*(-0.76679613289887039),0.13099936975319443 + I*(0.055967843593186212)}};
HT={{0.23035788686510297,-0.16703246493060628 + I*(-0.022740051390961441),0.10639516894887525 + I*(-0.02717437233416534)},{-0.16703246493060628 - I*(-0.022740051390961441),0.13394501694912295,0.15240779381122393 + I*(-0.17032091344326994)},{0.10639516894887525 - I*(-0.02717437233416534),0.15240779381122393 - I*(-0.17032091344326994),-0.24755189983753742}};
q=1; T=1; lam=1/2; mu=1; gam=1; kap=1; eps=10^-4;
jv[u_,H_]:=Re[I Total[Conjugate[u] (((M0+gam H).Cm-Cm.(M0+gam H)).u),2]];
jT=jv[uT,HT]; rhoT=uT.ConjugateTranspose[uT];
U=Array[uu,{3,2}]; Hs=Array[hh,{3,3}]; Rs=Array[rr,{3,3}];
Ux=Map[#[x]&,U,{2}]; Hx=Map[#[x]&,Hs,{2}]; Rx=Map[#[x]&,Rs,{2}]; s=ss[x]; t=T+x^3;
G=x^2/(kap t^3)-q x^(5-3q) Re[Total[Conjugate[Rx] Rx,2]]/(2 mu t Abs[s]^(q+1))+x^2 lam Re[Total[Conjugate[Hx] Hx,2]]/t;
j=I Total[Conjugate[Ux] (((M0+gam Hx).Cm-Cm.(M0+gam Hx)).Ux),2];
eqs=Join[Thread[Flatten[D[Ux,x]]==Flatten[-3 I (x^2 (M0+gam Hx).Ux+G Cm.Ux)]],
 Thread[Flatten[D[Hx,x]]==Flatten[3 x^(5-3q) Rx/(mu Sign[s] Abs[s]^q)]],
 {ss'[x]==(3 Re[j]/t-3 s-3 x^3 s/t)/x},
 Thread[Flatten[D[Rx,x]]==Flatten[(-3 Rx-3 gam Ux.ConjugateTranspose[Ux]-6 lam x^3 s Hx)/x]]];
run[vz_]:=Module[{ic,sol},ic=Join[Thread[(Flatten[Ux]/.x->vz eps)==Flatten[uT]],Thread[(Flatten[Hx]/.x->vz eps)==Flatten[HT]],{ss[vz eps]==jT/T},Thread[(Flatten[Rx]/.x->vz eps)==Flatten[-gam rhoT]]];
 sol=First[NDSolve[Join[eqs,ic],Flatten[{U,Hs,{ss},Rs}],{x,vz eps,vz 6/10},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},PrecisionGoal->13,AccuracyGoal->15,MaxSteps->10^7]];
 Table[With[{um=Table[uu[i,k][vz xa]/.sol,{i,3},{k,2}]},{vz xa,Re[Total[Conjugate[um] (Cm.um),2]]}],{xa,{2/10,4/10,6/10}}]];
Print["jT = ",CForm[jT]];
Print[Map[CForm,Join[run[-1],run[1]],{2}]//InputForm]

(* ===== Block 4 [NACHTRÄGLICH]: s = +1 (q = 5/3), nur |x| = 0,005 und 0,01. Ein erster Aufruf mit symbolisch aufgebautem System und x bis
   +-0,02 lief in die Zeitgrenze des Werkzeugs (60 s, ohne Ausgabe); hier dasselbe System kompiliert und reell geschrieben. ===== *)
M0={{0.080335559594173989,0.072794824883643583 + I*(0.0061127136957421285),-0.0083869990240857187 + I*(0.10655837947262609)},{0.072794824883643583 - I*(0.0061127136957421285),-0.082290334181481267,0.11221109106703572 + I*(-0.062447257113704274)},{-0.0083869990240857187 - I*(0.10655837947262609),0.11221109106703572 - I*(-0.062447257113704274),-0.13959488169552906}};
Cm=DiagonalMatrix[{-1/4,0,1/4}];
uT= {{0.27431274459774929 + I*(0.59392802653338728),-0.13787921115976501 + I*(0.54369979304366534)},{0.43285195756520711 + I*(-0.38954736993316047),0.3956402457511945 + I*(-0.13829163604262118)},{-0.62892299418452691 + I*(-0.27494725023612632),-0.51615899522937247 + I*(-0.071118865244918186)}};
HT= {{-0.64879062697339895,0.052372194161536795 + I*(0.079706429920139626),0.20602521214449401 + I*(-0.35086956278783754)},{0.052372194161536795 - I*(0.079706429920139626),0.16151713545540439,-0.11054692632270856 + I*(-0.076992529535481913)},{0.20602521214449401 - I*(-0.35086956278783754),-0.11054692632270856 - I*(-0.076992529535481913),-0.10027573076476283}};
q=5/3; eps=10^-4;
jv[u_,H_]:=Re[I Total[Conjugate[u] (((M0+H).Cm-Cm.(M0+H)).u),2]];
jT=jv[uT,HT]; rhoT=uT.ConjugateTranspose[uT];
(* kompiliertes reelles System, damit die Rechnung in die Zeitgrenze passt *)
n=3; y0=Join[Flatten[ReIm[uT]],Flatten[ReIm[HT]],{jT},Flatten[ReIm[-rhoT]]];
f=With[{M=M0,C=Cm,qq=N[q]},Compile[{{x,_Real},{y,_Real,1}},Module[{u,H,s,R,t,A,G,j,du,dH,ds,dR},
 u=Partition[Table[y[[2k-1]]+I y[[2k]],{k,1,6}],2]; H=Partition[Table[y[[12+2k-1]]+I y[[12+2k]],{k,1,9}],3]; s=y[[31]]; R=Partition[Table[y[[31+2k-1]]+I y[[31+2k]],{k,1,9}],3];
 t=1+x^3; A=M+H; G=x^2/t^3-qq Re[Total[Flatten[Conjugate[R] R]]]/(2 t Abs[s]^(qq+1))+x^2 0.5 Re[Total[Flatten[Conjugate[H] H]]]/t;
 du=-3 I (x^2 A.u+G C.u); dH=3 R/(Sign[s] Abs[s]^qq); j=Re[I Total[Flatten[Conjugate[u] ((A.C-C.A).u)]]];
 ds=(3 j/t-3 s-3 x^3 s/t)/x; dR=(-3 R-3 u.ConjugateTranspose[u]-3 x^3 s H)/x;
 Join[Flatten[Transpose[{Re[Flatten[du]],Im[Flatten[du]]}]],Flatten[Transpose[{Re[Flatten[dH]],Im[Flatten[dH]]}]],{ds},Flatten[Transpose[{Re[Flatten[dR]],Im[Flatten[dR]]}]]]]]];
g[x_?NumericQ,y_?(VectorQ[#,NumericQ]&)]:=f[x,y];
run[vz_]:=Module[{sol},sol=NDSolveValue[{y'[x]==g[x,y[x]],y[vz eps]==y0},y,{x,vz eps,vz 1/100},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},PrecisionGoal->13,AccuracyGoal->15,MaxSteps->10^7];
 Table[With[{v=sol[N[vz xa]]},{vz xa,With[{um=Partition[Table[v[[2k-1]]+I v[[2k]],{k,1,6}],2]},Re[Total[Flatten[Conjugate[um] (Cm.um)]]]]}],{xa,{5/1000,1/100}}]];
Print["jT = ",CForm[jT]];
Print[Map[CForm,Join[run[-1],run[1]],{2}]//InputForm]


(* ===== Block 5 [NACHTRÄGLICH]: wie Block 3, aber x = -+0,4 als Endpunkt von NDSolve (keine Interpolation zwischen Schritten).
   Kopf (M0, Cm, uT, HT, Gleichungen) wie in Block 3; geändert ist nur run: ===== *)
run[vz_,xe_]:=Module[{ic,sol},ic=Join[Thread[(Flatten[Ux]/.x->vz eps)==Flatten[uT]],Thread[(Flatten[Hx]/.x->vz eps)==Flatten[HT]],{ss[vz eps]==jT/T},Thread[(Flatten[Rx]/.x->vz eps)==Flatten[-gam rhoT]]];
 sol=First[NDSolve[Join[eqs,ic],Flatten[{U,Hs,{ss},Rs}],{x,vz eps,vz xe},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},PrecisionGoal->13,AccuracyGoal->15,MaxSteps->10^7]];
 With[{um=Table[uu[i,k][vz xe]/.sol,{i,3},{k,2}]},{vz xe,CForm[Re[Total[Conjugate[um] (Cm.um),2]]]}]];
Print[InputForm[{run[-1,4/10],run[1,4/10]}]]
