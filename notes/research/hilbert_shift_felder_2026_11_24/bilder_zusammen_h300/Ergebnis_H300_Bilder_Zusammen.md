# Ergebnis H300 (k517): Die zwei Bilder der Generationen zusammenführen (H293 und H247)

Datum: 30.11.2026. Vorab-Notiz: `Vorab_H300_Bilder_Zusammen.md` (Commit c78bb07, vor der Rechnung, mit Bilanz vorab). Für OP4.
Register v5.7.0 unverändert.

## Urteil
**Trägt teilweise.** Die zwei Bilder sind dasselbe Objekt (T1, T2 exakt), aber die Zusammenführung wählt keine Lage aus (T5).
Der Umlauf-Strom erzeugt die Verschiebung nicht (T3 widerlegt), und der Kandidat „Re-Sektor auf der Strom-Geraden“ besteht die
Prüfgleichung nicht (T6).

## Befunde
**T1 (nicht blind, exakt): eine Bahn.**
- ψ = Multiplikation der Richtungen mit e^{2πi/3} bei festem Kern ist ein Automorphismus von 𝕊 (Phasen π/3, π/2, π sind es nicht).
- g mit g n_k = n_{k+1}: In (N) eindeutig, e₁ → e₂ → e₄ → e₁, dazu e₃ → e₆ → −e₅ → e₃ (bis auf Vorzeichen die Strom-Gerade), e₇ fest.
  Eigenwerte auf Im 𝕆: 1 dreifach, ω und ω̄ je zweifach. In (G) gibt es zwei Klassen: eine einzelne Lösung mit festem Raum der
  Dimension 1 (Eigenwerte 1 einfach, ω und ω̄ je dreifach) und eine Schar mit Dimension 3.
- τ = ψ∘g ist ein Automorphismus der Ordnung 3, und **U_k = τ^k U₀** (symbolisch in δ). Die drei Felder aus H293 sind die Bahn eines
  Feldes. Das Bild aus H247 ist dieselbe Bahn mit g = 1 (eine Richtung, τ = ψ).

**T2: Massen als Spektrum.** Der Operator C(1, d) = 1 + (1/√2)(e^{Id} g + (e^{Id} g)⁻¹), I = −2G auf den Richtungen, lässt den Spann der
drei Richtungen fest und hat dort genau das Spektrum des Zirkulanten des Modells, 1 + √2·cos(d + 2πk/3) (charakteristisches Polynom
symbolisch gleich; jeder Wert doppelt, weil reell gezählt). Bei d = δ* + 2π/3 ist e^{Id}g = e^{Iδ*}·τ, also
**C = 1 + (1/√2)(e^{Iδ*}τ + (e^{Iδ*}τ)⁻¹)**: der Massen-Operator ist aus demselben τ gebaut, das die Felder erzeugt. Verhältnisse
0,016958 und 0,243844 (gemessen 0,016958 und 0,243847).
- Das Elektron sitzt auf der g-festen Richtung (n₀ + n₁ + n₂)/√3 („Elektron auf dem T-Eigenwert 1“, H174).
- Die Verschiebung T des Modells ist D·S·D⁻¹ mit D = diag(1, −1, 1): eine Vorzeichen-Konvention der Ortsbasis.
- Unter allen Vorzeichen-Automorphismen bleibt das Spektrum gleich; die gemeinsame Parität vertauscht mit C. So gelesen brauchen die
  Massen die zwei relativen Vorzeichen aus H299 nicht mehr von außen (die Bahn legt sie fest). Es bleibt eines: ob d oder d + π, also
  Spektrum oder Spiegelbild. In H247 legt das Startfeld 1 + u₀ es fest (auf dem Papier, nicht gerechnet).

**T3 (blind): widerlegt.** L(J), R(J) und ad J haben für den Umlauf-Strom J = Y₀₁ + Y₁₂ + Y₂₀ (|J|² = 3, τJ = J) die Frequenzen
0, 1, √2 (bzw. 0, 2, 2√2). Der kleinste Abstand von exp(tA)U_k zu einer Verschiebung ist 0,74 in (N) und 0,60 in (G) (Felder der
Norm 1), auch mit freier Phase 0,69 bzw. 0,55. Die Felder verlassen den Spann der drei Richtungen (Anteil 0,47). Der Umlauf erzeugt
die ℤ₃ der Generationen nicht.

**T4 (blind): Spektrum auf allen 14 Richtungen** (exakt in Wolfram C): In (N) l₀ sechsfach, l₁ und l₂ je vierfach
(l_k = 1 + √2cos(d + 2πk/3)). Komplex gezählt: der leichteste Wert dreimal, die anderen je zweimal. Der g-feste Raum ist
span{e₁ + e₂ + e₄, e₃ − e₅ + e₆, e₇}: Summe der Feld-Richtungen, Summe der Strom-Richtungen, vierte Richtung. Neben dem
Generations-Tripel trägt die Strom-Gerade ein zweites Tripel mit **derselben** Phase und e₇ einen Einzelzustand beim leichtesten Wert.
In (G): Klasse mit festem Raum 1 gibt 2/6/6, die Schar 6/4/4.

**T5 (blind): keine Auswahl.** In beiden Lagen ist die Bahn mit der Prüfgleichung verträglich, σ = +1 in (N) und −1 in (G) wie in H293
(auch mit g⁻¹ statt g). τ-fester Raum in 𝕊 je Dimension 6, τF = F, τJ = J in beiden. Einziger Unterschied ist F·J (0 gegen 3), das ist
H298. Die Zusammenführung steckt die Lage in die Wahl von g, sie liefert sie nicht.

**T6: Kandidat „Im ohne Gerade, Re auf der Geraden“.** Die Ströme der Im-Felder in (N) sind selbst eine τ-Bahn auf einer Geraden
(|φ₃| = 1), mit Phase 2δ; ihre Ströme liegen wieder in ihrem Spann (Phase 4δ + π/6). Die Prüfgleichung hat für dieses Tripel keine
Lösung: Rest 1,000 am Baum, 0,889 = |cos 12φ| am Registerpunkt. Das passt zur Formel Rest² = cos² 6δ′ aus H293 mit δ′ = 2δ: Am Baum
steht das Strom-Tripel bei π/6, genau am Maximum des Rests. Zusammen mit H299 T6 (x_ν = 2φ, R bei −15σ) trägt der Kandidat nicht.

## Lesart
- „Kopie“ (H247) und „Richtung“ (H293) sind zwei Faktoren einer ℤ₃: ψ dreht die Phase, g die Richtung. Die Massen sehen nur ψ
  (Spektrum), die Ströme nur g (Kommutatoren brauchen verschiedene Richtungen, H264). Das erklärt, warum beide Bilder nebeneinander
  benutzt werden konnten.
- Die Lage ist die Frage, welches g zur Phase ψ gehört. Darüber sagt die Bahn nichts.
- Nachträglich: Der Operator C hat auf ℂ⁷ mehr Zustände als drei. Ob das zweite Tripel (Strom-Gerade) und der Einzelzustand (e₇) etwas
  bedeuten, ist offen; mit derselben Phase sind sie nicht der Re-Sektor.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** ψ, g, τ als Automorphismen; U_k = τ^k U₀; Spektrum von C auf dem Spann und auf ℂ⁷ in (N);
  P vertauscht mit C; |J|² = 3, τJ = J; Strom-Tripel als τ-Bahn mit Phase 2δ.
- **Numerisch:** Klassen von g in (G) (Suche, 159 Lösungen aus 300 Starts); T3; T5; Reste in T6; Frequenzen von L(J) (Wolfram
  numerisch gerundet, Python gleich).
- **Gesetzt (unverändert):** Lage (SÂ); Ströme = Kommutatoren; Prüfgleichung; Massen-Lesart mit ρ = 1 und Betrag der Eigenwerte.
  **Neu benannt:** „die Generationen sind eine τ-Bahn“ (ersetzt „drei Felder mit Phasen 2πk/3 − δ auf drei Richtungen“; gleichwertig,
  keine neue Annahme).
- **Nicht blind:** T1, Form von T2. **Blind:** T3, T4, T5, die Zahlen in T6.
- **Nachträglich:** Lesart „zwei Faktoren einer ℤ₃“; Zustände neben dem Tripel.

## Kontrollen und Abweichungen
- Erster Lauf von k517 zählte die Dimension des g-festen Raums in T4 für die Schar in (G) falsch (2 statt 3), weil reelle Teile
  komplexer Eigenvektoren benutzt wurden; jetzt über die Singulärwerte von g − 1. Die Eigenwert-Vielfachheiten in T1 waren von Anfang
  an richtig. Kein Kriterium betroffen.
- I ist −2G auf den Richtungen (nicht +2G, wie in der Vorab-Notiz geschrieben); nur eine Vorzeichen-Konvention der Phase.
- Zirkulant-Verhältnisse und σ aus H293 reproduziert. Python und Wolfram stimmen überein.
- Wolfram: `Symbol::undefined2` harmlos; `N::meprec` bei den Eigenwerten von L(J)² (numerisch, als solche gekennzeichnet).

## Grenzen
- In (G) ist die Schar der g nur durch Suche erfasst; T2 bis T5 benutzen je einen Vertreter.
- T3 prüft drei Operatoren aus J, keine anderen Erzeuger.
- Qiskit und HDL-Vergleich nicht einschlägig. QAM-Lese-Server in dieser Sitzung nicht verfügbar; keine MMA-Belege abgerufen.

## Bilanz der Setzungen H293 bis H300
| Runde | Urteil | Was sich an der Setzung „Lage“ geändert hat |
|---|---|---|
| H293 | trägt teilweise | Lage eingeführt, σ folgt aus ihr |
| H295 | trägt | SÂ ⇔ Lage, einzige Setzung |
| H298 | trägt teilweise | umbenannt in „Einzel-Paritäten“ |
| H299 | trägt teilweise | Umbenennung zurückgenommen |
| H300 | trägt teilweise | Zerlegung geklärt (eine Bahn, zwei Faktoren); Lage = Wahl von g, unverändert gesetzt |

- **Ist das Ziel gesetzt?** Nein, s = +1 ist Datenforderung.
- **Entsteht die Frage nur in der Zerlegung?** Nein, das ist das Ergebnis dieser Runde: Auch im zusammengeführten Bild bleibt die Wahl
  (welches g zu ψ gehört). Die Zerlegung war nicht die Ursache.
- **Stillschweigende Weggabel:** keine neue.
- Drei Runden in Folge „trägt teilweise“ zur selben Setzung, davon keine mit einem Grund für die Lage. Im Bestand ist kein weiterer
  Kandidat benannt.

## Folge
Register unverändert; SÂ bleibt Setzung; OP4 bleibt offen.

## Weggabel für den Autor
1. **Strang anhalten** (Empfehlung, wie vorab angekündigt). H298 bis H300 gehen bei Gelegenheit als Nachtrag in eine Companion-Runde
   (Bahn-Satz, Massen-Operator aus τ, Berichtigung zu H298).
2. **Companion-Runde r84 jetzt** aus H298, H299, H300 schreiben, ohne neue Rechnung.
3. **Zustände neben dem Tripel erkunden** (zweites Tripel und Einzelzustand von C auf ℂ⁷). Das ist eine neue Frage, kein Weg zur Lage.

## Nummern
Vergeben: H300, k517 (k517, k517b). Nächste frei: H301, k518, Companion-Runde r84; vor Vergabe gegen `main` und offene Zweige prüfen.
