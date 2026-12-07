(* Erkundung Coleman-Bounce, Gegenprobe (Wolfram MCP): Kern-Paar euklidisch und Monotonie von <H> unter e^(-H τ) (2x2 allgemein). *)
h={{0,-I},{I,0}}/Sqrt[15];
v[t_]:=MatrixExp[-h t].{1,0};
share=FullSimplify[Abs[v[t][[2]]]/Sqrt[Abs[v[t][[1]]]^2+Abs[v[t][[2]]]^2],t>0];
Print["Anteil e8 euklidisch: ",share];
Print["Werte t=1,2,4,8,16: ",N[share/.t->{1,2,4,8,16},6]];
Print["Grenzwert: ",Limit[share,t->Infinity]];
hm={{a,b+I c},{b-I c,d}}; uu={x1+I y1,x2+I y2};
ee[t_]:=Module[{w=MatrixExp[-hm t].uu},ComplexExpand[Conjugate[w].hm.w]/ComplexExpand[Conjugate[w].w]];
dE=D[ee[t],t]/.t->0;
nn=ComplexExpand[Conjugate[uu].uu];
var=ComplexExpand[Conjugate[uu].hm.hm.uu]/nn-(ComplexExpand[Conjugate[uu].hm.uu]/nn)^2;
Print["d<H>/dτ + 2 Var = ",Simplify[ComplexExpand[dE+2 var]]];
Print["Λ t² am de-Sitter-Augenblick: ",3 (2/3*1/2)^2];
