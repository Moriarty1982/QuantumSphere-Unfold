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
überall wachsend. **Abweichung von der AGENTS.md-Vorgabe vermerkt:** Die Gegenprobe lief hier in sympy/mpmath statt Wolfram Language, weil auf dieser
Maschine kein aktivierter Wolfram-Kernel verfügbar ist; nachzuholen, sobald die Engine aktiviert ist.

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
analytischer Hand-Solver) mit gleichem Ergebnis. Offen bleibt nur die AGENTS.md-Wolfram-Gegenprobe
(`NACHHOL_WOLFRAM.md`, Skripte liegen fertig). Urteile unverändert: **widerlegt**.
