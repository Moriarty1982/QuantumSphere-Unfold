# Ergebnis H455 · Legt ein Sektor-Transport aus dem Bestand die Wahl t = 0 (Bit B4) fest?

Datum 05.12.2026. Vorab: `Vorab_H455.md` (Commit f89083a2, vor der Rechnung, unverändert). Rechnung `k685_t_null_h455.py` → `k685_out.txt` (importiert k683 und k684 ohne deren Ausgaben); exakte Gegenprobe
`k685b_gegenprobe.wl` → `k685b_out.txt` (Wolfram, zwei zustandslose Läufe unter 60 s: Lauf 1 alles außer B0; Lauf 2 nur B0, nachdem im ersten Lauf ein Slot im `Select` fehlte und B0 leere Listen gab; Warnung `Symbol::undefined2` nur wegen lokaler Namen).
Python und Wolfram stimmen überein (C-Spiegel und J_B auf den 12 Konfigurationen, t-Erhaltung, L_j auf ψ, Brannen-Versatz und S8 der Variante Ca). Nicht in Wolfram wiederholt: Rest der H430-Regeln im Bild (Spektrum, F′, Bahn), Prüfgleichung bei x = φ, Lage a(φ), edge, s_b (nur Python, k683-Maschinerie).

## Urteilsvorschlag (Regel der Vorab-Notiz): widerlegt

K3 ist in der regelkovarianten Lesart verletzt (t = 2 statt 0), und K2 ist ohne neue Lesart nicht erfüllbar: Jeder zulässige Kandidat erhält t, bildet es also nur durch; eindeutig wird t erst mit zwei Wahlen im Re-Sektor (Kopien-Index statt Massenrang, dazu S8-Lesart), und t = 0 entsteht nur mit der S8-Lesart „Im“ (fester Wert −1), also mit genau der freien S8-Wahl, die K2 ausschließt. B4 bleibt. Seed-Liste **gleich (6 Zahlen, 1 Bit, 9 Setzungen)**; nicht angefasst. Entscheidung beim Autor.

## Urteil: widerlegt

Nach der Regel der Vorab-Notiz: K2 und K3 sind nicht erfüllt, K1 nur im weiten Sinn (T_a innerhalb eines Sektors, T_b nur für den Winkel, T_c nur mit der neuen Setzung N-T, T_d unzulässig, T_e Setzung), K4 erfüllt, aber leer.
Der Kernbefund ist einfacher als die Frage: Jeder zulässige Transport erhält t. Ein Transport kann t deshalb nicht festlegen, er reicht nur weiter, was der Re-Sektor selbst mitbringt. Was t entscheidet, sind zwei Lesarten im Re-Sektor, die der Bestand offen lässt: S8 als fester Wert (Im) oder als Ablesung (R), und Kopie nach Index oder nach Massenrang auf F′ (Index + S8-Im: t = 0; Index + S8-R: t = 2; Rang + S8-R: t ∈ {0, 2}; Rang + S8-Im: keine Klasse). Die Einordnung „Rang + S8-R ist regelkovariant“ ist eine Lesart, kein Befund.
Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 9 Setzungen).** B4 bleibt; der Hebel für B4 ist die S8-Lesart im Re-Sektor, nicht ein Transport zwischen den Sektoren.

## Befunde (Zahlen)
Konkretisierung der Kandidaten (jeweils aus dem Bestand; was sich nicht ohne Zusatz konkretisieren lässt, ist als solches benannt): T_a = Konjugation C = diag(1⁸, −1⁸) (u(θ,q) ↦ u(−θ,q)) mit k ↦ −k; T_b = nur die Winkelabbildung δ_Re = θ_Im/2 mit θ_Im = π/6 − x; T_c = S = L_j auf ψ = c_Im + c_Re·j (E2); T_d = J_B = L8·C als 16×16-Matrix; T_e = gleiches x, Identität. Der Sektor-Teil „Re wiederholt Im“ ist die Variante Ca aus H453 (Brannen-Versatz (1,1,1), Zweig +, entweder Kopie c_F = 2 = „Index“ oder leichteste Re-Generation = „Rang“; S8 in Lesart Im oder R).

**A · Überführen die Kandidaten die H430-Regeln in die Re-Regeln?** (12 Re-Konfigurationen (s_Re, Reihenfolge, j), δ₀ = π/12.)
- Referenz: Spektrum von C_g(x) = Kopien-Massen bei allen x = ±θ_c Rest ≤ 1,2·10⁻¹⁵, F′ trägt immer eine Kopie, Bahn τᵏK₀ = K_k nur für Reihenfolge g (Rest 10⁻¹⁶, sonst 1,5–1,7).
- **T_a:** exakte Symmetrie der Re-Felder (Rest 1,7·10⁻¹⁵, Wolfram exakt): (s, o, j) ↦ (−s, flip, −j); **t bleibt erhalten, ε kehrt sich um**; die S8-Ablesung der Kopie 0 kehrt das Vorzeichen um (12 von 12). T_a wirkt aber innerhalb eines Sektors (H426: (c, δ) ↦ (−c, −δ) ist eine Symmetrie der Kette), nicht von Im nach Re. Z01 geht in den K-Spiegel (s = −1, g⁻¹, j = 0) über, ebenfalls t = 0.
- **T_b:** Spektrum-, F′- und Bahn-Rest 10⁻¹⁵ bei x = 0 und bei x = φ (Winkel δ = π/12 − φ/2); die Prüfgleichung H449/H452 ist bei x = 0 exakt, bei x = φ nicht (Rest 0,118453 = |cos 6δ|). T_b trägt nur den Winkel, keine diskreten Daten (s, Reihenfolge, j, c_F, S8). Lesart C1, nicht Satz (H452, H433).
- **T_c (E2):** L_j ψ = conj(c_Re) + conj(c_Im)·j (Wolfram symbolisch; ebenso E1 mit Ad(k)): beide Koeffizienten werden konjugiert. H281 legt nicht fest, ob dabei der Generationsfaktor 2πk/3 mitläuft; zwei Konkretisierungen: T_c-δ (nur der Sektorkoeffizient: (s, o, j) ↦ (−s, o, j), **neue Setzung (N-T)**, nicht aus dem Bestand) und T_c-K (alle Phasen: gleich T_a). In beiden bleibt t erhalten. Wie die Z₃-Daten der Generationen mitwandern, kommt in H281 nicht vor: nicht aus dem Bestand konkretisierbar.
- **T_d:** J_B u(θ,q) = u(−θ − π/2, q) (Wolfram exakt), J_B² = 1, Kern 1 ↔ e8. Nur 6 von 12 Konfigurationen haben ein Bild in der Familie (alle mit s = −1, mit anderem t: 0→2, 2→1, 1→0, 0→1, 1→2, 2→0); die 6 mit s = +1 (der Zweig des Im-Baums δ_I = +π/12, H426) haben kein Bild (nächster Rest 0,518). J_B ist Zeitumkehr mal Verschiebung um I, kein Sektortausch. **Nicht zulässig.**
- **T_e:** Identität; H273/H291 führen den gemeinsamen Versatz als Setzung (Phase e^{iφ} auf ℂ⁷ bei festem Kern). Er erhält t, zählt nicht für „trägt“.

**B · Bild der Im-Konfiguration im Re-Sektor** (Variante Ca, Reihenfolge g, s_Re = +1; Brannen-Versatz (1,1,1) folgt exakt für jedes j aus θ_k = 30° + 120°(k + j), x = θ₂):

| Lesart der Übertragung | S8-Im (fester Wert −1) | S8-R (Re-Ablesung) |
|---|---|---|
| Index (c_F = 2) | j = 0, **t = 0** | j = 1, **t = 2** |
| Rang (leichteste auf F′) | keine Klasse | j ∈ {0, 1}, t ∈ {0, 2} |

Alle zulässigen Kandidaten (T_a, T_b, T_c-δ, T_e) liefern je Lesart dieselbe t-Menge, weil jeder t erhält; sie unterscheiden sich nur in s und ε (T_a: s = −1, ε = −1; T_b/T_e: +1, +1; T_c-δ: −1, +1). Keiner wählt zwischen den Lesarten. Regelkovariant (S8 ist im Im-Sektor eine Ablesung, H325/H427, also im Re-Sektor die Re-Ablesung; „Elektron = leichteste auf F′“, H174, also Rang) ist (Rang, S8-R): **t ∈ {0, 2}, nicht eindeutig**.

**C · Lage, j_eff, s_b.** t = 0, ε = + (T_b, T_e) und t = 0, ε = − mit s = −1 (T_a): j_eff = 0, a(φ) = −31,1338° = Z01, s_b = +1. t = 2: j_eff = 1 (T_b, T_e: a = +88,8662°, kein Z01, s_b keiner), T_a: j_eff = 2 (+88,8662°), T_c-δ: t = 0 gibt a = +91,1338° (kein Z01), t = 2 gibt a = −148,8662° (s_b = −1, Partner). T_c-δ trifft Z01 in keiner Lesart. H454: a₀ der Bilder t = 0, ε = +: 30°; t = 2, ε = +: −90°.

**D · Kontrolle.** H453 Variante Ca reproduziert: S8-Im j = 0 (j_eff = 0, Z01, s_b = +1), S8-R j = 1 (j_eff = 1, kein Z01); Wolfram exakt: S8-Im verlangt sign(x) = −1 (nur j = 0), S8-R sign(x) = sign(θ₀) (nur j = 1).

## Kriterien
- **K1 nicht erfüllt im strengen Sinn, nur im weiten Sinn.** Eine exakte Symmetrie *zwischen* den Sektor-Regeln aus dem Bestand gibt es nicht: T_a ist exakt (1,7·10⁻¹⁵), wirkt aber innerhalb eines Sektors; T_b ist für Spektrum, F′, Bahn exakt, trägt nur den Winkel und verletzt die Prüfgleichung bei x = φ; T_c ist nur mit (N-T) konkretisierbar; T_d ist keine Abbildung der Familie; T_e ist Setzung. Weit gelesen (exakte Symmetrie der Re-Regeln): T_a und T_b.
- **K2 nicht erfüllt.** Jeder zulässige Kandidat erhält t. Die Klasse im Re-Sektor ist die, die der Sektor-Teil mitbringt: regelkovariant (Rang, S8-R) t ∈ {0, 2}; eindeutig nur mit Index plus einer S8-Wahl.
- **K3 nicht erfüllt.** t = 0 nur in (Index, S8-Im) (freie S8-Wahl) und als eine von zwei Möglichkeiten in (Rang, S8-R); (Index, S8-R) gibt t = 2 (j_eff = 1, kein Z01).
- **K4 erfüllt, aber leer.** Alle zulässigen Kandidaten geben je Lesart dasselbe t, weil alle t erhalten; das ist keine gemeinsame Festlegung, sondern Folge davon, dass keiner t bestimmt.

## Hergeleitet, gesetzt, nachträglich, nicht blind
- **Hergeleitet:** (1) C-Spiegel: (s, o, j) ↦ (−s, flip, −j) mit t erhalten, ε gekehrt (exakt). (2) L_j ψ = (conj c_Re, conj c_Im) (exakt). (3) J_B = Spiegelung θ ↦ −θ − π/2 auf den Feldern, bildet nur die s = −1-Hälfte der Familie ab und ändert t. (4) Winkel-Abbildung T_b erfüllt die H430-Regeln bei jedem x, die Prüfgleichung nur bei x = 0. (5) Variante Ca: Brannen-Versatz (1,1,1) für jedes j, S8-Im ⇒ j = 0, S8-R ⇒ j = 1 (exakt).
- **Gesetzt / benannt:** (N1) aus H453; **(N-T)** für T_c-δ (Generationsfaktor unberührt); die Wahl des Sektor-Teils (Index oder Rang) und der S8-Lesart; H273-Versatz (T_e) als Setzung.
- **Nachträglich gefunden:** dass alle Kandidaten t erhalten und J_B nur die Hälfte s = −1 der Familie trägt, wurde in der Auswertung bemerkt; ebenso, dass die Konjugation durch L_j beide Koeffizienten trifft (die erste Überschlagung nahm einen an und wurde vor dem Lauf berichtigt).
- **Nicht blind:** weitgehend. H453 zeigte schon, dass „Re wiederholt Im“ mit S8-Im t = 0 und mit S8-R t = 2 gibt; neu ist, dass die Bestands-Abbildungen daran nichts ändern (t-Erhaltung) und dass die regelkovariante Lesart t ∈ {0, 2} lässt.
- **Grenzen:** Das Re-Spektrum 1 + √2 cos θ_k ist die Übertragung der Im-Formel, nicht an Daten geprüft. Lage, edge, s_b und Prüfgleichung bei x = φ nur Python. Ob „Rang“ oder „Index“ die treue Übertragung ist, entscheidet der Bestand nicht; ich habe Rang als Regel (H174) und Index als Folgeeigenschaft gelesen, das ist ein Urteil, kein Beleg.

## Seed-Liste
Gleich: 6 Zahlen, 1 Bit (B4), 9 Setzungen. B4 wird nicht gestrichen; es entsteht keine neue Zahl. Ehrlich vermerkt: Wer S8-Im im Re-Sektor wählt, setzt dort neu eine Wahl (Vorzeichen −1) und tauscht B4 gegen sie; das senkt die Liste nicht (Umbenennen zählt nicht). `Seed_Liste.md`, Wiki und PRs sind nicht angefasst.
