(* k866b - Wolfram-Gegenprobe zu k866 (Test H593). Unabhaengig aufgebaut (eigene Cayley-Dickson-Rekursion, eigene Wandalgebra, NullSpace ueber Q, SVD/Eigenwerte 40 Stellen).
   Ausgefuehrt ueber das MCP-Werkzeug WolframLanguageEvaluator (zustandslos, 60 s je Aufruf), daher in vier Teilaufrufen A-D, die dieselbe Praeambel wiederholen.
   Namen C, X, D, e sind in Wolfram geschuetzt/belegt -> Cc, Xx, Dd, ev. Konventionen wie k854: D P = Q D <=> (P^T (x) 1_4 - 1_16 (x) Q) vec(D) = 0, vec spaltenweise. *)
(* ---- Praeambel (in jedem Aufruf) ---- *)
cj[x_]:=Join[{x[[1]]},-x[[2;;]]];
mul[x_,y_]:=Module[{n=Length[x],h,a,b,c,d},If[n==1,x*y,h=n/2;a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
ev[a_]:=UnitVector[16,a+1];
tt=Table[mul[ev[i],ev[j]],{i,0,15},{j,0,15}];
lm=Table[Transpose[tt[[a+1]]],{a,0,15}];rm=Table[Transpose[tt[[All,a+1]]],{a,0,15}];
Cc=DiagonalMatrix[Join[Table[1,8],Table[-1,8]]];L8=lm[[9]];R8=rm[[9]];JB=L8.Cc;Xx=R8.Cc;
ig={{0,1},{-1,0}};jg={{1,0},{0,-1}};kg={{0,1},{1,0}};bas={IdentityMatrix[2],ig,jg,kg};
co[M_]:={(M[[1,1]]+M[[2,2]])/2,(M[[1,2]]-M[[2,1]])/2,(M[[1,1]]-M[[2,2]])/2,(M[[1,2]]+M[[2,1]])/2};
Lw[x_]:=Transpose[Table[co[x.b],{b,bas}]];Rw[x_]:=Transpose[Table[co[b.x],{b,bas}]];Adw[x_]:=Transpose[Table[co[x.b.Inverse[x]],{b,bas}]];
Kw=(Lw[ig]-Rw[ig])/2;
sysm[P_,Q_]:=KroneckerProduct[Transpose[P],IdentityMatrix[4]]-KroneckerProduct[IdentityMatrix[16],Q];
Vsys[A_]:=Join[sysm[JB,Lw[jg]],sysm[Xx,Rw[jg]],sysm[Cc,A]];
Dm[v_]:=Transpose[Partition[v,4]];
Yn[nv_]:=Sum[nv[[a+1]]*(lm[[a+1]]-rm[[a+1]]),{a,0,15}]/2;
ya[a_]:=(lm[[a+1]]-rm[[a+1]])/2;
(* ---- Aufruf A: Grunddaten und Teil a fuer rationale Einheitsrichtungen (exakt, NullSpace ueber Q) ---- *)
Print["L8^2=-1:",L8.L8==-IdentityMatrix[16]," R8^2:",R8.R8==-IdentityMatrix[16]," C anticomm L8:",Cc.L8==-L8.Cc];
Print["dims Vi,Vk,Vj,K16: ",{Length@NullSpace[Vsys[Adw[ig]]],Length@NullSpace[Vsys[Adw[kg]]],Length@NullSpace[Vsys[Adw[jg]]],Length@NullSpace[Join[sysm[JB,Lw[jg]],sysm[Xx,Rw[jg]]]]}];
rats={{{1,2,2,0,0,0,0},3},{{2,3,6,0,0,0,0},7},{{1,1,1,1,2,2,2},4},{{1,2,2,4,0,0,0},5}};
Do[Do[nv=If[half==1,Join[{0},r[[1]]/r[[2]],Table[0,8]],Join[Table[0,9],r[[1]]/r[[2]]]];
 Y=Yn[nv];
 Do[sp=NullSpace[Join[Vsys[A[[2]]],sysm[Y,c*Kw]]];
   rk=If[sp=={},"-",Module[{Dd=Dm[First[sp]]},{MatrixRank[Dd],MatrixRank[Dd[[All,{1,9}]]]}]];
   Print[If[half==1,"unten ","oben "],r[[1]],"/",r[[2]]," Raum ",A[[1]]," c=",c," dim=",Length[sp]," Rang/Kern=",rk],{A,{{"Vi",Adw[ig]},{"Vk",Adw[kg]}}},{c,{1,-1}}],{half,{1,2}}],{r,rats}]
(* ---- Aufruf B: Teil a symbolisch: D(n) = D0 + c sum n_a D_a, Rest modulo n.n = 1 ---- *)
res={};
Do[{nm,A,rg}=cfg;
 Dp=Association@Table[a->Module[{sp=NullSpace[Join[Vsys[A],sysm[ya[a],Kw]]],d},d=Dm[First[sp]];d/(2 d[[1,1]])],{a,rg}];
 Dn=Association@Table[a->Module[{sp=NullSpace[Join[Vsys[A],sysm[-ya[a],Kw]]],d},d=Dm[First[sp]];d/(2 d[[1,1]])],{a,rg}];
 D0s=Table[(Dp[a]+Dn[a])/2,{a,rg}];Das=Association@Table[a->(Dp[a]-Dn[a])/2,{a,rg}];
 Print[nm," D0 unabhaengig von a: ",AllTrue[D0s,#==First[D0s]&]," D0 Rang ",MatrixRank[First[D0s]]," Kernteil D_a null: ",AllTrue[rg,Das[#][[All,{1,9}]]==ConstantArray[0,{4,2}]&]];
 D0=First[D0s];
 Print[nm," (i) D0.y_b=Kw.D_b: ",AllTrue[rg,D0.ya[#]==Kw.Das[#]&]," (ii) Da y_b+Db y_a=2 delta Kw D0: ",AllTrue[Tuples[rg,2],(Das[#[[1]]].ya[#[[2]]]+Das[#[[2]]].ya[#[[1]]]==If[#[[1]]==#[[2]],2 Kw.D0,0*D0])&]];
 ns=Table[Symbol["n"<>ToString[q]],{q,7}];
 Yn2=Sum[ns[[q]]*ya[rg[[q]]],{q,7}]; ok=True;
 Do[Dn1=D0+c*Sum[ns[[q]]*Das[rg[[q]]],{q,7}];
    R=Expand[Dn1.Yn2-c*Kw.Dn1]/.ns[[7]]^2->1-Total[ns[[1;;6]]^2]; R=Expand[R]; ok=ok&&(R==0*R),{c,{1,-1}}];
 Print[nm," SYMBOLISCH D(n)=D0+c sum n_a D_a loest D Y(n)=c Kw D modulo n.n=1 (c=+-1): ",ok];
 Print[nm," Rang der sieben D_a (als Vektoren): ",MatrixRank[Table[Flatten[Das[a]],{a,rg}]]];
 AppendTo[res,D0],
 {cfg,{{"Vi",Adw[ig],Range[1,7]},{"Vk",Adw[kg],Range[9,15]}}}];
Print["D0(Vi)==D0(Vk): ",res[[1]]==res[[2]]]
(* ---- Aufruf C und D: Teil b, Mischfamilie in Klein16, 40 Stellen: Pencil (A1,A0) auf dem Komplement des trivialen Raums, zufaellig komprimiert, Eigenwerte c, sigma_min des vollen Pencils ---- *)
K16b=NullSpace[Join[sysm[JB,Lw[jg]],sysm[Xx,Rw[jg]]]];
SeedRandom[593];
smin[M_]:=Min[SingularValueList[M,Tolerance->0]];
test[del_,a_]:=Module[{Y,A1,A0,u,s,v,r,Q,A1r,A0r,Rr,w,cands,sm},
 Y=N[(Cos[del]*(lm[[a+1]]-rm[[a+1]])+Sin[del]*(lm[[a+9]]-rm[[a+9]]))/2,40];
 A1=Transpose[Table[Flatten[Transpose[Dm[b].Y]],{b,K16b}]];
 A0=Transpose[Table[Flatten[Transpose[Kw.Dm[b]]],{b,K16b}]];
 {u,s,v}=SingularValueDecomposition[N[Join[A0,A1],40]];
 r=Count[Diagonal[s],x_/;x>10^-30];
 Q=v[[All,1;;r]];A1r=A1.Q;A0r=A0.Q;
 Rr=RandomInteger[{-3,3},{r,64}];
 w=Eigenvalues[{Rr.A1r,Rr.A0r}];
 cands=Select[w,NumericQ[#]&&Abs[#]>10^-8&&Abs[#]<10^6&];
 sm=Table[smin[A1r-c*A0r]/(Norm[A1r]+Norm[A0r]),{c,cands}];
 {N[del,6],a,"dimT-Kompl",r,"Kand",Length[cands],"min sigma_min",If[sm=={},"-",N[Min[sm],5]],"Loesungen(<1e-25):",Count[sm,x_/;x<10^-25],"c:",Chop[N[Pick[cands,Thread[sm<10^-25]],6]]}];
Do[Print[test[d,1]],{d,{0,Pi/12,Pi/6,Pi/4}}]                                   (* Aufruf C *)
Do[Print[test[d,1]],{d,{Pi/3,Pi/2,2Pi/3,2/9}}];Do[Print[test[d,a]],{d,{Pi/4,Pi/6}},{a,{3,7}}]   (* Aufruf D *)
