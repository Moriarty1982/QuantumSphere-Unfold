(* k925b: unabhängige Wolfram-Gegenprobe zu H650 (eigene Umsetzung, nicht aus dem Python abgeschrieben).
   Gelaufen über den zustandslosen Wolfram-Evaluator mit 60-s-Grenze je Aufruf: Block 1 (symbolisch) in einem Aufruf,
   Block 2 (numerisch) in Stücken von 2 bis 4 Läufen je Aufruf mit demselben Code (nur die Liste der Läufe verschieden).
   Die Schleife in der letzten Zeile fasst diese Aufrufe zusammen und wurde so nicht am Stück ausgeführt.
   Numerik: Maschinengenauigkeit, NDSolve ExplicitRungeKutta, PrecisionGoal 11, AccuracyGoal 13 (keine erhöhte
   WorkingPrecision), Integrationsende genau am Abfragepunkt (kein Interpolieren). *)

(* ===== Block 1: Teil a und Kanalformeln, symbolisch (n = 3 Moden, u 3x2; uc = u konjugiert, unabhängig variiert) ===== *)
(* Teil A: symbolisch, n=3 Moden, u 3x2; uc = u konjugiert, unabhängig variiert *)
n=3;
d={d1[t],d2[t],d3[t]};
H={{d[[1]],x12[t]+I y12[t],x13[t]+I y13[t]},{x12[t]-I y12[t],d[[2]],x23[t]+I y23[t]},{x13[t]-I y13[t],x23[t]-I y23[t],d[[3]]}};
hv={d1[t],d2[t],d3[t],x12[t],y12[t],x13[t],y13[t],x23[t],y23[t]};
herm[s_]:=Table[Which[i==j,Subscript[s,i,i],i<j,Subscript[s,i,j]+I Subscript[s,j,i],True,Subscript[s,j,i]-I Subscript[s,i,j]],{i,n},{j,n}];
M=herm[mm]; La=herm[ll]; Cm=DiagonalMatrix[{c1,c2,c3}];
P=Table[p[i,k][t],{i,n},{k,2}]; Pc=Table[pc[i,k][t],{i,n},{k,2}];
U=Table[w[i,k][t],{i,n},{k,2}]; Uc=Table[wc[i,k][t],{i,n},{k,2}];
X0=Total[Pc (Cm.P),2];
kin=I/2 Total[Pc D[P,t]-D[Pc,t] P,2];
lag=-3/kap (a[t]^2 D[b0[t],t]+nn[t] a[t] b0[t]^2)-nn[t] a[t]^3 rv+a[t]^3 (kin-nn[t] Total[Pc ((M+gam H).P),2])-nn[t] a[t]^3 lam Tr[(H-La).(H-La)]+q[t] (nn[t]-D[X0,t])+3 r[t] (a[t]-b0[t] X0);
EL[y_]:=D[lag,y]-D[D[lag,D[y,t]],t];
subU=Flatten[Table[With[{ii=i,kk=k},{p[ii,kk]->Function[s,a[s]^(-3/2) w[ii,kk][s]],pc[ii,kk]->Function[s,a[s]^(-3/2) wc[ii,kk][s]]}],{i,n},{k,2}]];
su[e_]:=e/.subU;
sol=First[Solve[Thread[(su[EL[#]]&/@hv)==0],hv]];
Hs=H/.sol; rho=U.Transpose[Uc]; G=Transpose[Uc].U;
Print["A1 Rest H-(Lambda-gam rho/(2 lam a^3)) = ",Union[Flatten[Simplify[Hs-(La-gam rho/(2 lam a[t]^3))]]]];
psi=Table[su[EL[pc[i,k][t]]]/.sol,{i,n},{k,2}];
Print["A2 Reste Psi-Gleichung = ",Union[Flatten[Simplify[PowerExpand[psi-a[t]^(3/2) (I D[U,t]-nn[t] (M+gam (La-gam rho/(2 lam a[t]^3))).U+(D[q[t],t]-3 r[t] b0[t])/a[t]^3 Cm.U)]]]]];
Print["A2 Rest gam H u - (gam Lambda u - gam^2/(2 lam a^3) u (u+u)) = ",Union[Flatten[Simplify[gam Hs.U-(gam La.U-gam^2/(2 lam a[t]^3) U.G)]]]];
Print["A3 Rest Tr rho^2 - Tr (u+u)^2 = ",Expand[Tr[rho.rho]-Tr[G.G]]];
Hu=M+gam (La-gam rho/(2 lam ar^3))+cg Cm;
udh=-I Hu.U; uch=Transpose[I Transpose[Uc].Hu];
rhod=udh.Transpose[Uc]+U.Transpose[uch];
Print["A3 Rest d/dt Tr rho^2 = ",Simplify[Expand[2 Tr[rho.rhod]]]];
Print["A3 Rest d/dt u+u = ",Union[Flatten[Simplify[Expand[Transpose[uch].U+Transpose[Uc].udh]]]]];
udot[fv_]:=Module[{hh=nn[t] (M+gam Hs)-fv Cm,v,vc},v=-I hh.U;vc=Transpose[I Transpose[Uc].hh];
 Flatten[Table[{D[w[i,k][t],t]->v[[i,k]],D[wc[i,k][t],t]->vc[[i,k]]},{i,n},{k,2}]]];
ea=su[EL[a[t]]]/.sol;
ea=ea/.r[t]->2 a[t] (D[a[t],t]-nn[t] b0[t])/(kap zz[t]);
ea=ea/.{Derivative[1][b0][t]->D[a[t]/zz[t],t],b0[t]->a[t]/zz[t]};
ea=ea/.Derivative[1][zz][t]->nn[t];
ea=Expand[ea/.udot[ff]];
Print["A4 Zahl der Loesungen f, Grad in ff: ",Exponent[ea,ff]];
f0=-Coefficient[ea,ff,0]/Coefficient[ea,ff,1];
ju=Total[Uc (Cm.U),2];
res=-f0/nn[t]-(rv/zz[t]+1/(kap zz[t]^3)+gam^2 Tr[rho.rho] zz[t]/(4 lam ju^2));
res1=res/.a[t]->aa;
res1=res1/.aa->(jj/zz[t])^(1/3);
res1=res1/.wc[1,1][t]->(jj-(ju-c1 w[1,1][t] wc[1,1][t]))/(c1 w[1,1][t]);
Print["A4 Rest g - (rv/X + 1/(kap X^3) + gam^2 Tr rho^2 X/(4 lam J^2)) auf J=a^3 X = ",Simplify[Together[res1],Assumptions->{jj>0,zz[t]>0}]];
Print["A4 mit Tr rho^2=(tr u+u)^2/2: Koeffizient von X/J^2 = ",gam^2 (tru^2/2)/(4 lam)];
lh=-(gam hh pk+lam ar^3 (hh-Lk)^2);
hs=First[Solve[D[lh,hh]==0,hh]];
Print["C1 h_k = ",Together[hh/.hs],"; ausintegriert Rest = ",Simplify[(lh/.hs)-(-gam Lk pk+gam^2 pk^2/(4 lam ar^3))]];
kanal[norm2_,pc_,pm_]:={cc norm2 tv/(2 jj^2)-cc tv/jj pc,1-cc tv/jj pm};
Print["C2 {name, C-Koeffizient ohne 1/t^3, M-Koeffizient}: ",InputForm[{{"C",Sequence@@Simplify[kanal[jj^2/T,jj/T,0]]},{"M",Sequence@@Simplify[kanal[mm^2/TM,0,mm/TM]]},{"1C",Sequence@@Simplify[kanal[4/nn+jj^2/T,jj/T,0]]},{"CM",Sequence@@Simplify[kanal[jj^2/T+mm^2/TM,jj/T,mm/TM]]}}]];

(* ===== Block 2: numerisch, n = 16, 5 Starts, c = 1, 0.1, -1 ===== *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
cd={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1}/4.;
(* Startwerte aus k925_daten.json, Einträge {Zeile, Spalte, Wert}; alle übrigen null *)
starts=<|"P0"->{{4,1,1.0+0.0 I},{9,2,-0.2198736752063926-0.07584930644504748 I},{13,2,0.9725751640171771+0.0 I}},"P1"->{{9,2,-0.211577054503187-0.08972859642905902 I},{10,1,1.0+0.0 I},{11,2,0.9732337483824872+0.0 I}},"P2"->{{6,1,1.0+0.0 I},{9,2,-0.2100742624864171-0.08701161812721757 I},{12,2,0.9738058238435788+0.0 I}},"P3"->{{9,2,-0.2109761970167459-0.08069819364920446 I},{10,1,1.0+0.0 I},{15,2,0.9741544260711988+0.0 I}},"P4"->{{9,2,-0.20477473598226-0.09224235232097087 I},{10,1,1.0+0.0 I},{12,2,0.9744530034545994+0.0 I}}|>;
M0=Developer`ToPackedArray[N[I S/Sqrt[15]]];cdm=Developer`ToPackedArray[N[Table[{x,x},{x,cd}]]];
rhsC=With[{M=M0,cc=cdm},Compile[{{u,_Complex,2},{t,_Real},{c,_Real}},Module[{Cu=cc u,J,G},J=Re[Total[Flatten[Conjugate[u] Cu]]];G=ConjugateTranspose[u].u;-I (M.u-(c t/J) (u.G)+(1/t^3+(c/2) Re[Total[Flatten[G Transpose[G]]]] t/J^2) Cu)]]];
rhs[c_][u_?(ArrayQ[#,2,NumericQ]&),t_?NumericQ]:=rhsC[u,t,c];
mk[l_]:=Module[{u=ConstantArray[0.+0. I,{16,2}]},Do[u[[e[[1]],e[[2]]]]=e[[3]],{e,l}];u];
jf[u_]:=Re[Total[Conjugate[u](cdm u),2]];
run[name_,c_,tag_]:=Module[{u=mk[starts[name]],t0=1/2,y,t},
 Do[u=NDSolveValue[{y'[t]==rhs[c][y[t],t],y[N[t0]]==u},y[N[q[[1]]]],{t,N[t0],N[q[[1]]]},Method->"ExplicitRungeKutta",PrecisionGoal->11,AccuracyGoal->13,MaxSteps->10^7];t0=q[[1]];
 Print[name,"_",tag,"_J",q[[2]]," = ",NumberForm[jf[u],13,ExponentFunction->(Null&)]],{q,{{6/10,"06"},{1,"1"},{2,"2"}}}]];
Do[run[p[[1]],p[[2]],p[[3]]],{p,Flatten[Table[{n,c[[1]],c[[2]]},{n,Keys[starts]},{c,{{1.,"c1"},{0.1,"c01"},{-1.,"cm1"}}}],1]}];
