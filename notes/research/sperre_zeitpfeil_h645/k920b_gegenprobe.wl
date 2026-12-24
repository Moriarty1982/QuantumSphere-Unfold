(* H645 / k920b: Wolfram-Gegenprobe zu k920, ausgefuehrt ueber WolframLanguageEvaluator (zustandslos, daher je Block S und c4 neu). *)
(* Vereinfachung in W2: A_d e^(i d theta) = i Tr u^dagger X_d u und e^(i d theta) A_d' = Tr u^dagger [X_d,M0] u; theta faellt heraus, *)
(* Wolfram integriert also nur u und I. R und I sind damit unabhaengig von der theta-Integration in Python. *)

(* ---- Block W1: exakt ---- *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
c4={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
M0=I S/Sqrt[15]; CC=DiagonalMatrix[c4/4]; comm=M0.CC-CC.M0; cd=c4/4; ds={-1/2,-1/4,1/4,1/2};
Xd[d_]:=Table[If[cd[[a]]-cd[[b]]==d,comm[[a,b]],0],{a,16},{b,16}];
herm=(M0==ConjugateTranspose[M0]);
(* ||X_d||^2 = groesster Eigenwert von X^dagger X = Max[Eigenvalues[15 X^dagger X]]/15, exakt *)
res=Table[Module[{x=Xd[d],g,ev},g=Simplify[15 ConjugateTranspose[x].x]; ev=Eigenvalues[g]; {d,MatrixQ[g,IntegerQ],Tally[ev],Sqrt[Max[ev]/15]}],{d,ds}];
kappa=Total[res[[All,4]]/Abs[ds]];
{herm, Total[Xd/@ds]==comm, res, Simplify[kappa], N[res[[All,4]],20], N[kappa,20], Sort[Tally[Eigenvalues[CC]]], Union[Eigenvalues[M0.M0]//Simplify]}

(* ---- Block W2: Saat 645, Treffer 0, bis t = 4, in Abschnitten bis 1, 2, 4 ---- *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
c4={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
M0=N[I S/Sqrt[15]]; cd=N[c4/4]; CC=DiagonalMatrix[cd]; comm=M0.CC-CC.M0; ds={-0.5,-0.25,0.25,0.5};
Xd=Table[Table[If[Abs[cd[[a]]-cd[[b]]-d]<10^-9,comm[[a,b]],0],{a,16},{b,16}],{d,ds}];
u0=ConstantArray[0.+0. I,{16,2}]; u0[[2,2]]=0.981051727208827; u0[[3,1]]=1.; u0[[9,2]]=-0.1550810645931577-0.11613514517677254 I;
JJ[u_]:=Re[Total[Conjugate[u] (cd u),2]]; tr[a_,b_]:=Total[Conjugate[a] b,2];
J0=JJ[u0]; lam=0.5^4/J0;
rhs[t_?NumericQ,u_?MatrixQ]:=-I (M0.u+(t/(lam JJ[u])) (cd u));
irhs[t_?NumericQ,u_?MatrixQ]:=Sum[lam/(I ds[[k]]) ((tr[u,Xd[[k]].(M0.u)]-tr[M0.u,Xd[[k]].u])/t - I tr[u,Xd[[k]].u]/t^2),{k,4}];
step[{a_,ua_,ia_},b_]:=Module[{s},s=NDSolve[{u'[t]==rhs[t,u[t]],ii'[t]==irhs[t,u[t]],u[a]==ua,ii[a]==ia},{u,ii},{t,a,b},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},AccuracyGoal->13,PrecisionGoal->12,MaxSteps->10^6][[1]]; {b,u[b]/.s,ii[b]/.s}];
st=Rest[FoldList[step,{0.5,u0,0.+0. I},{1.,2.,4.}]];
Rt[t_,u_]:=Sum[lam/ds[[k]] tr[u,Xd[[k]].u]/t,{k,4}];
u4=st[[3,2]]; L=Log[JJ[u4]]-Log[J0]; R=Rt[4,u4]-Rt[0.5,u0]; II=st[[3,3]];
{J0, lam, NumberForm[JJ/@st[[All,2]],16], NumberForm[L,16], NumberForm[R,16], NumberForm[II,16], Abs[L-(R-II)], Re[tr[u4,u4]]}
