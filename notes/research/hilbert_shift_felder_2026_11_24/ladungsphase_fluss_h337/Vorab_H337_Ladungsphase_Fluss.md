# Vorab H337 (k564): Legt die Feldgleichung die relative Ladungsphase χ zweier Quarkfelder fest?

Stand 01.12.2026, **vor der Rechnung**. Anlass: Autor, 01.12.2026, 23:47 MEZ: „suche danach“ (Weggabel H336, Option 1). Bezug OP3, OP4. Nummern
H337 und k564 gegen `main` geprüft (frei; keine offenen PRs). Register und Festschreibung H333 bleiben unberührt; es wird nichts nachjustiert.
Die Bilanz der Setzungen nach zwei „trägt teilweise“ (H335, H336) steht in der Ergebnis-Notiz H336; diese Runde folgt der dort vorgelegten
Weggabel.

## Vorwissen geprüft
- **H336 (k563):** Produkt zweier Felder desselben Bildraums V_c liegt im Leptonblock; für tauschfeste a, b = exp(χ·J_c)·a ist
  a·b = −cos χ + sin χ·d ohne e₈-Anteil, K_q = ⅓ + tan²χ/6 (Ablesung am Produkt: gesetzt). χ frei. Offen: woher das zweite Feld kommt.
- **H335 (k562):** Tausche X = ψ^k·S(θ₀)·C exakt auf V_c, vertauschen mit Q_* = ½ + (i/6)·J_c; feste Achse hängt an der Kopie.
- **H327 (k554):** D_θ f = ∂₀f + Σ L(u_i(θ))∂_i f + L(e₈)∂₈f; D_θ = S(θ)D₀S(−θ), S(t) = exp(tG). Lösungen
  f = S(c·x₀)·exp(c·x₈(½ + T₈))·F₀; im farbigen Block Rate ½. Richtung des Flusses nicht festgelegt.
- **H295:** L(e₈) = 2G = −R(e₈) auf den Richtungen. **H290:** ψ = Phase e^(2πi/3) auf ℂ⁷. **H247/H237:** Kopien bei kπ/3.
- **H330 (k557):** Kopplungsterm Feld–Spiegelbild in der Feldgleichung widerlegt. **H329:** feste Koppler, 0 Treffer für Quarkmassen.
- Daten (k376): K_d = 0,7478(11), K_u = 0,8876(8) bei M_Z; als Winkel χ_d = 57,62°, χ_u = 61,26° (H336, Bericht).
- Nicht gefunden: eine Rechnung zum Verhältnis von G und J_c auf den Bildräumen oder zum Produkt eines Felds mit seinem Fluss-Bild.

## Frage
Das zweite Feld b in K_q(a, b) ist in H336 gesetzt. Gibt die Feldgleichung eines her, und legt sie damit χ fest? Kandidaten aus dem Bestand:
(1) dasselbe Feld längs des Flusses von G, b = S(t)·a (dieselbe Lösung zu anderem x₀); (2) die Kopien b = ψ^k·a; (3) die Bilder unter den
Spiegeln und Tauschen des Bestands.

## Erwartung auf Papier (nicht blind)
- Auf dem farbigen Block ist G = ½·L(e₈), eine Drehung in den Ebenen (e_i, e_(i+8)); ψ ist dort S(±4π/3).
- G und J_c sind zwei verschiedene komplexe Strukturen auf V_c (der Tausch vertauscht mit J_c und kehrt G um). Wenn sie vertauschen, ist
  G = ½·σ·J_c mit einer Involution σ, die der Tausch umkehrt.
- Re(a·S(t)a) = −cos(t/2)·|a|². Der Fluss ist stetig: Zu erwarten ist, dass K_q längs des Flusses **nicht** konstant ist und t frei bleibt.
  Dann legt die Feldgleichung χ nicht fest, und es bleiben nur die diskreten Abbildungen (2), (3).
- **Blind:** ob [G, J_c] = 0, die Aufteilung des Imaginärteils von a·S(t)a auf e₈ und Richtung, die geschlossene Form von K_q(t), alle Werte
  der diskreten Liste und die Kontrolle.

## Schritte (k564 Python, k564b Wolfram exakt)
- **Teil A (Struktur).** Auf jedem V_c: G gegen ½·L(e₈); [G, J_c]; σ = −2·G·J_c (Involution? Spur? vom Tausch umgekehrt?); ψ gegen S(±4π/3).
  Lösung f = S(c·x₀)·exp(−c·x₈/2)·F₀ mit F₀ ∈ V_c bleibt in V_c (Rest von D_θ f wie k554).
- **Teil B (Fluss).** Für tauschfestes a (jeder der fünf Tausche, jedes V_c) und b = S(t)·a: Komponenten von a·b als Funktion von t
  (Realteil, e₈, Richtung), geschlossene Form, K_q(t). Ist K_q konstant oder auf endlich viele Werte beschränkt? Hängt K_q(t) von der Wahl
  von a im festen Raum ab?
- **Teil C (diskrete Liste, fest).** b = M·a für M aus: ψ, ψ²; S(mπ/3), m = 1…5; C; J3; die fünf Tausche X; J_c; J = L(e₈)⁻¹R(e₈); L(e₈);
  R(e₈); L(e₇), R(e₇), L(e₁₅), R(e₁₅) (soweit M·a in V_c liegt, sonst vermerkt). Für jeden Tausch und jedes V_c, a über den festen Raum
  (Zufallswinkel): Wertemenge von K_q. Gezählt wird jeder Wert, der nicht von der Wahl von a abhängt.
- **Teil D (Zahl und Ladung).** Feste Werte aus Teil C gegen K_d und K_u (3σ). Kontrolle: dieselbe Zählung an 13 verschobenen Zielpaaren
  (K_d + s, K_u + s mit s = ±0,01·n, n = 1…6, und s = 0,07). Abhängigkeit vom Drehsinn: e₈-Anteil und Richtung von a·S(t)a unter t ↦ −t.

## Kriterien (fest)
- **K1 (Struktur):** [G, J_c] = 0 auf jedem V_c, und G = ½·σ·J_c mit einer Involution σ.
- **K2 (Festlegung durch den Fluss):** K_q(a, S(t)a) ist längs des Flusses konstant oder nimmt nur endlich viele Werte an.
- **K3 (Zahl):** Ein von a unabhängiger Wert aus Teil B oder C liegt innerhalb 3σ von K_d oder K_u, und höchstens 1 der 13 verschobenen
  Zielpaare wird ebenfalls getroffen.
- **K4 (Ladung):** Es gibt zwei verschiedene feste Werte, die sich über den Drehsinn von J_c den Sektoren Up und Down zuordnen lassen.

## Urteil (fest)
- **trägt:** K2 und K3 (die Feldgleichung legt χ fest, und der Wert passt), mit K4.
- **trägt teilweise:** K1 erfüllt und genau eines von K2, K3 erfüllt, oder K2 und K3 ohne K4.
- **widerlegt:** weder K2 noch K3 (die Feldgleichung legt χ nicht fest, und keine Abbildung des Bestands trifft).

## Grenzen (vorab)
Ablesung am Produkt bleibt gesetzt (H336). Nur reelle Felder, nur ein Bildraum; D_θ ohne Massenterm und Kopplung; nur die oben gelistete
endliche Menge von Abbildungen. Ein Treffer in K3 wäre nachträglich gefunden und käme nicht ins Register.
