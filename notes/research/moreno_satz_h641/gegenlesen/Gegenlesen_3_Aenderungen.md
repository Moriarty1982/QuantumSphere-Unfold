# Gegenlesen 3: Wortlaut-Änderungen in `beweis_v5_r158.tex` (3015f47 → ce8c316)

Leser: eine Modell-Instanz (Claude Opus 5.6), kein Mensch. Geprüft sind nur die geänderten Stellen mit dem Beweis darum herum, nicht der
ganze Beweis neu. Gelesen: der Diff, der Beweistext, die Berichte 1 und 2, dazu Lemma v5-r155.3, F1/F2 und der Abschnitt „Alternative
elements“ von v5-r157 im Companion.

**Ergebnis: kein Fehler, keine Lücke. Alle Änderungen sind richtig. Keine Aussage und kein Schluss des Beweises hat sich geändert;
geändert sind Wortlaut, Verweise und Zwischenbegründungen.**

## Je Stelle

1. **„What is used“: in Ordnung.** „For (A) and (B)“ stimmt: Im Beweis der beiden Teile kommen nur die Verdopplungsformel, Lemma v5-r155.3
   (selbst ohne F1/F2 bewiesen), die Lemmata 4 bis 8 und lineare Algebra vor. Der Satz zu Corollary v5-r158.9 stimmt: F1
   (𝕆 = A₃ ist alternativ) wird im Induktionsanfang j = 3 von v5-r157.2 (5) gebraucht, und das Korollar sagt das selbst. Die frühere
   Fassung galt ohne Einschränkung für den ganzen Abschnitt und war dafür zu weit; die neue ist enger und richtig (siehe Kleinigkeit 1).
2. **Überschrift „(A) is Moreno's Theorem 3.3“: in Ordnung.** (A) deckt sich mit dem Zitat in v5-r157 (imaginäre a, b, j ≥ 3, beide
   Richtungen). (B) ist dort ein Schritt in Morenos Beweis. Aussagen (A), (B) unverändert. Morenos Arbeit habe ich nicht eingesehen.
3. **Lemma 5(b): in Ordnung.** Mit (a) sind alle drei Assoziatoren null, auf derselben Stufe k. Trilinear entwickelt:
   0 = (x+z,y,x+z) = (x,y,x) + (x,y,z) + (z,y,x) + (z,y,z) = (x,y,z) + (z,y,x), also (x,y,z) = −(z,y,x). Derselbe Schluss wie vorher,
   nur ausgeschrieben. Kein Zirkel: im Induktionsschritt von (a) wird (b) nur für A_k benutzt.
4. **Lemma 8, `\bar c\,a` (zwei Vorkommen): in Ordnung.** Nur Abstand. Nachgerechnet: konj(ac − d̄b) = c̄ā − b̄d = −c̄a + bd, da a, b rein;
   der Term −b(c̄a) in der zweiten Komponente stimmt, ebenso die Formel für X(X(c,d)).
5. **(B), Reduktion, „Lemma v5-r158.5(a),(b)“: in Ordnung.** (a) gibt S_{v,v}(x) = (v,x,v) = 0, (b) gibt S_{w,v} = −S_{v,w}.
6. **(B), „then b′ ∈ D, as b is pure and b′ ⟂ u“: in Ordnung.** b′ = b − qu mit q = ⟨b,u⟩ und |u| = 1 gibt ⟨b′,u⟩ = q − q = 0;
   b und u sind rein, also ⟨b′,1⟩ = 0. Damit b′ ∈ {1,u}^⊥ = D. Vorher war b′ ∈ D nur mitbehauptet, jetzt ist es begründet.
7. **(B), „(ax)u = −u(ax) (Lemma v5-r158.7(e))“: in Ordnung.** 7(e) mit w = ax verlangt ax ∈ D. Das steht unmittelbar davor: ax rein, weil
   a, x rein und x ⟂ a (4(c)); ⟨ax,u⟩ = ⟨x,āu⟩ = −⟨x,ã⟩ = 0. Die Reihenfolge ist richtig, kein Zirkel. Auch der folgende Gebrauch von 7(e) mit
   (a,x) ist zulässig (a, x ∈ D).
8. **(B), Schluss, „so ⟨a(ax),ax⟩ = 0“: in Ordnung.** L_a schief (a rein, 4(b)) gibt ⟨L_a y,y⟩ = 0 für y = ax. Aus s·a(ax) = q·ax folgt
   0 = q|ax|². Die Fälle q ≠ 0 und q = 0 sind unverändert.
9. **Zeilenumbrüche** um die Stellen 6 und 8: ohne Wirkung auf den Text.

## LaTeX

Klammern `{}`, `\(…\)`, `\[…\]`, `\big(…\big)` und Umgebungen sind in der ganzen Datei ausgeglichen. Probeübersetzung (article mit
amsmath, amssymb) ohne Fehler; undefiniert sind dort nur die zwei `\ref` auf Abschnitte des Companion (v5-r155, v5-r157), wie bei einem
Fragment zu erwarten. Den ganzen Companion habe ich nicht übersetzt.

## Kontrollrechnung (ersetzt keinen Schritt)

Eigene Python-Implementierung, ganzzahlig, Saat 1583, k = 1 bis 6, je 40 zufällige Sätze (Skript nicht abgelegt): Stellen 3, 4, 6, 7, 8 und
X(X(c,d)) ohne Abweichung; „ax ∈ D und (ax)u = −u(ax)“ für x ∈ H^⊥ bei k = 3 bis 6 ebenso.

## Nicht eingearbeitete Kleinigkeiten aus den Berichten

- **Bericht 1, Nr. 3, zweiter Teil:** kein Verweis auf 4(c) bei aa = −1 (Abschnitt „The space H“). Unschädlich: a ist rein mit |a| = 1; bei uu = −1 steht die
  gleiche Begründung schon da.
- **Bericht 1, Nr. 4, teilweise:** `\bar c\,a` ist nur in Lemma 8 geändert. `\bar ae`, `\bar xz`, `\bar bf`, `\bar ay` (Lemma 4) und
  `\bar au`, `\bar aa` (Beweis von (B)) stehen noch. Unschädlich: `\bar` wirkt in LaTeX nur auf den ersten Buchstaben, und Konjugierte von
  Produkten stehen durchgehend mit `\overline`.
- **Bericht 1, Nr. 5** (Lemma 7 für k = 1 ist leer): laut Bericht kein Problem, keine Änderung nötig.
- **Bericht 1, Nr. 6** (F1 auch im Korollar ersetzbar): freiwillig, nicht umgesetzt. Unschädlich, weil der Text F1 dort offen nennt.
- **Bericht 2:** alle vier Kleinigkeiten sind eingearbeitet.

## FEHLER

Keine.

## LÜCKEN

Keine.

## KLEINIGKEITEN

1. „What is used“ nennt für Corollary v5-r158.9 nur F1. Das Korollar stützt sich außerdem auf den übrigen Beweis von v5-r157.2 (5) mit
   dessen Hilfsmitteln. Falsch ist der Satz nicht („still uses F1“, nicht „only“), und das Korollar nennt diesen Beweis ausdrücklich.
   Keine Änderung nötig.
2. Uneinheitliche Schreibweise `\bar c\,a` gegen `\bar ae` (siehe oben), nur Satzbild.

## Nicht geprüft

Morenos Originalarbeit, die unveränderten Teile des Beweises als Ganzes, die Skripte k916, die Ergebnis-Notiz und keine formale Prüfung (Lean).
