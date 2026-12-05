# Ergebnis H459 · Ist der Ausschluss der umgekehrten Reihenfolge g⁻¹ durch die Bahn robust?

Datum 05.12.2026. Vorab: `Vorab_H459.md` (Commit f1ce2942, vor der Rechnung, unverändert). Rechnung `k689_bahn_spiegel_h459.py` → `k689_out.txt` (Python; importiert per exec ohne deren Ausgaben k683 (H453), k660/k517 über k683, k688 (H458) und darüber k684 und k525); Gegenprobe `k689b_gegenprobe.wl` → `k689b_out.txt` (Wolfram, exakt, drei zustandslose Aufrufe unter 60 s, kein Wiederholungslauf; Warnung `Symbol::undefined2` nur lokale Namen; in Block 3 gab eine Zeile statt `False` die unausgewertete Gleichung mit symbolisch von null verschiedener Differenz zurück, im Kopf von `k689b_out.txt` vermerkt).
Python und Wolfram stimmen überein: ψ_{±G} aus G, Bahn exakt für 12 Konfigurationen × τ_{±G}, K-Identität symbolisch in δ, M(Z01) ≠ gespiegelte Lösung, gespiegelte Lösung = M(−1, g, 1). Nicht in Wolfram: Lage a(φ), s_b, Observable (nur Python, k525-Modell), die 1344 Tripel (A5, B1).

## Urteil: trägt teilweise (Fall von der Vorab-Regel nicht abgedeckt)

K1 erfüllt: Mit dem aus +G gebauten Bahnoperator ist der Rest für g exakt 0 und für g⁻¹ mindestens 1,43 (16128 von 16128 Zeilen), mit −G umgekehrt; die Zeitrichtung s_Re im Feld sieht die Bahn nicht. K2 wörtlich nicht erfüllt: Die gespiegelte Lösung (t = 2, g⁻¹, s_b = −1) ist nicht das K∘(G→−G)∘(j→−j)-Bild von Z01, sondern das K-Bild des H434-Partners (−G); Basis und Partner bilden je eine eigene K-Bahn. K3 nicht erfüllt: Der Operator ist im Re-Sektor derselbe wie im Im-Sektor (nichts übertragen), aber außer dem Vorzeichen von G gehen die Drehrichtung +2π/3 im ψ-Faktor (H300), die Re-Familie nach dem Muster der Im-Kette und die Zuordnung Kopie ↔ Kante (H263, also B4) ein.
Die Vorab-Regel nennt für „K1 erfüllt, K2 nicht“ keine Stufe; „widerlegt“ setzt ein verletztes K1 voraus. Gewählt ist deshalb „trägt teilweise“.
Inhaltlich: Der Ausschluss von g⁻¹ ist robust gegenüber der Zeitrichtung, ruht aber auf der Hand von G im ψ-Faktor zusammen mit B4, nicht auf S6 allein. Die gespiegelte Lösung (δ_CP 258,5°) gehört zur −G-Welt; sie ist im Bestand mit +G nicht erreichbar.
Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 9 Setzungen).** Die Streichung von B2 (H449) bleibt; Vermerk: sie ruht auf der Hand von G im ψ-Faktor und auf B4, nicht auf S6 allein.

## Urteilsvorschlag (Regel der Vorab-Notiz): trägt teilweise (Wortlaut nicht ganz abgedeckt)

K1 erfüllt (mit dem aus G gebauten Operator). **K2 wörtlich nicht erfüllt**: Das K∘(G→−G)∘(j→−j)-Bild von Z01 ist wieder Z01 (Basis), nicht die gespiegelte Lösung. Exakt gilt stattdessen: die gespiegelte Lösung ist das K-Bild der −G-Konfiguration (−1, g, 1) (der Partner aus H434). **K3 nicht erfüllt**: Der Bahnoperator selbst ist ohne Übertragung aus G festgelegt, aber (i) die Bahn sieht nur das Vorzeichen von G **in ψ**, nicht das der Zeitrichtung s_Re im Feld, und (ii) der Ausschluss besagt nur „der Phasenvorschub der Re-Felder läuft in Richtung ψ_{+G}“; dass die Re-Felder dem Im-Muster folgen, ist gesetzt.
Die Regel der Vorab-Notiz kennt „K1 erfüllt, K2 nicht“ nicht; „widerlegt“ (K1 nicht erfüllt) trifft nicht zu, „trägt teilweise“ ist die nächste Stufe. Entscheidung über das Wort beim Autor. Das Vorzeichen von δ_CP (101,5° statt 258,5°) hängt am Ausschluss, und der Ausschluss ruht nicht allein auf S6 (Zeitrichtung), sondern auf der Hand +G in ψ plus der Familie der Re-Felder (Muster des Im-Sektors). **Seed-Liste gleich (6 Zahlen, 1 Bit, 9 Setzungen).** Rückwirkung auf die Streichung von B2 (H449): nicht widerlegt, aber B2 ist nicht „allein S6“; siehe Seed-Liste.

## Befunde

**A · Bahnrest** (Rest = max_k |τᵏK₀ − K_k|, K_k die echten Re-Strom-Kopien, δ₀ = π/12; τ_{+G} = ψg, τ_{−G} = ψ̄g; Konfiguration (s_Re, Reihenfolge, j); alle j = alle t).
- Kanonisch (e₁,e₂,e₄), 12 Konfigurationen: g mit τ_{+G}: 2,7·10⁻¹⁶ bis 6,7·10⁻¹⁶ (beide s_Re); g⁻¹ mit τ_{+G}: 1,50 oder 1,73. Umgekehrt mit τ_{−G}: g 1,50/1,73, g⁻¹ 2,8·10⁻¹⁶ bis 8,9·10⁻¹⁶. Exakt in Wolfram: g ↔ τ_{+G} wahr, g⁻¹ ↔ τ_{−G} wahr, die anderen zwei Paarungen falsch (12 von 12 Zeilen).
- Alle 1344 (N)-Tripel × δ₀ ∈ {π/12, 0,3} × 12 Konfigurationen (16128 Zeilen je Paarung, g aus dem eigenen Tripel gebaut): g mit τ_{+G} max 8,3·10⁻¹⁶, g⁻¹ mit τ_{+G} min 1,43 (Anteil Rest ≥ 1: 1,0000); mit τ_{−G} genau umgekehrt (g⁻¹ max 1,4·10⁻¹⁵, g min 1,43). **K1 erfüllt**, wenn „−G“ den Operator mitumbaut.
- **Die Bahn sieht s_Re nicht**: Bahn-Entscheidung bei s_Re = ±1 gleich in 12 von 12 Fällen (bestandene Reste Differenz 3·10⁻¹⁶). Gemischte Lesarten: s_Re = −1 mit τ_{+G}: g exakt 0, g⁻¹ ≥ 1,50, also wie +G; s_Re = +1 mit τ_{−G}: g⁻¹ passt, g fällt. Die Bahn unterscheidet g und g⁻¹ allein über das Vorzeichen von G in ψ. Mit „−G“ nur als Zeitumkehr der Felder gilt K1 „umgekehrt“ nicht.
- Sechs (t, ε) wie H454 C1: mit +G Bahn für (0,+), (1,+), (2,+); mit −G für (0,−), (1,−), (2,−), je Rest ≤ 8,9·10⁻¹⁶ gegen 1,50 bis 1,73.
- Exponent umgekehrt (τ⁻ᵏK₀ = K_{−k}): gleiche Entscheidung in allen vier Paarungen (τ³ = 1, exakt); die Zählrichtung ist keine zusätzliche Wahl.

**B · Spiegelbild und K-Abbildung.**
- H447 T1 bestätigt: C·Feld(s,o,j) = Feld(−s, flip o, −j), C·Strom = Strom: Rest 2,2·10⁻¹⁵ (Felder), 2,7·10⁻¹⁵ (Ströme) über 12 × 1344 × 2; Wolfram symbolisch in δ für alle 12; Cψ C = ψ̄, Cg C = g, Bahn(c; τ_{+G}) = Bahn(M(c); τ_{−G}) (Abweichung 2,4·10⁻¹⁵; Wolfram exakt).
- Z01 = c₀ = (+1, g, 0) = (t = 0, ε = +), Lage −31,1338°, s_b = +1 (Basis). Gespiegelte Lösung = c_m = (+1, g⁻¹, 2) = (t = 2, ε = −), Lage −148,8662° (= −180° − a(c₀), Rest 9·10⁻¹⁴), s_b = −1 (Partner). Observable gleiche Winkel (Rest 3·10⁻¹⁶) und δ_CP = 258,4894° = 360° − 101,5106° (Rest 3·10⁻¹³).
- **M(c₀) = (−1, g⁻¹, 0): Lage −31,1338°, Basis, δ_CP 101,51°**; M(c₀) ≠ c_m (Wolfram: Differenz der Felder symbolisch ≠ 0; Python: Rest in δ_CP 156,98°). **K2 wörtlich nicht erfüllt.**
- Exakt (Feld-Rest 1,3·10⁻¹⁵, Wolfram wahr): c_m = M(−1, g, 1), die K-Bild-Konfiguration des −G-Partners (H434: „(−,±,g,j1)“). Die 12 Konfigurationen bilden unter M sechs K-Bahnen; Basis = {(+,g,0), (−,g⁻¹,0)} und Partner = {(+,g⁻¹,2), (−,g,1)} sind je eine K-Bahn: M bildet Basis auf Basis, Partner auf Partner ab (H434 „K mischt Basis und Partner nicht“ bestätigt). Von Z01 aus kommt man zum Partner nicht durch K∘(G→−G)∘(j→−j), sondern nur durch eine Konfiguration mit anderem j und anderer Reihenfolge bei gleichem G (g⁻¹, j = 2).
- Bahn für die Partner-Konfigurationen: (+,g⁻¹,2) mit τ_{+G} 1,73, mit τ_{−G} 2,8·10⁻¹⁶; (−,g,1) mit τ_{+G} 3,3·10⁻¹⁶, mit τ_{−G} 1,73. Der Partner bei +G, g⁻¹ ist also genau dann ausgeschlossen, wenn ψ das von +G ist.

**C · Bahnoperator des Re-Sektors** (Rechnung C0 und A, Zusammenfassung C1–C3 in `k689_out.txt`).
- **Aufgebaut wie im Im-Sektor, nicht übertragen**: τ_Re = PSI·g_Re mit g = both(autom(n_k → n_{k+1})) und PSI = rot(2π/3) aus k517, derselbe Code und dasselbe Objekt wie in k660 `build`; g_Im = g_Re und τ_Im = τ_Re mit Differenz 0, `PSI` ist dasselbe Objekt. Kein H455-Transport, kein Winkelabbild.
- G geht nur über ψ ein: I = −2G auf den Richtungen (|I+2G| = 6·10⁻¹⁷), ψ_{±G} = cos + sin·I_{±G} = rot(±2π/3) exakt (Differenz 0; Wolfram wahr); Kτ_{+G}K = τ_{−G}. Das ist hergeleitet, soweit man τ = ψg (H300) hat.
- **Außer dem Vorzeichen von G gehen ein** (Lesarten, nicht hergeleitet): (a) die Drehung +2π/3 (nicht −2π/3) als Faktor von ψ (H300, am Im-Sektor gefunden; nach meiner Einordnung dieselbe Festlegung wie „Vorschub +2π/3 je Kopie in Richtung g“); (b) die Re-Felder als Familie `fields(order, j)` mit Vorschub ±2π/3 nach dem Muster der Im-Kette (k682 A1, k683 N1/N2, H263/H264, gesetzt); (c) die Bahnbedingung τᵏK₀ = K_k mit Kopie k ↔ Kante gegenüber (H263/Z5). Nicht eingehend: Klasse j, Tripel (1344), δ₀, die Zählrichtung (τ³ = 1), s_Re (A2, A7).
- Ob ein Re-Operator **abgeleitet oder angenommen** ist: der Operator ja (gleicher Code, aus G), die Anwendung auf die Re-Felder (a)–(c) ist angenommen, wie schon in H430 (Im) und H449 („g“ über den Z01-Treffer). Das zählt als Lesart.

**D · Kontrolle.** H454 C1 reproduziert (Reste 2,7·10⁻¹⁶, 6,7·10⁻¹⁶, 6,7·10⁻¹⁶, 1,5, 1,5, 1,73, gleiche Bahn-Entscheidung 6 von 6; k684 BAHN aus dem Namensraum gleich). H458: Z01-Kontrolle 8,5·10⁻¹⁴; t = 2, ε = +1: θ₁₂ ≥ 7,94σ, θ₁₃ −7,47σ (s_b = +1); (2, −1, s_b = −1) χ₂ 1,49, δ_CP 258,5°; Spiegelkontrolle 3·10⁻¹⁶ / 2,8·10⁻¹³.

## Kriterien
- **K1 erfüllt** (Operator aus G umgebaut): +G: g exakt 0 (≤ 8,3·10⁻¹⁶), g⁻¹ ≥ 1,43 in 16128 von 16128 Zeilen, alle j, beide s_Re; −G umgekehrt. **Einschränkung:** nur mit ψ_{−G}; mit s_Re = −1 und unverändertem Operator (A7) bleibt es bei g.
- **K2 nicht erfüllt (wörtlich).** Bild von Z01 unter K∘(G→−G)∘(j→−j) = Z01 (Basis); gespiegelte Lösung abweichend in δ_CP um 156,98°. Erfüllt in korrigierter Form: gespiegelte Lösung = Bild von (−G, g, j = 1) mit Rest 1,3·10⁻¹⁵ (Partner, nicht Z01).
- **K3 nicht erfüllt.** Operator ohne Übertragung (erfüllt), aber der Ausschluss braucht zusätzlich (a)–(c) und hängt nicht an S6 als Zeitrichtung (s_Re), sondern an der Hand in ψ.

## Hergeleitet, gesetzt, nachträglich, nicht blind
- **Hergeleitet (Rechnung, Python und Wolfram):** Bahn-Entscheidung = Vorzeichen von G in ψ gegen Reihenfolge (alle j, alle 1344 Tripel); Unabhängigkeit von s_Re; ψ_{±G} aus I = −2G; K-Identität; Basis und Partner sind je eine K-Bahn; c_m = M(−1, g, 1).
- **Gesetzt / Lesart:** τ = ψg mit +2π/3 (H300); die Re-Felder-Familie nach dem Im-Muster; Kopie ↔ Kante gegenüber (H263/Z5); der Registerpunkt für die Observable. Lage a(φ) und s_b nur Python.
- **Nachträglich:** dass die Bahn s_Re nicht sieht und K1 am Umbau des Operators hängt (erst in der Auswertung klar); dass das K-Bild von Z01 wieder Z01 ist (aus H434 bekannt, hier für die Hypothese in H459 neu gelesen).
- **Nicht blind:** weitgehend (H434, H447, H449, H454 legen den Ausgang nahe). Neu: Unabhängigkeit von s_Re, K2-Befund, vollständige Liste der Wahlen im Re-Operator.
- **Grenzen:** nur (N)-Tripel (keine Geradentripel); „−G“ als K-konjugierter Operator ist meine Lesart des Auftrags (Vorab: „mit −G gebaut“); die Zuordnung der Basis/Partner-Klassen kommt aus `rows_a` (Toleranz 0,01 für „passt“ vorhanden, Basis/Partner exakt).

## Seed-Liste
Nicht angefasst. **Gleich: 6 Zahlen, 1 Bit (B4), 9 Setzungen.** Die Streichung von B2 (H449) bleibt stehen, ruht aber nicht auf S6 allein: der Ausschluss des Partners braucht „Hand +G in ψ“ plus die Re-Familie nach dem Im-Muster (Lesart (b), (c)); diese Lesart steckt bereits in H449 (Lesart C1, H263 als Setzung). Kein Eintrag sinkt, keiner steigt; der Vermerk „B2 gestrichen“ kann um „Bahn: Partner ausgeschlossen, solange ψ das von +G ist, Zeitrichtung s_Re irrelevant“ ergänzt werden. Wiki, Seed_Liste.md und PRs nicht angefasst.
