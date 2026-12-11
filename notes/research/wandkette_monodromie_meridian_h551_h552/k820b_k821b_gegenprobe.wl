(* Gegenprobe der Kernpunkte von k820 (H551) und k821 (H552), Wolfram Language, ein Lauf über den Wolfram-Dienst, 11.12.2026 *)
i={{0,1},{-1,0}}; j={{1,0},{0,-1}}; kk=j.i; d[t_]:=MatrixExp[-t i/2];
Cv={1,1}/Sqrt[2]; Av={1,-1}/Sqrt[2]; CC=Flatten[KroneckerProduct[Cv,Cv]]; AA=Flatten[KroneckerProduct[Av,Av]];
ad[X_,Y_]:=Simplify[X.Y.Inverse[X]];
pair[X_]:=With[{XX=KroneckerProduct[X,X]},{{CC.XX.CC,CC.XX.AA},{AA.XX.CC,AA.XX.AA}}];
(* H551 a: je Kandidat {det, Ad i == i, Ad j == -j, Ad k, Paarmatrix} *)
cands={"k"->kk,"dPi"->d[Pi],"dmPi"->d[-Pi],"j"->j,"i"->i};
r1=Table[c[[1]]->{Det[c[[2]]], ad[c[[2]],i]===i, ad[c[[2]],j]===-j, ad[c[[2]],kk]===kk, pair[c[[2]]]},{c,cands}];
(* H551 a(4): Loesungen X mit Ad_X = Ad_d(Pi) *)
X={{a,b},{cc,dd}};
r2=Solve[Flatten[{X.i-i.X, X.j+j.X, X.kk+kk.X}]==0 && Det[X]==1,{a,b,cc,dd}];
(* H551 b: T = d(Pi).d(2 Pi k); Rueckkehr des Strangs p und des Paars nach n = 1,2,4 *)
r3=Table[{s,k,With[{T=d[Pi].d[2 Pi k],p=First[NullSpace[j+s i]]},Table[{MatrixPower[T,n].p===p, MatrixPower[T,n].p===-p, Simplify[KroneckerProduct[MatrixPower[T,n],MatrixPower[T,n]].Flatten[KroneckerProduct[p,p]]-Flatten[KroneckerProduct[p,p]]]==={0,0,0,0}},{n,{1,2,4}}]]},{s,{1,-1}},{k,{3,4}}];
(* H551 c *)
r4=Table[ad[d[Pi],j+s i]===-j+s i,{s,{1,-1}}];
(* H552 a: Loesung und Rang *)
th=Kr rho+K l+Kp m; ue=j+(Kr/2) i; psi=d[th].MatrixExp[rho ue]; u=d[th].j.Inverse[d[th]];
r5={"ode"->FullSimplify[D[psi,rho]-u.psi], "ueff2"->Simplify[ue.ue], "rank1"->Solve[Det[ue]==0,Kr]};
(* H552 b: Kruemmungen im Laborrahmen, Erzeugerquadrat *)
Ar=u; Al=-(K/2) i; Am=-(Kp/2) i;
F[A1_,x1_,A2_,x2_]:=FullSimplify[D[A2,x1]-D[A1,x2]-(A1.A2-A2.A1)];
r6={"Frl"->F[Ar,rho,Al,l],"Frm"->F[Ar,rho,Am,m],"Flm"->F[Al,l,Am,m],"G2"->FullSimplify[(aa Ar+bb Al+cq Am).(aa Ar+bb Al+cq Am)]};
(* H552 d *)
tau0=-2 ArcTan[3/Sqrt[2]]; c0=tau0/(2 Pi); dT=Log[3]/2;
r7=Table[{Kq,Ceiling[dT Kq],Ceiling[dT Kq]/Kq},{Kq,1,3}]; r8=N[2/(4+c0),18];
Print[{r1,r2,r3,r4,r5,r6,r7,r8}]
