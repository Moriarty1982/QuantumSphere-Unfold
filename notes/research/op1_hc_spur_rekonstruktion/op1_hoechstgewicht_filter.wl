one[k_,m_]:=Module[{tu=Select[Tuples[Range[0,k],2m],Total[#]==k&],w=Join[{3,-3},Flatten[ConstantArray[{1,-1},m-1]]],q},q=tu.w; {m,k,Count[q,3k],Count[q,-3k],Max[Select[q,#<3k&]]}];
Print[Flatten[Table[one[k,m],{m,{2,4}},{k,1,3}],1]];
Print[FullSimplify[Integrate[Exp[I t d],{t,0,2 Pi}]/(2 Pi),Assumptions->Element[d,Integers]&&d!=0]];
Print[Integrate[1,{t,0,2 Pi}]/(2 Pi)];
