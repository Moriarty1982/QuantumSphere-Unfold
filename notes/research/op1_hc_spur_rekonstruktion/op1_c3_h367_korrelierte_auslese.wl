cj[x_List]:=If[Length[x]==1,x,Join[cj[Take[x,Length[x]/2]],-Drop[x,Length[x]/2]]];
mul[x_List,y_List]:=If[Length[x]==1,x y,Module[{h=Length[x]/2,a,b,c,d},a=Take[x,h];b=Drop[x,h];c=Take[y,h];d=Drop[y,h];Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
left[x_List]:=Transpose[Table[mul[x,UnitVector[Length[x],i]],{i,Length[x]}]];
n=16;
g=left /@ Table[UnitVector[n,j],{j,2,4}];
co=IdentityMatrix[n][[All,{1,9}]];
ranges=(#.co)& /@ g;

wm=(ranges[[1]]-I ranges[[2]])/Sqrt[2];
wp=(ranges[[1]]+I ranges[[2]])/Sqrt[2];
z=ranges[[3]];
ey=IdentityMatrix[n]-wp.ConjugateTranspose[wp];
en=IdentityMatrix[n]-wm.ConjugateTranspose[wm];
Print[Table[ConjugateTranspose[a].b==If[a===b,IdentityMatrix[2],ConstantArray[0,{2,2}]],{a,{wp,wm,z}},{b,{wp,wm,z}}]];
Print[Table[MatrixRank[e.#]& /@ {wp,wm,z},{e,{ey,en}}]];
Print[Table[{k,k(k+2),If[k==3,k^2,k(k+2)],If[k==1,3,0]},{k,{1,3,5,7}}]];
area[k_,s_]:=If[k==3,Sqrt[(9+6s)/3],Sqrt[k(k+2)/3]];
zCount[lam_?NumericQ,s_]:=Sum[2^(1-lam area[k,s]),{k,1,160}];
Print[Table[N[{s,lam/.FindRoot[zCount[lam,s]==1,{lam,19/10},WorkingPrecision->24]},16],{s,{0,1/2,1}}]];
