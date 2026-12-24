(* H646 / k921b: Wolfram-Gegenprobe zu k921, ausgefuehrt ueber WolframLanguageEvaluator (zustandslos, zwei Bloecke). *)
(* Unabhaengig von Python: M0 = I S/Sqrt[15] und C aus den ganzzahligen Listen, NDSolve direkt in t (nicht in theta). *)
(* Startwerte der fuenf Laeufe (3 aus S, 2 aus U_a, Saat 646) aus k921_out.txt uebernommen. *)

(* ---- Block W1: symbolisch, m' + g J' = 0 aus der ODE, hermitesche 3x3, u 3x2 ---- *)
herm[d_,a_,b_]:=Table[Which[i==j,d[i],i<j,a[i,j]+I b[i,j],True,a[j,i]-I b[j,i]],{i,3},{j,3}];
m0=herm[p,q,r]; cc=herm[s,v,w]; uu=Array[x,{3,2}]; ud=Transpose[Array[y,{3,2}]];
h=m0+g cc; du=-I h.uu; dud=I ud.h;
mp=Tr[dud.m0.uu+ud.m0.du]; jp=Tr[dud.cc.uu+ud.cc.du];
Print["Rest m' + g J' = ",Expand[mp+g jp]];
Print["m' nicht identisch null: ",Expand[mp]=!=0]

(* ---- Block W2: numerisch, bis t = 8 ---- *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
c4={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
Print["S antisymmetrisch: ",S==-Transpose[S]];
M0=N[I S/Sqrt[15]]; cd=N[c4/4]; comm=M0.DiagonalMatrix[cd]-DiagonalMatrix[cd].M0;
JJ[u_]:=Re[Total[Conjugate[u] (cd u),2]]; mm[u_]:=Re[Total[Conjugate[u] (M0.u),2]]; jd[u_]:=Re[I Total[Conjugate[u] (comm.u),2]];
mk[e_]:=Module[{u=ConstantArray[0.+0. I,{16,2}]},Scan[(u[[#[[1]],#[[2]]]]=#[[3]])&,e];u];
run[name_,u0_]:=Module[{J0,lam,m0,rhs,irhs,sol,us,qs,ts,Js,mins,tm,minq,L,R},
 J0=JJ[u0];lam=0.5^4/J0;m0=mm[u0];
 rhs[t_?NumericQ,u_?MatrixQ]:=-I (M0.u+(t/(lam JJ[u])) (cd u));
 irhs[t_?NumericQ,u_?MatrixQ]:=(mm[u]-m0)/t^2;
 sol=NDSolve[{u'[t]==rhs[t,u[t]],qq'[t]==irhs[t,u[t]],u[0.5]==u0,qq[0.5]==0.},{u,qq},{t,0.5,8.},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},AccuracyGoal->13,PrecisionGoal->12,MaxSteps->10^6][[1]];
 us=u/.sol; qs=qq/.sol;
 ts=Range[0.5,8.,0.005]; Js=JJ[us[#]]&/@ts;
 mins=Table[If[Js[[k]]<Js[[k-1]]&&Js[[k]]<=Js[[k+1]], Module[{a=ts[[k-1]],b=ts[[k+1]],c},Do[c=(a+b)/2;If[jd[us[c]]<0,a=c,b=c],{40}];JJ[us[a]]],Nothing],{k,2,Length[ts]-1}];
 minq=Min[Append[mins,JJ[us[8.]]]]/J0;
 L=Log[JJ[us[8.]]/J0]; R=-lam ((mm[us[8.]]-m0)/8+qs[8.]);
 Print[name,"_J0 = ",CForm[J0]];
 Do[Print[name,"_J",t," = ",CForm[JJ[us[N[t]]]]];Print[name,"_m",t," = ",CForm[mm[us[N[t]]]]],{t,{1,2,4,8}}];
 Print[name,"_minq8 = ",CForm[minq]];Print[name,"_L8 = ",CForm[L]];Print[name,"_R8 = ",CForm[R]];
 Print[name,"_Rest = ",CForm[Abs[L-R]]];
 Print[name,"_Normdrift = ",CForm[Abs[Total[Abs[us[8.]]^2,2]-Total[Abs[u0]^2,2]]]];];
run["S0",mk[{{2,2,0.99527798420279956},{3,1,1},{9,2,-0.049998872031917649-0.083197637927695134 I}}]];
run["S1",mk[{{3,1,1},{9,2,-0.20067858349229536-0.098377266598983298 I},{12,2,0.97470509362783075}}]];
run["S2",mk[{{3,1,1},{9,2,-0.15277156738885384-0.096070422085106369 I},{12,2,0.98358086713698456}}]];
run["A0",mk[{{2,2,0.97308807124454899},{3,1,1},{9,2,-0.17642699454180336+0.14823333362813548 I}}]];
run["A1",mk[{{2,2,0.99987295323367342},{3,1,1},{9,2,-0.0089146447874039175+0.01321387528648183 I}}]];
