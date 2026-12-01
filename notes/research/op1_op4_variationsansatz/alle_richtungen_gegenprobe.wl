If[DownValues[reducedHessian] === {},
  Get[FileNameJoin[{DirectoryName[$InputFileName], "maxwell_wellen_gegenprobe.wl"}]]];

ClearAll[t0, tx, ty, tz, ex, ey, ez, bx, by, bz];
vars = {t0,tx,ty,tz,ex,ey,ez,bx,by,bz};
kv = {tx,ty,tz}; ev = {ex,ey,ez}; bv = {bx,by,bz};
y = t0^2-kv.kv;
inv = ev.ev-bv.bv;
proj = t0 ev+Cross[kv,bv];
x = 1-inv y/(proj.proj-(kv.ev)^2);
dx = x-beta^2;
lag = inv/2+y/2+y^2/4-x^2/(5(1-x)^2)+g x +
  9/200 (y-1) dx + 1/4 (inv-(electric^2-magnetic^2)) dx + 157/100 dx^2;
atPoint = Thread[vars->{clock,boost,0,0,0,0,electric,0,magnetic,0}];
hessianFull = Table[D[lag,i,j],{i,vars},{j,vars}] /. atPoint;
statics = {2,3,4,8,9,10};
restriction = {2,3,4,9,10};
times = {1,5,6,7};
Print["Gradientrest der sechs raeumlichen Komponenten: ", Chop[(Table[D[lag,i],{i,vars}] /. atPoint)[[statics]],10^-40]];
Print["Rotationsrest im statischen Block: ", Chop[hessianFull[[statics,statics]].{0,boost,0,-magnetic,0,0},10^-40]];
Print["Zeit-/E-Block, Eigenwerte: ", N[Sort[Eigenvalues[hessianFull[[times,times]]]],14]];
Print["Negativer statischer Block ohne Bx, Eigenwerte: ", N[Sort[Eigenvalues[-hessianFull[[restriction,restriction]]]],14]];
Print["Betrag des Hintergrundboosts: ", N[speed,14]];
