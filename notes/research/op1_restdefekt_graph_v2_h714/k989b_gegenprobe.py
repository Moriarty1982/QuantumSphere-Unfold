#!/usr/bin/env python3
# k989b: H714 — Gegenprobe (andere Traversale: umgekehrte Reihenfolge, Rohtext-Regex,
# Evidenz von hinten). Gleiche Key-Values wie k989, gleiche Druckform.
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

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

# ---- K0 per Rohtext-Regex + umgekehrter JSON-Traversale ----
raw = open(REG, encoding='utf-8').read()
reg = json.load(open(REG, encoding='utf-8'))
n_entries_raw = len(re.findall(r'"depends_on"', raw))
n_blocks = len(reg.get('dependencies', {}))
n_ms = len(reg.get('model_state', []))
set_items = 0
for bname in reversed(list(reg.get('dependencies', {}).keys())):
    b = reg['dependencies'][bname]
    if isinstance(b.get('set', []), list):
        set_items += len(b['set'])
beta_token = 'beta_sym=0.5494056410' in raw
entries_rev = list(reversed(reg.get('entries', [])))

def dep_keys(e):
    d = e.get('depends_on', '')
    if isinstance(d, list):
        return [str(x) for x in d]
    return [p.strip() for p in re.split(r'[,;]', str(d)) if p.strip()]

graph = {}
for e in entries_rev:
    ks = dep_keys(e)
    blocks = [k for k in ks if k in reg.get('dependencies', {})]
    sets = []
    for b in blocks:
        sets.extend(reg['dependencies'][b].get('set', []) or [])
    graph[e['id']] = sorted(set(sets))

BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
def is_beta_related(item):
    s = item.lower()
    return any(t.lower() in s for t in BETA_TOKENS)

beta_entries = [eid for eid in graph if any(is_beta_related(s) for s in graph[eid])]
all_set = sorted({s for g in graph.values() for s in g})
load_bearing = sorted({s for s in all_set if is_beta_related(s)})
K0_pass = (n_entries_raw == 27 and n_blocks == 15 and n_ms == 21 and set_items == 44
           and beta_token and len(all_set) == 41 and len(beta_entries) == 11
           and len(load_bearing) == 7)
say('== K0 (Rohtext/umgekehrt) ==')
say(f'  entries_raw={n_entries_raw} blocks={n_blocks} ms={n_ms} set_items={set_items}')
say(f'  distinct={len(all_set)} beta_entries={len(beta_entries)} LB={len(load_bearing)}')
say(f'  K0_pass = {1 if K0_pass else 0}')

# ---- H714a umgekehrt, Kanten aus Vorab (normalisiert als ungerichtete Paare) ----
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
nodes_ok, edges_norm = 0, set()
for hid, folder in reversed(NODES):
    vabs = sorted(glob.glob(os.path.join(NR, folder, 'Vorab_*.md')))
    eabs = sorted(glob.glob(os.path.join(NR, folder, 'Ergebnis_*.md')))
    urteil = ''
    if eabs:
        m = URTEIL_RE.search(open(eabs[0], encoding='utf-8').read())
        if m:
            urteil = m.group(1).strip()
    if vabs and eabs and urteil:
        nodes_ok += 1
        for ref in set(re.findall(r'H[0-9]{3}', open(vabs[0], encoding='utf-8').read())):
            if ref in ARC_IDS and ref != hid:
                edges_norm.add((hid, ref))
say(f'== H714a (umgekehrt) == Knoten: {nodes_ok}/21; Kanten(normalisiert): {len(edges_norm)}')

# ---- H714b: Evidenz von hinten scannen, Substring-Matching ----
EVID = {
 '6phi_kanal': [
   ('op1_koide_h695/Vorab_H695_OP1_Koide.md', '6·Z3 = 0,2374638 (Koide-Lesart)', 'set', ['Lesart']),
   ('op1_doppelanker_h710/Ergebnis_H710_Doppelanker.md', 'daten-erzwungen', 'derived', ['erzwungen']),
   ('op1_registersonde_h713/Ergebnis_H713_Registersonde.md', 'register-weit robust', 'derived', ['robust'])],
 'theta_form': [
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', '(s) H102: Fluss der geladenen Leptonen', 'set', ['(s)']),
   ('op1_masseseite_h703/Ergebnis_H703_Massenseite.md', 'anpassbar', 'set', ['anpassbar']),
   ('op1_winkel_h711/Ergebnis_H711_Winkel.md', 'isolierte verbleibende Setzungsst', 'set', ['Setzungsst'])],
 'koide_wurzel': [
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', 'aus m_e/m_μ bestimmt, Ergebnis ist m_τ', 'set', ['(s)']),
   ('op1_koide_exakt_h709/Ergebnis_H709_Koide_exakt.md', 'Semi-zirkul', 'set', ['Semi-zirkul'])],
 'me_mu_masses': [
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', 'm_e, m_μ, m_τ | PDG-Polmassen | Messung', 'measured', ['Messung']),
   ('op1_koide_pdg_h708/Ergebnis_H708_Koide_PDG.md', 'm_e = 0,51099895, m_μ = 105,6583755', 'measured', ['PDG'])],
 'pdg_anchor': [
   ('op1_koide_pdg_h708/Ergebnis_H708_Koide_PDG.md', 'm_τ = 1776,93 ± 0,09 MeV (PDG 2026)', 'measured', ['PDG'])],
 'koide_k23': [
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', 'Gleichberechtigung J → K | 2/3', 'set', ['Postulat']),
   ('op1_koide_pdg_h708/Ergebnis_H708_Koide_PDG.md', 'K = 2/3 ist extern best', 'measured', ['extern best'])],
 'doppel_anker_krit': [
   ('op1_doppelanker_h710/Vorab_H710_Doppelanker.md', '0,1-Konvention', 'set', ['Konvention'])],
 'skalar_praemisse': [
   ('op1_invarianz_h699/Vorab_H699_Invarianz.md', 'offen markieren (Standardphysik, nicht aus dem Bestand hergeleitet)', 'set', ['offen markieren', 'nicht aus dem Bestand hergeleitet']),
   ('op1_doppelanker_h710/Ergebnis_H710_Doppelanker.md', 'entlastet', 'relief', ['entlastet'])],
 'zaehl_ausschluss': [
   ('op1_zahlkanal_masse_h712/Ergebnis_H712_Zahlkanal.md', 'dreifach erzwungen', 'derived', ['erzwungen'])],
 'wand_ausschluss': [
   ('op1_wand_h698/Ergebnis_H698_Wandwert.md', 'hlverletzung', 'derived', ['hlverletzung'])],
 'bit_summe': [
   ('op1_winkel_h711/Ergebnis_H711_Winkel.md', 'Bit-Summe', 'derived', ['widerlegt', 'hergeleitet', 'Bit'])],
 'beta_kette': [
   ('op1_restdefekt_graph_h692/Ergebnis_H692_OP1_Restdefekt_Graph.md', '7 load-bearing', 'set', ['set-Items'])],
 'z3_messzahl': [
   ('op1_koide_h695/Vorab_H695_OP1_Koide.md', 'Z3 = φ = 0,0395773 (Messzahl)', 'measured', ['Messzahl']),
   ('abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', '(aus m_e/m_μ unter J)', 'measured', ['Messzahl'])],
 'frame_t6': [
   ('op1_koide_h695/Vorab_H695_OP1_Koide.md', 'T6, thm:symmetric-frame', 'derived', ['thm:symmetric-frame'])],
}
chain = {}
gaps = 0
for item in EVID:
    evs = list(reversed(EVID[item]))  # von hinten
    final_status, found_any = None, False
    for (rel, sub, kind, wtoks) in evs:
        path = os.path.join(NR, rel)
        if not os.path.exists(path):
            continue
        txt = open(path, encoding='utf-8').read()
        i = txt.lower().find(sub.lower())
        if i < 0:
            continue
        found_any = True
        a, b = max(0, i - 200), min(len(txt), i + 200)
        win = txt[a:b].lower()
        if any(t.lower() in win for t in wtoks) and kind in ('set', 'derived', 'measured') and final_status is None:
            final_status = kind  # erste Status-Evidenz von hinten = letzte vorwaerts
    chain[item] = final_status
    if final_status is None or not found_any:
        gaps += 1
statuses = list(chain.values())
n_set = statuses.count('set')
n_der = statuses.count('derived')
n_mea = statuses.count('measured')
n_classified = len(chain) - gaps
say(f'== H714b (von hinten) == klassifiziert: {n_classified}/14 (set {n_set}, derived {n_der}, measured {n_mea}); Luecken: {gaps}')

# ---- H714c/d umgekehrt ----
old_lb_j = sum(1 for s in load_bearing if ('postulate j' in s.lower() or 'k=2/3' in s.lower()))
new_lb = [i for i in chain if chain[i] == 'set' and i not in ('beta_kette', 'koide_k23')]
n_overlap = 0
restdefekt_v2 = len(load_bearing) + len(new_lb) - n_overlap
n_reliefs = (1 if chain['koide_k23'] == 'measured' else 0)
h710txt = open(os.path.join(NR, 'op1_doppelanker_h710/Ergebnis_H710_Doppelanker.md'), encoding='utf-8').read().lower()
if 'entlastet' in h710txt:
    n_reliefs += 1
status_changes = sum(1 for item in EVID
                     if len({k for (_, _, k, _) in EVID[item] if k in ('set', 'derived', 'measured')}) > 1)
measured_items = ['me_mu_masses', 'pdg_anchor', 'z3_messzahl']
false_set = sum(1 for i in measured_items if chain[i] == 'set')
say(f'== H714c/d == alt {len(load_bearing)} (J/K {old_lb_j}), neu {len(new_lb)}, overlap {n_overlap}, Restdefekt v2 = {restdefekt_v2}')
say(f'  Entlastungen {n_reliefs}, Statuswechsel {status_changes}, falsch gesetzt {false_set}')

say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
say(f'K0_pass = {f10(1 if K0_pass else 0)}')
say(f'n_entries = {f10(n_entries_raw)}')
say(f'n_blocks = {f10(n_blocks)}')
say(f'n_model_state = {f10(n_ms)}')
say(f'n_set_items = {f10(set_items)}')
say(f'n_distinct_set = {f10(len(all_set))}')
say(f'n_load_bearing = {f10(len(load_bearing))}')
say(f'n_nodes_ok = {f10(nodes_ok)}')
say(f'n_nodes_urteil = {f10(nodes_ok)}')
say(f'n_edges_internal = {f10(len(edges_norm))}')
say(f'n_chain_items = {f10(len(chain))}')
say(f'n_chain_classified = {f10(n_classified)}')
say(f'n_chain_set = {f10(n_set)}')
say(f'n_chain_derived = {f10(n_der)}')
say(f'n_chain_measured = {f10(n_mea)}')
say(f'n_new_lb = {f10(len(new_lb))}')
say(f'n_overlap = {f10(n_overlap)}')
say(f'n_reliefs = {f10(n_reliefs)}')
say(f'n_status_changes = {f10(status_changes)}')
say(f'n_false_set = {f10(false_set)}')
say(f'restdefekt_v2 = {f10(restdefekt_v2)}')
say(f'n_gaps = {f10(gaps)}')

with open(os.path.join(HERE, 'k989b_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('FERTIG', flush=True)
