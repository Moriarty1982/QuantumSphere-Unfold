# Ergebnis H339 (k566): Eine vierte Generation passt nicht ins Modell, weder schwer noch extrem leicht

**Datum:** 2026-12-02. **Vorab:** `Vorab_H339_Vierte_Generation.md` (Commit 04dd9a8, vor der Rechnung). Anlass: Frage des Autors „was würde
passieren, wenn wir 4 Generationen zulassen würden?“ und Zusatz „sonst prüfe eine extrem leichte Form, es könnte sein, dass unsere drei
Generationen schon die 2., 3. und 4. sind“. Bezug: OP4.

**Urteil nach Vorab: widerlegt** (K1 bis K4 erfüllt). H339 „Das Modell lässt eine vierte Generation zu“ trifft nicht zu: nicht in der Algebra,
nicht als schwere, nicht als extrem leichte Generation. Übrig bleibt nur ein steriles Singulett ohne Ladungen, und das ist keine Generation.
**Teilweise nicht blind:** T2 und die Brannen-Periode standen vorab auf Papier. **Eine Papier-Erwartung war falsch** (siehe Befund 1):
Vorab stand, vier Felder schlössen bei Phasen im Abstand von Vielfachen von π/2. Die Rechnung zeigt: nur bei **gleichen** Phasen (mod π).
Die Folgerung für K1 (keine Lösung mit Kopienphasen) bleibt, sie wird sogar schärfer.

## Werkzeuge und Prüfungen
- `k566_test_h339.py` → `k566_out.txt` (Python, numpy/scipy; Wandprodukt und Prüfgleichung wie k512). Volles Gitter über vier Phasen
  (24⁴ Punkte je σ, Schritt 7,5°, mod 180°). Erster Lauf `k566_out_lauf1_abgebrochen.txt` brach nach T1 an einer fehlenden Variablen ab
  (T1 dort vollständig und gleich).
- `k566b_gegenprobe.wl` → `k566b_out.txt` (Wolfram Language, exakt, eigenes Cayley-Dickson-Produkt): Prüfgleichung symbolisch in den
  Phasen, Automorphismus-Defekt symbolisch in θ, Koide-Tripel exakt, Higgs-Faktor. Warnungen nur `Symbol::undefined2` (lokale Namen)
  und `Power::infy` im Grenzwert τ → 0 (Wert 4/3 dennoch ausgegeben). Alle gemeinsamen Zahlen stimmen mit Python überein.
- `k566c_nachtrag.py` → `k566c_out.txt` (nachträglich, nicht in der Vorab-Notiz): Koide-Kette nach oben.
- Qiskit und HDL-Vergleich nicht einschlägig. Literaturwerte aus dem Gedächtnis (Liste in der Vorab-Notiz), nicht frisch nachgeschlagen.

## Befund
1. **In der Algebra gibt es keinen Platz für ein viertes Generationsfeld (T1, K1).** Vier Felder auf dem Komplement der Strom-Geraden
   (e₁, e₂, e₄ und n₃ = (e₁e₂)e₄ = e₇) stellen so(4) nur dar, wenn **alle vier Phasen gleich sind** (mod 180°) und 6α ≡ 90° (mod 180°):
   im Gitter genau 6 Lösungen, α = 45°, 105°, 165° mit σ = +1 und α = 15°, 75°, 135° mit σ = −1; kein Gitterpunkt nahe einer Lösung sonst.
   Wolfram exakt: gleiche Phase α gibt Rest² = cos² 6α. Gleiche Phasen heißen aber: alle vier Felder in **einer** Kopie. Sobald drei Felder
   die Kopienphasen tragen (Abstand 120°, also 60° mod 180°), ist **Rest² = (35 + cos 12α)/36 ≥ 17/18, für jede vierte Phase** (Wolfram
   symbolisch; H295 T4 ist der Fall α = −15°). Keine der 6 Lösungen enthält drei Kopienphasen. Python bestätigt den kleinsten Rest über (δ, α₃, σ): Rest² = 0,944444 = 17/18.
   Kontrolle Lage (G) (Generationen auf der Geraden e₁, e₂, e₃): viertes Feld auf jeder der vier übrigen Richtungen, kleinster Rest 0,9747; auch dort keine Lösung.
   Die ℤ₄-Lage (Phasen α₀ + kπ/2) gibt Rest 1 mit λ = 0 für jedes α₀: Die vier Tripel-Bedingungen sind einzeln erfüllbar, verlangen aber
   Faktoren λ mit wechselndem Vorzeichen. Das widerlegt die Papier-Erwartung der Vorab-Notiz.
2. **Die Phasensymmetrie hat die Ordnung 3, nicht 4 (T2, K1).** Die Drehung der Richtungen um θ bei festem Kern ist genau bei θ = 0°, 120°,
   240° ein Automorphismus des Wandprodukts. Exakt: Der Defekt hat die Koeffizienten cos θ − cos 2θ und sin θ + sin 2θ, beide null nur dort.
   Das ist die Kubik Im z³ = 0 aus H138 als Symmetrie gelesen. Eine vierte Kopie und damit ein viertes Brannen-Glied gibt es nicht; auf HS(5)
   kommt wieder eine Dreierwahl dazu (9 = 3 × 3, H138), nie eine vierte.
3. **Unsere drei sind die ersten drei (T3, K3).** (a) Die Brannen-Form ist in k periodisch mit Periode 3: das Glied „k = −1“ unter dem Elektron
   ist k = 2, also τ. (b) Koide nach unten, exakt: Das Tripel (m₀, m_e, m_μ) mit K = ⅔ hat die Lösungen m₀ = 3,317 MeV und m₀ = 1776,97 MeV
   (das ist τ, Koide-Vorhersage aus H227). **Keine Lösung liegt unter m_e.** Für Neutrinos (m₀, ν₁, ν₂) mit den Wurzeln aus H227: m₀ = 5,43 meV
   oder 50,10 meV (= ν₃); **keine unter m₁ = 0,379 meV.** (c) Daten: Ein geladenes Lepton unter m_e gibt es nicht. Ein viertes leichtes
   aktives Neutrino stünde gegen N_ν = 2,9963 ± 0,0074 bei 136σ. Ein steriles Singulett ist erlaubt: voll thermalisiert N_eff ≈ 4,04 gegen
   2,99 ± 0,17 (6,2σ, ausgeschlossen), nicht thermalisiert ohne Beitrag; Σm_ν stiege höchstens um 0,379 meV auf 59,68 meV, unter 64,2 meV.
   Ein solches Singulett trägt keine Ladung und ist keine Generation.
4. **Schwer geht es weder im Modell noch in den Daten (T4, K2).** Eine sequentielle vierte Generation steigert die Higgs-Produktion über
   Gluonfusion um den Faktor 8,63 (A_{1/2}(t) = 1,3766, schwerer Grenzwert 4/3; Python und Wolfram gleich), gegen μ_ggF ≈ 1,0 ± 0,1; h → γγ
   fiele auf 0,20 des Standardwerts. Die erste CKM-Zeile lässt |V_ub'| ≈ 0,04 (2σ: < 0,055) zu. Im Modell läge die vierte Generation außerhalb der
   Kopienbahn (Befund 1, 2) und hätte keine Brannen-Phase. **Nachträglich (k566c):** Die Koide-Kette nach oben gibt (μ, τ, x) → x = 43,69 GeV
   und (ν₂, ν₃, x) → x = 1,66 eV. Ein geladenes Lepton bei 43,7 GeV läge unter m_Z/2 und ist durch LEP ausgeschlossen (> ≈ 100 GeV); ein
   aktives Neutrino bei 1,66 eV verletzt N_ν und Σm_ν.
5. **Register und H227 unverändert (T5, K4).** Die einzige verträgliche Variante, das sterile Singulett, ändert keine Zahl des Registers.

## Lesart
- Die Zahl drei sitzt im Modell an zwei Stellen, die zusammenhängen: in der Kubik der Kopien (Im z³ = 0, Drehsymmetrie der Ordnung 3) und in
  der Prüfgleichung der Generationsfelder. Ein viertes Feld lässt sich nur dazunehmen, wenn alle vier dieselbe Phase haben. Dann gäbe die
  Brannen-Form vier gleiche Massen (K = ¼) statt einer Hierarchie.
- Marcs Idee „unsere drei sind die 2., 3. und 4.“ scheitert an derselben Stelle: Die Familie hat in der Brannen-Form keinen Platz unter dem
  Elektron, und die Koide-Bedingung führt von (e, μ) nach unten nicht weiter, nur zurück zu τ oder auf 3,3 MeV.
- Zusammen mit H138 (drei Kopien), H141 (der Rest ist ein Quark-Satz ohne Leptonen) und H295 (17/18) ist die Antwort auf „vier Generationen?“
  jetzt von drei Seiten dieselbe.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** Automorphismen nur bei 0°, 120°, 240°; Rest² = cos² 6α bei gleichen Phasen; Rest² = (35 + cos 12α)/36 bei
  Kopienlage für jede vierte Phase; ℤ₄-Lage Rest 1; Koide-Tripel nach unten.
- **Gesetzt (wie im Bestand):** Prüfgleichung H269/H293 als Kriterium; Lage (N); Generation = Brannen-Glied einer Kopie; K = ⅔.
- **Nicht blind:** T2, Brannen-Periode, die Datengrenzen qualitativ.
- **Nachträglich:** Koide-Kette nach oben (k566c); dass die Lösungen genau die gleichen Phasen sind (Papier erwartete mod π/2).

## Grenzen
- Gitter in T1 mit Schritt 7,5°; die exakten Lösungen liegen auf dem Gitter (Wolfram bestätigt die Formeln für gleiche Phasen und für die
  Kopienlage symbolisch). Allgemeine vier freie Phasen sind nicht symbolisch gelöst.
- Nur Lage (N) aus H295 voll durchsucht; Lage (G) als Kontrolle mit Minimierung.
- Ein vektorartiges schweres Fermion (keine chirale Generation) ist nicht geprüft; es bräuchte eine Stelle im Bestand, die es nicht gibt.
- Literaturwerte aus dem Gedächtnis; die Schlüsse hängen an keiner Stelle knapp an ihnen (kleinster Abstand 6σ).

## Folge
OP4 bleibt offen (Grund für die Lage, SÂ). Register v5.8.0 und H227 unverändert. Keine Companion-Runde ohne Entscheidung des Autors.

## Nummern
Vergeben: H339, k566. Nächste frei: H340, k567 (vor Vergabe gegen `main` und offene Zweige prüfen).
