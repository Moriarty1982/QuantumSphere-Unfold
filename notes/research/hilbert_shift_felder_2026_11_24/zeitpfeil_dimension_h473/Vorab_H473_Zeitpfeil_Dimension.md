# Vorab-Notiz H473: Sperrt die Zeit (Entropie) den Abstieg unter 3 + 1?

**Stand:** 05.12.2026, vor der Rechnung festgelegt. **Teilweise nicht blind:** Teil A (Zeitstrom, HC-Pfeil, Holonomie je Stufe) und die
Boltzmann-Entropie folgen aus Standard-Algebra (k253, H343) und stehen analytisch fest; die Erwartung für Teil B habe ich vorab auf Papier
überschlagen und unten aufgeschrieben. Blind sind die Reste in Teil B für die Stufen n = 3, 4 (Sedenionen) und der Gesamtbefund in Teil C.
Anlass: Frage des Autors vom 05.12.2026 (14:42 UTC): „was müsste man testen wenn man wissen will ob evtl. die zeit selbst (sprich enthropie)
dafür verantwortlich ist, dass unser universum nicht weiter kollabieren kann als drei dimensionen + zeit?“; Freigabe 14:47 UTC.
Nummern: H473, Skripte k703 (k703 Python, k703b Wolfram). H472/k702 vergibt der parallele Thread „Zählregel S2“.

## Vorwissen geprüft
- **k253** (`../README.md`): Turm A_n (Cayley–Dickson), Regel ψ̇ = uωψ. HS(0) = a = b, genau die zeitumkehrinvariante Teilfamilie
  („keine Zeit“); HS(1) Ellipse, Fläche = U(1)-Ladung, Drehsinn gesetzt (S⁰); HS(2) erste Holonomie (Berry −Ω/2), Chiralität (L ≠ R);
  HS(3) g₂/su(3); ab HS(4) schließt die Kreisbahn nicht mehr (Hurwitz). Lesart Stufe → Dimension: Im A_n = Raum, also HS(1) 1 + 1,
  HS(2) 3 + 1, HS(3) 7 + 1.
- **k246**: Holonomie braucht ≥ 3 Dimensionen. **k405/k407**: kein HS(−1); Abstieg = Fixteil von (a, b) ↦ (a, −b).
- **H128** (`kollaps_h128/`): „Kollaps“ dort als Albert-Algebra über dem Turm, keine Zeitfrage.
- **H324**: erster Stoß aus HS(0) exakt ½ : ½; Zeitrichtung und Hand getrennte Bits.
- **H343**: Strom j = c·z erhalten, ungerade unter C, null im reellen Feld; Pfeil = HC: E[z′²] − z² > 0, Entropie der Gewichte (1 ± z)/2
  fällt im Mittel in jedem Schritt; Kette endet bei |z| = 1. Der Pfeil braucht nur z ≠ 0.
- **H356**: Terme der glatten Zählregel = 2^(−k) = 1/dim A_k. **H359/S10**: Strom beim Spalten im Mittel erhalten, Gewichte (1 ± mz)/2.
- **S6**: c ≠ 0, Zeit = Fluss von c·G mit einer Einheit i. **H369**: (d − 1)/2 = 3/2 nur bei d = 4 (Kugel-Setzung, Teil von S2).
- Keine frühere Notiz fragt, ob die Zeitrichtung eine Untergrenze der Stufe setzt (Suche nach „Zeitpfeil“, „Entropie“, „Kollaps“,
  „Dimension“ unter `notes/research/`).

## Aufbau (k703)
Stufe n = 0 … 4, Algebra A_n (Dimension 2ⁿ, Produkt aus k253). Dynamik ψ'' = −ω²ψ, Referenz-Einheit u (Zeit-Einheit).
Rechnung in Python (numpy), exakte Gegenprobe in Wolfram (k703b) für n ≤ 3 und die Blockformel des Abstiegs.

**Teil A, Ort der Zeitrichtung je Stufe** (Indikatoren, je 0/1):
- A1 Zeitstrom: J_u = ⟨ψ′, L_u ψ⟩ erhalten und ungerade unter T (ψ′ ↦ −ψ′); Indikator: es gibt Zustände mit J ≠ 0 (|J| > 10⁻¹⁰).
- A2 HC-Pfeil (H343, S10): z = J/(ω·E), Kette mit Gewichten (1 ± mz)/2, m = 0,8440; Indikator: z ≠ 0 möglich und mittlere Änderung
  der Binärentropie h((1 + z)/2) < −10⁻¹⁰ für ein z.
- A3 Holonomie: A_n als ℂ-Raum über L_u (nur wo L_u² = −1 und L_u orthogonal, Rest < 10⁻¹⁰); Pancharatnam-Phase einer Schleife mit
  Raumwinkel Ω = π/2 in einer ℂP¹-Ebene; Indikator |γ| > 10⁻¹⁰.

**Teil B, Abstieg n → n − 1** (n = 1 … 4), u = e₁ (für n = 1 ist e₁ die neue Einheit selbst):
- Abstieg als Spaltung ψ = (a, b) ↦ Zweige a, b mit Gewichten ‖a‖², ‖b‖² (Energie-Norm). Zwei Identifikationen des b-Zweigs mit
  A_{n−1}: (I) b ↦ b, (II) b ↦ b̄.
- **S6a:** Schritt verboten, wenn nach dem Abstieg kein Zustand J ≠ 0 trägt (kein Fluss mit c ≠ 0).
- **S6b:** Schritt verboten, wenn keine Identifikation (I, II) den b-Block von L_u auf den Erzeuger +L_u von A_{n−1} abbildet
  (eine Zeit-Einheit für beide Zweige, gleiche Richtung); Rest = min über I, II von ‖Block − L_u^{(n−1)}‖.
- **S10:** Schritt verboten, wenn das gewichtete Mittel von z über die Zweige, gemessen mit L_u^{(n−1)}, für keine Identifikation das
  z vor dem Abstieg trifft (max-Rest über 2000 Zufallszustände > 10⁻¹⁰).
- **Entropie:** E_B = log₂ dim A_n (Zahl der Zustände, H356), E_H = h((1 + z)/2) (H343), E_D = h(w_a) (beim Abstieg erzeugte
  Unkenntnis über den Zweig). ΔE je Schritt (Mittel über Zufallszustände). Ein Entropie-Verbot zählt nur in der Richtung, die der Pfeil
  des Bestands vorgibt (H343: Entropie der Gewichte fällt längs der Zeit); beide Vorzeichen-Lesarten (fällt / steigt) werden berichtet.

**Teil C, Gegenprobe:** Für jedes Kriterium (S6a, S6b, S10, E_B, E_H, E_D in beiden Lesarten) die Menge der verbotenen Abstiege und,
durch Zeitumkehr des Schritts, der verbotenen Aufstiege.

## Hypothesen und Kriterien
- **K1 (Pfeil braucht Holonomie):** trägt, wenn A1 und A2 bei n = 1 verschwinden und ab n = 2 bestehen. Sonst ist „Pfeil braucht
  Holonomie“ eine neue Setzung.
- **K2 (Abstieg gesperrt):** ein Kriterium aus dem Bestand (S6a, S6b, S10 oder eine Entropie in der Pfeilrichtung des Bestands) sperrt
  den Schritt 2 → 1.
- **K3 (genau bei 3 + 1):** dasselbe Kriterium sperrt 3 → 2 und 4 → 3 nicht, und es sperrt die Aufstiege 1 → 2 und 2 → 3 nicht.
  Zusätzlich gesperrt sein darf 1 → 0.
- **Urteil:** trägt, wenn K1, K2 und K3 für ein Kriterium des Bestands gelten; trägt teilweise, wenn K2 und K3 nur mit einer neuen
  Setzung (etwa „Pfeil = Holonomie“) gelten; widerlegt sonst.
- **Kontrollen:** L_u² + 1 und Orthogonalität je Stufe (< 10⁻¹⁰ für Basis-Einheiten); Berry-Phase bei n = 2 gleich −Ω/2 (< 10⁻⁸);
  Erhaltung von J längs der exakten Lösung (< 10⁻¹⁰); Python und Wolfram gleich.

## Erwartung, vorab auf Papier (nicht blind)
- A1, A2 bestehen schon bei n = 1 (die HS(1)-Ladung ist der Strom; z = (a² − b²)/(a² + b²)), A3 erst ab n = 2. K1 also voraussichtlich
  nicht erfüllt.
- S6a sperrt nur 1 → 0. Blockformel (u, 0)(a, b) = (ua, bu): der b-Block ist R_u; in ℂ gleich L_u, ab ℍ nicht. (II) gibt −L_u
  (Zeit läuft im b-Zweig rückwärts). S6b sperrt dann voraussichtlich 3 → 2 und 4 → 3, nicht 2 → 1, also das Gegenteil von K3.
- E_B fällt bei jedem Abstieg um 1 Bit: in jeder Lesart gleichförmig über n, also kein Unterschied bei 3 + 1.

## Seed-Liste
Kein Eintrag der Liste heißt „3 + 1“. Bei „trägt“ würde die Teil-Setzung d = 4 in S2 (H369, Kugel-Setzung) einen Grund bekommen; die Zahl
der Einträge bliebe gleich (6 Zahlen, 1 Bit, 8 Setzungen). Bei „widerlegt“ bleibt sie gleich.

## Folge, vorab festgelegt
Trägt: Dimension 3 + 1 aus der Zeitrichtung, als Notiz zu S2 (d = 4) und als Kandidat für eine Runde. Trägt teilweise: die nötige
Setzung benennen. Widerlegt: festhalten, welche Stufe die Zeit tatsächlich auszeichnet. In keinem Fall wird das Register berührt.
