# H421 · Wählt der Bestand das Dreierprodukt, das am Baum π/12 den Kernwinkel 45° trägt? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc, 04.12.2026, „weiter“ auf die Weggabel nach H420 (Empfehlung 1: Beobachtung (i)
aus H420 als eigenen Test). Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H421,
k651 (gegen `origin/main` und alle offenen Zweige geprüft).

## Ausgangslage (H420)
- R₄ = span{n₃, n₃e₈}, n₃ = (n₀n₁)n₂. Genau die 12 Dreierprodukte und 6 Assoziatoren der Felder U_k = u(2πk/3 − δ, n_k) liegen in R₄, alle
  mit Betrag 1 und Phase a − δ. Dabei ist a ∈ {0°, 60°, …, 300°} je Wort fest, in allen 1344 (N)-Fällen.
- Nachträglich (H420 (i)): Die Phase 45° wird am Baum δ = 15° von den Wörtern mit a = 60° erreicht, also (U₁U₀)U₂, U₂(U₀U₁) und A[U₁,U₂,U₀].
- Z2 (K = ⅔) ⇔ Kernwinkel 45° (H379, H380, H392). S3 enthält den Im-Baum π/12. H293 kennt schon die Menge δ = π/12 + nπ/6
  (Rest² = cos² 6δ, die Prüfgleichung ist genau dort darstellbar).
- Die Generationen sind eine τ-Bahn: U_k = τ^k U₀, τ = ψ∘g ist ein Automorphismus der Ordnung 3 (H300). Lage × δ-Vorzeichen gemeinsam ist
  Konjugation (H419).

## Vorab-Analyse (nicht blind, offen gesagt)
Die Phasen der Einzelwörter sind aus `k650_out.txt` bekannt. Daraus folgt schon auf Papier:
- Nimmt man die Phase als Gerade (mod 180°, W ~ −W), tragen am Baum 15° die Wörter mit a ∈ {60°, 240°} den Winkel 45°. Dazu gehört auch das
  Definitionswort (U₀U₁)U₂ mit a = 240° (Phase 225°).
- τ ist ein Automorphismus. Es führt daher (U₀U₁)U₂ in (U₁U₂)U₀ über (a von 240° auf 0°). Erwartet: τ bildet R₄ auf sich ab und dreht dort
  um 120°. Dann ist kein von null verschiedenes Dreierprodukt τ-fest, und jede Summe über eine τ-Bahn verschwindet.
- Die Bedingung „Gerade bei 45°“ (mod 90° für Einzelwörter mit 60°-Gitter) verschiebt sich unter τ um 120° ≡ 30° (mod 90°). Die Vereinigung
  über die Bahn ist δ ≡ 15° (mod 30°), also genau die Menge aus H293.
- Erwartetes Urteil daher: trägt teilweise (Umbenennung von H293 bzw. Wahl einer Generation) oder widerlegt. Die Rechnung prüft die Erwartung
  und die Punkte, die auf Papier offen sind: Wirkung von τ und der Konjugation auf R₄ und Transport in den Kern.

## Hypothese
Eine Regel, die schon im Bestand steht, wählt ein Dreierprodukt (oder eine Bildung daraus) in R₄. Dieses ist von null verschieden und trägt
genau am Im-Baum δ = π/12 die Gerade 45°. Eine Abbildung aus dem Bestand bringt diese Gerade auf den Kernwinkel 45° (K = ⅔). Dann wären der
Im-Baum aus S3 und Z2 eine Aussage.

## Regeln aus dem Bestand (vor der Auswertung gelistet, keine weiteren nachträglich)
- R1 Definitionswort (U₀U₁)U₂ (gleiche Klammerung wie n₃ := (n₀n₁)n₂, H418).
- R2 Assoziator in Bahnreihenfolge A[U₀,U₁,U₂] (H420).
- R3 τ-feste Anteile und τ-Bahnsummen jedes Wortes (H300).
- R4 Symmetrisierung und Antisymmetrisierung über alle 6 Reihenfolgen (S₃ auf den Kopien, H241), je für links-, rechtsgeklammert und Assoziator.
- R5 Fester Startpunkt der Bahn: U₀ ist das Feld mit Phase −δ (H293). Gefragt ist, ob der Bestand diese Generation auszeichnet
  (Fundstelle), oder ob die Nummerierung Konvention ist.
- R6 Transport in den Kern über das Wandprodukt L(n₃) und alternativ R(n₃). Gefragt ist der Kernwinkel des Bildes und ob cos² = ½ (K = ⅔).

## Tests
Rahmen: Felder, Wandprodukt und R₄-Projektion aus `k650_vierter_bereich_h420.py`, τ aus `k517_test_h300.py`. Alle 1344 (N)-Fälle,
Kontrolle (G).
- **T1 Symmetrien auf R₄:** Bildet τ R₄ auf sich ab? Mit welcher Drehung? Gilt das in allen Fällen? Dasselbe für die Konjugation (gemeinsamer
  Flip aus H419), für die Umkehr k → −k und für das Vorzeichen von e₈. Zusätzlich die Uhr exp(tG), zur Kontrolle.
- **T2 Regeln R1–R5:** Für jede Regel die Bildung, ihren Betrag und ihre Geradenphase als Funktion von δ. Ausgewertet wird, für welche δ die
  Gerade bei 45° liegt (mod 90°), am Im-Baum π/12 und am Re-Baum π/6.
- **T3 Vereinigung über die Bahn:** Menge der δ mit „irgendein Wort der τ-Bahn auf 45°“. Vergleich mit der H293-Menge cos 6δ = 0.
- **T4 Transport R6:** Kernwinkel von n₃·W und W·n₃ für W aus R1, R2 und das Wort mit a = 60°, bei π/12 und π/12 − φ, sowie K-Wert bzw. cos².
- **Gegenprobe Wolfram:** τ auf R₄ (Drehwinkel) und R1/R2 symbolisch in δ für einen (N)-Fall.

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **trägt:** Eine Bildung aus R1–R6 erfüllt alle folgenden Bedingungen:
  - Sie ist unter den Bestandssymmetrien aus T1 fest, oder ihre Wahl ist mit Fundstelle im Bestand festgelegt, ohne S3 oder Z2 zu benutzen.
  - Sie ist von null verschieden.
  - Sie trägt am Im-Baum π/12 die Gerade 45° (nicht aber am Re-Baum).
  - Sie geht über R6 auf den Kernwinkel 45° (cos² = ½).

  Dann folgt der Im-Baum aus Z2 oder umgekehrt, und die Seed-Liste sinkt um 1.
- **trägt teilweise:** Einer der folgenden Fälle liegt vor:
  - Die 45°-Gerade am Baum gibt es nur für eine Wahl (Wort, Reihenfolge, Startgeneration, L oder R), die der Bestand nicht trifft, oder die
    nur eine bestehende Setzung umbenennt.
  - Die symmetriefeste Fassung (T3) gibt nur die schon bekannte H293-Menge wieder.

  Netto 0.
- **widerlegt:** Alle symmetriefesten Bildungen verschwinden, und keine im Bestand festgelegte Wahl trägt 45° am Baum. Netto 0.

## Welcher Eintrag könnte sinken
Z2 (Kernwinkel 45°) oder der Im-Baumwert in S3.

## Vorwissen geprüft
H420 (Inhalt von R₄, Phasenregel a − δ, Beobachtung (i)), H418 (n₃), H419 (Konjugation), H300 (τ-Bahn), H293/H295 (Menge π/12 + nπ/6,
Kernphase 3δ in (G)), H241 (S₃ auf Kopien), H290/H291 (nur geschlossene Phasensummen messbar), H379/H380/H392 (Kernwinkel 45° ⇔ K = ⅔).

## Werkzeuge
Python `k651_bruecke_h421.py` → `k651_out.txt`; Wolfram `k651b_gegenprobe.wl` → `k651b_out.txt`. Qiskit ungeeignet: keine Schaltung, nur
exakte Algebra.
