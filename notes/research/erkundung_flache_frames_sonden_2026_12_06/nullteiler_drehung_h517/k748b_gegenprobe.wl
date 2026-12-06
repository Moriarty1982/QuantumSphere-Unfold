(* H517 Gegenprobe: Sedenion-Produkt unabhaengig per Cayley-Dickson, Assessor-Graph, Umlaeufe mit linken Vierteldrehungen *)
conj[x_]:=If[Length[x]==1,x,Join[{x[[1]]},-Rest[x]]];
cd[x_,y_]:=Module[{h=Length[x]/2,a,b,c,d},If[Length[x]==1,x*y,a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];Join[cd[a,c]-cd[conj[d],b],cd[d,a]+cd[b,conj[c]]]]];
e[k_]:=UnitVector[16,k+1];
tab=Table[cd[e[i],e[j]],{i,0,15},{j,0,15}];
Lm[k_]:=Transpose[tab[[k+1]]];
Print["L(e_k)^2=-1: ",And@@Table[Lm[k].Lm[k]==-IdentityMatrix[16],{k,1,15}]];
diags=Flatten[Table[{i,j,s},{i,1,15},{j,i+1,15},{s,{1,-1}}],2];
prod[{i_,j_,s_},{k_,l_,t_}]:=tab[[i+1,k+1]]+t tab[[i+1,l+1]]+s tab[[j+1,k+1]]+s t tab[[j+1,l+1]];
zd=Select[diags,Function[x,AnyTrue[diags,prod[x,#]==ConstantArray[0,16]&]]];
ass=DeleteDuplicates[zd[[All,1;;2]]];
Print["Nullteiler-Diagonalen ",Length[zd],", Assessoren ",Length[ass]];
g=Graph[UndirectedEdge@@@ass];
Print["bipartit: ",BipartiteGraphQ[g],", Dreiecke: ",Length[FindCycle[g,{3},All]]];
cyc=FindCycle[g,{4},All]; Print["Vierer-Kreise: ",Length[cyc]];
holo[c_]:=Module[{H=IdentityMatrix[16],n=Length[c]},Do[H=Lm[BitXor[c[[i]],c[[Mod[i,n]+1]]]].H,{i,n}];H];
res=Table[Module[{c=cy[[All,1]],H},H=holo[c];{Diagonal[H][[c[[1]]+1]]>0,Count[Diagonal[H][[c+1]],x_/;x>0],DiagonalMatrixQ[H],Count[Diagonal[H],x_/;x>0]}],{cy,cyc}];
Print["H diagonal fuer alle: ",And@@res[[All,3]],"; Anzahl Kreis-Sonden mit +1: ",Tally[res[[All,2]]],"; +1 auf 16 Richtungen: ",Tally[res[[All,4]]]];
