Print[$Version];
v=m2 h^2/2+g x h^2/2+l h^4/4;
eff=Factor[v/.h->Sqrt[-(m2+g x)/l]];
Print["effective potential: ",eff];
Print["coefficients: ",CoefficientList[Expand[eff],x]];
Print["rapidity derivative: ",FullSimplify[D[eff/.x->Sech[2t],t]]];
Print["width times energy factor: ",FullSimplify[Sech[2t] Cosh[2t]]];
Print["polynomial degree obstruction: ",Exponent[Expand[z^4+a z^2+1],z]];
