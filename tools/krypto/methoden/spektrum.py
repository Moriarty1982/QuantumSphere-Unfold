"""Spektral-Methode: Periodogramm der Symbol-Indikatoren und Fisher-g (streng mathematische Fassung).

Herleitung und Grenzen: METHODEN.md, Abschnitt „spektrum“. Kurz:
  Für einen Strom s_0..s_{N-1} über dem Alphabet A sei x_a(n) = [s_n = a] (Indikator, one-hot).
  Periodogramm  S(k) = sum_a |X_a(k)|^2,  X_a(k) = sum_n x_a(n) e^{-2 pi i k n / N}.
  Satz (Wiener-Chintschin, diskret, zyklisch, exakt):  S(k) = sum_{d=0}^{N-1} C(d) e^{-2 pi i k d / N},
  C(d) = #{n : s_n = s_{(n+d) mod N}}  (zyklische Koinzidenzzahl, die Größe hinter Kasiski/Friedman).
  Also ist das Spektrum die Fourier-Transformierte der Koinzidenzen: Friedman (Koinzidenz bei Verschiebung d) und
  Spektrum (Leistung bei Frequenz k) sind zwei Koordinaten derselben Information.
  S(0) = sum_a n_a^2 trägt nur die Häufigkeiten und wird weggelassen; geprüft wird k = 1..floor((N-1)/2)
  (ohne Nyquist-Bin, damit jede Frequenz zwei reelle Freiheitsgrade hat).
  Statistik: Fisher g = max_k S(k) / sum_k S(k).
  Exakte Nullverteilung (Fisher 1929) bei unabhängigen Gauß-Werten: P(g > x) = sum_{j=1}^{floor(1/x)} (-1)^{j-1} C(m,j) (1 - j x)^{m-1},
  m = Zahl der Frequenzen. Für Symbolströme gilt sie nur näherungsweise; dort zählt das Permutations-Nullmodell.
"""
import cmath
import math

NAME = "spektrum"
BESCHREIBUNG = "Größter Anteil einer Frequenz am Periodogramm der Symbol-Indikatoren (Fisher-g); findet Perioden auch ohne exakte Wiederholung."
ANLASS = "Wunsch des Autors vom 04.12.2026: Werkzeug für elektromagnetische Felder zuerst streng mathematisch, ohne Messdaten."

try:  # schneller Weg; ohne numpy exakt dieselbe Rechnung als DFT in O(N^2)
    import numpy as _np
except ImportError:  # pragma: no cover
    _np = None


def _dft_power(x):
    n = len(x)
    if _np is not None:
        f = _np.fft.fft(_np.asarray(x, dtype=float))
        return [float(v) for v in (f.real ** 2 + f.imag ** 2)]
    out = []
    for k in range(n):
        z = sum(x[t] * cmath.exp(-2j * math.pi * k * t / n) for t in range(n))
        out.append(abs(z) ** 2)
    return out


def periodogram(stream):
    """S(k) = sum_a |X_a(k)|^2 für k = 0..N-1 (Indikatoren je Symbol)."""
    n = len(stream)
    total = [0.0] * n
    for a in sorted(set(stream), key=str):
        p = _dft_power([1.0 if s == a else 0.0 for s in stream])
        total = [u + v for u, v in zip(total, p)]
    return total


def periodogram_numeric(values):
    """Periodogramm einer reellen Folge (Mittelwert abgezogen), k = 0..N-1."""
    mu = sum(values) / len(values)
    return _dft_power([v - mu for v in values])


def cyclic_coincidences(stream):
    """C(d) = #{n : s_n = s_{(n+d) mod N}}, d = 0..N-1."""
    n = len(stream)
    return [sum(1 for t in range(n) if stream[t] == stream[(t + d) % n]) for d in range(n)]


def fisher_g(power):
    """g und Index k* aus einem Periodogramm (Bins 1..floor((N-1)/2))."""
    n = len(power)
    ks = list(range(1, (n - 1) // 2 + 1))
    vals = [power[k] for k in ks]
    tot = sum(vals)
    if tot <= 1e-9 * max(1.0, sum(power)):  # keine Leistung außerhalb k = 0 und Nyquist (Rundungsreste)
        return 0.0, None
    i = max(range(len(vals)), key=vals.__getitem__)
    return vals[i] / tot, ks[i]


def fisher_g_pvalue(g, m):
    """Exakte obere Schranke P(G > g) unter Gauß-Rauschen (Fisher 1929), m Frequenzen."""
    if g <= 0:
        return 1.0
    s = 0.0
    for j in range(1, min(m, int(math.floor(1 / g))) + 1):
        s += (-1) ** (j - 1) * math.comb(m, j) * (1 - j * g) ** (m - 1)
    return min(1.0, max(0.0, s))


def statistik(stream):
    return fisher_g(periodogram(stream))[0]


def details(stream):
    p = periodogram(stream)
    g, k = fisher_g(p)
    m = (len(stream) - 1) // 2
    return {"g": g, "k": k, "periode_N_durch_k": (len(stream) / k) if k else None, "m": m,
            "fisher_p_gauss_naeherung": fisher_g_pvalue(g, m)}


def feldsignal(n=420, perioden=(7.0,), amplituden=(1.0,), rauschen=0.5, seed=0):
    """Synthetisches Feldsignal: Summe von Sinusschwingungen + Gauß-Rauschen (keine Messdaten)."""
    import random
    r = random.Random(seed)
    return [sum(a * math.sin(2 * math.pi * t / p) for p, a in zip(perioden, amplituden)) + r.gauss(0, rauschen)
            for t in range(n)]


def selbsttest():
    """Quantisiertes Feldsignal (Periode 7 + 11, Rauschen) als 4-Symbol-Strom gegen Zufallsstrom."""
    import random
    x = feldsignal(perioden=(7.0, 11.0), amplituden=(1.0, 0.6), rauschen=0.6, seed=3)
    srt = sorted(x)
    cuts = [srt[len(x) * q // 4] for q in (1, 2, 3)]
    struktur = [str(sum(v >= c for c in cuts)) for v in x]
    r = random.Random(4)
    return struktur, [r.choice("0123") for _ in range(420)]
