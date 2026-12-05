"""k711 (Erkundung H480, Teil E): Standard-ART/Rindler nachgerechnet. Aufruf: python3 k711_tachyon_horizont_erkundung.py > k711_out.txt"""
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 25
print("Erkundung, kein Test; Standard-ART nachgerechnet")
print("=" * 100)
print("(i) Schwarzschild, M = 1, radiale raumartige Geodaete")
t, r, eps, f_ = sp.symbols('t r epsilon f', positive=True)
tdot, rdot = sp.symbols('tdot rdot', real=True)
f = 1 - 2 / r
norm = -f * tdot**2 + rdot**2 / f          # g(u,u) mit u = (tdot, rdot), radial
print(f"  g(u,u) = {norm} = +1 (raumartig, Normierung)")
rd2 = sp.solve(sp.Eq(norm, 1), rdot**2 if False else rdot)
rdot_sq = sp.simplify(sp.solve(sp.Eq(norm, 1), rdot**2)[0]) if False else None
rsq = sp.simplify(f + f**2 * tdot**2)          # aus -f tdot^2 + rdot^2/f = 1  =>  rdot^2 = f + f^2 tdot^2
print(f"  rdot^2 = f + (f tdot)^2 = {rsq}")
rsq_eps = sp.simplify(rsq.subs(tdot, eps / f))
print(f"  mit eps = f tdot (Killing-Energie je Masse): rdot^2 = {sp.expand(rsq_eps)}; Rest gegen eps^2 + 1 - 2/r: {sp.simplify(rsq_eps - (eps**2 + 1 - 2 / r))}")
rmin = sp.solve(sp.Eq(eps**2 + 1 - 2 / r, 0), r)[0]
print(f"  Umkehrpunkt r_min = {rmin}; Rest gegen 2/(1+eps^2): {sp.simplify(rmin - 2 / (1 + eps**2))}")
print("  Tabelle: eps | r_min | r_min/2M | Eigenlaenge unter dem Horizont (beide Schenkel) | v_inf = sqrt(1+1/eps^2)")
for e in (0, 0.01, 0.1, 0.5, 1, 3, 10, 100):
    e_ = mp.mpf(e); rm = 2 / (1 + e_**2)
    if e == 0:
        Lg = mp.mpf(0)
    else:
        A_ = e_**2 + 1   # Substitution r = 2/A + s^2 (entfernt die Wurzelsingularitaet): dr/sqrt(A - 2/r) = 2 sqrt(r)/sqrt(A) ds
        Lg = 2 * mp.quad(lambda ss: 2 * mp.sqrt(2 / A_ + ss**2) / mp.sqrt(A_), [0, mp.sqrt(2 - 2 / A_)])
    vinf = mp.inf if e == 0 else mp.sqrt(1 + 1 / e_**2)
    print(f"   eps={e:7g} | r_min = {float(rm):.7f} | r_min/2M = {float(rm/2):.7f} | Laenge = {float(Lg):.7f} | v_inf = {'unendlich' if e == 0 else f'{float(vinf):.7f}'}")
print("  Kontrolle eps->0: r_min -> 2 (Horizont), Laenge -> 0, v_inf -> unendlich; eps->inf: r_min -> 0, v_inf -> 1+ (lichtnah)")
# Painleve-Gullstrand
print("\n  Painleve-Gullstrand: T = t + int sqrt(2/r)/f dr  =>  dt = dT - sqrt(2/r)/f dr")
dT, dr = sp.symbols('dT dr')
dt = dT - sp.sqrt(2 / r) / f * dr
ds2 = sp.simplify(sp.expand(-f * dt**2 + dr**2 / f))
pg = sp.expand(-dT**2 + (dr + sp.sqrt(2 / r) * dT)**2)
print(f"  ds^2 (radial) = {sp.expand(ds2)};  PG-Form -dT^2 + (dr + sqrt(2/r) dT)^2 = {pg}; Rest {sp.simplify(ds2 - pg)}")
v = sp.symbols('v', positive=True)
print("  Freifallender Beobachter: dr/dT = -sqrt(2/r); lokal gemessene Radialgeschwindigkeit v = (dr + sqrt(2/r) dT)/dT")
drdT = sp.symbols('drdT')
print(f"  => dr/dT = {sp.solve(sp.Eq(v, drdT + sp.sqrt(2 / r)), drdT)[0]}")
at_h = sp.simplify((v - sp.sqrt(2 / r)).subs(r, 2))
print(f"  am Horizont r = 2: dr/dT = {at_h}; > 0 genau fuer v > 1: {sp.solve(sp.Gt(at_h, 0), v)}")
print("  Zeitartig (v<1): dr/dT < 0 am Horizont (keine Querung nach aussen); v = 1 (Licht): 0 (Horizont); v > 1: Querung nach aussen.")
print("\n" + "=" * 100)
print("(ii) Rindler: x = rho cosh eta, t = rho sinh eta")
rho, eta = sp.symbols('rho eta', positive=True)
x_, t_ = rho * sp.cosh(eta), rho * sp.sinh(eta)
for lab, shift, fac in (("A: eta -> eta + i pi/2, rho -> -i rho", sp.I * sp.pi / 2, -sp.I), ("B: eta -> eta - i pi/2, rho -> +i rho", -sp.I * sp.pi / 2, sp.I)):
    xn = sp.simplify(sp.expand((fac * rho) * sp.cosh(eta + shift), complex=True).rewrite(sp.exp))
    tn = sp.simplify(sp.expand((fac * rho) * sp.sinh(eta + shift), complex=True).rewrite(sp.exp))
    rx = sp.simplify((fac * rho * sp.cosh(eta + shift)).rewrite(sp.exp) - (rho * sp.sinh(eta)).rewrite(sp.exp))
    rt = sp.simplify((fac * rho * sp.sinh(eta + shift)).rewrite(sp.exp) - (rho * sp.cosh(eta)).rewrite(sp.exp))
    print(f"  {lab}: x' = {sp.simplify(xn)}, t' = {sp.simplify(tn)};  Rest x' - rho sinh eta = {rx}, t' - rho cosh eta = {rt}  (Zukunftskeil t = rho cosh eta, x = rho sinh eta)")
print("  Ohne rho-Drehung (nur eta -> eta + i pi/2): (cosh, sinh) -> (i sinh, i cosh), also (x, t) -> (i t, i x):")
print(f"   cosh(eta + i pi/2) - i sinh(eta) = {sp.simplify(sp.cosh(eta + sp.I*sp.pi/2).rewrite(sp.exp) - sp.I*sp.sinh(eta).rewrite(sp.exp))}; "
      f"sinh(eta + i pi/2) - i cosh(eta) = {sp.simplify(sp.sinh(eta + sp.I*sp.pi/2).rewrite(sp.exp) - sp.I*sp.cosh(eta).rewrite(sp.exp))}")
print("  Lichtkegelkoordinaten: x + t = rho e^eta (rechter Keil), x - t = rho e^-eta; nach A: x'+t' = rho (sinh+cosh) = rho e^eta (unveraendert), x'-t' = rho(sinh - cosh) = -rho e^-eta (Vorzeichenwechsel)")
print(f"   Rest (x'+t') - (x+t) = {sp.simplify((rho*sp.sinh(eta)+rho*sp.cosh(eta) - (x_+t_)).rewrite(sp.exp))}; (x'-t') + (x-t) = {sp.simplify((rho*sp.sinh(eta)-rho*sp.cosh(eta) + (x_-t_)).rewrite(sp.exp))}")
print("  Invariante: x^2 - t^2 = rho^2 (rechter Keil); x'^2 - t'^2 = -rho^2 (Zukunftskeil): "
      f"{sp.simplify((rho*sp.sinh(eta))**2 - (rho*sp.cosh(eta))**2)}  -> raumartig <-> zeitartig bei Vertauschung der Rollen von cosh und sinh")
print("\nEnde k711.")
