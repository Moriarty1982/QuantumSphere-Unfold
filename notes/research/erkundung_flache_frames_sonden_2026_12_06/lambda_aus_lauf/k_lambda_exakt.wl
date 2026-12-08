(* Erkundung Punkt 93, exakter Teil: wo λ in der Rückwirkung a³ = λ J/t eingeht. Wolfram (MCP-Kernel), 08.12.2026. *)
ClearAll[a,J,t,lam,c,t0];
a3 = lam J[t]/t;
H = Simplify[D[Log[a3],t]/3];
Print["H = ", H, " ; dH/dlam = ", D[H,lam]];
Hdot = D[H,t];
w = Simplify[-1 - 2 Hdot/(3 H^2)];
Print["w_eff frei von lam: ", FreeQ[w,lam]];
sol = Solve[t0/(lam J0) == 1/t0^3, lam];
Print["Kopplung stetig bei t0: ", sol];
Print["Kopplung bei t0 mit lam = c t0^4/J0: ", Simplify[t0/((c t0^4/J0) J0)]];
Print["H(t0) = 1/t0 <=> ", Solve[(Jp/J0 - 1/t0)/3 == 1/t0, Jp]];
Print["C t/(s lam J) == (C/s) t/(lam J): ", Simplify[Cc t/(s lam J) == (Cc/s) t/(lam J)]];
