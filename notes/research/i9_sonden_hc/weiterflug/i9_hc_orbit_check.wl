(* Optional exact Wolfram Language check from the project root. *)
lines = Import["notes/research/erkundung_flache_frames_sonden_2026_12_06/kern_dritte_mode_h512/k743b_gegenprobe.wl", "Lines"];
raw[name_] := ToExpression[First@StringSplit[Last@StringSplit[First@Select[lines, StringStartsQ[#,name<>"="]&],"="],";"]];
tm=raw["Tm"]; dd=DiagonalMatrix[raw["tau"]]; id=IdentityMatrix[16];
k=id[[All,{1,9}]]; b=id[[BitXor[#,8]+1& /@ Range[0,15]]].(2 k.Transpose[k]-id);
orth[m_] := Transpose[Select[RowReduce[Transpose[m]],Total[Abs[#]]>0&]];
cl[m_] := FixedPoint[orth[Join[#,tm.#,dd.#,b.#,2]]&,orth[m]];
proj[m_] := m.Inverse[Transpose[m].m].Transpose[m];
q=id-proj[cl[k]];
wall[j_] := With[{u=id[[2]]+j id[[3]],v=id[[10]]+j id[[11]]},3 q.Transpose[{u-v,-u-v}]/4];
x=wall[1]; z=wall[-1];
Print["Tagged cross blocks: ", Table[Transpose[x].((id+j b)/2).z,{j,{1,-1}}]];
Do[p1=proj[cl[x[[All,{j}]]]];p2=proj[cl[z[[All,{j}]]]];
Print["Ranks and 1/5 check: ", {MatrixRank[p1],MatrixRank[p2],5 p1.p2.p1==p1}],{j,2}];
