# v5-r229: H715 — OP1-Standalone-Sonde (Status-Audit der 13 standalone set-Zeilen v5-r184)

Runde v5-r229 des Quantum Sphaera Companion (30.12.2026). Test H715 (k990/k990b), Autor „weiter“.
Vorab-Notiz vor der Rechnung committet und gepusht (b8c03d92). Auslöser-Check vorab: H96-Auslöser
(DESI DR3 BAO allein / Euclid) nicht gefeuert — DR3 nicht erschienen (Websuche 30.12.2026),
aktuell DR2 (Interim existiert bereits).

## Befund

**H715: trägt (Standalone-Sonde).**

- **K0:** Register exakt reproduziert (27/15/21; Klassen 14 set / 3 measured / 3 derived / 1 derived
  (S6/S8/B4); 44 set-Items; 7 β-LB).
- **13/13 standalone-Zeilen** (model_state set-Zeilen 2–14) identifiziert und gegen 703 Quellen
  gescannt (alle Ergebnis-Notizen, k525-Abhängigkeiten, wiki/Offene-Probleme):
  - **1 entlastet:** r3 (J → K = 2/3; extern bestätigt H708/H714, z_K = −0,43).
  - **6 bleiben gesetzt:** Brannen-Form + H99, N̂ real, Einfeld/zirkulant, nur-G_anti
    (H500 K4(b): „ist gesetzt“, „Herleitung fehlt“), Wörterbuch-Kopie (H592), Kopie = Generation
    (H640: „P3 … und B4 bleiben gesetzt“).
  - **5 unverändert:** β-Werte (computed from the postulate), Anteil 2/3, Vorzeichenbit S-Â,
    Konvention-F-Achse, Platzhalter CT-001/002/004 + S1 + V1 (H694: Kriterien „unberührt“;
    CT-002/H102 bleibt als d3/P8 gesetzt, H711/H714).
  - **1 bookkeeping:** Seed-Liste (Register-kind).
- **Standalone-Restdefekt v2 = 11 von 13.** Keine standalone-Zeile seit v5-r184 hergeleitet oder
  widerlegt — das eliminations-negative Bild von H693 hält je Zeile.
- **Gesamt-Inventar OP1 komplett:** 7 β-LB (2 extern entlastet) + 13 standalone je Zeile + 4 Massen-LB.
- Negative Kontrolle: 0 unklassifiziert, 0 Status ohne Zitat, 956 Nebenfunde verworfen,
  3 dokumentierte Override-Entscheidungen (H715d(iv)) mit Begründung.

## Dateien

- `rounds/v5_r229_round.tex` — Tex-Runde (aus `sources/research/parts/v5-research-layers.tex`,
  outline 227, guards 0, lokaler Build candidate-built, 0 LaTeX-Fehler).
- Test-Ordner: `../op1_standalone_sonde_h715/` (Vorab, Skript k990, Gegenprobe k990b,
  vergleich990.json 17/17, Ergebnis, QAM-Receipt 88c6d6b7969e93ba / Record 01704B3F, continue).

## Guards

Seed-Liste 6/1/8 unverändert (Bookkeeping-Zeile bleibt Register-Zeile); Register v5.16.0
unverändert (Sonde nur lesend); OP1–OP5, C5, C6/T2 offen — kein OP wird als geschlossen
dargestellt; nichts veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre).
