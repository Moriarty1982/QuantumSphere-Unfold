# Vorab H699 (k974, v5-r213) — Selektor durch Invarianz: folgt gamma = 6 phi fuer Massen aus der Lorentz-Invarianz von m_tau?

**Zeitpunkt:** vor der Rechnung, 29.12.2026 (Commit dieses Vorabs).
**Autor:** „ja“ — Kandidat 5 (Selektion durch Invarianz) testen: m_tau ist Lorentz-Skalar -> invarianter Kanal (6 phi / Koide); gamma_Z bleibt frame-seitig (beta_sym).
**Blindheit:** teilweise blind — H694–H698 (Split gamma_Z vs 6 phi, kein Selektor, kein Frame-Transport, gamma_W nicht kodiert), H633 (L1–L4, x = gamma/6), H98/H15 (Zaehlregel-Zuordnung frame-abhaengig), Frame-Werkzeug-Matrix (Ruhemassen invariant) lagen vor; blind ist der Invarianz-/Eindeutigkeits-Scan.

## Vorwissen geprüft
- Frame-Werkzeug-Matrix: „Ruhemassen, Polmassen: invariant (Lorentz-Skalar)“ (belegt); gamma_L als Energiedichte belegt, als Lorentz-Faktor Lesart Z1 (gesetzt); J_B kehrt Vorzeichen um; kein kinematischer Faktor M<->T.
- H98/H15: Zuordnung der Zaehlregeln zu den Frames ist frame-abhängig (Sonderstellung bestätigt, Grund unbekannt) -> gamma_Z ist frame-seitig.
- H683/H695: beta_sym braucht gamma_Z exakt. H694: PDG 2026 final m_tau = 1776,93 +- 0,09; Koide 6 phi z = 0,43; H102/gamma_Z z = 2,27 widerlegt. H696: kein Selektor-Kandidat. H697: kein Frame-Transport gamma_Z->6 phi. H698: gamma_W eigener Wandwert.
- Z3 = phi = 0,0395773 (Messzahl, skalarer Versatz); 6*Z3 = 0,2374638.

## Frame und Versatz (Pflicht)
- m_tau ist Skalar (invariant); gamma = 6 phi aus skalarem Versatz -> invarianter Kanal. gamma_Z aus frame-abhängiger Zählung -> frame-Kanal. Vergleich in M; beta-Abbildung T6.

## Aufbau (k974)
- **K0:** beta(gamma_Z/gamma_T) reproduziert beta_sym_voll auf <= 1e-10; m_tau(6 phi) z = 0,43 vs PDG 2026; gamma_T(1/2) reproduziert.
- **H699a (Invarianz-Status):** gamma_Z hängt an der frame-abhängigen Zählregel-Zuordnung (H98/H15) -> variant; 6*Z3 = 6*phi hängt am skalaren Versatz -> invariant. Bericht mit Fundstellen.
- **H699b (Eindeutigkeit des invarianten Kanals):** Scan aller Kandidaten-gamma (Tokens + Kombis, Shifts {0,±1/2}): m_tau(gamma) vs PDG 2026 mit |z| <= 2 -> welche gamma treffen? Davon: welche sind invariant (aus skalaren Bausteinen: Z3, pi, ln3, ...)? Ist 6 phi der einzige invariant treffende Kandidat?
- **H699c (Schluss):** m_tau als Skalar erzwingt den invarianten Kanal -> gamma = 6 phi (Koide). gamma_Z bleibt frame-seitig fuer beta_sym. Selektor = Invarianzforderung, keine Willkür. Prämisse „m_tau ist Lorentz-Skalar“ offen markieren (Standardphysik, nicht aus dem Bestand hergeleitet).

## Hypothesen und Kriterien
- **H699b:** Anzahl treffer mit |z|<=2; Anzahl davon invariant; Kriterium: 6 phi ist der einzige invariant treffende -> Selektor = Invarianz. Sonst: mehrere invariante Treffer -> kein eindeutiger Selektor.
- Gegenprobe k974b (mpmath 50), vergleich.json.

## Folge, vorab festgelegt
- Eindeutig (nur 6 phi invariant + treffend): Selektor = Lorentz-Invarianz der Masse; OP1 hat strukturelle Antwort (noch nicht voll hergeleitet, da „Skalar“ Prämisse). OP1 bleibt formal offen, aber Selektor dokumentiert.
- Nicht eindeutig: bleibt bei H696 (kein Selektor). Seed-Liste/Register unverändert in jedem Fall.

## Guard
Register v5.16.0 und Seed-Liste unverändert; veröffentlichte TeX/PDF eingefroren; nichts veröffentlicht; Zenodo nur mit Freigabe des Autors.
