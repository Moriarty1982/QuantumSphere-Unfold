# Vorab H264 (k481): Kopie↔Kante-Wörterbuch aus der Produktregel der G₂-Kopien; Orientierung L(e₈)/R(e₈)

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter“ (09:01 MEZ) nach H263: (a) das Muster „Kopie k ↔ Kante gegenüber Ort k“ aus den
G₂-Kopien herleiten, (b) die Orientierung Kopie → Strom festlegen. Mit Opus. Nummern H264/k481 gegen `origin/main` (45db900) geprüft.
**Einstufung: Erkundung, nicht blind** (die Kernaussagen folgen analytisch aus der bekannten Produktregel H241, s. u.).

## Vorwissen geprüft
- **H241/k457 (nachträglich, symbolisch bewiesen):** u_α(p)·u_β(q) = −(p·q)[cos(β−α) + sin(β−α)e₈] + u_{−(α+β)}(p × q); für Kopien ℤ₃-Gesetz
  k₁ + k₂ + k₃ ≡ 0: zwei verschiedene Kopien geben die dritte.
- **H237:** drei Kopien V_k (θ = 0°, 120°, 240°) als Oktonion-Algebren auf ganz 𝕊 wellenfähig; Kern span{1, e₈}.
- **H247:** Feld dreht als Spinor, Brannen-Phase δ = θ/2; Generation k ↔ cos(δ + 2πk/3). „Kopien = Generationen“ ist ungezeigt (gesetzt).
- **H254:** G_anti = Kantenströme ohne Umlauf. **H263:** Wörterbuch nur mit gleichförmigen Vorzeichen umlauffrei, dann genau Z01; Bit = globales Vorzeichen.
- **H251, H255, H259:** Daten im Gegensinn zur L(e₈)-Kernphase; Orientierung offen.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Von Hand vor der Rechnung
- Der antisymmetrische Teil des Produkts zweier verschiedener Kopien a ≠ b ist
  [u_a(p), u_b(q)] = 2·u_c(p × q) − 2(p·q) sin(θ_b − θ_a)·e₈ mit c = der dritten Kopie. Ströme (antisymmetrisch) einer Kante {a, b} landen also in der
  dritten Kopie, der symmetrische Teil (p·q) im Kern. Mit „Kopie k = Ort k“ (Setzung H247) ist das genau „Kopie k ↔ Kante gegenüber Ort k“.
- Die Halbwinkel-Abbildung (Generation k ↔ Kopienwinkel 4πk/3, also Kopie −k) ändert das nicht: „die dritte“ bleibt die dritte.
- Der Kopien-Anteil hat für jedes geordnete Paar denselben Koeffizienten (+2). Gleichförmige Vorzeichen in der Konvention j_ab (a < b) entsprechen der
  Ordnung „kleinerer Index links“; das wählt die Produktregel nicht, sondern die Umlauffreiheit (H254, H263).
- Vertauschen von links und rechts (L ↔ R, u_a u_b ↔ u_b u_a) kehrt das Vorzeichen aller drei Kopien-Ströme um: Das Vorzeichenbit ist die
  Multiplikationsrichtung. Welche Richtung zur Konvention der Flavor-Ströme (i in j_ab) gehört, braucht eine Abbildung Flavor-i ↔ e₈, die es im Modell noch
  nicht gibt.

## Prüfungen (Erkundung)
- **E1:** Sedenionen numerisch: Kommutator der Kopien für alle Paare a ≠ b und zufällige p, q; Rest gegen 2u_c(p × q) − 2(p·q) sin(θ_b − θ_a) e₈.
- **E2:** Halbwinkel-Zuordnung Generation → Kopie: Wörterbuch Kante → Kopie in beiden Zuordnungen.
- **E3:** Vorzeichen unter L ↔ R; Muster des e₈-Kernteils über die drei Kanten (a < b).
- **E4:** Wolfram symbolisch für den Kommutator.
- Ergebnis wird als Erkundung geführt; was ein neues Prinzip braucht, wird für Fable festgehalten.

## Werkzeuge
Python (Sedenionen wie k457/k464), Wolfram symbolisch. Qiskit und HDL nicht einschlägig.
