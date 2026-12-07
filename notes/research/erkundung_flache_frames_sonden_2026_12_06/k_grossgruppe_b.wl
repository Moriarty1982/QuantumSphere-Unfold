(* Punkt 55, Gegenprobe: Gruppe aller 30 Vierteldrehungen als Permutationsgruppe auf 32 Punkten (+e_j, -e_j) *)
conj[x_]:=If[Length[x]==1,x,Join[{x[[1]]},-Rest[x]]];
cd[x_,y_]:=Module[{h=Length[x]/2,a,b,c,d},If[Length[x]==1,x*y,a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];Join[cd[a,c]-cd[conj[d],b],cd[d,a]+cd[b,conj[c]]]]];
e[k_]:=UnitVector[16,k+1];
tab=Table[cd[e[i],e[j]],{i,0,15},{j,0,15}];
toPerm[img_]:=PermutationCycles[Join[Table[With[{v=img[j],q=First@FirstPosition[img[j],x_/;x!=0]-1},If[v[[q+1]]>0,q+1,q+17]],{j,0,15}],Table[With[{v=img[j],q=First@FirstPosition[img[j],x_/;x!=0]-1},If[v[[q+1]]>0,q+17,q+1]],{j,0,15}]]];
Lp[a_]:=toPerm[tab[[a+1,#+1]]&]; Rp[a_]:=toPerm[tab[[#+1,a+1]]&];
G=PermutationGroup[Join[Table[Lp[a],{a,1,15}],Table[Rp[a],{a,1,15}]]];
Print["Ordnung: ",GroupOrder[G]," = 2^",Log2[GroupOrder[G]]];
k=11; Wk=toPerm[Which[#==0,e[k],#==k,-e[0],True,e[#]]&];
Print["W_11 in der Gruppe: ",GroupElementQ[G,Wk]];
(* alle Wurzeln von H_S: notwendig Verschiebung j -> j xor k, Vorzeichen gleich auf Paaren (j, j xor k), entgegengesetzt auf (0, k): 2^8 Kandidaten *)
res=Table[Module[{HS,pairs,cands},
 HS=toPerm[If[MemberQ[{0,k},#],-e[#],e[#]]&];
 pairs=Select[Table[{j,BitXor[j,k]},{j,1,15}],#[[1]]<#[[2]]&&#[[1]]!=k&&#[[2]]!=k&];
 cands=Flatten[Table[Module[{s=ConstantArray[1,16]},s[[1]]=s0;s[[k+1]]=-s0;Do[s[[pairs[[i,1]]+1]]=sg[[i]];s[[pairs[[i,2]]+1]]=sg[[i]],{i,Length[pairs]}];toPerm[s[[BitXor[#,k]+1]] e[BitXor[#,k]]&]],{s0,{1,-1}},{sg,Tuples[{1,-1},Length[pairs]]}],1];
 {k,Length[cands],Count[cands,c_/;PermutationProduct[c,c]==HS],Count[cands,c_/;GroupElementQ[G,c]],GroupElementQ[G,HS]}],{k,{9,10,11,12,13,14,15}}];
Print["{k, Kandidaten, Quadrat = H_S, in der Gruppe, H_S in der Gruppe}: ",res];
