#!/usr/bin/env python3
# k992: H717 — c-Status-Sonde (Audit + leichte Numerik), v5-r231.
# Vorab: Vorab_H717_c_Status_Sonde.md (Commit 900c9389, vor der Rechnung).
# Gegenprobe: k992b_gegenprobe.py (mpmath 50, umgekehrte Traversale).
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

# ---------------- K0: Register + Numerik ----------------
reg = json.load(open(REG, encoding='utf-8'))
ms = reg.get('model_state', [])
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
classes = {}
for m in ms:
    classes[m.get('class', '?')] = classes.get(m.get('class', '?'), 0) + 1

def dep_keys(e):
    d = e.get('depends_on', '')
    if isinstance(d, list):
        return [str(x) for x in d]
    return [p.strip() for p in re.split(r'[,;]', str(d)) if p.strip()]

graph = {}
for e in entries:
    blocks = [k for k in dep_keys(e) if k in deps]
    sets = []
    for b in blocks:
        sets.extend(deps[b].get('set', []) or [])
    graph[e['id']] = sorted(set(sets))
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
all_set = sorted({s for g in graph.values() for s in g})
load_bearing = sorted({s for s in all_set if any(t.lower() in s.lower() for t in BETA_TOKENS)})

from mpmath import mp, mpf, pi as mpi, atan as matan, tan as mtan, cos as mcos, sin as msin
mp.dps = 50
PHI = mpf('0.0395773407')
RHO_STAR = mpf('0.0793204104')
chi = matan(1)
tan_2phi = mtan(2 * PHI)
diff_rho = abs(tan_2phi - RHO_STAR)
# Identitaet und Paritaets-Reinheit (H169d)
def lhs(c, delta):
    return -mcos(2 * (delta - matan(c)))
def rhs(c, delta):
    return ((c * c - 1) * mcos(2 * delta) - 2 * c * msin(2 * delta)) / (1 + c * c)
samples = [(mpf('0.5'), mpf('0.3')), (mpf('1'), mpf('0.7')), (mpf('-1'), mpf('1.1')),
           (mpf('0'), mpf('0.9')), (mpf('2'), mpf('0.45'))]
diff_ident = max(abs(lhs(c, d) - rhs(c, d)) for c, d in samples)
parity_cos_c1 = abs((1 * 1 - 1) / (1 + 1))          # cos-Koeffizient bei c = +-1
parity_sin_c0 = abs(-2 * 0 / (1 + 0))              # sin-Koeffizient bei c = 0
mixed_cos_c05 = abs((mpf('0.25') - 1) / (1 + mpf('0.25')))   # beide != 0 bei c = 1/2
mixed_sin_c05 = abs(-2 * mpf('0.5') / (1 + mpf('0.25')))
delta_e_back = mpi / 12 - mpf('0.5') * matan(RHO_STAR)
DELTA_E = mpi / 12 - PHI
diff_back = abs(delta_e_back - DELTA_E)

k0 = {'entries_27': len(entries) == 27, 'blocks_15': len(deps) == 15,
      'model_state_21': len(ms) == 21, 'set_items_44': set_items == 44,
      'classes_ok': classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
                     and classes.get('derived', 0) == 3,
      'load_bearing_7': len(load_bearing) == 7,
      'chi_pi4': abs(chi - mpi / 4) <= mpf('1e-40'),
      'rho_ok': diff_rho <= mpf('1e-7'),
      'ident_ok': diff_ident <= mpf('1e-30'),
      'parity_c1': parity_cos_c1 <= mpf('1e-40'),
      'parity_c0': parity_sin_c0 <= mpf('1e-40'),
      'mixed_c05': mixed_cos_c05 > 0 and mixed_sin_c05 > 0,
      'back_ok': diff_back <= mpf('1e-9')}
say('== K0: Register + Numerik ==')
for k, v in k0.items():
    say(f'  {k}: {v}')
say(f'  chi = arctan(1) = {mp.nstr(chi, 12)}; tan(2 phi) = {mp.nstr(tan_2phi, 12)}; rho* = {mp.nstr(RHO_STAR, 10)}; |diff| = {mp.nstr(diff_rho, 4)}')
say(f'  Paritaet: |cos-Koeff bei c=+-1| = {mp.nstr(parity_cos_c1, 2)}, |sin-Koeff bei c=0| = {mp.nstr(parity_sin_c0, 2)}, c=1/2 gemischt: {bool(k0["mixed_c05"])}')
say(f'  delta_e aus rho* rueckwaerts = {mp.nstr(delta_e_back, 12)}; |diff zu pi/12 - phi| = {mp.nstr(diff_back, 4)}')
K0_pass = all(k0.values())
say(f'  K0_pass = {1 if K0_pass else 0}')

# ---------------- H717a: Fundstellen ----------------
FUND = [
 ('h166_dipol', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h166/Ergebnis_H166_Phase_der_Nebendiagonale.md', r'Dipol'),
 ('h167a_oktant', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md', r'allein den Oktant'),
 ('h167b_ordnung6', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md', r'Ordnung 6 wählt|wählt zwischen ihnen|Erst Ordnung 6|die Skala wählt den Zweig'),
 ('h167c_rho', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md', r'0,0793204104'),
 ('h167d1_kandidaten', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md', r'42 Kandidaten'),
 ('h168a_zweige', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', r'c = 1: π/12, π/4'),
 ('h168_coffen', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', r'warum c = 0 und 1'),
 ('h168_h99', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', r'Alles steht unter H99'),
 ('h169a_projektor', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', r'erzwingt c = 1 nicht'),
 ('h169d_parity', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', r'feste Parität'),
 ('h169e_vorzeichen', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', r'nicht festgelegt'),
 ('h170_isteil', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md', r'Imaginärteil'),
 ('h170_beinahe', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md', r'Beinahe-Treffer|7·10⁻⁴'),
 ('k278_r42', 'notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k278/README.md', r'Prüfen, ob r42 die Ladungsmischung a festlegt'),
 ('wiki_h169', 'wiki/Offene-Probleme.md', r'\*\*Test H169'),
 ('wiki_h170', 'wiki/Offene-Probleme.md', r'\*\*Test H170'),
]
say('')
say(f'== H717a: Fundstellen ({len(FUND)}) ==')
funds = {}
for name, rel, pat in FUND:
    path = os.path.join(ROOT, rel)
    hit, quote = False, ''
    if os.path.exists(path):
        txt = open(path, encoding='utf-8').read()
        m = re.search(pat, txt)
        if m:
            hit = True
            a, b = max(0, m.start() - 250), min(len(txt), m.end() + 250)
            quote = txt[a:b].replace('\n', ' ')
    funds[name] = {'file': rel, 'hit': hit, 'quote': quote[:400]}
    say(f'  {name}: {"OK" if hit else "FEHLT"}')
n_fund_resolved = sum(1 for f in funds.values() if f['hit'])
say(f'  aufgeloest: {n_fund_resolved}/{len(FUND)}')

# ---------------- H717b: c-Kette (11 Knoten) ----------------
NODES = [
 ('r42_lesart', 'widerlegt', 'Projektor 1/2(1+iL_e7) erzwingt c=1 nicht; Lesart zurueckgenommen (H169a)'),
 ('paritaetsklassen', 'hergeleitet', 'c=0/+-1 = die Faelle fester sigma-Paritaet des Spin-1-Terms (H169d)'),
 ('istepp', 'hergeleitet', '-i: Schritt neutraler->geladener Term; Real-/Imaginaerteil (H170)'),
 ('sektorverschiebung', 'hergeleitet', 'H99-Verschiebung pi/12 ist der Paritaetstausch (H169)'),
 ('realisierungswahl', 'offen', 'warum der geladene Sektor C-sigma-symmetrisch ist / den Imaginaerteil liest (H169/H170)'),
 ('oktant', 'hergeleitet', 'Oktant pi/12 aus c=1 + Spin-1-Term (H167a)'),
 ('zweigwahl', 'hergeleitet', 'Zweig pi/12/pi/4 durch Ordnung 6, die Skala (H167b)'),
 ('rho_verhaeltnis', 'offen', 'was rho = alpha/alpha-prime festlegt: 42 Kandidaten, 0 Treffer (H167d1)'),
 ('x_versatz', 'gemessen', 'Versatz x = pi/12 - delta_e, gemessen +0,445 sigma an H158d (H716-Kette)'),
 ('rho_tan2x', 'identitaet', 'rho* = tan 2x (H167d2/H169e; numerisch bestuetigt)'),
 ('h99_ueberbau', 'set', 'Brannen-Form fuer Neutrinos (H99); alles steht unter H99 (H168)'),
]
say('')
say('== H717b: c-Kette ==')
cls_count = {}
for nid, cls, note in NODES:
    cls_count[cls] = cls_count.get(cls, 0) + 1
    say(f'  {nid}: {cls} | {note[:88]}')
say(f'  Verteilung: {cls_count}; klassifiziert {len(NODES)}/{len(NODES)}')

# ---------------- H717c: Antwort ----------------
say('')
say('== H717c: Antwort ==')
h169_volltext = open(os.path.join(ROOT, 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md'), encoding='utf-8').read()
widerlegt_zitat = funds['h169a_projektor']['hit'] and 'zurückgenommen' in h169_volltext
say(f'  (i) r42-Lesart widerlegt und zurueckgenommen: {widerlegt_zitat} (H169a-Zitat)')
say(f'  (ii) Paritaetsklassen hergeleitet: {funds["h169d_parity"]["hit"]} (H169d); -i-Schritt: {funds["h170_isteil"]["hit"]} (H170);')
say(f'      Sektorverschiebung = Paritaetstausch (H169).')
say(f'  (iii) Drei Reste benannt: Realisierungswahl ({funds["wiki_h170"]["hit"]}: wiki-Zeile „warum der geladene Sektor den Imaginaerteil liest"),')
say(f'      rho-Festlegung ({funds["h167d1_kandidaten"]["hit"]}: 42 Kandidaten 0 Treffer), Versatz x ({funds["h168_coffen"]["hit"]} / H716).')
say(f'  (iv) H99-Ueberbau: {funds["h168_h99"]["hit"]} („Alles steht unter H99") — tragende Setzung.')
say(f'  (v) Dokumentations-Lage: wiki-Offene-Probleme-Zeilen H167-H170 vorhanden ({funds["wiki_h169"]["hit"]}, {funds["wiki_h170"]["hit"]});')
say(f'      die Reste sind dort bereits scharf benannt — kein Dokumentations-Gap; neu ist die Verknuepfung mit der H716-x-Kette.')

# ---------------- H717d: negative Kontrolle ----------------
say('')
say('== H717d: negative Kontrolle ==')
say(f'  (i) H167d1: 42 Kandidaten, 0 Treffer: {funds["h167d1_kandidaten"]["hit"]}')
say(f'  (ii) H169e: Vorzeichen nicht festgelegt (Spiegelzweige): {funds["h169e_vorzeichen"]["hit"]}')
say(f'  (iii) H170: Beinahe-Treffer beta_sym 7e-4 als Gleichung ausgeschlossen: {funds["h170_beinahe"]["hit"]}')
say(f'  (iv) Numerik: tan(2 phi) = {mp.nstr(tan_2phi, 10)} vs rho* = {mp.nstr(RHO_STAR, 10)} (|diff| = {mp.nstr(diff_rho, 3)} <= 1e-7: {diff_rho <= mpf("1e-7")})')
n_neg = sum(bool(funds[k]['hit']) for k in ('h167d1_kandidaten', 'h169e_vorzeichen', 'h170_beinahe'))

# ---------------- key values ----------------
say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
say(f'K0_pass = {f10(1 if K0_pass else 0)}')
say(f'chi_val = {f10(float(chi))}')
say(f'tan_2phi = {f10(float(tan_2phi))}')
say(f'diff_rho = {f10(float(diff_rho))}')
say(f'diff_ident = {f10(float(diff_ident))}')
say(f'parity_cos_c1 = {f10(float(parity_cos_c1))}')
say(f'parity_sin_c0 = {f10(float(parity_sin_c0))}')
say(f'mixed_cos_c05 = {f10(float(mixed_cos_c05))}')
say(f'mixed_sin_c05 = {f10(float(mixed_sin_c05))}')
say(f'delta_e_back = {f10(float(delta_e_back))}')
say(f'diff_back = {f10(float(diff_back))}')
say(f'n_fundstellen = {f10(len(FUND))}')
say(f'n_fund_resolved = {f10(n_fund_resolved)}')
say(f'n_nodes = {f10(len(NODES))}')
say(f'n_widerlegt = {f10(cls_count.get("widerlegt", 0))}')
say(f'n_hergeleitet = {f10(cls_count.get("hergeleitet", 0))}')
say(f'n_offen = {f10(cls_count.get("offen", 0))}')
say(f'n_gemessen = {f10(cls_count.get("gemessen", 0))}')
say(f'n_identitaet = {f10(cls_count.get("identitaet", 0))}')
say(f'n_set = {f10(cls_count.get("set", 0))}')
say(f'widerlegt_zitat = {f10(1 if widerlegt_zitat else 0)}')
say(f'n_neg_kontrollen = {f10(n_neg)}')
say(f'n_load_bearing = {f10(len(load_bearing))}')

with open(os.path.join(HERE, 'k992_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': {k: bool(v) for k, v in k0.items()}, 'K0_pass': K0_pass,
         'numerik': {'chi': str(chi), 'tan_2phi': str(tan_2phi), 'diff_rho': str(diff_rho),
                     'diff_ident': str(diff_ident), 'delta_e_back': str(delta_e_back), 'diff_back': str(diff_back)},
         'fundstellen': funds, 'nodes': [{'id': n[0], 'class': n[1], 'note': n[2]} for n in NODES],
         'antwort': {'widerlegt_zitat': widerlegt_zitat, 'n_neg': n_neg}}
with open(os.path.join(HERE, 'k992_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
print('FERTIG', flush=True)
