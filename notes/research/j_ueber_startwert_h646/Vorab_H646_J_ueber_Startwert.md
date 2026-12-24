# Vorab-Notiz H646: Warum fällt J unter der Rückwirkung nie unter den Startwert?

**24.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Warum J nie unter den Start fällt“ (24.12.2026) nach H645.
Hypothese, Kriterien, Vorwissen und Urteil: Claude Fable 5.2. Rechnung, Gegenprobe, Notizen: kleineres Modell (Subagenten), Python und Wolfram.
Skript `k921_j_ueber_startwert.py` → `k921_out.txt`, Gegenprobe `k921b_gegenprobe.wl` → `k921b_out.txt`. Nummern gegen `origin/main` geprüft: H646, k921 frei; kein offener PR.

## Anlass
H645 (k920, v5-r162), nachträglicher Befund: in allen 112 Läufen der Saat 645 und in den zwei Läufen der Saat 538 ist das kleinste J der Startwert. Der Satz aus H645 erklärt das nicht (er erlaubt Abfall bis e^{−λκB}). „Ob die Startauswahl (H > 0, ä > 0 bei t = ½) das erzwingt, ist nicht geprüft.“

## Vorwissen geprüft
- H645 (`sperre_zeitpfeil_h645/`): Satz über das Wechselwirkungsbild, Schranke wächst wie ln t; der Befund „min J = Startwert“ steht dort als nachträglich und ungeprüft.
- Punkt 84, H538, Punkt 93 (`erkundung_flache_frames_sonden_2026_12_06/rueckwirkung_a3/`, `rueckwirkung_blind_h538/`, `lambda_aus_lauf/`): J(32) > J(t₀) in allen Läufen berichtet, kein Grund genannt; λ nicht festgelegt.
- Suche nach „Energie“, „ln J“, „⟨M₀⟩“, „erhalten“ in diesen Ordnern und in `analysis/OP5_*`: keine Stelle führt ⟨M₀⟩ = Tr u†M₀u oder ein Energiefunktional der Rückwirkung.
- Punkt 75: unter S allein J = a + b cos 2t + c sin 2t (Frequenz 2). Startauswahl `crit`: H = (J′/J − 1/t)/3 > 0 und ä > 0 bei t₀ = ½.
- Zurückgestellte Ideen: I3 berührt (jede OP5-Rechnung), hier nicht geprüft.

## Aussage a (von Hand gefunden, vor dieser Notiz; nicht blind)
Sei M₀, C hermitesch, f ∈ C¹, f > 0, λ > 0, u löse i u′ = [M₀ + C·f(t)/(λJ)] u mit J = Tr u†Cu, J(t₀) > 0, N² = Tr u†u, m(t) = Tr u†M₀u. Dann:

1. **Identität:** d ln J/dt = −(λ/f(t)) · dm/dt. (Denn J′ = i Tr u†[M₀, C]u und m′ = i g Tr u†[C, M₀]u = −g J′.)
2. **Energie:** E = m + (f/λ) ln J erfüllt E′ = (f′/λ) ln J; für festes f ist E erhalten. Die Gleichung ist der Hamilton-Fluss von E.
3. **Integrierte Form:** ln J(t) − ln J₀ = −λ [ (m(t) − m₀)/f(t) + ∫_{t₀}^{t} (m(s) − m₀) f′(s)/f(s)² ds ].
4. **Schranke:** für monoton wachsendes f gilt für alle t: |ln J(t) − ln J₀| ≤ 2λ‖M₀‖N²/f(t₀). Im Lauf (f = t, t₀ = ½, ‖M₀‖ = 1, N² = 2): J₀ e^{−8λ} ≤ J(t) ≤ J₀ e^{8λ}, ohne Wachstum in t. Die Lösung existiert für alle Zeiten. Die Schranke braucht keine Eigenwertdifferenzen von C und ist bei t₀ um den Faktor κ/(N²‖M₀‖) = 3,39 kleiner als die aus H645 und wächst nicht mit ln t.
5. **Kriterium:** J(t) ≥ J₀ ⇔ ∫_{t₀}^{t} m′(s)/f(s) ds ≤ 0. Folge für festes f (E erhalten): J ≥ J₀ ⇔ m ≤ m₀.
6. **Exponent p ≠ 1** (g = f/(λJ^p)): J^{−p}J′ = −(λ/f)m′; für p < 1 gibt das nur |J^{1−p} − J₀^{1−p}| ≤ (1−p)·2λ‖M₀‖N²/f(t₀), also eine Sperre nur für große J₀.

## Hypothese zum Mechanismus (c)
„J fällt nie unter J₀“ ist kein Satz für beliebige Starts, sondern folgt aus zwei Dingen zusammen:
(i) die Kopplung f = t wächst am frühen Start t₀ = ½ so schnell wie die Schwingung von m (Rate f′/f = 2, Frequenz 2), daher schrumpft der Hub von ln J (∝ λ·Hub von m/f) von Schwingung zu Schwingung;
(ii) die Startauswahl legt den Start in den steigenden Teil der ersten Schwingung, nicht kurz vor ihren Gipfel (H > 0 und ä > 0).
Für festes f sagt Punkt 5 mit Wiederkehr voraus, dass J unter J₀ fällt (m′₀ < 0, also war m kurz vor dem Start größer als m₀).

## Kriterien
Lauf wie H645 (Klasse B, e₈, c = 1, λ = t₀⁴/J₀ je Lauf, Rechnung in der Variablen θ, rtol 10⁻⁹, bis t = 32). „Unterschreitung“: min J auf (t₀, 32] < J₀·(1 − 10⁻⁶), Minima über Vorzeichenwechsel von J′ gesucht.
- **a (Beweis, nicht blind):** Punkte 1 bis 6 vollständig ausgeschrieben; zwei unabhängige Gegenleser (Modell-Instanzen) finden keinen Fehler; Lücken werden geschlossen und genannt. Nicht behebbarer Fehler: a nicht erfüllt.
- **b (Identität, blind in den Zahlen):** frische Saat 646, alle ausgewählten Starts (Gruppe S). Punkt 3 gilt in jedem Lauf bei t = 1, 2, 4, 8, 16, 32 auf 10⁻⁶ absolut oder 10⁻⁴ relativ zum größeren Term; die Schranke aus Punkt 4 gilt in jedem Lauf.
- **c1 (blind):** Gruppe S, f = t: Unterschreitung in höchstens 1 % der Läufe (Vorhersage: 0).
- **c2 (blind):** dieselben Starts, festes f ≡ t₀ (gleiches λ): Unterschreitung in mindestens 50 % der Läufe. Dazu f_τ = t₀ + (t − t₀)/τ mit τ = 2, 4, 16: Anteil der Unterschreitungen nimmt mit τ nicht ab (erlaubte Schwankung 5 Prozentpunkte).
- **c3 (blind):** nicht ausgewählte Starts derselben Ziehung mit J₀ > 0, J′₀ > 0 und ä ≤ 0 (Gruppe U_a, die ersten 300 in Ziehungsreihenfolge), f = t: Unterschreitung in mindestens 20 % der Läufe. Berichtet wird auch Gruppe U_H (J′₀ > 0, ä > 0, H ≤ 0, erste 300), ohne Kriterium.

## Urteil (Regel)
- **trägt:** a, b, c1, c2 und c3 erfüllt. Dann ist der Grund benannt (wachsende Kopplung am frühen Start und Startauswahl), numerisch belegt, nicht bewiesen.
- **trägt teilweise:** a und b erfüllt, aber c1, c2 oder c3 nicht.
- **widerlegt:** a nicht erfüllt.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird nach dem Sinn der Frage entschieden und das offen gesagt.

## Blindheit
Nicht blind: Aussage a ganz (Punkte 1 bis 6), die Richtung von c2 (aus Punkt 5). Blind: alle Zahlen in b, die Anteile in c1, c2, c3. Die Schwellen 50 % und 20 % sind aus einem Ein-Frequenz-Spielmodell von Hand geschätzt, nicht gerechnet.

## Frame und Versatz
- Werkzeug: gewöhnliche Differentialgleichung, Hamilton-Fluss eines Energiefunktionals, partielle Integration; kein Lehrbuchgesetz der Physik. Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix.
- Rechen-Frame M (Sonden-Lauf), kein Transport, kein Datenvergleich. Invariant: N², Spektren von C und M₀. Übersetzt: nichts.

## Kontrollen
Normerhaltung; rtol 10⁻⁹ gegen 10⁻¹¹ an 10 Läufen je Gruppe (gleiche Entscheidung „Unterschreitung ja/nein“); Saat 645 reproduziert „0 Unterschreitungen in 112“; für festes f Erhaltung von E auf 10⁻⁶.

## Was auch bei „trägt“ nicht folgt
Die Rückwirkung (a³ = λJ/t als Gleichung) und λ bleiben gesetzt. Kein Wert für Λ, keine Aussage, dass die Expansion anhält. OP5 bleibt offen.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: Zahl gleich.
