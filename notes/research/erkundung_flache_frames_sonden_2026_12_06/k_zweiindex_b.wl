(* Punkt 53, Gegenprobe: Zwei-Index-Kreise, Untergruppen, -1-Menge des gemischten Umlaufs *)
conj[x_]:=If[Length[x]==1,x,Join[{x[[1]]},-Rest[x]]];
cd[x_,y_]:=Module[{h=Length[x]/2,a,b,c,d},If[Length[x]==1,x*y,a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];Join[cd[a,c]-cd[conj[d],b],cd[d,a]+cd[b,conj[c]]]]];
e[k_]:=UnitVector[16,k+1];
tab=Table[cd[e[i],e[j]],{i,0,15},{j,0,15}];
Lm[k_]:=Transpose[tab[[k+1]]]; Rm[k_]:=Transpose[tab[[All,k+1]]];
diags=Flatten[Table[{i,j,s},{i,1,15},{j,i+1,15},{s,{1,-1}}],2];
prod[{i_,j_,s_},{k_,l_,t_}]:=tab[[i+1,k+1]]+t tab[[i+1,l+1]]+s tab[[j+1,k+1]]+s t tab[[j+1,l+1]];
zd=Select[diags,Function[x,AnyTrue[diags,prod[x,#]==ConstantArray[0,16]&]]];
ass=DeleteDuplicates[zd[[All,1;;2]]];
norm[c_]:=Module[{r=RotateLeft[c,First[FirstPosition[c,Min[c]]]-1]},If[r[[2]]>r[[4]],Join[{r[[1]]},Reverse[Rest[r]]],r]];
cyc=norm/@(FindCycle[Graph[UndirectedEdge@@@ass],{4},All][[All,All,1]]);
ks[c_]:=Table[BitXor[c[[i]],c[[Mod[i,4]+1]]],{i,4}];
two=Select[cyc,Length[Union[ks[#]]]==2&];
Print["Zwei-Index-Kreise: ",Length[two],", Untergruppen: ",Length[Union[Table[Union[{0,ks[c][[1]],ks[c][[2]],BitXor@@ks[c][[1;;2]]}],{c,two}]]]];
holo[c_,sd_]:=Module[{H=IdentityMatrix[16]},Do[H=If[sd[[i]]=="L",Lm,Rm][BitXor[c[[i]],c[[Mod[i,4]+1]]]].H,{i,4}];H];
test[sd_]:=Module[{odd=First[Flatten[Position[sd,If[Count[sd,"L"]==3,"R","L"]]]]},Count[Table[Module[{k=ks[c],kf,m,x,M},kf=k[[odd]];m=BitXor[k[[1]],k[[2]]];x=If[MemberQ[{1,4},odd],0,m];M=Flatten[Position[Diagonal[holo[c,sd]],-1]]-1;Sort[M]==Sort[{x,BitXor[x,kf]}]],{c,two}],True]];
Do[Print[StringJoin[sd],": -1 genau auf {x, x+k_f}: ",test[sd]," von 42"],{sd,{{"L","L","L","R"},{"L","L","R","L"},{"L","R","L","L"},{"R","L","L","L"},{"R","R","L","R"}}}];
Print["All-L: H = -1 auf allen 16: ",Count[Table[holo[c,{"L","L","L","L"}]==-IdentityMatrix[16],{c,two}],True]," von 42"];
