"""k560 (Test H333): Pruefung der festgeschriebenen Vermutung K_Down = 3/4, K_Up = 8/9 (MS-bar, mu = M_Z) an FLAG 2024, PDG 2025 und
Huang/Zhou 2020. Vorab: Vorab_H333_Koide_Quarks_Brueche.md (Commit f36e71aa). Aufruf aus diesem Ordner: python k560_test_h333.py > k560_out.txt
"""
import math

import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(560)
NS = 200000
KD0, KU0 = 0.75, 8.0 / 9.0


def koide(m1, m2, m3):
    return (m1 + m2 + m3) / (np.sqrt(m1) + np.sqrt(m2) + np.sqrt(m3)) ** 2


def g(mu, sig):
    return rng.normal(mu, sig, NS)


def asym(mu, up, dn):
    """zweiseitige Normalverteilung fuer asymmetrische Fehler."""
    z = rng.normal(size=NS)
    return mu + np.where(z > 0, up, dn) * z


# Eingaben (Vorab-Notiz) ---------------------------------------------------------------------------------------------------------------
E = {
    "FLAG 2+1+1": dict(msmud=(27.227, 0.081), mumd=(0.465, 0.024), mcms=(11.766, 0.030)),
    "FLAG 2+1":   dict(msmud=(27.42, 0.12), mumd=(0.485, 0.019), mcms=(11.82, 0.16)),
    "PDG 2025":   dict(msmud=(27.33, 0.18, 0.14), mumd=(0.462, 0.020), mcms=(11.766, 0.030)),
}
MBMC = {"FNAL/MILC/TUM 18": (4.578, 0.008), "HPQCD 21": (4.586, 0.012)}
SCHEMA = 0.002
MCMC = (1.2730, 0.0046)                 # PDG 2025
HZ = {  # Huang/Zhou 2020, Tabelle 2, volles SM: (m_t, m_b, m_c [GeV], m_s, m_d, m_u [MeV]); Fehler nur bei M_Z und M_t gebraucht
    "M_Z":    (168.26, 2.839, 0.620, 53.16, 2.67, 1.23),
    "M_h":    (165.05, 2.768, 0.607, 52.00, 2.61, 1.20),
    "M_t":    (161.98, 2.702, 0.594, 50.90, 2.56, 1.18),
    "1e5":    (123.77, 1.908, 0.435, 37.47, 1.88, 0.86),
    "1e8":    (102.49, 1.502, 0.350, 30.34, 1.52, 0.69),
    "1e12":   (85.07, 1.194, 0.283, 24.76, 1.24, 0.56),
}
HZ_EFT_MZ = (None, 2.866, 0.628, 53.80, 2.70, 1.24)
MT_ERR = 0.75; MC_START_HZ = 1.27; EXPO = 1.3; MC_RUN_ERR = 0.018


def ziehe(quelle, mbmc_key="FNAL/MILC/TUM 18", skala="M_Z", mc_eft=False, mb_full=False):
    e = E[quelle]
    msmud = asym(*e["msmud"]) if len(e["msmud"]) == 3 else g(*e["msmud"])
    mumd = g(*e["mumd"]); mcms = g(*e["mcms"]); mbmc = g(*MBMC[mbmc_key]); sch = g(1.0, SCHEMA)
    msmd = msmud * (1 + mumd) / 2
    mbms = mbmc * mcms * sch
    if mb_full:                                     # Gegenrechnung: Anpassung EFT -> volles SM bei M_Z nach Huang/Zhou
        mbms = mbms * (HZ["M_Z"][1] / HZ["M_Z"][3]) / (HZ_EFT_MZ[1] / HZ_EFT_MZ[3])
    Kd = koide(1.0, msmd, msmd * mbms)
    mcmu = mcms * msmud * (1 + 1 / mumd) / 2
    mt = g(HZ[skala][0], MT_ERR)
    mc0 = HZ_EFT_MZ[2] if mc_eft else HZ[skala][2]
    mc = mc0 * (g(*MCMC) / MC_START_HZ) ** EXPO * g(1.0, MC_RUN_ERR)
    mtmc = mt / mc
    Ku = koide(1.0, mcmu, mcmu * mtmc)
    return dict(Kd=Kd, Ku=Ku, msmd=msmd, mbms=mbms, mcmu=mcmu, mtmc=mtmc, mumd=mumd, msmud=msmud, mcms=mcms, mbmc=mbmc, sch=sch)


def bericht(name, s):
    md, sd = float(np.mean(s["Kd"])), float(np.std(s["Kd"])); mu_, su = float(np.mean(s["Ku"])), float(np.std(s["Ku"]))
    zd, zu = (md - KD0) / sd, (mu_ - KU0) / su
    chi = zd * zd + zu * zu; p = math.exp(-chi / 2)
    rho = float(np.corrcoef(s["Kd"], s["Ku"])[0, 1])
    d = np.array([md - KD0, mu_ - KU0]); C = np.cov(np.vstack([s["Kd"], s["Ku"]]))
    chic = float(d @ np.linalg.solve(C, d)); pc = math.exp(-chic / 2)
    urteil = "widerlegt" if (abs(zd) > 3 or abs(zu) > 3 or p < 0.0027) else ("Spannung" if (abs(zd) > 2 or abs(zu) > 2 or p < 0.05) else "vertraeglich")
    print(f"{name}:")
    print(f"   m_s/m_d = {np.mean(s['msmd']):.3f} +- {np.std(s['msmd']):.3f}; m_b/m_s = {np.mean(s['mbms']):.3f} +- {np.std(s['mbms']):.3f}; "
          f"m_c/m_u = {np.mean(s['mcmu']):.1f} +- {np.std(s['mcmu']):.1f}; m_t/m_c = {np.mean(s['mtmc']):.2f} +- {np.std(s['mtmc']):.2f}")
    print(f"   K_Down = {md:.5f} +- {sd:.5f} (z = {zd:+.2f} gegen 3/4);  K_Up = {mu_:.5f} +- {su:.5f} (z = {zu:+.2f} gegen 8/9)")
    print(f"   chi^2 = {chi:.2f}, p = {p:.3f}; Korrelation K_Down, K_Up: {rho:+.3f}; chi^2 mit Korrelation {chic:.2f}, p = {pc:.3f}  -> {urteil}")
    return dict(Kd=md, sd=sd, Ku=mu_, su=su, zd=zd, zu=zu, p=p, urteil=urteil)


print("=== Teil A: massgebliche Rechnung (FLAG N_f = 2+1+1, m_b/m_c = 4.578(8), mu = M_Z, volles SM fuer m_t/m_c) ===")
S0 = ziehe("FLAG 2+1+1")
R0 = bericht("massgeblich", S0)
print("   Fehleranteile K_Down (eine Eingabe gezogen, die anderen fest):")
cen = dict(msmud=27.227, mumd=0.465, mcms=11.766, mbmc=4.578, sch=1.0)
for key in ("mumd", "msmud", "mcms", "mbmc", "sch"):
    v = dict(cen); v[key] = S0[key]
    msmd = v["msmud"] * (1 + v["mumd"]) / 2
    print(f"      {key:6s}: {np.std(koide(1.0, msmd, msmd * v['mbmc'] * v['mcms'] * v['sch'])):.5f}")
print("   Fehleranteile K_Up: m_t/m_c allein " + f"{np.std(koide(1.0, 504.6, 504.6 * S0['mtmc'])):.5f}; m_c/m_u allein {np.std(koide(1.0, S0['mcmu'], S0['mcmu'] * float(np.mean(S0['mtmc'])))):.5f}")

print("\n=== Teil B: Gegenrechnungen (aendern das Urteil nicht) ===")
bericht("FLAG N_f = 2+1", ziehe("FLAG 2+1"))
bericht("PDG-2025-Verhaeltnisse (m_s/m_ud, m_u/m_d), m_c/m_s von FLAG", ziehe("PDG 2025"))
bericht("m_b/m_c = 4.586(12) (HPQCD 21)", ziehe("FLAG 2+1+1", mbmc_key="HPQCD 21"))
bericht("Skala M_t fuer m_t/m_c (Huang/Zhou)", ziehe("FLAG 2+1+1", skala="M_t"))
bericht("m_c(M_Z) aus der EFT mit 5 Flavours (0.628) statt vollem SM (0.620)", ziehe("FLAG 2+1+1", mc_eft=True))
bericht("m_b/m_s mit Anpassung EFT -> volles SM bei M_Z", ziehe("FLAG 2+1+1", mb_full=True))

print("\n=== Teil C: Skalenabhaengigkeit nach Huang/Zhou (ihre eigenen Eingaben, Zentralwerte) ===")
for sk, (mt, mb, mc, ms, md, mu) in HZ.items():
    print(f"   mu = {sk:5s}: m_t/m_c = {mt / mc:7.2f}, m_b/m_s = {1000 * mb / ms:6.2f}, m_s/m_d = {ms / md:6.2f}; K_Up = {koide(mu / 1000, mc, mt):.5f}, K_Down = {koide(md, ms, 1000 * mb):.5f}")
print("   (m_c/m_u und m_s/m_d sind dort konstant; m_t/m_c steigt und m_b/m_s faellt mit der Skala)")
r0 = float(np.mean(S0["mtmc"]))
for sk in HZ:
    f = (HZ[sk][0] / HZ[sk][2]) / (HZ["M_Z"][0] / HZ["M_Z"][2]); fb = (HZ[sk][1] / HZ[sk][3]) / (HZ["M_Z"][1] / HZ["M_Z"][3])
    ku = float(koide(1.0, 504.6, 504.6 * r0 * f)); kd = float(koide(1.0, float(np.mean(S0["msmd"])), float(np.mean(S0["msmd"])) * float(np.mean(S0["mbms"])) * fb))
    print(f"   massgebliche Zentralwerte mit dem Laufen von Huang/Zhou auf mu = {sk:5s}: K_Up = {ku:.5f} (z = {(ku - KU0) / R0['su']:+.2f}), K_Down = {kd:.5f} (z = {(kd - KD0) / R0['sd']:+.2f})")

print("\n=== Teil D: die zwei Folgezahlen der Vermutung ===")
msmud0, mcms0, mbmc0 = 27.227, 11.766, 4.578


def kd_von(x, msmud=msmud0, mbms=mbmc0 * mcms0):
    msmd = msmud * (1 + x) / 2
    return float(koide(1.0, msmd, msmd * mbms))


x0 = brentq(lambda x: kd_von(x) - KD0, 0.2, 1.2)
xs = []
for i in range(4000):
    try:
        xs.append(brentq(lambda x: kd_von(x, S0["msmud"][i], S0["mbmc"][i] * S0["mcms"][i] * S0["sch"][i]) - KD0, 0.05, 2.0))
    except ValueError:
        pass
xs = np.array(xs)
print(f"(a) K_Down = 3/4 verlangt m_u/m_d = {x0:.4f} +- {xs.std():.4f} (aus m_s/m_ud, m_c/m_s, m_b/m_c wie gemessen); "
      f"gemessen: FLAG 2+1+1 0.465(24), FLAG 2+1 0.485(19), PDG 0.462(20)")
print(f"    gleichbedeutend m_s/m_d = {msmud0 * (1 + x0) / 2:.3f} (gemessen {np.mean(S0['msmd']):.3f} +- {np.std(S0['msmd']):.3f})")
mcmu0 = float(np.mean(S0["mcmu"]))
t0 = brentq(lambda t: float(koide(1.0, mcmu0, mcmu0 * t)) - KU0, 100, 600)
ts = np.array([brentq(lambda t: float(koide(1.0, S0["mcmu"][i], S0["mcmu"][i] * t)) - KU0, 100, 600) for i in range(4000)])
mc_mz = HZ["M_Z"][2] * (MCMC[0] / MC_START_HZ) ** EXPO
print(f"(b) K_Up = 8/9 verlangt m_t(M_Z)/m_c(M_Z) = {t0:.2f} +- {ts.std():.2f} (aus m_c/m_u wie gemessen); gemessen {np.mean(S0['mtmc']):.2f} +- {np.std(S0['mtmc']):.2f}")
print(f"    mit m_c(M_Z) = {mc_mz:.4f} GeV hiesse das m_t(M_Z) = {t0 * mc_mz:.2f} GeV (Huang/Zhou: 168.26 +- 0.75); mit m_t(M_Z) = 168.26 GeV hiesse es m_c(M_Z) = {168.26 / t0:.4f} GeV")
