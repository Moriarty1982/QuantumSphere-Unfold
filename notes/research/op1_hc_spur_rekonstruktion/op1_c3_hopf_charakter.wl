hc[k_,q_]:=If[k<0,0,Count[Total[#[[1;;2]]]-Total[#[[3;;4]]]& /@ Select[Tuples[Range[0,k],4],Total[#]==k&],q]];
rank[k_,q_]:=hc[k,q]-hc[k-2,q];
Print[Table[{k,rank[k,0],rank[k,1]+rank[k,-1],Boole[k==1] 2},{k,1,7}]];
le={{0,-1,0,0},{1,0,0,0},{0,0,0,-1},{0,0,1,0}};
re={{0,-1,0,0},{1,0,0,0},{0,0,0,1},{0,0,-1,0}};
Print[{le[[1;;2,1;;2]],re[[1;;2,1;;2]],le.re-re.le}];
