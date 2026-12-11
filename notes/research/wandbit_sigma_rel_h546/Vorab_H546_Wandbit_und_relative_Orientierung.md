# Vorab-Notiz H546: Legt das Wand-Bit H540 die relative Orientierung der Lepton-Sektoren (Teil von B4) fest?

**Stand:** 11.12.2026, vor der Rechnung festgelegt. **Überwiegend nicht blind:** Die Erwartung (Teil a) steht nach einer Überschlagsrechnung auf Papier
fest und wird unten genannt. Blind sind die Klassifikation über alle 16 Einbettungen aus H281 mal alle Umkehr-Operationen, die Trefferdichte und die
Kontrolle auf den Sedenionen. Anlass: Auftrag des Autors vom 11.12.2026 („dann mach die jetzt“) zu den zwei übrigen Kandidaten aus dem Abgleich
OP2 bis OP4. Nummern: H546, k815 (gegen `origin/main` geprüft, keine offenen PRs). Modell für Hypothese, Kriterium und Urteil: Claude Fable 5.2
(Cloud-Thread); Ausführung der Rechnung: kleines Modell und Wolfram (Modellwahl-Regel vom 02.12.2026).

## Frage
OP4 führt als letztes Bit der Seed-Liste B4: die Wahl t ∈ ℤ₃ samt „ein g für beide Sektoren“. Der zweite Teil ist die relative Orientierung
σ_rel = ε_R·ε_I der Kopienphasen von Re- und Im-Sektor (H461); σ_rel = −1 gäbe den exakten Partner mit sin δ_CP = +0,97989. Die Wandkette hat
ein eigenes Bit registriert: H540, den Drehsinn s der Wand (Klebungs-Orientierung; s = −1 ist die konjugierte Familie mit τ₀ ↦ −τ₀, β⁻ = 0,4587).
Geprüft wird: Ist das dasselbe Bit? Genauer: Gibt es ein Wörterbuch aus dem Bestand, unter dem s ↦ −s die Orientierung **eines** Sektors umkehrt
(σ_rel ↦ −σ_rel)? Dann würde „ein g“ aus H540 folgen und B4 schrumpfte auf t ∈ ℤ₃.

## Vorwissen geprüft
- **H540, k787, k788 (v5-r51, v5-r52):** Das Bit ist die Sektorfolge der Klebung auf dem Ring (geometrische Ringsektoren A, B aus H352, nicht die
  Lepton-Sektoren). Die konjugierte Familie erfüllt alle diskreten Identitäten; Träger des Bits ist die Phasengeschichte φ₋(f) = s·π·f auf B−.
  Kräuselung und Monodromie sind eine Familie Ad_d(θ), d = exp(−θi/2) (k787 P1). Kein Bezug zu Lepton-Sektoren oder δ_CP in diesen Runden.
- **H281 (k498):** 16 Einbettungen der Lepton-Sektoren in die Wandalgebra (Einheiten i Verdrehung, j Spiegel, k = ij). E1 „Sektoren = Seiten“
  (ψ = c_Im e₊ + c_Re e₋, Sektortausch S = Ad(k)); E2 „Im = Verdrehung, Re = Spiegel“ (ψ = c_Im + c_Re j, S = L_j; Familie des Bestands
  c_Im = i c_Re, ψ_φ = −e^{−2iφ}(i + j)). Keine Einbettung ist vom Bestand festgelegt.
- **H460, H461 (k690, k691), H434, H426:** σ_rel ist etikettfrei (Drehsinn-Vergleich an denselben Richtungen). W = ⟨V_Re, G V_Im⟩ hat |W| = 3/2 bei
  σ_rel = +1 und 0 bei −1. Der gemeinsame Spiegel beider Sektoren lässt |W| fest (W ↦ −W̄), der Spiegel eines Sektors allein gibt 0. Die gemeinsame
  Hand +G ist S6; „ein g“ ist Inhalt von B4, keine Folgerung.
- **H470 (v5-r27):** Zweig-Rolle von S11 und relative Orientierung in B4 sind verschiedene Größen (Muster eines früheren, gescheiterten Gleichsetzens).
- **k783:** Die Kopien liften einzeln, keine Kopienpaarung durch die Überlagerung.
- **Suche** nach „H540“, „Drehsinn“, „Klebung“ zusammen mit „σ_rel“, „B4“, „δ_CP“ in `notes/research/` und `wiki/`: kein Test dieser Gleichsetzung.
- **Gesamtbild:** berührt OP4 (Bit B4) und die Wandkette (OP1-Umfeld). **Zurückgestellte Ideen:** kein Auslöser trifft zu.

## Aufbau
Skript `k815_wandbit_sigma_rel.py` (Python, numpy/sympy), Ausgabe `k815_out.txt`; Gegenprobe `k815b_gegenprobe.wl` (Wolfram, exakt),
Ausgabe `k815b_out.txt`.

1. **Wandalgebra** wie k776/k498: reelle 2×2-Matrizen, j = σ_z, k = σ_x, i mit i² = −1, ij = k (Vorzeichen wie k498), e± = ½(1 ± j).
2. **Umkehr-Operationen (Kandidaten für s ↦ −s).** Verlangt ist, was k787 für die konjugierte Familie festhält: der Drehsinn der Verdrehung kehrt um
   (i ↦ −i), die Spiegelrichtung bleibt bis auf ihr Deck-Bild (j ↦ ±j). Feste Liste:
   F1 Ad(j) (i ↦ −i, k ↦ −k); F2 Ad(k) (i ↦ −i, j ↦ −j); F3 die Konjugation ψ ↦ ψ̄ (alle drei Einheiten wechseln, Anti-Automorphismus);
   F4 die Transposition (Anti-Automorphismus, i ↦ −i, j und k fest); F5 die skalare komplexe Konjugation der Amplituden in k788
   (U_s(f) = |B+⟩⟨B+| + e^{isπf}|B−⟩⟨B−|; lässt die reelle Wandalgebra fest). Kontrolle, keine Umkehr: Ad(i).
3. **Einbettungen.** Alle 16 aus k498 (Liste `EMB` übernommen), darunter E1 und E2. Für jede Einbettung und jedes F wird die induzierte Wirkung
   auf (c_Im, c_Re) ∈ ℂ² bestimmt und eingeordnet:
   (T) trivial; (G) gemeinsam antilinear (beide Sektoren konjugiert, bis auf Vorzeichen oder Phasen); (E) **einseitig** (genau ein Sektor konjugiert);
   (S) Sektortausch mit oder ohne Konjugation; (X) führt aus der Einbettung heraus.
4. **Wirkung auf σ_rel.** Mit Kopienphasen c_Im,k = c_Im·e^{iε_I·2πk/3}, c_Re,k = c_Re·e^{iε_R·2πk/3} (k = 0, 1, 2) und der sektorweisen
   Korrelation w = Σ_k c̄_Re,k·c_Im,k (|w| = 3|c_Re||c_Im| bei σ_rel = +1, 0 bei −1; 2×2-Bild von W aus H461): σ_rel vor und nach jedem F.
5. **Kontrolle auf den Sedenionen** (falls der Import der Felder aus k691 in vertretbarer Zeit gelingt, sonst entfällt sie mit Vermerk): |W| für
   die Bestandsfelder nach gemeinsamer und nach einseitiger Anwendung von C (Konjugation, diag(1⁸, −1⁸)) und J_B = L8·C. Erwartet nach H434:
   gemeinsam 3/2, einseitig 0.
6. **Nebenfrage (Bericht mit Kriterium c).** Auf dem Kern span{e₀, e₈} mit (i, j, k) = (L8, C, J_B): Die Kräuselung Ad_d(K·ℓ) ist dort der Fluss
   S(t) = exp(tG) mit t proportional zu ℓ. Geprüft wird, welcher Operation s ↦ −s dort entspricht: G ↦ −G bei festem Umlaufsinn oder ℓ ↦ −ℓ bei
   fester Hand.

Kontrollen V0 (Schranke 1e-12, sonst Abbruch): Relationen der Wandalgebra; S = Ad(k) in E1 und S = L_j in E2 wie k498; Familie (i + j)² = 0;
u² für u = c_Im + c_Re·j gleich c_Im² + |c_Re|² + 2 Re(c_Im)·c_Re·j.

## Frame und Versatz
- Werkzeug: Mischungswinkel (Matrixzeile `mischungswinkel`, Rechen-Frame R, Status belegt) für die Sektorseite; die Wandseite läuft in der
  Wandalgebra ohne Einheiten. Die Rechnung vergleicht nur diskrete Operationen untereinander; kein Messwert, keine Übersetzung nach M.
- δ_CP wird nicht neu gerechnet. Die Zuordnung σ_rel = −1 ↔ exakter Partner (sin δ_CP = +0,97989) wird aus H461 zitiert (Konvention k664).
- Die Lepton-Sektoren (Re, Im) und die Ringsektoren der Klebung (A, B aus H352) sind verschiedene Dinge; gleichgesetzt werden sie nur innerhalb
  einer benannten Einbettung aus H281. Zeitumkehr (z ↦ z̄) und Tachyon-Abbildung (z ↦ iz) werden nicht vermischt: alle F sind vom Typ Konjugation.

## Hypothesen und Kriterien
- **H546a (einseitige Wirkung; Erwartung: nein, nicht blind).** Überschlag: Jede Umkehr F1 bis F4 kehrt das eine i der Wandalgebra um, und beide
  Sektoren benutzen dasselbe i; die Wirkung ist deshalb in jeder Einbettung gemeinsam (G), ein Tausch (S) oder führt heraus (X), nie einseitig (E).
  Außerdem sieht u² in E2 nur die Phase von c_Im und nicht σ_rel (die Kopien 1 und 2 liegen für beide Orientierungen gleich weit von der Wand).
  **Erfüllt (Hypothese trägt)**, wenn für E1 oder E2 mindestens ein F die Klasse (E) hat. **Teilweise**, wenn (E) nur in anderen der 16 Einbettungen
  auftritt; dann wird die Trefferdichte (Anteil der Paare Einbettung × F mit Klasse (E)) berichtet und die Einbettung als neue Setzung benannt.
  **Nicht erfüllt**, wenn (E) für kein Paar auftritt.
- **H546b (σ_rel).** Für jedes Paar mit Klasse (G) oder (T) muss σ_rel unverändert bleiben, für (E) wechseln (Schritt 4). Abweichung davon macht
  die Einordnung ungültig und wird als Fehler der Klassifikation berichtet.
- **H546c (Nebenfrage, offen).** **Erfüllt**, wenn s ↦ −s auf dem Kern exakt G ↦ −G bei festem Umlaufsinn entspricht (gleichwertig: Umlaufsinn
  kehrt um bei fester Hand). Dann ist H540 die Orientierung des Rings relativ zur gemeinsamen Hand von G, also eine gemeinsame Größe beider Sektoren.
  Das wird als Befund berichtet und ändert nichts am Urteil zu OP4.
- **Urteilsregel.** **Trägt:** H546a erfüllt für eine Einbettung, die der Bestand selbst festlegt. **Trägt teilweise:** H546a erfüllt oder
  teilweise, die Einbettung bleibt aber benannte Setzung. **Widerlegt:** H546a nicht erfüllt; dann sind H540 und σ_rel verschiedene Bits und die
  Wandkette hat keinen Anschluss an B4.

## Folge
- **Seed-Liste:** Der Test könnte B4 verkleinern („ein g“ fiele, t ∈ ℤ₃ bliebe). Die Zahl der Einträge (6 Zahlen, 1 Bit, 8 Setzungen) kann dadurch
  nicht sinken, weil t in jedem Fall bleibt; bei „widerlegt“ bleibt alles gleich. Die Ergebnis-Notiz sagt, ob die Zahl gesunken, gleich oder gestiegen ist.
- Register v5.13.0 wird nicht berührt. OP4 bleibt in jedem Fall offen (φ und t sind nicht Gegenstand).
