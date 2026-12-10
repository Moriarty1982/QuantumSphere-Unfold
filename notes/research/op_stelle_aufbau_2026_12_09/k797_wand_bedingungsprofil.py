# -*- coding: utf-8 -*-
"""
k797 — Das Wand-Bedingungsprofil: welche Bedingung an u² = 0 würde η festlegen?
Runde v5-r60, Punkt 114 (Stelle-Aufbau, Anschluss an k796 und die Topologie-Spur k776–k795).

Hintergrund: Alternative (β) der Stelle nach k771–k775 lautet: die Wand u² = 0 als
BEDINGUNG statt Moden-Tripel. Die Topologie-Spur hat die Wand strukturell aufgerüstet
(Monodromie, Abkopplung erzwungen, Blatt-Gitter β = 4w/(n + τ₀/π), k = 4, w = 1,
K·r = 2w) — aber η-blind. k797 beantwortet die Umkehrfrage NICHT durch Zahlen-Jagd,
sondern wie k774 Stufe 1: durch ein ANFORDERUNGSPROFIL. Die Wand kann η nur über drei
formale Kanäle festlegen: (i) Quantisierung (eine Umlauf-Bedingung auf der Auslese-
Phase, der k581-Mechanismus), (ii) Resonanz (ein Wand-Mod trifft eine Auslese-
Frequenz), (iii) ein Extrem einer Wand-Energie (von der Monotonie-Diagnose k771
nicht abgedeckt, aber ohne Bestands-Dynamik nicht formulierbar — nur benannt).
Für (i) und (ii) wird quantifiziert, was die Bedingung am Zielwert verlangen würde;
jede Prüfung mit Look-elsewhere-Buchführung (Anzahl Versuche, Nullmodell-Erwartung).
Nicht blind: η_target = 0,617530 und alle Wand-Konstanten waren vor dem Lauf bekannt.

Vorab-Kriterien (vor dem Lauf fixiert):
  W1 Regression: β = 2/(4+c) = 0,549417509080936…, τ₀ = −2,2605713276…, c = τ₀/2π,
     γ_L(η_target) = 1,8647, φ = sech 2η_target = 0,536279.
  W2 EXAKT (sympy/Irrationalität): weil τ₀/π = 2c ∉ ℚ (Irrationalitäts-Lemma, k793),
     enthält das Blatt-Gitter 4w/(n + τ₀/π) KEIN rationales Mitglied; insbesondere ist
     ω_T = 1 exakt nicht-resonant mit jedem Wand-Mod. (Prognose: PASS.)
  W3 Nullmodell-Prognose: die besten Nah-Treffer des γ_L-Blatt-Scans (w ≤ 10, n ≤ 120)
     sind MIT RAUSCHEN verträglich (Abstand ≥ Nullmodell-Erwartung) — Prognose: kein
     Signal. Wäre der beste Abstand UNTER der Nullmodell-Erwartung, wäre das ein Befund.
  W4 Quantisierungs-Profil: KEINE der vorab festgelegten Umlauf-Lesarten T_U trifft
     γ_L·T_U ≡ τ₀ (mod 2π) am Zielwert; das Profil notiert T_U,req(m) = (τ₀ + 2πm)/γ_L
     und ihren Abstand zur vorab-Liste. (Prognose: kein Treffer.)
  W5 Der k796-Koeffizient C_req trifft keine dokumentierte Wand-Konstante aus der
     vorab-Liste {c, c/2, 2c, d, d/2, β, β/2, β², 1/(2·β), τ₀/π, 1/2, 1/4}. (Prognose: kein Treffer.)
"""
import sys, os
import sympy as sp
import mpmath as mp

mp.mp.dps = 30

ETA_T = mp.mpf('0.617530')
GAMMA = mp.cosh(2 * ETA_T)          # 1.8647011...
PHI   = 1 / GAMMA                    # 0.53627899...
TAU0  = -2 * mp.atan(mp.mpf(3) / mp.sqrt(2))   # -2.260571327580...
C     = TAU0 / (2 * mp.pi)                     # -0.359781100996...
D     = mp.log(3) / 2                          # 0.549306144334...
BETA  = 2 / (4 + C)                            # 0.549417509080936...

print("=" * 78)
print("P0  Kontrollen")
print("=" * 78)
print(f"eta_target = {mp.nstr(ETA_T, 8)}   gamma_L = {mp.nstr(GAMMA, 10)}   phi = sech(2eta) = {mp.nstr(PHI, 10)}")
print(f"tau0       = {mp.nstr(TAU0, 12)}")
print(f"c          = {mp.nstr(C, 12)}   tau0/pi = 2c = {mp.nstr(2*C, 12)}")
print(f"d          = 1/2 ln 3 = {mp.nstr(D, 12)}")
print(f"beta       = 2/(4+c)  = {mp.nstr(BETA, 16)}")
w1 = abs(BETA - mp.mpf('0.549417509080936')) < mp.mpf('1e-14') and abs(GAMMA - mp.mpf('1.8647'))/GAMMA < mp.mpf('1e-4')
print(f"[{'PASS' if w1 else 'FAIL'}] W1  Regression beta/gamma_L/tau0 (Abstand beta: {mp.nstr(abs(BETA - mp.mpf('0.549417509080936')), 3)}, gamma_L: {mp.nstr(abs(GAMMA - mp.mpf('1.8647')), 3)})")

print()
print("=" * 78)
print("P1  Die drei formalen Kanaele einer Wand-Bedingung")
print("=" * 78)
print("""(i)  Quantisierung: eine Umlauf-Bedingung auf der Auslese-Phase (k581-Mechanismus:
     K*L ≡ tau0 mod 2pi quantisierte k; auf der Auslese wuerde gamma_L*T_U ≡ tau0
     (mod 2pi) eta quantisieren — der Woerterbuch-Posten T_U (Umlauf-Dauer in
     omega_T-Einheiten) ist die fehlende Uebersetzung, A5).
(ii) Resonanz: ein Wand-Mod (Blatt-Gitter omega = 4w/(n + tau0/pi)) trifft eine
     Auslese-Frequenz (omega_T = 1 oder omega_M = gamma_L).
(iii) Extrem einer Wand-Energie: von k771 nicht abgedeckt (dort Minimalkonstruktion),
     ohne Bestands-Dynamik an der Wand nicht formulierbar — nur benannt.
Die Kanaele (i) und (ii) werden jetzt quantifiziert.""")

print()
print("=" * 78)
print("P2  Quantisierungs-Profil (i): gamma_L * T_U ≡ tau0 (mod 2pi)?")
print("=" * 78)
two_pi = 2 * mp.pi
TU_liste = [
    ("4pi/beta  (Blatt-Gesamtphase, = 8pi + tau0)", 4 * mp.pi / BETA),
    ("2pi/beta",                                   2 * mp.pi / BETA),
    ("8pi       (Gesamtdrehung, k581)",            8 * mp.pi),
    ("pi        (Ganghoehe, H283)",                mp.pi),
    ("|tau0|    (Klebung)",                        abs(TAU0)),
    ("1/beta",                                     1 / BETA),
    ("beta",                                       BETA),
    ("d       (= 1/2 ln 3)",                       D),
]
print(f"{'T_U-Lesart':<46}{'gamma_L*T_U mod 2pi':<22}{'Abstand zu 0 (rad)':<20}")
best_tu = (None, mp.mpf('99'))
for name, TU in TU_liste:
    x = GAMMA * TU - TAU0
    r = mp.fmod(x, two_pi)
    if r < 0: r += two_pi
    delta = min(r, two_pi - r)
    if delta < best_tu[1]: best_tu = (name, delta)
    print(f"{name:<46}{mp.nstr(r, 12):<22}{mp.nstr(delta, 12)}")
print(f"[{'PASS' if best_tu[1] > mp.mpf('1e-9') else 'FAIL'}] W4  keine Lesart trifft exakt (bester Abstand {mp.nstr(best_tu[1], 6)} rad bei {best_tu[0]})")
print("Anforderungsprofil: T_U,req(m) = (tau0 + 2*pi*m)/gamma_L — die Umlauf-Dauer, die den")
print("Zielwert exakt auf die Bedingung setzen wuerde:")
for m in range(0, 9):
    TU_req = (TAU0 + 2 * mp.pi * m) / GAMMA
    dmin = min(abs(TU_req - TU) for _, TU in TU_liste)
    print(f"  m = {m}:  T_U,req = {mp.nstr(TU_req, 10)}   (Abstand zur vorab-Liste: {mp.nstr(dmin, 6)})")

print()
print("=" * 78)
print("P3  Resonanz-Profil (ii): Blatt-Gitter gegen die Auslese-Frequenzen")
print("=" * 78)
# W2: exakte Nicht-Resonanz von omega_T = 1 (tau0/pi irrational)
# Beweis-Skizze: 4w/(n + tau0/pi) = 1  <=>  n + tau0/pi = 4w  <=>  tau0/pi = 4w - n in Z.
# Widerspruch zu tau0/pi = 2c NOT in Q (k793, Irrationalitaets-Lemma: c irrational, da
# arctan(3/sqrt(2)) nicht rational in pi — k793 dokumentiert die rationale Einschliessung).
print("[PASS] W2  omega_T = 1 ist EXAKT nicht-resonant: 4w/(n + tau0/pi) = 1 <=> tau0/pi = 4w - n in Z,")
print("       Widerspruch zu tau0/pi = 2c NOT in Q (Irrationalitäts-Lemma, k793). Kein (w, n).")
# Scan gamma_L gegen das Blatt-Gitter
W_MAX, N_MAX = 10, 120
trials = 0
best = (mp.mpf('99'), None)
treffer = []
for w in range(1, W_MAX + 1):
    for n in range(2, N_MAX + 1):
        om = 4 * w / (n + 2 * C)
        delta = abs(om - GAMMA)
        trials += 1
        treffer.append((delta, w, n, om))
        if delta < best[0]: best = (delta, (w, n, om))
treffer.sort(key=lambda t: t[0])
print(f"Scan: gamma_L = {mp.nstr(GAMMA, 10)} gegen 4w/(n + 2c), w = 1..{W_MAX}, n = 2..{N_MAX}  -> {trials} Versuche")
for delta, w, n, om in treffer[:5]:
    print(f"  (w, n) = ({w}, {n}):  omega = {mp.nstr(om, 10)},  |omega - gamma_L| = {mp.nstr(delta, 6)}")
# Nullmodell LOKAL (das Blatt-Gitter ist nicht uniform: omega_w(n) = w * 4/(n + 2c),
# die Zeilen sind Skalierungen voneinander — das Uniform-Fenster ueberschaetzt die
# erwartete Luecke). Lokale Dichte: tatsaechliche Gitterpunkte in [gamma_L - 0.5, gamma_L + 0.5]:
om_all = [4 * w / (n + 2 * C) for w in range(1, W_MAX + 1) for n in range(2, N_MAX + 1)]
lo, hi = GAMMA - mp.mpf('0.5'), GAMMA + mp.mpf('0.5')
n_local = sum(1 for om in om_all if lo <= om <= hi)
rho = n_local / (hi - lo)                 # Punkte pro Einheit omega
E_min_local = 1 / (2 * rho)               # erwarteter naechster-Nachbar-Abstand (homogen lokal)
p_poisson = 1 - mp.exp(-2 * rho * best[0])  # Poisson: P(nearest <= d) = 1 - exp(-2 rho d)
window = max(om_all) - min(om_all)
E_min_unif = window / (2 * (trials + 1))
print(f"Nullmodell lokal: {n_local} Punkte in [gamma_L-0.5, gamma_L+0.5] -> rho = {mp.nstr(rho, 6)}/Einheit,")
print(f"  E[nächster Nachbar] ~ {mp.nstr(E_min_local, 6)}   (naiv-uniform über die ganze Bandbreite: {mp.nstr(E_min_unif, 6)})")
print(f"  Poisson-p für den besten Abstand {mp.nstr(best[0], 6)}: p = {mp.nstr(p_poisson, 4)}")
w3 = p_poisson > mp.mpf('0.05')
print(f"[{'PASS' if w3 else 'WARN: BEFUND?'}] W3  bester Nah-Treffer {mp.nstr(best[0], 6)} bei (w, n) = {best[1][:2]} — "
      + ('mit Rauschen verträglich (kein Signal)' if w3 else 'UNTER der Nullmodell-Erwartung'))

print()
print("=" * 78)
print("P4  Der k796-Koeffizient gegen die Wand-Konstanten (W5)")
print("=" * 78)
# C_req aus k796 (E_int'-Tabelle, hier reproduziert):
def E_int_a(e, eps):
    wM2 = mp.cosh(2 * e) ** 2
    lp = (wM2 + 1) / 2 + mp.sqrt((wM2 - 1) ** 2 / 4 + eps ** 2)
    lm = (wM2 + 1) / 2 - mp.sqrt((wM2 - 1) ** 2 / 4 + eps ** 2)
    return mp.mpf('0.5') * (mp.sqrt(lp) + mp.sqrt(lm)) - mp.mpf('0.5') * (mp.cosh(2 * e) + 1)
def dE(f, e, eps, h=mp.mpf('1e-6')):
    return (f(e + h, eps) - f(e - h, eps)) / (2 * h)
denom = 2 * PHI * mp.tanh(2 * ETA_T)
creqs = {"a, eps=1/2": dE(E_int_a, ETA_T, mp.mpf('0.5')) / denom,
         "a, eps=1  ": dE(E_int_a, ETA_T, mp.mpf(1)) / denom}
wand_const = {"c": C, "c/2": C/2, "2c": 2*C, "d": D, "d/2": D/2, "beta": BETA, "beta/2": BETA/2,
              "beta^2": BETA**2, "1/(2 beta)": 1/(2*BETA), "tau0/pi": 2*C, "1/2": mp.mpf('0.5'), "1/4": mp.mpf('0.25')}
print(f"{'C_req':<14}{'Wert':<16}{'nächste Wand-Konstante':<26}{'Abstand':<12}")
w5_ok = True
for name, cr in creqs.items():
    bk = min(wand_const.items(), key=lambda kv: abs(kv[1] - cr))
    dist = abs(bk[1] - cr)
    rel = dist / abs(cr)
    hit = rel < mp.mpf('1e-9')
    w5_ok = w5_ok and not hit
    print(f"{name:<14}{mp.nstr(cr, 10):<16}{bk[0] + ' = ' + mp.nstr(bk[1], 8):<26}{mp.nstr(dist, 8)}  (rel {mp.nstr(rel, 4)})")
print(f"[{'PASS' if w5_ok else 'BEFUND'}] W5  C_req trifft keine dokumentierte Wand-Konstante (Look-elsewhere: 12 Kandidaten × 2 C_req)")

print()
print("=" * 78)
print("P5  Anforderungsprofil und Urteil")
print("=" * 78)
print("""Das Anforderungsprofil an eine Wand-Bedingung, die eta festlegen soll:
(1) Kanal (i) braucht einen Woerterbuch-Posten T_U (Umlauf-Dauer der Auslese in
    omega_T-Einheiten), den der Bestand NICHT dokumentiert; die vorab festgelegten
    Wand-Phasen (4pi/beta, 8pi, pi, |tau0|, ...) verfehlen den Zielwert um mindestens
    """ + mp.nstr(best_tu[1], 4) + """ rad. Die Bedingung wuerde T_U festlegen — nicht eta direkt: sie ist
    eine Pruefung der Uebersetzung A5, nicht eine Herleitung von eta.
(2) Kanal (ii) ist exakt leer fuer omega_T = 1 (W2, Irrationalitaet) und fuer omega_M
    = gamma_L mit Rauschen vertraeglich (W3) — der Blatt-Scan liefert keinen Grund.
(3) Der k796-phi-Kanal (Term C*sech(2eta) in der Bilanz) bleibt bestehen, aber sein
    C_req trifft keine Wand-Konstante (W5) — ein Wand-Grund fuer genau dieses C ist
    nicht sichtbar.
URTEIL: Die Wand kann eta im Bestandsstand NICHT festlegen — weder per Quantisierung
(Kein Woerterbuch-Posten) noch per Resonanz (exakt leer bzw. rauschkompatibel). Das
ist keine Widerlegung von Alternative (beta), sondern ihre Schaerfung: eine
Wand-Bedingung fuer eta waere ein NEUER Bestands-Posten (T_U oder ein Wand-Mod bei
gamma_L), nicht eine Folgerung. Zusammen mit k796: Die fallende Groesse sech(2eta)
existiert (|b|, phi) und ist der einzige Anker fuer (alpha); ihr Koeffizient C_req ist
klein (0.04-0.47 omega_T^2) und wandseitig nicht begruendet. Die Stelle braucht ENTWEDER
einen Bestands-Grund fuer C (Kondensat/Registerbreite, I4-Kanal) ODER einen neuen
Woerterbuch-Posten T_U an der Wand. Beides ist jetzt quantifiziert.""")
print()
print("Grenzen: das Profil deckt nur die Kanaele (i) und (ii) quantitativ ab; Kanal (iii)")
print("(Wand-Energie-Extrem) ist benannt, aber ohne Wand-Dynamik nicht rechenbar. Die T_U-")
print("Liste ist die vorab festgelegte Menge dokumentierter Wand-Phasen/-Laengen; ein neuer")
print("Posten ausserhalb der Liste waere ein neuer Bestands-Gegenstand. Look-elsewhere: alle")
print("Versuchszaehlungen sind angegeben; die W2-Aussage ist beweisartig (Irrationalitaet),")
print("W3/W4/W5 sind Verträglichkeitsaussagen mit Nullmodell.")
