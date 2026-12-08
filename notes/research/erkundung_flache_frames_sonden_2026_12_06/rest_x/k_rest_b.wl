(* Gegenprobe Punkt 88: Mittel von X_1 (Spalte 1, reines S-Modell) über die Drehwinkel alpha, s; exakt. *)
S={{0, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1}, {1, 0, 1, 1, -1, -1, -1, 1, 1, -1, 1, 1, -1, -1, -1, 1}, {1, -1, 0, -1, -1, 1, -1, 1, -1, 1, 1, 1, 1, -1, 1, -1}, {1, -1, 1, 0, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, 1, 1}, {1, 1, 1, -1, 0, -1, 1, 1, -1, -1, -1, 1, 1, 1, -1, -1}, {1, 1, -1, 1, 1, 0, -1, 1, -1, -1, 1, -1, -1, 1, 1, -1}, {1, 1, 1, 1, -1, 1, 0, -1, -1, -1, -1, -1, 1, -1, 1, 1}, {1, -1, -1, 1, -1, -1, 1, 0, -1, 1, 1, -1, 1, 1, -1, 1}, {1, -1, 1, 1, 1, 1, 1, 1, 0, 1, -1, -1, -1, -1, -1, -1}, {1, 1, -1, -1, 1, 1, 1, -1, -1, 0, 1, 1, -1, -1, -1, 1}, {1, -1, -1, 1, 1, -1, 1, -1, 1, -1, 0, 1, 1, -1, 1, -1}, {1, -1, -1, -1, -1, 1, 1, 1, 1, -1, -1, 0, -1, 1, 1, 1}, {1, 1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, 0, 1, -1, -1}, {1, 1, 1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, 0, 1, -1}, {1, 1, -1, -1, 1, -1, -1, 1, 1, 1, -1, -1, 1, -1, 0, 1}, {1, -1, 1, -1, 1, 1, -1, -1, 1, -1, 1, -1, 1, 1, -1, 0}};
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
A=S/Sqrt[15]; Cm=DiagonalMatrix[tau]/4; Cb=(Cm-A.Cm.A)/2;
av[N_]:=(N+Transpose[A].N.A)/2;
Wm[b_]:=Module[{w=IdentityMatrix[16]},w[[1,1]]=0;w[[b,b]]=0;w[[1,b]]=-1;w[[b,1]]=1;w];
X1mean[a_,b_]:=Module[{Pi=ConstantArray[0,{16,16}],K,N,W=Wm[b]},Pi[[1,1]]=1;Pi[[b,b]]=1;
  K=Pi.Cb.(IdentityMatrix[16]-Pi);K=2(K+Transpose[K]);N=av[Transpose[W].K.W];N=av[Transpose[W].N.W];Simplify[N[[a,a]]]];
(* Probe: R(x) = cos x + sin x A; Mittel über x von R^T N R = (N + A^T N A)/2 *)
Print["Mittel-Regel exakt: ",Simplify[Integrate[Transpose[Cos[x] IdentityMatrix[16]+Sin[x] A].DiagonalMatrix[Range[16]].(Cos[x] IdentityMatrix[16]+Sin[x] A),{x,0,2Pi}]/(2Pi)-av[DiagonalMatrix[Range[16]]]]==ConstantArray[0,{16,16}]];
up=Flatten[Position[tau,1]]; lo=Flatten[Position[tau,-1]];
orb[a_,b_]:=If[S[[a,b]]<0,"S=-1",If[BitXor[a-1,b-1]==8,"CD","S=+1"]];
res=Table[{orb[a,b],X1mean[a,b]},{a,up},{b,lo}];
Print["Mittel X1 je Bahn: ",Union[Flatten[res,1]]];
