(* H647 / k922b: Wolfram-Gegenprobe zu k922 (WolframLanguageEvaluator, Wolfram 15.0.1; zustandslos, je Aufruf hoechstens 60 s). *)
(* Die Bloecke wurden in einzelnen Aufrufen ausgefuehrt, jeweils mit wiederholten Definitionen; diese Datei fasst sie zusammen. *)
(* M0 = I S/Sqrt[15], C = diag(c4)/4; Startvektoren S0, S1, S2 (Saat 647) aus k922_out.txt. *)

(* ---- W1: symbolisch ---- *)
f[q_,t_]:=t0^(1+q) t^(-q); a[t_]:=(lam J[t]/f[q,t])^(1/3);
r1=FullSimplify[D[a[t],t]/a[t]-(J'[t]/J[t]+q/t)/3, Assumptions->{t>0,t0>0,lam>0,J[t]>0,Element[q,Reals]}];
r2=FullSimplify[((lam J0/f[3,t])^(1/3)/.lam->t0^4/J0)-t, Assumptions->{t>0,t0>0,J0>0}];
r3=FullSimplify[1/a[t]^3 - f[q,t]/(lam J[t]), Assumptions->{t>0,t0>0,lam>0,J[t]>0,Element[q,Reals]}];
Print["Rest H - (J'/J + q/t)/3 = ",r1]; Print["Rest a(t) - t fuer J = J0, q = 3, lambda = t0^4/J0: ",r2]; Print["Rest 1/a^3 - f/(lambda J) = ",r3];

Clear[f,a,J];
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
c4={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
starts[wp_]:=Module[{mk},mk[a_,b_,c_]:=Module[{u=ConstantArray[0,{16,2}]},u[[2,2]]=a;u[[3,1]]=1;u[[9,2]]=b+c I;N[u,wp]];
 {mk[99270132666708166*10^-17,-6007009087713127*10^-17,-10457370709422742*10^-17],mk[9908046761269983*10^-16,-72898830792709174*10^-18,-11398181536512694*10^-17],mk[99164651236613122*10^-17,-77810872800040495*10^-18,-10287206902840167*10^-17]}];

(* ---- W2: q = 1 und q = 3 mit WorkingPrecision 20; dsigma = (1+g) dt, s = ln J selbst integriert. q = 1 bis t = 64 (je Start ein Aufruf), q = 3 bis t = 16 ---- *)
sig[i_,q_,tend_,tps_]:=Module[{wp=20,M0,cd,comm,h,u0,J0,lam,rhs,sol,f,end,xa,xb,m,at},
 M0=N[I S/Sqrt[15],wp];cd=N[c4/4,wp];comm=M0.DiagonalMatrix[cd]-DiagonalMatrix[cd].M0;h=N[1/2,wp];
 u0=starts[wp][[i+1]];J0=Re[Total[Conjugate[u0] (cd u0),2]];lam=N[1/16,wp]/J0;
 rhs[v_?VectorQ]:=Module[{u=Partition[v[[1;;32]],2],t=Re[v[[33]]],s=Re[v[[34]]],lf,lw,p,om,jd},
  lf=(1+q) Log[h]-q Log[t];lw=Log[lam]+s-lf;
  If[lw>0,om=Exp[-lw]/(1+Exp[-lw]);p=1-om,p=Exp[lw]/(1+Exp[lw]);om=1-p];
  jd=Re[I Total[Conjugate[u] (comm.u),2]];
  Join[Flatten[-I (om (cd u)+p (M0.u))],{p,jd Exp[Log[lam]-lf] om}]];
 sol=NDSolve[{y'[x]==rhs[y[x]],y[0]==Join[Flatten[u0],{h,Log[J0]}],WhenEvent[Re[y[x][[33]]]>tend,"StopIntegration"]},y,{x,0,10^7},
  WorkingPrecision->wp,AccuracyGoal->11,PrecisionGoal->11,MaxSteps->10^7,MaxStepSize->1/2];
 f=y/.sol[[1]];end=f["Domain"][[1,2]];
 Do[If[tp==tend,xb=end,xa=0;xb=end;Do[m=(xa+xb)/2;If[Re[f[m][[33]]]<tp,xa=m,xb=m],{62}]];at=Re[f[xb][[34]]];
  Print["S",i,"_q",q,"_J",tp," = ",CForm[N[Exp[at]]]];Print["S",i,"_q",q,"_A",tp," = ",CForm[N[lam Exp[at]/(h^(1+q) tp^(-q))]]],{tp,tps}]];
Do[sig[i,1,64,{1,4,16,64}],{i,0,2}]; Do[sig[i,3,16,{1,4,16}],{i,0,2}];

(* ---- W3: q = -1 direkt in t; wp = 20 bis t = 16 mit t_E; t = 64 nur mit MachinePrecision ---- *)
qm1[i_,wp_,tend_,tps_,te_]:=Module[{M0,cd,comm,h,u0,J0,lam,rhs,sol,f,u,J,hh,ta,xa,xb,m},
 M0=N[I S/Sqrt[15],wp];cd=N[c4/4,wp];comm=M0.DiagonalMatrix[cd]-DiagonalMatrix[cd].M0;h=N[1/2,wp];
 u0=starts[wp][[i+1]];J0=Re[Total[Conjugate[u0] (cd u0),2]];lam=N[1/16,wp]/J0;
 rhs[t_?NumericQ,v_?VectorQ]:=Module[{w=Partition[v,2],j},j=Re[Total[Conjugate[w] (cd w),2]];Flatten[-I (M0.w+(t/(lam j)) (cd w))]];
 sol=NDSolve[{y'[t]==rhs[t,y[t]],y[h]==Flatten[u0]},y,{t,1/2,tend},WorkingPrecision->wp,
  AccuracyGoal->If[wp===MachinePrecision,13,11],PrecisionGoal->If[wp===MachinePrecision,12,11],MaxSteps->10^7];
 f=y/.sol[[1]];
 Do[u=Partition[f[tp],2];J=Re[Total[Conjugate[u] (cd u),2]];Print["S",i,"_qm1_J",tp," = ",CForm[N[J]]];Print["S",i,"_qm1_A",tp," = ",CForm[N[lam J/tp]]],{tp,tps}];
 If[te,hh[t_]:=Module[{v=Partition[f[t],2]},Re[I Total[Conjugate[v] (comm.v),2]]-Re[Total[Conjugate[v] (cd v),2]]/t];
  ta=h;While[hh[ta+1/100]>0,ta+=1/100];xa=ta;xb=ta+1/100;Do[m=(xa+xb)/2;If[hh[m]>0,xa=m,xb=m],{45}];Print["S",i,"_qm1_tE = ",CForm[N[xb]]]]];
Do[qm1[i,20,16,{1,4,16},True],{i,0,2}]; Do[qm1[i,MachinePrecision,64,{64},False],{i,0,2}];

(* ---- W4: q = 3 bis t = 64 war im 60-s-Fenster des Werkzeugs nicht machbar (siehe k922b_out.txt) ---- *)
