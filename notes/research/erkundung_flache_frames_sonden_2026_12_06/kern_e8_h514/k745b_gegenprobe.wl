(* H514 / k745b: Gegenprobe in Wolfram Language. Vorzeichenmuster der Kern-Zeilen und erster e8-Treffer der Klasse B (Saat 514, Ziehung 30). Indizes 1-basiert (e0 = 1, e8 = 9). *)
Tm={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
M=N[I Tm/Sqrt[15]]; Cp=DiagonalMatrix[tau]/4;
Print["Zeile e8 (ohne Kern) = tau: ", Delete[Tm[[9]],{{1},{9}}]==Delete[tau,{{1},{9}}], "; Zeile e0 gleichförmig: ", Union[Delete[Tm[[1]],{{1},{9}}]]];
jets[u_,t_]:=Module[{H=M+Cp/t^3,Hd=-3 Cp/t^4,ud,udd},ud=-I H.u;udd=-I (Hd.u+H.ud);
  {Re@Tr[ConjugateTranspose[u].Cp.u],2 Re[Tr[ConjugateTranspose[u].Cp.ud]],2 Re[Tr[ConjugateTranspose[ud].Cp.ud]]+2 Re[Tr[ConjugateTranspose[u].Cp.udd]]}];
th=0.12745813274522302; phi=3.887759315530031;
u0=ConstantArray[0.+0.I,{16,2}]; u0[[3,1]]=1; u0[[2,2]]=Cos[th]; u0[[9,2]]=Exp[I phi] Sin[th];
{J,Jd,Jdd}=jets[u0,1/2]; Hh=(Jd/J-2)/3; acc=(Jdd/J-(Jd/J)^2+4)/3+Hh^2;
Print["H514 e8-Treffer 30: J,J',J'' = ",{J,Jd,Jdd},"; H = ",Hh,", a''/a = ",acc," (Python: 0.00403945, 0.01195225, 0.01965341)"];
NDSolve[{U'[t]==-I (M+Cp/t^3).U[t],U[1/2]==u0,WhenEvent[Re[Tr[ConjugateTranspose[U[t]].Cp.U[t]]]<0,{tz=t,"StopIntegration"}]},U,{t,1/2,8},PrecisionGoal->10,AccuracyGoal->12];
Print["H514 e8-Treffer 30: t0 = ",N[tz,8]," (Python: 2.378512)"];
