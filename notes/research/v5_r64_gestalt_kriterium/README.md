# v5-r64: Das Gestalt-Kriterium — die Schließungsbedingung wird zweidimensional (Punkt 118, k801)

Runde mit einer Rechnung (k801, mpmath dps 30, Vorab-Protokoll G1–G8 im
Skriptkopf, RAM-Check 9,5/31,1 GB, **nicht blind**), am 10.12.2026
(Commit 4a31fe56). Anschluss an k799/k800 („weiter“, 10.12.2026): k799 hatte die
H543-Schlussregel als instabil entlarvt (gesetztes C erzeugt Maximum); k801
quantifiziert, welche fallenden Terme die Stelle überhaupt ALS MINIMUM schließen
können. Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert
(eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich).

Ordner: `notes/research/op_stelle_aufbau_2026_12_09/` (k801 mit `run/`-Ausgabe).

| Teil | Inhalt | Urteil |
|---|---|---|
| Kriterium (zweidimensional) | Für fallende f mit f′(η_t) < 0: **(C)** C_req(f) = E_int′(η_t)/\|f′(η_t)\| — Schließung (E_ges′(η_t) = 0); **(S)** f″/f′(η_t) < E_int″(η_t)/E_int′(η_t) = −r — Stabilität (E_ges″(η_t) > 0) | fixiert (G1–G8) |
| V0 (37 Prüfungen, 0 FAIL) | r-Reproduktion 4/4 (2,062/2,831/3,106/4,468 gegen k799), C_req-Regression 4/4 (0,0379127/0,181428/0,0650392/0,334829), der k799-Maximum-Befund p = 1 in allen 4 Fällen reproduziert, f′/f″ analytisch gegen zentrale Differenz ≤ 3,9·10⁻⁹, Stabilitätsurteil analytisch UND direkt (5-Punkt-Schablone auf E_ges) 24/24 identisch | erfüllt |
| Ergebnis 1 (p_min-Schwelle) | Familie f_p = sech^p(2η), p ∈ {1,…,6} ganzzahlig, Argument 2η fix (kein neuer Skalenparameter, keine kontinuierliche p-Optimierung — sonst Tuning). Analytisch f″/f′ = 2(sech²2η − p·tanh²2η)/tanh 2η, also **p_min = (sech² + r·tanh/2)/tanh² = 1,6252 / 2,0809 / 2,2438 / 3,0505** (Var a ε=½/1, Var b ε=½/1). Erst p ≥ p_min liefert ein Minimum; **sech selbst (p = 1, f″/f′ = −1,007) kann die Stelle prinzipiell nie stabil schließen** | erfüllt (exakt) |
| Ergebnis 2 (Near-Invarianz der Größe) | C_req(p)/C_req(1) = sech^{1−p}(2η_t)/p ist analytisch exakt: **0,9324 (p=2) / 1,1590 (p=3) / 1,6209 (p=4)** — die GRÖSSE bleibt für p = 2..4 im Faktor 0,93–1,62 bei den dokumentierten Posten-Werten. **Die Gestalt, nicht die Größe, war das Problem.** k798 antwortete auf die Größe, k801 auf die Gestalt — zusammen die vollständige Schließungsbedingung | erfüllt (exakt) |
| Ergebnis 3 (Tabelle, 24 Paare, alle berichtet) | **16 von 24 (Fall, p)-Paaren erfüllen (S)**; kleinste Größen-Abstände zu den vier k798-Anker-Posten unter den stabilen Paaren: **4,91 %** (Var a ε=½, p=4, C_req 0,061454, gegen H469 0,06463) und **6,98 %** (Var a ε=½, p=2, C_req 0,035348, gegen k515 0,038); weitere: 12,1 % (Var a ε=1, p=4, gegen k742), 13,3 % (Var b ε=½, p=5, gegen QAM), 15,9 % (Var a ε=1, p=3, gegen QAM), 16,6 % (Var b ε=½, p=3, gegen H469). Grenzfälle: Var a ε=1 mit p=2 verletzt (S) um 4,8 %, Var b ε=1 mit p=3 um 1,9 % — p_min liegt knapp über den Ganzzahlen | Voröffnungen, KEINE Treffer |

Kern:
- **Die Schließungsbedingung ist jetzt zweidimensional und vollständig
  quantifiziert:** (C) Größe UND (S) Gestalt. Die k798-Maschine (Nullmodell über
  den vollen Pool 3589) auf die neuen C_req(p)-Werte ist der naheliegende nächste
  Rundeneinsatz — **Nutzer-Entscheid** (Voröffnungen 4,91 %/6,98 % sind keine
  Treffer; Look-elsewhere: 24 (C,S)-Paare, hier nur 4 Anker statt des vollen
  Pools).
- **Kein Widerspruch zu k799:** die H543-Lücke bleibt; k801 liefert die exakte
  Form des Stabilitäts-Zusatzes, den jede künftige Berichtigung der Schlussregel
  braucht.
- **Gestalt-Spannung:** die Anker-Posten liegen mit 0,010–0,63 % praktisch AUF
  den sech-C_req-Werten (p = 1, Maximum — genau der Gestalt, deren Schlussregel
  k799 als Maximum entlarvt hat); jede stabile Gestalt verschiebt C_req um
  ≥ 4,9 % und gibt die Prozent-Präzision der p=1-Übereinstimmung auf.
- **Verbleibende Wege unverändert:** (β) Wand-Dynamik (neuer Posten),
  T_U-Posten (Nutzer-Entscheidung), H543-Berichtigung (Nutzer-Entscheidung).

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP1 bleibt offen — Guards stehen).
Register v5.12.0 unverändert, Seed-Liste gleich.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r65; nächste freie Nummern ab H544, k802, Punkt 119 (gegen
main und offene Zweige prüfen).
