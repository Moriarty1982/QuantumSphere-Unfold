# Vorab-Notiz H520: Lässt sich allgemein zeigen, dass das Verhältnis zweier Barbero–Immirzi-Werte ein Lorentz-Faktor ist?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, „kann man das nicht allgemein zeigen?“ (07.12.2026, 01:19 UTC), im Anschluss
an die Literatur-Notiz (PR #831) und H518 (PR #832). „Allgemein“ heißt: für jede Zählregel, nicht nur für das Paar DL/ABCK.
Nummern gegen `origin/main` und offene Zweige geprüft: H519/k750 gehören dem Zweig `claude/project-thread-p00gmk` (Restentropie); H520 und k751 frei.
Hauptrechnung `k751_immirzi_lorentz.py` (Python), Ausgabe `k751_out.txt`; Gegenprobe `k751b_gegenprobe.wl` (Wolfram), Ausgabe `k751b_out.txt`.
Werkzeugwahl: Teil a ist ein exakter Satz über Determinanten und Signaturen (Wolfram symbolisch, Python numerisch); Teil c braucht Matrixexponentiale
der SL(2,ℂ)-Hauptreihe (Python, wie k236; Wolfram als unabhängige Kontrolle eines Punkts). Qiskit ist nicht geeignet (keine Schaltung, keine Messsimulation).

**Blindheit:** Teil a und Teil b sind **nicht blind** (das Ergebnis steht analytisch fest; die Zahlen von Teil b sind vorab abgeschätzt). Teil c ist
in den Zahlen blind; bekannt ist vorab nur die Richtung (ein Boost schiebt Gewicht zu größeren Spins, also sinkt γ).

## Hintergrund
Setzung des Modells (S2/Z1 der Seed-Liste): γ_DL/γ_ABCK = 0,237533/0,127384 = 1,8646998 = γ_L = cosh 2η_sym, η_sym = artanh β_sym, β_sym = 0,5494056.
Aus dem Chat: Im Verhältnis kürzt sich A/4; γ legt die Flächenkörnung fest (8πγ√(j(j+1))); Verbindung A = Γ + γK.

## Vorwissen geprüft
- `w1_holst_frame_maps_2026_11_22/` (r31): In W1 + Holst lassen alle Lorentz-Transformationen, auch der komplexe Boost η + iπ/2, γ fest. Nur eine
  Dualitätsdrehung der Krümmung ändert γ, nach arctan γ′ = arctan γ + θ; sie erhält A² + B², das Flächenquant ändert sich dabei um ±0,981, nicht um 1/γ_L.
  **Damit ist „γ als Drehwinkel zwischen Γ und K“ schon beantwortet: ein Winkel, keine Rapidität; kein cosh.**
- `op1_area_quantum_boost_2026_11_18/` (Rovelli–Speziale gr-qc/0205108): ein unitärer Boost lässt das Flächenspektrum fest, nur der Mittelwert ändert sich.
- H121 (r52): J_B lässt als Konjugation jedes Spektrum fest; über die Simplizitätsbedingung K = γL wird γ quer zur Achse −1/γ.
- `v4_10_0_r10/Erkundung_Bruecke_P2_Unruh.md`: Die Zählgleichung ist eine Unruh-Statistik (Frodden–Ghosh–Perez), der Abstand ℓ fällt heraus, M und T
  zählen danach gleich. **Die thermische Lesart (2πγ als inverse Temperatur) gibt für statische Beobachter also Verhältnis 1.**
- `op1_u2_boost_2026_11_18/` (k236): Boost entlang der Normalen in der Hauptreihe (k, ρ); bevorzugt die Enden m = ±k, wählt sie nicht aus.
- `op1_i1_string_endpoints_2026_11_15/`, `op1_frame_irreducibility_2026_11_15/`: Zählung „alle halbzahligen Spins, Gewicht 2“ (Kramers-Regel; zugleich der
  SL(2,ℂ)-Turm j = ½ + n über k = ½) gibt γ = 0,189138, mit M γ_L′ = 1,2559 (β = 0,337), ausgeschlossen. Verhältnis zu ABCK 1,4848.
- H518 (PR #832): Katalog von sechs zulässigen Zählungen, Verhältnisse 1,055 bis 1,789; V1 (Spiegel über R, γ_L = cosh 2η) braucht genau ABCK,
  V2 (Schub ab R, γ_L = cosh η) trifft nicht; alle Frames teilen die Achse b_S (H297), über P keine Zahl. r30.5: Treffer mit Zufall verträglich, sobald die
  Wahl des Paars mitzählt.
- H480–H482, H296/H297: Frames R, M, P, T liegen auf einer Linie (Höhenlinie r70, t = 0, β, 1, 1/β); R und M sind ein Zustand und zwei Beobachter.
- H519 (parallel, Vorab auf Zweig p00gmk): setzt am Zustand an (Restentropie), nicht an der Frame-Abbildung. Keine Überschneidung.
- Literatur (07.12.2026 per Websuche geprüft): Alexandrov–Vassilevich gr-qc/0103105 (Lorentz-kovariante Schleifengravitation: Flächenspektrum aus
  Casimir-Operatoren, „No dependence on the Immirzi parameter appears“); Charles–Livine 1507.00851 (Holonomie der Ashtekar–Barbero-Verbindung hängt
  von der Einbettung der Hyperfläche ab, γ als Cut-off; kein Boost-Gesetz für γ). Frodden–Geiller–Noui–Perez 1212.4060 (γ = ±i) aus der Literatur-Notiz.
  Planck/Ott-Transformation der Temperatur (T′ = T/γ_L bzw. γ_L T): aus Vorwissen, ungeprüft; geht nur als Einordnung ein, nicht ins Urteil.
- Stichworte „multiplikativ“, „Kozykel“, „Doppler“ kommen in den OP1-Notizen und in H480–H518 nicht vor. Teil a/b ist neu.
- Zurückgestellte Ideen I1–I6: kein Auslöser berührt.

## Aufbau
Zählregel X = (Spinmenge, Gewicht g_X(j), Fläche a_X(j)); γ_X ist die Lösung von Σ_j g_X(j) e^{−2πγ a_X(j)} = 1. Zu prüfen ist die Aussage

> (L) Es gibt eine Zuordnung Zählregel ↦ Frame, so dass für **je zwei** Regeln γ_X/γ_Y (≥ 1) der Lorentz-Faktor der Relativbewegung der beiden Frames ist.

Die Aussage „jedes Verhältnis ≥ 1 ist ein cosh“ ist leer (jede Zahl ≥ 1 ist ein Lorentz-Faktor); Inhalt hat (L) erst durch die Verträglichkeit über
mehrere Paare oder durch einen Mechanismus, der γ unter einem Boost wirklich so ändert.

**Teil a (Satz, nicht blind).** Mit x_i = ln γ_i und Vierergeschwindigkeiten u_i verlangt (L): −u_i·u_j = e^{|x_i − x_j|} für alle Paare. Erwartung:
(i) Die Matrix M_ij = e^{|x_i − x_j|} hat für n paarweise verschiedene Werte det M = (−1)^{n−1} Π_k (a_k² − 1) mit a_k = γ_{k+1}/γ_k > 1 (geordnet) und
Signatur (1, n − 1). (ii) Also braucht (L) für n Regeln n − 1 Raumdimensionen; auf einer Linie (ein Raum-Freiheitsgrad, das ist die Lage der Frames
im Bestand) nur n = 2; in 3 + 1 Dimensionen höchstens n = 4. (iii) Für drei Frames gilt (L) genau dann, wenn der mittlere die beiden anderen in
senkrechten Richtungen sieht (γ₁₃ = γ₁₂γ₂₃(1 − v⃗₁·v⃗₃)); auf einer Linie ist cosh(a + b) = cosh a · cosh b nur für a = 0 oder b = 0 möglich.
Prüfung: Determinante symbolisch für n = 2…6 (Wolfram), Signatur numerisch für den Katalog aus H518 samt ABCK (7 Regeln; Python und Wolfram).

**Teil b (Funktionalgleichung, nicht blind; Zahlen vorab abgeschätzt).** Auf einer Linie sind paarverträglich nur
(b1) das Doppler-Gesetz γ_X/γ_Y = e^{κ(η_X − η_Y)} (einzige stetige Lösung von f(a + b) = f(a) f(b)) und
(b2) das Ruhesystem-Gesetz γ_X = γ₀ cosh η_X (γ wie die Zeitkomponente eines Vierervektors; Verhältnis zweier bewegter Frames cosh η_X / cosh η_Y,
ein Lorentz-Faktor nur gegen das Ruhesystem). Zahlen für das Paar DL/ABCK, Fenster der W-Masse |β − 0,5494056| ≤ 3,5·10⁻⁴ (H316):
b1 mit κ = 1 und Abstand η (R–M) bzw. 2η (M–M̄), κ = 2 dito; b2 mit T bei η + iπ/2 (Betrag coth η). Vorab abgeschätzt: β ≈ 0,553, 0,302, 0,536; alle
außerhalb. (cosh η und cosh 2η selbst sind V2 und V1 aus H518.)

**Teil c (blind in den Zahlen): Ändert ein Boost der Punktierung γ wie ein Lorentz-Faktor?** Punktierung mit Spin k als unterster Block der Hauptreihe
(k, ρ), ρ = γ(k + 1) (Variante ρ = γk), Boost e^{−iηK₃} auf |k, ±k⟩ wie in k236; Besetzung P_j(η) der Blöcke j = k, k + 1, … Zwei Lesarten, je für
k = ½, 1, 3/2 und η ∈ {0,2; 0,4; η_sym = 0,6175; 1,0; 2η_sym = 1,2350; 1,5}:
- c1 (Zählung): γ_k(η) aus Σ_j 2 P_j(η) e^{−2πγ√(j(j+1))} = 1, ρ selbstkonsistent; Größe q₁ = γ_k(0)/γ_k(η).
- c2 (Mittelwert, Rovelli–Speziale): q₂ = ⟨√(j(j+1))⟩_η / √(k(k+1)) bei γ = γ_k(0).
Vergleich mit cosh η, cosh 2η, e^{η} und 1/cosh η (für den Kehrwert).

## Hypothese und Kriterien
**H520:** (L) gilt allgemein, das heißt für jede Zählregel, oder wenigstens gibt ein Boost im Bestand der LQG-Kinematik γ′/γ = cosh(κη).
- **K1 (Teil a):** erfüllt, wenn Determinantenformel und Signatur (1, n − 1) bestätigt sind. Dann ist (L) für alle Paare zugleich auf der Frame-Linie des
  Bestands **unmöglich** (höchstens ein Paar), und K1 zählt **gegen** H520 in der Fassung „für jede Zählregel“.
- **K2 (Teil b):** Ein paarverträgliches Gesetz trägt, wenn es β im Fenster gibt. Erwartet: keines.
- **K3 (Teil c):** „Lorentz-Gesetz“, wenn q₁ oder q₂ (oder der Kehrwert) für **alle** drei k und **alle** sechs η um höchstens 1·10⁻³ relativ von
  cosh η oder von cosh 2η abweicht. „Teilweise“, wenn das für genau ein k gilt. Sonst nicht erfüllt.
- **Kontrolle:** γ_ABCK = ln 2/(π√3) und γ_DL = 0,2375330 auf 10⁻⁶; P_j summiert zu 1 auf 10⁻⁹; Abschneiden j ≤ k + 60 gegen k + 120 auf 10⁻⁸;
  bei η = 0 ist q₁ = q₂ = 1.

**Urteil, vorab festgelegt:**
- **trägt:** K3 „Lorentz-Gesetz“ erfüllt (dann gilt (L) relativ zu einem Ruhesystem für jede Zählregel mit einem Spin; a und b sagen, in welchem Sinn).
- **trägt teilweise:** K3 „teilweise“ oder ein Gesetz aus b im Fenster.
- **widerlegt:** K1 erfüllt, K2 und K3 nicht. Dann ist allgemein nur zeigbar: (1) die leere Aussage, (2) der Satz aus a, (3) die beiden Gesetze aus b als
  einzige verträgliche Formen. Die Gleichung γ_DL/γ_ABCK = cosh 2η_sym bleibt Setzung für ein Paar.
- **nur umbenannt:** wird ausdrücklich so genannt, falls ein Teil nur „jede Zahl ≥ 1 ist ein cosh“ wiederholt.

## Seed-Liste
Betroffen: Z1 (β_sym) und S2 (Zählregel). Der Test kann **keinen Eintrag senken**: Selbst bei „trägt“ blieben die beiden Zählregeln und ihre Zuordnung
zu Frames gesetzt; gestützt würde nur die Lesart „Verhältnis = Lorentz-Faktor“. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Folge, vorab festgelegt
Bei „widerlegt“ wird nicht nach weiteren Abbildungen gesucht, bis der Autor entscheidet. Kein Einfluss auf das Register v5.11.0. OP1 bleibt in jedem Fall offen.
Look-elsewhere für c: 2 Lesarten × 2 Varianten von ρ × 4 Vergleichsfunktionen; das Kriterium verlangt Gleichheit auf dem ganzen Gitter, ein Einzeltreffer zählt nicht.
