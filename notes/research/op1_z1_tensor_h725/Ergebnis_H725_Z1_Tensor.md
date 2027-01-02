---
test: H725
blind: partial
not_blind: ["Zielwerte beta_sym sowie gamma_L und eta und die Boost-/Gibbs-Notizen waren bekannt", "H725b ist durch die vorab formulierte Algebra bereits entschieden", "der deklarierte Audit-Quellenkreis lag vor der Rechnung vor", "die Wolfram-Werkzeuggrenze wurde nach der Hauptrechnung in einem datierten Nachtrag dokumentiert"]
---
# Ergebnis H725: Im geprüften Bestand fehlt die kovariante Z1-Brücke; der isotrope Fluidkandidat ist algebraisch ausgeschlossen

**02.01.2027. Vorab-Notiz `Vorab_H725_Z1_Tensor.md` (Commit `36bf68340519ebd8340548d3c009edc66b8b7091`), Werkzeug-Nachtrag (`3b0a2016c66870fa741a72cd3cca526842543594`), Rechnung und Gegenprobe (Commit `caf875e854a56c10ed9f3a5c0b0b2c1cba0218fd`). Hauptrechnung `k1000_z1_tensor.py`, unabhängige mpmath-Gegenprobe `k1000b_gegenprobe.py`.**

**Urteil: widerlegt — die geprüfte Z1-Herleitungsroute trägt nicht: H725a liefert einen begrenzten Negativbefund (4/4 Pflichtbrücken nicht erfüllt), H725b ist widerlegt; alle numerischen Kontrollen und der Werteabgleich bestehen.**

## Kontrollen

- **C1 Zählpunkt und Restschranken:** Hauptrechnung mit 80 Stellen, `K = 256` und Sekanten-$\textit{findroot}$; Gegenprobe mit 50 Stellen, `K = 192` und 200 Bisektionsschritten. `x_M = 1.2925113844297802806431402429185949`, `A_M = 1.519410211585355043271738982864683`, `V_M = 0.58987405001650130109360421430745044`. Die rigorosen Intervallbreiten liegen im Hauptlauf bei `Z_tail = 1.95204483033e-83`, `A_width = 2.10843958865e-81`, `V_width = 4.46989192793e-79`, in der Gegenprobe bei `1.07618828017e-62`, `1.24388352634e-60` und `1.41302001236e-58`; alle liegen unter den vorab festen Schranken `1e-40` beziehungsweise `1e-30`.
- **Werteabgleich:** `vergleich.json` löst zwölf Werte in beiden Ausgaben auf; alle zwölf stimmen bei den ausgegebenen 35 Stellen überein und erfüllen abs und rel `≤ 1e-11`. Darunter `γ_L = 1.8646997646093725635278574167571967`, `β_sym = 0.5494056409745289986679325089666046`, `η = 0.6175295849131646954803800762900412` und `C_edge = 3.3526383958892790446101430014141148`.
- **C2 Tensoralgebra:** sympy liefert für Maxwell-, geraden, ungeraden und isotropen Rest exakt `0`. Die Fluidgleichungen haben nur `ρ = p = 0`; die unabhängige Determinantenkontrolle gibt `-2`. Die mpmath-Gegenprobe bestätigt die Identitäten an vier festen Punkten mit maximalem Rest `8.01829413028e-51`.
- **C3/C4 Negativkontrollen:** `σ'(x_M)` ist numerisch null; die rechte Ableitung ist `2.1818640333094872685346751686596837 > 1e-3`. Der isotrope Faktor `1.5764665097395817090185716111714644` liegt um `0.28823325486979085450928580558573222` neben `γ_L`; der Vektorfaktor `1.196808206148623582274234397742161` um `0.66789155846074898125362301901503571`. Beide Abstände übertreffen die Trennschärfe `1e-3` deutlich.
- **Frame und Versatz:** Gerechnet wurde in R beziehungsweise im Ruhesystem der Zähl- und Feldanordnung; der einzige Transport ist der reine Schub R → M über `U(a)`. `J_B`, `D_MT`, geboostete Temperaturen und Mischungswinkel wurden nicht verwendet. `Z` und `s` bleiben bei fester Bad-Ruhe invariant; `γ_L` wird nur als Feldenergie-Faktor des registrierten Maxwell-Feldes kontrolliert, nicht als generischer Zeitfaktor. Die Übersetzung ändert das Urteil nicht. Die Identifikation des leiterintern gerechneten `η` mit der **physikalischen** Boost-Rapidität ist gerade die offene T4-Brücke und wurde nicht als Prämisse versteckt.
- **Wolfram-Grenze:** Eine vollständige Wolfram-Gegenprobe steht aus. Lokale Engine und lokaler Connector meldeten `not_activated`; spätere Wolfram|Alpha-Aufrufe brachen mit Transportfehlern ab. Erfolgreich waren nur die in `k1000b_wolfram_partial.txt` wörtlich dokumentierten Spot-Checks; der Spot-Check an einem gerundeten Hauptlaufwert ist keine unabhängige Wurzel. Die unabhängige Gegenprobe wurde daher gemäß datiertem Nachtrag mit mpmath geführt. Es wird keine erfolgreiche vollständige Wolfram-Prüfung behauptet.
- **Entwicklungsläufe:** Der nicht aktivierte Wolfram-Lauf und das API-Abbruchprotokoll sind erhalten. Der erste mpmath-Lauf rundete die Restintervallbreiten zu `0.0`; seine Dateien sind ebenfalls erhalten. Vor dem finalen Lauf wurde nur die Intervallauswertung mit 90 Guard-Stellen versehen. Keine Hypothese, kein Quellenkreis und keine Schranke wurde geändert; Details stehen in `k1000b_entwicklung.md`.
- **Unabhängige Reviews:** Der Mathematik-Review fand keine Fehler, rechnete selbst aber nur in doppelter Präzision. Der Audit-Review bewertet T2 strenger als fehlend für die S2-Leiter (0/4), während die Hauptrechnung die allgemeine externe Tensoralgebra eingeschränkt mitzählt (1/4). Beide Lesarten verfehlen 4/4; das Urteil ist davon unberührt. Details und Review-Grenzen stehen in `k1000_reviews.md`.
- **QAM:** Akte und MMA-Quittung liegen nach ihrer Erzeugung unter `qam/`; die zugehörigen Hashes und der Status werden in `README.md` festgehalten. Die Quittung ist Buchführung, keine Herleitung.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H725a/T1 Tensor | „Die Zählung gibt bislang keinen solchen Tensor“; keine Konstruktion `K` aus `Z,A,V,s,σ` im Quellenkreis | registrierte Definition erforderlich | **fehlt** |
| H725a/T2 Boost-Gesetz | `f(a)=K(U,U)` ist für ein externes festes `K` registriert; H520 findet für geboostete Punktierungen „ohne exaktes Gesetz“ | Transformation und Verbindung zur S2-Kette erforderlich | **nur eingeschränkt vorhanden**; strenger Review: für S2 **fehlt** |
| H725a/T3 Flächentransport | Ein mitbewegter Flächendenner wird nur als nicht ausgeschlossene offene Möglichkeit genannt | registrierte Abbildung inklusive Nennerregel erforderlich | **fehlt** |
| H725a/T4 M-Punktauswahl | `x_M` folgt aus `Z=1`; „auch keine Regel, die den physikalischen M-Punkt auf seiner Boost-Bahn auswählt“ | unabhängige Gleichung für `x_M` **und** `a_M` ohne β_sym/Z1 | **fehlt** |
| H725a gesamt | Hauptrechnung 1/4 eingeschränkt vorhanden; strenger Review 0/4 | **4/4 zwingend** | **Negativbefund** |
| H725b isotroper Fluidtensor | Boost verlangt `p=ρ`, Spurfreiheit `p=ρ/3`, Maxwell-Längsdruck `p=-ρ`; Symbollösung nur `ρ=p=0`, Determinante `-2` | von null verschiedene gemeinsame Lösung erforderlich | **widerlegt** |
| C1/C2/C3/C4 | Alle Rest-, Tail-, Trennschärfe- und Algebra-Checks PASS | unveränderte Vorab-Schranken | **erfüllt** |
| Gegenprobe | 12/12 Werte gleich bei 35 ausgegebenen Stellen; abs/rel `≤ 1e-11` | alle Vergleiche erforderlich | **erfüllt** |

## Warum die Herleitungsroute nicht trägt

1. **Skalare sind noch kein Tensor.** H519 liefert `Z,A,V,s,σ` und eine Entropiedichte-Relation. Daraus folgt keine symmetrische Observable `K_μν` und keine Kontraktion mit einer Vierergeschwindigkeit. Die allgemeine Boostalgebra aus `op1_z1_boosttensor.md` setzt genau einen solchen externen Tensor bereits voraus.
2. **Eine offene Möglichkeit ist keine registrierte Abbildung.** Endpunktidentität, nichtglattes Kaskadenereignis, mitbewegter Flächendenner und andere Entropieauslesen werden in der Gibbs-Notiz ausdrücklich nur als nicht ausgeschlossen genannt. Sie erfüllen T3/T4 erst mit einer eigenen Definition und Dynamik; diese fehlt im deklarierten Quellenkreis.
3. **Die M-Punktauswahl wäre sonst zirkulär.** `x_M` ist durch die Zählgleichung eindeutig, aber `a_M = artanh β_sym` verwendet genau die zu erklärende Identifikation. Die Kontrollrechnung darf `η` als Kontrollpunkt benutzen; sie darf daraus keine unabhängige physikalische Auswahl ableiten.
4. **Isotropie und Maxwell-Profil sind unvereinbar.** Aus `f(a)=ρ cosh(2a)` auf einem Intervall folgt `p=ρ`; Spurfreiheit in `(+---)` verlangt `p=ρ/3`, das Maxwell-Längsdruckprofil `p=-ρ`. Jede Paarung erzwingt `ρ=0`. Ein achsensymmetrischer externer Maxwell-Tensor bleibt algebraisch möglich, ist aber keine Konstruktion aus der Zählleiter und erfüllt T1–T4 nicht.
5. **Zahlenübereinstimmung ist hier nur Kontrolle.** `cosh(2η)=γ_L` und die Reproduktion von `C` bestätigen die bereits registrierten Relationen. Sie liefern weder den fehlenden Tensor noch den Flächentransport noch die Rapiditätsauswahl.

## Lesart

- **Hergeleitet beziehungsweise rechnerisch bestätigt:** die skalaren Gibbs-Relationen, die Boost- und Isotropiealgebra, die rigorosen Abschneideintervalle und der unabhängige Werteabgleich. H725b ist bereits durch reine Algebra entschieden; die Numerik bestätigt nur.
- **Gesetzt bleibt:** S2 mit C1–C3, Z1 und die Frame-Zuordnung. Ebenso gesetzt wären eine neue Tensor-Proportionalität, ein mitbewegter Nenner oder eine Rapiditätsauswahl; keine davon wurde eingeführt.
- **Nachträglich verwendet:** nichts für das Urteil. Die partiellen Wolfram-Spot-Checks und die Reviews ändern kein Vorab-Kriterium. `C_edge` wird nur als Matching-Konstante **in führender Ordnung** interpretiert; ein exaktes Kantengesetz höherer Ordnung wurde nicht bewiesen. Die rechte Ableitung `2 ln 2 sinh(2η)` bezieht sich auf `σ = ln 2 cosh(2a)`; in der normalisierten Gleichung `σ/ln 2 = cosh(2a)` lautet sie `2 sinh(2η)`.
- **Grenze des Negativbefunds:** Er gilt nur für den vollständig deklarierten Quellenkreis. Benachbarte Dateien mit Tensorbezug außerhalb dieses Kreises wurden nicht auditiert; universelle Abwesenheit wird nicht behauptet.
- **Seed und Register:** **6 Zahlen, 1 Bit, 8 Setzungen unverändert**; Register v5.16.0 unverändert. OP1–OP5, C5 und C6/T2 bleiben offen; H102 bleibt widerlegt/eingefroren; CT-001/CT-002 bleiben unverändert. Keine Zenodo-/Tag-/Release-Aktion und keine Veröffentlichung.
- **Offene methodische Arbeit:** die vollständige Wolfram-Gegenprobe bleibt wegen der dokumentierten Werkzeugblockade ausständig. Eine nächste physikalische Frage müsste eine neu motivierte Struktur für T1/T3/T4 benennen und ihren Quellenkreis vorab festlegen; aus diesem Lauf folgt kein weiterer Kandidatenscan.

Vergeben: **H725, k1000, v5-r239**. Nächste freie Nummern: **H726, k1001, v5-r240**.
