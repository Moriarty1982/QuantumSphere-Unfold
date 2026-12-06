# Ergebnis H504 · Kein gemeinsamer Rahmen wählt zwischen Strömen und Tensor-Dublett, aber das Kanten-Wörterbuch H263 lässt von S, T, C nur die Ströme zu

Datum 06.12.2026. Anlass: Wahl des Autors nach H503 (06.12.2026, 10:30 MEZ, Karte „Gemeinsamer Rahmen der Sektoren? (H504)“). Vorab `Vorab_H504.md` (Commit ef07ef2 auf dem
Thread-Zweig, vor der Rechnung; unverändert). Rechnung `k735_gemeinsamer_rahmen_h504.py` mit Ausgabe `k735_out.txt` und `k735_err.txt` (leer; Python, sympy exakt, numpy),
Gegenprobe `k735b_gegenprobe.wl` mit Ausgabe `k735b_out.txt` (Wolfram Language über den Wolfram-Evaluator, drei Teilläufe, Ausgabe von Hand übertragen), Fundstellen
`k735_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: Sonnet-Subagent. H504 gehört zu keiner Runde (nächste Runde v5-r32).

## Urteil: trägt teilweise (nach der Vorab-Regel; ein Fall, den die Regel nicht vorsah, siehe unten)
- **Frage (1), gemeinsamer Rahmen: nein.** Keiner der drei Kandidaten (S8 „ein i“, S3/H273 gemeinsamer Versatz, „Kopie = Generation“ in beiden Sektoren) trennt S von T.
  Die Rahmen-Bedingungen legen den Rahmen jedes Sektors relativ zur Kopienbasis fest (ψ = 0) oder sehen ihn nicht; S-Modell und T-Modell stehen beide in der Kopienbasis
  und erfüllen sie gleich (Lemma R bestätigt). Der gemeinsame Versatz ist kein gemeinsamer Erzeuger (K2).
- **Frage (2), C: ja, durch eine Bedingung des Bestands.** Das Kanten-Wörterbuch H263 („Kopie k ↔ Kante gegenüber Ort k“) ist als reine Trägerbedingung („die Kopplung der Kopie k
  wirkt nur auf der Kante gegenüber k“) für S exakt erfüllt und für T und C für kein m (Reste 1,217 und 1,089 bei ‖L(e_k)‖ = 2). Dazu kann C θ₁₂ und θ₁₃ für keine Stärke
  verschieben (Lemma E, exakt).
- **Nicht vorgesehen:** Dieselbe Bedingung K3 (b) schließt auch T aus. Die Vorab-Regel verlangte für „trägt“ die Trennung S gegen T aus K1 oder K2 (einem Rahmen). Nach dem Wortlaut
  bleibt das Urteil „trägt teilweise“. Inhaltlich heißt das: Die Wahl „nur Ströme“ aus drei Geraden (H501) ist keine eigene Wahl neben dem Wörterbuch H263, sondern in ihm enthalten.
  Das Wörterbuch selbst bleibt gesetzt (H263: zusammengesetzt aus der Lage in N̂, H173, und der Knotenkopie-Regel, H255).

## Befunde
Kontrolle K0 bestanden: S, T, C (Abweichung höchstens 4·10⁻¹⁶), Formel von H503 K1 (8·10⁻¹⁶), Registerwerte des S-Modells (s12 0,304046, s13 0,021797, s23 0,494488,
δ_CP 101,511°; Rest zu `full_model` 2,4·10⁻¹³).

| Teil | Befund | Status |
|---|---|---|
| K1 (F1) Kopie = Generation | Torus des Kommutanten ∩ monomiale Matrizen der Kopienbasis: genau Identität und die zwei Zyklen (Transpositionen ohne Lösung), alle mit e^{iψ} = 1, also ψ = 0. | exakt (sympy), Wolfram gleich, nicht blind |
| K1 (F2) S8 „eine Konjugation“ | conj(WE) = WE·Σ mit Σ = [[1,0,0],[0,0,−1],[0,−1,0]]; conj(D) = e^{iθ}D verlangt θ = −2a₀ und ψ ≡ 0. Die Phase 180° ist nicht zugelassen. Rest min_θ ‖conj D − e^{iθ}D‖: 0 (0°), 1,236 (90°), 2,000 (180°). | exakt, Wolfram gleich, blind |
| K1 (F3) H273 über Spektren | Spektren von C₀ + P und N̂ unter jedem D des Torus unverändert (höchstens 3,6·10⁻¹⁵): blind gegen ψ. | numerisch, nicht blind |
| K1 Trennung | Liest man das T-Modell als S mit verschobener Neutrino-Seite (ψ = 180°), verletzt es F1 und F2 (Reste 1,155 und 2,000). Liest man es, wie es definiert ist (Kopplung T in der Kopienbasis, Neutrinos in der Kopienbasis), erfüllt es F1–F3 mit D = 1 wie das S-Modell. Die Bedingungen legen nur den Rahmen fest, nicht die Art der Kopplung. K-Parität in der Kopienbasis: S −1, T +1, C +1 (wie H501 K3); F2 bindet beide Sektoren an dieselbe Konjugation, legt aber die Parität der Kopplung nicht fest (H502). | trennt nicht |
| K2 gemeinsamer Erzeuger | Neutrino-Seite bei δ_ν = π/6 − φ: dN̂/dδ (numerisch und analytisch gleich auf 3,2·10⁻¹⁰) zerlegt in Spektral- und Drehteil; Drehteil i[X_ν, N̂] mit Rest 10⁻¹⁴. X_ν ist rein imaginär antisymmetrisch, also ein reiner Strom: X_ν = −1,76936·(J₀₁ + J₁₂), ‖X_ν‖ = 3,5387. Klassen: X_ν q = 0: 0,667, q = ±1: je 0,167; S : T : C = 1 : 0 : 0. Geladenes X (H499): q = ±1 je 0,5, S : T : C = 0,2809 : 0,7191 : 0. HS-Winkel X_ν gegen X 74,82° (ohne Klasse 0: 63,02°). Kriterium „gemeinsamer Erzeuger“ (Winkel < 10⁻⁶ oder gleicher S:T-Anteil) nicht erfüllt (S-Anteil 1,000 gegen 0,281). Kriterium „Neutrino-Drehung reiner Strom“ erfüllt (T, C < 10⁻³²). | blind, Wolfram gleich (Klassen, S:T:C) |
| K3 (a) Lemma E | (C₀ + s·L_C(u))·w₀ = (1 + √2 ρ cos δ)·w₀ und L_C(u)·w₀ = 0 für alle s, u, ρ, δ (sympy und Wolfram symbolisch 0; 200 Zufallspunkte ≤ 1,0·10⁻¹⁵). Mit Massenfit: C-Modell (0,323687; 0,014263; 0,494917; 87,15°), erste Zeile gleich C₀ allein (Δs12 3,9·10⁻¹⁶, Δs13 1,1·10⁻¹⁶); C ändert nur θ₂₃ und δ_CP. Erste Ordnung ds12/dε, ds13/dε: S −0,0201, +0,0058; T +0,0322, −0,0093; C 0, 0. | exakt, nicht blind |
| K3 (b) Kanten-Wörterbuch | Kleinster Rest von Zeile k und Spalte k von L_Z(u_k) + mŨ über m (reell und komplex gleich): S 7,9·10⁻¹⁷ bei m = +0,4714 (= √2/3), dort exakt P_k = √2 J_(Kante gegenüber k); T 1,217 (relativ 0,745), C 1,089 (relativ 0,667), bestes m = 0, gleich für alle k. Kriterium „Kante trennt“ (< 10⁻¹² gegen > 10⁻⁶) erfüllt: nur S. | blind, nur Python |
| K3 (c) Fundstellen | r78 (`v4100-post-release-layers.tex:11208`): die Störung „moves θ₁₂ away from the TM1 value ⅓ of the tree onto the data“; H246: die Störung soll θ₁₂ in den 1σ-Bereich der Daten bringen. H263: Wörterbuch „gesetzt“, ein Beweis aus der Oktonionen-/Sedenionen-Struktur fehlt. Keine Stelle nennt „alle drei Generationen nehmen teil“ als Auswahl; „gemeinsamer Rahmen“, „gleiche Basis“ ohne Treffer außer der Vorab-Notiz. | Wortlaut |

## Was das heißt
1. **Ein gemeinsamer Rahmen der Sektoren ist im Bestand schon da, und er entscheidet nicht.** „Kopie = Generation“ und „eine Konjugation“ (S8) legen beide Sektoren in die Kopienbasis
   (ψ = 0). Das erfüllen S-, T- und C-Modell gleich, denn alle drei sind in dieser Basis definiert. Die Umschreibung aus H503 (T = S mit um eine Viertelphase versetzter Neutrino-Seite) ist
   nur eine andere Beschreibung desselben T-Modells. Die Frage „S oder T“ ist damit keine Frage des Rahmens, sondern der Art der Kopplung in der gemeinsamen Kopienbasis.
2. **Der gemeinsame Versatz (H273) ist kein gemeinsamer Erzeuger.** Auf der Neutrino-Seite ist die Drehung, die φ erzeugt, ein reiner Strom; auf der geladenen Seite ist der Erzeuger zu 28 %
   Strom und zu 72 % Tensor (H499). Nachträglich (nicht im Kriterium): Dass X_ν ein reiner Strom ist, folgt aus S11 (N̂ reell): Jede reelle symmetrische Schar hat einen rein imaginären,
   antisymmetrischen Drehteil. Die geladene Seite ist nicht reell (C₀ hat die Brannen-Phase), dort gilt das nicht.
3. **C fällt.** (a) Unter C bleibt der Zustand m = 0 für jede Stärke Eigenvektor; die erste Zeile der Mischung und damit θ₁₂ und θ₁₃ bleiben auf dem Wert von C₀ allein. Das widerspricht
   der Bestimmung der Störung im Bestand (r78: sie „bewegt θ₁₂ vom TM1-Wert weg“). Diese Bestimmung ist datenmotiviert; allein würde sie nach der Vorab-Regel nur schwach zählen. (b) Das
   Kanten-Wörterbuch H263 schließt C ohne Bezug auf Messwerte aus: Die Kopplung einer Kopie liegt unter C nie auf einer Kante.
4. **„Nur Ströme“ ist im Kanten-Wörterbuch enthalten.** Dieselbe Trägerbedingung schließt auch T aus. Gefordert ist nur, dass die Kopplung der Kopie k auf der Kante gegenüber k sitzt, nicht,
   dass sie dort antisymmetrisch ist; die Antisymmetrie (Strom) folgt. Von den drei Geraden des Lie-Abschlusses (H501) bleibt damit unter H263 genau S. Der Umlauf-Anhang mŨ ist keine
   neue Wahl: m = √2/3 ist für alle k gleich, und weil die drei Kopien-Richtungen sich zu null summieren (Σ u_k = 0, Ausgabe), hebt er sich in der vollen Kopplung P = L_S(Δu) auf, wenn man
   Δu mit Koeffizientensumme 0 zerlegt (Lesart, nachträglich, nicht nachgerechnet im vollen Modell; Ũ ist eine Zirkulante und läge sonst im Fit von C₀).
5. **Was gesetzt bleibt:** das Wörterbuch H263 selbst (Lage in N̂ aus H173 und Knotenkopie aus H255, symmetrisch ergänzt), dazu Linearität, Stärke (Z4), Zuordnung (B4) und der Abschluss.
   Die H503-Wahlen (Darstellung; relative Lage) sind damit beide auf H263 zurückgeführt: Unter dem Wörterbuch ist die Darstellung Spin 1 und die Lage 0.
6. **Zur Idee „Zeit läuft in eine Richtung, die Sektoren sind nur versetzt“ (H503):** Die Viertelphase zwischen den Sektoren bleibt eine exakte Umschreibung von S in T. Das Kanten-Wörterbuch
   lässt aber nur den unversetzten Fall zu. OP4 bleibt offen und wird nicht als geschlossen dargestellt.

## Hergeleitet / gesetzt / nur umbenannt / rückwärts bestimmt / nicht blind
- Hergeleitet (exakt): Torus ∩ monomial (ψ = 0), Lösung von F2, Lemma E, X_ν als reiner Strom, Trägerbedingung des Wörterbuchs nur für S.
- Gesetzt: das Kanten-Wörterbuch H263; Linearität, Z4, B4, Abschluss.
- Nur umbenannt: keine neue Umbenennung. Die H503-Fassung „relative Lage der Sektoren“ ist als Beschreibung derselben Wahl erkannt (Punkt 1).
- Rückwärts bestimmt: keine neue Größe; Mischungswerte nur als Kontrolle.
- Nicht blind: K0, K1 (F1, F3), K3 (a). Blind: K1 (F2), K2, K3 (b). Die Erwartung zu F2 (ψ ∈ {0, 180°}?) traf nicht zu: Nur ψ = 0 ist zugelassen.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt, keiner kommt hinzu. „Nur Ströme“ hatte keinen eigenen Eintrag. Neu: Diese Wahl folgt (unter den drei
Geraden des Abschlusses) aus dem schon geführten Kanten-Wörterbuch H263; sie ist damit keine zusätzliche Setzung. Register unverändert.

## Grenzen
- K3 (b) nur in Python gerechnet (Wolfram deckt K1, K2-Klassen, K3 (a)); die Trägerbedingung ist eine Lesart des Wörterbuchs („wirkt nur auf der Kante“). H263 hat das Wörterbuch mit
  Strömen auf den Kanten formuliert; die hier benutzte schwächere Fassung (nur Träger) ist eine Wahl des Tests, festgelegt in der Vorab-Notiz.
- Geprüft wurden nur die drei Geraden S, T, C und keine Mischungen; H501 K1 schließt Mischungen im Abschluss aus.
- Fundstellen nur durch Stichwortsuche.
- Fehlläufe: Python Lauf 1 (SyntaxError, Schnittmarker), Lauf 2 (KeyError, NameError), Lauf 3 vollständig; erhalten als `k735_out_lauf1_fehlerhaft.txt`, `k735_out_lauf2_fehlerhaft.txt`.
  Wolfram: fehlendes „== 0“, `Off` als Variable, falsches „keine Lösung“ bei `z0 == 1`; korrigiert.
- Nachträglich und nicht untersucht: Der HS-Winkel zwischen X_ν und dem Stromteil von X ohne Klasse 0 ist 31,133807° und gleicht dem Betrag der Lage a = −31,1338° (H263). Kein Urteilsgrund.

## Mögliche nächste Frage (nicht gerechnet)
Folgt das Kanten-Wörterbuch H263 (Kopie k ↔ Kante gegenüber k) selbst aus dem Bestand, etwa aus der Oktonionen-Struktur der drei Kopien (H237, H241), sodass „nur Ströme“ ganz hergeleitet wäre?
