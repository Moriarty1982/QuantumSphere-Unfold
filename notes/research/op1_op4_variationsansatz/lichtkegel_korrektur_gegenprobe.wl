If[DownValues[reducedHessian] === {},
  Get[FileNameJoin[{DirectoryName[$InputFileName], "maxwell_wellen_gegenprobe.wl"}]]];

ClearAll[amplitude, phase, scale, inv, projected, probeX, trialL];
eTrial = {amplitude,0,electric+zValue amplitude};
bTrial = {0,magnetic+amplitude,0};
kTrial = {boost,0,0};
inv = eTrial.eTrial-bTrial.bTrial;
projected = clock eTrial+Cross[kTrial,bTrial];
probeX = 1-inv/(projected.projected-(kTrial.eTrial)^2);
trialL = inv/2-probeX^2/(5(1-probeX)^2)+g probeX;
Print["z-Lichtkegel, lineare Variation von S und E.B: ", N[D[{inv,eTrial.bTrial},amplitude] /. amplitude->0,15]];
Print["z-Lichtkegel, Testwert und delta x: ", N[{D[trialL,{amplitude,2}], D[probeX,amplitude]} /. amplitude->0,15]];

Do[
  base = Det[reducedHessian[1,phase,0]];
  update = Det[reducedHessian[1,phase,1]];
  crossing = -base/(update-base);
  Print["x-Ausbreitung, c=",phase, ", Null bei a=", N[crossing,15]];
  value = Det[reducedHessian[1,phase,crossing]];
  Print["Determinantenrest: ", Chop[value,10^-36]],
  {phase,{0,-1}}];
Print["Eigenwerte von M(0) bei a=1.3: ", N[Sort[Eigenvalues[reducedHessian[1,0,13/10]]],15]];
Print["Eigenwerte von M(-1) bei a=1.3: ", N[Sort[Eigenvalues[reducedHessian[1,-1,13/10]]],15]];

base = reducedHessian[1,0,13/10];
plus = reducedHessian[1,1,13/10]; minus = reducedHessian[1,-1,13/10];
poly = Det[base+scale (plus-minus)/2+scale^2 ((plus+minus)/2-base)];
Print["Wurzeln bei a=1.3: ", N[Sort[scale /. NSolve[poly==0,scale,WorkingPrecision->35]],13]];
