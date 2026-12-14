# Pleccative und H576 - Erkundung vom 14.12.2026

Vorab d6c33a0e, Arbeitskopie f46ef2f6, H576 identisch mit main a18b8363.
Quelle [Brendecke 1.1.0](https://zenodo.org/records/25169278), Abschnitte zur Quadrierung,
zum Ideal und Satz 10.23(iv), einschlie�lich der im PDF abgedruckten Codepassagen.
Keine vollst�ndige Pr�fung des fremden Lean-Projekts. Hier eigene Rechnungen.

## Was das Ideal sieht

F�r R = Z[?], ?� = 1, ? ? 1 und p = ?-1 gilt R/(p) = ??� durch ? ? 1.
Jede Kante ??-?? verschwindet dort. Erst in (p)/(p�) bleibt nach Division
durch p die Klasse a-b �brig, denn (1+p)? = 1+ap modulo p�.
Die Wahl -p vertauscht die Etiketten 1 und 2. Wolfram Alpha best�tigt p�/? = -3.
H576 hatte die Differenz bereits gefunden. Dies ist eine Erkl�rung der Symmetrie.

## Nachtr�gliche Herleitung f�r beliebige Klammerungen in Lage N

F�r jedes reine Kernwort mit a? = 2pj/3 - d (hier bezeichnet p wieder die Kreiszahl)
gilt f�r den Strahl modulo p

**? = rp/3 - 6md**, mit r in Z/3 und m ganz.

Beweis. Schreibe U?(A) = cos(A)e? + sin(A)e??8 f�r 0 = i < 8.
Bis auf ein Gesamtvorzeichen ist U?(A)U?(B) gleich U?????(uA+vB).
Die 64 Paare wurden durch Vergleich aller vier bilinearen Koeffizienten von k849 gepr�ft.
F�r j=0 gilt (+,+), f�r j?0 und i=0 oder i=j gilt (-,+), sonst (-,-).
Damit ist jeder Winkel n�a mit ganzzahligem n. Die Koeffizientensumme ist
modulo 3 genau 0 bei Index 0 und 1 sonst, durch Induktion ab den Bl�ttern
mit Indizes 1,2,4 und den f�nf F�llen in Phase.lean.
Im Kern ist der XOR null. Die drei unabh�ngigen Bits erzwingen gerade H�ufigkeit
jedes Buchstabens. Da Vorzeichen die Parit�t erhalten, ist n=2q.
Also ist Sq=3m. Einsetzen gibt r=q�+2q� mod 3, denn 4 = 1 mod 3.
Zyklische Verschiebung �ndert r um Sq modulo 3, Spiegelung negiert r.
F�r x=Sq??? liegt x in (p) im Eisenstein-Sinn, und x/p modulo p ist r,
da 3 in (p�) liegt. Das Gitter vergisst q ? q+(1,1,1), also genau den Schritt m ? m+1.
Die Formel klassifiziert Winkel, keine eindeutigen W�rter oder messbaren Zust�nde.
Bei d=p/12 fallen m=�1 zusammen.

## Kontrolle und Grenzen

- Links/rechts wie k849 inklusive doppelter Grad-2-Normung 366/24/24.
  Alle B�ume der Grade 2,4,6 zusammen 6642/432/432 f�r m=0 und je 144
  f�r (m,r)=(�1,0). Beide Phasen direkt gegen Sedenionprodukte gepr�ft.
- Nachtr�glich dynamisch �ber alle Aufteilungen in linken und rechten Teilbaum,
  Multiplizit�ten multipliziert und nach Index und n addiert. Grad 8 allein 703989,
  Grad 10 allein 71777706 Kernw�rter. Alle neun Paare mit |m|=1 kommen jeweils vor.
  Damit sind die Zusatzwinkel ab Grad 8 auch mit nichttrivialen Marken kombiniert.
- Z2 bleibt gesetzt. Unter der direkten reellen Einbettung des Sechsecks in V
  unterscheiden sich die Bl�tter durch -I. Projektor und Erwartungswert von J_B
  bleiben gleich, auch nach jedem linearen Operator. Qiskit pr�ft 24 Paare
  (Identit�t, J_B, J_L=I auf V, C). Der Kopienzyklus t ? t+2 modulo 6
  kommutiert mit t ? t+3. J_B spiegelt ? auf 90�-? und verl�sst das gew�hlte
  Sechseck. Auch ein versetztes Sechseck trennt antipodale Strahlen nicht.
  Eine andere Zustandszuordnung w�re eine Zusatzannahme.
- Hurwitz-Konjugation erzeugt 12 signierte Matrizen, auf den Slot-Strahlen nur
  drei zyklische Permutationen. Signum je Blatt ist f�r ein multilineares Wort
  nur ein Gesamtzeichen. Auf r ist die Wirkung trivial. Keine der sechs Bijektionen
  von Slots auf Marken ist �quivariant. Das betrifft die direkte Slot-Identifikation,
  keine allgemeine Klassifikation m�glicher Operatoren auf V.
- Seed unver�ndert (6 Zahlen, 1 Bit, 8 Setzungen), kein Fit, keine Register�nderung.
  Die Phasenformel liefert keine physikalische Auswahl der Beine.

## Reproduktion

Im Ordner python check.py (NumPy, SciPy, Qiskit 2.6.2) und lean Phase.lean
(Lean 4.35.0, Exit 0). Lean pr�ft die modularen Schritte, Python die Tabelle und
Z�hlungen. Der erste Python-Lauf scheiterte durch Namenskollision u, behoben durch
separaten Namensraum. Lokale Wolfram Engine nicht aktiviert, nur WA-Einzelkontrolle.
