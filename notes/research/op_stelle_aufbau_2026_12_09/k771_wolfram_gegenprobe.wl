Print[$Version];
grid=N[Subdivide[1/10000,5/2,5000]];
epsList=N[{1/2,2/3,3/4,1,5/4,3/2,2,Log[2],2 Log[2],Log[3],Log[4],Sqrt[2],Sqrt[3],Pi/2,5/3}];
bare[x_,v_]:=If[v==1,{Cosh[2x],1.},{Cosh[2x],1.,Sqrt[2 Sinh[2x]]}];
mat[b_,e_]:=If[Length[b]==2,{{b[[1]]^2,e},{e,1.}},{{b[[1]]^2,e,e},{e,1.,0.},{e,0.,b[[3]]^2}}];
modes[b_,e_]:=Module[{z=Eigenvalues[mat[b,e]]},If[Min[z]< -10^-10,Indeterminate,Sqrt[Clip[z,{0,Infinity}]]]];
eng[b_,e_]:=(Total[modes[b,e]]-Total[b])/2;
ext[f_]:=Select[Range[2,Length[f]-1], TrueQ[(f[[#]]-f[[#-1]]) (f[[#+1]]-f[[#]])<0]&];
mins[f_]:=Select[ext[f],f[[#]]<f[[#-1]]&];
eng[b_,e_]:=With[{w=modes[b,e]},If[ListQ[w],(Total[w]-Total[b])/2,Indeterminate]];
Print["k771 {extrema, min adjacent slope, stable pairs} ",Table[Module[{bs=bare[#,v]& /@ grid},With[{fs=Table[eng[#,e]& /@ bs,{e,10.^Subdivide[-3.,1.3,59]}]},With[{ds=Cases[Flatten[Differences /@ fs],_Real]/(grid[[2]]-grid[[1]])},{Total[Length[ext[#]]& /@ fs],Min[ds],Length[ds]}]]],{v,2}]];

