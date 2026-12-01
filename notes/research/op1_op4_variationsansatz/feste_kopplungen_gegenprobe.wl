If[DownValues[reducedHessian] === {},
  Get[FileNameJoin[{DirectoryName[$InputFileName], "maxwell_wellen_gegenprobe.wl"}]]];

ClearAll[k0, e, k1, bField, ub, zz, yy, d0, amp, ay, az, el, phase, x, ca, cb, cc];
target = beta^2;
sRef = electric^2-magnetic^2;
nRef = 2/clock;
ca = 9/200; cb = 1/4; cc = 157/50;
polyL[y_,s_,x_] := s/2+y/2+y^2/4-x^2/(5(1-x)^2)+g x+ca(y-1)(x-target)+cb(s-sRef)(x-target)+cc(x-target)^2/2;
planarX = ((k0 bField+e k1)/(k0 e+bField k1))^2;
lPlanar = polyL[k0^2-k1^2,e^2-bField^2,planarX];
planarVars = {k0,e,k1,bField};
atRef = Thread[planarVars->{clock,electric,boost,magnetic}];
hRef = Table[D[lPlanar,i,j],{i,planarVars},{j,planarVars}]/.atRef;
dx = (Table[D[planarX,i],{i,planarVars}]/.atRef)/(2 beta);
Print["Dw nach N und D: ", N[dx.LinearSolve[hRef,IdentityMatrix[4][[All,1;;2]]],16]];

wDir = (ub+zz)/(1+ub zz); xDir=wDir^2;
coefS = 1/2+cb(xDir-target); coefY = (1+yy)/2+ca(xDir-target);
electricDir = d0/(2 coefS(1-zz^2));
sDir = electricDir^2(1-zz^2);
coefT = g-2 xDir/(5 (1-xDir)^3)+ca(yy-1)+cb(sDir-sRef)+cc(xDir-target);
xz = 2 wDir(1-ub^2)/(1+ub zz)^2;
conditions = {2 coefY Sqrt[yy(1-ub^2)]-nRef, d0 electricDir zz-2 coefY yy ub,
  coefT xz-2 coefS electricDir^2 zz};
point = FindRoot[Evaluate[conditions/.d0->49/50],{ub,22/100},{zz,38/100},{yy,1},WorkingPrecision->44];
Print["D=0.98, w und maximaler Stationsrest: ", N[{wDir/.point,Max[Abs[conditions/.d0->49/50/.point]]},16]];

normal = {-1,0,-2}/Sqrt[5];
pol = {0,1,0};
transverse = ay pol+az Cross[normal,pol];
k0p = (Sqrt[yy/(1-ub^2)]/.point) + phase amp;
kv = {(ub Sqrt[yy/(1-ub^2)]/.point),0,0}+amp normal;
ev = {0,0,electricDir/.d0->49/50/.point}+phase transverse+el normal;
bv = {0,zz electricDir/.d0->49/50/.point,0}+Cross[normal,transverse];
projected = k0p ev+Cross[kv,bv];
y = k0p^2-kv.kv; s = ev.ev-bv.bv;
lWave = polyL[y,s,1-s y/(projected.projected-(kv.ev)^2)];
waveVars = {amp,ay,az,el};
full = Table[D[lWave,i,j],{i,waveVars},{j,waveVars}]/.Thread[waveVars->0];
reduced = full[[1;;3,1;;3]]-Outer[Times,full[[1;;3,4]],full[[4,1;;3]]]/full[[4,4]];
Print["D=0.98, q=(-1,0,-2), min M(1): ",N[Min[Eigenvalues[reduced/.phase->1]],16]];
Print["D=0.98, q=(-1,0,-2), schnelle Wurzel: ", N[phase/.FindRoot[Det[reduced]==0,{phase,101/100},WorkingPrecision->35],16]];

m[xx_] := 1+2ca(xx-target);
limitingT[xx_,y_] := g-2 xx/(5(1-xx)^3)+ca(y-1)-cb sRef+cc(xx-target);
Do[
  end = FindRoot[{(yy+m[x]) Sqrt[yy]-nRef,limitingT[x,yy]},{x,initial},{yy,1},WorkingPrecision->44];
  Print["Formale Grenzwurzel (x,w,Y): ", N[{x,Sqrt[x],yy}/.end,17]],{initial,{1/8,9/20}}];
Do[
  yAtX = yy /. FindRoot[(yy+m[initial]) Sqrt[yy]==nRef,{yy,1},WorkingPrecision->44];
  Print["Vorzeichenkontrolle T0 bei x=",initial,": ",N[limitingT[initial,yAtX],16]],{initial,{0,3/10}}];
