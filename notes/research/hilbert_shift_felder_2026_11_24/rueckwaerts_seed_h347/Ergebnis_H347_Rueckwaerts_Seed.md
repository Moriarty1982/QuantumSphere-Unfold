# Ergebnis H347 (k574): Rückwärtsrechnung aus bekannten Größen und Liste des Seeds

Stand 02.12.2026. Anlass: Autor, 02.12.2026: „ist es legitim wenn wir für einen testlauf mal bekannte größen aus der physik einsetzen
und rückwärts rechnen? man muss den ganzen größen nur irgendwie beibringen, dass wir uns im materieframe befinden“ und „mach das mal,
evtl. wird man manche sachen nicht herleiten können, weil wir den urseed noch nicht gefunden haben“.
Vorab-Notiz: `Vorab_H347_Rueckwaerts_Seed.md` (Commit 146dd88, vor der Rechnung). Wörterbuch: Register-Modell k525 (ℂ-linear, wie H125).

**Urteil: trägt teilweise** (als Verträglichkeit, überwiegend nicht blind). Alles in dieser Notiz ist **rückwärts bestimmt / gesetzt**
und zählt nach der Vorhersage-Regel nicht als Herleitung. Register v5.9.0 und alle Vorhersagen bleiben unverändert.

## Antwort auf die Frage

Ja, das ist legitim, als Verträglichkeitsprüfung: Messwerte hinein, Setzungen heraus, und dann an Größen prüfen, die beim Rückrechnen
nicht benutzt wurden. Es ersetzt keine Herleitung und ändert keine Vorhersage. Der Materie-Frame steckt schon in den Formeln, mit denen
gerechnet wird (β_sym in m_W und Ω_m, Lesart der Massen); eine zusätzliche Übertragung per Maske braucht das volle Modell nicht (Teil C).

## Was gerechnet wurde

Benutzt (rückwärts): m_W; m_e, m_μ, m_τ; sin²θ₁₂, sin²θ₁₃; Δm²₃₁; δ_CP nur für das Zweig-Bit.
Nicht benutzt (Kontrolle): Ω_m; sin²θ₂₃; Δm²₂₁/Δm²₃₁; Vorzeichen von J_CKM.

### A Stetiger Seed

| Größe | rückwärts bestimmt | gesetzt im Register | Abstand |
|---|---|---|---|
| β_sym (aus m_W) | 0,5494290 ± 0,0001867 | 0,5494056 (Zählpostulat) | +0,13 σ (½ ln 3: +0,66 σ) |
| K (aus den drei Massen) | 0,66666446 ± 0,00000508 | ⅔ | −0,43 σ |
| φ (aus m_e/m_μ bei diesem K) | 0,0395746 ± 0,0000063 | 0,0395773 (bei K = ⅔) | Messzahl in beiden Fällen |
| λ (aus θ₁₂, θ₁₃) | 0,7083 ± 0,0561 | ⅔ (H261) | +0,74 σ |
| a₀ (aus θ₁₂, θ₁₃) | 28,33° ± 11,38° | 30° (H263) | −0,15 σ |

λ und a₀ sind mit +0,72 korreliert; gemeinsam χ² = 1,53 bei 2 Freiheitsgraden. Skala der Neutrinos aus Δm²₃₁: m = 0,379 / 8,808 /
50,11 meV, Summe 59,30 meV, normale Ordnung (wie H227).

### B Bits

Bei den gesetzten λ, a₀ hat die Register-Kombination χ² = 1,50 gegen (θ₁₂, θ₁₃); mit Kante +1 statt −1 ist es 1,02. Mit freien λ, a₀:

- **Ebene**: festgelegt. Ohne die Ebene lassen sich die zwei Winkel nicht zugleich treffen (bester Rest 2,48 σ, χ² ≥ 6,67).
- **s**: nicht festgelegt. s → −s ist dasselbe wie λ → −λ (gleichwertig a₀ → a₀ + 180°).
- **Kante**: nicht festgelegt. Die andere Kante ist dieselbe Lage a = −29,47° mit a₀ um x verschoben (28,33° ↔ 30,60°).
- **s_b**: nicht festgelegt durch die Winkel. s_b → −s_b zusammen mit a → 180° − a (a₀ = 149,40°) gibt dieselben drei Winkel mit
  δ = 258,5°: das ist der Spiegelzweig. (In der ersten Fassung der Gegenprobe stand a → −a; das trifft die Winkel nicht, siehe k574b.)
- **Zweig** (δ → −δ): gegen δ_CP = 212° +26/−41 liegt 101,5° bei −2,69 σ und 258,5° bei +1,79 σ (Gauß-Näherung der schiefen Fehler).
  Die Daten ziehen sin δ < 0 vor, wie H125 und H325 es setzen; entschieden ist es damit nicht.

Die Daten fragen also nach genau zwei diskreten Dingen: der Ebene und dem Zweig. Die übrigen Vorzeichen sind Schreibweisen von (λ, a).

### C Materie-Frame als Maske

Eine zusätzliche Maske D = exp(ε·W_l), W_l = diag(0, 0, −3), auf dem vollen Modell: rückwärts ε = +0,0019 ± 0,0016 (nur geladene
Leptonen) bzw. +0,0033 ± 0,0029 (beide Seiten). ε = 0 liegt bei 1,2 σ bzw. 1,1 σ; ε = artanh β_sym = 0,6175 ist ausgeschlossen
(χ² 215 043 bzw. 1 895). Das volle Modell steht schon im Materie-Frame; die Maske aus H45/H134 gehörte zum Baum ohne Störung und
darf nicht ein zweites Mal angewendet werden.

### D Kontrollgrößen

| Kontrolle | aus dem Seed | Messung | Abstand |
|---|---|---|---|
| Ω_m = β² | 0,30187 ± 0,00021 | 0,2975 ± 0,0086 | +0,51 σ |
| sin²θ₂₃ | 0,49401 ± 0,00041 | 0,470 +0,017/−0,014 | +1,41 σ |
| Δm²₂₁/Δm²₃₁ | 0,030840 | 0,030016 ± 0,000457 | +1,80 σ |
| Vorzeichen J_CKM | > 0 (Zweig-Bit mit S1) | > 0 | stimmt (Quote ½, hängt an S1) |

## Kriterien der Vorab-Notiz

- K1 (β, K, λ, a₀ je ≤ 2 σ von der Setzung): erfüllt, alle unter 1 σ.
- K2 (Register-Kombination hat das kleinste χ²): **nicht erfüllt**, Kante +1 liegt um 0,48 darunter (nicht signifikant, Schwelle war 4).
  Je Bit: Ebene festgelegt; s, s_b, Kante nicht festgelegt.
- K3 (Kontrollen ≤ 2 σ, Vorzeichen J_CKM): erfüllt.
- K4 (ε = 0 innerhalb 2 σ, artanh β_sym mindestens 3 σ entfernt): erfüllt.

Nach der Regel: „trägt“ verlangt das kleinste χ² für die Register-Kombination, das fehlt. „Widerlegt“ verlangt mehr als 3 σ oder
eine andere Kombination mit Δχ² ≥ 4, das liegt nicht vor. Die Regel für „trägt teilweise“ nannte nur Abstände zwischen 2 σ und 3 σ
und deckt diesen Fall nicht ab (Lücke der Vorab-Notiz). Ich führe das Ergebnis als **trägt teilweise**.

## Der Seed: was zusammen gesetzt sein muss

**Zahlen (7):** β_sym; K; φ; λ; a₀ (bzw. die Lage a); Skala der geladenen Leptonen; Skala der Neutrinos.
Davon haben vier einen Wert aus dem Bestand, der zur Rückrechnung passt (β_sym Zählpostulat, K = ⅔, λ = ⅔, a₀ = 30°); φ und die
zwei Skalen sind reine Messzahlen.

**Bits (3):** Ebene; Zweig (s_b zusammen mit der Spiegelung von a); Ordnung der Neutrinomassen.

**Setzungen ohne eigene Zahl:** Frame-Gleichberechtigung (Tausch J); Zählregel; Bäume π/6 und π/12 mit gemeinsamem Versatz (H273);
Lage „keine Gerade“ ⇔ SÂ (H295); Hand von G = Hand von D_θ (H345); c ≠ 0 und „Fluss von G = Zeit“ (H343); positive Frequenz;
ℂ-lineares Wörterbuch; S1 (H125); Gewichte des HC.

Ein „Urseed“ müsste diese Liste liefern. Die Rückrechnung zeigt, dass die Liste in sich verträglich ist und dass die Daten keinen
Wert der vier Bestands-Zahlen verschieben; sie zeigt nicht, woher die Liste kommt.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (Rechnung):** die Gleichwertigkeiten der Bits (s ⇔ Vorzeichen von λ, Kante ⇔ Verschiebung von a₀ um x, s_b mit
  a → 180° − a ⇔ Spiegelzweig); nur die Ebene ist ein Bit, das die zwei Winkel entscheiden; das volle Modell braucht keine Maske.
- **Gesetzt / rückwärts bestimmt:** alle Zahlen in Teil A; der Seed selbst.
- **Nicht blind:** K1 und die Kontrollen Ω_m und sin²θ₂₃ (bekannt aus Register und H323); der Überschlag für Δm²₂₁/Δm²₃₁ (+1,8 σ)
  entstand beim Aufsetzen des Skripts nach der Vorab-Notiz, vor dem Lauf. Blind waren die Bit-Tabelle, die Maske und die Fehler von λ, a₀.
- **Nachträglich:** die genaue Form der Spiegelung (a → 180° − a) nach der Gegenprobe; die Lücke in der Urteilsregel.

## Prüfungen und Grenzen

Python k574 (ein Lauf, keine Fehler) über das Modell k525; Gegenprobe k574b in Wolfram Language mit eigener Mischungsrechnung:
Registerpunkt, β, K, φ, λ, a₀, sin²θ₂₃, beide χ², Ω_m und das Massenverhältnis stimmen überein. Die Gegenprobe brauchte vier
Fassungen (Zeitgrenze, falscher Startwert für φ, falsche Spiegel-Vorschrift); alles steht in `k574b_out.txt`. Nicht gegengerechnet:
Fehlerfortpflanzung, die 16 Kombinationen einzeln, Teil C. Qiskit ist für diese Aufgabe nicht geeignet (keine Schaltung).
Grenzen: Quarks fehlen (vier freie Kopplungen, H192–H204); δ_CP mit schiefen Fehlern nur genähert; Messwerte aus dem Bestand des Repos.

## Bilanz der Setzungen

Keine Setzung fällt, keine kommt dazu. Neu ist die Zählung: 7 Zahlen, 3 Bits und die strukturellen Setzungen oben. Von den
bisher einzeln geführten Vorzeichen s, s_b, Kante bleibt als echte Wahl nur das Zweig-Bit.

## Weggabel beim Autor

1. Die Liste als Maßstab nehmen: künftige Tests daran messen, ob sie die Zahl der Seed-Einträge senken (Empfehlung).
2. Dieselbe Rückrechnung für die Quarks (Kopplungen aus H192–H204 rückwärts, CKM als Kontrolle).
3. Liste als Abschnitt in die nächste Companion-Runde (v5-r06).
