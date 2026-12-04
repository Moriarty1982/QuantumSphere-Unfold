# H416 · Will sich das System selbst stabilisieren, und legt ein Stabilitätsprinzip mehrere Seed-Einträge zugleich fest? Vorab

04.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc nach Runde v5-r15: „wir können denke ich mal davon ausgehen, dass das system
sich dauernd selbst stabilisieren will, wenn wir diesen seed jetzt mal als serviervorschlag annehmen“.
Hypothese, Kriterium und Urteil schreibt das starke Modell. Rechnung und Gegenprobe macht das kleine Modell.

## Lesart des Auftrags
Zwei Fragen, in dieser Reihenfolge:
1. **Seed als Startpunkt (Marcs Wortlaut):** Nimmt man den Seed (7 Zahlen, 2 Bits, 9 Setzungen, Stand nach H415) als gegeben, ist der
   zugehörige Zustand dann unter der Dynamik des Bestands stabil, d. h. kehrt eine kleine Störung zurück (asymptotisch) oder bleibt sie
   wenigstens klein (neutral)?
2. **Seed als Ergebnis (Ziel der Seed-Liste):** Gibt es ein Stabilitätsprinzip aus dem Bestand, dessen stabile Punkte bei den diskreten
   Wahlen des Seeds genau die Wahl der Daten treffen, und zwar für mindestens zwei Einträge zugleich? Nur das könnte die Seed-Zahl senken.

## Welchen Eintrag der Test senken könnte
Z2 (Kern 45° gegen 0°), S4 (Lage „keine Gerade“ (N) gegen „Gerade“ (G)), S11 in der Rolle Zweig (σ_Re = σ_Im gegen σ_Re ≠ σ_Im, H413), B2
(Vorzeichen von δ_CP). Die Zahlen Z3, Z6, Z7 (Messzahlen) und Z1 (über S2) sind nicht Ziel.

## Vorwissen geprüft
- **H135** (`feldgleichung/Ergebnis_H135_Kappa_selbststabilisierend.md`, k304): κ ≈ 1,2 kein selbststabilisierender Punkt; Fluss ohne
  Einzugsbereich, Vakuumtiefe monoton. Widerlegt.
- **H215–H218** (`stabilitaet_rueckwaerts_h215/`, `stabilitaet_folgetests_h216_h218/`, k428 ff.): keine Schleife des Rahmens zieht β_sym an;
  algebraische Werte wie ½ werden angezogen, β_sym nicht. Widerlegt.
- **H256** (`vorzeichen_stabilitaet_h256/`, k473): Vorzeichen der θ₁₂-Störung aus Energie c·‖C + P‖² nur bei festem Vakuum; nach Nachfitten
  energiegleich, übrig bleibt eine Ausrichtungsregel. Trägt teilweise.
- **H284, H285** (`k_gleich_2_h284/`, `rand_der_stabilitaet_h285/`): Stabilitätsrand (Knick-Minimum) gibt K = 2 nur mit neuem Prinzip
  „kleinste Verdrehung“; bei Tiefe ½ ln 3 kein Knick.
- **H286** (`stroemungslehre_h286/`): Relaxationsmodell mit Dämpfung ν endet bei u² = ν²; Dämpfung und Antrieb nicht im Bestand.
- **H298** (`lage_grund_h298/`, k515): die einzige Bestandsforderung, die eine Lage wählt, ist der **Abschluss**, und sie wählt (G), also
  gegen die Daten. „Parität oder Abschluss“.
- **H386, H387, H392** (`z2_frame_tausch_h386/`, `z2_vorzeichen_kondensation_h387/`, `kernblock_z2_h392/`, k614, k615, k620): unter der
  Kern-Gruppe D4 sind nur 0° und 45° stationär; Minimum oder Maximum hängt allein am Vorzeichen von 2a − b; Bestandsquartiken geben beide
  Vorzeichen; der ausintegrierte Kompensator gibt 45° nur im J_B-Kanal mit λ_H > 0, der Kanal ist nicht festgelegt.
- **H343, H404** (S6): Zeitentwicklung = Fluss von c·G, positive Frequenz legt i = sign(c)·R(e₈) fest.
- **H359, H415** (S10): Strom c·z beim Spalten im Mittel erhalten; mit S2 nur bei m = 0 verträglich.
- **H124 / I7** (Kaskaden-Attraktor Ω_M → β²): Attraktor nur für ε = 3, Kopplung gesetzt. Auslöser von I7 nicht getroffen (keine
  Zeitregel je Kaskadenschritt aus der Struktur).
- **Bilanz seit H406** (Ergebnis_H415): seither nur Umbenennungen oder Spannungen. Ein Stabilitätsprinzip mit frei wählbarem Vorzeichen oder
  Kanal wäre eine weitere Umbenennung.

## Vorab-Analyse (nicht blind, auf Papier)
- G ist reell antisymmetrisch auf 𝕊 (16 × 16), der Fluss e^{tcG} ist orthogonal, D_θ + cG ebenso (H343). Jede Norm und jede G-invariante
  Größe bleibt längs des Flusses konstant. Daraus folgt ohne Rechnung: **Der Bestand hat keine anziehenden Punkte.** Ein Zustand kann unter
  der Bestandsdynamik höchstens neutral stabil sein (Störungen kreisen, sie klingen nicht ab). „Selbststabilisierung“ im Sinne eines
  Attraktors braucht einen zusätzlichen dissipativen Term, also eine neue Setzung (Vorzeichen, Kanal, Stärke), wie in H286.
- Damit hängt alles an Frage 2 mit einem dissipativen Term, dessen Form **vor der Rechnung aus dem Bestand festgelegt** wird und kein freies
  Vorzeichen hat. Dafür kommen nur positiv definite Bestandsgrößen in Frage, deren Vorzeichen der Bestand selbst festlegt (unten F1–F3).
  Gradientenfluss einer solchen Größe ist die kanonische Relaxation; stabil heißt dann: lokales Minimum.
- **Erwartung:** F1 (Abschluss) wählt bei S4 (G), also gegen die Daten (H298, nicht blind). F1 ist auf dem Kern die Identität und damit bei
  Z2 flach (H387 B1, nicht blind). Ob F2 oder F3 bei Z2, S4, S11-Zweig oder B2 überhaupt wählen, ist offen. Gesamterwartung: widerlegt oder
  trägt teilweise. Das ist eine Erwartung, keine Rechnung.

## Hypothese
Unter der Annahme des Seeds ist der Seed-Zustand (Teil A) stabil, und (Teil B) ein Stabilitätsprinzip aus dem Bestand mit vom Bestand
festgelegtem Vorzeichen wählt bei mindestens zwei der Einträge Z2, S4, S11-Zweig, B2 zugleich die Wahl der Daten.

## Funktionale (vorab festgelegt, keine weiteren)
- **F0 · Bestandsdynamik:** Fluss von c·G bzw. D_θ + cG (S6). Teil A: Linearisierung am Seed-Zustand, Eigenwerte. Erwartet rein imaginär.
- **F1 · Abschluss-Defekt:** Λ = (ρ + σ)·R_C†R_C mit ρ + σ > 0, positiv semidefinit, null bei exaktem Abschluss
  (`10_sphaera_and_physics.tex` Z. 2270–2290, `12_structural_core.tex` Z. 928). Auf den diskreten Alternativen: Norm der Anteile der
  Produkte (Kern, Generationsfelder, Ströme aus H293/H298), die aus der jeweiligen Spanne herausfallen. Kleiner = stabiler.
- **F2 · Energie aus S6:** E = ⟨ψ, H ψ⟩ mit H = sign(c)·i·G bezüglich i = sign(c)·R(e₈) (positive Frequenz, nach unten beschränkt). Auf jeder
  Alternative bei gleicher Norm ausgewertet. Kleiner = stabiler.
- **F3 · Strom-Defekt aus S10:** D = ‖⟨c·z⟩_nach − c·z_vor‖² beim Spalten (H359-Gewichte), auf jeder Alternative. Kleiner = stabiler.

Für jede Kombination (Funktional × Eintrag) gibt es drei Ausgänge: **wählt Daten**, **wählt gegen Daten**, **entscheidet nicht** (Gleichstand
innerhalb 10⁻¹² relativ, oder Funktional auf den Alternativen nicht definiert). Wo der Bestand die Auswertung nicht eindeutig festlegt (z. B.
welcher Zustand die Alternative vertritt), wird das als „entscheidet nicht“ gezählt und benannt; es wird keine Wahl nachgeschoben.

Alternativen je Eintrag (aus den Bestandsskripten):
- Z2: Kernstrahl bei 45° gegen 0° (k614, k620).
- S4: Konfigurationen (N), 1344, gegen (G), 336 (k510, k515); Funktional je Klasse gemittelt und Min/Max berichtet.
- S11-Zweig: die 36 Darstellungen aus k641, getrennt nach σ_Re = σ_Im (18) und σ_Re ≠ σ_Im (18).
- B2: Vorzeichen von δ_CP über die Zweigwahl s_b mit a → 180° − a (H325, k552), soweit mit den Bestandsobjekten auswertbar; sonst
  „entscheidet nicht (nicht auswertbar)“.

## Kriterium
- **Teil A (nicht blind):** Sind alle Eigenwerte der Linearisierung von F0 am Seed-Zustand rein imaginär (|Re| < 10⁻¹²), ist der Seed
  neutral stabil, nicht selbststabilisierend. Teil A allein senkt keinen Eintrag.
- **Teil B:**
  - **trägt:** Ein einziges Funktional aus F1–F3 wählt bei **mindestens zwei** Einträgen die Daten und bei **keinem** gegen die Daten.
  - **trägt teilweise:** Ein Funktional wählt bei genau einem Eintrag die Daten und bei keinem gegen sie; oder zwei Einträge werden
    gewählt, aber nur von verschiedenen Funktionalen (das wäre kein gemeinsames Prinzip, sondern zwei).
  - **widerlegt:** Kein Funktional wählt bei irgendeinem Eintrag die Daten, ohne bei einem anderen gegen die Daten zu wählen.
- **Seed-Zahl:** Ein Eintrag fällt nur bei „trägt“ und nur für die gewählten Einträge, und nur, wenn das Funktional kein neues
  Vorzeichen, keinen Kanal und keine Stärke braucht. Wird für ein Ergebnis doch eine solche Wahl gebraucht, zählt es als Umbenennung
  (Seed gleich) bzw. als neuer Eintrag (+1).

## Werkzeuge
Python (numpy, sympy) für die Hauptrechnung `k644_test_h416.py` → `k644_out.txt`; Gegenprobe Wolfram Language `k644b_gegenprobe.wl` →
`k644b_out.txt` (exakt für Teil A und Z2; S4 und S11 stichprobenweise). Qiskit nicht vorgesehen (keine Schaltung), es sei denn F3 als
Messsimulation des Spaltens; dann `k644c_qiskit.py`.

## Nummern
H416, k644 (gegen origin/main und offene Zweige geprüft am 04.12.2026).
