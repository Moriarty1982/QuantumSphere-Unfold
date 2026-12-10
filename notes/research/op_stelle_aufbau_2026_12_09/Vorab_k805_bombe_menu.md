# Vorab-Notiz k805 — Die Bombe am Halo-Sandwich (Menü-Test, Stufe 1)

**Status:** Vorab-Protokoll, fixiert VOR dem ersten Lauf (Hausstil, vgl. H161).
**Runde:** v5-r68, Punkt 122. **Basis:** k804 (v5-r67, Punkt 121), H161, H309, H310, H74, k771–k802.
**RAM-Check:** 11,0 / 31,1 GB frei (vor dem Lauf gemessen).

---

## 1. Gegenstand

Erster Bombe-Lauf: Das Turing-Bombe-Verfahren (Testen/Konsistenz statt Lesen/Speichern,
beschlossen in der Menü-Runde) wird auf das Halo-Sandwich am Ziel η_t angewandt.
Das Menü wird aus dokumentierten Bauteilen aufgebaut; die Maschine testet
Konfigurationen durch Schleifen-Konsistenz (Ausschluss durch Widerspruch, nicht
Minimum-Suche — umgeht die k771-Monotonie legal, weil nichts minimiert wird).

**Menü-Tabelle (Bauteil → Rolle):**

| Bombe-Bauteil | Unser Bauteil | Quelle |
|---|---|---|
| Crib (Klartext-Fenster) | Objekt, Ausdehnung x_t = sech 2η_t = 0.5362790 | k799/H74-Konvention |
| Walzen-Kanten | Parität YY = XX ⊕ ZZ ⊕ 1 (ungerade, c=1) | H161 (4096/4096 dokumentiert) |
| Hauptschleife | H309-Sechserzyklus (01)(12)(02)×2, nur Klasse 1 | H309 |
| Diagonalbrett | H161-K-e: Antipoden-Möbius-Boost | H161 |
| Umkehrwalze | fixpunktfreie Involution z ↦ −z (Spinor 2π = −ψ) | Spinor-Bauteil |
| Einstellungen (Rotoren) | (h, ε) via H310-Übergabegleichung | H310 (exakt, Wolfram) |
| Stop (erlaubte Einstellung) | Kanalquantelung + Ausschlussregeln | diese Runde |

## 2. Vorab-Protokoll D1–D10

- **D1 (Menükanten):** H161-Parität YY = XX ⊕ ZZ ⊕ 1, c = 1, ungerade — als
  Kanalzahl-Test (Selbstverlinkungs-Parität).
- **D2 (Hauptschleife):** H309-Sechserzyklus (01)(12)(02)×2, nur Klasse-1-Inhalte;
  Zopf Δ² = (σ₁σ₂)³, Δ Ordnung 4, σ₁σ₂ Ordnung 6 — zitiert (Wolfram-dokumentiert),
  nicht neu gerechnet.
- **D3 (Stopgleichung):** H310-Übergabegleichung exakt, transponiert:
  2cos a = λ(π − 2a + Δφ + 2πn) ⟺ cos a = λ(π/2 − a + Δφ/2 + πn),
  a ∈ (0,π) Treffwinkel, n ∈ ℕ₀ Kanalzahl, λ Kennzahl.
- **D4 (Flip-Konventionen, ZWEI vorab fixiert):**
  (i) Δφ = π — ein Flip je Umlauf (Umkehrwalze wirkt nur am Deckel);
  (ii) Δφ = 0 — zwei Flips je Umlauf (am Deckel UND am Objekt, netto identisch).
  Die Paritäts-Aussage (D1) entscheidet; keine dritte Konvention wird getestet.
- **D5 (Selbstverlinkungs-Ausschluss):** Fixpunktfreiheit (Umkehrwalze): der
  Treffpunkt darf nicht am Start liegen: a ≡ 0 (mod 2π) ausgeschlossen.
  Die H309-π/6-Laten (Sechserlager, Kopf auf Kopf) sind Kopf-Kopf, NICHT
  Selbst-Link — sie werden als sekundäre Schicht ausgegeben, ohne auszuschließen.
- **D6 (Paritätstest):** Kanalzahl je Konfiguration muss ungerade sein (D1).
- **D7 (Deckel):** ε_max = ½ sinh² 2η_t = 1.23856 (H74-Konvention, vorab);
  Var-b-Deckel 1.62444 als zweiter vorab fixierter Deckel.
- **D8 (Objekt):** x_t = sech 2η_t = 0.5362790.
- **D9 (Blindheit):** Stop-Listen werden NUR aus D3–D5 berechnet. Der
  Fenstervergleich (x_t < h < ε_max) und der η_t-Vergleich erfolgen ERST NACH
  der Stop-Liste. Look-elsewhere: alle Stops zählen; strukturelle Treffer
  (λ-freie Identitäten) werden als strukturell deklariert, nicht als η_t-Funde.
- **D10 (Buchführung):** Erkundungsrunde, keine H-Nummer. Vorab-Notiz wird VOR
  dem ersten Lauf committet.

## 3. Transpositionen (vorab fixiert)

- **Lesung A (Abfluss-Quotient):** λ = x_t/h — Objekt-Ausdehnung je Halo-Größe.
  Stops in h = x_t/λ. Fenster: h ∈ (0.53628, 1.23856) ⟺ λ ∈ (0.4330, 1].
- **Lesung B (Phasen-Schlupf):** λ_B = (γ_L − 1)/ω_V(η_t) = 0.8647011/1.7741949
  = 0.48741 — Halo-Frequenz = dokumentierter Vermittler (m = ω_T), Phasen-Schlupf
  je Umlauf. Einzelkonfigurations-Test (kein Freiparameter).

## 4. Vorab-Handrechnung (Prognose — das Skript bestätigt oder widerlegt)

- Δφ = 0, n = 0: f(π/2) = 0 EXAKT für ALLE λ (struktureller Kanal am
  Viertelpunkt — die ℤ₄-Position).
- f(0) = 0-Grenze (Selbstverlinkungs-Geburt): λ = 2/π = 0.63662
  → h = x_t·π/2 = 0.84246 — LIEGT IM FENSTER (wenn Lesung A stimmt).
- λ = 1: f′ = −sin a + λ ≥ 0 mit f′(π/2) = 0 — Tripel-Merger der n=0-Wurzeln
  am Viertelpunkt; degenerierter Stop an der Objektgrenze h = x_t (strukturell,
  unabhängig von Lesung A). Vgl. H310 „eigene Spur bei 1 (exakt)".
- Fenster λ ∈ (0.4330, 1]: Δφ=0 → Kanalzahl 1 (λ < 2/π) bzw. 3 (2/π < λ < 1)
  — DURCHWEG UNGERADE ✓ (H161 hält im ganzen Fenster);
  Δφ=π → f(a) = cos a − λ(π − a + πn): Null Kanäle im Fenster
  → **Ein-Flip-Lesung wird durch das Menü ausgeschlossen.**
- n ≥ 1-Grenzen: λ_b(n) = 1/(π(n + 1/2)) (Δφ=0) bzw. 1/(π(n+1)) (Δφ=π);
  Tangenzen λ_crit(n) via Bisektion auf √(1−λ²) = λ(π(n+½) + Δφ/2 − arcsin λ).
- **Erwartetes Urteil:** Menü selektiert Zwei-Flip; konsistenter Treffpunkt exakt
  auf dem Viertelpunkt a = π/2 (ℤ₄); interner Selbstverlinkungs-Stop bei
  h = π·x_t/2 ≈ 0.8425 im Fenster; Merger an der Objektgrenze (λ=1);
  **kein Pinning von h in Stufe 1** — das Menü zertifiziert/klassifiziert;
  Pinning braucht Stufe 2 (hydrostatische Balance, Stationarität Zufluss=Abfluss).

## 5. Numerik

- Grid-Scan: numpy, a-Grid 2001 Punkte auf (0,π), λ-Grid 0.01–4 (~800 Punkte),
  n ≤ 60; Wurzelfinding per Vorzeichenwechsel + Bisektion; exakte π/2-Wurzel
  für (Δφ=0, n=0) separat gehandhabt.
- Präzision: mpmath dps 30 für Tangenzen, Grenzen und V0-Identitäten.
- Extremstellen: zentrale Differenz + Bisektion (Hauskonvention).
- Output: `run/k805_out.txt` (vollständig), Konsole nur Tail.

## 6. V0-Kontrollen (vorab festgelegt)

1. f(π/2) = 0 exakt (Δφ=0, n=0) — bis 1e-30.
2. Tripel-Merger bei λ=1: f′(π/2) = 0, Wurzelzahl springt 3 → 1.
3. Tangenzen λ_crit(n) hochpräzise (Bisektion, dps 30).
4. Flip-Arithmetik: 2 Flips ≡ Identität; 2 Rundläufe = 4π = ℤ₄-Identität —
   konsistent mit H309 (Δ Ordnung 4, zitiert).
5. H310-Strukturanker: ungerade Kanalzahlen + diskrete Schwellen (Form-Anker,
   KEIN Zahlenvergleich — die H310-Zahlen gelten für die Tape-Geometrie, nicht
   für die Transposition).
