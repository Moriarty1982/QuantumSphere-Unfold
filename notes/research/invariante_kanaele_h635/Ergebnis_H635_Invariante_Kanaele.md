---
test: H635
blind: partial
not_blind: [Teil a (H582, k852c, r70.2(c)), Erwartung zum Urteil („nur umbenannt“ stand in der Vorab-Notiz), Im-Sektor in Teil d (K(C) und K(M) aus H630), Lage der Frames auf dem Meridian (H582)]
---
# Ergebnis H635 (k910): Eine invariante Größe durch die Kanäle führen und die Spuren vergleichen

**Stand:** 22.12.2026. Vorab-Notiz `Vorab_H635_Invariante_Kanaele.md` (Commit cd2026c, vor der Rechnung). Rechnung und
Gegenprobe Commit bebc990. Nachtrag `k910c` (Nachzählung, stetige Spuren, zweite Grafik) nach der Rechnung, ohne eigenes
Kriterium. Idee des Autors vom 22.12.2026.

## Urteil

**Nur umbenannt nach Wortlaut der Vorab-Regel** (a erfüllt, b und e nicht erfüllt). Die Spuren geben H582 und k852c in
anderer Darstellung wieder. Kein Bruch der Erhaltung trifft einen der bekannten Reste (Trefferzahl 0, p = 1), und der
Vergleich der vier Frame-Spuren gibt nur die Lage der Frames zurück (den Faktor 1/γ_L). Die Erwartung der Vorab-Notiz
(kein Treffer, „nur umbenannt“) hat sich bestätigt; die kleinsten Brüche bei Bestandswinkeln liegen mit 4·10⁻³ aber tiefer als
dort geschätzt (0,1 bis 1).

## Zahlen

**a (erfüllt, nicht blind).** Sonde: Kern-Zustand mit Bloch-Vektor (b_C, b_S, b_y), Höhe b₃ = |b_y|. Exakt in sympy und in
Wolfram dieselbe Tabelle; sie reproduziert H582 und k852c.

| Kanal | Reinheit \|b\|² | Höhe b₃ | K = 2/(3(1 + b_S)) |
|---|---|---|---|
| J (Frame-Tausch) | bleibt | bleibt | bricht um 4b_S/(3(1 − b_S²)); bleibt bei b_S = 0 |
| C (Zeitumkehr) | bleibt | bleibt | bleibt |
| G(θ) (Fluss der Uhr) | bleibt | bleibt | bricht; bleibt bei θ ≡ 0 mod 120° oder b_C cos(3θ/2) = b_S sin(3θ/2) (bei b_S = 0: jedes Vielfache von 60°) |
| Ψ (Kopien-Drehung) | bleibt | bleibt | bleibt (auf dem Kern die Identität) |
| H (HC-Schritt) | bricht um −(b_S² + b_y²) | bricht um −b₃ | wird auf ⅔ gesetzt (Änderung 2b_S/(3(1 + b_S))) |
| B (Schub) | bleibt (so gebaut) | wächst | bricht um 2b_S(1 − 1/γ_L)/(3(1 + b_S)(1 + b_S/γ_L)); bleibt bei b_S = 0 |

Unter dem Fluss der Uhr allein ist K(θ) = 2/(3(1 + b_C sin 3θ)) für einen Start mit b_S = 0.

**b (nicht erfüllt, blind).** 2954 Wörter (Länge 1 bis 3) von den vier Frames: 6356 Schritte mit einer Änderung, 987
verschiedene Werte, 130 Schrittenden mit K → ∞ (b_S = −1, nur von R aus, kürzester Fall G(π/2)). **N_real = 0.** Das
Nullmodell hat im Mittel 3,3 Treffer je Satz (Median 2, größter Wert 20), p = 1. Ein eingebauter Treffer zählt nicht:
Start M, Wort G(x_S)·G(x_S)·B, |K − ⅔| = 0,04401, 0,77 % über T3.

| Ziel | Wert | nächster Wert der Spuren | Abstand | Start und Wort |
|---|---|---|---|---|
| T1 = ⅔ − K(Kern C) | 4,663·10⁻⁴ | 3,201·10⁻⁴ | −31 % | T: G(α)·G(x_S) |
| T2 = ⅔ − K(volle Matrix) | 2,203·10⁻⁶ | 2,239·10⁻⁵ | Faktor 10 | M: G(α)·B·G(x_S) |
| T3 = (x_S − x_A)/x_S | 0,043675 | 0,042487 (ohne x_A, x_S im Wort) | −2,7 % | M: G(α)·G(α) |
| T4 = (β_sym − ½ ln 3)/β_sym | 1,811·10⁻⁴ | 1,911·10⁻⁴ | +5,5 % | T: G(α)·B·G(x_A) |
| T5 = 2/9 − δ* | 1,751·10⁻⁷ | 2,239·10⁻⁵ | Faktor 128 | wie T2 |
| T6 = γ_W/6 − Z3 | 1,964·10⁻⁶ | 2,239·10⁻⁵ | Faktor 11 | wie T2 |

Nachzählung `k910c` (eigene Fassung mit 2×2-Dichtematrizen, β_sym auf 15 Stellen): ebenfalls kein Treffer. Ohne x_A oder x_S
im Wort ist der kleinste Wert überhaupt 4,04·10⁻³ (R: G(α)·G(π/6)·H, das ist cos² 3α). Unter 10⁻³ liegen 12 Werte, alle mit
x_A oder x_S im Wort. Kontrollzustand: 770 Werte, keiner innerhalb 1 % eines Ziels.

**c (ohne Schwelle).** Zählung nach der Vorab-Notiz („gespiegelt“ = genau ein Vorzeichen), Endpunkt: Paar (M, T) gleich 58,
gespiegelt 1041, anders 1855; Paar (R, P) gleich 58, gespiegelt 0, anders 2896. Alle vier Spuren enden nach 58 Wörtern im
selben Punkt; jedes enthält H, der Punkt ist immer die Mitte (0, 0, 0), kürzeste Wörter G(π/6)·H und G(π/2)·H. Frame auf
Frame: M ↔ T je 78 Wörter (kürzestes G(π/3); mit b₃ statt b_y 137, dann auch C), R → M 50 (kürzestes B), R → T 45 (C·B,
G(π/3)·B, B·G(π/3)). Kein Wort führt zu P, von P zu einem anderen Frame oder zurück zu R.

Exakt gefasst (`k910c`, folgt aus a): in der Draufsicht (b_C, b_S) wirkt jeder Kanal linear und unabhängig von b_y
(J = diag(1, −1), C = diag(−1, 1), G(θ) = Drehung um 3θ, H = diag(1, 0), B = 1/γ_L). Die vier Frames starten auf einer
Geraden durch den Lichtpunkt, (b_C, b_S) = s_F·(1, 0) mit s_R = 1, s_M = 1/γ_L = 0,536279, s_P = 0, s_T = −1/γ_L. Also:

- Die Spur jedes Frames ist die R-Spur mal s_F (alle 2954 Wörter, größte Abweichung 6·10⁻¹⁶).
- Die T-Spur ist die M-Spur nach einer halben Drehung um die b_y-Achse. Das ist der Kanal G(π/3), er vertauscht mit allen
  Kanälen (voller Bloch-Vektor, 8·10⁻¹⁶). Die 1855 „anderen“ Fälle der Zählung oben sind diese halbe Drehung.
- Für K: 1/K_F − 3/2 = s_F·(1/K_R − 3/2) an jedem Schritt (2824 Wörter mit endlichem K_R, 9·10⁻¹⁶).
- Alle vier Spuren haben K = ⅔ genau dort, wo die R-Spur b_S = 0 hat. Unter dem Fluss allein ist das bei jedem Vielfachen
  von 60°. Am Lichtpunkt bleibt K = ⅔ unter allen 2954 Wörtern (größte Abweichung 2·10⁻¹⁶).

**d (Zusatz ohne Kriterium).** Lepton-Spur im Materie-Frame:

| Station | Phase | K − ⅔ |
|---|---|---|
| Im-Sektor, Baum | 0,261799 (π/12) | 0 |
| Im-Sektor, Kern C allein | 0,220570 | −4,6625·10⁻⁴ |
| Im-Sektor, volle Matrix | 0,222225 | −2,2033·10⁻⁶ |
| Re-Sektor, Baum und Stellungen x_A, x_C, x_S | π/6 − x | 0 (auf 10⁻¹⁶) |

Schritte im Im-Sektor (ΔPhase; ΔK): Baum → Kern (−0,041230; −4,663·10⁻⁴), Kern → volle Matrix (+0,001655; +4,640·10⁻⁴).
Die zwei Änderungen von K heben sich bis auf 0,5 % auf (Verhältnis −1,0047).

**e (nicht erfüllt).** Ohne Treffer kann kein vorgeschriebenes Wort einen tragen. Der Bestand nennt Wege für die Frames
(Schub und dann Entphasung von R aus, r66.2(b) und r66.4(b), hier das Wort B·H; die Dualitätsdrehung längs des Rands,
r70.2(d)), aber keine Reihenfolge der Kanäle für den Kern der Massen (H579 b, H582). Auf dem Weg B·H von R aus bleibt K = ⅔
an jedem Schritt; die Reinheit geht 1 → 1 → 1/γ_L² = 0,2876, die Höhe 0 → tanh 2ε = 0,8440 → 0.

## Was das heißt

- **Wo die Erhaltung bricht.** Die Reinheit bricht nur im HC-Schritt (Messung). Die Höhe bricht im Schub und im HC-Schritt.
  K bricht von einem Frame aus nur unter dem Fluss der Uhr; J, H und B ändern K erst, wenn der Fluss b_S vorher von null
  weggedreht hat. Der HC-Schritt setzt K immer auf ⅔ zurück, ein Fluss danach bricht es wieder.
- **Die exakt schließende Form** auf dem Kern ist K = ⅔ ⇔ b_S = 0. Alle vier Frames haben sie, der Lichtpunkt behält sie
  unter jedem Wort. Dass sich alle Spuren bei Vielfachen von 60° wieder bei ⅔ treffen, ist die Kernladung 3 des Flusses von G
  (H571), neu gesagt.
- **Lage der Spuren zueinander.** Es ist eine Spur in vier Maßstäben. Der Unterschied der Spuren ist allein der Faktor
  s_F, und der ist die Lage der Frames auf dem Meridian (H582), also β_sym. Der Vergleich gibt deshalb keine neue Gleichung.
- **Bruch gegen Rest.** Mit Bestandswinkeln ist kein Bruch kleiner als 4·10⁻³. Kleinere Werte entstehen nur, wenn
  x_A oder x_S im Wort steht. Die Kanäle erzeugen den Versatz also nicht, er wird hineingesteckt. Die Reste des Im-Sektors
  (4,66·10⁻⁴ und 2,2·10⁻⁶) erscheinen in keiner Spur.
- **Lepton-Spur.** Im Re-Sektor ist K = ⅔ an jeder Station exakt; so ist N̂ gebaut, K hängt dort nicht von x ab. Im
  Im-Sektor verliert der Kern allein 4,66·10⁻⁴, und die volle Matrix liegt wieder bei ⅔ − 2,2·10⁻⁶. Das ist der gemessene
  Wert, er kommt durch die Anpassung an die drei Massen hinein (H630), nicht aus einem Kanal.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt, zwei Werkzeuge):** die Erhaltungstabelle. Daraus folgt die lineare Wirkung in der Draufsicht und die
  Maßstabs-Beziehung der Spuren (nachträglich gefasst, an allen Wörtern nachgerechnet).
- **Gesetzt:** die Sonde und die Lesart „Kern auf dem Meridian der Frames“ (k852c), K auf dem Kern-Dublett als Koide-Zahl nur
  in der Lesart des zirkulanten Kerns, Alphabet, Winkelliste, Wortlänge bis 3, Schub als Maske (r66.2(b), H45), Zielwerte,
  Toleranz 1 %, Nullmodell.
- **Nur umbenannt:** die Spuren sind H582 und k852c in anderer Darstellung.
- **Nachträglich, kein Befund:** (i) Nach G(α) lässt ein weiterer Fluss um x₀ = 2(π/6 − α) = 0,042424 K unverändert. x_S liegt
  2,5 %, x_C 2,8 % und x_A 6,7 % darunter (x_A ist auf 10⁻⁸ relativ bekannt), also keine Übereinstimmung. Das erklärt, warum
  die kleinsten Werte alle Wörter der Form G(α)…G(x) sind. (ii) Über einen vollen Umlauf der Uhr gemittelt ist das Gewicht
  w₀ = ½ für jeden Start, also 1/(3⟨w₀⟩) = ⅔; das Mittel von K selbst ist 2/(3√(1 − b_C² − b_S²)) und nur am Lichtpunkt ⅔.
  Das folgt sofort aus der Drehung. Welches Mittel eine Masse liest, sagt der Bestand nicht (nicht geprüft).

## Mängel der Vorab-Notiz

- Ψ ist auf dem Kern die Identität und G(2π/3) ebenfalls (aus H571 bekannt, übersehen). Das Alphabet hat also 12 wirksame
  Buchstaben.
- „ΔI“ war nicht festgelegt (gewählt: Änderung im Schritt), ebenso die Rundungsschwelle für v > 0 (10⁻¹²), das Vorzeichen von
  b_y im Schub bei b_y = 0 (gewählt +) und ob die Ausnahme für x_A, x_S auch im Nullmodell gilt (beide Fassungen p = 1).
- „Lage der Spuren“ ließ Endpunkt und ganze Spur zu (beide berichtet). Die Klasse „gespiegelt“ mit genau einem Vorzeichen
  erfasst die halbe Drehung nicht, die der häufigste Fall ist.
- „Frames fest unter J“ (H582) gilt nur mit b₃ = |b_y|; im Bloch-Vektor kehrt J das Vorzeichen von b_y um.
- Das Alphabet hat keinen umgekehrten Schub. Die Wege laufen nur von R nach M und weiter Richtung P.
- Die Reinheit ist unter dem Schub durch die Bauart erhalten, das ist keine Aussage des Modells.
- k910 rechnet mit β_sym auf 7 Stellen; `k910c` mit 15 Stellen ändert die kleinsten Werte in der vierten Stelle, die
  Trefferzahl nicht.

## Prüfungen und Grenzen

Python `k910_test_h635.py` (`k910_out.txt`): a PASS, b FAIL. Wolfram-Gegenprobe (`k910b_out.txt`): Tabelle a gleich, 20
Spuren; 79 Wertepaare in `vergleich.json`, größte relative Abweichung 3·10⁻¹⁴. Die Trefferzählung läuft nur in Python, in
zwei unabhängigen Fassungen (`k910`, `k910c`). Grafiken: `k910_spuren.png` (Spuren je Wort) und `k910c_spuren_fluss.png`
(stetige Spuren, Draufsicht, Seitenansicht, Lepton-Spur). Nicht geführt: die Monodromie der Wand (ihr Bild auf dem Kern hängt
am offenen Wörterbuch, H575), die Sektoren als Kanäle auf derselben Sonde, der umgekehrte Schub, Wörter länger als 3, andere
Winkel. Teil e stützt sich auf die Vorwissen-Suche (mustergestützt). Kein LaTeX-Bau, Artikel nicht nachgezogen.

## Seed-Liste

Zahl gleich: 6 Zahlen, 1 Bit, 8 Setzungen. Z2 und Z3 bleiben, wie sie sind. Register v5.16.0 unverändert, OP1–OP5 offen.
Der Strang Z2 bleibt angehalten, φ ruht.

## Mögliche Folgetests

- Die Gleichung suchen, deren Lösung der Versatz ist: der Fixpunkt x_S liegt 4,4 % über dem gemessenen x_A (H631). Welche
  Bedingung schließt diese Lücke?
- Dieselbe Sonde mit der Monodromie der Wand in beiden Wörterbüchern (D1 und DW) und mit dem umgekehrten Schub.
- JUNO-Vorhersage für R vorab festschreiben (H630/H631).
- Wand als Quelle des Reservoirs (r28.2(c)).
