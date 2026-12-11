(* Gegenprobe zu k823 (H554) und k824 (H555), Wolfram Language, ein Lauf ueber den Wolfram-Dienst, 11.12.2026.
   Eigene Sedenion-Implementierung (Cayley-Dickson, exakt), Determinanten symbolisch, Jordan-Struktur an Punkten. *)
cj[x_]:=Join[{x[[1]]},-Rest[x]];
mul[x_,y_]:=If[Length[x]==1,x*y,Module[{h=Length[x]/2,a,b,c,d},a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];
  Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
e[i_]:=UnitVector[16,i+1];
Lm[a_]:=Transpose[Table[mul[a,e[j]],{j,0,15}]]; Rm[a_]:=Transpose[Table[mul[e[j],a],{j,0,15}]];
L8=Lm[e[8]]; R8=Rm[e[8]]; G=-L8/2-R8; id=IdentityMatrix[16];
m1[w_,kr_,k_,kp_,a_,b_]:=L8.(I w id+(k Lm[e[a]]+kp Lm[e[b]]+kr L8).G);
sy[x_]:=(x.G+G.x)/2;
m2[w_,kr_,k_,kp_,a_,b_]:=L8.(I w id+k sy[Lm[e[a]]]+kp sy[Lm[e[b]]]+kr sy[L8]);
d1=Factor[Det[m1[w,kr,k,kp,1,2]]]; d2=Factor[Det[m2[w,kr,k,kp,1,2]]];
d1b=Factor[Det[m1[w,kr,k,kp,3,7]]];
jor[m_]:={16-MatrixRank[m],16-MatrixRank[m.m]};
pts={{0,2,0},{0,0,2},{0,6/5,8/5},{2,2,2},{2,2,1},{2,0,0},{2,2,0}};
t1=Table[jor[m1[1,p[[1]],p[[2]],p[[3]],1,2]],{p,pts}]; t2=Table[jor[m2[1,p[[1]],p[[2]],p[[3]],1,2]],{p,pts}];
(* Teil a: Exponential-Mode *)
mexp=L8.(I w id+kl Lm[e[1]]+km Lm[e[2]]); ra=Simplify[mexp.mexp-(w^2-kl^2-km^2) id]//Flatten//Union;
(* H555 *)
ii={{0,1},{-1,0}}; jj={{1,0},{0,-1}}; kk=jj.ii; u[t_]:=Cos[t] jj+Sin[t] kk;
x=a u[t]-((b K+cc Kp)/2) ii; rx=Simplify[x.x-(a^2-(b K+cc Kp)^2/4) IdentityMatrix[2]]//Flatten//Union;
tau0=-2 ArcTan[3/Sqrt[2]]; c0=tau0/(2 Pi);
ll=Table[N[4+c0+s z,15],{z,1,2},{s,{1,-1}}];
mn=MinimalBy[Flatten[Table[{p,q,Abs[N[p (4+c0)+q,20]]},{p,1,50},{q,-400,400}],1],Last][[1]];
Print[{"detV1",d1,"detV1(e3,e7) gleich",Simplify[d1-d1b]===0,"detV2",d2,"Punkte",pts,"V1 {dim ker M, dim ker M^2}",t1,"V2",t2,
  "Rest Teil a",ra,"Rest X^2",rx,"cos tau0",FullSimplify[Cos[tau0]],"Lichtlinie k=4",ll,"Scan-Minimum z=1",mn}]
