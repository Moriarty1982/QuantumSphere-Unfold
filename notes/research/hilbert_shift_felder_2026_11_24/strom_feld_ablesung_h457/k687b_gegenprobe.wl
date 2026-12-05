(* k687b (H457): exakte Gegenprobe zu k687 (nur Phasen- und Spektrum-Ebene; Kommutatoren, Pruefgleichung, Bahn nur in Python). Ein zustandsloser Lauf. *)
wrap[a_]:=Mod[a+180,360]-180;
sg[a_]:=Sign[Chop[N[wrap[a],30],10^-12]];
amp[th_]:=1+Sqrt[2]Cos[th Degree];
(* 1 Spektrum C(x) und C(-x) gleich (exakt) *)
shift={{0,1,0},{0,0,1},{1,0,0}};
cm[x_]:=IdentityMatrix[3]+(Exp[I x]shift+Exp[-I x]Transpose[shift])/Sqrt[2];
Print["1 CharPoly(C(x)) - CharPoly(C(-x)) = ",FullSimplify[ExpToTrig[CharacteristicPolynomial[cm[x],lam]-CharacteristicPolynomial[cm[-x],lam]]]];
Print["1b Det[C(x)-lam_m] fuer m=0,1,2: ",Table[FullSimplify[ExpToTrig[Det[cm[x]-(1+Sqrt[2]Cos[x+2Pi m/3])IdentityMatrix[3]]]],{m,0,2}]];
(* 2 Zeilen: Phasen th der Kopien (Objekt), Ablesung read0 (Vorzeichen), x-Menge aus th *)
rows[th_,read0_]:=Module[{am=N[amp/@th,30],xs=Union[Mod[Flatten[Table[{th[[1]]+120m,-th[[1]]+120m},{m,0,2}]],360]]},
 Table[Module[{lam=N[1+Sqrt[2]Cos[x Degree],30],cF,rk,br,b,off,uni},
   cF=First[Flatten[Position[am,v_/;Abs[v-lam]<10^-20]]];
   rk=First[Flatten[Position[Ordering[Abs[am]],cF]]]-1;
   br=If[Abs[N[wrap[x-th[[cF]]],30]]<10^-20,"+","-"];
   b=Table[Module[{sl=Select[Range[0,2],Abs[N[amp[x+120 #]-am[[k]],30]]<10^-20&]},If[Length[sl]==1,sl[[1]],Null]],{k,1,3}];
   off=Mod[b-{0,1,2},3]; uni=!MemberQ[b,Null]&&Length[Union[off]]==1;
   {x,cF-1,rk,br,sg[x],sg[x]==sg[read0],br=="+",uni}],{x,xs}]];
(* Im: Feld -15,105,225; Strom = -(Summe der beiden anderen Feldphasen) *)
thF={-15,105,225}; thS=Table[Mod[-(thF[[Mod[k+1,3]+1]]+thF[[Mod[k+2,3]+1]]),360],{k,0,2}];
Print["2 Im Feld-Phasen ",thF," Strom-Phasen ",thS," Ablesung Feld0 ",wrap[thF[[1]]]," Strom0 ",wrap[thS[[1]]]];
imF=rows[thF,thF[[1]]]; imS=rows[thF,thS[[1]]]; (* x-Menge und amp aus den Feld-Phasen (Masse tragend im Im-Sektor) *)
Print["2a Im Zeilen {x,cF,Rang,Zweig,sgn x,S8a(Ablesung Feld),Zweig+,einheitlich}:"]; Do[Print[q],{q,imF}];
Print["2b Im Rang0+S8a-Feld: x,Zweig=",Select[imF,#[[3]]==0&&#[[6]]&][[All,{1,4}]]," ; Rang0+S8a-Strom: x,Zweig=",Select[imS,#[[3]]==0&&#[[6]]&][[All,{1,4}]]];
Print["2c Im: Zweig+ <=> einheitlich: ",And@@((#[[7]]==#[[8]])&/@imF)];
(* 3 Re: j = 0,1,2; Strom-Phasen 30+120(k+j), Feld-Phasen -15+120(k+j) *)
res=Table[Module[{thS3=Table[30+120(k+j),{k,0,2}],thF3=Table[-15+120(k+j),{k,0,2}]},
  {j,rows[thS3,thS3[[1]]],rows[thS3,thF3[[1]]]}],{j,0,2}];
tS[col_,zw_,cond_]:=Union[Mod[-Flatten[Table[If[Select[res[[j+1,col]],cond[#]&&(!zw||#[[7]])&]!={},j,Nothing],{j,0,2}]],3]];
Print["3 R_C1/R_SS (Re Strom, S8a-Strom), Rang0: t alle Zweige ",tS[2,False,#[[3]]==0&&#[[6]]&]," Zweig+ ",tS[2,True,#[[3]]==0&&#[[6]]&]];
Print["3 R_FF/R_CS (Re Feld, S8a-Feld),   Rang0: t alle Zweige ",tS[3,False,#[[3]]==0&&#[[6]]&]," Zweig+ ",tS[3,True,#[[3]]==0&&#[[6]]&]];
Print["3 Index2 Zweig+: S8a-Strom ",tS[2,True,#[[2]]==2&&#[[6]]&]," S8a-Feld ",tS[3,True,#[[2]]==2&&#[[6]]&]];
Print["3 Rang0-Zeilen Zweig+ S8a-Strom: Versatzwerte Mod[-cF,3] = ",Union[Flatten[Table[Mod[-Select[res[[j+1,2]],#[[3]]==0&&#[[6]]&&#[[7]]&][[All,2]],3],{j,0,2}]]]," (Im: Versatz 1)"];
Print["3b Re: Zweig+ <=> einheitlich (alle j, beide Objekte-Phasen als Masse): ",And@@Flatten[Table[(#[[7]]==#[[8]])&/@res[[j+1,2]],{j,0,2}]]," ; Zeilenzahlen (Zweig,einheitlich): ",Tally[Flatten[Table[({#[[4]],#[[8]]})&/@res[[j+1,2]],{j,0,2}],1]]];
Print["3c Ablesungen Strom0 je j: ",Table[wrap[30+120 j],{j,0,2}]," Feld0 je j: ",Table[wrap[-15+120 j],{j,0,2}]];
Print["4 schwerste Kopie je j (Strom-Masse): ",Table[Last@Ordering[Abs[N[amp/@Table[30+120(k+j),{k,0,2}]]]]-1,{j,0,2}]," leichteste: ",Table[First@Ordering[Abs[N[amp/@Table[30+120(k+j),{k,0,2}]]]]-1,{j,0,2}]," ; Im schwerste: ",Last@Ordering[Abs[N[amp/@thF]]]-1];
Print["5 t = -j mod 3 Zuordnung: ",Table[{j,Mod[-j,3]},{j,0,2}]]
