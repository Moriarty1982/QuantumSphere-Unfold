# Ergebnis H550 (k819): Der Drehsinn folgt nicht aus der Hand von G; das Bit H540 bleibt

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H550_Drehsinn_aus_der_Hand_von_G.md` (Commit 5bdf069f, vor der Rechnung, unverändert).
Rechnung `k819_test_h550.py` → `k819_out.txt` (Python: sympy, numpy, mpmath dps 50; 16 von 16 Kontrollen bestanden). Keine Wolfram-Gegenprobe
(Kontrollen numerisch auf den Sedenionen und geometrisch an der Ring-Konstruktion). Rechnung Claude Sonnet (Subagent); Hypothese, Kriterium und
Urteil Claude Fable 5.2. Freier Arbeitsspeicher 15 GB.

## Urteil: widerlegt
H550a erfüllt, H550b nicht erfüllt, H550c nicht erfüllt. Nach der Regel der Vorab-Notiz: Eine Symmetrie des Bestands kehrt den Kräuselsinn um und
lässt S6 fest; das Bit bleibt.

## Ergebnis
**Teil a.** Mit σ_K·K·L = 2πn + σ_τ·τ₀ ist β = 4π/(8π + σ_K·σ_τ·τ₀); β hängt nur an s = σ_K·σ_τ. ℓ ↦ −ℓ kehrt σ_K und σ_τ um (der Naht-Sprung in
Gegenrichtung ist ψ_B − ψ_A = −τ₀, aus der Geometrie gerechnet) und erhält β exakt. **s ist das relative Vorzeichen von Kräuselsinn und Klebungssinn.**

**Teil b.** (X·L8·X⁻¹, X·G·X⁻¹ auf ganz 𝕊 gerechnet; τ₀ der gespiegelten Ring-Konstruktion: +129,52° = −τ₀.)

| Operation | σ_K | σ_τ | S6 | Status im Bestand |
|---|---|---|---|---|
| ℓ ↦ −ℓ | − | − (gerechnet) | fest | Umbenennung der Koordinate; s fest |
| Konjugation mit C | − | nicht definiert | fest, wenn I mitgeführt wird (I ↦ −R8) | Symmetrie der Feldregel |
| Konjugation mit J_B | − | nicht definiert | wie C | Symmetrie der Feldregel mit Zeitumkehr |
| L(e₈) ↔ R(e₈) | + auf dem Kern | nicht definiert | nur mit I ↦ L8 | nur über x̄ belegt; kehrt die Hopf-Hand der Algebra um |
| Spiegelung der Ring-Konstruktion | nicht definiert | − (gerechnet) | unberührt | nicht als Symmetrie belegt (H352: Vorzeichen hängt an der Orientierung der Einbettung) |
| G ↦ −G | − | nicht definiert | verletzt | durch S6 ausgeschlossen |
| (c, δ) ↦ (−c, −δ) | − | nicht definiert | fest (I = sign(c)·R8 folgt) | exakte Symmetrie (Seed-Liste S6, H419/H426) |

Der Kräuselsinn σ_K lebt auf der Algebra (Fluss von c·G, d(θ) = S(θ/3) auf dem Kern, Rest 0). Sein Vorzeichen kehrt unter (c, δ) ↦ (−c, −δ) um,
einer exakten Symmetrie, die S6 erhält; sign(c) ist Konvention (H426). Der Klebungssinn σ_τ lebt auf der Ring-Konstruktion und kehrt unter ihrer
Spiegelung um. **Keine Operation des Bestands wirkt auf beide Seiten.**

**Teil c.** Im Bestand steht keine Aussage, dass die Fasern der Ring-Konstruktion die Bahnen von exp(t·L(e₈)) sind oder dass die Faserphase der
Fluss von G ist. H363 (`Ergebnis_H363…:43`): „Der Fluss von G ist selbst keine Hopf-Faserung (Ladungen 3/2 und ½); L(e) und R(e) einzeln sind es.“
H352 (`Ergebnis_H352…:6–7, 23–24, 57`): Die Lichtlinie lässt sich nur topologisch und mit gewählter Verdrehung zu einer Hopf-Schicht machen, das
Vorzeichen hängt an der Orientierung der Einbettung. k787 (Zeilen 64–67): Der Sinn von „Spiegelrichtung = Faserphase“ ist „identisch mit dem einen
Bit“.

## Lesart
- **Hergeleitet (exakt bzw. gerechnet):** s ist relational (Teil a); die Vorzeichen-Tabelle; τ₀ ↦ −τ₀ unter Spiegelung der Ring-Konstruktion;
  lk(L-Bahnen) = −lk(R-Bahnen), |lk| = 1, G-Bahnen |lk| = 3.
- **Warum es scheitert:** S6 legt die Hand von G nur relativ zu I fest, und sign(c) ist Konvention. Damit ist der Kräuselsinn auf der Algebra für
  sich ohne Bedeutung; Bedeutung hat nur sein Verhältnis zur Orientierung der Ring-Einbettung, und für dieses Verhältnis gibt es kein Wörterbuch.
  Das Bit ist genau diese fehlende Zuordnung: die relative Orientierung zwischen dem Fluss der Algebra und der Ring-Geometrie.
- **Nachträglich:** In dieser Form ist H540 ein Paritäts-artiges Bit (es kehrt unter der Spiegelung der Ring-Konstruktion allein um). Das passt zu
  H546 (auf den Sedenionen gemeinsame Operation, kein „ein g“) und zu k787 (für die diskrete Maschine unsichtbar).
- **Gesetzt bleibt:** s = +1, vorläufig vom m_W-Fenster gewählt, operativ über V8 (k788).

## Kontrollen und Grenzen
Frame und Versatz: rahmenfreie Algebra und Ring-Geometrie; keine Übersetzung, das Urteil hängt an keiner Frame-Abbildung. Grenzen: Die Hopf-Hände
sind auf S³ ⊂ ℍ gerechnet, nicht auf der Ring-Konstruktion; Absolutvorzeichen der Verschlingungszahlen sind Konvention (k579 gibt für (1,1) den
Wert −1 bei Beschriftung „+1“), benutzt wurden nur Relationen. Die Sicht „G fest, Flussgenerator c·G dreht“ in der letzten Zeile ist eine
Modellierung der Rechnung. Suche in Teil c nur über `*.md`. Erster Lauf von Teil a scheiterte, weil n ↦ −n nicht mitgeführt war; berichtigt,
Kriterien unverändert.

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. H540 bleibt offen, B4 und S6 unberührt. OP1 offen.
- Was das Bit schließen würde, ist benannt: ein Wörterbuch zwischen Ring-Geometrie und Algebra (welche Hopf-Faserung, L oder R, trägt die
  Lichtlinie). Das wäre ein neuer Bestands-Posten.
- Noch nicht in einer Companion-Runde (v5-r79).
