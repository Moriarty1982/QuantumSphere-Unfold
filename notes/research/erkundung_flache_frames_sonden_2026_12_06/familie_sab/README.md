# Warum S[A, B] die Familie der Takt-Muster wählt (Erkundung, Punkt 83, 08.12.2026)

Marc, Karte „Warum S[A,B] die Familie wählt“ nach Punkt 81. Dort zerfielen die Muster der Wahlregel aus H534 nach dem Vorzeichen S[A, B] der Start-Sonden in zwei Familien. Bei −1 kehrt die erste Drehung zurück (KKOKOU, KKKOOK), bei +1 nicht (KKU, KKOUO).

## Rechnung
- `k_familie.py` (`k_familie_out.txt`) enthält zwei Gegenversuche: Takt 1 und/oder Takt 2 werden als W_B⁻¹ statt W_B ausgeführt (gleiches ΔJ), und ein Lauf ganz ohne C ab t = ½. Saaten 534–536, 377 Läufe.
- `k_familie_c.py` (`k_familie_c_out.txt`) bestimmt die Symmetrien von S und C in der Sonden-Basis, die Bahnen der Startpaare, die Äquivarianz der Läufe und die Muster je Bahn (774 Läufe).
- `k_familie_d.py` (`k_familie_d_out.txt`) untersucht die 2 Abweichungen der Äquivarianz.
- `k_familie_b.wl` (`k_familie_b_out.txt`): Wolfram prüft die 21 Symmetrien (g S gᵀ = S, g C gᵀ = C, e₀ und e₈ fest) und die Bahnen exakt.

## Ergebnis
- **Exakt:** Die 21 Symmetrien von S und C aus Punkt 66 (Gruppe 7:3) bilden jedes W_k auf ein W_k′ ab, nie auf W⁻¹. Der ganze Lauf ist damit äquivariant: C/t³, Nullstellen von J und die Wahlregel gehen mit.
  - Das Muster hängt an (A, B) nur über die Bahn des Paares. Es gibt genau 3 Bahnen der 49 Startpaare (Wolfram):
    - 21 Paare mit S[A, B] = −1;
    - 7 CD-Paare (A und B Partner unter Index ⊕ 8) mit S[A, B] = +1;
    - 21 übrige Paare mit S[A, B] = +1.
  - Numerisch geben 40 von 42 gedrehten Läufen das Bild des ursprünglichen Laufs. Die 2 übrigen haben einen exakten Gleichstand in der Wahl (Abstand 0 bzw. 6·10⁻¹⁷); die Reihenfolge bei Gleichstand ist nicht symmetrisch.
- **Muster je Bahn (774 Läufe):**
  - S[A, B] = −1 (21er-Bahn): K kehrt in 91 % zurück. Muster KKOKOU 128, KKKOOK 71, KKKOK 65.
  - CD-Paare (7er-Bahn): K kehrt in 15 % zurück. Muster KKOUO 27, KKOUOO 24, KKOUOUO 17.
  - S[A, B] = +1 (21er-Bahn): K kehrt in 1 % zurück. Muster KKU 162, KKUO 84, KKOUO 84.
  - Die Familie +1 aus Punkt 81 besteht also aus zwei Bahnen mit eigenen Mustern.
- **Warum gerade S[A, B]:** Die Gruppe ist auf den unteren Sonden transitiv, und der Stabilisator von B ist ℤ₃. Seine Bahnen auf den oberen Sonden sind genau der CD-Partner und die zwei Dreier mit S[B, ·] = +1 bzw. −1 (Punkt 66). Deshalb ist S[A, B] zusammen mit „CD-Partner oder nicht“ die einzige Größe, die von der Start-Klasse übrig bleibt. Welche Bahn dann welches Muster gibt, entscheidet die Dynamik; das ist nicht hergeleitet.
- **Gegenversuch Richtung des Takts (numerisch):** Ein Umlauf-Vorzeichen e₀ → e_A → e_B → e₀ allein erklärt die Familien nicht.
  - Wird nur Takt 1 oder nur Takt 2 als W_B⁻¹ ausgeführt, heben sich die zwei Takte auf, statt H_S zu geben. Dann endet jeder Lauf nach 2 bis 3 Takten (KKO 356 von 377 bzw. KK 325), in beiden Familien gleich.
  - Werden beide als W_B⁻¹ ausgeführt, ist (W_B⁻¹)² = H_S wie vorher. Die Familie −1 bleibt (98 %), die Familie +1 verschiebt sich (K kehrt in 38 % zurück).
- **Ohne C ab t = ½:** Die Trennung wird schwächer (K kehrt in 63 % gegen 24 % zurück). Die Muster brauchen C vor dem ersten Takt (passt zu Punkt 77).

## Einordnung
- **Exakt:** die Symmetrie, die Äquivarianz des Laufs bis auf Gleichstände und die 3 Bahnen. Daraus folgt, dass von der Start-Klasse nur S[A, B] und „CD-Partner“ übrig bleiben.
- **Numerisch:** welche Bahn welches Muster erzeugt.
- **Nebenbefund (numerisch):** Hin- und Rückdrehung (W_B, dann W_B⁻¹) beenden den Lauf schon nach 2 bis 3 Takten.
- **Status:** Erkundung ohne Vorab-Notiz. Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H- oder k-Nummer vergeben.
