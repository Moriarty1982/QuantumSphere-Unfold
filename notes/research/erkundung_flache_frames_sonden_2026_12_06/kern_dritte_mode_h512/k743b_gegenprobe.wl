(* H512 / k743b: unabhängige Gegenprobe in Wolfram Language. Original-Anfangsableitungen exakt, T/Sqrt[15] als Vierteldrehung, ein Treffer der Klasse O (Ziehung 161). *)
Tm={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
Tn=Tm/Sqrt[15]; Print["(T/Sqrt15)^2 == -1: ", Tn.Tn == -IdentityMatrix[16]];
jets[M_,C_,u_,t_]:=Module[{H=M+C/t^3,Hd=-3 C/t^4,ud,udd},ud=-I H.u;udd=-I (Hd.u+H.ud);
  Simplify[{Tr[ConjugateTranspose[u].C.u],2 Re[Tr[ConjugateTranspose[u].C.ud]],2 Re[Tr[ConjugateTranspose[ud].C.ud]]+2 Re[Tr[ConjugateTranspose[u].C.udd]]}]];
C3=DiagonalMatrix[{1,-1,0}]/4; M3=ArrayFlatten[{{PauliMatrix[2],0},{0,{{0}}}}];
u3=Transpose[{{2,-1+I,0}/Sqrt[6],{0,0,1}}];
Print["Original (J,J',J'')(1/2) exakt: ", jets[M3,C3,u3,1/2]];
Cp=DiagonalMatrix[tau]/4; M=I Tn; A=3; B=2; K=1; chi=0.7264204509355425; phi=2.4123243989146883; (* 1-basiert: Python-Indizes 2,1,0 *)
u0=ConstantArray[0,{16,2}]; u0[[A,1]]=Cos[chi]; u0[[B,1]]=Exp[I phi] Sin[chi]; u0[[K,2]]=1;
{J,Jd,Jdd}=N[jets[M,Cp,u0,1/2]]; Hh=(Jd/J-2)/3; acc=(Jdd/J-(Jd/J)^2+4)/3+Hh^2;
Print["Treffer 161: J, J', J'' = ", {J,Jd,Jdd}, "; H = ", Hh, ", a''/a = ", acc];
sol=NDSolve[{U'[t]==-I (N[M]+Cp/t^3).U[t],U[1/2]==u0,WhenEvent[Re[Tr[ConjugateTranspose[U[t]].Cp.U[t]]]<0,{tz=t,"StopIntegration"}]},U,{t,1/2,8},PrecisionGoal->10,AccuracyGoal->12];
Print["Treffer 161: erste Nullstelle von J (NDSolve): t0 = ", N[tz,8], " (Python k743: 2.05362)"];
solo=NDSolve[{V'[t]==-I (N[M3]+C3/t^3).V[t],V[1/2]==N[u3],WhenEvent[Re[Tr[ConjugateTranspose[V[t]].C3.V[t]]]<0,{to=t,"StopIntegration"}]},V,{t,1/2,8},PrecisionGoal->10,AccuracyGoal->12];
Print["Original: t0 = ", N[to,8], " (Python k743: 1.9470)"];
