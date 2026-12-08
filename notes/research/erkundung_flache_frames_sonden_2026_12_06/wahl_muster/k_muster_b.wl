(* Wolfram-Gegenprobe Punkt 81: am Takt W_i (e0 -> Index i, Index-Basis des Sonden-Raums) ändert sich J exakt um tau_i (w0 - w_i)/4, w = Zeilengewicht. Symbolisch für allgemeines u (16 x 2, komplex). *)
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1}; Cm=DiagonalMatrix[tau/4];
u=Table[x[i,j]+I y[i,j],{i,16},{j,2}];
J[v_]:=Tr[ConjugateTranspose[v].Cm.v];
W[i_]:=ReplacePart[IdentityMatrix[16],{{i+1,1}->1,{1,i+1}->-1,{1,1}->0,{i+1,i+1}->0}];
w[i_]:=Total[Abs[u[[i+1]]]^2];
Print[Table[FullSimplify[ComplexExpand[J[W[i].u]-J[u]-tau[[i+1]](ComplexExpand[w[0]]-ComplexExpand[w[i]])/4]],{i,1,15}]];
