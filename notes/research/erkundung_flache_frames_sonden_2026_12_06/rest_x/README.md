# Punkt 88: Warum der Rest X bei gespiegelter Phase negativ hält (Erkundung, ohne Vorab-Notiz)

Marc, Karte „Warum der Rest X negativ hält“ (nach Punkt 87). Die Punkte 82 und 84 gehören dem Tunnel-Thread.

## Frage
Punkt 87: Bei gespiegelter Startphase kehrt der Hauptterm −(7/15)·Re(P₀* Q₈) um, X bleibt in den Bahnen S[A, B] = ±1 aber negativ. Welcher Rest trägt das?

## Befund
- **Zerlegung (numerisch, `k_rest.py`):** X = Σ 4 Re(P̄ C̄ Q), nach P-Zeile (e₀, e_B), Ziel-Sonde und Spalte.
  - **Spalte 2** (Start e_B, e₈, trägt die Phase): Bei gespiegelter Phase heben sich die Teile fast auf. Der Hauptterm ist +0,035, die Einträge ±1/120 der Zeile e₀ und die jetzt besetzte Zeile e_B geben zusammen −0,03. Summe +0,003 (Vorzeichen gemischt).
  - **Spalte 1** (Start e_A, ohne Kern-Anteil): −0,016 in S = −1 und −0,017 in S = +1, negativ in 100 %. Sie entscheidet. Bei den CD-Paaren ist sie +0,007, darum dort X > 0.
  - Im Original ist es umgekehrt: Spalte 2 −0,06 entscheidet, Spalte 1 ist klein (−0,015 / −0,010; CD +0,032).
- **Warum Spalte 1 nicht von der Phase abhängt:** Die beiden Spalten laufen unter i u′ = H u getrennt. Gekoppelt sind sie nur über die Takt-Zeiten (Nullstellen von J). Spalte 1 hängt also nur von (A, B) und den Zeiten t₁, s ab.
- **Zeiten entscheiden das Vorzeichen (numerisch, `k_rest_c.py`):** Spalte 1 echt bis t₁ entwickelt (mit C/t³), dann reine Drehung s und W_B:
  - Original t₁ ≈ 2,42, s ≈ 1,59: negativ für S = ±1, positiv für CD.
  - Gespiegelt t₁ ≈ 1,01, s ≈ 0,75 (Quartile 0,64–1,19): wieder negativ für S = ±1 (−0,015 / −0,017).
  - Bei t₁ = 1,0 und s ≥ 1,2 wäre Spalte 1 für S = ±1 positiv. Das Vorzeichen ist also kein Gesetz, sondern hängt an den Takt-Zeiten. Bei CD trifft das Modell den Wert bei gespiegelter Phase nicht genau (−0,004 gegen +0,007).
- **Exakt (Wolfram, `k_rest_b.wl`):** Gemittelt über gleichverteilte Drehwinkel (reines S-Modell, Mittel-Regel ⟨R(x)ᵀ N R(x)⟩ = (N + AᵀNA)/2) ist der Beitrag von Spalte 1 negativ: −227/13500 für S = −1, −193/13500 für CD und S = +1. Auf dem Gitter ist er in 64–77 % negativ. Ein leichter Hang zu X < 0 ist damit eingebaut, entschieden wird aber an den Zeiten.

## Einordnung
X hat zwei Quellen. Spalte 2 trägt die Startphase über die Kopplung e₀–e₈ (Punkt 86). Spalte 1 trägt die Bahn und die Takt-Zeiten und ist im Mittel leicht negativ. Bei den Treffern (H > 0) überwiegt Spalte 2. Bei gespiegelter Phase heben sich die Teile in Spalte 2 auf, und Spalte 1 entscheidet. Dass sie bei den gespiegelten Zeiten für S = ±1 negativ ist, ist numerisch gezeigt, nicht hergeleitet.

Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H-/k-Nummer.

## Dateien
- `k_rest.py`, `k_rest_out.txt`: Zerlegung von X nach Zeile, Ziel und Spalte, Original gegen gespiegelt.
- `k_rest_c.py`, `k_rest_c_out.txt`: Spalte 1 über Gitter, über t₁ und s.
- `k_rest_b.wl`, `k_rest_b_out.txt`: exakte Mittel je Bahn (Wolfram).
