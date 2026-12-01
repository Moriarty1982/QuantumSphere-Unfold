If[DownValues[reducedHessian] === {},
  Get[FileNameJoin[{DirectoryName[$InputFileName], "maxwell_wellen_gegenprobe.wl"}]]];

ClearAll[phase, potential, dy, ds, dx, m0, m1, m2, plus, minus];
susceptibilities = {9/200,1/4,157/50};
potential = susceptibilities[[1]] dy dx + susceptibilities[[2]] ds dx + susceptibilities[[3]] dx^2/2;
Print["Rest der ersten Ableitungen am Hintergrund: ", Table[D[potential,t],{t,{dy,ds,dx}}] /. {dy->0,ds->0,dx->0}];

Do[
  m0 = reducedHessian[axis,0,0,susceptibilities];
  plus = reducedHessian[axis,1,0,susceptibilities];
  minus = reducedHessian[axis,-1,0,susceptibilities];
  m1 = (plus-minus)/2; m2 = (plus+minus)/2-m0;
  symbol = m0 + phase m1 + phase^2 m2;
  poly = Chop[Expand[Det[symbol]],10^-40];
  roots = phase /. NSolve[poly==0,phase,WorkingPrecision->35];
  Print["Achse ",axis, ", Wurzeln ",N[Sort[Chop[roots,10^-25]],13]];
  If[axis == 2,
    clockSchur = symbol[[1,1]]-symbol[[1,2;;3]].Inverse[symbol[[2;;3,2;;3]]].symbol[[2;;3,1]];
    Print["y-Rotationsrest: ", Chop[m0.{boost,0,-magnetic},10^-40]];
    inertia = SeriesCoefficient[clockSchur,{phase,0,2}];
    Print["y, M_eff und 1/M_eff: ",N[{inertia,1/inertia},15]]],
  {axis,1,3}];
