(* Punkt 50, Gegenprobe: Frequenzen von S(l)/Sqrt[15] aus Punkt 49, langsames und schnelles Band *)
w[s_,l_]:=Sqrt[(29+l^2+s Sqrt[(l-1)^2 (l^2+2 l+57)])/30];
Print["(w+ - w-)^2 = ", Simplify[(w[1,l]-w[-1,l])^2 /. {}, l>1], " ; exakt: (w+^2 + w-^2) - 2 w+ w- = (29+l^2)/15 - 2(l+14)/15 = ", Simplify[(29+l^2)/15-2(l+14)/15]];
Do[{wp,wm}={w[1,l],w[-1,l]}; Print["l = ",l,": omega+ = ",N[wp,8],", omega- = ",N[wm,8],", omega+ omega- = ",Simplify[wp wm]," | langsam {w+-1, 1-w-, w+-w-} = ",N[{wp-1,1-wm,wp-wm},6]," | schnell {2w-, 1+w-, w++w-, 2, 1+w+, 2w+} = ",N[{2wm,1+wm,wp+wm,2,1+wp,2wp},6]," | Breite schnelles Band = ",N[2wp-2wm,6]," -> 2Pi/Breite = ",N[2Pi/(2wp-2wm),5]],{l,{3/2,8/5,2,12/5,13/5}}]
