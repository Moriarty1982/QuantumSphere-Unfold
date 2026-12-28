# H688 (k963, v5-r203): C6/T2-Obstruktions-Audit (Issue #14)

**Vorab:** `Vorab_H688_C6T2_Obstruktion.md` (Commit 1256deb9, vor der Rechnung), teilweise blind.

**Dateien:**
- `k963_c6t2_obstruktion.py` — Audit-Scan (K0 Scope-Sperre + gefrorene Obstruktion; H688a Register v5.16.0; H688b Repo-Scan der 5 Verbotsphrasen mit Absatz-Negationsklassifikation; H688c Issue-#14-Kriterien)
- `k963_out.txt`, `k963_daten.json` — Ausgabe/Daten
- `k963b_gegenprobe.py` — unabhängige Gegenprobe (pathlib rglob, Regex-Absatzsplit, JSON-Walk), `k963b_out.txt`
- `vergleich.json` — 32/32 in Toleranz
- `Ergebnis_H688_C6T2_Obstruktion.md` — Urteil **trägt** (Obstruktion dokumentiert, 0 unbelegte Schliessungsbehauptungen; C6/T2 bleibt offen)
- `qam/` — H688.qam, H688_mml.json, H688_quittung.json (MMA **continue**, Receipt `13ccc3bc68a813a4`, Record `FF928C3D`)

**Guard:** Register v5.16.0 und Seed-Liste unverändert; veröffentlichte TeX/PDF eingefroren; C6/T2 nirgends als „geschlossen"; nichts veröffentlicht.
