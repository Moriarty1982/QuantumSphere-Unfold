# Vorab k812 — Extremalkondition am Ziel: argmax_ε B(n_z(ε), ε) (Stufe 3, Route „Ziel-Füllstand“)

**Datum:** 10.12.2026 · **Runde:** v5-r75 (Punkt 129) · **Freie Nummer:** k812
**Anlass:** „weiter“ nach dem k811-Abschluss (ε* = 0.240736559995722 dreibeinig
verifiziert, Commit c9a42b8b). k809 hat die Route „Ruhen am Ziel“ geleert:
B(n_z(ε), ε) = 1 hat über 805 Stützstellen KEINE Wurzel, B ∈ [0.8812, 0.9884].
Die Stützstellen samplen aber die Zweige, selten ihre Ränder — k809 zeigt
eine Obergrenze auf dem Gitter, nicht das Supremum. k812 schärft die Frage
zur Extremalkondition und prüft, ob das Supremum 1 erreicht (Doppeltreffer)
oder deutlich darunter bleibt (k809s Leere strukturell begründet).

## Frage (konditional, kein Fit)

Sei n_z(ε) = floor(4γ_L/ε − τ) = floor(4γ_L/ε + 0.719562) das Intervall, das
das Ziel η_t enthält (k809-Definition; Zweige n = 5..119, Zweig 120 nur der
Punkt ε = ε_lo). Für welche ε ist der Füllstand der Kaskade AM ZIEL maximal —

    ε** = argmax_ε B(n_z(ε), ε)   über ε ∈ [ε_lo, ε*_b]?

**WENN** die Kaskade ε so legt, dass der Füllstand am Ziel maximal ist,
**DANN** ε = ε**. Das ist die vierte, strukturell andere Stufe-3-Route:
k809 fragte Gleichheit (B = 1 am Ziel), k812 fragt das Supremum.

## Warum die Extremalkondition nicht entartet (Vorbetrachtung)

Auf jedem Zweig n_z = n ist f(ε) = B(n, ε); k811 hat für n = 119 gezeigt,
dass B(·, ε) in ε monoton wachsend ist (über die ganze Domain). Der Zweig n
ist (4γ_L/(n+1+τ), 4γ_L/(n+τ)] — er enthält seinen rechten Rand, und dort
gilt x_n = ε(n+τ)/4 = γ_L, d. h. η_e(n) = η_t exakt: das Ziel liegt am
Eintritt von Intervall n. Das Zweig-Supremum ist also der Randwert

    g_n := B(n, 4γ_L/(n+τ)),  n = 6..119,

plus Zweig 5 (rechter Rand 4γ_L/(5+τ) = 1.7425 > ε*_b liegt außerhalb,
trunkiert: Supremum = B(5, ε*_b)), plus der Einzel Punkt f(ε_lo) =
B(120, ε_lo) (n_z = 120 dort). Das globale Maximum ist max über diese
~115 Werte — wohldefiniert und angenommen, sofern die Monotonie pro Zweig
numerisch bestätigt wird (sonst: Verletzung melden und feiner scannen).

## Maschine (unverändert, k771/k804 + k807/k808-Berichtigungen)

Leiter ω_n = 4/(n + τ), τ = −0.719562; m = cosh 2η; Paar-Maschine 2×2
geschlossen K = [[ω², ε], [ε, m²]]; EXAKT-Methode wie k808–k811:
Spaltensummen an den Eintrittspunkten, Ab analytisch
(√(ω²+m²) − (ω+m))/2 am Eintritt, B(n) = (S₁ − S₂)/|Ab| mit
S₁ = Σ_{k≤n} pair(ω_k, m_{n+1}), S₂ = Σ_{k≤n} pair(ω_k, m_n).
SymPy, dps 50, **keine Imports aus k806–k811-Skripten**.

## Definitionsbereich

ε ∈ [ε_lo, ε*_b] mit ε_lo = 4γ_L/(120 + τ) = 0.0625317 (k809 zitiert
0.062538 — Rundungsartefakt im k809-Text) und ε*_b = 1.6244387544
(k807 P2). n_z(ε*_b) = 5, n_z(ε_lo) = 120.

## Prüfungen vor dem Scan (nicht blind, vorab fixiert)

- V1 Reproduktion der k808–k810-Referenzen (tol 5·10⁻⁸):
  B_exakt(15, ½) = 0.94383010; B_exakt(8, 1) = 0.92675020.
- V2 k810-Link (tol 5·10⁻⁸): B_exakt(119, 0.2) = 0.99910751.
- V3 Ab analytisch = pair_eint am Eintritt (Stichproben, ≤ 10⁻²⁰).
- V4 k809-Zweiggrenzen exakt: n_z(½) = 15, n_z(1) = 8, n_z(ε*_b) = 5,
  n_z(ε_lo) = 120.
- V5 k811-Monotonie-Stütze: B(119, ε) wächst in ε auf 9 Stütz-ε
  (Reproduktion der k811-Erkenntnis, sample-basiert).

## Hauptrechnung

- Q1 Zweigzerlegung: für n = 5..119 Zweigintervall, Monotonie-Check
  (5 Stützpunkte je Zweig, Verletzigkeiten werden gemeldet), Zweig-Supremum
  g_n (Randwert bzw. trunkiert B(5, ε*_b)); dazu f(ε_lo) = B(120, ε_lo).
- Q2 Global: ε** = argmax, Wert f(ε**), Abstand zu 1.
  **Auswertungs-Alternativen (vorab fixiert):**
  - f(ε**) < 1 − 10⁻⁹: k809s Route ist nicht nur gitterweise leer, sonder
    strukturell — der Füllstand am Ziel erreicht 1 nirgends; die Bedingung
    „Ziel voll“ und die Maschine sind unverträglich. ε** wird als
    konditionaler Kandidat gebucht (Menü, kein Schließungsanspruch ohne
    strukturelle Identifikation).
  - f(ε**) = 1 (innerhalb 10⁻¹²) an einem Zweigrand: Doppeltreffer —
    an ε** wäre das Ziel-Intervall EXAKT voll (k809-Bedingung) UND
    maximal; ε** wäre der stärkste ε-Kandidat der Session.
- Q3 Skalenvergleich ε** vs. {½, 1, H74, ε*_b, γ_L}; **Anmerkung vorab:**
  ε** = 4γ_L/(n*+τ) liegt automatisch auf der k811-Q3-Schwellenfamilie
  ε_n = 4γ_L/(n+τ) — die Frage ist also, ob n* strukturell ausgezeichnet
  ist (n* vs. 120, 119, 54, 16). Zudem: an ε** liegt η_t exakt am
  Eintritt von Intervall n* (Zweigrand-Konstruktion).
- Q4 Kreuzprobe (deskriptiv): f(ε*) für den k811-Kandidaten ε* —
  n_z(ε*) = 31; B(31, ε*) = ? Verbindet die beiden ε-Kandidaten: wie voll
  ist das Ziel-Intervall, wenn das Leiterende exakt voll ist?
- Q3' (Nachtrag zu k811, deskriptiv): Kettenbruchzerlegung von
  ε* = 0.240736559995722 — Konvergenten und Lage der k811-Klammerwerte
  (6/25, 13/54). Erwartung aus der Wolfram-Runde: die Klammer ist genau
  das benachbarte Konvergentenpaar; große Teilnenner werden gemeldet.

## Grenzen

n ≤ 120 (N_MAX); B jenseits von N_MAX nicht untersucht; Monotonie pro
Zweig nur sample-basiert (5 Punkte); ε** erbt die Zweigrand-Struktur
(η_t am Eintritt) — die Extremalbedingung ist äquivalent zur Wahl des
Eintritts-Intervalls mit maximalem Füllstand, nicht ein unabhängiges
neues Prinzip.

## Buchführung

Keine Vorhersage berührt, Register v5.12.0 unverändert; H-Nummer erst bei
struktureller Identifikation von n*/ε**. Protokoll:
`run/k812_extremum_am_ziel_out.txt`. Nächste freie Nummern danach: H545,
k813, Punkt 130.
