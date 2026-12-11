# Ergebnis H551 (k820): Die Monodromie wirkt auf Zustände als d(±π); sie wählt kein k

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H551_Zustandswirkung_der_Monodromie.md` (Commit d99c1aad, vor der Rechnung, unverändert).
Rechnung `k820_test_h551.py` → `k820_out.txt` (Python/sympy exakt, 35 von 35 Kontrollen bestanden), Gegenprobe
`k820b_k821b_gegenprobe.wl` → `k820b_k821b_out.txt` (Wolfram, stimmt überein). Rechnung Claude Sonnet (Subagent); Hypothese, Kriterium,
Gegenprobe und Urteil Claude Fable 5.2. Freier Arbeitsspeicher 16 GB. Nicht blind: die Erwartungen standen in der Vorab-Notiz und sind eingetroffen.

## Urteil: trägt teilweise
H551a erfüllt, H551b nicht erfüllt, H551c erfüllt (Urteilsregel der Vorab-Notiz: nur a ⇒ trägt teilweise).

## Ergebnis
**Teil a (welcher Operator).** Adjungierte Wirkung und induzierte Wirkung X ⊗ X auf span{CC, AA}:

| X | det | Ad(i) | Ad(j) | Ad(k) | e₊ ↦ | auf (CC, AA) | (1) j ↦ −j | (2) e₊ ↔ e₋ | (3) CC ↔ AA | (4) stetig als Lift von Ad_d(θ) |
|---|---|---|---|---|---|---|---|---|---|---|
| ±k | −1 | −i | −j | +k | e₋ | Einheit | ja | ja | nein | nein |
| ±d(π) = ∓i, ±d(−π) | +1 | +i | −j | −k | e₋ | σ_x | ja | ja | ja | ja |
| ±j | −1 | −i | +j | −k | e₊ | σ_x | nein | nein | ja | nein |

Die Gleichung Ad_X = Ad_d(π) mit det X = 1 hat genau die Lösungen X = ±d(π). Nur diese Klasse erfüllt alle vier Bedingungen. Die
Blattvertauschung k (k776 P2, „Konjugation mit k“) hat det −1, kehrt i um und wirkt auf dem Paarraum als Einheit; sie ist als
Zustandswirkung nicht die Monodromie aus k778 (σ_x auf dem Paarraum). Zur Vorab-Notiz: j erfüllt (3), aber nicht (1) und (2) (die
Vorab-Notiz hatte für j (1) bis (3) erwartet; das war falsch, j lässt sich selbst fest).

**Teil b (Auswahl von k).** T = d(±π)·d(2πk), ψ₀ im Kern von j + s·i (s = +1: A, s = −1: C). Für alle k = 1…8 und beide s gleich:

| Zustand | 1 Umlauf | 2 Umläufe | 4 Umläufe |
|---|---|---|---|
| Strangvektor ψ₀ | anderer Strang (A ↔ C) | −ψ₀ | ψ₀ |
| Paarzustand ψ₀ ⊗ ψ₀ | anderer (AA ↔ CC) | zurück | zurück |
| B₊ | fest | fest | fest |
| B₋ | −B₋ | fest | fest |

Keine Abhängigkeit von k. k = 3 wird nicht ausgeschlossen, k = 4 nicht ausgezeichnet.

**Teil c (Drehsinn).** Ad_X(i) = +i und Ad_X(j + s·i) = −j + s·i = −u_eff(−s) mit der gespiegelten Spiegelrichtung. Der Drehsinn bleibt
fest, der ruhende Strang der Familie s geht auf den der anderen Spiegelrichtung. Ruhender Paarzustand: s = +1: AA, s = −1: CC. B₊ und B₋
sind Überlagerungen beider.

## Lesart
- **Hergeleitet (exakt):** Unter den geprüften Kandidaten ist die Zustandswirkung der Monodromie eindeutig d(±π) (Vorzeichen frei). Sie
  ist der Lift der Kräuselungs-Familie Ad_d(θ) aus k787 P1 und gibt auf dem Paarraum genau σ_x aus k778.
- **Präzisierung zu H549 (k818):** Der Befund „mit der Blattvertauschung und s = +1 kehrt der Vektor für k ungerade zurück“ benutzte k
  als Zustandswirkung. k ist kein stetig erreichbarer Lift und gibt auf dem Paarraum nicht σ_x. Mit der richtigen Wirkung d(±π) gibt es
  keine Aussage über k. Das Urteil zu H549 (widerlegt) bleibt, der Befund „k ungerade“ entfällt als Einwand gegen die Kette.
- **Präzisierung zu H547:** Der dort vermerkte Unterschied k776 P2 gegen k787 P1 ist damit entschieden: für Zustände gilt k787 P1.
- **Gesetzt bleibt:** die Auswahl k = 4 (m_W-Fenster, rückwärts bestimmt), die Identifikation Strang-Raum ↔ Paarraum (I1) und der
  Drehsinn s (H540). Teil c zeigt nur, dass die Monodromie s nicht ändert, nicht welches s gilt.

## Kontrollen und Grenzen
Frame und Versatz: rahmenfreie Wandalgebra, keine Frame-Abbildung, das Fenster ging in kein Kriterium ein. Kandidatenliste endlich
(±k, ±d(±π), ±j, ±i); Bedingung (4) ist über die volle Lösungsmenge von Ad_X = Ad_d(π) geprüft. Paarwirkung als X ⊗ X gesetzt (I1).

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. OP1 offen.
