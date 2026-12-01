# Ergebnis H306: Ein Prüf-Qubit liest die Übereinstimmung von Hypothese und Messung aus; das Register v5.7.0 ist in dieser Lesart verträglich

**30.11.2026. Vorab-Notiz `Vorab_H306_SWAP_Test.md` (Commit f4c7d05). Skript `k530_swap_test.py`, Ausgabe `k530_out.txt`;
Gegenprobe `k530b_gegenprobe.wl`, `k530b_out.txt`. Erkundung, nicht blind. Status: H306a bestätigt, H306b bestätigt,
H306c erfüllt (alle Zeilen verträglich). Register unverändert. Coprozessor nicht angefasst.**

Anlass: Marcs Idee (30.11., 10:22): drei Qubits, eins mit dem gemessenen Zustand, eins mit der Hypothese, ein drittes „XOR“-Qubit,
das allein ausgelesen wird.

## Werkzeugwahl
Qiskit 2.6.2 (Statevector, Stichprobe mit festem Startwert) für die Schaltungen, weil hier explizit definierte Quantenschaltungen
simuliert werden. Wolfram Language für die exakte symbolische Kontrolle der beiden Schaltungsidentitäten und die unabhängige
Nachrechnung der Überlappungen mit 30 Stellen. Die Coprozessor-Software (QTape, Stufe 2) kennt nur symmetrische Bänder und keinen
kontrollierten Tausch zweier Register; sie wurde nicht benutzt (der Coprozessor ruht).

## Kontrollen
| Kontrolle | Wert | Schranke | Urteil |
|---|---|---|---|
| SWAP-Test, 3 / 5 / 9 Qubits, je 200 Zufallspaare | ≤ 6,7·10⁻¹⁶ | 10⁻¹² | erfüllt |
| Parität, 200 Zufallspaare | 8,9·10⁻¹⁶ | 10⁻¹² | erfüllt |
| Qiskit-F gegen direkte Rechnung (5 Zustände) | 1,0·10⁻¹⁵ | 10⁻¹² | erfüllt |
| Wolfram: SWAP-Identität, Parität | Rest exakt 0 | — | erfüllt |
| Wolfram: F der Zeilen gegen k530 (30 Stellen) | 2,5·10⁻¹¹ (Rundung der Ausgabe) | 10⁻¹⁰ | erfüllt |
| Stichprobe 10⁶ Schüsse (Zeile e, Matrix) | +1,07 σ, −0,83 σ | 4 σ | erfüllt |

## Ergebnis
**1. Zwei Schaltungen, zwei verschiedene Fragen.**
- *Paritätsvergleich* (Marcs „XOR“ wörtlich: CNOT A→c, CNOT B→c): P(c = 1) = p_A(1 − p_B) + p_B(1 − p_A). Er sieht nur die Gewichte
  von |1⟩, keine Phasen. Zwei gleiche Überlagerungen |+⟩, |+⟩ geben P(1) = ½, also dasselbe wie Zufall.
- *SWAP-Test* (c in |+⟩, kontrollierter Tausch von A und B, Hadamard auf c): P(c = 0) = ½ + ½ |⟨A|B⟩|². Er liest die Überlappung
  F aus: 1 bei gleichen Zuständen, ½ bei orthogonalen. Er ist die Fassung von Marcs Idee, die auch bei Überlagerungen trägt.
- Ist die Hypothese ein scharfes Bit (0 oder 1), sagen beide dasselbe: P_Parität(1) = 1 − F.

**2. Anwendung: volles Mischungsmodell (Register v5.7.0) gegen Daten.** Kodiert ist je Zeile α der PMNS-Matrix der Zustand
Σᵢ √|U_αi|² |i⟩ (Qutrit in 2 Qubits, 5 Qubits mit Prüf-Qubit), dazu die ganze Matrix (9 Qubits) und θ₁₂ allein (3 Qubits, genau
Marcs Bild). Daten: JUNO 2026 sin²θ₁₂ 0,3036 ± 0,0064; NuFIT 6.1 sin²θ₁₃ 0,02248 ± 0,00056, sin²θ₂₃ 0,470 ± 0,017; δ 212° ± 34°.
q = Anteil der 2·10⁵ Datenziehungen, die näher am Datenmittel liegen als das Register.

| Zustand | F | D = 1 − F | Median der Datenstreuung | q | Urteil | Schüsse für σ_D ≤ D/3 |
|---|---|---|---|---|---|---|
| Zeile e | 0,9999944 | 5,6·10⁻⁶ | 2,6·10⁻⁵ | 0,178 | verträglich | 3,2 Mio. |
| Zeile μ | 0,9945019 | 5,5·10⁻³ | 5,8·10⁻⁴ | 0,917 | verträglich | 3 300 |
| Zeile τ | 0,9947383 | 5,3·10⁻³ | 5,1·10⁻⁴ | 0,924 | verträglich | 3 400 |
| ganze Matrix | 0,9964099 | 3,6·10⁻³ | 3,7·10⁻⁴ | 0,920 | verträglich | 5 000 |
| θ₁₂ allein | 0,99999976 | 2,4·10⁻⁷ | 2,2·10⁻⁵ | 0,057 | verträglich | 75 Mio. |

q ≈ 0,92 bei μ, τ und der Matrix entspricht etwa 1,7 σ. Es kommt aus δ und θ₂₃: Die Beträge sehen δ nur über cos δ
(cos 101,5° = −0,20 gegen cos 212° = −0,85).

**3. Diskrete Bits mit dem Paritätsvergleich.** θ₂₃ im oberen Oktanten: Daten 0,039 (Gauß-Näherung), Register „unten“ ⇒ P(c = 1) = 0,039.
sin δ < 0 (H125): Daten 0,827, Hypothese „ja“ ⇒ P(c = 1) = 0,173. Die Massenordnung (H227, NO) ist als Präferenz (Δχ²) gemessen,
nicht als Zustand; ohne festgelegte Umrechnung wurde sie nicht kodiert.

## Grenzen (vorab genannt, bestätigt)
- **Kein Rechenvorteil.** F lässt sich klassisch direkt ausrechnen; die Schaltung liest dieselbe Zahl über ein Qubit aus. Sie ist eine
  einheitliche Prüf-Schaltung für beliebige Zustände, kein schnelleres Verfahren.
- **Schusszahl.** Das Prüf-Qubit braucht etwa 18/D Schüsse, um D auf ein Drittel aufzulösen. Bei guter Übereinstimmung (Zeile e,
  θ₁₂) sind das Millionen; 10⁶ Schüsse geben für Zeile e D = (2,0 ± 3,3)·10⁻⁶, also nur „verträglich mit 0“.
- **Vorzeichen von δ unsichtbar.** 101,5° und 258,5° geben dieselben Beträge (Differenz 1·10⁻¹⁶, Wolfram exakt 0). Das Vorzeichenbit
  braucht eine eigene Kodierung (Teil 3 oben) oder Phasen in einer festen Konvention.
- **Messfehler gehen nicht ein.** F gewichtet alle Einträge gleich. Darum braucht die Einordnung die Datenstreuung (q); D allein sagt
  nicht, ob eine Abweichung groß ist.

## Lesart
- Marcs „XOR-Qubit“ ist als SWAP-Test eine saubere, allgemeine Vergleichsschaltung: ein Qubit, dessen Statistik die Überlappung von
  Hypothese und Messung ist. Der wörtliche XOR-Vergleich taugt nur für scharfe Bits.
- Am Register ändert sich nichts. Die Einzelabstände (+0,07 σ, −1,21 σ, +1,44 σ; δ +1,37 σ mit H125) und die Fidelity-Lesart sagen
  dasselbe: verträglich.
- *Nachträglich (Standardwissen, nicht gerechnet):* Für kleine Abweichungen ist 1 − F ≈ ¼ Σᵢ (ΔPᵢ)²/Pᵢ, ein χ² mit dem Gewicht Pᵢ
  statt der Messvarianz. Darum reagiert F kaum auf θ₁₃ (kleines Pᵢ, aber genau gemessen) und stark auf die großen Einträge.
- Mögliche nächste Schritte (nicht gerechnet, nur mit neuer Vorab-Notiz): (a) die Schaltung als QAM-Rezept mit Quittung ablegen;
  (b) Zustände so gewichten, dass 1 − F das richtige χ² wird (Kodierung in Einheiten der Messfehler); (c) Phasen in fester
  Konvention, damit das Vorzeichen von δ sichtbar wird.

Vergeben: H306, k530 (H305/k529 hält der Thread zum Teichmüller-Test). Nächste frei: H307, k531.
