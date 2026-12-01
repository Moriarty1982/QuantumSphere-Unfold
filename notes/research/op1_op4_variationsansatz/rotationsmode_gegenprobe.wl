If[DownValues[reducedHessian] === {},
  Get[FileNameJoin[{DirectoryName[$InputFileName], "maxwell_wellen_gegenprobe.wl"}]]];

ClearAll[phase, ellQ, ySymbol, zSymbol, correctedY, correctedZ, clockSchur, series, mEff];
symbol[axis_, phase_] := Module[{base, plus, minus},
  base = reducedHessian[axis,0];
  plus = reducedHessian[axis,1];
  minus = reducedHessian[axis,-1];
  base + phase (plus-minus)/2 + phase^2 ((plus+minus)/2-base)];
ySymbol = symbol[2,phase];
zSymbol = symbol[3,phase];
rankOne = DiagonalMatrix[{1,0,0}];
correctedY = ySymbol - ellQ^2 (1+boost^2 phase^2)^2 rankOne;
correctedZ = zSymbol - ellQ^2 (1+boost^2 phase^2)^2 rankOne;
clockSchur = correctedY[[1,1]] - correctedY[[1,2;;3]].Inverse[correctedY[[2;;3,2;;3]]].correctedY[[2;;3,1]];
series = Table[SeriesCoefficient[clockSchur,{phase,0,j}],{j,0,2}];
mEff = series[[3]] /. ellQ -> 0;
Print["Rest des statischen Koeffizienten plus ellQ^2: ", Chop[series[[1]]+ellQ^2,10^-36]];
Print["Linearer Koeffizient: ", Chop[series[[2]],10^-36]];
Print["M_eff und 1/M_eff: ", N[{mEff,1/mEff},15]];
Do[
  soft = phase /. FindRoot[(clockSchur /. ellQ -> size)==0,
    {phase,size/Sqrt[mEff]},WorkingPrecision->36];
  fast = phase /. FindRoot[Det[correctedZ /. ellQ -> size]==0,
    {phase,166/100},WorkingPrecision->36];
  Print["ell*q, c_soft, c_soft^2/(ell*q)^2, c_fast_z: ", N[{size,soft,(soft/size)^2,fast},13]],
  {size,{1/100,3/100,1/10}}];
