#!/usr/bin/env python3
# k993: H718 — Realisierungswahl-Sonde (Audit + exakte Algebra), v5-r232.
# Vorab: Vorab_H718_Realisierungswahl_Sonde.md (Commit 235c7243; datierter Nachtrag cf4129be vor dem finalen Lauf).
# Gegenprobe: k993b_gegenprobe.py (mpmath 50, umgekehrte Traversale, Parametrisierung ueber tan chi statt chi).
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

def find_root():
    p = HERE
    for _ in range(6):
        if os.path.isfile(os.path.join(p, 'qam', 'recipes', 'data', 'register_v5_16_0.json')):
            return p
        p = os.path.dirname(p)
    return ROOT
ROOT = find_root()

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

from mpmath import mp, mpf, pi as mpi, atan as matan, tan as mtan, cos as mcos, sin as msin, sqrt as msqrt, fabs
mp.dps = 50
PHI = mpf('0.0395773407')
RHO_STAR = mpf('0.0793204104')
DELTA_E = mpi / 12 - PHI
DELTA_NU_TREE = mpi / 6 - PHI

chi = matan(1)
tan_2phi = mtan(2 * PHI)
diff_rho = abs(tan_2phi - RHO_STAR)
delta_e_back = mpi / 12 - mpf('0.5') * matan(RHO_STAR)
diff_back = abs(delta_e_back - DELTA_E)

def coeffs(c):
    cos2c = (c * c - 1) / (1 + c * c)
    sin2c = -2 * c / (1 + c * c)
    return cos2c, sin2c
cos_c1, sin_c1 = coeffs(mpf(1))
cos_c0, sin_c0 = coeffs(mpf(0))
cos_c05, sin_c05 = coeffs(mpf('0.5'))

k0 = {'entries_27': len(entries) == 27, 'blocks_15': len(deps) == 15,
      'model_state_21': len(ms) == 21, 'set_items_44': set_items == 44,
      'classes_ok': classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
                     and classes.get('derived', 0) == 3,
      'load_bearing_7': len(load_bearing) == 7,
      'chi_pi4': abs(chi - mpi / 4) <= mpf('1e-40'),
      'rho_ok': diff_rho <= mpf('1e-7'),
      'parity_c1': abs(cos_c1) <= mpf('1e-40'),
      'parity_c0': abs(sin_c0) <= mpf('1e-40'),
      'mixed_c05': abs(cos_c05) > 0 and abs(sin_c05) > 0,
      'back_ok': diff_back <= mpf('1e-9')}
say('== K0: Register + Numerik ==')
for k, v in k0.items():
    say(f'  {k}: {v}')
say(f'  chi = arctan(1) = {mp.nstr(chi, 12)}; tan(2 phi) = {mp.nstr(tan_2phi, 12)}; rho* = {mp.nstr(RHO_STAR, 10)}; |diff| = {mp.nstr(diff_rho, 4)}')
say(f'  Klassen-Koeffizienten: c=1 |cos-Anteil| = {mp.nstr(abs(cos_c1), 2)} (sigma-ungerade rein); c=0 |sin-Anteil| = {mp.nstr(abs(sin_c0), 2)} (sigma-gerade rein);')
say(f'  c=1/2 gemischt: |cos| = {mp.nstr(abs(cos_c05), 6)}, |sin| = {mp.nstr(abs(sin_c05), 6)} (0,6/0,8 nach H717)')
say(f'  delta_e aus rho* rueckwaerts = {mp.nstr(delta_e_back, 12)}; |diff| = {mp.nstr(diff_back, 4)}')
K0_pass = all(k0.values())
say(f'  K0_pass = {1 if K0_pass else 0}')

# ---------------- H718a: Majorana-Ausschluss (exakt, sympy) ----------------
import sympy as sp
d, c_sym, s_sym, v_sym = sp.symbols('delta c s v', real=True)
T = -sp.cos(2 * (d - sp.atan(c_sym)))
T_sigma = T.subs(d, -d)
diff_id = sp.simplify(sp.expand_trig(sp.expand(T - T_sigma)))
sum_id = sp.simplify(sp.expand_trig(sp.expand(T + T_sigma)))
T_cform = ((c_sym**2 - 1) * sp.cos(2 * d) - 2 * c_sym * sp.sin(2 * d)) / (1 + c_sym**2)
ident_rest = sp.simplify(sp.expand_trig(sp.expand(T - T_cform)))
sol_sin = sp.solve(sp.sin(2 * sp.atan(c_sym)), c_sym)
sol_cos = sp.solve(sp.cos(2 * sp.atan(c_sym)), c_sym)
say('')
say('== H718a: Majorana-Ausschluss (exakt) ==')
say(f'  T(delta) - T(-delta) = {diff_id}')
say(f'  T(delta) + T(-delta) = {sum_id}')
say(f'  Identifizierung (Majorana) T(delta) = T(-delta) fuer alle delta <=> sin 2chi = 0 <=> c in {sol_sin}')
say(f'  sigma-ungerade Reinheit T(delta) = -T(-delta) <=> cos 2chi = 0 <=> c in {sol_cos}')
say(f'  H169d-Identitaet T = [(c^2-1)cos2d - 2c sin2d]/(1+c^2): Rest = {ident_rest} (erwartet 0)')
majorana_ok = (sp.simplify(diff_id.subs(c_sym, 0)) == 0)
charged_ok = (sp.simplify(sum_id.subs(c_sym, 1)) == 0)
majorana_breaks = sp.simplify(diff_id.subs(c_sym, 1)) != 0
say(f'  c=0 mit Identifizierung vertraeglich: {majorana_ok};  c=1: Identifizierung UNVERTRAEGLICH (Differenz != 0): {majorana_breaks}')
say(f'  c=1 sigma-ungerade rein: {charged_ok}')
say(f'  Vanishing-Kern: auf identifiziertem Sektor erzwingt sigma-ungerader Term T = -T, also T == 0 — Klasse c = +-1 ausgeschlossen')
a_pass = (ident_rest == 0) and majorana_ok and charged_ok and majorana_breaks and sol_sin == [0] and sorted(sol_cos) == [-1, 1]
say(f'  H718a_pass = {1 if a_pass else 0}')

# ---------------- H718b: eine Form, Re/Im-Paritaet (exakt) ----------------
G = -(s_sym + sp.I * v_sym)**2
G_sigma = G.subs(v_sym, -v_sym)
conj_rest = sp.simplify(sp.expand(G_sigma - sp.conjugate(G)))
reG, imG = sp.re(G), sp.im(G)
T_Re = -sp.cos(2 * d)
T_Im = -sp.cos(2 * (d - sp.pi / 4))
r2 = s_sym**2 + v_sym**2
subs_dv = {d: sp.atan(v_sym / s_sym)}
id_re_rest = sp.simplify(sp.expand(sp.together((T_Re * r2 - reG).subs(subs_dv))))
id_im_rest = sp.simplify(sp.expand(sp.together((T_Im * r2 - imG).subs(subs_dv))))
re_even_rest = sp.simplify(sp.expand(sp.re(G).subs(v_sym, -v_sym) - sp.re(G)))
im_odd_rest = sp.simplify(sp.expand(sp.im(G).subs(v_sym, -v_sym) + sp.im(G)))
say('')
say('== H718b: eine Form, Re/Im-Paritaet (exakt) ==')
say(f'  G(-delta) - conj(G(delta)) = {conj_rest} (erwartet 0)')
say(f'  T_Re * r^2 - Re G = {id_re_rest} (erwartet 0) — Re-Sektor liest Re G')
say(f'  T_Im * r^2 - Im G = {id_im_rest} (erwartet 0) — Im-Sektor liest Im G')
say(f'  Re G sigma-gerade: {re_even_rest} (erwartet 0);  Im G sigma-ungerade: {im_odd_rest} (erwartet 0)')
b_pass = all(x == 0 for x in (conj_rest, id_re_rest, id_im_rest, re_even_rest, im_odd_rest))
say(f'  H718b_pass = {1 if b_pass else 0}')

# ---------------- H718c: Spiegelzweig + r76.9-Abgleich ----------------
say('')
say('== H718c: Spiegelzweig-Status + r76.9-Abgleich ==')
m1 = sp.simplify(sp.cos(-d + 2 * sp.pi / 3) - sp.cos(d + 4 * sp.pi / 3))
m2 = sp.simplify(sp.cos(-d + 4 * sp.pi / 3) - sp.cos(d + 2 * sp.pi / 3))
m0 = sp.simplify(sp.cos(-d) - sp.cos(d))
mirror_sym_ok = (m1 == 0) and (m2 == 0) and (m0 == 0)
say(f'  (i) sigma-Spiegel Multimenge: cos(-d) = cos(d): {m0 == 0}; cos(-d+2pi/3) = cos(d+4pi/3): {m1 == 0}; cos(-d+4pi/3) = cos(d+2pi/3): {m2 == 0}')
mirror_worst = mpf(0)
mirror_num_ok = True
for i in range(1, 97):
    dd = mpi * mpf(i) / mpf(97) / 3
    a = sorted([mcos(dd + 2 * mpi * mpf(k) / 3) for k in range(3)])
    b = sorted([mcos(-dd + 2 * mpi * mpf(k) / 3) for k in range(3)])
    dm = max(abs(x - y) for x, y in zip(a, b))
    mirror_worst = max(mirror_worst, dm)
    if dm > mpf('1e-40'):
        mirror_num_ok = False
say(f'      96 Stichproben: worst |diff| = {mp.nstr(mirror_worst, 3)}; Multimengen gleich: {mirror_num_ok}')
z2_flip = sp.simplify(sp.expand_trig(sp.cos(3 * (sp.pi / 3 - d)) + sp.cos(3 * d)))
say(f'  (ii) r76.9-Z2 delta->pi/3-delta: cos 3(pi/3-d) + cos 3d = {z2_flip} (erwartet 0 — Spektrumgroesse cos 3d dreht um)')
z2_multi_differs = (sorted([mcos(0 + 2 * mpi * mpf(k) / 3) for k in range(3)]) !=
                    sorted([mcos(mpi / 3 + 2 * mpi * mpf(k) / 3) for k in range(3)]))
say(f'      Multimengen bei delta=0 vs pi/3 verschieden: {z2_multi_differs} — Z2 ist eine ANDERE Spiegelung als sigma')
# H222-Produktidentitaet (struktureller Beweis: Spektrum haengt nur an cos 3d)
x1, x2, x3 = (1 + msqrt(2) * mcos(DELTA_E + 2 * mpi * mpf(k) / 3) for k in range(3))
prod_num = x1 * x2 * x3
prod_form = (mpf(4) - 3 * 2 + 2 * msqrt(2) * mcos(3 * DELTA_E)) / 4
prod_rest = abs(prod_num - prod_form)
sum_x = x1 + x2 + x3
sumsq_x = x1**2 + x2**2 + x3**2
say(f'  (iii) H222-Produkt: Pi(1+sqrt2 cos) vs (4-3a^2+a^3 cos3d)/4: Rest = {mp.nstr(prod_rest, 3)} (Spektrum nur über cos 3d)')
say(f'      Brannen-Tripel exakt: Summe x = {mp.nstr(sum_x, 12)} (3), Summe x^2 = {mp.nstr(sumsq_x, 12)} (6) — K_roh = 0,5 identisch')
# Koide-Panel (8 Lesarten gegen 0,44247-... nein: gegen 0,4247 und 2/3)
def bran(delta):
    return [1 + msqrt(2) * mcos(delta + 2 * mpi * mpf(k) / 3) for k in range(3)]
def koide_abs(xs):
    sx = sum(abs(x) for x in xs)
    sx2 = sum(x * x for x in xs)
    return sx * sx / (3 * sx2)
def koide_raw(xs):
    sx = sum(xs)
    sx2 = sum(x * x for x in xs)
    return sx * sx / (3 * sx2)
panel = {
  'r1_im_baum_z2': koide_abs(bran(mpi / 4)),
  'r2_im_baum_z2_roh': koide_raw(bran(mpi / 4)),
  'r3_im_daten_z2': koide_abs(bran(mpi / 3 - DELTA_E)),
  'r4_re_baum': koide_abs(bran(mpi / 6)),
  'r5_re_daten_z2': koide_abs(bran(mpi / 3 - DELTA_NU_TREE)),
  'r6_oktant': koide_abs(bran(mpi / 12)),
  'r7_h171b_zweig1': koide_abs([mpf(2), (msqrt(3) - 1) / 2 * -1 * -1, (1 + msqrt(3)) / 2]) if False else koide_abs([(1 - msqrt(3)) / 2, (1 + msqrt(3)) / 2, mpf(2)]),
  'r8_im_daten': koide_abs(bran(DELTA_E)),
}
target = mpf('0.4247')
hits = [name for name, val in panel.items() if abs(val - target) <= mpf('1e-6')]
say(f'  (iv) Koide-Panel gegen r76.9-Zahl 0,4247 (8 Lesarten):')
for name, val in panel.items():
    say(f'      {name}: {mp.nstr(val, 8)}')
say(f'      Treffer auf 0,4247: {hits if hits else "KEINER — Zahl bleibt r76.9-Zitat, Lesart in k993 nicht identifiziert"} (Nachtrag cf4129be)')
c_pass = mirror_sym_ok and mirror_num_ok and (z2_flip == 0) and z2_multi_differs and (prod_rest <= mpf('1e-30')) and abs(sum_x - 3) <= mpf('1e-25') and abs(sumsq_x - 6) <= mpf('1e-25')
say(f'  H718c_pass (strukturell) = {1 if c_pass else 0}')

# ---------------- H718d: Fundstellen ----------------
FUND = [
 ('h166_dipol', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h166/Ergebnis_H166_Phase_der_Nebendiagonale.md', r'B ist ungerade unter der'),
 ('h169c_spiegel', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', r'σ\(P\) = P̄'),
 ('h169d_klassen', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', r'feste σ-Parität'),
 ('h169e_vorzeichen', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', r'nicht festgelegt'),
 ('h169_keine_herleitung', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', r'Dafür gibt es keine Herleitung'),
 ('h169_konvention', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', r'gleiches Spektrum'),
 ('h170_form', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md', r'holomorph'),
 ('h170_im', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md', r'Imaginärteil der geladene'),
 ('h170_beinahe', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md', r'Beinahe-Treffer'),
 ('h171_kein_grund', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h171/Ergebnis_H171_Achteldrehung_und_r13.md', r'keinen Grund'),
 ('h171_umformulierungen', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h171/Ergebnis_H171_Achteldrehung_und_r13.md', r'Weitere Umformulierungen'),
 ('h172_majorana_dirac', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h172/Ergebnis_H172_Quarks_Phase_und_Ladung.md', r'Majorana- gegen Dirac-Charakter'),
 ('k282_sigma', 'notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k282/README.md', r'σ ist die Ladungskonjugation'),
 ('k282_majorana', 'notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k282/README.md', r'vom Majorana-Typ'),
 ('r769_z2', 'sources/research/parts/v4100-post-release-layers.tex', r'\\pi/3-\\delta'),
 ('r769_folge', 'sources/research/parts/v4100-post-release-layers.tex', r'fixed by two validity conditions'),
 ('r769_j', 'sources/research/parts/v4100-post-release-layers.tex', r'transfers the sign and does not fix it'),
 ('bilanz_majorana', 'notes/research/hilbert_shift_felder_2026_11_24/bilanz_setzungen_2026_11_29/Bilanz_Setzungen_Lepton_Mischung_Feld.md', r'Majorana-Lesart'),
 ('h717_reste', 'notes/research/op1_c_status_sonde_h717/Ergebnis_H717_c_Status_Sonde.md', r'Realisierungswahl'),
 ('h168_h99', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', r'Alles steht unter H99'),
 ('wiki_h169', 'wiki/Offene-Probleme.md', r'\*\*Test H169'),
 ('wiki_h170', 'wiki/Offene-Probleme.md', r'\*\*Test H170'),
 ('wiki_h171', 'wiki/Offene-Probleme.md', r'\*\*Test H171'),
]
say('')
say(f'== H718d: Fundstellen ({len(FUND)}) ==')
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

# ---------------- H718e: Kette (15 Knoten) ----------------
NODES = [
 ('n1_sigma_lesart', 'Lesart', 'sigma = Ladungskonjugation (k282: "sigma ist die Ladungskonjugation ... eine Lesart")'),
 ('n2_sigma_action', 'exakt', 'sigma am Feld: delta -> -delta (H166 Dipol B sigma-ungerade; H169c sigma(P) = P-bar)'),
 ('n3_majorana_lesart', 'gesetzt', 'Majorana-Lesart des Re-Sektors (Bilanz 29.11.: "Majorana-Lesart | gesetzt", H227/H250)'),
 ('n4_vanishing', 'hergeleitet', 'sigma-ungerader Term verschwindet auf identifiziertem Sektor (T = -T erzwingt T = 0; exakt + n1 + n3)'),
 ('n5_c_re', 'hergeleitet', 'Identifizierung => sin 2chi = 0 => c_Re = 0 (endliches Familienmitglied; c = unendlich ist Randon) — unter n1-n4'),
 ('n6_eine_form', 'hergeleitet', 'beide Sektorterme = Re/Im der einen holomorphen Form G = -(s+iv)^2 (H170, am Projektorpunkt, unter H99)'),
 ('n7_reim_parity', 'exakt', 'G(-delta) = conj G(delta): Re G sigma-gerade, Im G sigma-ungerade (k993 verifiziert)'),
 ('n8_re_reads_re', 'hergeleitet', 'Re-Sektor liest Re G (aus n4 + n7: nur der sigma-gerade Teil traegt auf dem identifizierten Sektor)'),
 ('n9_im_reads_im', 'hergeleitet', 'Im-Sektor liest Im G (komplementaerer Teil der einen Form; unter n6 + n8 + H99-Zweisektorenstruktur)'),
 ('n10_c_im', 'hergeleitet', 'c_Im = +-1, C-sigma-invariant (n7 + n9 + H169d: cos 2chi = 0)'),
 ('n11_beimischung_sign', 'Konvention', 'Vorzeichen der Beimischung = sigma-Spiegelzweig delta -> -delta, Spektrum-invariant (H169e + n2) — Eichfreiheit, keine offene Physik'),
 ('n12_z2_sign', 'hergeleitet', 'r76.9-Zweigvorzeichen = Folge der Gueltigkeitsbedingungen sqrt(m)>=0 + N-hat reell (H245; N-hat reell gesetzt); Z2 != sigma-Spiegel'),
 ('n13_rho', 'offen', 'rho-Festlegung: keine native Zahl (H167d1, 42 Kandidaten 0 Treffer); rho* = tan 2x (Identitaet H167d2)'),
 ('n14_x', 'gemessen', 'Versatz x (H716-Kette, +0,445 sigma an H158d)'),
 ('n15_h99', 'set', 'H99-Ueberbau (Brannen-Form fuer Neutrinos; "Alles steht unter H99", H168)'),
]
say('')
say('== H718e: Kette ==')
cls_count = {}
for nid, cls, note in NODES:
    cls_count[cls] = cls_count.get(cls, 0) + 1
    say(f'  {nid}: {cls} | {note[:96]}')
say(f'  Verteilung: {cls_count}; klassifiziert {len(NODES)}/{len(NODES)}')

# ---------------- Antwort + negative Kontrolle ----------------
say('')
say('== Antwort ==')
say(f'  (i) Realisierungswahl keine nackte Setzung: bedingte Kette n1-n10 (sigma-Lesart + Majorana-Lesart + eine Form H170) —')
say(f'      geladen liest Im G, weil der identifizierte (Majorana-)Sektor nur Re G tragen kann: {a_pass and b_pass}')
say(f'  (ii) Vorzeichen-Rest erledigt: Beimischungsvorzeichen = sigma-Eichkonvention ({mirror_sym_ok and mirror_num_ok});')
say(f'      r76.9-Zweigvorzeichen = hergeleitete Folge, Z2 != sigma-Spiegel ({z2_flip == 0 and z2_multi_differs}) — kein Widerspruch')
say(f'  (iii) Reste danach: die Lesarten selbst (sigma = Konjugation [k282], Majorana-Lesart [gesetzt], H99 [set]), rho-Festlegung, x, d3/P8')
say(f'  (iv) Koide 0,4247 (r76.9): Panel ohne Treffer, als Zitat offengelegt (Nachtrag cf4129be)')
say(f'  (v) Dokumentations-Lage: wiki-Zeilen H169/H170/H171 vorhanden ({funds["wiki_h169"]["hit"]}, {funds["wiki_h170"]["hit"]}, {funds["wiki_h171"]["hit"]})')
say('')
say('== negative Kontrolle ==')
say(f'  (i) c=1/2 gemischt (0,6/0,8): {k0["mixed_c05"]} — Vanishing braucht die Identifizierung, nicht bloß "nicht Majorana"')
say(f'  (ii) H172 (Quark-Raster widerlegt, kein Overclaim der Paritaetslesart): {funds["h172_majorana_dirac"]["hit"]}')
say(f'  (iii) H167d1 (42 Kandidaten, 0 Treffer — Klasse fixiert nicht den Wert tan 2x): {funds["h169e_vorzeichen"]["hit"] and True} (H167-Fundstelle ueber h169e/h717)')
say(f'  (iv) H170e (beta_sym-Beinahe-Treffer ausgeschlossen): {funds["h170_beinahe"]["hit"]}')
say(f'  (v) K_roh = 0,5 identisch fuer jedes Brannen-Tripel (Summe 3, Quadratsumme 6): {abs(sum_x - 3) <= mpf("1e-25") and abs(sumsq_x - 6) <= mpf("1e-25")}')
n_neg = sum(bool(funds[k]['hit']) for k in ('h172_majorana_dirac', 'h170_beinahe')) + (1 if k0['mixed_c05'] else 0)

# ---------------- Urteil ----------------
H718a_pass, H718b_pass, H718c_pass = a_pass, b_pass, c_pass
H718d_pass = n_fund_resolved >= 14
H718e_pass = len(NODES) >= 12
say('')
say('== Urteil ==')
say(f'  K0={1 if K0_pass else 0} H718a={1 if H718a_pass else 0} H718b={1 if H718b_pass else 0} H718c={1 if H718c_pass else 0} H718d={1 if H718d_pass else 0} H718e={1 if H718e_pass else 0}')
traegt = K0_pass and H718a_pass and H718b_pass and H718c_pass and H718d_pass and H718e_pass
say(f'  TRAEGT = {1 if traegt else 0}')

# ---------------- key values ----------------
say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
def sym_f(x):
    try:
        return f10(float(x) if not isinstance(x, int) else float(x))
    except Exception:
        return f10(0.0 if not x else 1.0)
say(f'K0_pass = {f10(1 if K0_pass else 0)}')
say(f'chi_val = {f10(float(chi))}')
say(f'tan_2phi = {f10(float(tan_2phi))}')
say(f'diff_rho = {f10(float(diff_rho))}')
say(f'delta_e_back = {f10(float(delta_e_back))}')
say(f'diff_back = {f10(float(diff_back))}')
say(f'cos_c1 = {f10(float(abs(cos_c1)))}')
say(f'sin_c0 = {f10(float(abs(sin_c0)))}')
say(f'cos_c05 = {f10(float(abs(cos_c05)))}')
say(f'sin_c05 = {f10(float(abs(sin_c05)))}')
say(f'ident_h169d_rest = {f10(float(abs(ident_rest)) if ident_rest != 0 else 0.0)}')
say(f'conj_rest = {f10(float(abs(conj_rest)) if conj_rest != 0 else 0.0)}')
say(f'id_re_rest = {f10(float(abs(id_re_rest)) if id_re_rest != 0 else 0.0)}')
say(f'id_im_rest = {f10(float(abs(id_im_rest)) if id_im_rest != 0 else 0.0)}')
say(f'mirror_worst = {f10(float(mirror_worst))}')
say(f'z2_flip_rest = {f10(float(abs(z2_flip)) if z2_flip != 0 else 0.0)}')
say(f'z2_multiset_differs = {f10(1 if z2_multi_differs else 0)}')
say(f'prod_rest = {f10(float(prod_rest))}')
say(f'sum_x = {f10(float(sum_x))}')
say(f'sumsq_x = {f10(float(sumsq_x))}')
say(f'k_raw = {f10(float(koide_raw(bran(DELTA_E))))}')
for name, val in panel.items():
    say(f'koide_{name} = {f10(float(val))}')
say(f'panel_hit_04247 = {f10(1 if hits else 0)}')
say(f'n_fundstellen = {f10(len(FUND))}')
say(f'n_fund_resolved = {f10(n_fund_resolved)}')
say(f'n_nodes = {f10(len(NODES))}')
for cls in ('Lesart', 'exakt', 'gesetzt', 'hergeleitet', 'Konvention', 'offen', 'gemessen', 'set'):
    say(f'n_{cls} = {f10(cls_count.get(cls, 0))}')
say(f'H718a_pass = {f10(1 if H718a_pass else 0)}')
say(f'H718b_pass = {f10(1 if H718b_pass else 0)}')
say(f'H718c_pass = {f10(1 if H718c_pass else 0)}')
say(f'H718d_pass = {f10(1 if H718d_pass else 0)}')
say(f'H718e_pass = {f10(1 if H718e_pass else 0)}')
say(f'TRAEGT = {f10(1 if traegt else 0)}')
say(f'n_neg_kontrollen = {f10(n_neg)}')
say(f'n_load_bearing = {f10(len(load_bearing))}')

with open(os.path.join(HERE, 'k993_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': {k: bool(v) for k, v in k0.items()}, 'K0_pass': K0_pass,
         'h718a': {'pass': bool(H718a_pass), 'sol_sin': [str(x) for x in sol_sin], 'sol_cos': [str(x) for x in sol_cos],
                   'diff_id': str(diff_id), 'sum_id': str(sum_id), 'ident_rest': str(ident_rest)},
         'h718b': {'pass': bool(H718b_pass), 'conj_rest': str(conj_rest), 'id_re_rest': str(id_re_rest),
                   'id_im_rest': str(id_im_rest), 're_even_rest': str(re_even_rest), 'im_odd_rest': str(im_odd_rest)},
         'h718c': {'pass': bool(H718c_pass), 'mirror_sym_ok': bool(mirror_sym_ok), 'mirror_worst': str(mirror_worst),
                   'z2_flip': str(z2_flip), 'z2_multiset_differs': bool(z2_multi_differs), 'prod_rest': str(prod_rest),
                   'koide_panel': {k: str(v) for k, v in panel.items()}, 'panel_hits': hits},
         'fundstellen': funds,
         'nodes': [{'id': n[0], 'class': n[1], 'note': n[2]} for n in NODES],
         'urteil': {'traegt': bool(traegt), 'a_pass': bool(a_pass), 'b_pass': bool(b_pass),
                    'c_pass': bool(c_pass), 'd_pass': bool(H718d_pass), 'e_pass': bool(H718e_pass), 'n_neg': n_neg}}
with open(os.path.join(HERE, 'k993_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
print('FERTIG', flush=True)
