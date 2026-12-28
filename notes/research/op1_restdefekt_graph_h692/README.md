# H692 (k967, v5-r207): OP1 #10 Restdefekt-Abhängigkeitsgraph

**Vorab:** `Vorab_H692_OP1_Restdefekt_Graph.md` (Commit 6e5cffe1, vor der Rechnung), teilweise blind.

**Dateien:**
- `k967_op1_restdefekt_graph.py` — Graph-Trace (27 entries → 15 blocks → set-Items), Klassifikation, negative Kontrolle
- `k967_out.txt`, `k967_daten.json`
- `k967b_gegenprobe.py` — Gegenprobe (andere Traversale, Rohtext-Regex), `k967b_out.txt`
- `vergleich.json` — 13/13 in Toleranz
- `Ergebnis_H692_OP1_Restdefekt_Graph.md` — Urteil **trägt** (7 load-bearing set-Items der β-Kette; 16/27 entries ohne β-Bezug; K1 nur β-Token)
- `qam/` — QAM-Quittung (MMA continue)

**Guard:** Register v5.16.0 und Seed-Liste unverändert; OP1 lokal geschlossen (v5-r184)/global offen; nichts veröffentlicht.
