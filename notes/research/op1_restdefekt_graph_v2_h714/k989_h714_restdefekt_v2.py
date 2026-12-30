#!/usr/bin/env python3
# k989: H714 — OP1-Restdefekt-Graph v2 (Konsolidierungs-Audit Massen-Bogen H693-H713), v5-r228.
# Vorab: Vorab_H714_Restdefekt_Graph_v2.md (Commit 4791fc01, vor der Rechnung).
# Audit nach Wortlaut (kein Modelllauf). Gegenprobe: k989b_gegenprobe.py.
# Klassifikation: feste Token-Tabellen (Vorab) plus dokumentierte Urteils-Tokens je Evidenz
# (mit Belegzitat), transparent in der Ausgabe.
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')
NR = os.path.join(ROOT, 'notes', 'research')
TOL = 5e-8
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

# ---------------- Token-Tabellen (Vorab) ----------------
SET_TOKENS = ['gesetzt', 'Prämisse', 'Ansatz', 'Postulat', 'Konvention',
             'offen markieren', 'nicht aus dem Bestand hergeleitet']
DERIVED_TOKENS = ['hergeleitet', 'erzwungen', 'erzwingt', 'belegt', 'folgt',
                  'widerlegt', 'robust', 'trägt']
MEASURED_TOKENS = ['PDG', 'Messzahl', 'gemessen', 'extern bestätigt']

# ---------------- K0: H692-Reproduktion (Register unverändert) ----------------
reg = json.load(open(REG, encoding='utf-8'))
raw = open(REG, encoding='utf-8').read()
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
ms = reg.get('model_state', [])
set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
k0 = {'entries_27': len(entries) == 27, 'blocks_15': len(deps) == 15,
      'model_state_21': len(ms) == 21, 'set_items_44': set_items == 44,
      'beta_sym_token': 'beta_sym=0.5494056410' in raw}
say('== K0: H692-Reproduktion (Register v5.16.0) ==')
for k, v in k0.items():
    say(f'  {k}: {v}')

def dep_keys(e):
    d = e.get('depends_on', '')
    if isinstance(d, list):
        return [str(x) for x in d]
    return [p.strip() for p in re.split(r'[,;]', str(d)) if p.strip()]

graph = {}
for e in entries:
    ks = dep_keys(e)
    blocks = [k for k in ks if k in deps]
    sets = []
    for b in blocks:
        sets.extend(deps[b].get('set', []) or [])
    graph[e['id']] = {'blocks': blocks, 'set_items': sorted(set(sets))}

BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
def is_beta_related(item):
    s = item.lower()
    return any(t.lower() in s for t in BETA_TOKENS)

beta_entries = [eid for eid, g in graph.items() if any(is_beta_related(s) for s in g['set_items'])]
all_set = sorted({s for g in graph.values() for s in g['set_items']})
load_bearing = sorted({s for s in all_set if is_beta_related(s)})
say(f'  distinct set-Items: {len(all_set)}; beta-relevante entries: {len(beta_entries)}; load-bearing: {len(load_bearing)}')
k0['distinct_41'] = len(all_set) == 41
k0['beta_entries_11'] = len(beta_entries) == 11
k0['load_bearing_7'] = len(load_bearing) == 7
K0_pass = all(k0.values())
say(f'  K0_pass = {1 if K0_pass else 0}')
for s in load_bearing:
    say(f'    LB_alt: {s[:90]}')

# ---------------- H714a: Bogen-Graph (21 Knoten H693-H713) ----------------
NODES = [
    ('H693', 'op1_global_h693'), ('H694', 'op3_h102_pdg_h694'), ('H695', 'op1_koide_h695'),
    ('H696', 'op1_selektor_h696'), ('H697', 'op1_frame_h697'), ('H698', 'op1_wand_h698'),
    ('H699', 'op1_invarianz_h699'), ('H700', 'op1_zwang_h700'), ('H701', 'op1_zaehlregel_h701'),
    ('H702', 'op1_regelfamilien_h702'), ('H703', 'op1_masseseite_h703'), ('H704', 'op1_gammaw_h704'),
    ('H705', 'op1_schwelle_h705'), ('H706', 'op1_vielfache_h706'), ('H707', 'op1_gammaw_transport_h707'),
    ('H708', 'op1_koide_pdg_h708'), ('H709', 'op1_koide_exakt_h709'), ('H710', 'op1_doppelanker_h710'),
    ('H711', 'op1_winkel_h711'), ('H712', 'op1_zahlkanal_masse_h712'), ('H713', 'op1_registersonde_h713'),
]
ARC_IDS = {h for h, _ in NODES}
URTEIL_RE = re.compile(r'Urteil:\s*\*\*([^*]{1,80}?)\*\*')
say('')
say('== H714a: Bogen-Graph (21 Knoten) ==')
nodes_ok, nodes_urteil, edges = 0, 0, set()
for hid, folder in NODES:
    vabs = sorted(glob.glob(os.path.join(NR, folder, 'Vorab_*.md')))
    eabs = sorted(glob.glob(os.path.join(NR, folder, 'Ergebnis_*.md')))
    ok = bool(vabs) and bool(eabs)
    urteil = ''
    if eabs:
        etxt = open(eabs[0], encoding='utf-8').read()
        m = URTEIL_RE.search(etxt)
        if m:
            urteil = m.group(1).strip()
    if ok and urteil:
        nodes_ok += 1
        nodes_urteil += 1
    say(f'  {hid}: Vorab={bool(vabs)} Ergebnis={bool(eabs)} Urteil={urteil[:60] or "FEHLT"}')
    if vabs:
        vtxt = open(vabs[0], encoding='utf-8').read()
        for ref in set(re.findall(r'H[0-9]{3}', vtxt)):
            if ref in ARC_IDS and ref != hid:
                edges.add((hid, ref))
say(f'  Knoten aufgeloest (Vorab+Ergebnis+Urteil): {nodes_ok}/21; interne Kanten: {len(edges)}')

# ---------------- H714b: Massenkanal-Kette (14 Glieder) ----------------
# Evidenz: (relatives File, Muster, Art, zulaessige Fenster-Tokens, Urteilsnotiz)
# Art in: set / derived / measured / relief. Status je Glied = letzte Evidenz mit Art in
# {set, derived, measured} (chronologisch nach Bogen-Nummer, wie hier fest codiert).
EVID = {
 '6phi_kanal': [
   ('op1_koide_h695/Vorab_H695_OP1_Koide.md', r'6·Z3 = 0,2374638 \(Koide-Lesart\)', 'set', ['Lesart'], 'fruehe Lesart, nicht hergeleitet'),
   ('op1_doppelanker_h710/Ergebnis_H710_Doppelanker.md', r'daten-erzwungen', 'derived', ['erzwungen'], 'Doppel-Anker selektiert 6phi daten-erzwungen'),
   ('op1_registersonde_h713/Ergebnis_H713_Registersonde.md', r'register-weit robust', 'derived', ['robust'], 'Eindeutigkeit register-weit robust')],
 'theta_form': [
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', r'\(s\) H102: Fluss der geladenen Leptonen', 'set', ['(s)'], 'k525-Setzungsmarker (s) fuer H102'),
   ('op1_masseseite_h703/Ergebnis_H703_Massenseite.md', r'anpassbar', 'set', ['anpassbar'], 'Form nicht erzwungen: 3,6e-4-Anpassung genuegen (H703)'),
   ('op1_winkel_h711/Ergebnis_H711_Winkel.md', r'isolierte verbleibende Setzungsst', 'set', ['Setzungsst'], 'd3/P8 als einziges freies Stueck benannt (H711)')],
 'koide_wurzel': [
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', r'aus m_e/m_μ bestimmt, Ergebnis ist m_τ', 'set', ['(s)'], 'H102-Zeile inkl. Wurzelverfahren als (s)'),
   ('op1_koide_exakt_h709/Ergebnis_H709_Koide_exakt.md', r'Semi-zirkul', 'set', ['Semi-zirkul'], 'beide Seiten nutzen die Koide-Struktur (H709)')],
 'me_mu_masses': [
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', r'm_e, m_μ, m_τ \| PDG-Polmassen \| Messung', 'measured', ['Messung'], ''),
   ('op1_koide_pdg_h708/Ergebnis_H708_Koide_PDG.md', r'm_e = 0,51099895, m_μ = 105,6583755', 'measured', ['PDG'], '')],
 'pdg_anchor': [
   ('op1_koide_pdg_h708/Ergebnis_H708_Koide_PDG.md', r'm_τ = 1776,93 ± 0,09 MeV \(PDG 2026\)', 'measured', ['PDG'], '')],
 'koide_k23': [
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', r'Gleichberechtigung J → K \| 2/3', 'set', ['Postulat'], 'Register-Postulat J (r63.7), eines der 7 alten LB'),
   ('op1_koide_pdg_h708/Ergebnis_H708_Koide_PDG.md', r'K = 2/3 ist extern best', 'measured', ['extern best'], 'PDG 2026 final: z_K = -0,43 — Postulat extern entlastet')],
 'doppel_anker_krit': [
   ('op1_doppelanker_h710/Vorab_H710_Doppelanker.md', r'0,1-Konvention', 'set', ['Konvention'], 'Schwellen vorab festgelegt, Margin explizit berichtet')],
 'skalar_praemisse': [
   ('op1_invarianz_h699/Vorab_H699_Invarianz.md', r'offen markieren \(Standardphysik, nicht aus dem Bestand hergeleitet\)', 'set', ['offen markieren', 'nicht aus dem Bestand hergeleitet'], ''),
   ('op1_doppelanker_h710/Ergebnis_H710_Doppelanker.md', r'entlastet', 'relief', ['entlastet'], 'Prämisse wird Konsistenz-Lesart (H710)')],
 'zaehl_ausschluss': [
   ('op1_zahlkanal_masse_h712/Ergebnis_H712_Zahlkanal.md', r'dreifach erzwungen', 'derived', ['erzwungen'], 'Zählkanal strukturell als Massenkanal ausgeschlossen (H712)')],
 'wand_ausschluss': [
   ('op1_wand_h698/Ergebnis_H698_Wandwert.md', r'Zaehlverletzung|Zählverletzung', 'derived', ['Zaehlverletzung', 'Zählverletzung'], 'γ_W als Wandwert durch Zählverletzung ausgeschlossen')],
 'bit_summe': [
   ('op1_winkel_h711/Ergebnis_H711_Winkel.md', r'Bit-Summe', 'derived', ['widerlegt', 'trägt', 'hergeleitet', 'Bit'], 'Zählgleichung ist Bit-Summe; Winkel-Kandidat widerlegt')],
 'beta_kette': [
   ('op1_restdefekt_graph_h692/Ergebnis_H692_OP1_Restdefekt_Graph.md', r'7 load-bearing', 'set', ['set-Items'], '7 LB set-Items der β-Kette (H692, Register)')],
 'z3_messzahl': [
   ('op1_koide_h695/Vorab_H695_OP1_Koide.md', r'Z3 = φ = 0,0395773 \(Messzahl\)', 'measured', ['Messzahl'], ''),
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', r'\(aus m_e/m_μ unter J\)', 'measured', ['Messzahl'], 'unter J extrahiert — J-Kopplung dokumentiert')],
 'frame_t6': [
   ('op1_koide_h695/Vorab_H695_OP1_Koide.md', r'T6, thm:symmetric-frame', 'derived', ['thm:symmetric-frame'], 'Frame-Abbildung M als Theorem referenziert')],
}
say('')
say('== H714b: Massenkanal-Kette (14 Glieder) ==')
chain = {}
n_classified, gaps = 0, []
for item in ['6phi_kanal', 'theta_form', 'koide_wurzel', 'me_mu_masses', 'pdg_anchor', 'koide_k23',
             'doppel_anker_krit', 'skalar_praemisse', 'zaehl_ausschluss', 'wand_ausschluss',
             'bit_summe', 'beta_kette', 'z3_messzahl', 'frame_t6']:
    evs = EVID[item]
    found_any, final_status, recs = False, None, []
    for (rel, pat, kind, wtoks, note) in evs:
        path = os.path.join(NR, rel)
        hit, quote = False, ''
        if os.path.exists(path):
            txt = open(path, encoding='utf-8').read()
            m = re.search(pat, txt)
            if m:
                hit = True
                a, b = max(0, m.start() - 200), min(len(txt), m.end() + 200)
                quote = txt[a:b].replace('\n', ' ')
        tok = next((t for t in wtoks if t.lower() in quote.lower()), '')
        verified = hit and tok != ''
        recs.append({'file': rel, 'pattern': pat, 'kind': kind, 'hit': hit,
                     'token': tok, 'verified': verified, 'note': note,
                     'quote': quote[:240]})
        if hit:
            found_any = True
        if verified and kind in ('set', 'derived', 'measured'):
            final_status = kind
    classified = found_any and final_status is not None
    if classified:
        n_classified += 1
    else:
        gaps.append(item)
    chain[item] = {'evidenz': recs, 'status': final_status, 'klassifiziert': classified}
    say(f'  {item}: Fundstelle={found_any} Status={final_status or "UNKLASSIFIZIERT"}')
    for r in recs:
        say(f'    [{r["kind"]}] {r["file"].split("/")[-1]}: hit={r["hit"]} token={r["token"]!r} {r["note"]}')

statuses = [chain[i]['status'] for i in chain]
n_set = sum(1 for s in statuses if s == 'set')
n_der = sum(1 for s in statuses if s == 'derived')
n_mea = sum(1 for s in statuses if s == 'measured')
say(f'  klassifiziert: {n_classified}/14 (set {n_set}, derived {n_der}, measured {n_mea}); Luecken: {gaps}')

# ---------------- H714c: Konsolidierung ----------------
say('')
say('== H714c: Konsolidierung ==')
old_lb = load_bearing
old_lb_j = [s for s in old_lb if ('postulate j' in s.lower() or 'k=2/3' in s.lower())]
new_lb = [i for i in chain if chain[i]['status'] == 'set' and i != 'beta_kette' and i != 'koide_k23']
# Overlap: neue set-Glieder, deren Evidenz-Zitate Tokens der alten 7 LB enthalten
old_blob = ' '.join(old_lb).lower()
overlap = [i for i in new_lb if any('postulate' in r['quote'].lower() and 'j' in r['quote'].lower()
           and 'k = 2/3' in r['quote'].lower() for r in chain[i]['evidenz'])]
n_overlap = len(overlap)
restdefekt_v2 = len(old_lb) + len(new_lb) - n_overlap
reliefs = []
if chain['koide_k23']['status'] == 'measured':
    reliefs.append('koide_k23: Register-Postulat J extern entlastet (H694/H708, z_K = -0,43)')
if any(r['kind'] == 'relief' and r['verified'] for r in chain['skalar_praemisse']['evidenz']):
    reliefs.append('skalar_praemisse: gesetzt (H699), als Selektor entlastet (H710)')
say(f'  alte LB (Register, H692-Repro): {len(old_lb)}, davon J/K=2/3: {len(old_lb_j)}')
say(f'  neue LB der Massenseite: {len(new_lb)} {new_lb}')
say(f'  Overlap neu/alt: {n_overlap}')
say(f'  Restdefekt v2 (kanaltragend) = {len(old_lb)} + {len(new_lb)} - {n_overlap} = {restdefekt_v2}')
for r in reliefs:
    say(f'  Entlastung: {r}')
say('  Fullständig: 7 alte LB + 13 standalone set (v5-r184, H692d) + neue Massenseite oben')

# ---------------- H714d: negative Kontrolle ----------------
say('')
say('== H714d: negative Kontrolle ==')
status_changes = [i for i in chain
                  if len({r['kind'] for r in chain[i]['evidenz'] if r['kind'] in ('set', 'derived', 'measured')}) > 1]
n_reliefs = len(reliefs)
measured_items = ['me_mu_masses', 'pdg_anchor', 'z3_messzahl']
false_set = [i for i in measured_items if chain[i]['status'] == 'set']
say(f'  Statuswechsel (dokumentierte Uebergänge): {len(status_changes)} {status_changes}')
say(f'  Entlastungen: {n_reliefs}')
say(f'  fälschlich gesetzte Messanker: {len(false_set)} {false_set}')
for i in status_changes:
    seq = [f"{r['kind']}@{r['file'].split('/')[-1][:28]}" for r in chain[i]['evidenz'] if r['kind'] in ('set', 'derived', 'measured', 'relief')]
    say(f'    {i}: {" -> ".join(seq)}')

# ---------------- key values ----------------
say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
say(f'K0_pass = {f10(1 if K0_pass else 0)}')
say(f'n_entries = {f10(len(entries))}')
say(f'n_blocks = {f10(len(deps))}')
say(f'n_model_state = {f10(len(ms))}')
say(f'n_set_items = {f10(set_items)}')
say(f'n_distinct_set = {f10(len(all_set))}')
say(f'n_load_bearing = {f10(len(load_bearing))}')
say(f'n_nodes_ok = {f10(nodes_ok)}')
say(f'n_nodes_urteil = {f10(nodes_urteil)}')
say(f'n_edges_internal = {f10(len(edges))}')
say(f'n_chain_items = {f10(len(chain))}')
say(f'n_chain_classified = {f10(n_classified)}')
say(f'n_chain_set = {f10(n_set)}')
say(f'n_chain_derived = {f10(n_der)}')
say(f'n_chain_measured = {f10(n_mea)}')
say(f'n_new_lb = {f10(len(new_lb))}')
say(f'n_overlap = {f10(n_overlap)}')
say(f'n_reliefs = {f10(n_reliefs)}')
say(f'n_status_changes = {f10(len(status_changes))}')
say(f'n_false_set = {f10(len(false_set))}')
say(f'restdefekt_v2 = {f10(restdefekt_v2)}')
say(f'n_gaps = {f10(len(gaps))}')

with open(os.path.join(HERE, 'k989_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': k0, 'K0_pass': K0_pass,
         'H714a': {'nodes_ok': nodes_ok, 'nodes_urteil': nodes_urteil,
                   'edges': sorted(f'{a}->{b}' for a, b in edges)},
         'H714b': chain, 'H714c': {'old_lb': old_lb, 'old_lb_j': old_lb_j, 'new_lb': new_lb,
                                   'overlap': overlap, 'restdefekt_v2': restdefekt_v2, 'reliefs': reliefs},
         'H714d': {'status_changes': status_changes, 'n_reliefs': n_reliefs, 'false_set': false_set},
         'gaps': gaps}
with open(os.path.join(HERE, 'k989_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
print('FERTIG', flush=True)
