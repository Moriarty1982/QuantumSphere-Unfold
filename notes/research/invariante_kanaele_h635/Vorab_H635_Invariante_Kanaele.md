# Vorab-Notiz H635: Eine invariante Größe durch die Kanäle führen und die Spuren vergleichen

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Idee des Autors vom 22.12.2026 („eine eindeutig invariante Größe durch die
einzelnen Kanäle jagen, prüfen, wie sie sich auf dem Weg ändert, die Spuren aufzeichnen und vergleichen, wie die Spuren
zueinander liegen“), Anlass: nach H634 die Frage, wo das Modell exakt schließt.
Nummern: H635, k910 (gegen main 2183912 und offene PRs geprüft, keine offen), Runde voraussichtlich v5-r152.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung, Gegenprobe und Notizen
durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** teilweise. Nicht blind: Teil a (die Wirkung von J_B, C, Fluss von G und Schub auf das
Höhen-Wörterbuch steht in H582; K = 1/(3 w₀) in k852c; der HC-Schritt als Projektion auf die b_C-Achse in r70.2(c)). Blind: die
Trefferzahl und das Nullmodell in Teil b, die Zählung der Lagen in Teil c, die Zahlen der Lepton-Spur in Teil d.
Erwartung vor der Rechnung: die Brüche der Invarianz sind bei Bestandswinkeln von der Größe 0,1 bis 1 und treffen die kleinen
Reste (10⁻⁷ bis 10⁻²) nicht; Urteil voraussichtlich „nur umbenannt“.

**Angehaltener Strang:** Der Test berührt Z2 (Kern bei 45°, K = ⅔; Strang vom Autor angehalten) und φ (ruht). Der Autor hat den
Test mit seiner Nachricht vom 22.12.2026 selbst angestoßen. Der Test leitet weder Z2 noch φ her.

## Frage

Führt man eine Größe, die unter den Symmetrien des Modells exakt erhalten ist, Schritt für Schritt durch die Abbildungen
(Kanäle) des Modells: an welchem Schritt bricht die Erhaltung, um wie viel, und entspricht ein Bruch einem der bekannten Reste?
Wie liegen die Spuren verschiedener Startpunkte zueinander?

## Vorwissen geprüft

- H582 (k855): auf dem Kern V = span{e₀, e₈} wirken J_B = σ_x, C = σ_z, G_dial = −R8 als Drehung; auf dem Wörterbuch
  (b_C, b_S, b₃): J_B (b_C, −b_S, b₃), C (−b_C, b_S, b₃), e^{θG_dial} Drehung um die b₃-Achse um 2θ, Uhr-G = (3/2)·G_dial auf V.
  Alle erhalten b₃; der Schub ändert b₃ (R: 0 → tanh 2ε) und ist kein Element der Kern-Algebra (H583).
- k852c (H579): K = 1/(3 w₀), K = ⅔ ⇔ b_S = 0; der nicht selektive J_B-Schritt setzt b_S = 0 für jeden Eingang.
- Frame-Werkzeug-Matrix (`tools/framematrix/`, Erkundung): Transport von Größenarten längs Pfaden, Holonomie R → T direkt gegen
  über M: ±γ_L. H455: jeder zulässige Sektor-Transport erhält t. H134: mit der Gruppe vertauschende Abbildungen verschieben
  keine Spalten der Mischung.
- Ein Test, der eine Erhaltungsgröße durch alle Kanäle führt und die Spuren gegen die Reste hält, wurde nicht gefunden.
- Reste (Zielwerte für Teil b, mit Fundstelle): T1 = ⅔ − K(C allein) = 4,663·10⁻⁴ (H630); T2 = ⅔ − K(volle Matrix) =
  2,2·10⁻⁶ (H630); T3 = (x_S − x_A)/x_S = 0,04368 (H631); T4 = (β_sym − ½ ln 3)/β_sym = 1,811·10⁻⁴ (H491);
  T5 = 2/9 − δ* = 1,751·10⁻⁷ (H495); T6 = γ_W/6 − Z3 = 1,964·10⁻⁶ (H634). Genaue Werte aus den genannten Ausgaben übernehmen.

## Aufbau (gesetzt)

**Sonde.** Ein Kern-Zustand ρ auf V (2×2, hermitesch, Spur 1) mit Bloch-Vektor b = (b_C, b_S, b_y), wobei
b_C = Koeffizient von σ_x, b_S von σ_z, b_y von σ_y; die Höhe ist b₃ = |b_y| (Wörterbuch aus k855, `dic`).
**Verfolgte Größen.** I₁ = |b|² (Reinheit; die „eindeutig invariante“ Größe, erhalten unter jeder unitären Abbildung),
I₂ = b₃ (Höhe, erhalten unter der Kern-Algebra), I₃ = K = 2/(3(1 + b_S)) (Koide-Zahl des zirkulanten Kerns, k852c).
**Startpunkte.** Die vier Frames als ψ(χ) = (1, e^{iχ})/√2 mit χ = 0 (R), 2α (M), π/2 (P), π − 2α (T), tan α = β_sym; dazu ein
Kontrollzustand ohne Sonderlage (b = (0,36; 0,48; 0,80)).
**Kanäle (Alphabet).**
- J: J_B, ρ ↦ σ_x ρ σ_x.
- C: Zeitumkehr, ρ ↦ σ_z ρ σ_z.
- G(θ): Fluss des Uhr-Erzeugers, ρ ↦ U ρ U† mit U = `rot(3θ/2)` aus k855, für θ aus der Winkelliste
  Θ = {α, π/12, π/6, π/4, π/3, π/2, 2π/3, x_A, x_S} (x_A = 0,0395773407, x_S = 0,0413848167).
- Ψ: Kopien-Drehung ψ = −e^{(2π/3)G} auf V.
- H: nicht selektiver HC-Schritt, ρ ↦ ½(ρ + σ_x ρ σ_x).
- B: Schub mit Rapidität ε = artanh β_sym wie `boost_bild` in k855 (b_C, b_S durch cosh 2ε geteilt, b_y so, dass |b| bleibt,
  Vorzeichen von b_y bleibt; für |b| < 1 wird |b| gehalten). Gesetzte Maske r66.2(b)/H45, kein Operator der Kern-Algebra.
Die Monodromie der Wand Ad_d(π) wird nicht geführt: ihr Bild auf V hängt am Wörterbuch Kern ↔ Wand (D1 gegen DW, H575), das
im Bestand offen ist. Das ist eine Grenze des Tests.
**Spuren.** Alle Wörter der Länge 1 bis 3 über dem Alphabet (G(θ) zählt je θ als eigener Buchstabe, also 14 Buchstaben), von
jedem Startpunkt. Nach jedem Schritt werden b, I₁, I₂, I₃ aufgezeichnet.

## Frame und Versatz

Die Sonde lebt auf dem Kern-Dublett; die Frames sind Punkte der Kugel aus r70.1 in der Lesart „Kern auf dem Meridian der
Frames“ (k852c, gesetzt; Gegenlesart H296/H297 nicht geführt). Der Schub ist die einzige Abbildung, die Frames wechselt; J, C,
G, Ψ sind invariante Operationen im Sinn der Frame-Werkzeug-Matrix, H ist eine Messung (nicht umkehrbar). Teil d rechnet im
Materie-Frame in den Lepton-Sektoren.

## Kriterien

**a (Erhaltungstabelle, nicht blind).** Für jeden Kanal und jede der drei Größen exakt (sympy, allgemeiner Bloch-Vektor):
erhalten, erhalten nur auf einer Teilmenge (welche), oder gebrochen (Formel der Änderung). Erfüllt, wenn Python (sympy) und
Wolfram dieselbe Tabelle geben und sie H582/k852c reproduziert.

**b (Bruch gegen Rest, blind).** Für jede Spur von einem der vier Frame-Startpunkte und jeden Schritt, an dem sich eine Größe
ändert, werden gebildet: |ΔI₁|, |ΔI₂|, |ΔI₃| und |I₃ − ⅔|. Ein Treffer ist ein solcher Wert v > 0 mit |v/T_i − 1| ≤ 0,01 für
ein Ziel T₁…T₆. Gleiche Werte v (auf 10⁻¹² relativ) werden einmal gezählt. N_real = Zahl der Treffer. Nullmodell: 2000 Sätze
von sechs Zielwerten, log-gleichverteilt in [10⁻⁷; 10⁻¹] (Saat 635); p = Anteil der Sätze mit mindestens N_real Treffern
(bei N_real = 0 ist p = 1). Erfüllt, wenn N_real ≥ 1 und p ≤ 0,01. Die Winkel x_A und x_S stehen in Θ; ein Treffer, dessen
Wort x_A oder x_S enthält und T3 trifft, wird gesondert ausgewiesen und zählt nicht (eingebaute Kopplung, Lehre aus H616).

**c (Lage der Spuren, blind in der Zählung, ohne Erfüllungsschwelle).** Für jedes Wort die Lage der vier Frame-Spuren
zueinander: Paar (M, T) und Paar (R, P) je als „gleich“, „gespiegelt“ (b_C ↦ −b_C, b_S ↦ −b_S oder b_y ↦ −b_y) oder „anders“;
dazu die Wörter, nach denen alle vier Spuren im selben Punkt enden (gemeinsamer Schnittpunkt), und die Wörter, die einen
Frame auf einen anderen Frame abbilden. Bericht als Tabelle. Als Befund zählt nur, was nicht schon aus a folgt.

**d (Lepton-Spur, Zusatz ohne Kriterium).** Mit den Funktionen aus `k906_test_h631.py`/`k525_modell.py`: im Im-Sektor die
Paare (Phase, K) an den Stationen Baum (π/12, ⅔), Kern C des vollen Modells, volle Matrix M = C + P; im Re-Sektor Baum und die
Stellungen mit x_A, x_C, x_S. Bericht der Schrittvektoren (ΔPhase, ΔK) und ihres Verhältnisses.

**e (Bestand).** Erfüllt, wenn eine Bestandsstelle für den Kern-Zustand eine Reihenfolge der Kanäle vorschreibt (welches Wort
„der Weg“ ist), sodass ein Treffer aus b an einem vorgeschriebenen Wort hängt.

## Urteilsregel

- **trägt:** a, b und e erfüllt.
- **trägt teilweise:** a und b erfüllt, e nicht.
- **nur umbenannt:** a erfüllt, b nicht (die Spuren geben H582 und k852c in anderer Darstellung wieder).
- **widerlegt:** a nicht erfüllt (die Tabelle widerspricht dem Bestand).

## Seed-Liste

Könnte senken: nichts unmittelbar. Ein Treffer in b mit e wäre ein Hinweis auf eine Herleitung von Z3 (Versatz) oder Z2; die
Zahl der Einträge (6 Zahlen, 1 Bit, 8 Setzungen) ändert der Test allein nicht.

## Werkzeuge

Python (numpy, sympy) als Hauptrechnung `k910_test_h635.py` → `k910_out.txt`; Wolfram-Gegenprobe `k910b_gegenprobe.wl` →
`k910b_out.txt` für Teil a (exakt) und eine Stichprobe von 20 Spuren aus Teil b; Grafik der Spuren `k910_spuren.png`
(Spuren der vier Frames in der Ebene (b_C, b_y) und Verlauf von K je Schritt für ausgewählte Wörter). `vergleich.json` für
die QAM-Akte.
