#!/usr/bin/env python3
"""Krypto-Werkzeuge des Companion als wiederverwendbare Diagnose (rein diagnostisch, gibt nichts frei).

Umsetzung der Definitionen
  - Kasiski persistence scan, Hashed persistence window, Markov persistence surface,
    Vernam-like persistence stream heuristic (sources/research/parts/v470/19_local_op_entry.tex),
  - Residual-signature word, Kasiski-style recurrence scan
    (sources/parts/08_computational_and_pre_op_foundation/03_qam_tool_ledger_and_residual_decoder.tex),
  - Friedman-Koinzidenzindex (Runde v4.10.0-r71, k419),
  - Zufalls-/Look-elsewhere-Abschätzung (notes/research/chance_estimate_2026_11_18, k235).

Regel aus dem Companion (prop:conservative-monte-carlo-qam-probe-rule): Ein Befund dieser Werkzeuge darf nur die
Reihenfolge der nächsten Prüfung bestimmen. Er führt keinen zweiten Träger ein, wirft keine eingefrorene Basislinie um
und ersetzt keine bewiesene Aussage. Jede Kennzahl kommt deshalb mit einem Nullmodell (Permutationen, fester Seed).

Aufruf (Beispiele, Pfade relativ oder als Argument):
  python3 tools/krypto/krypto_scan.py report  strom.txt
  python3 tools/krypto/krypto_scan.py period  strom.txt --lmax 30
  python3 tools/krypto/krypto_scan.py markov  strom.txt --window 2
  python3 tools/krypto/krypto_scan.py symbolize werte.csv --column 2 --mode sign   (Residuen -> Signaturwort)
  python3 tools/krypto/krypto_scan.py chance --p 0.73 0.12 0.17 0.29 --observed 4
  python3 tools/krypto/krypto_scan.py chance --p-single 0.0226 --trials 36
Eingabe: Datei oder "-" (stdin). Symbole durch Leerzeichen/Komma/Zeilenumbruch getrennt; mit --chars zählt jedes
Zeichen als Symbol. Ausgabe: lesbare Zusammenfassung; mit --json zusätzlich eine JSON-Datei.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import math
import random
import re
import sys
import zlib
from collections import Counter
from typing import Hashable, Iterable, Sequence

Sym = Hashable

# ---------------------------------------------------------------------------------------------------------------
# Einlesen und Symbolisieren
# ---------------------------------------------------------------------------------------------------------------


def read_stream(path: str, chars: bool = False) -> list[str]:
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    if chars:
        return [c for c in text if not c.isspace()]
    return [t for t in re.split(r"[\s,;]+", text) if t]


def read_values(path: str, column: int = 0) -> list[float]:
    """Zahlenspalte aus Datei (Leerzeichen, Komma, Semikolon getrennt; nicht-numerische Zeilen werden übersprungen)."""
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    vals = []
    for line in text.splitlines():
        cells = [c for c in re.split(r"[\s,;]+", line.strip()) if c]
        if len(cells) > column:
            try:
                vals.append(float(cells[column]))
            except ValueError:
                continue
    return vals


def symbolize(values: Sequence[float], mode: str = "sign", bins: int = 4, tol: float = 0.0) -> list[str]:
    """Residuen/Zahlen -> Signaturwort (def. residual-signature word).

    sign: '+', '-', '0' (|x| <= tol); bin: Quantil-Klassen 0..bins-1; rank: Rang innerhalb gleitender Dreiergruppe
    nicht nötig -> 'diff': Vorzeichen der Differenz aufeinanderfolgender Werte (u/d/=)."""
    if mode == "sign":
        return ["0" if abs(v) <= tol else ("+" if v > 0 else "-") for v in values]
    if mode == "diff":
        return ["=" if abs(b - a) <= tol else ("u" if b > a else "d") for a, b in zip(values, values[1:])]
    if mode == "bin":
        s = sorted(values)
        cuts = [s[min(len(s) - 1, (len(s) * k) // bins)] for k in range(1, bins)]
        return [str(sum(v >= c for c in cuts)) for v in values]
    raise ValueError(f"unbekannter Modus {mode!r}")


# ---------------------------------------------------------------------------------------------------------------
# Häufigkeiten (Frequenzanalyse)
# ---------------------------------------------------------------------------------------------------------------


def ic(symbols: Sequence[Sym]) -> float:
    """Koinzidenzindex IC = sum n_i(n_i-1) / (N(N-1))."""
    n = len(symbols)
    if n < 2:
        return 0.0
    return sum(v * (v - 1) for v in Counter(symbols).values()) / (n * (n - 1))


def shannon_entropy(symbols: Sequence[Sym]) -> float:
    """Entropie in Bit je Symbol (Plug-in-Schätzer)."""
    n = len(symbols)
    if n == 0:
        return 0.0
    return -sum(c / n * math.log2(c / n) for c in Counter(symbols).values())


def chi2_uniform(symbols: Sequence[Sym], alphabet: Iterable[Sym] | None = None) -> tuple[float, int]:
    """Chi^2 gegen Gleichverteilung über das Alphabet; gibt (chi2, Freiheitsgrade)."""
    alph = sorted(set(alphabet) if alphabet is not None else set(symbols), key=str)
    n, k = len(symbols), len(alph)
    if k < 2 or n == 0:
        return 0.0, 0
    cnt = Counter(symbols)
    e = n / k
    return sum((cnt.get(a, 0) - e) ** 2 / e for a in alph), k - 1


def chi2_sf(x: float, dof: int) -> float:
    """Obere Schwanzwahrscheinlichkeit der Chi^2-Verteilung (regularisierte unvollständige Gammafunktion)."""
    if dof <= 0:
        return 1.0
    if x <= 0:
        return 1.0
    a, z = dof / 2.0, x / 2.0
    if z < a + 1:  # Reihe für P, dann 1-P
        term = s = 1.0 / a
        ap = a
        for _ in range(10000):
            ap += 1
            term *= z / ap
            s += term
            if abs(term) < abs(s) * 1e-15:
                break
        return max(0.0, 1.0 - s * math.exp(-z + a * math.log(z) - math.lgamma(a)))
    # Kettenbruch für Q (Lentz)
    tiny = 1e-300
    b = z + 1 - a
    c = 1 / tiny
    d = 1 / b
    h = d
    for i in range(1, 10000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = tiny if abs(d) < tiny else d
        c = b + an / c
        c = tiny if abs(c) < tiny else c
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-15:
            break
    return min(1.0, math.exp(-z + a * math.log(z) - math.lgamma(a)) * h)


def frequency_report(stream: Sequence[Sym]) -> dict:
    cnt = Counter(stream)
    n, c = len(stream), len(cnt)
    chi2, dof = chi2_uniform(stream)
    return {
        "N": n,
        "alphabet": c,
        "counts": {str(k): v for k, v in sorted(cnt.items(), key=lambda kv: (-kv[1], str(kv[0])))},
        "ic": ic(stream),
        "ic_random": 1.0 / c if c else 0.0,
        "entropy_bits": shannon_entropy(stream),
        "entropy_max_bits": math.log2(c) if c > 1 else 0.0,
        "chi2_uniform": chi2,
        "chi2_dof": dof,
        "chi2_p": chi2_sf(chi2, dof),
    }


# ---------------------------------------------------------------------------------------------------------------
# Kasiski und Friedman (Periodenscan, aus k419)
# ---------------------------------------------------------------------------------------------------------------


def kasiski_distances(stream: Sequence[Sym], min_len: int = 3, max_len: int | None = None) -> Counter:
    """Abstände aufeinanderfolgender Wiederholungen von Blöcken der Länge min_len..max_len (def. Kasiski scan)."""
    n = len(stream)
    max_len = max_len or max(min_len, n // 2)
    dist: Counter = Counter()
    for L in range(min_len, max_len + 1):
        last: dict = {}
        found = False
        for i in range(n - L + 1):
            blk = tuple(stream[i:i + L])
            if blk in last:
                dist[i - last[blk]] += 1
                found = True
            last[blk] = i
        if not found:
            break
    return dist


def kasiski_period_candidates(dist: Counter, top: int = 6, kmax: int | None = None) -> list[tuple[int, int]]:
    divc: Counter = Counter()
    for d, c in dist.items():
        for k in range(2, min(d, kmax or d) + 1):
            if d % k == 0:
                divc[k] += c
    return divc.most_common(top)


def friedman_column_ic(stream: Sequence[Sym], L: int) -> float:
    ics = [ic(stream[i::L]) for i in range(L) if len(stream[i::L]) >= 2]
    return sum(ics) / len(ics) if ics else 0.0


def friedman_scan(stream: Sequence[Sym], lmax: int = 21, comb: float = 0.5) -> dict:
    """Spalten-IC je L; fundamentale Periode = kleinstes L im Ausreißer-Kamm (Überschuss > comb * max)."""
    c = len(set(stream))
    kr = 1.0 / c if c else 0.0
    lmax = max(1, min(lmax, len(stream) // 2))
    rows = [(L, friedman_column_ic(stream, L)) for L in range(1, lmax + 1)]
    base = rows[0][1]
    exc = [(L, v - base) for L, v in rows]
    mx = max(e for _, e in exc)
    peaks = [L for L, e in exc if L > 1 and mx > 0 and e > comb * mx]
    fundamental = min(peaks) if peaks else None
    kp = friedman_column_ic(stream, fundamental) if fundamental else None
    ico = ic(stream)
    single = (kp - kr) / (ico - kr) if (kp is not None and abs(ico - kr) > 1e-12) else None
    return {"ic_random": kr, "ic_global": ico, "rows": rows, "peaks": peaks, "fundamental": fundamental,
            "kappa_p": kp, "single_number_estimate": single}


def period_score(stream: Sequence[Sym], L: int) -> float:
    """Überschuss des Spalten-IC bei L gegenüber dem globalen IC."""
    return friedman_column_ic(stream, L) - ic(stream)


# ---------------------------------------------------------------------------------------------------------------
# Hash-Fenster und Markov-Fläche
# ---------------------------------------------------------------------------------------------------------------


def window_hash(window: Sequence[Sym], digits: int = 8) -> str:
    """def. hashed persistence window: stabiler Kurz-Hash eines Fensters (SHA-256, erste `digits` Hex-Stellen)."""
    return hashlib.sha256("\x1f".join(map(str, window)).encode()).hexdigest()[:digits]


def hashed_windows(stream: Sequence[Sym], m: int) -> list[tuple]:
    return [tuple(stream[i:i + m]) for i in range(len(stream) - m + 1)]


def markov_surface(stream: Sequence[Sym], m: int = 1) -> dict:
    """def. Markov persistence surface: empirische Übergänge zwischen Fenstern der Länge m -> nächstes Symbol.

    Gibt Übergangszählung, bedingte Entropie H(X_{t+1} | Fenster) und den Chi^2-Unabhängigkeitstest
    (Zeilen = Fenster, Spalten = Folgesymbol) gegen 'Folgesymbol unabhängig vom Fenster'."""
    alph = sorted(set(stream), key=str)
    trans: dict[tuple, Counter] = {}
    for i in range(len(stream) - m):
        trans.setdefault(tuple(stream[i:i + m]), Counter())[stream[i + m]] += 1
    total = sum(sum(c.values()) for c in trans.values())
    col = Counter()
    for c in trans.values():
        col.update(c)
    h_cond = 0.0
    chi2 = 0.0
    for c in trans.values():
        rs = sum(c.values())
        for a in alph:
            o = c.get(a, 0)
            if o:
                h_cond -= o / total * math.log2(o / rs)
            e = rs * col[a] / total if total else 0
            if e > 0:
                chi2 += (o - e) ** 2 / e
    rows_used = len(trans)
    cols_used = sum(1 for a in alph if col[a] > 0)
    dof = max(0, (rows_used - 1) * (cols_used - 1))
    h0 = shannon_entropy(stream[m:])
    return {
        "window": m,
        "states": rows_used,
        "transitions": total,
        "entropy_next_bits": h0,
        "conditional_entropy_bits": h_cond,
        "information_gain_bits": h0 - h_cond,
        "chi2_independence": chi2,
        "chi2_dof": dof,
        "chi2_p": chi2_sf(chi2, dof),
        "table": {window_hash(k): {"window": list(map(str, k)), "next": {str(a): v for a, v in sorted(c.items(), key=lambda kv: str(kv[0]))}}
                  for k, c in sorted(trans.items(), key=lambda kv: -sum(kv[1].values()))},
    }


# ---------------------------------------------------------------------------------------------------------------
# Vernam-Heuristik: sichtbarer Strom = verborgener Erzeuger + Rauschen ("Schlüssel")
# ---------------------------------------------------------------------------------------------------------------


def runs_count(stream: Sequence[Sym]) -> int:
    return 1 + sum(1 for a, b in zip(stream, stream[1:]) if a != b) if stream else 0


def compression_ratio(stream: Sequence[Sym]) -> float:
    """zlib-Länge des Stroms geteilt durch die einer zufälligen Umordnung (gleiche Häufigkeiten, fester Seed)."""
    def clen(s):
        return len(zlib.compress("\x1f".join(map(str, s)).encode(), 9))
    sh = list(stream)
    random.Random(0).shuffle(sh)
    return clen(stream) / clen(sh) if stream else 1.0


def vernam_reconstruct(stream: Sequence[Sym], period: int) -> dict:
    """Verborgenen Erzeuger der Periode `period` als Mehrheit je Spalte rekonstruieren; Rest = 'Schlüssel'/Rauschen.

    deckung = Anteil der Positionen, die das Muster trifft. Bei reinem Zufall liegt sie nahe dem mittleren
    Maximalanteil je Spalte (wird im Nullmodell geprüft)."""
    template = []
    hit = 0
    for j in range(period):
        col = Counter(stream[j::period])
        sym, c = col.most_common(1)[0] if col else (None, 0)
        template.append(sym)
        hit += c
    return {"period": period, "template": [str(t) for t in template], "coverage": hit / len(stream) if stream else 0.0,
            "noise_positions": [i for i, s in enumerate(stream) if s != template[i % period]][:200]}


def berlekamp_massey_gf2(bits: Sequence[int]) -> int:
    """Lineare Komplexität eines Binärstroms (kürzestes LFSR). Zufall: ~N/2."""
    n = len(bits)
    c, b = [0] * n, [0] * n
    if n == 0:
        return 0
    c[0] = b[0] = 1
    L, m = 0, -1
    for i in range(n):
        d = bits[i]
        for j in range(1, L + 1):
            d ^= c[j] & bits[i - j]
        if d:
            t = c[:]
            for j in range(0, n - i + m):
                c[i - m + j] ^= b[j]
            if L <= i // 2:
                L, m, b = i + 1 - L, i, t
    return L


# ---------------------------------------------------------------------------------------------------------------
# Nullmodell (Permutationen) und Look-elsewhere
# ---------------------------------------------------------------------------------------------------------------


def permutation_pvalue(stream: Sequence[Sym], stat, n_perm: int = 999, seed: int = 0) -> tuple[float, float]:
    """p = (1 + #{perm: stat(perm) >= stat(obs)}) / (1 + n_perm). Häufigkeiten bleiben gleich, Ordnung zerfällt."""
    rng = random.Random(seed)
    obs = stat(stream)
    s = list(stream)
    ge = 0
    for _ in range(n_perm):
        rng.shuffle(s)
        if stat(s) >= obs - 1e-12:
            ge += 1
    return obs, (1 + ge) / (1 + n_perm)


def best_period_pvalue(stream: Sequence[Sym], lmax: int, n_perm: int = 199, seed: int = 0) -> dict:
    """Look-elsewhere direkt im Scan: Statistik = max über L=2..lmax des Spalten-IC-Überschusses."""
    lmax = max(2, min(lmax, len(stream) // 2))

    def stat(s):
        return max(period_score(s, L) for L in range(2, lmax + 1))
    obs, p = permutation_pvalue(stream, stat, n_perm=n_perm, seed=seed)
    return {"max_excess": obs, "p_global": p, "lmax": lmax, "n_perm": n_perm, "seed": seed}


def poisson_binomial(ps: Sequence[float]) -> list[float]:
    dist = [1.0]
    for p in ps:
        new = [0.0] * (len(dist) + 1)
        for k, v in enumerate(dist):
            new[k] += v * (1 - p)
            new[k + 1] += v * p
        dist = new
    return dist


def chance_estimate(ps: Sequence[float] | None = None, observed: int | None = None,
                    p_single: float | None = None, trials: int | None = None) -> dict:
    """Zufalls-/Look-elsewhere-Abschätzung wie k235.

    Teil A (ps, observed): Poisson-Binomial über belegte Einzelwahrscheinlichkeiten; P(>= observed).
    Teil B (p_single, trials): Versuchsfaktor; Bonferroni N*p, Šidák 1-(1-p)^N, erwartete Zahl gleich guter Treffer."""
    out: dict = {}
    if ps:
        d = poisson_binomial(ps)
        out["A"] = {"p": list(ps), "expected_hits": sum(ps), "distribution": d,
                    "P_all": math.prod(ps)}
        if observed is not None:
            out["A"]["observed"] = observed
            out["A"]["P_at_least_observed"] = sum(d[observed:])
    if p_single is not None and trials:
        out["B"] = {"p_single": p_single, "trials": trials, "bonferroni": min(1.0, trials * p_single),
                    "sidak": 1 - (1 - p_single) ** trials, "expected_equally_good": trials * p_single}
    return out


# ---------------------------------------------------------------------------------------------------------------
# Erweiterungen (selbstadaptiv: neue Methoden als Datei in methoden/, siehe METHODEN.md)
# ---------------------------------------------------------------------------------------------------------------

METHODEN_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "methoden")


def load_methods(directory: str = METHODEN_DIR) -> dict:
    """Lädt jede Datei methoden/*.py (ohne _-Präfix) als Methode mit dem Vertrag aus methoden/__init__.py."""
    out = {}
    if not os.path.isdir(directory):
        return out
    for fn in sorted(os.listdir(directory)):
        if not fn.endswith(".py") or fn.startswith("_"):
            continue
        spec = importlib.util.spec_from_file_location(f"krypto_methode_{fn[:-3]}", os.path.join(directory, fn))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out[mod.NAME] = mod
    return out


def run_methods(stream: Sequence[Sym], n_perm: int = 199, seed: int = 0) -> dict:
    """Alle Erweiterungen mit Permutations-p; dazu Bonferroni über die Zahl der Erweiterungen (Look-elsewhere)."""
    res = {}
    for i, (name, mod) in enumerate(load_methods().items()):
        obs, p = permutation_pvalue(stream, mod.statistik, n_perm=n_perm, seed=seed + 10 + i)
        res[name] = {"statistik": obs, "perm_p": p}
        if hasattr(mod, "details"):
            res[name]["details"] = mod.details(stream)
    k = len(res)
    for v in res.values():
        v["perm_p_bonferroni"] = min(1.0, v["perm_p"] * k)
    return res


# ---------------------------------------------------------------------------------------------------------------
# Gesamtbericht
# ---------------------------------------------------------------------------------------------------------------


def full_report(stream: Sequence[Sym], lmax: int = 21, window: int = 1, n_perm: int = 199, seed: int = 0) -> dict:
    freq = frequency_report(stream)
    fr = friedman_scan(stream, lmax=lmax)
    dist = kasiski_distances(stream, min_len=3)
    kas = kasiski_period_candidates(dist, kmax=lmax)
    glob = best_period_pvalue(stream, lmax=lmax, n_perm=n_perm, seed=seed)
    mk = markov_surface(stream, m=window)
    mk_obs, mk_p = permutation_pvalue(stream, lambda s: markov_surface(s, m=window)["information_gain_bits"],
                                      n_perm=n_perm, seed=seed + 1)
    rep = {
        "frequency": freq,
        "kasiski": {"top_distances": dist.most_common(6), "period_candidates": kas},
        "friedman": {k: v for k, v in fr.items() if k != "rows"} | {"rows": [[L, v] for L, v in fr["rows"]]},
        "period_null": glob,
        "markov": {k: v for k, v in mk.items() if k != "table"} | {"perm_p_information_gain": mk_p},
        "vernam": {"runs": runs_count(stream), "compression_ratio": compression_ratio(stream)},
    }
    if fr["fundamental"]:
        rec = vernam_reconstruct(stream, fr["fundamental"])
        _, p_cov = permutation_pvalue(stream, lambda s: vernam_reconstruct(s, fr["fundamental"])["coverage"],
                                      n_perm=n_perm, seed=seed + 2)
        rep["vernam"].update({"template": rec["template"], "coverage": rec["coverage"], "perm_p_coverage": p_cov})
    if set(map(str, stream)) <= {"0", "1"}:
        bits = [int(str(s)) for s in stream]
        rep["vernam"]["linear_complexity"] = berlekamp_massey_gf2(bits)
        rep["vernam"]["linear_complexity_random"] = len(bits) / 2
    rep["erweiterungen"] = run_methods(stream, n_perm=n_perm, seed=seed)
    rep["verdict"] = verdict(rep)
    return rep


def verdict(rep: dict, alpha: float = 0.01) -> str:
    """Lesart in einem Satz. Diagnose nur, keine Freigabe."""
    parts = []
    pg = rep["period_null"]["p_global"]
    fund = rep["friedman"]["fundamental"]
    if fund and pg <= alpha:
        parts.append(f"Periode {fund} deutlich über Zufall (p_global={pg:.3g}, look-elsewhere über L≤{rep['period_null']['lmax']})")
    else:
        parts.append(f"keine Periode über Zufall (p_global={pg:.3g})")
    pm = rep["markov"]["perm_p_information_gain"]
    parts.append("Übergänge tragen Information" if pm <= alpha else "Übergänge nicht von Zufall zu trennen")
    parts[-1] += f" (Markov p={pm:.3g})"
    ext = [n for n, v in rep.get("erweiterungen", {}).items() if v["perm_p_bonferroni"] <= alpha]
    if ext:
        parts.append("Erweiterungen schlagen an: " + ", ".join(ext))
    pf = rep["frequency"]["chi2_p"]
    parts.append("Häufigkeiten ungleich" if pf <= alpha else "Häufigkeiten mit Gleichverteilung verträglich")
    parts[-1] += f" (χ² p={pf:.3g})"
    return "; ".join(parts) + ". Rein diagnostisch: bestimmt höchstens die Reihenfolge der nächsten Prüfung."


def _print_report(rep: dict) -> None:
    f = rep["frequency"]
    print(f"N={f['N']}  Alphabet={f['alphabet']}  IC={f['ic']:.5f} (Zufall {f['ic_random']:.5f})  "
          f"H={f['entropy_bits']:.4f}/{f['entropy_max_bits']:.4f} Bit  χ²={f['chi2_uniform']:.3f} (dof {f['chi2_dof']}, p={f['chi2_p']:.3g})")
    print("Häufigkeiten:", f["counts"])
    k = rep["kasiski"]
    print("KASISKI  Abstände:", k["top_distances"], " Teiler:", k["period_candidates"])
    fr = rep["friedman"]
    print(f"FRIEDMAN Kamm={fr['peaks']}  fundamental={fr['fundamental']}  Ein-Zahl-Schätzung="
          + (f"{fr['single_number_estimate']:.2f}" if fr["single_number_estimate"] is not None else "–"))
    pn = rep["period_null"]
    print(f"NULLMODELL Periode: max Überschuss={pn['max_excess']:.5f}, p_global={pn['p_global']:.4g} ({pn['n_perm']} Permutationen, Seed {pn['seed']})")
    m = rep["markov"]
    print(f"MARKOV   Fenster={m['window']} Zustände={m['states']} H(next)={m['entropy_next_bits']:.4f} "
          f"H(next|Fenster)={m['conditional_entropy_bits']:.4f} Gewinn={m['information_gain_bits']:.4f} Bit  "
          f"χ²={m['chi2_independence']:.2f} (dof {m['chi2_dof']}, p={m['chi2_p']:.3g})  Perm-p={m['perm_p_information_gain']:.4g}")
    v = rep["vernam"]
    line = f"VERNAM   Läufe={v['runs']} Kompression/Zufall={v['compression_ratio']:.3f}"
    if "template" in v:
        line += f"  Muster={''.join(v['template']) if all(len(t) == 1 for t in v['template']) else v['template']} Deckung={v['coverage']:.3f} (Perm-p={v['perm_p_coverage']:.4g})"
    if "linear_complexity" in v:
        line += f"  lineare Komplexität={v['linear_complexity']} (Zufall ~{v['linear_complexity_random']:.0f})"
    print(line)
    for n, e in rep.get("erweiterungen", {}).items():
        print(f"METHODE  {n}: Statistik={e['statistik']:.5g} Perm-p={e['perm_p']:.4g} (Bonferroni {e['perm_p_bonferroni']:.4g})"
              + (f"  {e['details']}" if "details" in e else ""))
    print("LESART  ", rep["verdict"])


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add_in(p):
        p.add_argument("path", help="Datei mit Symbolen oder '-' für stdin")
        p.add_argument("--chars", action="store_true", help="jedes Zeichen ist ein Symbol")
        p.add_argument("--json", help="Ergebnis zusätzlich als JSON-Datei schreiben")

    p = sub.add_parser("report", help="alles: Häufigkeit, Kasiski, Friedman, Markov, Vernam, Nullmodell")
    add_in(p)
    p.add_argument("--lmax", type=int, default=21)
    p.add_argument("--window", type=int, default=1)
    p.add_argument("--perm", type=int, default=199)
    p.add_argument("--seed", type=int, default=0)
    p = sub.add_parser("freq", help="Frequenzanalyse")
    add_in(p)
    p = sub.add_parser("period", help="Kasiski + Friedman mit Look-elsewhere-Nullmodell")
    add_in(p)
    p.add_argument("--lmax", type=int, default=21)
    p.add_argument("--perm", type=int, default=199)
    p.add_argument("--seed", type=int, default=0)
    p = sub.add_parser("markov", help="Markov-Fläche über Hash-Fenster")
    add_in(p)
    p.add_argument("--window", type=int, default=1)
    p.add_argument("--perm", type=int, default=199)
    p.add_argument("--seed", type=int, default=0)
    p = sub.add_parser("symbolize", help="Zahlenspalte -> Signaturwort (sign/diff/bin)")
    p.add_argument("path")
    p.add_argument("--column", type=int, default=0, help="Spalte (0-basiert) bei CSV/Leerzeichen")
    p.add_argument("--mode", choices=["sign", "diff", "bin"], default="sign")
    p.add_argument("--bins", type=int, default=4)
    p.add_argument("--tol", type=float, default=0.0)
    p = sub.add_parser("spektrum", help="reelle Folge (z. B. Feldsignal): Periodogramm und Fisher-g mit exakter Nullverteilung")
    p.add_argument("path")
    p.add_argument("--column", type=int, default=0)
    p.add_argument("--top", type=int, default=5)
    p.add_argument("--json")
    p = sub.add_parser("pipeline", help="Persistenz-Kette: Kasiski -> Hash -> Markov -> Bombe/Sieb -> Menü-Auslese -> Newton")
    p.add_argument("path", help="Symbolstrom, oder mit --werte eine Zahlenspalte")
    p.add_argument("--chars", action="store_true")
    p.add_argument("--werte", action="store_true", help="Datei enthält Zahlen: symbolisieren (--mode/--bins), Newton auf den Zahlen")
    p.add_argument("--column", type=int, default=0)
    p.add_argument("--mode", choices=["sign", "diff", "bin"], default="bin")
    p.add_argument("--bins", type=int, default=4)
    p.add_argument("--gedaempft", action="store_true", help="zusätzlich gedämpfte Schwingung anpassen (γ, ω₀, Q)")
    p.add_argument("--null", choices=["perm", "markov"], default="perm",
                   help="Nullmodell für das Sieb; 'markov' bei korrelierten Signalen (rotes Rauschen)")
    p.add_argument("--lmax", type=int, default=21)
    p.add_argument("--window", type=int, default=1)
    p.add_argument("--alpha", type=float, default=0.01)
    p.add_argument("--perm", type=int, default=199)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--json")
    p = sub.add_parser("newton", help="Newton-Nachschärfung einer schon gewählten Periode (reelle Folge)")
    p.add_argument("path")
    p.add_argument("--column", type=int, default=0)
    p.add_argument("--start-periode", type=float, required=True, help="aus dem vorherigen Schritt gewählte Periode")
    p.add_argument("--gedaempft", action="store_true")
    p.add_argument("--json")
    p = sub.add_parser("chance", help="Zufalls-/Look-elsewhere-Abschätzung (k235)")
    p.add_argument("--p", type=float, nargs="*", help="Einzelwahrscheinlichkeiten belegter Suchen")
    p.add_argument("--observed", type=int)
    p.add_argument("--p-single", type=float)
    p.add_argument("--trials", type=int)
    p.add_argument("--json")

    a = ap.parse_args(argv)
    out: dict
    if a.cmd == "symbolize":
        text = sys.stdin.read() if a.path == "-" else open(a.path, encoding="utf-8").read()
        vals = []
        for line in text.splitlines():
            cells = [c for c in re.split(r"[\s,;]+", line.strip()) if c]
            if len(cells) > a.column:
                try:
                    vals.append(float(cells[a.column]))
                except ValueError:
                    continue
        print(" ".join(symbolize(vals, a.mode, a.bins, a.tol)))
        return 0
    if a.cmd == "spektrum":
        sp = load_methods()["spektrum"]
        text = sys.stdin.read() if a.path == "-" else open(a.path, encoding="utf-8").read()
        vals = []
        for line in text.splitlines():
            cells = [c for c in re.split(r"[\s,;]+", line.strip()) if c]
            if len(cells) > a.column:
                try:
                    vals.append(float(cells[a.column]))
                except ValueError:
                    continue
        pw = sp.periodogram_numeric(vals)
        n = len(vals)
        m = (n - 1) // 2
        g, k = sp.fisher_g(pw)
        top = sorted(range(1, m + 1), key=lambda j: -pw[j])[:a.top]
        out = {"N": n, "m": m, "g": g, "k": k, "periode": n / k if k else None,
               "fisher_p_exakt_gauss": sp.fisher_g_pvalue(g, m),
               "top": [{"k": j, "periode": n / j, "anteil": pw[j] / sum(pw[1:m + 1])} for j in top]}
        print(f"N={n}  m={m}  Fisher g={g:.5f} bei k={k} (Periode {out['periode']:.4g})  p={out['fisher_p_exakt_gauss']:.4g} "
              f"(exakt unter unabhängigem Gauß-Rauschen)")
        for e in out["top"]:
            print(f"  k={e['k']:4d}  Periode={e['periode']:.4g}  Anteil={e['anteil']:.4f}")
        if a.json:
            with open(a.json, "w", encoding="utf-8") as fh:
                json.dump(out, fh, ensure_ascii=False, indent=1)
        return 0
    if a.cmd in ("pipeline", "newton"):
        import persistenz as pz
        if a.cmd == "newton" or a.werte:
            vals = read_values(a.path, a.column)
        if a.cmd == "newton":
            out = pz.newton_frequenz(vals, a.start_periode)
            if a.gedaempft:
                out["gedaempft"] = pz.newton_gedaempft(vals, out["omega"])
            print(json.dumps({k: v for k, v in out.items() if k != "verlauf"}, ensure_ascii=False, indent=1))
        else:
            stream = symbolize(vals, a.mode, a.bins) if a.werte else read_stream(a.path, chars=a.chars)
            out = pz.pipeline(stream, werte=vals if a.werte else None, lmax=a.lmax, window=a.window, alpha=a.alpha,
                              n_perm=a.perm, seed=a.seed, gedaempft=a.gedaempft, null=a.null)
            pz.print_pipeline(out)
        if a.json:
            with open(a.json, "w", encoding="utf-8") as fh:
                json.dump(out, fh, ensure_ascii=False, indent=1, default=str)
        return 0
    if a.cmd == "chance":
        out = chance_estimate(a.p, a.observed, a.p_single, a.trials)
        if "A" in out:
            A = out["A"]
            print(f"TEIL A  erwartete Treffer Σp={A['expected_hits']:.3f}  P(alle)={A['P_all']:.4g}"
                  + (f"  P(≥{A['observed']})={A['P_at_least_observed']:.4g}" if "observed" in A else ""))
        if "B" in out:
            B = out["B"]
            print(f"TEIL B  p={B['p_single']:.4g} bei {B['trials']} Versuchen: Bonferroni {B['bonferroni']:.4g}, "
                  f"Šidák {B['sidak']:.4g}, erwartet gleich gute {B['expected_equally_good']:.3g}")
    else:
        stream = read_stream(a.path, chars=a.chars)
        if a.cmd == "report":
            out = full_report(stream, lmax=a.lmax, window=a.window, n_perm=a.perm, seed=a.seed)
            _print_report(out)
        elif a.cmd == "freq":
            out = frequency_report(stream)
            print(json.dumps(out, ensure_ascii=False, indent=1))
        elif a.cmd == "period":
            fr = friedman_scan(stream, lmax=a.lmax)
            dist = kasiski_distances(stream)
            out = {"kasiski": {"top_distances": dist.most_common(6),
                               "period_candidates": kasiski_period_candidates(dist, kmax=a.lmax)},
                   "friedman": fr, "period_null": best_period_pvalue(stream, a.lmax, a.perm, a.seed)}
            print("KASISKI ", out["kasiski"])
            for L, v in fr["rows"]:
                mark = " <== fundamental" if L == fr["fundamental"] else (" (Kamm)" if L in fr["peaks"] else "")
                print(f"  L={L:3d}  Spalten-IC={v:.5f}{mark}")
            print("NULLMODELL", out["period_null"])
        else:  # markov
            mk = markov_surface(stream, m=a.window)
            _, p = permutation_pvalue(stream, lambda s: markov_surface(s, m=a.window)["information_gain_bits"],
                                      n_perm=a.perm, seed=a.seed)
            out = mk | {"perm_p_information_gain": p}
            print(json.dumps({k: v for k, v in out.items() if k != "table"}, ensure_ascii=False, indent=1))
    if getattr(a, "json", None):
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(out, fh, ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
