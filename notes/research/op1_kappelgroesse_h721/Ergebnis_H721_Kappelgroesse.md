---
test: H721
blind: partial
not_blind: [Richtung von H721a und H721c aus der Entartungstabelle vom 15.11. (area_between.py) und der H719-Identität π/4 − 3φ = 3(π/12 − φ) vorhersagbar, beide per algebraischer Identität per Konstruktion wahr, exakte Lage von λ(Ω=γ_M) gegen die nativen Kandidaten war nicht tabelliert]
---
# Ergebnis H721: Kappengröße Ω — die Entartung Ω ↔ λ bleibt ungebrochen; kein nativer Abfluss-Anteil bricht sie (Sonden-Befund)

**31.12.2026. Vorab-Notiz `Vorab_H721_Kappelgroesse.md` (Commit efab255d, vor der Rechnung; keine Kriteriumsänderung, kein Nachtrag nötig). Skript `k996_kappelgroesse.py` (`k996_out.txt`, `k996_daten.json`); Gegenprobe `k996b_gegenprobe.py` (`k996b_out.txt`, `vergleich996.json`, alle Checks OK, Abgleich ≤ 4·10⁻⁵⁰). Status: H721a trägt (nicht blind, Identität), H721b widerlegt (13,14σ gegen κ, 89,02σ gegen 1 − γ_M/4π), H721c trägt (nicht blind, Identität). Gesamt: Entartung ungebrochen, Kappengröße bleibt Setzung.**

**Urteil: trägt teilweise** — H721a und H721c tragen (algebraische Identitäten, nicht blind), H721b ist widerlegt; Gesamtbefund: Entartung ungebrochen (Sonden-Befund).

## Kontrollen

- **Tabellenreplikation (i):** Alle fünf Stützpunkte der Entartungstabelle vom 15.11. (φ = 2/3) reproduziert, max. Abweichung 4,0·10⁻⁵ (within der 4-stelligen Tabellenrundung, Schranke 10⁻⁴); Gegenprobe mit findroot und umgekehrter Traversale identisch.
- **Formidentität (ii):** φ(Ω, 1) = π/4 − Ω/2 exakt (max. 1,3·10⁻⁵¹ über 101 Stützstellen; algebraisch per Kreuzmultiplizieren bewiesen: (π/2−Ω)(2π−Ω/2) = (π/4−Ω/2)(4π−Ω) = π² − (9/4)πΩ + Ω²/2). Die H719-Form und die Entartungsformel sind damit konsistent.
- **Formidentität (iii):** φ(Ω, 0) = φ_B = (π/2−Ω)·2π/(4π−Ω) exakt (0,0).
- **Frame-Übersetzung:** kein Frame-Wechsel gerechnet (alle Größen M-Größen, Wahl in der Vorab-Notiz); die Übersetzung ändert das Urteil nicht (not applicable). Matrix-Zeile „Bargmann-/Berry-Phase der Kern-Konfiguration“ mit diesem PR ergänzt (Status offen).
- **Gegenprobe k996b:** findroot statt Bisektion, analytische statt numerischer Ableitungen, umgekehrte Traversale; Abgleich k996 ↔ k996b ≤ 4·10⁻⁵⁰; Ω(λ=1) analytisch = 2(π/4 − Φ_e) = 6φ exakt bestätigt.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H721a: Ω(λ=1) aus φ(Ω,1) = Φ_e | Ω = 0,2374640442 sr = 6φ exakt (z = 0); σ_Ω = 4,68·10⁻⁶; γ_M liegt 6,9·10⁻⁵ = **14,73σ** daneben (γ_Z ebenso) | \|Ω−6φ\| ≤ 3σ_Ω UND \|Ω−γ_M\| > 3σ_Ω | **trägt** (nicht blind: algebraische Identität, Ω(λ=1) = 2(π/4−Φ_e) = 6φ) |
| H721b: λ(Ω=γ_M) aus φ(γ_M,λ) = Φ_e | λ = 0,997315564048; σ_λ = 1,82·10⁻⁴; gegen κ = 0,9997098769: **13,14σ**; gegen 1 − γ_M/(4π) = 0,9810977: **89,02σ** | eines der nativen λ innerhalb 3σ_λ | **widerlegt** — kein nativer Abfluss-Anteil bricht die Entartung |
| H721c: λ(Ω=6φ) aus φ(6φ,λ) = Φ_e | λ = 1 exakt (\|λ−1\| = 5,4·10⁻⁵¹) | λ = 1 innerhalb 3σ_λ | **trägt** (nicht blind: folgt aus der H719-Identität per Konstruktion) |
| Bericht (kein Kriterium): Ω_ext = 0,237448 sr (CT-001) | \|Ω_ext − 6φ\| = 1,6·10⁻⁵; \|Ω_ext − γ_M\| = 8,5·10⁻⁵ | — | Ω_ext liegt ~5× näher am Kanalwert als am Zählwert |

## Warum es scheitert / trägt

**H721a und H721c tragen per algebraischer Identität, nicht per neuer Information.** φ(Ω, 1) = π/4 − Ω/2 ist exakt (Kontrolle ii), und Φ_e = π/4 − 3θ_e ist per Definition der Messgröße so gebaut, dass Ω(λ=1) = 2(π/4 − Φ_e) = 6θ_e = 6φ und λ(Ω=6φ) = 1 folgen. Der nicht-triviale Gehalt liegt nicht in diesen beiden Teilen, sondern in der Koinzidenz, dass 6θ_e (aus der H158d-Messung) mit dem sechsfach aus PDG-Massen definierten Kanalwert 6φ zusammenfällt (H716, +0,445σ) — das ist Vorwissen aus H716/H720, kein neuer Beweis hier.

**H721b ist der prüfende Kern und widerlegt.** Die Hoffnung, die Entartung in zwei unabhängige Bedingungen zu zerlegen (Ω = γ_M als Flächenquant der r28-Regel plus λ = κ als Kanalverhältnis), ist numerisch ausgeschossen: λ(Ω=γ_M) = 0,9973156 liegt 13,14σ neben κ = 0,9997099 und 89,02σ neben 1 − γ_M/(4π) = 0,9810977. Kein nativer Kandidat des Bestands trifft. Umgekehrt ist Ω = γ_M mit den Daten sehr wohl verträglich — nämlich mit dem Abfluss-Anteil λ = 0,99732 statt λ = 1; nur ist dieser Wert keine native Größe.

**Gesamtbild:** Die Entartung der Kern-Notiz („Beides zusammen ist eine einzige Bedingung, keine zwei unabhängigen Treffer") bleibt bestehen. Die Daten (Φ_e aus H158d) wählen nicht zwischen Ω = γ_M mit λ = 0,99732 und Ω = 6φ mit λ = 1; beide Lesarten reproduzieren den gemessenen Fluss exakt. Die r28-Setzung Ω = γ_M („Kern = Flächenquant des Beobachter-Frames") ist damit weder bestätigt noch widerlegt — sie ist eine von zwei datenverträglichen Punkten auf der Entartungslinie, und kein Strukturparameter des Bestands unterscheidet sie. Die Kappengröße bleibt eine Setzung; die H102-Spannung (κ neben 1 rad) ist unter keiner der beiden Lesarten aufgelöst, nur umparametrisiert.

## Lesart

Die Runde hat die Angriffsfläche präzisiert, nicht verkleinert: Nach H719 (d3-Stränge abgeglichen) und H720 (ρ-Rest kollabiert) ist jetzt auch die Kappengröße quantifiziert als Entartungsproblem Ω ↔ λ mit exakt vermessener Linie. Was bliebe, um sie zu brechen, ist keine Rechnung auf dieser Linie, sondern eine **unabhängige Bedingung an λ oder Ω von außen** — etwa eine Herleitung des Abfluss-Anteils aus der Frame-Struktur (warum sollte der verdrängte Fluss gerade zu λ = 0,99732 oder zu λ = 1 abfließen?) oder eine topologische Festlegung der Kernpaar-Phase (r28: „Phase des Kernpaars, nur mit Vorab-Notiz", bis heute nicht ausgewertet). Beides ist in dieser Runde nicht geleistet; die Runde liefert die exakte Vermessung der Linie, auf der jede solche künftige Bedingung landen muss: Ω(λ=1) = 6φ exakt, λ(Ω=γ_M) = 0,997315564048, und kein nativer Kandidat dazwischen.

Guard: Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt; H102 bleibt eingefroren; CT-002 bleibt placeholder; nichts veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre).

Nächste freie Nummern: H722, k997, v5-r236.
