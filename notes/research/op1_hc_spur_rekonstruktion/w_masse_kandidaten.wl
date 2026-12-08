mz=911880/10000; mw=803625/10000; sw=77/10000; sz=20/10000;
mass[g_]:=mz g/Sqrt[1+g^2];
rows={{"Historisch",1.8636622498890613},{"Register",1.8646997646093726},{"Erstes Paar",1.857905507965522},{"Differenz q=1/2",1.86522208921686},{"Differenz q=1",1.85932365667570},{"Halbwertszeit",1.86164098121986},{"Reelle Phase",1.8741207109469},{"Registerdrehung",1.8811329440546},{"Voll",1.76614878329560}};
spec=rows[[3;;8,2]];
rows=Append[rows,{"Mittelwert der sechs spektralen Varianten",Mean[spec]}];
Scan[Function[row,With[{g=row[[2]]},Print[InputForm[N[{row[[1]],g, Sqrt[(g-1)/(g+1)],mass[g],1000(mass[g]-mw),(mass[g]-mw)/Sqrt[sw^2+(sz g/Sqrt[1+g^2])^2],(g-1)/(g+1)},10]]]]],rows];
Print[N[Simplify[mz/(1+g^2)^(3/2)]/.g->rows[[2,2]],10]];
Print[N[mw/Sqrt[mz^2-mw^2],12]];
