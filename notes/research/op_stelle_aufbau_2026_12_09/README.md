# Aufbau der Stelle: der Zustand zwischen den Sektoren als Objekt (Erkundung, nicht blind, 09.12.2026)

**Ergebnis in einem Satz:** In der minimalen Konstruktion der Stelle (M- und T-Modus mit der Bestands-Kinematik, Vermittler nach k185, Kopplung ε) legt
nichts η fest — dreifach geprüft: Die Kopplungsenergie hat kein Extremum in η (k771, in beiden Varianten streng monoton, strukturell, weil dK/dη positiv
semidefinit ist), die freie Energie bei endlicher Besetzung ebenfalls nicht (k773, keine innere Extremstelle in der ganzen τ–ε-Wolke), und die
Resonanzstellen des Vermittlers treffen den Zielwert nur, wenn man seine Masse auf m = 1,0510 ω_T setzt, woran kein vorab festgelegter Wert herankommt
(k772, nächster Kandidat ln 3 mit 4,6 % Abstand). Die Stelle braucht einen Term, der die Monotonie bricht; die Konstruktion allein aus Verstimmung und
Kopplung erzeugt kein Gleichgewicht.

Auftrag des Autors: „vielleicht müssen wir die Stelle erst noch aufbauen, evtl. gleichzeitig mit Vorschlag b" (09.12.2026, nach der Rekonstruktion der
Verhältnis-Idee: Skalenquotient → Frame-Symmetrie → Spektralquotient, keine der Lesarten erzeugt die anderen). Vorschlag b = der Zustand zwischen den
Sektoren als eigenständiges Objekt; die Stelle ist derselbe Gegenstand, jetzt gegen das Profil A1–A5 aus `../op_mediator_profile_2026_11_18/` gebaut.
Keine H-Nummer, keine Vorhersage berührt.

## Vorwissen geprüft
- `../op_mediator_profile_2026_11_18/`: Profil A1 (η als Ergebnis) bis A5 (Skala); I1 zwei von fünf Übersetzungen, I4 Skala ohne Zahlen, k185 η als Eingabe; offener Schritt „A1 direkt: Extremum der Kopplungsenergie bei verstimmten Spektren".
- `../op_root_map_2026_11_18/`: fünf Übersetzungen einzeln gesetzt; die Schicht muss eigenen Zustand zwischen den Sektoren haben, kein Frame-Wechsel (Rovelli–Speziale).
- `../op1_readout_frequency_2026_11_17/`: ω_T = ln 2·T_H, ω_M = γ_L·ω_T, ω_M/ω_T = γ_L = 1,8647, η = 0,6175.
- H74/H75 (`predictions/`): direkte Kopplung stabil nur bei Verstimmung |Δω²| > 2ε.
- k185 (`../v4_10_0_w1/Erkundung_Konnektor_Kinematik.md`): Vermittler zwischen M- und T-Bild, q² = 0 bzw. ±2m² sinh 2η.

## Definition der Stelle (Minimalkonstruktion)
Einheiten ω_T = 1 (die T-Auslesefrequenz ln 2·T_H skaliert heraus). Moden nach dem Bestand:
- M-Modus: ω_M(η) = cosh 2η (Auslesefrequenz-Notiz),
- T-Modus: ω_T = 1,
- Vermittler V: ω_V²(η) = 2m² sinh 2η (k185-Kinematik), m = ω_T bzw. frei.

Zwei Varianten: (a) direkte Kopplung M–T mit ε (H74-Situation), (b) Kopplung M–V–T mit ε an beide (eigener Zustand zwischen den Sektoren). Kopplungsenergie
E_int = E_Nullpunkt(gekoppelt) − ½Σω_i; freie Energie F(ω) = τ·Σ ln(2 sinh(ω/2τ)) der Normalmoden gegen die unkoppelten Moden.

**Vorab festgelegte Listen** (in den Skriptköpfen, vor der Auswertung fixiert): ε/ω_T² ∈ {½, ⅔, ¾, 1, 5/4, 3/2, 2, ln 2, 2 ln 2, ln 3, ln 4, √2, √3, π/2, 5/3};
τ/ω_T ∈ {0,1; 0,3; 1; 3}; m/ω_T ∈ {½, 1/√2, ⅔, ¾, 1, 5/4, 3/2, ln 2, ln 3, √2, √3, π/2, 5/4, 4/3}.

## Rechnung 1 (k771): A1 direkt — kein Extremum der Kopplungsenergie
Skript `k771_gleichgewicht_eta.py`, Ausgabe `run/k771_stdout.txt`. Gitter 5001 η-Punkte auf [0; 2,5], ε-Wolke logspace 10⁻³…20.

- Beide Varianten: **keine innere Extremstelle** für jedes ε der vorab festgelegten Liste und die Gitterränder.
- Struktureller Grund (nicht Gitterartefakt): In beiden Varianten hängt K(η) nur über wachsende Diagonaleinträge von η ab (cosh² 2η bzw. 2 sinh 2η), dK/dη
  ist positiv semidefinit, also steigt die Nullpunktsenergie streng monoton; E_int bleibt negativ und nähert sich 0 (Kopplungswirkung verschwindet bei
  großer Verstimmung). Ein Gleichgewicht kann in dieser Konstruktion nicht entstehen.
- Verdict: A1 entfällt für die Minimalkonstruktion. Die Verstimmung allein — die nach A3 sogar *notwendig* ist — erzeugt keinen Vorzugspunkt.

## Rechnung 2 (k772): Resonanzstellen des Vermittlers — an freies m gebunden
Skript `k772_resonanzstellen.py`, Ausgabe `run/k772_stdout.txt`. Resonanzbedingungen bei ω_V² = 2m² sinh 2η:

| Fall | Bedingung | Ergebnis | γ_L dort |
|---|---|---|---|
| m = ω_T, Resonanz mit T | 2 sinh 2η = 1 | η = 0,2406 | 1,1180 |
| m = ω_T, Resonanz mit M | 2 sinh 2η = cosh² 2η (s = 1, Doppelpol) | η = 0,4407 | **√2 = 1,4142** |
| m frei, Resonanz mit M auf η_target | — | verlangt m = 1,0510 ω_T | 1,8647 |
| m frei, Resonanz mit T auf η_target | — | verlangt m = 0,5637 ω_T | 1,8647 |

Kein vorab festgelegter m-Wert trifft: nächster Kandidat ln 3 = 1,0986 (Abstand 4,6 %), dann 1 (4,9 %). Bemerkenswert, aber kein Befund: Die Resonanz mit M
bei m = ω_T liefert exakt γ_L = √2 — ein sauberer Wert an der falschen Stelle (Ziel 1,8647, Abstand 24 %).
- Verdict: Die Resonanz legt η nur fest, wenn m festgelegt ist; m ist frei (A5). Keine Ableitung, sondern eine *Bedingung an die fehlende Skala*.

## Rechnung 3 (k773): Freie Energie bei endlicher Besetzung — bricht die Monotonie nicht
Skript `k773_freie_energie.py`, Ausgabe `run/k773_stdout.txt`. Dieselben Matrizen, F statt E, τ-Wolke {0,1; 0,3; 1; 3} × ε-Liste.
- Beide Varianten: **keine inneren Extremstellen** in der gesamten τ–ε-Wolke. Der Entropieterm verschiebt E_int, kippt seine Monotonie aber nicht.
- Verdict: auch der thermische Monotonie-Brecher entfällt für diese Konstruktion.

## Befund
1. **Die Minimalkonstruktion erfüllt A1 nicht — dreifach gestützt** (Kopplungsenergie, Resonanz, freie Energie). Das ist ein sauberes Negativergebnis über
   die gesamte Klasse „Moden-Tripel mit Bestands-Kinematik und konstanter Kopplung".
2. **Die Monotonie ist strukturell.** Solange die einzige η-Abhängigkeit in wachsenden Frequenzquadrat-Einträgen besteht und ε konstant ist, gibt es kein
   Gleichgewicht. Das Profil muss verschärft werden: Die Stelle braucht **mindestens eine zweite η-abhängige Größe**, die gegenläufig wirkt.
3. **Kandidaten für den Monotonie-Brecher (nicht gerechnet):**
   a. **Laufende Kopplung ε(η) aus dem Kondensat (I4):** Der Vermittler trägt dann zwei Zustandsgrößen (m und ε); A5 und A1 könnten zusammenkommen. Die
      ε-η-Beziehung steht nicht im Bestand — erst Profil, dann Rechnung.
   b. **Besetzte Stelle statt Vakuumstelle:** feste Besetzung der V-Moden (Kondensat ~ I4) statt thermischer Wolke; die Besetzungskopplung ε·n_V wirkt
      gegenläufig, weil n_V von ω_V abhängt.
   c. **Die Wand u² = 0 als Ort statt Moden-Tripel:** Dort sitzt nach r24.4 die Auslese; die Stelle wäre dann eine Bedingung, kein Oszillator — jenseits
      der hier gescheiterten Klasse.
4. **Was unberührt bleibt:** I1 bleibt der einzige Kandidat mit zwei Übersetzungen (Profil, Befund 2). Die Moden-Stelle und die String-Brücke sind
   konkurrierende Aufbauten; das Negativergebnis trifft I1 nicht.
5. **Nebenbefund für die Verhältnis-Frage:** Die Resonanz mit M bei m = ω_T gibt γ_L = √2 exakt. Die Stelle kann also sehr wohl *saubere* Werte liefern —
   nur nicht den gemessenen. Das stützt die Lesart, dass η nicht aus der Kopplungsstatistik kommt, sondern aus einer Struktur, die im Bestand noch fehlt.

## Ehrliche Buchführung
- **Nicht blind:** η_target = 0,6175 war vor allen drei Rechnungen bekannt; alle drei sind Verwerfungsprüfungen, keine Blindvorhersagen. Der Befund
  „kein Extremum" ist davon unabhängig; die m-Bedingung aus k772 hängt am Zielwert.
- Vorab festgelegte Listen im Skriptkopf, vor der Auswertung fixiert; die τ-Liste wurde für k773 nach k771 fixiert (vor dessen Einsicht in k773-Werte).
- OP1 bis OP5, C5, C6/T2 offen; keine H-Nummer; keine Vorhersage berührt; Register v5.12.0 unverändert.

## Nächste Schritte (Vorschlag)
1. **ε(η) aus dem Kondensat (3a) profilieren:** Was müsste die Kopplung tun, damit E_int(η) bei 0,6175 ein Minimum hat? (Umkehrfrage: gesuchte ε(η) aus
   dE/dη = 0 explizit ausrechnen — das liefert das Anforderungsprofil an den Kandidaten I4, bevor eine Dynamik erfunden wird.)
2. **3b rechnen:** feste Besetzung der V-Moden statt thermischer Wolke, dieselben Matrizen (direkt als k774 möglich).
3. Parallel weiter verfolgen: **I1 auf eine dritte Übersetzung prüfen** (offener Schritt aus dem Vermittler-Profil, steht unter dem Vorbehalt des Autors
   für zurückgestellte Ideen).

## Nachtrag (09.12.2026): Rechnung 4 (k774) — die Umkehrfrage beantwortet, keine Bestands-Familie genügt
Skript `k774_laufende_kopplung.py`, Ausgabe `run/k774_stdout.txt`. Nicht blind (η_target bekannt). Vorab festgelegte c-Liste im Skriptkopf
(15 Werte, ½…π/2).

**Stufe 1 — Anforderungsprofil (Nullkline).** Damit dE_int/dη = 0 gilt, muss die Kopplung mit η **wachsen**; die nötige Steigung am Zielwert beträgt

| (η, ε) | ε′_req, Variante a | ε′_req, Variante b |
|---|---|---|
| (0,6175; ½) | 0,70 | 0,82 |
| (0,6175; 1) | 1,43 | 1,68 |

(bei ε = 2 beide Varianten nicht definiert — dort ist die gekoppelte Matrix indefinit; das trifft exakt die H74-Grenze ε < ½ sinh² 2η ≈ 1,247 ω_T² am
Zielwert, eine ungesuchte Konsistenzprobe der Rechnung gegen den Bestand.)

**Stufe 2/3 — Familien-Scan.** Drei vorab festgelegte Familien aus den Skalen des Bestands: F1 ε = c·2 sinh 2η (k185), F2 ε = c·cosh 2η (M-Skala),
F3 ε = c·cosh² 2η. Ergebnis:

- Variante a (direkte Kopplung): **keine inneren Minima** in irgendeiner Familie über die ganze c-Liste.
- Variante b (Vermittler): nur **F2 hat überhaupt Minima**, und nur in einem schmalen c-Fenster (c ≈ 0,5–0,75); sie sitzen bei η ≈ 0,97–1,94. Das
  nächstliegende erreichbare Minimum liegt bei η = 0,968 (c = 0,7472 — auffällig nahe an der vorab festgelegten ¾, aber am falschen Ort, Abstand 0,35 zu
  η_target). F1 und F3: keine Minima.
- Kein c in der Liste legt ein Minimum auf η_target.

**Verdict und verschärftes Profil.** A1 bleibt offen, aber die Anforderung an die Stelle ist jetzt quantitativ: Die zweite η-abhängige Größe darf **keine
skalierte Kopie der Bestands-Skalen sein** (sinh 2η, cosh 2η, cosh² 2η scheiden als ε(η)-Form aus bzw. setzen das Minimum strukturell an den falschen Ort).
Sie braucht eine eigene η-Abhängigkeit — die naheliegenden Kandidaten sind die Besetzung der V-Moden (n_V hängt über ω_V mit eigener Kurve von η ab) oder
eine Bedingung an der Wand u² = 0 statt einer Kopplungsstärke. Für den Kandidaten I4 heißt das: nicht „irgendeine Kopplung aus dem Kondensat“, sondern eine,
deren η-Verlauf durch die Steigungstabelle oben messbar festgelegt ist.

## Nachtrag (09.12.2026): Rechnung 5 (k775/k775b) — Besetzung analytisch ausgeschlossen, Klasse geschlossen
Skripte `k775_besetzte_stelle.py` und `k775b_gegenprobe_monotonie.py`, Ausgaben `run/`. Nicht blind (η_target bekannt). Vorab festgelegt: N_V-Liste
{1, 2, 3, 4, 5, 6, 8, 10} (kleine ganze Zahlen — Besetzungszahlen sind natürlich ganz), ε aus der k771-Liste, zwei Lesungen von ω_V_eff (nackter
Vermittler √(2 sinh 2η); vermessener V-Eigenwert mit Moden-Tracking).

**Befund:** Kein (ε, N_V)-Paar erzeugt irgendein inneres Minimum — nicht nur keins am Zielwert, sondern überhaupt keins. Der Grund ist strukturell und
hebt die Erwartung aus dem Skriptkopf („der Besetzungsterm kippt die Monotonie“) als falsch:

1. E_int(η) wächst im gesamten stabilen Bereich streng monoton (k771),
2. N_V·ω_V(η) wächst ebenfalls (ω_V² = 2 sinh 2η ist analytisch monoton; auch der getrackte V-Zweig wächst),
3. eine Summe zweier monoton wachsender Terme hat kein inneres Minimum — punktum.

**Gegenprobe (k775b):** Unabhängige Zweitimplementierung mit sympy (exakte Charakterpolynom-Wurzeln) und mpmath (30 Stellen) statt numpy bestätigt beide
Monotonien: kleinste gemessene Steigung von E_int je ε positiv (Minimum 6,8·10⁻⁶ bei ε = ½, erwartungsgemäß gegen 0 bei großem η), getrackter V-Zweig
überall wachsend. **Am 10.12.2026 in Wolfram gegengeprüft.** Die [Wolfram-Ausgabe](run/k775b_wolfram_out.txt) bestätigt beide Monotonien auf den geprüften Gittern.

## Abschlussurteil über die Oszillator-Klasse
Mit k775/k775b ist die Klasse **„Moden-Tripel mit Bestands-Kinematik (ω_M = cosh 2η, ω_T = 1, ω_V² = 2 sinh 2η) und beliebiger Kopplung, thermischer
Wolke oder Besetzung“ vollständig verworfen**: kein Verfahren dieser Klasse kann η als Gleichgewicht festlegen, weil jeder Energieteter in η monoton
wächst. Fünf Rechnungen (k771, k772, k773, k774, k775/k775b), ein einheitliches Urteil: **widerlegt** als Aufbau der Stelle.

Daraus folgt die scharfe Alternative für den weiteren Aufbau:
- **(α) Die Kinematik selbst ist die Setzung.** Solange jede η-Abhängigkeit als wachsende Frequenz angesetzt wird, gibt es strukturell kein Gleichgewicht.
  Die Stelle braucht eine Größe, die mit η *fällt*. Nichts in den Bestands-Skalen tut das; die ω(η)-Beziehungen sind damit die eigentlichen Setzungen,
  die eine Schließung von OP1 angreifen müsste — nicht die Kopplung.
- **(β) Die Wand u² = 0 als Bedingung statt Moden-Tripel.** Ein Aufbau, der keine Energie in η ist, kann das Monotonie-Argument nicht treffen; das ist der
  verbleibende Aufbauweg innerhalb des Bestands.

Keine H-Nummer; OP1 bis OP5, C5, C6/T2 offen; Register v5.12.0 unverändert. Nächste freie Nummern ab H539, k776, Punkt 95.

## Nachtrag (09.12.2026, spät): Gegenproben k771b/k773b/k774b — dritte Code-Basis, alle bestanden
Skript `k771b_k773b_k774b_gegenprobe.py`, Ausgabe `run/k771_k773_k774b_out.txt`. Eine Datei für drei
Posten (Konventionsabweichung im Skriptkopf dokumentiert). Basis: **reines Python + math** mit
handgeschriebenem analytischen Eigenwert-Solver — 2×2 geschlossen und ausgleichsfrei
(λ₋ = det/λ₊), 3×3 symmetrisch über die trigonometrische Kubikloesung (Smith) — also weder numpy
(wie die Originale) noch sympy/mpmath (wie k775b). Verbesserte Numerik: ln(2 sinh x) für großes x
stabil, dort wo die Originale überliefen — der Scan ist damit strenger als der Original-Scan.

Bestätigt: (k771) keine innere Extremstelle in beiden Varianten über die Vorab-ε-Liste; Monotonie
bei ε = 1e-3 mit 0 Vorzeichenwechseln — nach Original-Prozedur (Grobraster ::250) UND strenger auf
dem vollen 5001-Punkte-Gitter (erst der ausgleichsfreie Solver macht das Feingitter sauber; die
naive Formel (tr − disc)/2 kanzelliert bei großem η und streute über das Signal pro Schritt).
(k773) keine inneren Extremstellen in der ganzen τ–ε-Wolke. (k774) Nullkline-Tabelle: alle 24
Werte (12 Punkte × 2 Varianten) mit den Original-4-Stellen-Werten übereinstimmend, inklusive der
NaN-Zeilen (Instabilität); F2-Minima bei c ∈ {½, ⅔, ¾, ln 2} an η ≈ 1,9384/1,2040/1,8773/1,7325
bestätigt; grober c-Scan: kein c legt ein Minimum nahe η_target (bester Abstand 0,43 bei
Rasterweite 0,03; Original-Bisektion: 0,3505 bei c* = 0,7472).

Damit ruhen k771, k773, k774 auf drei unabhängigen Code-Basen (numpy / sympy-mpmath /
analytischer Hand-Solver) mit gleichem Ergebnis. Die [Wolfram-Gegenproben](NACHHOL_WOLFRAM.md) bestätigen die Nullkline und
die Gitterbefunde. Eine Korrektur des Parabelschritts ändert die in den
historischen Ausgaben angegebenen k774-Minimumslagen: Die vier vorab
gesuchten F2-Minima liegen bei η ≈ 1,73413 / 1,59734 / 1,43476 / 1,55912.
Auch auf dem erweiterten Gitter liegt kein Minimum am Zielwert.

## Nachtrag (10.12.2026): Runde v5-r60 — Rechnungen k796 + k797 — Der Fall-Audit und das Wand-Bedingungsprofil: die fallende Größe existiert, die Wand kann η nicht festlegen (Punkt 114)

Anschluss an k771–k775: Die Oszillator-Klasse ist fünffach widerlegt; es stehen zwei scharfe
Alternativen — (α) „es fehlt eine Größe, die mit η fällt" und (β) „die Wand u² = 0 als
Bedingung statt Moden-Tripel". Diese Runde bearbeitet beide: k796 inventarisiert alle
dokumentierten η-Abhängigkeiten des Bestands und klassifiziert ihre Monotonie (sympy-exakt);
k797 quantifiziert, was eine Wand-Bedingung verlangen müsste, um η festzulegen (Anforderungs-
profil nach dem k774-Muster, mit Look-elsewhere-Buchführung). Beide Skripte nicht blind
(η_target = 0,617530 und alle Wand-Konstanten vor dem Lauf bekannt; Klassifikations- und
Verträglichkeitsprüfungen, keine Blindvorhersagen).

### Vorwissen geprüft (Suche vor dem Lauf)

Stichworte `2η`, `sech`, `csch`, `coth` in `notes/research/predictions/`, `sources/research/parts/`,
`wiki/Gesamtbild.md`; Quelltext-Scan von `k771_gleichgewicht_eta.py` und `k774_laufende_kopplung.py`
(nur `cosh`/`sinh` — keine fallende Funktion in der Bilanz). Fundstellen: γ_L = γ_M/γ_T = D_M =
cosh 2η = 1/b_M (H112-Vorab, `../op1_one_number_2026_11_17/`); |b| = sech 2η (r24.3, zitiert in
der H164-Vorab-Notiz); **φ = sech 2η als Registerbreite/Beobachtergröße (r29, Gesamtbild)**;
Ω_M = tanh η, cot θ_W = cosh 2η bzw. e^{2η}, κ = cosh 2η, Maske ε = 2η, η_A = artanh β_sym²,
2η_A = ln γ_L (H181, beide Lesarten); ω_V² = 2m² sinh 2η (k185); H74-Grenze sinh² 2η;
β_sym = sin(θ_H/2) und die Wand-Größen (k776–k795) sind η-blind (dokumentierte Grenze der
Topologie-Spur).

### Rechnung 5 (k796): Der Fall-Audit — genau EINE fallende Funktion, in zwei Rollen, ungenutzt

Skript `k796_fall_audit.py`, Ausgabe `run/k796_out.txt` (sympy exakt + mpmath dps 30;
Vorab-Kriterien V1–V5, **5/5 PASS**; Fix während des Laufs dokumentiert: in der
Vermittler-Variante war versehentlich Σλ statt Σ√λ gerechnet — die Spur ist ε-unabhängig,
der Bug machte sich als ε-identische Werte bemerkbar und wurde vor der Auswertung behoben).

| Prüfung | Ergebnis |
|---|---|
| V1 Regression | γ_L(η_target) = cosh 1,23506 = 1,8647011 (Abstand 1,1·10⁻⁶ zum dokumentierten Wert); sech 2η_target = 1/γ_L = 0,53627899 |
| V2 Inventar (17 Zeilen) | **exakt eine fallende Funktion im Bestand: sech 2η — in zwei dokumentierten Rollen** (|b| = Frame-Versatz, r24.3; φ = Registerbreite/Beobachtergröße, r29); alle übrigen η-Größen steigen (cosh 2η als ω_M/D_M/cot θ_W/κ, sinh 2η als ω_V², sinh² 2η, tanh η, e^{2η}, 2η, cosh 2η_A, ln γ_L), β_sym und die Wand-Größen sind η-blind |
| V3 Stellen-Bilanz | beide FALLEND-Zeilen: **NEIN** — k771–k775 nutzen nur cosh/sinh (Quelltext-Scan); die fallende Größe wurde nie in die Bilanz eingesetzt |
| V4 Existenz-Probe | d/dη [C·sech 2η] = −2C·sinh 2η/cosh² 2η < 0 auf η > 0 (sympy-exakt) — ein φ-Term kann die positive Steigung von E_int prinzipiell kompensieren |
| V5 Anforderung | C_req(η_target) = E_int′/(2·sech 2η·tanh 2η) ist positiv und endlich, beide Varianten: **Variante a (direkt): 0,0379 (ε = ½), 0,1814 (ε = 1); Variante b (Vermittler): 0,0708 (ε = ½), 0,4699 (ε = 1)** — in Einheiten ω_T² |

**Befund k796:** Alternative (α) ist nicht tot — die fehlende gegenläufige Größe **existiert
im Bestand** (sech 2η als |b| und φ), sie wurde nur nie in die Stellen-Bilanz eingesetzt. Der
Preis ist quantifiziert: ein Term C·sech 2η mit C = C_req würde E_int′ genau am Zielwert
kompensieren. OB ein Bestands-Grund für genau dieses C existiert, beantwortet k797.

### Rechnung 6 (k797): Das Wand-Bedingungsprofil — die Wand legt η im Bestandsstand nicht fest

Skript `k797_wand_bedingungsprofil.py`, Ausgabe `run/k797_out.txt` (mpmath dps 30;
Vorab-Kriterien W1–W5, **5/5 PASS**). Die Wand kann η nur über drei formale Kanäle festlegen:
(i) Quantisierung (der k581-Mechanismus auf der Auslese-Phase), (ii) Resonanz (Wand-Mod gegen
Auslese-Frequenz), (iii) ein Extrem einer Wand-Energie (ohne Wand-Dynamik nicht formulierbar —
nur benannt). (i) und (ii) quantifiziert:

| Prüfung | Ergebnis |
|---|---|
| W2 (exakt, beweisartig) | **ω_T = 1 ist exakt nicht-resonant**: 4w/(n + τ₀/π) = 1 ⟺ τ₀/π = 4w − n ∈ ℤ — Widerspruch zur Irrationalität von τ₀/π = 2c (Irrationalitäts-Lemma, k793). Kein (w, n) |
| W3 Blatt-Scan γ_L | 1190 Versuche (w ≤ 10, n ≤ 120); bester Nah-Treffer (w, n) = (9, 20): ω = 1,867178, Abstand 0,00248; danach (2, 5): 1,868968, Abstand 0,00427. **Lokales Nullmodell** (70 Gitterpunkte in [γ_L ± 0,5], ρ = 70/Einheit — das Gitter ist nicht uniform, die Zeilen sind Skalierungen voneinander): erwarteter Nachbarabstand 0,00714, **Poisson-p = 0,293 — mit Rauschen verträglich, kein Signal**. (Das naive Uniform-Fenster über die ganze Bandbreite hätte 0,0131 erwartet und falsch alarmiert.) |
| W4 Quantisierungs-Profil | keine der vorab festgelegten Umlauf-Lesarten (4π/β = 8π + τ₀; 2π/β; 8π; π; \|τ₀\|; 1/β; β; d) trifft γ_L·T_U ≡ τ₀ (mod 2π): bester Abstand 0,1927 rad bei T_U = \|τ₀\|; das Anforderungsprofil T_U,req(m) = (τ₀ + 2πm)/γ_L liegt für m = 1 bei 2,1572 (Abstand 0,1033 zur vorab-Liste) — **der Wörterbuch-Posten T_U fehlt im Bestand** |
| W5 k796-Koeffizient | C_req (direkte Variante a, ε = ½ und 1) trifft keine der 12 dokumentierten Wand-Konstanten {c, c/2, 2c, d, d/2, β, β/2, β², 1/(2β), τ₀/π, ½, ¼} — nächster Kandidat jeweils ¼ (rel 5,6 bzw. 0,38); Look-elsewhere: 24 Vergleiche (2 Koeffizienten × 12 Konstanten) |

**Urteil der Runde (k796 + k797 gemeinsam):** Die Wand kann η im Bestandsstand **nicht**
festlegen — weder per Quantisierung (der Wörterbuch-Posten T_U fehlt; die Bedingung würde
T_U prüfen, nicht η herleiten) noch per Resonanz (exakt leer für ω_T, rauschkompatibel für
γ_L) noch per Koeffizient (C_req trifft keine Wand-Konstante). Das ist **keine Widerlegung
von Alternative (β), sondern ihre Schärfung**: Eine Wand-Bedingung für η wäre ein **neuer
Bestands-Posten** (T_U oder ein Wand-Mod bei γ_L), nicht eine Folgerung. Zusammen mit k796:
Die fallende Größe sech 2η ist der einzige Anker für (α); ihr Koeffizient C_req = 0,04–0,47
ω_T² ist klein und wandseitig nicht begründet. **Die Stelle braucht entweder einen
Bestands-Grund für C (Kondensat/Registerbreite — der I4-Kanal, jetzt mit Zahl) oder einen
neuen Wörterbuch-Posten T_U an der Wand.** Beides ist quantifiziert; der I4-Kanal ist der
engere (C_req liegt bei 0,04–0,47 ω_T² — eine Kopplungsstärke-Größenordnung, keine
Strukturkonstante).

Grenzen: das Inventar (k796) ist vollständig nur für die dokumentierten η-Nennungen
(Vorwissen-Suche oben); eine undokumentierte η-Abhängigkeit im Companion-Textkörper wäre
nicht gefunden. Kanal (iii) (Wand-Energie-Extrem) ist benannt, ohne Wand-Dynamik aber nicht
rechenbar. Die T_U-Liste ist die vorab festgelegte Menge dokumentierter Wand-Phasen/-Längen;
ein Posten außerhalb der Liste wäre neu. W2 ist beweisartig (Irrationalität); W3/W4/W5 sind
Verträglichkeitsaussagen mit angegebener Versuchszahl und lokalem Nullmodell. Die [Wolfram-Gegenprobe](run/k796_k797_wolfram_out.txt) reproduziert k796
und k797. Variante b in k796 verwendet die Kette M–T–V. Mit der in
k771 verwendeten Kopplung M–T und M–V erhält man stattdessen
C_req ≈ 0,06504 und 0,33483 für ε = ½ und ε = 1. Der k797-Vergleich
mit Wandkonstanten verwendet ausschließlich die direkte Variante a.

Buchführung: keine H-Nummer, keine Vorhersage berührt, Register v5.12.0 unverändert,
Seed-Liste gleich (6/1/8); OP1 bleibt offen (Guards stehen); nächste freie Nummern H543,
k798, Punkt 115.

## H543-Registrierungsvorschlag (10.12.2026, v5-r61, Punkt 115): Der fehlende Bestands-Posten der Stelle

**Formulierung (Vorschlag):** Die Stelle von k771–k797 schließt η_target genau dann, wenn
im Bestand einer der beiden Posten existiert:

- **(C) Geerdeter Koeffizient:** Ein Bestands-Grund für den Koeffizienten des einzigen
  fallenden Terms C·sech(2η) in der Stellen-Bilanz, der **C_req(η_target) =
  E_int′(η_target)/(2·sech(2η)·tanh(2η))** trifft. Anforderungswerte (k771-konforme
  Kopplung M–T + M–V, Variante b): **C_req = 0,06504 ω_T² (ε = ½) und 0,33483 ω_T²
  (ε = 1)**; direkte Variante a: 0,0379/0,1814 ω_T². (Blinde Wolfram-Gegenproben vom
  10.12.2026 bestätigen die Variante-b-Werte.)
- **(T_U) Wörterbuch-Posten:** Ein dokumentierter Umlauf-/Perioden-Posten T_U an der Wand,
  der **γ_L·T_U ≡ τ₀ (mod 2π)** erfüllt; Anforderungswert **T_U,req(m = 1) = 2,1572 ω_T⁻¹**
  (bester dokumentierter Nah-Treffer: T_U = |τ₀|, Abstand 0,1927 rad — kein Treffer).

**Charakter:** Existenz-Forderung an den Bestand, **nicht blind** — die Anforderungswerte
sind das Ergebnis von k796/k797 (Punkt 114), keine Vorhersage ins Blaue. Die Prüfgleichungen
sind **k797 W4/W5**; jeder künftige Kandidat-Posten wird gegen genau diese zwei Zahlen
getestet, und jede solche Prüfung zählt ihre Vergleiche (Look-elsewhere wie in W5: dort 24).

**Tragen:** Ein dokumentierter oder neu registrierter Bestands-Posten trifft (C) oder (T_U)
→ die Stelle legt η fest; OP1 kann geschlossen werden.
**Kandidat widerlegt:** Ein als Stellen-Grund vorgeschlagener Posten, der beide Werte
verfehlt, ist als solcher widerlegt (die Lücke selbst bleibt — sie ist durch k796/k797
bereits nachgewiesen, nicht durch H543).

**Registrierung NUR auf Nutzer-Entscheidung (Präzedenz v5-r52; H542).** Bei Registrierung:
Verzeichnis `v5_r61_h543_registrierung/README.md` + AGENTS-Kette (v5-r61 = Punkt 115) +
Übergabe-Eintrag.

Registrierung (10.12.2026, am Rundenende): H543 wurde **auf Nutzer-Entscheidung
registriert** (`../../v5_r61_h543_registrierung/README.md`) — der Abschnitt oben
beschreibt den Vorschlagsstand vor der Registrierung.

## Nachtrag (10.12.2026): Runde v5-r62 — Rechnung k798 — H543-Kandidaten-Inventur: kein Bestands-Posten trifft (Punkt 116)

Anschluss an H543 (v5-r61): die registrierte Anforderung an den Bestand wird inventiert — alle
dokumentierten Posten der zwei Klassen werden gegen die zwei Anforderungswerte getestet.

Skript `k798_h543_inventur.py`, Ausgabe `run/k798_out.txt`. Vorab-Protokoll V1–V7 im
Skriptkopf, vor der Auswertung fixiert (Korpus, Klassen-Keywords, Extraktion, Tore,
Look-elsewhere-Zählung, Grenzen). Nicht blind (η_target und Zielwerte bekannt;
Verträglichkeitsprüfung). RAM-Check vor dem Lauf (11,6/31,1 GB frei).

**Korpus (V1):** 6854 Dateien, 652 114 Zeilen (`notes/research`, `wiki`, `project_state`,
`sources/research`, `qam`). Ausgeschlossen: der Stellen-Ordner selbst und `v5_r61` (dort
stehen die Anforderungswerte — Zirkularität), `llm/` (heutige H543-Einträge; der frühere
Inhalt ist in notes/research dupliziert), alle `run/`-Ordner. **Einbezogen** dagegen die
Skript-Ausgaben (`*_out.txt`) und Arbeitsnotizen — das Negativergebnis gilt also erst
recht über den reinen Posten-Bestand hinaus.

**Kandidaten (V2/V3):** Klasse C (Koeffizient/Stärke, ω_T²): 13 745 Keyword-Zeilen →
**3589 distinkte Werte**, plus Vorab-Listen (k771-ε-Liste 15, k797-W5-Wandkonstanten 12,
Register v5.12.0 mit Einheiten-Gate — meV usw. ausgeschlossen). Klasse T_U (Umlauf/Periode,
1/ω_T): 6437 Zeilen → **2504 distinkte Werte**, plus W4-Liste (8); Frequenz-Posten zählen
nicht (T_U ist eine Länge; ihr Kehrwert wäre ein neuer, abgeleiteter Posten).

**Tore (V4):** dokumentierte Unsicherheit σ der Zeile (d ≤ 3σ) bzw. lokales Nullmodell nach
k797-W3-Muster (Dichte ρ im Fenster Ziel ± 0,5, E[d] = 1/(2ρ), HIT bei p ≤ 0,05).

**Ergebnis (C):** Fensterdichten ρ = 1112–1397 je Ziel. Die nächstgelegenen Kandidaten:

| Ziel | nächster Kandidat | rel. Abstand | p | Quelle/Lesart |
|---|---|---|---|---|
| 0,06504 (b, ε=½) | 0,06463 | 0,63 % | 0,615 | κ(φ)-Ergebnis H469 — abgeleitetes Erkundungsergebnis, kein Posten |
| 0,33483 (b, ε=1) | 0,3347 | 0,04 % | 0,305 | k742-Ausgabe „\|Xfix\|“ — Rechenlauf, kein Posten |
| 0,0379 (a, ε=½) | 0,038 | 0,26 % | 0,199 | k515 „Zufallsgewichte min“ — Rechenlauf, kein Posten |
| 0,1814 (a, ε=1) | 0,181447 | 0,026 % | 0,117 | QAM-Zweiring-Kalibrierung, Treueverlustkoeffizient — QAM-Diagnostik, kein Modell-Posten |

Drei der vier Abstände sind typisch (p = 0,20–0,62, dicht am erwarteten Nachbarabstand
E[d] ≈ 4·10⁻⁴ bei ρ ≈ 10³/Einheit); der QAM-Koeffizient 0,181447 ist achtmal näher als
erwartet, bleibt mit p = 0,117 aber über der Tor-Schwelle — und ist ohnehin kein Posten der
Modellskala, sondern eine Qiskit-Kalibrierdiagnostik. Vierstellige Dezimalübereinstimmungen
sind genau das, was ein 652 000-Zeilen-Korpus an Koinzidenzen produziert.

**Ergebnis (T_U):** kleinster Phasenabstand δ = 0,0066 rad bei „T = 29,11“ — eine
**Datumsangabe** („seit 29.11. geführt“), kein Posten. Der kleinste δ-Wert eines echten
Längen-/Perioden-Kandidaten: 2,16396 (reduzierte Compton-Wellenlänge, fm — fremde
Dimension), δ = 0,0125, p = 0,998. **Der beste dokumentierte Perioden-Posten bleibt |τ₀|**
(δ = 0,1927 rad — W4-Stand, unverändert).

**Tor-Bilanz:** p-Tor: **0 Treffer**. σ-Tor: 24 Voröffnungen, sämtlich Artefakte —
Fremd-Unsicherheiten in der Zeile (Higgs ± 0,11 GeV, Σm_ν ± 0,24 meV, Yb⁺ ± 3,0·10⁻⁹),
das Datum 29.11, der QAM-Kalibrierwert. Lektion fürs Protokoll: eine per Zeile extrahierte
„±“-Zahl lässt sich der Kandidatenzahl nicht zuverlässig zuordnen — das σ-Tor ist in dieser
Form unbrauchbar und wird als solches vermerkt; die Urteile ruhen allein auf dem
Nullmodell-Tor.

**Look-elsewhere (V5):** Prüfung C: 3589 × 4 Ziele = 14 356 Vergleiche (davon 2 registrierte
Var-b-Ziele). Prüfung T_U: 2504 × 1 Bedingung = 2504 (konservativ ×4 für m = 1..4: 10 016).

**Urteil:** **Kein dokumentierter Bestands-Posten trifft (C) oder (T_U).** H543 bleibt
offen; die k796/k797-Lücke ist nach der erweiterten Inventur unbesetzt. Die Stelle braucht
weiter den I4-Kanal (einen Modell-Grund für C aus Kondensat/Registerbreite) oder einen
**neuen** Wörterbuch-Posten T_U an der Wand — nichts davon ist im Bestand.

**Grenzen (V7):** zeilenbasierte Extraktion (eine Zahl in der Folgerzeile wird nicht
zugeordnet); abgeleitete Ausdrücke sind keine Posten — Beispiel: c²/2 = 0,0647 läge 0,5 %
an Ziel 1, ist aber nicht als Posten dokumentiert und zählt nicht; das Keyword-Netz ist im
Skriptkopf dokumentiert und vor der Wertebetrachtung fixiert; die Klassengrenze
„Frequenz ≠ Periode“ ist gesetzt. Buchführung: keine H-Nummer, keine Vorhersage berührt,
Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8); OP1 bleibt offen (Guards stehen);
nächste freie Nummern H544, k799, Punkt 117.

## Nachtrag (10.12.2026): Runde v5-r63 — Rechnungen k799 + k800 — Aufbau der schließenden Struktur: das gesetzte C erzeugt ein MAXIMUM, die Kondensat-Zweig-Bilanzen die ersten stabilen Minima — aber an den falschen Stellen (Punkt 117)

Anschluss an k798 ("vielleicht doch weiter aufbauen", 10.12.2026): zwei Baustellen — das
Stabilitäts-Audit der H543-Schlusslogik (nie geprüft) und der strukturelle Aufbau fallender
Terme ohne freien Parameter.

### Rechnung 7 (k799): Stabilitäts-Audit + Zweig-Bilanzen

Skript `k799_aufbau_schliessstruktur.py`, Ausgabe `run/k799_out.txt` (mpmath dps 30;
Vorab-Protokoll A1–A8 im Skriptkopf; V0-Selbsttest: eigsy gegen 2×2 geschlossen exakt,
C_req-Regression 4/4 PASS mit rel. Abständen ≤ 3,4·10⁻⁴; nicht blind; RAM-Check 11,7/31,1 GB).

**Teil 1 — das gesetzte C erzeugt ein MAXIMUM.** Mit C = C_req (grid-exakt aus derselben
Implementierung) hat E_ges = E_int + C·sech(2η) in allen 4 Fällen (Var. a/b × ε = ½/1)
genau die Ziel-Extremstelle — aber als **MAXIMUM** (E″ = −0,036 / −0,300 / −0,124 / −1,049):
der Term kompensiert die Steigung, nicht die Krümmung. Grund: E_int steigt konkav gegen
seine 0-Asymptote (E_int″ < 0), der sech-Term trägt am Ziel nur +C·4·sech(2η)·(2tanh²2η−1)
= +0,913·C. Die Schließungsbedingung als Minimum lautet damit (sech-Fall, C_req eingesetzt):

  **|E_int″(η_t)| < E_int′(η_t) · 2(2tanh²2η_t − 1)/tanh 2η_t ≈ 1,008 · E_int′(η_t)**

gemessen werden aber Verhältnisse |E_int″|/E_int′ = 2,06 / 2,83 / 3,10 / 4,47 — um Faktor
2–4,5 verletzt. **Folge für H543:** die Schlussregel „(C)-Treffer ⇒ OP1 schließbar" ist ohne
Stabilitäts-Zusatz UNGÜLTIG — ein Treffer legt η als instabile Extremstelle fest; für eine
stabile Schließung braucht der fallende Term am Ziel genügend positive Krümmung (z. B. eine
sech²-Form mit anderer C_req — neues Kriterium, nur benannt, nicht H543-registriert). T1c:
Var a hat keine weiteren inneren Extremstellen; Var b je eine weitere Struktur weit weg vom
Ziel (zur ε = 1-Stelle 0,3637 siehe Korrektur unten). T1d: das Ziel-Extremum ist nie das
globale Minimum.

**Teil 2 — Zweig-Bilanzen: die ersten stabilen Minima des Programms.** Die exakte 2×2/3×3-
Struktur zerfällt in Zweig-Anteile; der M-Zweig-Anteil E₊ = ½(√λ₊ − ω_M) FÄLLT mit η
(der zweite-Ordnungs-Shift ~ ε²/sinh²2η → 0) — k771 zählte stets nur die Gesamtsumme.
Vorab-fixierte Bilanzen (kein freier Parameter, ε ∈ {½, 1}): E₊/E₋ allein sind monoton;
aber die Kondensat-Bilanzen **B3 = E_int + E₊** (Var a) und **B5 = E_int + E_M-Zweig**
(Var b, M-Zweig per Überlapp-Tracking) erzeugen **stabile innere Minima** — die ersten des
gesamten Stellen-Programms aus ungetunter Struktur. Die k775-Monotonie-Barriere gilt nur
für Summen reiner Aufwärtsterme; die Doppelzählung des Kondensat-Zweigs (Setzungs-Preis,
dokumentiert) bricht sie. Lagen: B3 0,8493 (ε=½) / 0,8073 (ε=1); B5 1,1189 (ε=½) / 1,1064
(ε=1, NACHTRAG Korrektur: der ursprüngliche Kandidat 0,3637 lag in der instabilen Region,
kleinster Eigenwert −0,0004 — Artefakt der k799-Clipping-Konvention, durch das
Instabilitäts-Gate von k800 aufgedeckt und korrigiert). Abstände zum Ziel 0,19–0,50.

### Rechnung 8 (k800): ε-Scan der Kondensat-Bilanzen — kein Zweig kreuzt den Zielwert

Skript `k800_eps_scan_kondensat.py`, Ausgabe `run/k800_out.txt` (mpmath dps 25 — für
Lagen auf 1e-6 ausreichend, Abweichung von k799 dokumentiert; Vorab-Protokoll K1–K7; V0:
Reproduktion der k799-Minimumslagen 4/4 PASS ≤ 2,7·10⁻⁶, M-Zweig = höchster Eigenwert
konsistent mit dem Überlapp-Tracking; Lauf 116 s). Die Minima wandern mit ε:

| Bilanz | ε = ½ | ε = ⅔ | ¾ | 1 | 5/4 | 3/2 | größere ε |
|---|---|---|---|---|---|---|---|
| B3 (Var a) | 0,8493 | 0,8403 | 0,8344 | 0,8073 | **0,7423** | keine | keine (Instabilität) |
| B5 (Var b) | 1,1189 | 1,1158 | 1,1139 | 1,1064 | 1,0955 | 1,0792 | bis √3: 1,0549; dann keine |

Der kontinuierliche Sweep (ε ∈ [10⁻³; 10], 100 Punkte, Zweig-Verfolgung + Bisektion) findet
**keinen Zweig, der η_target kreuzt**: B3 nähert sich dem Ziel (bis Abstand 0,1247 bei
ε = 5/4 — der nächsten ungetunten Struktur des gesamten Programms), stirbt aber im
Instabilitätsbereich (ε → ω_M), bevor es ihn erreicht; B5 bleibt oberhalb 1,05.
Look-elsewhere: 2 Bilanzen × (15 VORAB + 100 Sweep) = 230 Vergleiche.

### Urteil der Runde

1. **H543-Qualifikation (Befund, berührt die registrierte Schlussregel):** ein (C)-Treffer
   legt η als Extremstelle fest, aber als **instabiles Maximum** — die Stelle schließt so
   nicht als Gleichgewicht. Die Schließungsbedingung braucht zusätzlich die Krümmungs-
   Ungleichung oben (im sech-Fall um Faktor 2–4,5 verletzt) oder einen fallenden Term mit
   stärkerer Ziel-Krümmung. **Berichtigung von H543s Schlussregel ist angezeigt — Entscheidung
   beim Autor** (H-Nummern nur auf Nutzer-Entscheidung; die Lücke selbst bleibt durch
   k796/k797/k798 nachgewiesen, daran ändert die Qualifikation nichts).
2. **Der I4-Kondensat-Kanal ist jetzt vollständig bearbeitet und bleibt negativ:** als
   Modell-Grund für C (Registerbreite, PR #899), als feste/thermische Besetzung (k773/k775)
   und nun als Zweig-Bilanz (k799/k800): Struktur ja — die ersten stabilen Minima des
   Programms —, Lage nein (kein ε bringt sie auf den Zielwert; Instabilitätsgrenze vorher).
3. **Verbleibende Aufbauwege:** (β) die Wand u² = 0 mit eigener Dynamik (Kanal iii — braucht
   neue Kinematik, wäre neuer Posten); ein neuer Wörterbuch-Posten T_U (Nutzer-Entscheidung);
   fallende Terme mit anderer Gestalt (sech² u. a. — neues, noch nicht registriertes
   Kriterium mit anderer C_req).

Buchführung: keine H-Nummer, keine Vorhersage berührt, Register v5.12.0 unverändert,
Seed-Liste gleich (6/1/8); OP1 bleibt offen (Guards stehen); nächste freie Nummern H544,
k801, Punkt 118.

## Nachtrag (10.12.2026): Runde v5-r64 — Rechnung k801 — Das Gestalt-Kriterium: die Schließungsbedingung wird zweidimensional (Größe + Gestalt), 16 stabile Gestalten, zwei Voröffnungen (Punkt 118)

Anschluss an k799/k800 ("weiter", 10.12.2026): k799 hatte die H543-Schlussregel als
instabil entlarvt (gesetztes C erzeugt Maximum); k801 quantifiziert, welche
fallenden Terme die Stelle überhaupt ALS MINIMUM schließen können.

### Rechnung 9 (k801): Zwei-Bedingungs-Kriterium

Skript `k801_gestalt_kriterium.py`, Ausgabe `run/k801_out.txt` (mpmath dps 30; Vorab-
Protokoll G1–G8 im Skriptkopf; RAM-Check 9,5/31,1 GB). Für fallende f mit f′(η_t) < 0:

  **(C)**  C_req(f) = E_int′(η_t)/|f′(η_t)|  — Schließung (E_ges′(η_t) = 0)
  **(S)**  f″/f′(η_t) < E_int″(η_t)/E_int′(η_t) = −r  — Stabilität (E_ges″(η_t) > 0)

V0 (37 Prüfungen, 0 FAIL): r-Reproduktion 4/4 (2,062/2,831/3,106/4,468 gegen k799),
C_req-Regression 4/4 (0,0379127/0,181428/0,0650392/0,334829), der k799-Maximum-Befund
p = 1 in allen 4 Fällen reproduziert, f′/f″ analytisch gegen zentrale Differenz ≤ 3,9·10⁻⁹,
Stabilitätsurteil analytisch UND direkt (5-Punkt-Schablone auf E_ges) 24/24 identisch.
Familie: f_p = sech^p(2η), p ∈ {1,…,6} ganzzahlig, Argument 2η fix (kein neuer
Skalenparameter, keine kontinuierliche p-Optimierung — sonst Tuning).

**Ergebnis 1 — p_min-Schwelle.** Für sech^p gilt analytisch f″/f′ = 2(sech²2η − p·tanh²2η)/
tanh 2η, also p_min = (sech² + r·tanh/2)/tanh² = **1,6252 / 2,0809 / 2,2438 / 3,0505**
(Var a ε=½/1, Var b ε=½/1). Erst p ≥ p_min liefert ein Minimum; sech selbst (p = 1,
f″/f′ = −1,007) kann die Stelle prinzipiell nie stabil schließen.

**Ergebnis 2 — Near-Invarianz der Größe.** C_req(p)/C_req(1) = sech^{1−p}(2η_t)/p ist
analytisch exakt: 0,9324 (p=2) / 1,1590 (p=3) / 1,6209 (p=4) — die GRÖSSE bleibt für
p = 2..4 im Faktor 0,93–1,62 bei den dokumentierten Posten-Werten. **Die Gestalt, nicht
die Größe, war das Problem.** k798 antwortete auf die Größe, k801 auf die Gestalt —
zusammen ist es die vollständige Schließungsbedingung.

**Ergebnis 3 — die Tabelle (24 Paare, alle berichtet; 16 erfüllen (S)).** Kleinste
Größen-Abstände zu den vier k798-Anker-Posten unter den stabilen Paaren:

| Fall | p | C_req(p) | (S) | nächster Anker-Posten | Abstand |
|---|---|---|---|---|---|
| Var a ε=½ | **4** | 0,061454 | ✓ | H469 κ(φ) 0,06463 | **4,91 %** |
| Var a ε=½ | **2** | 0,035348 | ✓ | k515 0,038 | **6,98 %** |
| Var a ε=1 | 4 | 0,294085 | ✓ | k742 0,3347 | 12,1 % |
| Var b ε=½ | 5 | 0,157269 | ✓ | QAM 0,181447 | 13,3 % |
| Var a ε=1 | 3 | 0,210282 | ✓ | QAM 0,181447 | 15,9 % |
| Var b ε=½ | 3 | 0,075383 | ✓ | H469 0,06463 | 16,6 % |

Grenzfälle: Var a ε=1 mit p=2 verletzt (S) um 4,8 %, Var b ε=1 mit p=3 um 1,9 % —
p_min liegt knapp über den Ganzzahlen. Die p=1-Zeile bestätigt k798: die Anker-Posten
liegen mit 0,010–0,63 % praktisch AUF den sech-C_req-Werten — genau der Gestalt, deren
Schlussregel k799 als Maximum entlarvt hat (**Gestalt-Spannung**: jede stabile Gestalt
verschiebt C_req um ≥ 4,9 % und gibt die Prozent-Präzision der p=1-Übereinstimmung auf).

### Urteil der Runde

1. **Die Schließungsbedingung ist jetzt zweidimensional und vollständig quantifiziert:**
   (C) Größe UND (S) Gestalt. Die k798-Maschine (Nullmodell über den vollen Pool 3589)
   auf die neuen C_req(p)-Werte ist der naheliegende nächste Rundeneinsatz — **Nutzer-
   Entscheidung** (Voröffnungen 4,91 %/6,98 % sind keine Treffer; Look-elsewhere: 24
   (C,S)-Paare, hier nur 4 Anker statt des vollen Pools).
2. **Kein Widerspruch zu k799:** die H543-Lücke bleibt; k801 liefert die exakte Form des
   Stabilitäts-Zusatzes, den jede künftige Berichtigung der Schlussregel braucht.
3. **Verbleibende Wege unverändert:** (β) Wand-Dynamik (neuer Posten), T_U-Posten
   (Nutzer-Entscheidung), H543-Berichtigung (Nutzer-Entscheidung).

Buchführung: keine H-Nummer, keine Vorhersage berührt, Register v5.12.0 unverändert;
nächste freie Nummern H544, k802, Punkt 119.

## Nachtrag (10.12.2026): Runde v5-r65 — Rechnung k802 — Nullmodell-Behandlung der Gestalt-Voröffnungen: sie lösen sich auf, kein Bestands-Posten trifft (C) UND (S) (Punkt 119)

Anschluss an k801 Ergebnis 3 ("weiter"): die 16 stabilen C_req(p)-Werte werden gegen den
VOLLEN k798-Kandidatenpool mit derselben Maschine bewertet — k798 wird als Modul importiert
(dieselben Objekte, keine Kopie).

### Rechnung 10 (k802): volle-Pool-Prüfung der zweidimensionalen Bedingung

Skript `k802_nullmodell_gestalt.py`, Ausgabe `run/k802_out.txt` (Vorab-Protokoll N1–N8 im
Skriptkopf; RAM-Check 9,0/31,1 GB; Tore wie k798: d=0, σ-Tor, p-Tor p ≤ 0,05; NEU:
Bonferroni-Familienkorrektur über die 16 Ziele, α′ = 0,05/16 ≈ 0,0031). V0 (11 Prüfungen,
0 FAIL): Pool-Reproduktion **exakt 3589** Klassen-C-Kandidaten (6854 Dateien, 652114 Zeilen —
Korpus seit k798 unverändert), k798-Anker-Regression 4/4 mit exakten p-Werten (0,615/0,305/
0,199/0,117), k801-C_req-Regression 16/16, (S)-Flags 16/16.

**Ergebnis 1 — die k801-Voröffnungen lösen sich auf.** Im vollen Pool liegen NÄHERE
Kandidaten als die vier Anker: Var a ε=½ p=4 → 0,0617 (d = 2,5·10⁻⁴, **p = 0,436**); p=2 →
0,035 (d = 3,5·10⁻⁴, **p = 0,537**) — lokaldichte-kompatibel, rauschkompatibel. Die
4-Anker-Abstände 4,91 %/6,98 % waren ein Artefakt des kleinen Anker-Sets.

**Ergebnis 2 — genau ein roher p-Tor-Treffer, erwartungskonform.** Var a ε=1, p=4
(C_req = 0,294085): die Dezimalzahl 0,2941 aus einer Eigenwert-Tabelle (k658_out.txt,
H428-Zweig, Maschinen-Ausgabe — kein Wörterbuch-Posten, Grenze k798-V7). Kein
Bonferroni-Bestehen. Rausch-Erwartung: 0,0513 rohe Treffer pro Ziel × 16 ≈ **0,82**;
beobachtet 1. Look-elsewhere: 16 × 3589 = 57 424 Vergleiche. Dazu 59 σ-Voröffnungen
(k798-Präzedenz: sämtlich Artefakte).

### Urteil der Runde

1. **Kein Bestands-Posten trifft (C) UND (S).** Die zweidimensionale Schließungsbedingung
   ist im Bestand unerfüllt — die H543-Lücke ist jetzt in BEIDEN Dimensionen geprüft und
   unbesetzt. Damit ist der Kondensat-Kanal (k796–k800) UND die Gestalt-Erweiterung
   (k801–k802) vollständig negativ abgeschlossen.
2. **Eine schließende Struktur muss Neues sein:** neuer Wörterbuch-Posten T_U,
   Wand-Dynamik (β, Kanal iii) oder eine dokumentierte neue Gestalt — jeweils
   **Nutzer-Entscheidung** (neue Posten/Registrierungen).
3. Die H543-Berichtigung (Stabilitäts-Zusatz aus k801) steht weiterhin aus — dieselbe
   Nutzer-Entscheidung wie in v5-r63/r64 angezeigt.

Buchführung: keine H-Nummer, keine Vorhersage berührt, Register v5.12.0 unverändert;
nächste freie Nummern H544, k803, Punkt 120.

## Nachtrag (10.12.2026): Runde v5-r66 — H543-Berichtigung vollzogen + k803: Kanal iii, Stufe 1 — das parameter-freie Wand-Ladder-Profil: kein Treffer, die Kaskaden-Klammer strukturiert Stufe 2 (Punkt 120)

Auf Nutzer-Entscheidung „erst 1 dann 2": zuerst die H543-Berichtigung, dann der Aufbau
der neuen schließenden Struktur (Weg β, Wand-Dynamik).

### Teil 1 — H543-Berichtigung (Commit a0da76a5)

Die Schlussregel der H543-Registrierung (v5_r61) ist auf Nutzer-Entscheidung qualifiziert:
ein (C)-Treffer legt η als Extremstelle fest, schließbar als stabiles Gleichgewicht nur
zusätzlich unter der Gestaltbedingung **(S)** f″/f′(η_t) < E_int″/E_int′ = −r (r =
2,062/2,831/3,106/4,468; k799-Befund, k801-Kriterium, k802-Bestandsprüfung). Ein Kandidat,
der (C) ohne (S) trifft, ist als Schließung widerlegt („Stelle-Ortungs-Posten"). Die
(T_U)-Bedingung ist unverändert. Siehe
`notes/research/v5_r61_h543_registrierung/README.md` (Berichtigungs-Abschnitt).

### Teil 2 — Rechnung 11 (k803): Kanal iii, Stufe 1 — das Wand-Ladder-Anforderungsprofil

Skript `k803_wand_ladder_profil.py`, Ausgabe `run/k803_out.txt` (mpmath dps 30; Vorab-
Protokoll L1–L8 im Skriptkopf; RAM-Check 9,0/31,1 GB; **parameter-frei — keine neue
Setzung**). Methodik wie k797: Anforderungsprofil vor Dynamik. Die Topologie-Spur
dokumentiert die Wand-Modenleiter (Blatt-Gitter) ω_n = 4/(n + τ₀/π) mit dokumentiertem
Mitglied n = 8 → β = 0,549417509080936 (V0-reproduziert). Geprüft wurden drei Resonanz-
familien gegen die Stelle plus die Kopplungs-Kaskade:

| Familie | Bedingung | nächste Struktur | η* | Abstand | p (W3-Fenster) |
|---|---|---|---|---|---|
| (M) | ω_n = cosh 2η | n=3 | 0,5808 | 0,0367 | 0,198 |
| (V) | ω_n = √(2 sinh 2η) — k796-NACHTRAG-Mode, von k797-W2 noch nicht geprüft | n=3 | 0,6079 | 0,0096 | 0,074 |
| Kaskade ε=1 | ω_n·cosh 2η = ε | n=8 | 0,6031 | 0,0144 | 0,351 |
| Kaskade ε=½ | ω_n·cosh 2η = ε | n=16 | 0,6317 | 0,0142 | 0,573 |

V0 (7 Prüfungen, 0 FAIL): β-Reproduktion exakt; k797-W2-Verifikation (ω_T = 1 exakt
nicht-resonant, Irrationalitäts-Lemma k793); γ_L/φ-Regressions; Umkehrungen exakt.
**340 getestete Resonanzbedingungen (η ∈ [0, 2], n ≤ 120 nach k797-W3), 0 p-Tor-
Durchgänge** — Bonferroni-Schwelle 1,5·10⁻⁴ erübrigt sich.

### Urteil der Runde

1. **Keine parameter-freie Struktur der dokumentierten Wand-Modenleiter trifft die
   Stelle.** Auch die nachgeholt geprüfte (V)-Lesart (k796-NACHTRAG-Mode) bleibt mit
   p = 0,074 rauschkompatibel — die nächste Struktur des Profils, aber kein Befund.
2. **Die Kaskaden-Klammer strukturiert Stufe 2:** für ε = 1 tritt die Mode n=8 knapp
   UNTER dem Ziel in die Kopplung ein (η_e = 0,6031), n=9 knapp darüber (0,6784); für
   ε = ½ entsprechend n=15 (0,5914)/n=16 (0,6317). Das Kanal-(iii)-Extrem der Wand-
   Energie liegt strukturell ZWISCHEN zwei Eintritts-Schwellen — der η-Verlauf der
   Wand-Energie ist ein sequenzielles Einsetzen von Moden, kein glatter Term.
3. **Stufe 2 braucht die Kopplungs-Kinematik als neuen Posten** (welche Mode koppelt
   mit welcher Stärke an welche Lesart-Mode) — Registrierung nur auf Nutzer-Entscheidung.
   Damit ist der nächste Konstruktionsschritt klar benannt; k803 hat ihn vorbereitet,
   ohne etwas zu setzen.

Buchführung: H543-Berichtigung vollzogen (s. o.); keine neue H-Nummer, keine Vorhersage
berührt, Register v5.12.0 unverändert; nächste freie Nummern H544, k804, Punkt 121.

## v5-r67 (Punkt 121) — k804: Kanal iii Stufe 2, Wand-Kopplungsenergie

Stufe 2 mit der minimalen Kinematik (Vorschlag aus k803, per „weiter" gebilligt):
`k804_wand_kopplungsenergie.py`, Ausgabe `run/k804_out.txt`.

**Vorab-Protokoll (vor der Rechnung fixiert).** Jede Leitermode ω_n = 4/(n + τ₀/π)
koppelt mit dem dokumentierten k771-ε an die M-Mode (cosh 2η) — 2×2-Mischung je
Mode, exakt die k771-Maschine. E_W(η) = Σ_n [½(√λ₊ + √λ₋) − ½(ω_n + cosh 2η)]
über gate-passende n; Gate ω_n·cosh 2η > ε (k800-Konvention, 2×2-Positivität).
Die paarweise Zerlegung ist Teil der Setzung: die simultane (N+1)-Moden-Mischung
ist kraft k803-Vorarbeit instabil (Pfeilspitzen-Determinante verlangt
cosh²2η > ε²Σ1/ω_n², und Σ1/ω_n² divergiert). Renormierung F_W = E_W − E_W(η_max)
ist für alle Schließungsfragen irrelevant (E_W′ und Extremstellen sind
shift-invariant). Leiter-Bound n ≤ 120 (k797-W3); η_max = 3.

**V0 (5 Prüfungen, 0 FAIL).**
(a) Die Paar-Maschine mit ω = 1 reproduziert k771 Var a E_int(η_t) EXAKT
(|diff| = 0,0) — das Paar (M, T) IST die k771-2×2. (b) Gate-Grenzen: η_e(n=8) =
0,603120, η_e(n=9) = 0,678261 gegen k803 (0,6031/0,6784; der n=9-Wert weicht um
1,4·10⁻⁴ — k803-Tabellenrundung, kein physikalischer Unterschied). (c) n-Bound:
E_W(η_t) identisch für n ≤ 120 und n ≤ 200. (d) Asymptote im Bound-Modell:
E_W(2,5) = −0,083 → E_W(3) = −0,011 → 0 (langsam, ~1/M²; der Gate-Cut
N_gate = 4cosh 2η würde die 120-Grenze erst ab η ≈ 2,1 verlassen — am Ziel und
darunter ist der Bound inaktiv, N_gate(η_t) = 8 bzw. 16).

**Q1 — E_W am Ziel (Kernbefund).**

| ε | E_W(η_t) | E_W′(η_t) | letzter Eintritt darunter |
|---|---|---|---|
| ½ | −0,4914 | **+2,313** | n=15 bei η_e = 0,5914 (Abstand 0,026) |
| 1 | −0,5022 | **+3,011** | n=8 bei η_e = 0,6031 (Abstand 0,014) |

E_W STEIGT am Ziel — für beide ε, im Vorzeichen robust (h-Sensitivität durch den
+∞-Kink der Eintrittskanten, aber kein Vorzeichenwechsel möglich). Physikalisch:
das frisch eingetretene Leitermitglied (n=8 bzw. n=15) ist bei η_t erst 0,014
bzw. 0,026 nach seiner Eintrittsschwelle und relaxiert mit √-Profil steigend nach
oben. Der Wandterm VERSTÄRKT den k771-Anstieg (E_int′ = +0,303), kompensiert ihn
nicht.

**Q2 — E_tot = E_int(k771 Var b, gleiches ε) + E_W.** Gültigkeit der Var-b-
Kinematik erst oberhalb des k800-Gates det = 2sinh2η·(cosh²2η − ε²) − ε² > 0:
η_pos = 0,09 (ε=½) bzw. 0,37 (ε=1); das Ziel liegt in beiden Fällen im gültigen
Bereich. E_tot′(η_t) = **+1,268** (ε=½) bzw. **+2,211** (ε=1) — klar positiv.
Sweep + Bisektion über [η_pos, 3]: je ε genau 15 Vorzeichenwechsel von E_tot′ —
**alle 15 liegen an Eintritts-Kanten** (Abstand ≤ 0,021 zur nächsten η_e,
|E_tot″| ~ 10⁵–10⁶ als Kink-Krümmung) und sind Artefakte des harten Gates.
**Kein einziges kink-freies Extremum von E_tot im gültigen Bereich.** Eine
(S)-Prüfung ist gegenstandslos — es gibt kein Extremum, das stabil sein könnte.

**Q3 — Struktur des Wandterms.** E_W hat KEINE glatte fallende Phase: der
segmentweise Sweep (kink-bereinigt, ±0,021 um jede Kante) findet keinen Bereich
mit E_W′ < 0. Der Abstieg von E_W passiert ausschließlich sprunghaft an den
Eintritts-Kanten (Stufen ε=1: −0,292 bei η=0,186, −0,278 bei 0,390, −0,256 bei
0,511, −0,234 bei 0,603, −0,214 bei 0,678, …). Niveauprofil: E_W(0) = −0,204 →
−0,502 (Ziel) → Minimum ≈ −0,60 bei η ≈ 1,5–2,5 → Relaxation gegen 0. Der
fallende Anteil der Wanddynamik liegt strukturell VOR und ÜBER dem Ziel, nie AM
Ziel.

### Urteil der Runde

**Kanal iii ist im minimalen Schema NEGATIV — die Stelle bleibt offen.** Die
Wand-Kopplungsenergie liefert am Ziel keinen Gegenterm, sondern ein „Echo" desselben
Anstiegs: jede kurz zuvor eingetretene Mode relaxiert nach oben, und die einzige
fallende Struktur des Wandterms (das stufenweise Einsetzen der Kaskade) liegt bei
η ≈ 0,19–1,0 bzw. erreicht ihr Minimum erst bei η ≈ 1,5–2,5 — nicht bei 0,6175.
Damit scheitert der einzige kanal-(iii)-Closure-Pfad, der ohne neue Setzungen
auskommt (dokumentiertes ε, k800-Gate, paarweise Zerlegung): E_tot steigt am Ziel
für beide ε um Faktor 4–7 stärker als der k771-Term allein. Verbleibende Wege:
Stufe-2-Kinematik-Varianten wären jeweils NEUE Setzungen (andere Gate-Form,η-ab-
hängiges ε, Rückkopplung der Wand auf die M-Mode) — jede würde die Beweislast
tragen; alternativ T_U-Posten, dokumentierte neue Gestalt, oder die Stelle ruhen
lassen.

Buchführung: keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
unverändert; nächste freie Nummern H544, k805, Punkt 122.

## Nachtrag (10.12.2026): Runde v5-r68 — Rechnung k805 — Die Bombe am Halo-Sandwich: Menü-Test Stufe 1 — die Parität selektiert die Zwei-Flip-Konvention, exakter ℤ₄-Viertelpunkt-Kanal, Selbstverlinkungs-Stop π·x_t/2 im Fenster (Punkt 122)

**Modus-Wechsel vollzogen:** Nach dem beschlossenen Umbau des Verfahrens
(Lesen/Speichern → Testen/Konsistenz, Turing-Bombe mit Umkehrwalze) wird das
Halo-Sandwich am Ziel η_t erstmals als Schleifen-Konsistenztest gerechnet —
kein Extremum, kein Minimum, sondern Ausschluss durch Widerspruch. Damit ist
die k771-Monotonie legal umgangen: nichts wird minimiert.

**Vorab-Protokoll:** `Vorab_k805_bombe_menu.md`, Commit `b344b942`, VOR dem
ersten Lauf (Hausstil). Fixiert: Stopgleichung = H310-Übergabegleichung
transponiert, 2cos a = λ(π − 2a + Δφ + 2πn); ZWEI Flip-Konventionen (Δφ = π
ein Flip, Δφ = 0 zwei Flips); Lesung A λ = x_t/h (Abfluss-Quotient), Lesung B
λ_B = (γ_L − 1)/ω_V(η_t) = 0.4873766 (Phasen-Schlupf, Halo-Frequenz =
dokumentierter Vermittler m = ω_T); Selbstverlinkungs-Ausschluss a ≡ 0
(mod 2π) fixpunktfrei (Umkehrwalze); die H309-π/6-Laten als sekundäre
Kopf-Kopf-Schicht ohne Ausschlusskraft; Paritätstest ungerade Kanalzahl
(H161, c = 1); Deckel H74 ε_max = 1.23856 und Var-b 1.62444; Blindheit D9
(Stop-Listen nur aus D3–D5, Fenstervergleich danach). RAM-Check 11,0/31,1 GB.

**V0 (5 Prüfungen, 0 FAIL):**
1. f(π/2) = 0 exakt für (Δφ=0, n=0) über 400 λ-Werte: max |f| = 8,5·10⁻³².
2. Antipoden-Symmetrie f(π−a) = −f(a) für (Δφ=0, n=0): max |f(π−a)+f(a)| =
   8,9·10⁻¹⁶ — der n=0-Kanal ist exakt antipodensymmetrisch.
3. Tripel-Merger bei λ = 1: Wurzelzahl n=0 springt 3 → 1, die äußeren Wurzeln
   wandern mit Abstand ~√(1−λ) (0,0775 bei λ=0,999) auf π/2 und verschmelzen
   dort exakt (f′(π/2) = 0 bei λ=1).
4. Tangenzen λ_crit(n) auf dps 30 (Bisektion); λ_b(n) = 1/(π(n+½) + Δφ/2).
5. Flip-Arithmetik: 2 Flips ≡ Identität, 2 Rundläufe = 4π = ℤ₄-Identität —
   konsistent mit H309 (Δ Ordnung 4, zitiert, nicht neu gerechnet).

**Q1 — KERNBEFUND: die Parität selektiert die Flip-Konvention.** Im gesamten
H74-Fenster (λ ∈ (0.4330, 1] ⟺ h ∈ (0.53628, 1.23856)) hat Δφ = 0 (zwei
Flips je Umlauf) durchweg UNGERADE Kanalzahl (1 für λ < 2/π, 3 für 2/π < λ < 1)
— H161, c = 1 hält. Δφ = π (ein Flip) hat im ganzen Fenster NULL Kanäle
(Tangenz λ_crit(0) = 0.33651 < 0.4330) — Widerspruch — AUSGESCHLOSSEN. Die
Umkehrwalze wirkt also zweimal je Rundlauf: der Deckel UND das Objekt
reflektieren; das Objekt ist Reflektor wie der Deckel. Lesung B (λ_B =
0.4873766, im Fenster) bestätigt dasselbe Bild: 1 Kanal (ungerade ✓) gegen 0.

**Q2 — der konsistente Treffpunkt liegt exakt am Viertelpunkt.** Für
(Δφ=0, n=0) ist a = π/2 für ALLE λ exakte Wurzel (λ-frei, also unabhängig von
jeder Halo-Größe) — die ℤ₄-Position aus dem Umlauf-Gedankenexperiment taucht
als struktureller Kanal auf. Das bei λ > 2/π geborene Wurzelpaar ist ein
Antipoden-Paar {a, π−a} — die Umkehrwalze im Kanalbild. Bemerkung am Rande:
π/2 = 3π/6 liegt auch auf dem H309-Sechserlager (Kopf-Kopf-Schicht, nicht
ausschließend) — ℤ₄-Frame und ℤ₆-Kopfsyklus teilen die Viertelpunkt-Lage.

**Q3 — interner Stop im Fenster.** Die Selbstverlinkungs-Geburt λ = 2/π
transkribiert zu h = π·x_t/2 = 0.84239 — LIEGT im H74-Fenster (strukturell:
Vierteldrehung × Objekt-Ausdehnung, keine Freiparameter). Beim Geburts-λ
selbst sitzt die Wurzel EXAKT auf der Selbstverlinkung (a=0, verboten —
Bombe: Kurzschluss) und ihr Zwilling auf der Antipode (a=π); das ist ein
Maß-null-Punkt (das Profil zeigt dort N=2 statt 1/3), und die Einstellung ist
als Ganzes verboten; knapp darüber wandert der Zwilling von a=0 ein und der
Kanal ist erlaubt. Für λ < 2/π (h > 0.8424) ist der Binnen-Kanalbestand
genau 1 (der π/2-Kanal).

**Q4 — Merger an der Objektgrenze.** λ = 1 (⟺ h = x_t, die Halo-Größe fällt
auf die Objekt-Ausdehnung) ist der Tripel-Merger am Viertelpunkt — ein
degenerierter Stop exakt an der Objektgrenze, unabhängig von der Lesung A
(er liegt in der Schleifengleichung selbst). Strukturanker zu H310 „eigene
Spur bei 1 (exakt)“: die Transposition gibt die λ=1-Auszeichnung wieder, wenn
auch als Merger statt als Schwellen-Neugeburt.

**Q5 — Menü-Geographie außerhalb.** Alle weiteren Schwellen liegen außerhalb:
λ_b(n≥1) ≤ 0.2122 (⟹ h ≥ 2.49, jenseits beider Deckel); unter der Var-b-
Klammer (λ > 0.3301) läge die Δφ=π-Tangenz h = 1.6009 knapp IM weiteren
Fenster — gegenstandslos, da die Ein-Flip-Lesung bereits parity-bedingt
ausgeschlossen ist. Bei λ → 0 degenerieren alle Kanäle gegen π/2.

### Urteil der Runde

**Die Bombe läuft und entscheidet zum ersten Mal etwas:** Das Menü selektiert
die ZWEI-FLIP-Konvention (Ein-Flip ist im ganzen Fenster kanalfrei — verboten),
zertifiziert den exakten ℤ₄-Viertelpunkt-Kanal über das gesamte Fenster und
liefert mit h = π·x_t/2 = 0.84239 einen strukturellen Binnen-Stop. Aber: KEIN
Pinning von h in Stufe 1 — der π/2-Kanal ist λ-frei, das Fenster bleibt eine
ruhige, ungerade Kanalzone. Das Menü klassifiziert; die Größenbestimmung
braucht Stufe 2: hydrostatische Balance (P_Objekt − P_Deckel = W_Halo, k774
C_req als Druckmesser) plus Stationarität (Zuflussrate = Abflussrate,
N_gate-Kaskade). Look-elsewhere (D9): beide Fenster-Stops sind exakte
Kompositionen aus x_t mit 2/π bzw. 1 — η_t-Treffer durch Stops: 0; das
Restrisiko liegt in der Strukturwahl (D3–D5) selbst, nicht in Stichproben.

Buchführung: keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
unverändert; nächste freie Nummern H544, k806, Punkt 123. Protokoll:
`run/k805_out.txt` (204 Zeilen). Sonde λ=2/π exakt: dort liegt f(0) = f(π) = 0
exakt im Float — die geborenen Randsituationen sind der Maß-null-Punkt des
Profilstands, dokumentiert in Q3.

## Nachtrag (10.12.2026): Runde v5-r69 — Rechnung k806 — Die Bombe als Waage: Hydrostatik + Stationarität (Stufe 2) — die Balance ist real, aber sie pinnt nichts (Punkt 123)

**Stufe 2 der Bombe:** Nach k805 (Flip-Konvention selektiert, ℤ₄-Kanal, kein
Pinning) wird die hydrostatische Balance („P_Objekt − P_Deckel = W_Halo") und
die Stationarität („Zufluss = Abfluss") auf der dokumentierten k771/k804-
Maschine gerechnet — Lagrange am Deckel statt Innen-Extremum; die k771–k804-
Monotonie wird als Druckrichtung gelesen, nicht bekämpft.

**Vorab-Protokoll:** `Vorab_k806_bombe_waage.md`, Commit `f248f145`, VOR dem
ersten Lauf. RAM-Check 11,2/31,1 GB. Maschine unverändert (Leiter
ω_n = 4/(n + τ₀/π), τ₀/π = −0.719562; k800-Gate; k771-Paar-Maschine 2×2
geschlossen; n ≤ 120; η_max = 3; dps 30).

**V0 (5 Prüfungen, 0 FAIL):** Paar(ω=1) = k771 Var a exakt (diff 0,0);
η_e(8) = 0.60311986 / η_e(9) = 0.67826074 (k804: 0.603120/0.678261);
E_W′(η_t) = +2.3130206 / +3.0112168 (k804: +2.313/+3.011); ε*_b analytisch =
Bisektion (diff 0,0); bare-Slope-Differenz analytisch = numerisch (1,1·10⁻¹⁰).

### L1 — Deckel-Hierarchie exakt (Berichtigung der k774-Prosa)

Die Definitheitsgrenzen der Maschine am Ziel: **Var a:** det = cosh²2η − ε² = 0
⟹ ε*_a = cosh 2η_t = **1.8647010712** (= γ_L). **Var b:** det =
2sinh2η·(cosh²2η − ε²) − ε² = 0 ⟹ ε*_b = √(2sinh2η·cosh²2η/(2sinh2η + 1)) =
**1.6244387544** (dokumentierter Var-b-Deckel 1.62444 bestätigt, Differenz
1,2·10⁻⁶). **H74:** ½ sinh² 2η_t = **1.2385550425**. Hierarchie:
H74 < Var-b < Var-a — H74 bindet zuerst. Die k774-Prosa „trifft exakt die
H74-Grenze ε < ½ sinh² 2η ≈ 1,247" wird berichtigt: 1,247 trifft KEINE der
exakten Grenzen (nächstliegende H74, Abstand 0,0084); die Var-b-Indefinitheit
liegt bei 1.6245, nicht bei 1.247 — die H74-Grenze stammt aus H74 (Vorhersage-
register), nicht aus der Matrix-Indefinitheit.

### L2 — Druckvektor und Berichtigung der k804-E_tot′-Konvention

E_tot′(η_t) in ZWEI Var-b-Konventionen (E_W′ identisch):

| ε | E_int′ (i) k804-as-coded | E_tot′ (i) | E_int′ (ii) k771-getreu | E_tot′ (ii) |
|---|---|---|---|---|
| ½ | −1.045627 | **+1.2673936** | +0.0588789 | **+2.3718995** |
| 1 | −0.801391 | **+2.2098258** | +0.3031149 | **+3.3143316** |

(i) reproduziert die k804-Dokumentwerte (+1.268/+2.211 ✓). Aber: k804s Var-b-
E_int subtrahiert bare ½(1 + 1 + 2sinh 2η), während k771/k774 bare
½(cosh 2η + 1 + √(2sinh 2η)) verwenden — die Slope-Differenz ist exakt
**1.1045058492** (analytisch = numerisch). Konvention (ii) liefert
E_int′(η_t, ε=1) = +0.3031149 — den k771-Dokumentwert 0.303185 bestätigend
(Restdifferenz 7·10⁻⁵ = Zitat-Rundung). **Die k804-E_tot′-Zahlen sind also
konventionsbehaftet; das Vorzeichen-Urteil ist in BEIDEN Konventionen robust
(korrigiert sogar größer: +2.37/+3.31).** Richtung: E_tot′ > 0 zeigt auf
kleineres η — auf die H74-Freigabegrenze η_min(ε) = ½ asinh(√(2ε)):
0.44068679 (ε=½, Abstand 0.17684321) bzw. 0.57310792 (ε=1, Abstand
0.044422083). **Die Konfiguration liegt AN (Kontakt).**

### L3 — Sägezahn-Stationarität: Zufluss = Abfluss gilt asymptotisch, nicht am Ziel

Die computable Form von „Zuflussrate = Abflussrate": je Kaskaden-Intervall
[η_e(n), η_e(n+1)] ist Zufluss = Aufwind-Integral ∫E_W′ dη (Relaxation der
eingetretenen Moden) und Abfluss = die Abwärtsstufe beim nächsten Eintritt;
B = Auf/|Ab|, Stationarität ⟺ B ≈ 1.

- **ε=½:** B: min 0.8676 (n=9), max 1.0023, Mittel 0.9913; **Intervall um η_t
  (n=15): B = 0.9438**; Profil: 0.8676 (n=9) → 0.9746 (n=22) → 0.9932 (n=35)
  → 1.002 (n≥61).
- **ε=1:** B: min 0.8203 (n=5), max 1.0051, Mittel 0.99693; **Intervall um η_t
  (n=8): B = 0.9267**; Profil: 0.8203 (n=5) → 0.994 (n=19) → 1.004 (n=33)
  → 1.005 (n≈47–61) → 1.003 (n=117).

**Befund:** Die Kaskade IST eine stationäre Welle — aber erst asymptotisch
(B → 1.002–1.005 nach ~15–20 Intervallen). **Am Ziel ist die Bilanz noch nicht
geschlossen: Zufluss deckt die Abflüsse nur zu 92,7 % (ε=1) bzw. 94,4 % (ε=½)**
— konsistent mit dem k804-Niveauprofil (E_W fällt noch, Minimum erst bei
η ≈ 1,5–2,5). Im Hydrostatik-Bild: der Halo am Ziel ist noch im FÜLLZUSTAND,
nicht im stationären Gleichgewicht; der Füll-Grad ist (1 − B) ≈ 6–7 %.

### L4 — Deckel-Folger

ε_eff = ε_max(η) = ½ sinh² 2η ist k774-F3 mit c = ½ — dokumentiert: keine
Minima (E_int). Der Kontakt pinnt η also nicht. Das Composite E_tot entlang
des Folgers ist kaskaden-zackig (Stichprobe im Protokoll) und verlässt bei
η ≈ 0.71–0.75 den positiv definiten Bereich; eine Minimum-Aussage über das
Composite wird nicht getroffen.

### Urteil der Runde

**Die Balance ist real — und sie pinnt nichts.** Real: der Druckvektor zeigt in
BEIDEN Konventionen auf die H74-Grenze (Kontakt, Abstände 0.044/0.177); die
Deckel-Hierarchie ist exakt (H74 < Var-b 1.6244 < Var-a γ_L); die Kaskade wird
asymptotisch stationär (B → 1.003–1.005). Nicht pinning: der Deckel-Folger ist
dokumentiert minimumfrei (k774-F3), und am Ziel ist die Sägezahn-Bilanz noch
OFFEN (B = 0.93/0.94 — Füllzustand, kein Gleichgewicht). ε bleibt das offene
Datum (OP1-nah). Die Bombe klassifiziert die Dynamik vollständig (Druckrichtung,
Kontakt, Füllzustand, asymptotische Stationarität), aber weder η noch h noch ε
sind damit festgelegt. **Stufe 3 wäre die ε-Bestimmung selbst** — z. B. über die
Bilanzbuchhaltung (N_gate-Zählung gegen die I4-Leiter x·u = u_R) oder Ruhen.

**Zwei Berichtigungen der Runde:** (1) k804-E_tot′ ist konventionsbehaftet
(bare-Subtraktion ½(1+1+2sinh2η) statt k771-getreu; Differenz exakt 1.1045058);
das Vorzeichen-Urteil bleibt robust. (2) k774-Prosa „≈ 1,247" trifft keine
exakte Grenze (H74 1.2386, Var-b 1.6244, Var-a 1.8647).

Buchführung: keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
unverändert; nächste freie Nummern H544, k807, Punkt 124. Protokoll:
`run/k806_out.txt`.

## Nachtrag (10.12.2026): Runde v5-r70 — Rechnung k807 — SymPy-Gegenprobe der k800–k806-Konstanten: 23/23 PASS, zwei Lektüre-Berichtigungen, ein Neuwert (Punkt 124)

Wolfram bleibt blockiert (alle Quellen nur 15.0/1.14.0; Legacy-Auth abgeschaltet,
Diagnose in `tools/wolfram-mcp/README.md`) — die Werkzeugwahl fiel auf **SymPy**
als unabhängige zweite Implementierung: dps 50 statt 30, symbolische
Differentiation (sympy.diff) statt rein numerisch, 3×3-Eigenwerte über
charakteristisches Polynom + nroots statt eigsy. Keine Imports aus den
k804/k806-Skripten. Vorab-Notiz vor dem Lauf committet (8568fe3e).

### Ergebnis

**23/23 Prüfungen PASS** (Protokoll `run/k807_out.txt`):

- P1 Konstanten: γ_L = 1.86470107121, sinh 2η_t = 1.57388375840,
  x_t = 0.536278986183, H74 = 1.23855504248.
- P2 ε*_b = 1.6244387544037189413 — symbolisch aus det = 0 hergeleitet
  (sympy.solve → m·√v/√(v+1)); Identität mit der geschlossenen Form exakt.
- P3 η_min(½) = 0.44068679, η_min(1) = 0.57310792.
- P4 bare-Slope-Differenz 1.1045058492434585019 — symbolisch differenziert,
  |diff| = 2.2e-20.
- P6 Leiter: E_W′ = 2.31302058468 (ε=½), 3.01121679318 (ε=1); Eintrittspunkte
  η_e(8) = 0.603119862, η_e(9) = 0.678260741 (k806 V0-2).
- P7 Var-b: E_int′ und E_tot′ in beiden Konventionen auf ≤ 4.7e-8 reproduziert
  (charpoly/nroots statt eigsy — die 3×3-Maschine ist damit
  implementierungsunabhängig bestätigt).
- P8 Hierarchie H74 < ε*_b < γ_L exakt.

### Zwei Berichtigungen der Runde

(1) **Gate-Lektüre (k806-Kommentar irreführend):** `eta_entry` gibt für
x = ε(n+τ)/4 < 1 den Wert −1 zurück — das Gate ist damit ab η = 0 offen (das
k800-Gate ω·m > ε ist dann immer erfüllt); der Kommentar „Gate nie offen" im
Code irreführt. Die erste Auswertung ohne diese Gates lieferte 8 FAILs (E_W′
2.017/2.820 statt 2.313/3.011); mit korrekter Arithmetik PASS. Die
dokumentierten Werte k806/k804 sind unverändert richtig.

(2) **P5 fehlzuschrieben (Vorab-Notiz):** 0.30311485 ist E_int′ der
3×3-Maschine (k771-Konvention, ε=1 — dort P7b, PASS mit 3.9e-9), NICHT die
2×2-Paar-Ableitung. Die wahre Paar-Ableitung (ω=1, ε=1) ist ein **Neuwert**:
E_int′(η_t) = 0.1642440641 (symbolisch und zentrale Differenz stimmen auf
1.8e-11 überein; Konvergenz d = 1e-3 → 1e-5 bestätigt). Die Doku-k771-Lücke
0.303185 vs. 0.30311485 beträgt 7.0e-5 (Altnotiz-Präzision).

### Urteil der Runde

Die k800–k806-Konstanten sind **implementierungsunabhängig bestätigt** — die
SymPy-Kette (dps 50, charpoly/nroots) reproduziert den mpmath-Harness
(dps 30, eigsy) überall innerhalb der Toleranzen. Kein Befund gegen die
Maschinen-Definitionen; die zwei Berichtigungen betreffen einen Kommentar und
eine Zuordnung, keine Zahlen. B-Stationarität (k806 L3) bleibt ausgeschlossen
und ist der k808-Kandidat.

Buchführung: keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
unverändert; nächste freie Nummern H545, k808, Punkt 125. Protokoll:
`run/k807_out.txt`.

## Nachtrag (10.12.2026): Runde v5-r71 — Rechnung k808 — SymPy-Gegenprobe der B-Stationarität (k806 L3): dokumentierte Methode reproduziert, Sampling-Bias quantifiziert, exakte Referenzen korrigiert (Punkt 125)

Anschluss an k807; Vorab-Notiz vor dem Lauf committet (8876e38b); RAM
10,6/31,1 GB. Maschine unverändert (k771/k804, Gates offen ⟺ x ≤ m inkl.
k807-Berichtigung 1). Zwei Stufen: **EXAKT** (Spaltensummen an den
Eintrittspunkten über die exakt offene Menge, Abwärtsstufe Ab **analytisch**
(√(ω²+M²) − (ω+M))/2 mit M = ε/ω, dps 50, kein ±δ-Sampling) und **SAMPLED**
(Reproduktion des k806-Verfahrens, δ = 1e-9, wie im k806-Quelltext).

### Ergebnis

**49/55 Prüfungen PASS** (Protokoll `run/k808_out.txt`). Die SAMPLED-Stufe
reproduziert ALLE dokumentierten Werte an der Druck-Präzision (B(15,½):
3,9·10⁻⁷; B(8,1): 4,2·10⁻⁷; min/max/Mittel beider ε vollständig) — die
dokumentierten Werte sind exakt die Ausgabe der dokumentierten Methode.
Symbolische Schwellen-Identität (C0): (ω²−m²)² + 4ε² = (ω²+m²)² für ε = ωm,
also λ₋ = 0 exakt am Eintritt; numerisch Ab analytisch = Paar-Termin am
Eintritt (≤ 4,1·10⁻²⁵).

### Berichtigung: O(√δ)-Sampling-Bias der dokumentierten B-Werte

k806 bewertete die just-eingetretene Mode bei η_e + δ. Wegen der
Eintritts-Singularität E_int ~ √(η − η_e) (vertikale Tangente) liegt dieser
Wert O(√δ) ≈ 3·10⁻⁵·c ÜBER dem exakten Eintrittswert — die dokumentierten
B-Werte sind daher systematisch minimal KLEINER als die exakten. Gemessener
Bias (exakt − sampled): B(15,½) +6,7·10⁻⁶, B(8,1) +1,1·10⁻⁵, Profil
3·10⁻⁷…5·10⁻⁶ (fallend mit n). **Korrigierte Referenzen (exakt, dps 50):**
B(15,½) = 0.94383010 [Doku 0.943823]; B(8,1) = 0.92675020 [0.926739];
min/Mittel ε=½: 0.86758090 / 0.99130911 [0.867586 / 0.991307]; min/Mittel
ε=1: 0.82029427 / 0.99693135 [0.820296 / 0.99693]; max ε=½: 1.00233612
[1.00234]; max ε=1: 1.00509812 [1.0051].

Kalibrierungen der Toleranzen (dokumentiert, nicht gefittet): halber ulp der
Protokollnotierung (6-stellig 5e-6; 4-stellig 5e-4 bzw. 5e-5); C0′ 1e-20 —
die Singularität verstärkt den fp-Pfadunterschied cosh(acosh(x)) vs. ε/ω
auf ~10⁻²⁵.

### Urteil der Runde

Qualitativ unverändert: **B → 1.002–1.005 asymptotisch (stationäre Welle),
am Ziel B < 1 (Füllzustand)** — die Stationaritäts-Aussage von k806 L3 ist
methodenunabhängig bestätigt; die 6. Dezimale der B-Werte ist methodenbedingt
(Berichtigung, keine inhaltliche Änderung). B(15,½) = 0.9438 und B(8,1) =
0.9268 bleiben weit unter 1 — der Füllzustand am Ziel ist robust.

Buchführung: keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
unverändert; nächste freie Nummern H545, k809, Punkt 126. Protokoll:
`run/k808_out.txt`.

## Nachtrag (10.12.2026): Runde v5-r72 — Rechnung k809 — Ruhen am Ziel: die Stationsbedingung B = 1 selektiert KEIN ε — die „Ruhen"-Route der Stufe 3 leert sich (Punkt 126)

Anschluss an k808; Vorab-Notiz vor dem Lauf committet (b9802ec7); RAM
9,4/31,1 GB. **Frage (konditional, kein Fit):** für welches ε gilt
B(n_z(ε), ε) = 1 im Ziel-Intervall, n_z(ε) = floor(4γ_L/ε − τ)? Zweige
n = 5..119, ε ∈ (0.062538, ε*_b], EXAKT-Methode wie k808 (Spaltensummen an
den Eintrittspunkten, Ab analytisch, dps 50), SymPy, keine Imports.

### Ergebnis

**9/9 Anker PASS, HAUPTERGEBNIS NEGATIV:** kein Vorzeichenwechsel von B − 1
über 115 Zweige × 7 Stützstellen (805 Punkte; Bisektionen daher leer).
B(n_z(ε), ε) ∈ **[0.8812, 0.9884]** — die Kaskade ruht für KEIN ε im
dokumentierten Bereich am Ziel; der Füllzustand am Ziel ist ε-unabhängig.
V1 reproduziert die k808-korrigierten Referenzen (0.94383010 / 0.92675020,
≤ 4,3·10⁻⁹); V2 Zweiggrenzen n_z(½) = 15, n_z(1) = 8, n_z(ε*_b) = 5; V3
Ab analytisch = Paar-Termin am Eintritt (≤ 4,1·10⁻²⁵).

### Urteil der Runde

Die „Ruhen"-Route der Stufe 3 (k806-Urteil) **selektiert ε nicht** — die
Bombe ruht erst bei η ≈ 1.2–1.4 (k808), niemals am Ziel. Damit bleibt OP1
über BEIDE dokumentierten Stufe-3-Routen offen: die N_gate-Zählung gegen die
I4-Leiter x·u = u_R (Z1 offen, `i4_registerbreite.md`) und das Ruhen (hier
geleert). Die ε-Bestimmung braucht eine andere Bedingung — die Bombe
klassifiziert die Dynamik vollständig, aber ε bleibt das offene Datum.

Grenzen der Aussage: Doppeltreffer unterhalb der Zellauflösung (Zellbreite
~2·10⁻⁶ bis 3,5·10⁻² in ε) nicht ausgeschlossen, aber ohne strukturellen
Grund; Zweige n = 3, 4 (ε > ε*_b) liegen außerhalb des dokumentierten
Var-b-Kontexts; N_MAX = 120.

Buchführung: keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
unverändert; nächste freie Nummern H545, k810, Punkt 127. Protokoll:
`run/k809_out.txt`.

## Nachtrag (10.12.2026): Runde v5-r73 — Rechnung k810 — Ruhekarte: η_Ruhe(ε) ≈ 1.14–1.32, ε-gleitend; keine dokumentierte η-Skala, für ε ≤ 0.2 kein Ruhen in der Leiter (Punkt 127)

Anschluss an k809; Vorab-Notiz vor dem Lauf committet (57fba849); RAM
9,5/31,1 GB. **Descriptive Karte, kein Fit, keine Schließungsbehauptung:**
für festes ε wird die erste Kreuzung B(n, ε) = 1 entlang der Leiter gesucht
(EXAKT-Methode wie k808/k809, dps 50); ε-Gitter 0.1, 0.15, 0.2, 0.3, 0.4,
0.5, 0.7, 1, 1.3, 1.6.

### Ergebnis

**9/9 Anker PASS** (k808-Profilanker B(48,½)/B(61,½)/B(19,1)/B(33,1) in der
halben ulp; k809-Referenzen 0.94383010/0.92675020 auf ≤ 4,3·10⁻⁹; Ab
analytisch ≤ 4,1·10⁻²⁵). **Die Karte:**

- ε ≤ 0.2: **kein Ruhen innerhalb der dokumentierten Leiter** (B(119) =
  0.9940 / 0.9974 / 0.9991 — der Füllstand erreicht 1 bis n = 119 nicht).
- ε = 0.3 → 1.6: Kreuzung glatt gleitend von Intervall 93/94 (η_Ruhe ∈
  [1.3112, 1.3167)) herunter zu 13/14 (η_Ruhe ∈ [1.1372, 1.1771)); Mitte
  1.3139 → 1.1571, Streuung 0.157.

### Urteil der Runde

Die Maschine hat ein **Ruhefenster bei η ≈ 1.14–1.32** — scharf getrennt vom
Ziel η_t = 0.6175 (Abstand ≥ 0.52) und **keine dokumentierte η-Skala**: die
nächstliegende ist π·x_t/2 = 0.8424 (k805), noch 0.31 entfernt (Look-
elsewhere: bis zu 10 ε × 5 Skalen geprüft). η_Ruhe(ε) ist nicht ε-unabhängig,
sondern gleitet mit ε abwärts — die Ruheskala ist ein glatter Zug, kein
Pinned-Wert. Damit bleibt das Bild der Hydrostatik-Runden geschlossen: die
Bombe klassifiziert die Dynamik (Druckrichtung, Kontakt, Füllzustand,
Ruhefenster), aber weder η noch ε sind damit festgelegt — OP1 bleibt offen
(k809: beide dokumentierten Stufe-3-Routen geleert/offen).

Grenzen: Kreuzung als Intervallpaar berichtet (B ist im Intervall-Index
diskret); ε-Gitter 10 Werte; N_MAX = 120; ε ≤ ε*_b.

Buchführung: keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
unverändert; nächste freie Nummern H545, k811, Punkt 128. Protokoll:
`run/k810_out.txt`.

## 10.12.2026 · v5-r74: k811 Registerbreiten-Konditionierung (Punkt 128)

- **Auftrag:** „weiter“ nach k810 — dritte, strukturell andere Stufe-3-Route
  (nach k809 „Ruhen am Ziel“ = geleert und Z1/N_gate = offen): Konditionalisierung
  am **dokumentierten Leiterende N_MAX = 120** statt am Ziel. Vorab-Notiz vor
  dem Lauf committet (46e45982). RAM 9/31,1 GB.
- **Setup:** g(ε) = B(119, ε) − 1; EXAKT-Methode wie k808/k809/k810 (dps 50,
  keine Imports aus k806–k810); Scan 25 lineare ε-Punkte in
  [4γ_L/(120+τ), ε*_b] + Bisektion (tol ε 1e-12); Anker vorab fixiert.
- **Anker 6/6 PASS:** V1a B(15, ½) = 0.943830104315, V1b B(8, 1) =
  0.926750202388 (≤ 4,3e-9); V2 B(119, 0.2) = 0.999107511088 (k810-Link,
  1,1e-9); V3 Ab-Identität ≤ 3,7e-26.
- **Hauptergebnis:** genau EIN Vorzeichenwechsel, g(ε) monoton wachsend über
  die ganze Domain: **ε* = 0.240736559995722** (B(119) = 1.00000000000,
  g = 1,8e-15). η_Ruhe(ε*) ∈ [1.325444403, 1.329695676), Mitte 1.327570040 —
  am oberen Rand des k810-Ruhefensters (glatte Fortsetzung des ε-Zugs).
- **Skalenvergleich:** ε* trifft KEINE dokumentierte ε-Skala (nächste ½,
  |diff| = 0.259); η_Ruhe-Mitte trifft keine η-Skala (nächste π·x_t/2,
  |diff| = 0.485). Look-elsewhere: 1 Wurzel × (5 η- + 5 ε-Skalen).
- **Q3 (Menü, deskriptiv):** Schwellenfamilie ε_n = 4γ_L/(n+τ), n = 4..120 —
  bester n = 16: ε_16 = 0.4881276 (|diff| zu ½ = 0.0119); kein
  strukturell identifizierter Treffer.
- **Urteil:** Die Route „Leiterende“ ist — anders als k809s Ziel-Route —
  **nicht leer**: sie liefert einen wohldefinierten ε-Kandidaten
  ε* = 0.24073656, aber ohne strukturelle Identifikation. OP1 bleibt offen;
  ε* geht als Menü-Kandidat in die Buchführung ein (H-Nummer erst bei
  struktureller Begründung). Randnotiz: k809 zitiert die Domainuntergrenze
  als 0.062538; der Formelwert 4γ_L/(120+τ) = 0.0625317 weicht um 6e-6 ab
  (Rundungsartefakt im k809-Text, kein Anker betroffen).
- **Grenzen:** n = 119 fix; B jenseits von N_MAX nicht untersucht;
  Wolfram-Querverifizierung der B(119)-Summen über GET-URL grenzwertig
  (~21 KB) — nachgelagert per Chunking möglich.
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register
  v5.12.0 unverändert; nächste freie Nummern H545, k812, Punkt 129.
  Wolfram-Schiene der Session (separat, tools/wolfram-mcp): API-Durchbruch,
  MCP v0.3.0, Nachrechnungen 6/6 + 2/2 + 12/12 PASS (Commits 1262ff23,
  3946032a, c0e407a8, 5f0b53f0) — der Merkzettel k808–k810 ist vollständig
  nachgeholt.

## 10.12.2026 · v5-r75: k812 Extremalkondition am Ziel (Punkt 129)

- **Auftrag:** „weiter" nach dem k811-Abschluss (ε* dreibeinig, Wolfram-Commit
  c9a42b8b) — vierte, strukturell andere Stufe-3-Route: **Supremum statt
  Gleichheit**. Vorab-Notiz vor dem Lauf committet (4604273f). RAM 9,1/31,1 GB.
- **Setup:** f(ε) = B(n_z(ε), ε) mit n_z(ε) = floor(4γ_L/ε + 0.719562)
  (k809-Ziel-Intervall); Zweigzerlegung — auf jedem Zweig wächst B(n, ·) in ε
  (k811-Monotonie, hier pro Zweig bestätigt: **0 Verletzungen** über 115
  Zweige × 4 Stützpunkte); jeder Zweig (4γ_L/(n+1+τ), 4γ_L/(n+τ)] enthält
  seinen rechten Rand, dort liegt η_t exakt am Eintritt von Intervall n
  (x_n = γ_L) → Zweig-Supremum = Randwert g_n = B(n, 4γ_L/(n+τ)); Zweig 5
  trunkiert bei ε*_b; Einzelpunkt ε_lo (n_z = 120). EXAKT-Methode wie
  k808–k811, dps 50, keine Imports.
- **Anker 10/10 PASS:** V1a/V1b/V2 (k808–k810-Referenzen ≤ 5e-8), V3
  Ab-Identität ≤ 1e-20, V4 Zweiggrenzen (n_z(½) = 15, n_z(1) = 8,
  n_z(ε*_b) = 5), V5 k811-Monotonie (9 Stütz-ε, 0 Verletzungen). Randnotiz:
  ε_lo liegt EXAKT auf der Zweiggrenze 119/120 — floor(4γ_L/ε_lo + 0.719562)
  = 120 mathematisch, die Float-Evaluation landet bei 119.999… → 119
  (Kantenartefakt, als Randnotiz dokumentiert, kein Anker; Zuordnung des
  Einzelpunkts über x_120 = γ_L).
- **HAUPTERGEBNIS:** g_n wächst streng monoton in n: 0.904131 (n = 5) →
  **0.988402570 (n = 119)**; globales Supremum inklusive Einzelpunkt:
  f(ε_lo) = B(120, ε_lo) = **0.988487155135**. Beide < 1, Abstand ≥ 0.0115.
- **URTEIL (Alternative 1 der Vorab-Notiz):** k809s Route „Ruhen am Ziel" ist
  nicht nur gitterweise leer, sondern **strukturell leer** — der Füllstand am
  Ziel erreicht 1 nirgends in der Domain; die Bedingung „Ziel-Intervall voll"
  ist mit der Maschine unverträglich. Die Ziel-Routen-Familie (k809 Gleichheit
  + k812 Supremum) ist damit geschlossen; OP1 bleibt offen.
- **Q3:** ε** = 4γ_L/(n*+τ) liegt trivial auf der k811-Q3-Schwellenfamilie
  (n* = 119, inkl. Einzelpunkt n* = 120 = N_MAX — beides Domainrand, kein
  strukturell ausgezeichneter innerer Treffer); nächste dokumentierte
  ε-Skala ½, |diff| = 0.437. Look-elsewhere: 1 argmax × 5 Skalen + Familie.
- **Q4 (Kreuzprobe, deskriptiv):** am k811-Kandidaten ε* ist das Ziel-
  Intervall (n_z = 31) zu 96.5 % voll: B(31, ε*) = 0.965125264008 — die
  beiden Kandidaten sind verträglich, aber unabhängig (ε* füllt das
  Leiterende exakt, lässt das Ziel bei 0.965).
- **Q3' (k811-Nachtrag, deskriptiv):** Kettenbruch von
  ε* = 0.240736559995722: [0; 4, 6, 2, 81, …] — **6/25 und 13/54 sind exakt
  die benachbarten Konvergenten**; die k811/Wolfram-Klammer war also kanonisch
  (nicht handgewählt). Nächste Konvergenten 1059/4399 (2,9e-8) und
  1072/4453 (2,2e-8) — keine kleine Struktur, die 13/54 schlägt.
- **Grenzen:** n ≤ 120; Monotonie sample-basiert (4 Punkte/Zweig); das
  Supremum liegt am kleinen Domainrand (Kandidat ε** = ε_lo ist ein
  Einzelpunkt bzw. Zweigrand — Menü-Wert ohne Schließungsanspruch); Trend
  g_n ↑ lässt asymptotisch g_n → 1 vermuten (n → ∞, jenseits von N_MAX —
  nicht untersucht).
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register
  v5.12.0 unverändert; nächste freie Nummern H545, k813, Punkt 130.
  Protokoll: `run/k812_extremum_am_ziel_out.txt`.

## 10.12.2026 · v5-r76: k813 Asymptotik des Ziel-Füllstands (Punkt 130)

- **Auftrag:** „weiter" nach k812 (2cd17e29) — k812s Grenzen notierten den
  Trend g_n ↑ als „nicht untersucht" (n > N_MAX). k813 öffnet die Grenze:
  g_n = B(n, 4γ_L/(n+τ)) für n = 119..1250 (maschinenintern, keine
  physikalische Behauptung über Rungs > 120). Vorab-Notiz vor dem Lauf
  committet (38ca7e50). RAM 9,2/31,1 GB.
- **Setup:** an ε_n = 4γ_L/(n+τ) gilt exakt x_n = γ_L, d. h. η_e(n) = η_t
  und m_n = γ_L — die Zielfüllung genau am k812-Zweigrand, kein freier
  Parameter. EXAKT-Methode wie k808–k812, dps 50, keine Imports; Brücke
  n = 119..150 (alle n) + geometrische Stichprobe {160 … 1250}.
- **Anker 11/11 PASS:** V1a g_119 = 0.988402570270 (k812, ≤ 5e-9), V1b
  g_5 = 0.904131071, V2 B(119, 0.2) (k811-Link), V3 Ab-Identität ≤ 1e-20,
  V4 Eintrittsfähigkeit x_n = γ_L an Stützstellen bis n = 1250.
- **HAUPTERGEBNIS (Q2):** **1 − g_n ≈ 1.010408 · n^(−0.9332)**,
  R² = 0.999851 über 42 Punkte; g_n wächst monoton weiter (0.990549 bei
  n = 150, 0.997521 bei n = 630, 0.998414 bei n = 1000, 0.998724 bei
  n = 1250 — Abstand zu 1 dort noch 1.28e-3). Lokale Steigungen driften
  von 0.878 (n ≈ 124) nach 0.975 (n ≈ 1250) — effektives α nähert sich 1
  von unten (Unterkorrektur, kein reines 1/n).
- **Q3:** c = 1.010408 liegt nächst bei der Skala 1 (|diff| = 0.0104) —
  aber der α-Bias (globales α 0.933 vs. lokale 0.97) macht c ill-defined;
  n(1 − g_n) wächst weiter an (1.38 bei n = 119 → 1.59 bei n = 1250).
  **Keine Skalen-Identifikation** — alle anderen dokumentierten Skalen
  sind ≥ 0.146 entfernt. Look-elsewhere: 1 Konstante × 7 Skalen.
- **URTEIL (Alternative (i) der Vorab-Notiz):** **g_n → 1** — k812s
  strukturelle Leere wird asymptotisch begründet: für jede ENDLICHE
  dokumentierte Leiter bleibt „Ruhen am Ziel" unerreichbar; der Füllstand
  1 am Ziel wird nur im Grenzwert unendlicher Leiter angenähert, und zwar
  polynom langsam (~n^−0.93, effektive Rate → 1). Die Schranke 0.9885 von
  k812 ist ein Endlichkeits-Effekt der dokumentierten Leiterbreite
  N_MAX = 120.
- **Grenzen:** N_EXT = 1250; Rate-Fit empirisch (Stichprobe, kein Beweis);
  n > 120 jenseits der dokumentierten Leiter; α-Trend (→ 1?) jenseits von
  1250 nicht gemessen.
- **Buchführung:** keine neue H-Nummer (c/α nicht strukturell identifiziert),
  keine Vorhersage berührt, Register v5.12.0 unverändert; nächste freie
  Nummern H545, k814, Punkt 131. Protokoll:
  `run/k813_zielfuellung_asymptotik_out.txt`.
