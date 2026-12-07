(* Punkt 52, Gegenprobe: Seitenmuster L/R auf den 210 Assessor-Vierer-Kreisen; Start = kleinster Knoten, Richtung wie in Python *)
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
holo[c_,sd_]:=Module[{H=IdentityMatrix[16]},Do[H=If[sd[[i]]=="L",Lm,Rm][BitXor[c[[i]],c[[Mod[i,4]+1]]]].H,{i,4}];H];
ana[sd_]:=Module[{r=Table[Diagonal[holo[c,sd]][[c+1]],{c,cyc}]},{Count[r,v_/;Min[v]>0],Count[r,v_/;Abs[Total[v]]==4],Count[r,v_/;v[[1]]>0]}];
Print["Kreise: ",Length[cyc],", alle mit Start = kleinster Knoten (untere Haelfte): ",And@@Table[c[[1]]<8,{c,cyc}]];
Do[Print[StringJoin[sd],": {ganze Bahn +1, H konstant, Start zurueck} = ",ana[sd]],{sd,{{"L","L","L","L"},{"L","L","L","R"},{"L","R","L","R"},{"L","R","R","L"},{"L","L","R","R"}}}]
