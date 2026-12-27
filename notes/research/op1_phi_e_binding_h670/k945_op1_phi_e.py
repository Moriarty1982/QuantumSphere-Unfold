# -*- coding: utf-8 -*-
"""k945 - Test H670 (Vorab: Vorab_H670_OP1_Phi_e_Bindingung.md, Commit c3183bae).

Traegt oder ersetzt eine Herleitung von Phi_e die Bindung an gamma_M?
a: drei Lesarten reproduzieren (H633/H494); b: |Z3 - gamma_M/6|/sigma_phi;
c: Ersatz-Scan im Register. m_tau-Formel wortlich aus k908.

Aufruf: python3 k945_op1_phi_e.py > k945_out.txt
Liefert Zahlen und PASS/FAIL nach Wortlaut; faellt kein Urteil.
"""
import json
import re
from pathlib import Path
import mpmath as mp
from mpmath import mpf, pi as mpi, sqrt as msqrt, log as mlog, cos as mcos, findroot

mp.mp.dps = 40


def P(s=""):
    print(s, flush=True)


CHK = []


def chk(name, ok):
    CHK.append((name, bool(ok)))
    P(f"{'PASS' if ok else 'FAIL'}  {name}")


ROOT = Path(__file__).resolve().parents[3]

ME, MMU, MTAU = mpf("0.51099895"), mpf("105.6583755"), mpf("1776.93")
SME, SMMU, SMTAU = mpf("0.00000000015"), mpf("0.0000023"), mpf("0.09")
Z3 = mpf("0.0395773407")
S_PHI = mpf("1.6e-6")                      # v5-r03, wie k908
G_M = mpf("0.2375329579659206643583771")   # Zaehlwert DL/M, H668/k943
BW = mlog(3) / 2                            # beta_W = 1/2 ln 3
G_T = mlog(2) / (mpi * msqrt(3))            # gamma_T = ln2/(pi sqrt3)
G_W = (1 + BW ** 2) / (1 - BW ** 2) * G_T   # gamma_W (k908)
G_STAR = 6 * Z3                             # gamma* aus Z3 (k908, Zusatzlesart)
BETA_Z = mpf("0.5494056")                   # Register Z1
G_Z = (1 + BETA_Z ** 2) / (1 - BETA_Z ** 2) * G_T  # gamma mit Zaehlwert (k908 gam["Z"])
G_SELF = mpi / 2 - mpf(4) / 3               # Selbstbezug Phi_e = K (H494, G3)


def ratios(r2, t):
    s = [1 + 2 * msqrt(r2) * mcos(t + 2 * mpi * i / 3) for i in range(3)]
    m = sorted(x ** 2 for x in s)
    return [x / m[1] for x in m]


def mtau_h102(gg):
    t = (mpi / 4 - gg / 2) / 3
    r2 = findroot(lambda r: ratios(r, t)[0] - ME / MMU, mpf("0.5"), tol=mpf("1e-35"))
    return ratios(r2, t)[2] * MMU


P("== H670a: drei Lesarten (H633/H494) ==")
readings = {}
for name, gg in (("Z_count", G_Z), ("W", G_W), ("self", G_SELF), ("Z_meas", G_STAR)):
    mt = mtau_h102(gg)
    z = (mt - MTAU) / SMTAU
    readings[name] = {"gamma": mp.nstr(gg, 20), "m_tau": mp.nstr(mt, 15), "z_sigma": mp.nstr(z, 12)}
    P(f"mtau_{name} = {mp.nstr(mt, 15)} MeV, z = {mp.nstr(z, 12)} sigma   (gamma = {mp.nstr(gg, 15)})")
chk("a.1 z(Zaehlwert) = 2.27 sigma (H633)", abs((mtau_h102(G_Z) - MTAU) / SMTAU - mpf("2.27")) < mpf("0.005"))
chk("a.2 z(W) = 0.75 sigma (H633)", abs((mtau_h102(G_W) - MTAU) / SMTAU - mpf("0.75")) < mpf("0.005"))
chk("a.3 self m_tau = 1776.9665 MeV, z = +0.41 sigma (H494)", abs(mtau_h102(G_SELF) - mpf("1776.9665")) < mpf("0.001") and abs((mtau_h102(G_SELF) - MTAU) / SMTAU - mpf("0.41")) < mpf("0.005"))

P()
P("== H670b: Zaehlwert traegt die Bindung x = gamma_M/6? ==")
x_gM = G_M / 6
d_sigma = abs(Z3 - x_gM) / S_PHI
P(f"gamma_M = {mp.nstr(G_M, 20)}")
P(f"x_gammaM = gamma_M/6 = {mp.nstr(x_gM, 15)}")
P(f"Z3 = {mp.nstr(Z3, 12)}; |Z3 - x| = {mp.nstr(abs(Z3 - x_gM), 8)}; d = {mp.nstr(d_sigma, 8)} sigma (sigma_phi = 1.6e-6)")
chk("b.1 d > 3 sigma: Bindung wird vom Zaehlwert nicht getragen (H633: ~7.2 sigma)", d_sigma > 3)

P()
P("== H670c: Ersatz-Scan im Register (derived Phi_e nahe Z3?) ==")
reg = json.loads((ROOT / 'qam/recipes/data/register_v5_16_0.json').read_text(encoding='utf-8'))
targets = [Z3, mpi / 4 - G_M / 2]
hits = []


def scan(obj, where):
    if isinstance(obj, dict):
        for k, v in obj.items():
            scan(v, f"{where}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            scan(v, f"{where}[{i}]")
    elif isinstance(obj, str):
        for m in re.finditer(r'([0-9]+\.[0-9]+(?:e-?[0-9]+)?)', obj):
            try:
                v = mpf(m.group(1))
            except Exception:
                continue
            for t in targets:
                if abs(v - t) < mpf("1e-6"):
                    hits.append((where, m.group(1), mp.nstr(t, 10)))


# nur derived-Eintraege des model_state und derived-Felder der entries scannen
for m in reg['model_state']:
    if 'derived' in m['kind'].lower() or 'computed' in m['kind'].lower():
        scan(m, f"model_state:{m['input'][:40]}")
for e in reg['entries']:
    scan(e.get('prediction', {}), f"entry:{e['id']}")
for nr in reg.get('not_registered', []):
    scan(nr, f"not_registered:{nr.get('what', '')[:40]}")
P(f"derived Werte innerhalb 1e-6 von Z3 oder pi/4 - gamma_M/2: {len(hits)}")
for h in hits[:10]:
    P(f"  {h}")
chk("c.1 keine derived Phi_e im Bestand ersetzt die Bindung (0 Treffer)", len(hits) == 0)

P()
P("== JSON ==")
out = {"test": "H670", "k": "k945",
       "readings": readings, "gamma_M": mp.nstr(G_M, 25), "x_gammaM": mp.nstr(x_gM, 20),
       "Z3": mp.nstr(Z3, 12), "d_sigma": mp.nstr(d_sigma, 10), "scan_hits": hits,
       "chk": [[n, o] for n, o in CHK]}
with open('k945_daten.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
P("k945_daten.json geschrieben")
P()
P(f"== chk summary: {sum(1 for _, o in CHK if o)} PASS, {sum(1 for _, o in CHK if not o)} FAIL ==")
