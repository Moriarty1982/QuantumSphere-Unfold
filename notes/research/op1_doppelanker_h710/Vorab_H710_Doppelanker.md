# Vorab H710 (k985, v5-r224): Selektieren PDG 2026 und das Koide-exakte m_τ* zusammen den 6φ-Kanal eindeutig — ohne die Skalar-Prämisse?

**Datum:** 29.12.2026. **Autor:** „weiter" (Anschluss an die Autoren-Frage: „wenn man jetzt noch zeigen könnte, dass die Prämisse zwingend ist, wären wir einen Schritt weiter?"). **Teilweise blind:** H694–H709 liegen vor (H708: K = 2/3 extern bestätigt, m_τ* = 1776,96903 MeV, z* = +0,43; H709: m_τ(6φ) = 1776,96844 MeV, z_diff = −0,0065σ; H699: 6φ einziger skalar kodierter PDG-Treffer, γ_W trifft ebenfalls; H698: m_τ(γ_W) z = 0,75; H694: m_τ(γ_Z) z = 2,268; H706: PDG-c-Fenster [5,99770, 6,00149]).

## Frage

H699 erklärte die Kanalwahl (Massen = 6φ) unter der **gesetzten Prämisse** „m_τ ist ein Lorentz-Skalar": 6φ war der einzige skalar kodierte PDG-Treffer; γ_W (z = 0,747) traf ebenfalls, scheidet aber als Wandwert mit Zählverletzung (zv = 4,72e-4) aus. Die Prämisse ist gesetzt, nicht hergeleitet — der Modell-interne Selektor fehlt (H696: 0 Treffer).

Seit H708/H709 gibt es einen zweiten, externen Massen-Anker: das Koide-exakte m_τ* = 1776,96903 MeV (aus m_e, m_μ und K = 2/3, PDG-verankert). Frage: Selektieren die **beiden externen Anker zusammen** (PDG 2026: |z| ≤ 2; Koide-exakt: |z_diff| ≤ 0,1 mit z_diff = (m_τ(g) − m_τ*)/σ_PDG) unter allen Kandidaten-γ den Kanal 6φ **eindeutig** — ohne Rückgriff auf die Skalar-Prämisse? Falls ja, ist die Kanalwahl der Massenseite nicht mehr prämissengestützt, sondern daten-erzwungen; die Prämisse wird von „Selektor" zu „Konsistenz-Lesart" entlastet.

## Festgelegtes Verfahren (vor der Rechnung)

- Kandidatenmenge: exakt die H699-Aufzählung (k974): Tokens {γ_Z, 6·Z3, γ_W, Z3, ln 3, π/12, π/4, β_sym, 1/2, γ_T}, alle Paar-Kombinationen a±b, a·b, a/b sowie 6a, a/6, 2a, a/2; Filter 0,05 < g ≤ 1,5. Zusätzlich die Vielfachen-Familie c·Z3 (H706).
- m_τ(g) via Koide-Wurzel (r2 ∈ [0.49, 0.52], e/μ-Verhältnis 0,51099895/105,6583755) wie k974.
- m_τ* = Wurzel von K(m_τ) = 2/3 mit PDG-Massen (wie k983); σ_PDG = 0,09 MeV.
- z_PDG(g) = (m_τ(g) − 1776,93)/0,09; z_diff(g) = (m_τ(g) − m_τ*)/0,09.
- H710a Anker-Tabelle: z_PDG und z_diff für γ_Z, 6φ, γ_W (Bericht).
- H710b Doppel-Anker-Scan (H699-Menge): n_z2 = Anzahl |z_PDG| ≤ 2; n_both = Anzahl mit zusätzlich |z_diff| ≤ 0,1; Margin = |z_diff| des nach |z_diff| besten Nicht-6φ-Kandidaten.
- H710c c·Z3-Fenster unter Doppel-Anker: c-Intervall mit |z_PDG| ≤ 2 **und** |z_diff| ≤ 0,1; Vergleich mit dem PDG-Fenster [5,99770, 6,00149] aus H706; ganze Zahlen im Fenster.
- H710d Schwellen-Robustheit: kleinste z_diff-Toleranz, ab der n_both > 1 wird.

## Entscheidung (vor der Rechnung festgelegt)

- **Trägt**, wenn: n_both(|z_diff| ≤ 0,1) = 1, der einzige Treffer 6φ ist, und der zweitbeste Kandidat mit |z_diff| ≥ 0,2 klar außerhalb liegt (Margin ≥ 2× Schwelle); und das Doppel-Anker-c-Fenster c = 6 enthält und keine zweite ganze Zahl.
- **Trägt teilweise**, wenn n_both = 1, aber die Margin < 0,2 oder das c-Fenster keine ganze Zahl enthält.
- **Widerlegt**, wenn n_both > 1 bei |z_diff| ≤ 0,1 — dann selektieren die externen Anker nicht eindeutig und die Skalar-Prämisse bleibt nötig.

Bekanntes Risiko (vorab benannt): γ_W lag nach H698 bei z = 0,75 vs PDG; erwartet wird z_diff(γ_W) ≈ +0,3 — die Eindeutigkeit hängt dann an der 0,1-Konvention (H709-Kriterium); die Margin wird deshalb explizit berichtet. Die Aussage wäre dann „daten-erzwungen unter dem H709-Kriterium mit quantifizierter Margin", nicht ein hartes 2σ-Ausschließen von γ_W.

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1/OP3 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10; m_τ(6φ) z = +0,427; m_τ* = 1776,96903 MeV reproduziert.
