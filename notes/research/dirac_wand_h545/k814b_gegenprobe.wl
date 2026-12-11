(* k814b: unabhaengige Gegenprobe zu k814 in Wolfram Language. Eigene Sedenion-Implementierung (Cayley-Dickson), exakte Rationalarithmetik. *)
cj[x_List]:=Prepend[-Rest[x],First[x]];
mul[x_List,y_List]:=If[Length[x]==1,x*y,Module[{h=Length[x]/2,a,b,c,d},
  a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];
  Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
ei[i_]:=UnitVector[16,i+1];
Lm[a_]:=Transpose[Table[mul[a,ei[j]],{j,0,15}]];
Rm[a_]:=Transpose[Table[mul[ei[j],a],{j,0,15}]];
L8=Lm[ei[8]];R8=Rm[ei[8]];
G=-1/2 L8-R8; Jm=-L8.R8; Id=IdentityMatrix[16];
Am=(Id-Jm)/2; Cm=(Id+Jm)/2;
idx=Complement[Range[16],{1,9}];
u[th_,q_]:=Join[Cos[th] q,Sin[th] q];
nvec[v_]:=Join[{0},v]; (* 8-Vektor, Indizes 1..7 *)
Gam[th_,n_]:=Lm[u[th,n]];
Print["J^2=Id: ",Jm.Jm==Id,"  Rang A,C: ",MatrixRank[Am],",",MatrixRank[Cm]," G antisym: ",G==-Transpose[G]];
Print["Eigenwerte G: ",Union[Eigenvalues[G]]];
Print["S(2 Pi) = -Id: ",FullSimplify[MatrixExp[2 Pi G]]==-Id];
n1=nvec[{1,0,0,0,0,0,0}]; n2=nvec[{1,2,2,0,0,0,0}]/3; n3=nvec[{0,2,0,3,0,0,6}]/7;
Do[
 Module[{n=nn[[2]],g0,Hp,Dp,cp,facs},
  g0=Gam[0,n];
  Hp=p I g0+(2/2)(g0.G+G.g0);
  Print["Richtung ",nn[[1]],": H hermitesch: ",Simplify[Hp-ConjugateTranspose[Hp],Element[p,Reals]]==ConstantArray[0,{16,16}] ];
  Dp=(Am.Hp.Am)[[idx,idx]];
  Print["  A{Gamma,G}A = 0: ",(Am.(g0.G+G.g0).Am)==ConstantArray[0,{16,16}]];
  cp=Factor[CharacteristicPolynomial[Dp,x]];
  Print["  charakteristisches Polynom von D_-(p), faktorisiert: ",cp]],
 {nn,{{"e1",n1},{"(1,2,2)/3",n2},{"(0,2,0,3,0,0,6)/7",n3}}}];
(* Periode: Rest || S X S^T - X || ; numerisch hohe Praezision *)
Do[
 Module[{n=nn[[2]],g0,X1,X2,r},
  g0=Gam[0,n];X1=Am.g0.Am;X2=Cm.g0.Am;
  r[t_]:=Max[Norm[Flatten[N[MatrixExp[t G],30].X1.Transpose[N[MatrixExp[t G],30]]-X1],Infinity],Norm[Flatten[N[MatrixExp[t G],30].X2.Transpose[N[MatrixExp[t G],30]]-X2],Infinity]];
  Print["Periode ",nn[[1]],": Rest bei Pi, 2Pi, 4Pi, Pi/2, 2Pi/3: ",N[r[Pi],5],", ",N[r[2Pi],5],", ",N[r[4Pi],5],", ",N[r[Pi/2],5],", ",N[r[2Pi/3],5]]],
 {nn,{{"e1",n1},{"(1,2,2)/3",n2}}}];
(* Naht an k=3..6 *)
tau0=-2 ArcTan[3/Sqrt[2]]; st=N[MatrixExp[tau0 G],30];
Do[Print["Naht k=",k," max Rest Gamma(th+2 Pi k+tau0) - S(tau0)Gamma(th)S(tau0)^T: ",
  N[Max[Table[Norm[Flatten[N[Gam[th+2 Pi k+tau0,n2],30]-st.N[Gam[th,n2],30].Transpose[st]],Infinity],{th,{0,0.4,1.9,3.3}}]],5]],{k,3,6}];
(* lambda_min bei k=4 und k=3,5,6 *)
beta[k_]:=2/(k+tau0/(2 Pi));
Print["beta_4 = ",N[beta[4],20]];
Do[Module[{b=beta[k],n=n2,g0,Dp,res},
  g0=Gam[0,n];Dp=(Am.(p I g0+(g0.G+G.g0)).Am)[[idx,idx]];
  Do[Module[{sg=eps (-1)^k,dl,pm,lams},
    dl=If[sg>0,0,1]; pm=Table[(m+dl/2) b,{m,-8,8}];
    lams=Flatten[Table[Eigenvalues[N[Dp/.p->pp,30]],{pp,pm}]];
    Print["k=",k," eps=",eps," sigma=",sg,": kleinster |ev| (alle) = ",N[Min[Abs[lams]],8],"; kleinster |ev|>1e-9 = ",N[Min[Select[Abs[lams],#>10^-9&]],20],"; min_m|(m+dl/2)beta| = ",N[Min[Abs[pm]],20],"; Vorhersage min_m|(m+dl/2) beta - 1| = ",N[Min[Abs[Table[(m+dl/2) b-1,{m,-400,400}]]],20]]],{eps,{1,-1}}]],{k,3,6}];
