(* k742b (H511) Gegenprobe, Wolfram Language: (N) e1,e2,e4, delta = Pi/12 exakt. K0: K_c (k512-Reihenfolge Kk[[1]]=Y12, Kk[[2]]=Y02, Kk[[3]]=Y01) loest X_aX_b = l exp(6 delta 2G) X_c, l=+1.
   K1: Familienpunkte (q_c wie K_c, theta_c -> theta_c + (e1,e2,-e1-e2)) loesen E1 ebenfalls; theta-Summe veraendert: nicht. (Ausgefuehrt mit mcp__Wolfram__WolframLanguageEvaluator; Warnung 'Global symbols undefined' ist harmlos.) *)
conj[x_]:=Join[{x[[1]]},-Rest[x]];
cd[x_,y_]:=If[Length[x]==1,x*y,With[{h=Length[x]/2},Module[{a=x[[;;h]],b=x[[h+1;;]],c=y[[;;h]],d=y[[h+1;;]]},Join[cd[a,c]-cd[conj[d],b],cd[d,a]+cd[b,conj[c]]]]]];
e[i_]:=UnitVector[16,i+1];
u[th_,q_]:=Join[Cos[th] q[[;;8]],Sin[th] q[[;;8]]];
del=Pi/12; trip={e[1],e[2],e[4]};
Ub=Table[u[2 Pi k/3-del,trip[[k+1]]],{k,0,2}];
Lm[x_]:=Transpose[Table[cd[x,e[i]],{i,0,15}]]; Rm[x_]:=Transpose[Table[cd[e[i],x],{i,0,15}]];
Gm=-Lm[e[8]]/2-Rm[e[8]];
Rr=FullSimplify[MatrixExp[6 del 2 Gm]];
Yf[a_,b_]:=(cd[Ub[[a+1]],Ub[[b+1]]]-cd[Ub[[b+1]],Ub[[a+1]]])/2;
Kk={Yf[1,2],Yf[0,2],Yf[0,1]};
cyc={{0,1,2},{1,2,0},{2,0,1}};
eq[X_,l_]:=Map[cd[X[[#[[1]]+1]],X[[#[[2]]+1]]]-l Rr.X[[#[[3]]+1]]&,cyc];
Print["K0: Rr.Rr^T-1: ",FullSimplify[Rr.Transpose[Rr]-IdentityMatrix[16]]//Flatten//Union];
Print["K0: Rest E1 X=K_c, l=+1: ",FullSimplify[eq[Kk,1]]//Flatten//Union];
Print["K0: Norm Rest l=-1: ",Map[Simplify[Norm[#]]&,FullSimplify[eq[Kk,-1]]]];
thK={Pi/6,5Pi/6,Pi/2};
qs=Table[Cos[thK[[c]]] Kk[[c,;;8]]+Sin[thK[[c]]] Kk[[c,9;;]],{c,3}];
Print["K_c = u(theta_c,q_c)? Rest: ",Table[FullSimplify[Kk[[c]]-u[thK[[c]],qs[[c]]]],{c,3}]//Flatten//Union];
Print["|q_c| ",Simplify[Norm/@qs],"; Gram: ",Simplify[Table[qs[[i]].qs[[j]],{i,3},{j,3}]],"; <q_a q_b,q_c>: ",Map[Simplify[cd[PadRight[qs[[#[[1]]+1]],16],PadRight[qs[[#[[2]]+1]],16]][[;;8]].qs[[#[[3]]+1]]]&,cyc],"; Summe theta Grad: ",Total[thK]/Degree//Simplify];
fam[e1_,e2_]:=Table[u[thK[[c]]+{e1,e2,-e1-e2}[[c]],qs[[c]]],{c,3}];
Do[Print["Familienpunkt eps=",ep,": max|Rest| (l=+1) = ",N[Max[Abs[Flatten[eq[fam[ep[[1]],ep[[2]]],1]]]],5]],{ep,{{0.3,0.},{0.3,-0.7},{1.1,0.4}}}];
Module[{X=fam[0.3,0.]},X[[1]]=u[thK[[1]]+0.5,qs[[1]]];Print["Summe theta +0.2: max|Rest| = ",N[Max[Abs[Flatten[eq[X,1]]]],5]]];
