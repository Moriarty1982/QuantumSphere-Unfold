# Ergebnis H245 (k462): ℤ₆ = ℤ₃ × ℤ₂ und das Zweigvorzeichen

**Datum:** 2026-11-28. **Vorab:** `Vorab_H245_Z6_Zweig.md` (Commit d9ab279, vor der Rechnung). **Urteil: trägt** (nach den Vorab-Kriterien).
A bis D waren vorab analytisch absehbar (**nicht blind**), blind war nur die Zufallskontrolle E.

In Kurzform:
- Das ℤ₂ von ℤ₆ ist die Gegenphase. Auf dem Spektralparameter ist das die Spiegelung δ → π/3 − δ, die cos 3δ umdreht.
- Das Zweigvorzeichen muss nicht gesetzt werden. Es folgt aus zwei Gültigkeitsbedingungen, die das ℤ₂ brechen und die ohnehin im Modell stehen:
  - **Im-Sektor:** alle Wurzeln der geladenen Leptonen ≥ 0. Mit Koide in physikalischen Wurzeln √m ist das eine Folge der Messgröße.
  - **Re-Sektor:** neutrale Form N̂ reell (Setzung aus H173).
- Zusätzlich folgt φ > 0, also gleich gerichtete Versätze. Das ließ H222 offen.

## Rechnung
- Python `k462_test_h245.py` → `k462_out.txt` (Maschinerie k370).
- Wolfram `k462b_gegenprobe.wl` → `k462b_out.txt`, exakt und ohne Warnungen.
- Python und Wolfram stimmen überein. Qiskit ist nicht einschlägig.

## Befunde
| Teil | Ergebnis | Status |
|---|---|---|
| A | b² = cos δ (cos δ − √3 sin δ)/2 ≥ 0 genau für δ ∈ [0, π/6]; von π/6 ∓ φ ist nur π/6 − \|φ\| reell (bei φ = x: b² = +0,0350 gegen −0,0335) | gilt (nicht blind, H173) |
| B | alle Wurzeln ≥ 0 genau für δ ∈ [0, π/12]; bei π/12 verschwindet eine Wurzel ((3+√3)/2, 0, (3−√3)/2) | gilt (nicht blind) |
| C | φ ∈ [0,01; 0,06]: in beiden Sektoren genau der Datenzweig. φ ∈ [−0,06; −0,01]: im Im-Sektor kein zulässiger Zweig, also ist φ > 0 erzwungen | gilt (nicht blind) |
| D | J (Sektortausch) bildet jeden Zweig auf den gleichnamigen ab, cos 3δ ist invariant (exakt). J überträgt das Vorzeichen, legt es aber nicht fest | gilt (nicht blind) |
| E | Von 128 Bedingungsregeln (Wurzel-Vorzeichenmuster je Sektor, N̂ reell ein/aus) wählt genau **eine** die Datenzweige und schließt φ < 0 aus: Im (+,+,+), Re (−,+,+) mit N̂ reell, also die Regel aus H245. Anteil 0,0078 | ≤ 0,1, **blind** |
| F | v₀ (in Phase) hat (2/3, 1/6, 1/6), also ℤ₂-gerade; die θ₁₃-Muster (gegenphasig) haben (0, ½, ½), also ℤ₂-ungerade | gilt (nicht blind, H244) |

- **Spiegelung:**
  - Unter δ → δ + π/3 gehen die Wurzeln in 2 − r über (exakt), und cos 3δ wechselt das Vorzeichen.
  - Das Produkt der Wurzeln ist −½ + cos 3δ/√2, also die Determinante aus H222.
  - Positivität und Realität sind nicht spiegelinvariant; sie brechen das ℤ₂ und wählen damit den Zweig.
- **Nur Bericht:**
  - Der verworfene Im-Zweig hat bei φ = x eine negative Wurzel (−0,379). Mit Beträgen gerechnet gäbe er Koide 0,4247 statt 2/3. Er widerspricht also der
    gemessenen Koide-Beziehung in physikalischen Massen.
  - Im Re-Sektor haben beide Zweige eine negative Wurzel (wie H222 (ii)); dort entscheidet nur die Realität von N̂.
- **Bäume am Rand:** Beide Bäume liegen am Rand ihres gültigen Bereichs. Im Im-Sektor ist das π/12, wo das leichteste geladene Lepton am Baum masselos ist.
  Im Re-Sektor ist es π/6, wo b = 0 und die Mischung tribimaximal ist. Der Versatz φ > 0 führt in beide Bereiche hinein.

## Hergeleitet, gesetzt, nicht blind, nachträglich
- **Hergeleitet (exakt):**
  - die Bereiche [0, π/6] und [0, π/12];
  - die Spiegelung r → 2 − r und das Vorzeichen von cos 3δ;
  - die Invarianz unter J;
  - die Zweigwahl für φ > 0 und der Ausschluss von φ < 0.
- **Gesetzt bzw. Eingabe:**
  - N̂ reell (H173, bestehende Setzung).
  - Wurzeln der geladenen Leptonen ≥ 0. Das ist die übliche Lesart √m ≥ 0, unter der die gemessene Koide-Beziehung gilt; damit ist es keine neue Setzung.
  - Zirkulantensektor, Baumniveau, K = ⅔, gemeinsame Drehung φ (H221).
- **Nicht blind:** A bis D und F. Blind ist nur E.
- **Was sich ändert:** Die Setzung q < 0 aus H222 wird durch die zwei Gültigkeitsbedingungen ersetzt. Dabei entsteht keine neue Setzung: N̂ reell war schon
  gesetzt, √m ≥ 0 ist die Lesart der Messgröße. Ob das Vorzeichen damit als hergeleitet gilt, entscheidet der Autor (Entscheidung vom 28.11., 03:27:
  „Vorzeichen = Setzung“).
- **Nachträglich:** Beide Bäume sitzen am Rand ihres Bereichs; am Im-Baum ist eine Wurzel null.

## Folgen
- Kein früheres Urteil kippt. H222 bleibt richtig: Die Regel „größeres cos 3δ“ fällt in beiden Sektoren mit den Gültigkeitsbedingungen zusammen.
  H222 (i) ist jetzt beantwortet, φ > 0 folgt.
- φ selbst bleibt offen; die φ-Ruheregel ist unberührt.
- OP4 bleibt offen.
- J ist nicht das ℤ₂ der Zweigwahl (D). Das stimmt mit k436 überein: J legt das Vorzeichen nicht fest.

## Entscheidung des Autors (Nachtrag 28.11.2026, 22:37)
Marc wählte „Als Folge führen“. Das Zweigvorzeichen (cos 3δ, H222) gilt ab jetzt als **Folge** der Gültigkeitsbedingungen √m ≥ 0 (Im-Sektor) und
N̂ reell (Re-Sektor, H173). Die Setzung q < 0 entfällt als eigene Setzung, und φ > 0 folgt mit. Damit ist die Entscheidung vom 28.11., 03:27
(„Vorzeichen = Setzung“) abgelöst.
- Veröffentlichte Fassungen und bestehende Runden werden nicht umgeschrieben (append-only). Das Vorhersage-Register (r75) wird in der nächsten
  Companion-Runde bzw. Version nachgezogen.
- φ selbst bleibt die einzige Messzahl des Leptonbilds.

