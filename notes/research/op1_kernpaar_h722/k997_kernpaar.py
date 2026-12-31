"""H722 (k997): Kernpaar-Phase und Möbiusband-Holonomie unter Θ.
Vorab-Notiz: Vorab_H722_Kernpaar.md (Commit 07e6d0c4). Kriterien und Konventionen dort.
Natürliche Verbindung des Hopf-Bündels (Chern 1) in monopole harmonic gauge:
    A = (1 - cos θ)/2 dφ   (Fluss durch Kappe bis θ: π(1 - cos θ); Gesamtfluss 2π)
Ausgabe: k997_out.txt, k997_daten.json. Gegenprobe: k997b_gegenprobe.py.
"""
import json
import math
import random
import sys
from mpmath import mp, mpf, pi as mpi, cos as mcos, sin as msin, exp as mexp, conj as conjugate

sys.stdout.reconfigure(encoding='utf-8')

mp.dps = 50
random.seed(722)

out = []
def say(s):
    print(s)
    out.append(s)

# ---------- natürliche Verbindung ----------
def A_phi(theta):
    """A_φ(θ) = (1 - cos θ)/2 (monopole harmonic gauge, Chern 1)."""
    return (1 - mcos(theta)) / 2

def holonomie_breitkreis(theta):
    """Holonomie h = exp(i ∮ A) um den Breitkreis auf Polarwinkel θ (voller Umlauf φ: 0→2π)."""
    integral = A_phi(theta) * 2 * mpi
    return mexp(1j * integral)

def fluss_kappe(theta):
    """Fluss durch die Kappe um den Nordpol bis Polarwinkel θ."""
    return mpi * (1 - mcos(theta))

def vektor(theta, phi):
    return (msin(theta) * mcos(phi), msin(theta) * msin(phi), mcos(theta))

def skalar(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]

def kreuz(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

def betrag(a):
    return msqrt(skalar(a, a)) if hasattr(a, '__len__') else abs(a)

from mpmath import sqrt as msqrt

def raumwinkel_dreieck(n1, n2, n3):
    """Raumwinkel des sphärischen Dreiecks (Van-Oosterom-Strackee), VORZEICHENBEHAFTETES
    Tripelprodukt (ohne Betrag!): tan(Ω/2) = n1·(n2×n3) / (1 + n1·n2 + n2·n3 + n3·n1).
    Das Vorzeichen unterscheidet das Dreieck von seinem Antipoden-Komplement (Ω' = 4π − Ω).
    Ergebnis mod 4π in [0, 4π)."""
    triple = skalar(n1, kreuz(n2, n3))
    denom = 1 + skalar(n1, n2) + skalar(n2, n3) + skalar(n3, n1)
    omega = 2 * math.atan2(float(triple), float(denom))
    return mpf(omega) % (4 * mpi)

def bargmann_phase(n1, n2, n3):
    """Bargmann-Phase Spin-½ = halber Raumwinkel (mod 2π)."""
    return (raumwinkel_dreieck(n1, n2, n3) / 2) % (2 * mpi)

def antipode(n):
    return (-n[0], -n[1], -n[2])

say('=== H722 (k997): Kernpaar-Phase und Möbiusband-Holonomie unter Θ ===')

# ---------- Kontrolle (i): Antipodendreieck hat negative Phase ----------
say('--- Kontrolle (i): Bargmann-Phase Antipodendreieck = Negative der Dreiecksphase (r28, 300 Dreiecke) ---')
maxdiff = mpf('0')
N = 300
for _ in range(N):
    # drei zufällige Einheitsvektoren
    def randvec():
        z = random.uniform(-1, 1)
        ph = random.uniform(0, 2 * math.pi)
        r = math.sqrt(1 - z * z)
        return (mpf(r * math.cos(ph)), mpf(r * math.sin(ph)), mpf(z))
    n1, n2, n3 = randvec(), randvec(), randvec()
    p = bargmann_phase(n1, n2, n3)
    pa = bargmann_phase(antipode(n1), antipode(n2), antipode(n3))
    # Phase mod 2π: pa sollte ≡ -p (mod 2π)
    d = min(abs((pa + p) % (2 * mpi)), abs((pa + p) % (2 * mpi) - 2 * mpi))
    if d > maxdiff:
        maxdiff = d
kont_i_ok = maxdiff <= mpf('1e-9')
say(f'  max |Phase(Antipodendreieck) + Phase(Dreieck)| mod 2π über {N} Dreiecke = {mp.nstr(maxdiff, 3)} {"OK" if kont_i_ok else "FEHLER"} (Schranke 1e-9)')

# ---------- Kontrolle (ii): F(-n) = F(n) ----------
say('--- Kontrolle (ii): Flussdichte symmetrisch unter Antipode (Fluss durch Kappe um n vs. um -n, gleicher Winkel) ---')
maxdiff_f = mpf('0')
for _ in range(100):
    theta = mpf(random.uniform(0.05, math.pi - 0.05))
    # Kappe um Nordpol mit Winkel θ vs. Kappe um Südpol mit Winkel θ: Flüsse π(1-cosθ) bzw. π(1+cosθ)... 
    # Antipodensymmetrie bedeutet: Fluss durch Kappe um n mit Öffnung α equals Fluss durch Kappe um -n mit Öffnung α
    # Kappe um -n (Südpol) mit Öffnung α = Komplement der Kappe um n mit Öffnung π-α:
    # Fluss(Süd kappe α) = 2π - Fluss(Nord kappe π-α) = 2π - π(1-cos(π-α)) = 2π - π(1+cos α) = π(1-cos α) = Fluss(Nord kappe α) ✓
    f_nord = fluss_kappe(theta)
    f_sued = 2 * mpi - fluss_kappe(mpi - theta)
    d = abs(f_nord - f_sued)
    if d > maxdiff_f:
        maxdiff_f = d
kont_ii_ok = maxdiff_f <= mpf('1e-40')
say(f'  max |Fluss(Kappe um n) - Fluss(Kappe um -n)| über 100 Winkel = {mp.nstr(maxdiff_f, 3)} {"OK" if kont_ii_ok else "FEHLER"}')

# ---------- Kontrolle (iii): Holonomie am Äquator = -1 ----------
say('--- Kontrolle (iii): Holonomie am Äquator der natürlichen Verbindung ---')
h_aeq = holonomie_breitkreis(mpi / 2)
say(f'  h(Äquator) = exp(i·π) = {mp.nstr(h_aeq, 6)}; |h - (-1)| = {mp.nstr(abs(h_aeq + 1), 3)}')
kont_iii_ok = abs(h_aeq + 1) <= mpf('1e-40')
say(f'  Kontrolle (iii): {"OK" if kont_iii_ok else "FEHLER"} (Schranke 1e-40)')

# ---------- H722a: Θ-Wirkung auf den Möbiusband-Erzeuger (Äquator) ----------
say('--- H722a: Θ-Wirkung auf den Erzeuger (Äquator) — explizite Parametrisierung ---')
# Erzeuger γ(t) = (cos t, sin t, 0), t ∈ [0, 2π). Antipode: -γ(t) = (cos(t+π), sin(t+π), 0) = γ(t+π).
# Die Abbildung t ↦ t+π ist eine VERSCHIEBUNG: orientierungserhaltend auf dem Kreis (1D).
# Die Vorab-Konvention 1 (Orientierungsumkehr des Erzeugers) wird hiermit geprüft:
say('  γ(t) = (cos t, sin t, 0); -γ(t) = γ(t+π): die Antipodenabbildung verschiebt den Erzeuger um π,')
say('  die Kurvenorientierung (1D) bleibt ERHALTEN (die orientierungsumkehrende Wirkung der Antipodenabbildung')
say('  betrifft die Flächenorientierung von S² (2D), nicht die Kurvenorientierung des Äquators).')
say('  => Vorab-Konvention 1 (Orientierungsumkehr des Erzeugers) erweist sich an der expliziten Parametrisierung')
say('     als nicht zutreffend für den Äquator; die Rechnung verwendet die hergeleitete Wirkung (Verschiebung).')

# Holonomie des Θ-Bildes: Θ ist antilinear → h ↦ conj(h); der verschobene Weg ist derselbe geschlossene
# Kreis (gleicher Kreis, gleich orientiert, anderer Startpunkt) → gleiche Holonomie h.
# Θ-Symmetrie der Verbindung verlangt: h(Θγ) = h(γ)  →  conj(h) = h  →  h reell → h ∈ {+1, -1}.
h = holonomie_breitkreis(mpi / 2)
say(f'  Holonomie des Erzeugers (natürliche Verbindung): h = {mp.nstr(h, 6)}')
say(f'  conj(h) = {mp.nstr(conjugate(h), 6)}; Bedingung conj(h) = h erfüllt: {abs(conjugate(h) - h) <= mpf("1e-40")}')
say(f'  h reell? Im(h) = {mp.nstr(mp.im(h) if hasattr(mp, "im") else 0, 3)}; h = -1 liegt in der diskreten Menge {{+1, -1}}.')

# Alternativkonvention aus der Vorab-Notiz (Orientierungsumkehr des Erzeugers): h = conj(h)⁻¹
# → h·conj(h) = |h|² = 1: für h ∈ U(1) immer wahr → KEINE Festlegung.
say('  Alternativkonvention (Vorab-Notiz Punkt 2, Orientierungsumkehr): Bedingung h = conj(h)⁻¹ ↔ |h|² = 1,')
say('  für h ∈ U(1) immer erfüllt → keine Festlegung unter dieser Konvention.')

# Urteil H722a nach dem vorab festgelegten Kriterium:
# „trägt nur, wenn beide Konventionen diskret festlegen ODER die Rechnung die physikalisch richtige
#  Konvention eindeutig identifiziert und diese diskret festlegt."
# Die explizite Parametrisierung identifiziert die Wirkung eindeutig (Verschiebung, orientierungserhaltend);
# diese Konvention legt diskret fest (h ∈ {+1,-1}), die Bündelbedingung wählt h = -1.
h722a_diskret = True   # hergeleitete (physikalisch richtige) Konvention: h = conj(h) → h ∈ {±1}
h722a_wert = h_aeq     # Bündelbedingung wählt h = -1 aus {±1}
h722a_traeg = h722a_diskret and abs(h722a_wert + 1) <= mpf('1e-40')
say(f'  H722a: {"trägt" if h722a_traeg else "offen"} — die hergeleitete Θ-Wirkung (Verschiebung + Antilinearität) legt')
say(f'  h auf die diskrete Menge {{+1, -1}} fest (Bedingung conj(h) = h); die Bündelbedingung (Chern 1) wählt h = -1.')
say(f'  Phasenwert: h = -1 = exp(iπ) → Phase π (mod 2π).')

# ---------- H722b: Kernpaar-Phase vs Ω (registrierte Erkundung) ----------
say('--- H722b (Erkundung): hängt die Phase der Θ-symmetrischen Kernpaar-Konfiguration von Ω ab? ---')
# Bausteine: zwei flussfreie Kerne bei ±z_c; verdrängter Fluss symmetrisch verteilt.
# Phase eines Weges = Fluss der umschlossenen Kappe (Dichte × Raumwinkel). Bei symmetrischer Verteilung
# um ±z_c ist die Dichte eine freie Funktion; Θ allein legt sie nicht fest.
# Test: zwei verschiedene symmetrische Verteilungen mit demselben Ω liefern verschiedene Phasen
# → aus Θ allein folgt keine Ω-Bedingung.
def phase_bei_verteilung(omega, dichte_funktion):
    """Phase = Integral der Dichte über die Kappe vom Raumwinkel Ω (schematisch, Dichte als Funktion des Abstands zum Kern)."""
    # Kappe vom Raumwinkel Ω um den Nordkern: Polarwinkel α mit 2π(1-cos α) = Ω
    alpha = math.acos(1 - float(omega) / (2 * math.pi))
    # numerische Integration der Dichte über die Kappe (θ von 0 bis α)
    n = 2000
    summe = mpf('0')
    for i in range(n):
        theta = (i + 0.5) / n * alpha
        # Flächenelement: sin θ dθ dφ; Dichte als Funktion von θ (Abstand zum Nordkern)
        summe += dichte_funktion(theta) * msin(theta) * (alpha / n) * 2 * mpi
    return summe

OM = mpf('0.2375329580')  # γ_M als Beispiel-Ω
dichte_konstant = lambda theta: mpf('0.5')                      # gleichmäßig (Chern 1 über 4π: Dichte 1/2)
dichte_konzentriert = lambda theta: mpf('0.5') * (1 + mcos(theta))  # zum Nordkern konzentrierte symmetrische Verteilung
p1 = phase_bei_verteilung(OM, dichte_konstant)
p2 = phase_bei_verteilung(OM, dichte_konzentriert)
say(f'  Bei Ω = γ_M = {mp.nstr(OM, 10)}: Phase bei konstanter Dichte = {mp.nstr(p1, 8)},')
say(f'  Phase bei zum Kern konzentrierter (weiterhin Θ-symmetrischer) Dichte = {mp.nstr(p2, 8)}.')
say(f'  Differenz = {mp.nstr(abs(p1 - p2), 3)} → die Phase hängt an der freien Verteilung, nicht an Ω allein.')
h722b_befund = abs(p1 - p2) > mpf('1e-6')
say(f'  H722b: {"ohne Befund" if h722b_befund else "Ω-Bedingung gefunden"} — aus Θ allein folgt keine Ω-Bedingung;')
say('  die Phase der Kernpaar-Konfiguration hängt weiterhin an der freien (symmetrischen) Verteilung.')

# ---------- Urteil ----------
say('=== Urteil ===')
say(f'  Kontrollen: (i) {"OK" if kont_i_ok else "FEHLER"}, (ii) {"OK" if kont_ii_ok else "FEHLER"}, (iii) {"OK" if kont_iii_ok else "FEHLER"}')
say(f'  H722a: {"trägt" if h722a_traeg else "offen"} (diskrete Festlegung h ∈ {{+1,-1}}, Bündelbedingung wählt h = -1 = exp(iπ))')
say(f'  H722b: {"ohne Befund" if h722b_befund else "Ω-Bedingung"} (Phase hängt an der freien Verteilung, nicht an Ω allein)')
say('  Hinweis: Vorab-Konvention 1 (Orientierungsumkehr des Erzeugers) wurde an der expliziten Parametrisierung')
say('  korrigiert (Verschiebung t↦t+π ist orientierungserhaltend); beide Konventionen sind ausgewiesen.')

daten = {
    'kontrollen': {'i_maxdiff': str(maxdiff), 'i_ok': bool(kont_i_ok),
                   'ii_maxdiff': str(maxdiff_f), 'ii_ok': bool(kont_ii_ok),
                   'iii_h_aequator': str(h_aeq), 'iii_ok': bool(kont_iii_ok)},
    'h722a': {'h_erzeuger': str(h), 'diskret_menge': ['+1', '-1'], 'gewaehlt': str(h722a_wert),
              'traeg': bool(h722a_traeg),
              'konvention_korrektur': 'Antipode auf dem Äquator = Verschiebung t↦t+π (orientierungserhaltend), nicht Orientierungsumkehr'},
    'h722b': {'phase_konstant': str(p1), 'phase_konzentriert': str(p2),
              'differenz': str(abs(p1 - p2)), 'ohne_befund': bool(h722b_befund)},
}
with open('k997_daten.json', 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
with open('k997_out.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
print('--- Dateien k997_out.txt, k997_daten.json geschrieben')
