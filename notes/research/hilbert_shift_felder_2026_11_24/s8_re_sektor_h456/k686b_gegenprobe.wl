(* k686b (H456): exakte Gegenprobe zu k686.  Zwei zustandslose Laeufe (je < 60 s) mit dem Wolfram-Evaluator; Lauf B ersetzt den Im-Teil (Teil 2) von Lauf A. *)
(* ===== Lauf A: Spektrum, Re-Klassentabelle, Rang/Index, Massenordnung ===== *)
wrap[a_]:=Mod[a+180,360]-180;
sg[a_]:=Sign[Chop[N[wrap[a],30],10^-12]];
amp[th_]:=1+Sqrt[2]Cos[th Degree];
shift={{0,1,0},{0,0,1},{1,0,0}};
cm[x_]:=IdentityMatrix[3]+(Exp[I x]shift+Exp[-I x]Transpose[shift])/Sqrt[2];
Print["1 Spektrum exakt: Det[C-lam_m]=0 fuer m=0,1,2: ",Table[FullSimplify[ExpToTrig[Det[cm[x]-(1+Sqrt[2]Cos[x+2Pi m/3])IdentityMatrix[3]]]],{m,0,2}]];
rows[th_,read0_]:=Module[{am=N[amp/@th,30],xs=Union[Flatten[Table[{30+120m,-30+120m},{m,0,2}]]/.a_:>Mod[a,360]]},
 Table[Module[{lam=N[1+Sqrt[2]Cos[x Degree],30],cF,rk,br},
   cF=First[Flatten[Position[am,v_/;Abs[v-lam]<10^-20]]];
   rk=First[Flatten[Position[Ordering[Abs[am]],cF]]]-1;
   br=If[Abs[N[wrap[x-th[[cF]]]]]<10^-20,"+","-"];
   {x,cF-1,rk,br,sg[x],sg[x]==sg[read0],br=="+",sg[x]==-1}],{x,xs}]];
res=Table[Module[{thS=Table[30+120(k+j),{k,0,2}]},{j,thS,rows[thS,thS[[1]]],rows[thS,-15+120 j]}],{j,0,2}];
Do[Print["j=",r[[1]]," Strom-Phasen mod 360 ",Mod[r[[2]],360]," amp ",N[amp/@r[[2]],6]," Ablesung Strom0 ",wrap[r[[2,1]]]," Feld0 ",wrap[-15+120 r[[1]]]],{r,res}];
adm2[idx_,col_,zw_]:=Flatten[Table[If[Select[res[[j+1,idx]],#[[3]]==0&&(col==0||#[[col]])&&(!zw||#[[7]])&]!={},j,Nothing],{j,0,2}]];
Print["3 Rang0, S8a-Strom: alle Zweige ",adm2[3,6,False]," Zweig+ ",adm2[3,6,True]];
Print["3 Rang0, S8a-Feld : alle Zweige ",adm2[4,6,False]," Zweig+ ",adm2[4,6,True]];
Print["3 Rang0, S8b       : ",adm2[3,7,False]];
Print["3 Rang0, S8c       : alle Zweige ",adm2[3,8,False]," Zweig+ ",adm2[3,8,True]];
idx2[idx_,col_,zw_]:=Flatten[Table[If[Select[res[[j+1,idx]],#[[2]]==2&&(col==0||#[[col]])&&(!zw||#[[7]])&]!={},j,Nothing],{j,0,2}]];
Print["3 Index2 Zweig+: S8a-Strom ",idx2[3,6,True]," S8a-Feld ",idx2[4,6,True]," S8c ",idx2[3,8,True]];
Print["3 t=-j mod 3 fuer Rang0,S8a-Strom,Zweig+: ",Mod[-adm2[3,6,True],3]];
Print["4 leichteste Kopie je j: ",Table[First@Ordering[Abs[N[amp/@res[[j+1,2]]]]]-1,{j,0,2}]," schwerste: ",Table[Last@Ordering[Abs[N[amp/@res[[j+1,2]]]]]-1,{j,0,2}]];
phi=2.26761;
Do[Print["5 Re ",p[[1]]," m~ ",Sort[N[amp/@Table[p[[2]]+120k,{k,0,2}]]^2]],{p,{{"30",30},{"30-phi",30-phi},{"30+phi",30+phi}}}];
Print["5 Betraege am Baum exakt: ",FullSimplify[Sort[Abs[amp/@{30,150,270}]]]]

(* ===== Lauf B: Im-Referenz (x-Menge aus theta_0 = -15, nicht 30) ===== *)
wrap[a_]:=Mod[a+180,360]-180;
sg[a_]:=Sign[Chop[N[wrap[a],30],10^-12]];
amp[th_]:=1+Sqrt[2]Cos[th Degree];
rowsIm[th_,read0_]:=Module[{am=N[amp/@th,30],xs=Union[Mod[Flatten[Table[{th[[1]]+120m,-th[[1]]+120m},{m,0,2}]],360]]},
 Table[Module[{lam=N[1+Sqrt[2]Cos[x Degree],30],cF,rk,br},
   cF=First[Flatten[Position[am,v_/;Abs[v-lam]<10^-20]]];
   rk=First[Flatten[Position[Ordering[Abs[am]],cF]]]-1;
   br=If[Abs[N[wrap[x-th[[cF]]],30]]<10^-20,"+","-"];
   {x,cF-1,rk,br,sg[x],sg[x]==sg[read0],br=="+",sg[x]==-1}],{x,xs}]];
r=rowsIm[{-15,105,225},-15];
Print["2 Im-Zeilen {x,cF,Rang(0=leichteste),Zweig,sgn x,S8a,S8b,S8c}:"];
Do[Print[q],{q,r}];
Print["2b Im Rang0+S8a: ",Select[r,#[[3]]==0&&#[[6]]&][[All,1]]," ; Rang0+S8b: ",Select[r,#[[3]]==0&&#[[7]]&][[All,1]]," ; Rang0+S8c: ",Select[r,#[[3]]==0&&#[[8]]&][[All,1]]," ; Kopie 2 auf F: ",Select[r,#[[2]]==2&][[All,1]]];
Print["2c Im Betraege |amp| exakt: ",FullSimplify[Abs[amp/@{-15,105,225}]]]
