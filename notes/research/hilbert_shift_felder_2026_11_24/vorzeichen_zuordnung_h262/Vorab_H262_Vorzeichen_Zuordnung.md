# Vorab H262 (k479): Legen Anteils-Lesart (H261) und der Term dritter Ordnung (H259) Vorzeichen und Zuordnung fest?

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter“ (08:50 MEZ); offen nach H261: Vorzeichen und Zuordnung Z01/Z11. Vorschlag aus
dem Projekt: prüfen, ob die Anteils-Lesart (Ströme sehen (2/3)·o_k) zusammen mit dem sin 3a-Term der Kernphase die Zuordnung wählt. Mit Opus. Nummern
H262/k479 gegen `origin/main` (bfdd1b8) geprüft. **Einstufung: Erkundung, nicht blind** (das Ergebnis steht analytisch vorher fest, s. u.).

## Vorwissen geprüft
- **H259/k476:** Kernphase arg(M01 M12 M20) unter M = C + ε κ(cos a e1 + sin a e2): Richtung a nur über sin 3a, erst in dritter Ordnung;
  Produkt = 9√2 r(2r² + e^{2iδ}ε²κ²) + 2i√3 e^{3iδ}ε³κ³ sin 3a. sin 3a sieht das Vorzeichenbit; Daten im Gegensinn zur L(e₈)-Kernphase.
- **H258/k475:** Z01 bei −30° − x/2, Z11 bei −30° + x/2; Baum-Restsymmetrie σ (C3) wählt nur 0°/±90°, also gegen das Fenster.
- **H260/k477:** Kraftlesart Z01 −30° − x, Z11 −30° + x. **H261/k478:** Anteils-Stärke gleich für Z01 und Z11 (κ = 0,064625 bzw. 0,064024).
- **H251, H255, H256:** Vorzeichen nur als Regel (Fourier-Dual-Bedingung, Knotenkopie-Bit, Gegenumlauf); nach Massen-Nachfit energiegleich (H256).
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Von Hand vor der Rechnung
- Die Kernphase hängt von a nur über sin 3a ab. sin 3a ist invariant unter der Spiegelung a ↦ −60° − a (um die −30°-Gerade, Kante (0,1)).
- Z01 und Z11 sind Spiegelbilder um −30° (Versatz ∓x/2, Kraft ∓x) mit gleichem κ (H261, der Faktor 2/3 gilt für beide gleich).
- Folge: Die Kernphase ist für Z01 und Z11 in jeder Ordnung gleich; die Anteils-Lesart skaliert nur κ³ (um 8/27) und ändert daran nichts.
- Vorzeichen: a ↦ a + 180° kehrt sin 3a um. Die Kernphase trennt also das Vorzeichen, aber welches gilt, hängt an der Orientierung (L(e₈) oder R(e₈)),
  die schon in H251/H255/H259 offen blieb.

## Prüfungen (Erkundung)
- **E1:** exakte Kernphase (nicht nur Reihe) für die tatsächlichen Störungen P der Varianten V1–V4 aus H261, beide Vorzeichen; Z01 und Z11 gleich?
- **E2:** Wolfram: Invarianz von sin 3a unter a ↦ −π/3 − a und Spiegellage der Varianten exakt (−π/6 ∓ x/2, −π/6 ∓ x).
- **E3:** Unterscheidet das volle Modell Z01/Z11 nur über die Daten? (θ-Werte aus H261, keine neue Wahl.)
- Wenn kein Prinzip die Wahl trifft: **Bilanz der Setzungen** über H254–H262 (je Runde gesetzt, hergeleitet, wohin die offene Wahl gewandert ist) und die
  Weggabel dem Autor vorlegen.

## Werkzeuge
Python (Maschinerie k475/k478), Wolfram exakt. Qiskit und HDL nicht einschlägig.
