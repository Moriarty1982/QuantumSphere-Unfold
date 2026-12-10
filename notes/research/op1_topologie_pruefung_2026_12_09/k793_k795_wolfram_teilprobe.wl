Print[$Version];
c=-ArcTan[3/Sqrt[2]]/Pi; depth=Log[3]/2;
lo=54907/100000; hi=27489/50000;
cn=N[c,100]; dn=N[depth,100];
ints[k_,f_]:=Range[Ceiling[lo (k+cn)/f],Floor[hi (k+cn)/f]];
ring=Flatten[Table[({k,#}& /@ ints[k,1]),{k,2000}],1];
reps[w_]:=Cases[Table[With[{z=Ceiling[dn q]}, {2 w q/z,q,z,z/q}],{q,100}],{_Integer,_,_,_}];
joint=Flatten[Table[({k,#,reps[#]}& /@ ints[k,2]),{k,2000}],1];
joint=Select[joint,Last[#]=!={}&];
Print["ring first two and count: ",{Take[ring,2],Length[ring]}];
Print["joint first two: ",Take[joint,2]];
Print["k75 absent: ",FreeQ[joint,{75,_,_}]];
Print["beta and near miss: ",N[{2/(4+c),lo-32/(59+2c)},30]];
Print["identity: ", FullSimplify[w /. First[Solve[K r/(k+c)==2w/(k+c),w]]]];
Print["K=41 bound: ", N[1/(24/41-depth),30]];
Print["full and half loop: ",Table[{Exp[I (Pi+2Pi z)],Exp[I (Pi+2Pi z)/2],Abs[(I+Exp[I (Pi+2Pi z)/2])/2]^2},{z,1,2}]];

