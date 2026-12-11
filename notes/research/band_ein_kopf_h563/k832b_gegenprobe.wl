(* k832b - Wolfram-Gegenprobe zu k832 (H563), Teile a1-a4, a5, b, d. Bloecke einzeln ausgefuehrt; Warnung Symbol::undefined2 harmlos. *)
tau0=-2 ArcTan[3/Sqrt[2]]; c=tau0/(2Pi);
Print["a1 ", FullSimplify[Cos[tau0]]];
Print["c ", N[c,25], " 4+c ", N[4+c,25]];
dist[x_]:=Abs[x-Round[x]];
Print["a3 max ", Max[Table[Abs[dist[m(k+s c)]-dist[m c]],{k,1,9},{s,{1,-1}},{m,1,40}]//Flatten//N]];
cf=ContinuedFraction[N[4+c,60],10]; Print["cf ",cf];
Print["conv ", Table[{Numerator[#],Denominator[#]}&@FromContinuedFraction[Take[cf,i]],{i,1,10}]];
Z=N[4+c,40];
ret=Select[Table[{n,Round[n/Z],Abs[n-Round[n/Z] Z]},{n,1,400}],#[[2]]>=1&&#[[3]]<0.1&];
Print["Rueckkehr ", Length[ret]]; Print[Map[{#[[1]],#[[2]],Mod[#[[2]],4],N[#[[3]],6]}&,ret]];
pts=Sort[Table[Mod[n,Z],{n,0,99}]]; gaps=Append[Differences[pts],Z-Last[pts]+First[pts]];
Print["gaps distinct ", Length[DeleteDuplicates[gaps,Abs[#1-#2]<10^-25&]], " ", N[DeleteDuplicates[gaps,Abs[#1-#2]<10^-25&],8]];
Do[ vals=Table[{k,s,dist[4 Pi(k+s c)/a]},{k,1,9},{s,{1,-1}}]//Flatten[#,1]&;
 Print[a," min ",N[Min[vals[[All,3]]],6]," at ",Length[Select[vals,Abs[#[[3]]-Min[vals[[All,3]]]]<10^-20&]]," Punkte; (4,+1): ",N[dist[4 Pi(4+c)/a],6]],
 {a,{Pi,Pi/2,2Pi,1,Log[3]/2}}];
Print["a* ", Table[{n,N[4 Pi Z/n,8]},{n,8,32}]];
