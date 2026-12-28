# Vorab H689 (k964, v5-r204) — OP2/D3-Rest: Versatz ½ + Register-Rest = β_sym_voll? (Issues #189/#10)

**Zeitpunkt:** vor der Rechnung (Commit dieses Vorabs), 28.12.2026.
**Autor:** „dann versuchen wir das als nächstes zu schließen“ (OP2/D3-Rest nach H684/v5-r199).
**Blindheit:** teilweise blind — Issue #189/#10, H270/H676 (D₋ selbstadjungiert, Versatz ½ gezwungen), H683c (Zähl-Bit j₀=½), H684 (min|ev−β_pair_voll| = 5,96e-4, 0 Treffer bei 5e-8) und die Restdefekt-Inventur von v5-r184 (13 set-Assumptions, 44 set-Items) lagen vor; blind ist der verschobene Register-Scan selbst.

## Geplante Schritte (k964)
- **K0 (Kontrolle):** Register v5.16.0 enthält β_sym_voll = 0.5494056410; Label `sec:v5-r184-op1-restdefekt` in v5-research-layers.tex; 83 numerische Register-Werte extrahierbar (rekursiver Walk + Regex-Tokens).
- **H689a (D3-Rest-Scan):** für alle 83 Register-Werte v: |v − β_sym_voll|, |(v+½) − β_sym_voll|, |(v−½) − β_sym_voll| und dasselbe gegen β_pair_voll = 0.54940564097452899867; Treffer ≤ 5e-8 zählen, Minima melden. Hypothese: der OP2-Versatz ½ plus ein Register-Rest liefert β_sym (Schluss D3).
- **H689b (Restdefekt-Inventur):** model_state-Klassen zählen (β-Kette / set / measured / derived) und set-Items in den Dependency-Blöcken — Abgleich mit v5-r184 (13 standalone set, 44 set items).
- **H689c (offene OP2-Punkte aus #189):** D3-Spektralauslesung, ART/QFT-Sondenzuordnung, nativer Reparaturterm, Brücke ½ = j₀=½ (H684) — Status auflisten.

## Erwartetes Urteil
Bei 0 Treffern im verschobenen Scan: Kandidat „½ + Register-Rest = β_sym“ **widerlegt**; Inventur-Audit trägt — Gesamt **trägt teilweise** (wie H684). Guard: OP2/OP1 bleiben offen, kein OP wird als geschlossen dargestellt.

## Guard
Register v5.16.0 und Seed-Liste unverändert; veröffentlichte TeX/PDF eingefroren; nichts veröffentlicht.
