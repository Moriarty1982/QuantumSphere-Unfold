# Pleccative und H576 – Erkundung vom 14.12.2026

Vorab d6c33a0e, Arbeitskopie f46ef2f6, H576 identisch mit main a18b8363.
Quelle [Brendecke 1.1.0](https://zenodo.org/records/25169278), Abschnitte zur Quadrierung,
zum Ideal und Satz 10.23(iv), einschließlich der im PDF abgedruckten Codepassagen.
Keine vollständige Prüfung des fremden Lean-Projekts. Hier eigene Rechnungen.

## Was das Ideal sieht

Für R = ℤ[ω], ω³ = 1, ω ≠ 1 und π = ω−1 gilt R/(π) = 𝔽₃ durch ω ↦ 1.
Jede Kante ωᵃ−ωᵇ verschwindet dort. Erst in (π)/(π²) bleibt nach Division
durch π die Klasse a−b übrig, denn (1+π)ᵃ ≡ 1+aπ modulo π².
Die Wahl −π vertauscht die Etiketten 1 und 2. Wolfram Alpha bestätigt π²/ω = −3.
H576 hatte die Differenz bereits gefunden. Dies ist eine Erklärung der Symmetrie.

## Nachträgliche Herleitung für beliebige Klammerungen in Lage N

Für jedes reine Kernwort mit αⱼ = 2πj/3 − δ (hier bezeichnet π wieder die Kreiszahl)
gilt für den Strahl modulo π

**θ ≡ rπ/3 − 6mδ**, mit r in ℤ/3 und m ganz.

Beweis. Schreibe Uᵢ(A) = cos(A)eᵢ + sin(A)eᵢ₊₈ für 0 ≤ i < 8.
Bis auf ein Gesamtvorzeichen ist Uᵢ(A)Uⱼ(B) gleich Uᵢₓₒᵣⱼ(uA+vB).
Die 64 Paare wurden durch Vergleich aller vier bilinearen Koeffizienten von k849 geprüft.
Für j=0 gilt (+,+), für j≠0 und i=0 oder i=j gilt (−,+), sonst (−,−).
Damit ist jeder Winkel n·α mit ganzzahligem n. Die Koeffizientensumme ist
modulo 3 genau 0 bei Index 0 und 1 sonst, durch Induktion ab den Blättern
mit Indizes 1,2,4 und den fünf Fällen in Phase.lean.
Im Kern ist der XOR null. Die drei unabhängigen Bits erzwingen gerade Häufigkeit
jedes Buchstabens. Da Vorzeichen die Parität erhalten, ist n=2q.
Also ist Σq=3m. Einsetzen gibt r=q₁+2q₂ mod 3, denn 4 ≡ 1 mod 3.
Zyklische Verschiebung ändert r um Σq modulo 3, Spiegelung negiert r.
Für x=Σqⱼωʲ liegt x in (π) im Eisenstein-Sinn, und x/π modulo π ist r,
da 3 in (π²) liegt. Das Gitter vergisst q ↦ q+(1,1,1), also genau den Schritt m ↦ m+1.
Die Formel klassifiziert Winkel, keine eindeutigen Wörter oder messbaren Zustände.
Bei δ=π/12 fallen m=±1 zusammen.

## Kontrolle und Grenzen

- Links/rechts wie k849 inklusive doppelter Grad-2-Normung 366/24/24.
  Alle Bäume der Grade 2,4,6 zusammen 6642/432/432 für m=0 und je 144
  für (m,r)=(±1,0). Beide Phasen direkt gegen Sedenionprodukte geprüft.
- Nachträglich dynamisch über alle Aufteilungen in linken und rechten Teilbaum,
  Multiplizitäten multipliziert und nach Index und n addiert. Grad 8 allein 703989,
  Grad 10 allein 71777706 Kernwörter. Alle neun Paare mit |m|≤1 kommen jeweils vor.
  Damit sind die Zusatzwinkel ab Grad 8 auch mit nichttrivialen Marken kombiniert.
- Z2 bleibt gesetzt. Unter der direkten reellen Einbettung des Sechsecks in V
  unterscheiden sich die Blätter durch −I. Projektor und Erwartungswert von J_B
  bleiben gleich, auch nach jedem linearen Operator. Qiskit prüft 24 Paare
  (Identität, J_B, J_L=I auf V, C). Der Kopienzyklus t ↦ t+2 modulo 6
  kommutiert mit t ↦ t+3. J_B spiegelt θ auf 90°−θ und verlässt das gewählte
  Sechseck. Auch ein versetztes Sechseck trennt antipodale Strahlen nicht.
  Eine andere Zustandszuordnung wäre eine Zusatzannahme.
- Hurwitz-Konjugation erzeugt 12 signierte Matrizen, auf den Slot-Strahlen nur
  drei zyklische Permutationen. Signum je Blatt ist für ein multilineares Wort
  nur ein Gesamtzeichen. Auf r ist die Wirkung trivial. Keine der sechs Bijektionen
  von Slots auf Marken ist äquivariant. Das betrifft die direkte Slot-Identifikation,
  keine allgemeine Klassifikation möglicher Operatoren auf V.
- Seed unverändert (6 Zahlen, 1 Bit, 8 Setzungen), kein Fit, keine Registeränderung.
  Die Phasenformel liefert keine physikalische Auswahl der Beine.

## Reproduktion

Im Ordner python check.py (NumPy, SciPy, Qiskit 2.6.2) und lean Phase.lean
(Lean 4.35.0, Exit 0). Lean prüft die modularen Schritte, Python die Tabelle und
Zählungen. Der erste Python-Lauf scheiterte durch Namenskollision u, behoben durch
separaten Namensraum. Lokale Wolfram Engine nicht aktiviert, nur WA-Einzelkontrolle.
