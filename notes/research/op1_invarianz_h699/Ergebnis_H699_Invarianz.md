---
test: H699
blind: partial
not_blind: ["H694/H695/H696/H697/H698 lagen vor (Koide 6 phi, Selektor-Scan 0 Treffer, gamma_W als Wandwert)", "Autor: Kandidat 5 (Lorenzinvarianz von m_tau) testen"]
---

# Ergebnis H699: 6 phi ist unter den skalar kodierten Kandidaten der einzige invariante Treffer fuer m_tau — Selektor Lorentzinvarianz von m_tau (Praemisse) selektiert 6 phi eindeutig

**29.12.2026. Vorab `Vorab_H699_Invarianz.md` (Commit cb79fc7c, vor der Rechnung). Skript `k974_h699_invarianz.py` (`k974_out.txt`, `k974_daten.json`); Gegenprobe `k974b_gegenprobe.py` (mpmath 50) (`k974b_out.txt`, `k974b_daten.json`); `vergleich974.json` 6/6. Status: H699a-c — Urteil: **traegt** (mit Praemisse): Kriterium H699b erfuellt — unter allen Kandidaten-gamma mit |z|<=2 gegen PDG 2026 ist 6*Z3 = 6 phi der einzige skalar kodierte Treffer (z = 0,427); gamma_W (z = 0,747) trifft ebenfalls, ist aber als Wandwert mit Zaehlverletzung 4,7e-4 nicht skalar kodiert. Die Praemisse "m_tau ist ein Lorentz-Skalar" ist gesetzt, nicht abgeleitet. OP1 bleibt offen; Seed-Liste 6/1/8, Register v5.16.0 unveraendert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | beta via gamma_Z, \|d\| = 5,93e-11; m_tau(6Z3) z = 0,427 | \|d\| <= 1e-10 | PASS |
| H699a Invarianz-Status | gamma_Z frame-abhaengig (H98/H15), 6 phi skalar, gamma_W Wandwert | Bericht | 6 phi invarianter Kanal |
| H699b Eindeutigkeit | 2 Kandidaten mit \|z\|<=2 (6 phi z=0,427; gamma_W z=0,747); skalar kodiert: nur 6 phi | eindeutiger skalarer Hit | **erfuellt** |

## Lesart

Die Frage "welcher Wert wann genommen wird" (H696: kein Selektor gefunden) bekommt eine moegliche Antwort: Wenn m_tau als Lorentz-Skalar vorausgesetzt wird, ist 6 phi der einzige skalar kodierte gamma-Kanal, der PDG 2026 innerhalb 2 sigma trifft — gamma_Z scheidet als frame-abhaengige Zaehlregel-Zuordnung aus, gamma_W als Zaehlverletzer. Die Selektion ist damit erklaert unter der Praemisse der Skalar-Natur von m_tau; die Praemisse selbst ist physikalisch motiviert (Masse ist ein Skalar), aber im Modell gesetzt, nicht bewiesen. OP1 offen. Teilweise blind — kein Mensch hat geprueft.
