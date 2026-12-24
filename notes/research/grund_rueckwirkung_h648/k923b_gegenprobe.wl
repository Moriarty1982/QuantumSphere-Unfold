(* H648 / k923b: Wolfram-Gegenprobe zu k923 (WolframLanguageEvaluator, zustandslos). *)
(* Vier Aufrufe, hier als Blöcke W1 bis W4; jeder Block ist für sich lauffähig. Unabhängig von SymPy (eigener Euler-Lagrange-Operator). *)
(* Ausgaben (Print) wörtlich in k923b_out.txt; die Meldungen "Symbol::undefined2" und "General::messages" kommen vom Werkzeug. *)

(* ================= W1: E1, E2, E6 ================= *)
n=3; nc=2;
c={c1,c2,c3}; Cm=DiagonalMatrix[c];
M={{m1,x12+I y12,x13+I y13},{x12-I y12,m2,x23+I y23},{x13-I y13,x23-I y23,m3}};
P=Table[Symbol["p"<>ToString[i]<>ToString[k]][t],{i,n},{k,nc}]; Pc=Table[Symbol["pc"<>ToString[i]<>ToString[k]][t],{i,n},{k,nc}];
U=Table[Symbol["v"<>ToString[i]<>ToString[k]][t],{i,n},{k,nc}]; Uc=Table[Symbol["vc"<>ToString[i]<>ToString[k]][t],{i,n},{k,nc}];
tr[A_,B_,Cc_]:=Sum[A[[i,k]] B[[i,j]] Cc[[j,k]],{i,n},{j,n},{k,nc}];
X0=tr[Pc,Cm,P];
kin=I/2 Sum[Pc[[i,k]] D[P[[i,k]],t]-D[Pc[[i,k]],t] P[[i,k]],{i,n},{k,nc}];
lag[w_,useq_,user_]:=-3/kap (a[t]^2 b0'[t]+Nl[t] a[t] b0[t]^2)-Nl[t] a[t]^3 rho+a[t]^(3 w) (kin-Nl[t] tr[Pc,M,P])+If[useq,q[t](Nl[t]-D[X0,t]),0]+If[user,3 r[t](a[t]-b0[t] X0),0];
EL[L_,y_]:=D[L,y]-D[D[L,D[y,t]],t];
subU[w_]:=Join@@Table[{P[[i,k]]->a[t]^(-3 w/2) U[[i,k]], D[P[[i,k]],t]->D[a[t]^(-3 w/2) U[[i,k]],t], Pc[[i,k]]->a[t]^(-3 w/2) Uc[[i,k]], D[Pc[[i,k]],t]->D[a[t]^(-3 w/2) Uc[[i,k]],t]},{i,n},{k,nc}]//Flatten;
JU=tr[Uc,Cm,U]; mU=tr[Uc,M,U];
udot[scM_,coefC_]:=Module[{V,Vc,Mc},Mc=Transpose[M];V=-I (scM M+coefC Cm).U;Vc=I (scM Mc+coefC Cm).Uc;
 Flatten[Table[{D[U[[i,k]],t]->V[[i,k]],D[Uc[[i,k]],t]->Vc[[i,k]]},{i,n},{k,nc}]]];
derive[w_]:=Module[{L,res,psi,Ea,soll,fs,qrec,rrec,kons,Jd,adot,rest},
 L=lag[w,True,True];
 res={};
 AppendTo[res,Simplify[EL[L,q[t]]-(Nl[t]-D[X0,t])]];
 AppendTo[res,Simplify[EL[L,r[t]]-3(a[t]-b0[t]X0)]];
 AppendTo[res,Simplify[EL[L,Nl[t]]-(-3 a[t] b0[t]^2/kap-a[t]^3 rho+q[t]-a[t]^(3 w) tr[Pc,M,P])]];
 AppendTo[res,Simplify[EL[L,b0[t]]-(6 a[t] a'[t]/kap-6 Nl[t] a[t] b0[t]/kap-3 r[t] X0)]];
 psi=Flatten[Table[Simplify[PowerExpand[(EL[L,Pc[[i,k]]]/.subU[w])-a[t]^(3 w/2)(I D[U[[i,k]],t]-Nl[t](M.U)[[i,k]]+(q'[t]-3 r[t] b0[t])/a[t]^(3 w) (Cm.U)[[i,k]])]],{i,n},{k,nc}]];
 AppendTo[res,DeleteDuplicates[psi]];
 Ea=EL[L,a[t]]/.subU[w];
 Ea=Ea/.{r[t]->2 a[t](a'[t]-Nl[t] b0[t])/(kap Z[t])};
 Ea=Ea/.{b0[t]->a[t]/Z[t],b0'[t]->D[a[t]/Z[t],t]};
 Ea=Ea/.Z'[t]->Nl[t];
 Ea=Ea/.udot[Nl[t],-f];
 soll=-3 Nl[t] a[t]^2 (rho+1/(kap Z[t]^2))-3 w f JU/a[t];
 AppendTo[res,Simplify[PowerExpand[Ea-soll]]];
 fs=-Nl[t] a[t]^(3-3 w) (rho/Z[t]+1/(kap Z[t]^3))/w;
 AppendTo[res,Simplify[-3 Nl[t] a[t]^2 (rho+1/(kap Z[t]^2))-3 w fs a[t]^(3 w) Z[t]/a[t]]];
 qrec=3 a[t]^3/(kap Z[t]^2)+a[t]^3 rho+mU;
 rrec=2 a[t](a'[t]-Nl[t] a[t]/Z[t])/(kap Z[t]);
 kons=D[qrec,t]-3 rrec a[t]/Z[t];
 kons=(kons/.Z'[t]->Nl[t])/.udot[Nl[t],-fs];
 Jd=Expand[D[JU,t]/.udot[Nl[t],-fs]];
 AppendTo[res,Simplify[Expand[(D[mU,t]/.udot[Nl[t],-fs])-(fs/Nl[t]) Jd]]];
 adot=(Jd-a[t]^(3 w) Nl[t])/(3 w a[t]^(3 w-1) Z[t]);
 rest=Expand[kons-a[t]^(3 w) fs]/.a'[t]->adot;
 rest=rest/.First[Solve[JU==a[t]^(3 w) Z[t],Uc[[1,1]]]];
 AppendTo[res,Simplify[Together[rest]]];
 {res,fs}];
{r1,f1}=derive[1]; Print["E1 Reste (q,r,N,b0,Psi,a,f,m',Konsistenz) = ",r1]; Print["E1 g = -f/N = ",Factor[-f1/Nl[t]]];
{rw,fw}=derive[w]; Print["E2 Reste = ",rw]; Print["E2 g_w = -f/N = ",Simplify[-fw/Nl[t]]];
gwXJ=(1/w)(J/X)^((1-w)/w)(rho/X+1/(kap X^3));
Print["E2 Rest g_w - (1/w)(J/X0)^((1-w)/w)(rho/X0+1/(kap X0^3)) = ",FullSimplify[((-fw/Nl[t])/.{a[t]->(J/X)^(1/(3 w)),Z[t]->X})-gwXJ,Assumptions->{J>0,X>0,Element[w,Reals],w!=0,kap>0}]];
Print["E6 Exponent J: ",Solve[(1-w)/w==-1,w],"; Exponent X0: ",Solve[-(1-w)/w-3==1,w]];
Print["E1 N=1,X0=t: f = ",Simplify[(f1/.{Nl[t]->1,Z[t]->t})-(-rho/t-1/(kap t^3))]];

(* ================= W2: E3 (Mitglied Z) ================= *)
EL[L_,y_]:=D[L,y]-D[D[L,D[y,t]],t];
Lg=-3/kap (a[t]^2 b0'[t]+Nl[t] a[t] b0[t]^2)-Nl[t] a[t]^3 rho+q[t](Nl[t]-X0'[t])+a[t]^3 (LPsi0-Nl[t] eps);
Print["E3 b0: ",Simplify[EL[Lg,b0[t]]]];
(* a-Gleichung: Psi fest, also LPsi = (LPsi0 - Nl eps) = -f J/a^3 auf der Loesung *)
Ea=EL[Lg,a[t]]/.{LPsi0->-f J[t]/a[t]^3+Nl[t] eps}; Ea=Ea/.{b0[t]->a'[t]/Nl[t],b0'[t]->D[a'[t]/Nl[t],t]}/.{Nl[t]->1,Nl'[t]->0};
fsol=First[Solve[Ea==0,f]]; fz=Simplify[f/.fsol/.J[t]->a[t]^3 t];
Print["E3 g=-f = ",Simplify[-fz]];
Print["E3 Rest g - (rho + (2a''/a + H^2)/kap)/t = ",Simplify[-fz-(rho+(2 a''[t]/a[t]+(a'[t]/a[t])^2)/kap)/t]];
aJ=(J[t]/t)^(1/3);
gJ=(rho+(2 D[aJ,{t,2}]/aJ+(D[aJ,t]/aJ)^2)/kap)/t;
gJ=gJ/.{J''[t]->Aa+g Bb,J'[t]->J1,J[t]->J0};
sol=Solve[g==gJ,g];
gZ=(3 kap rho J0^2 t^2+2 Aa J0 t^2-J1^2 t^2-2 J0 J1 t+3 J0^2)/(J0 t^2 (3 kap J0 t-2 Bb));
Print["E3 Loesungen: ",Length[sol],"; g = ",Factor[g/.sol[[1]]]];
Print["E3 Rest g - gZ = ",FullSimplify[(g/.sol[[1]])-gZ,Assumptions->{t>0,J0>0}]];
(* In diesem Aufruf standen auch erste Fassungen von E4 und E5 mit einer nicht ersetzten Hilfsgröße X0v; ihre Ausgaben sind
   unbrauchbar und werden durch Block W3 ersetzt (in k923b_out.txt nicht aufgenommen). *)

(* ================= W3: E4 (Mitglied R), E5 (Mitglied K) ================= *)
EL[L_,y_]:=D[L,y]-D[D[L,D[y,t]],t];
Lr=-3/kap (a[t]^2 b0'[t]+Nl[t] a[t] b0[t]^2)-Nl[t] a[t]^3 rho+3 r[t](a[t]-b0[t] X0[t])+a[t]^3 (LPsi0-Nl[t] eps);
Print["E4 N: ",Simplify[EL[Lr,Nl[t]]]];
rr=First[Solve[EL[Lr,b0[t]]==0,r[t]]];
EaR=EL[Lr,a[t]]/.{LPsi0->-f X0[t]+Nl[t] eps}/.rr/.{b0[t]->a[t]/X0[t],b0'[t]->D[a[t]/X0[t],t]}/.{Nl[t]->1};
fR=Simplify[f/.First[Solve[EaR==0,f]]];
gR=-fR;
Print["E4 g=-f = ",Together[gR],"; Rest g-(rho+(3-2X0')/(kap X0^2))/X0 = ",Simplify[gR-(rho+(3-2 X0'[t])/(kap X0[t]^2))/X0[t]]];
Fd=D[a[t]^3 rho+3 a[t]^3/(kap X0[t]^2),t]-gR D[a[t]^3 X0[t],t];
Print["E4 Rest d/dt Zwang + (X0'/X0) a^3 [rho-6H/(kap X0)+(9-2X0')/(kap X0^2)] = ",Simplify[Fd+X0'[t]/X0[t] a[t]^3 (rho-6 a'[t]/(a[t] kap X0[t])+(9-2 X0'[t])/(kap X0[t]^2))]];
Lk=-3/kap (a[t]^2 b0'[t]+Nl[t] a[t] b0[t]^2)-Nl[t] a[t]^3 rho+3 r[t](a[t]-b0[t] X0[t])-Nl[t] lam a[t]^3 Y2+a[t]^3 (LPsi0-Nl[t] eps);
rr=First[Solve[EL[Lk,b0[t]]==0,r[t]]];
EaK=EL[Lk,a[t]]/.{LPsi0->2 Nl[t] lam Y2-f X0[t]+Nl[t] eps}/.rr/.{b0[t]->a[t]/X0[t],b0'[t]->D[a[t]/X0[t],t]}/.{X0'[t]->Nl[t]}/.{Nl[t]->1};
gK=Expand[-(f/.First[Solve[EaK==0,f]])];
Print["E5 g=-f = ",gK];
Print["E5 Q=C (Y=X0): Koeffizient von C = g + 2 lam Y = ",Expand[(gK/.Y2->X0[t]^2)+2 lam X0[t]]];
Print["E5 Q=1 (Y=Nn X0/J): Koeffizient von C = ",Expand[gK/.Y2->(Nn X0[t]/Jv)^2]];

(* ================= W4: Wertepaare J, m bei t = 0,6 und 1 (NDSolve direkt in t, J = u^+Cu) ================= *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
M0=N[I S/Sqrt[15]]; cd={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1}/4.; Cm=DiagonalMatrix[cd];
KK=I(M0.Cm-Cm.M0); AA=I(M0.KK-KK.M0); BB=I(Cm.KK-KK.Cm);
mk[list_]:=Module[{u=ConstantArray[0.+0. I,{16,2}]},Do[u[[e[[1]],e[[2]]]]=e[[3]],{e,list}];u];
g0[a_,b_,th_,ph_]:=mk[{{a,1,1.},{b,2,Cos[th]+0. I},{9,2,Exp[I ph] Sin[th]}}];
starts=<|"S0"->mk[{{2,2,0.9991169467393916},{3,1,1.},{9,2,-0.014694919637062875-0.03936224174276691 I}}],
"S1"->mk[{{2,2,0.9962211661718603},{3,1,1.},{9,2,-0.03239796029702469-0.08058387084132415 I}}],
"S2"->mk[{{3,1,1.},{9,2,-0.07635629240316157-0.08246256453227271 I},{11,2,0.993664753355579}}],
"G0"->g0[3,2,1.2,0.7],"G1"->g0[5,13,1.3,2.1],"G2"->g0[7,15,1.1,4.0]|>;
Jf[v_]:=Re[Total[Conjugate[v](cd v),2]]; herm[A_,v_]:=Re[Total[Conjugate[v](A.v),2]];
gf["w1"][v_,t_]:=1/t^3; gf["w2"][v_,t_]:=0.5 Jf[v]^-0.5 t^-2.5; gf["whalf"][v_,t_]:=2 Jf[v]/t^4;
gf["wm1"][v_,t_]:=-1/(Jf[v]^2 t); gf["wmhalf"][v_,t_]:=-2/Jf[v]^3;
gf["Z"][v_,t_]:=Module[{J=Jf[v],Jd=herm[KK,v],A=herm[AA,v],B=herm[BB,v]},(2 A J t^2-Jd^2 t^2-2 J Jd t+3 J^2)/(J t^2 (3 J t-2 B))];
rhs[mem_][v_?(ArrayQ[#,2,NumericQ]&),t_?NumericQ]:=-I (M0.v+gf[mem][v,t] (cd v));
den[v_?(ArrayQ[#,2,NumericQ]&),t_?NumericQ]:=3 Jf[v] t-2 herm[BB,v];
jj[v_?(ArrayQ[#,2,NumericQ]&)]:=Jf[v];
run[nm_,mem_]:=Module[{u0=starts[nm],sol,end,y,t,ev},
 ev=If[mem==="Z",{WhenEvent[den[y[t],t]==0,"StopIntegration"],WhenEvent[jj[y[t]]<10^-8,"StopIntegration"]},{WhenEvent[jj[y[t]]<10^-8,"StopIntegration"]}];
 sol=Quiet[NDSolveValue[Join[{y'[t]==rhs[mem][y[t],t],y[1/2]==u0},ev],y,{t,1/2,1},PrecisionGoal->11,AccuracyGoal->13,MaxSteps->10^6,Method->"ExplicitRungeKutta"]];
 end=sol["Domain"][[1,2]];
 Do[If[tp<=end+10^-9,Module[{v=sol[tp],lab=If[tp==1,"1","06"]},Print[nm,"_",mem,"_J",lab," = ",NumberForm[Jf[v],13,ExponentFunction->(Null&)]];Print[nm,"_",mem,"_m",lab," = ",NumberForm[herm[M0,v],13,ExponentFunction->(Null&)]]]],{tp,{0.6,1.}}];
 If[end<1-10^-9,Print["# ",nm,"_",mem," endet bei t = ",end]]];
Do[run[nm,mem],{nm,{"S0","S1","S2"}},{mem,{"w1","w2","whalf","Z"}}];
Do[run[nm,mem],{nm,{"G0","G1","G2"}},{mem,{"w1","w2","whalf","Z","wm1","wmhalf"}}];

(* ================= W5 (nachträglich, ohne Kriterium): S1, S2 bei W(2), Integration endet genau bei t = 0,6 ================= *)
(* Anlass: in W4 weichen S1_w2_m06 und S2_w2_m06 über die Toleranz ab. S, M0, cd, mk, starts, Jf wie in W4 (hier nicht wiederholt). *)
rhsw2[v_?(ArrayQ[#,2,NumericQ]&),t_?NumericQ]:=-I (M0.v+0.5 Jf[v]^-0.5 t^-2.5 (cd v));
Do[Module[{y,t,v},v=NDSolveValue[{y'[t]==rhsw2[y[t],t],y[1/2]==starts[nm]},y[6/10],{t,1/2,6/10},PrecisionGoal->11,AccuracyGoal->13,MaxSteps->10^6,Method->"ExplicitRungeKutta"];
Print[nm,"_w2_J06_end = ",NumberForm[Jf[v],13,ExponentFunction->(Null&)]];Print[nm,"_w2_m06_end = ",NumberForm[Re[Total[Conjugate[v](M0.v),2]],13,ExponentFunction->(Null&)]]],{nm,{"S1","S2"}}]
