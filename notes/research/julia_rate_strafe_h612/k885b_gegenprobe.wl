(* k885b: Wolfram-Gegenprobe zu H612 *)
h[x_]:=1/(x^2-1);
s=Series[h[h[h[w]]],{w,0,8}];
Print["W1 Reihe h^3: ",Normal[s]];
F[z_,g_]:=1/Conjugate[z^2+(-1+I g)];
cyc[g_]:=Module[{z=0.1+0.1I,sol,z0,orb},Do[z=F[z,g],{3000}];
 sol=FindRoot[{Re[F[F[F[x+I y,g],g],g]]-x==0,Im[F[F[F[x+I y,g],g],g]]-y==0},{{x,Re[z]},{y,Im[z]}},WorkingPrecision->40];
 z0=(x+I y)/.sol; orb=NestList[F[#,g]&,z0,2];
 {orb,Times@@(2Abs[#]/Abs[#^2+(-1+I g)]^2&/@orb)}];
Do[{o,m}=cyc[SetPrecision[g,40]];Print["W2 gamma=",g," |mu|=",N[m,15]," |mu|^(1/3)=",N[m^(1/3),12]],{g,{0.237533,0.127384,0.274067}}];
Print["W3 Resultante(y^2, x^2-y^2) in y: ",Resultant[y^2,x^2-y^2,y]];
