# Vorab H692 (k967, v5-r207) — OP1 #10: Restdefekt-Abhängigkeitsgraph (welche set-Assumptions trägt die β-Kette wirklich?)

**Zeitpunkt:** vor der Rechnung (Commit dieses Vorabs), 28.12.2026.
**Autor:** „weiter“ (nach H691/v5-r206).
**Blindheit:** teilweise blind — Issue #10 (Restdefekt/Zusatzannahmen explizit angeben, negative Kontrollen), v5-r184-Inventur (21 model-state, 14 set, 44 set-Items; 13 standalone set + 1 β-Kette unter S2), H689 (Inventur bestätigt) lagen vor; blind ist der Graph-Trace selbst.

## Geplante Schritte (k967)
- **K0:** Register lädt: 27 entries, 15 dependency blocks, 21 model_state, 44 set-Items; β_sym-Token extrahierbar.
- **H692a (Graph-Trace):** Kanten entry → depends_on → dependency block → set-Items (und model_state-Klassen). Welche entries wurzeln in S2 (counting rule / Zähl-Postulat) bzw. in welchen set-Items? Load-bearing set = Vereinigung der set-Items auf Pfaden von β-relevanten entries zu den model_state-set-Assumptions.
- **H692b (Klassifikation):** jeder set-Item als load-bearing für die β-Kette (S2 → β_sym, γ_L, γ_M, γ_T, γ_P) vs. bookkeeping/other klassifizieren; Anzahl berichten.
- **H692c (negative Kontrolle):** entries, die NICHT von S2 abhängen — zählen; prüfen, ob deren Werte trotzdem mit 5e-8 nahe β_pair liegen (K1-artig).
- **H692d:** offene Punkte aus Issue #10 auflisten.

## Erwartetes Urteil
Audit trägt: Restdefekt explizit als Graph dokumentiert (load-bearing set quantifiziert). Guard: OP1 bleibt lokal geschlossen (v5-r184), global offen — kein OP wird als geschlossen dargestellt.

## Guard
Register v5.16.0 und Seed-Liste unverändert; veröffentlichte TeX/PDF eingefroren; nichts veröffentlicht.
