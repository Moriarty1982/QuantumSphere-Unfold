(* H513 / k744b: Gegenprobe in Wolfram Language für den ersten Treffer der Klasse B' (Ziehung 23) und die Kontrolle mit entkoppeltem Kern. Indizes 1-basiert. *)
Tm={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
M=N[I Tm/Sqrt[15]]; Cp=DiagonalMatrix[tau]/4;
jets[u_,t_]:=Module[{H=M+Cp/t^3,Hd=-3 Cp/t^4,ud,udd},ud=-I H.u;udd=-I (Hd.u+H.ud);
  {Re@Tr[ConjugateTranspose[u].Cp.u],2 Re[Tr[ConjugateTranspose[u].Cp.ud]],2 Re[Tr[ConjugateTranspose[ud].Cp.ud]]+2 Re[Tr[ConjugateTranspose[u].Cp.udd]]}];
al=0.31503020006654675; th=0.37445433062594163; psi=2.13121750215973; phi=4.42046632179149;
u0=ConstantArray[0.+0.I,{16,2}]; u0[[3,1]]=Cos[al]; u0[[9,1]]=Exp[I psi] Sin[al]; u0[[2,2]]=Cos[th]; u0[[1,2]]=Exp[I phi] Sin[th];
{J,Jd,Jdd}=jets[u0,1/2]; Hh=(Jd/J-2)/3; acc=(Jdd/J-(Jd/J)^2+4)/3+Hh^2;
Print["H513 Treffer 23: J,J',J'' = ",{J,Jd,Jdd},"; H = ",Hh,", a''/a = ",acc," (Python: 0.00944495, 0.03286377, 0.11148643)"];
NDSolve[{U'[t]==-I (M+Cp/t^3).U[t],U[1/2]==u0,WhenEvent[Re[Tr[ConjugateTranspose[U[t]].Cp.U[t]]]<0,{tz=t,"StopIntegration"}]},U,{t,1/2,8},PrecisionGoal->10,AccuracyGoal->12];
Print["H513 Treffer 23: t0 = ",N[tz,8]," (Python: 1.921244)"];
M0=M; M0[[{1,9},All]]=0; M0[[All,{1,9}]]=0; M=M0; {J0,Jd0,Jdd0}=jets[u0,1/2]; H0=(Jd0/J0-2)/3; acc0=(Jdd0/J0-(Jd0/J0)^2+4)/3+H0^2;
Print["Kern entkoppelt (T0): H = ",H0,", a''/a = ",acc0," (Kriterium verlangt beide > 0)"];
