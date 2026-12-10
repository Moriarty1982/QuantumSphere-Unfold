# Vorab-Notiz k806 — Die Bombe als Waage: Hydrostatik + Stationarität (Stufe 2)

**Status:** Vorab-Protokoll, fixiert VOR dem ersten Lauf (Hausstil, vgl. k805).
**Runde:** v5-r69, Punkt 123. **Basis:** k805 (v5-r68, Punkt 122), k804, k774/k771,
k800-Gate, H74. **RAM-Check:** 11,2 / 31,1 GB frei (vor dem Lauf gemessen).

---

## 1. Gegenstand

Stufe 2 der Bombe: Nachdem Stufe 1 (k805) die Zwei-Flip-Konvention selektiert und
das Fenster als ruhige ungerade Kanalzone zertifiziert hat (kein Pinning von h),
prüft Stufe 2 die hydrostatische Balance („P_Objekt − P_Deckel = W_Halo") und die
Stationarität („Zuflussrate = Abflussrate") auf der dokumentierten k771/k804-
Maschine — Ausschluss/Lagrange am Deckel statt Innen-Extremum (die k771–k804-
Monotonie wird nicht bekämpft, sondern als Druckrichtung gelesen).

## 2. Vorab-Protokoll D1–D9

- **D1 (Maschine, unverändert):** Leiter ω_n = 4/(n + τ₀/π), τ₀/π = −0.719562;
  Gate ω_n·cosh 2η > ε (k800-Konvention); E_W(η) = Σ_n [½(√λ₊+√λ₋) −
  ½(ω_n + cosh 2η)] über gate-passende n (k771-Paar-Maschine je Mode, 2×2);
  n ≤ 120; η_max = 3; mpmath dps 30. E_int Var a: K = [[cosh²2η, ε],[ε, 1]];
  E_int Var b (k771-getreu): K = [[cosh²2η, ε, ε],[ε, 1, 0],[ε, 0, 2 sinh 2η]],
  bare = ½(cosh 2η + 1 + √(2 sinh 2η)).
- **D2 (Deckel):** H74 ε_max = ½ sinh² 2η_t = 1.238555; Var-b-Deckel
  (dokumentiert 1.62444); k774-Prosa „≈ 1,247" wird mitgeprüft.
- **D3 (L1 — Deckel-Hierarchie exakt):** die Definitheitsgrenzen der Maschine am
  Ziel: Var a det = cosh²2η − ε² = 0 ⟹ ε*_a = cosh 2η_t; Var b det =
  2 sinh 2η·(cosh²2η − ε²) − ε² = 0 (k804-Pfeilspitze) ⟹
  ε*_b = √(2 sinh 2η·cosh²2η/(2 sinh 2η + 1)). Beide auf dps 30; Vergleich mit
  H74 1.238555, 1.62444 und der Prosa 1.247. Erwartung (vorab): ε*_b ≈ 1.62448,
  ε*_a = 1.8647011 — die Prosa 1.247 trifft keine der exakten Grenzen
  (Berichtigung der k774-Prosa-Formulierung „trifft exakt die H74-Grenze").
- **D4 (L2 — Druckvektor + Berichtigung):** E_tot′(η_t) in ZWEI Konventionen:
  (i) k804-as-coded (dokumentiert +1.268/+2.211; bare der Var-b-E_int dort
  ½(1 + 1 + 2 sinh 2η)), (ii) k771-getreu (bare ½(cosh 2η + 1 + √(2 sinh 2η));
  Erwartung E_int′ = +0.303 bei ε=1 nach k771). Die Differenz der beiden
  E_int′ ist exakt die Differenz der bare-Slopes
  ½·d/dη[2 + 2 sinh 2η − cosh 2η − √(2 sinh 2η)] — hergeleitet und numerisch
  bestätigt. Urteil über Vorzeichen in BEIDEN Konventionen (Robustheit).
  Richtung: E_tot′ > 0 zeigt auf kleineres η — auf die H74-Freigabegrenze
  η_min(ε) = ½ asinh(√(2ε)) (aus ε < ½ sinh² 2η): 0.44069 (ε=½), 0.57311 (ε=1).
- **D5 (L3 — Sägezahn-Stationarität):** die computable Form von „Zufluss =
  Abfluss": je Kaskaden-Intervall [η_e(n), η_e(n+1)] ist der Zufluss das
  Aufwind-Integral ∫ E_W′ dη (Relaxation der frischen Moden) und der Abfluss
  die Abwärtsstufe beim nächsten Eintritt. Stationarität ⟺ Auf ≈ Ab je
  Intervall. Berechnet für ε ∈ {½, 1} über alle Intervalle im gültigen
  Bereich bis η_max = 3; Profil B(n) = Auf/Ab.
- **D6 (L4 — Deckel-Folger, zitiert):** ε_eff = ε_max(η) = ½ sinh² 2η ist
  k774-F3 mit c = ½ — dokumentiert: keine Minima. Der Kontakt pinnt η also
  nicht (Zitat + ein numerischer Stichprobenpunkt als Verifikation).
- **D7 (Blindheit):** alle Grenzen/Lösungen werden ohne η_t-Vergleich
  berechnet; η_t tritt nur als dokumentierter Auswertepunkt auf (die Frage der
  Runde, kein Fit); Vergleiche mit η_t nur im Urteilsteil. Look-elsewhere:
  die L3-Intervallprofile werden über den ganzen Bereich berichtet, nicht am
  Ziel allein.
- **D8 (Buchführung):** keine H-Nummer; Berichtigung der k804-E_tot′-Konvention
  und der k774-Prosa als Dok-Notizen in der Runde; Vorab-Commit vor dem Lauf.
- **D9 (Erwartung, vorab):** L1 bestätigt die Hierarchie
  H74 (1.2386) < Var-b (1.6245) < Var-a (γ_L = 1.8647); L2: beide Konventionen
  E_tot′ > 0 (korrigiert sogar größer: +2.6/+3.3 statt +1.3/+2.2) — Druckvektor
  auf die H74-Grenze, Kontakt quantifiziert; L3: Sägezahn näherungsweise
  stationär (Auf/Ab ≈ 1 nahe dem Ziel, Profil offen); L4: kein Pinning.
  **Gesamterwartung:** die Balance ist real und strukturell, pinnt aber weder
  η noch h — ε bleibt das offene Datum (OP1-nah). Die Bombe klassifiziert die
  Dynamik; die Lage bleibt offen.

## 3. Numerik

- mpmath dps 30; zentrale Differenz (d = 1e-5, wie k774) + Bisektion für
  Grenzen; E_W-Integrale je Intervall mit denselben Grids wie k804.
- Output: `run/k806_out.txt` (vollständig), Konsole nur Tail.

## 4. V0-Kontrollen (vorab festgelegt)

1. Paar-Maschine (ω=1) reproduziert k771 Var a E_int(η_t) exakt (diff 0,0).
2. Eintrittslagen η_e(8) = 0.603120, η_e(9) = 0.678261 (ε=1) gegen k804.
3. E_W′(η_t) = +2.313 (ε=½) / +3.011 (ε=1) gegen k804.
4. ε*_b analytisch (Wurzelformel) gegen numerische Bisektion (dps 30).
5. Bare-Slope-Differenz der beiden Var-b-Konventionen: analytisch
   ½·(4cosh 2η − 2 sinh 2η − cosh 2η·… ) — geschlossen hergeleitet und
   numerisch bestätigt; daraus E_int′-Differenz = 1.10442 (Vorab-Rechnung:
   ½·(dv/dη − d(cosh2η)/dη − d√v/dη) mit dv/dη = 4 cosh 2η = 7.45880,
   d(cosh2η)/dη = 2 sinh 2η = 3.14777, d√v/dη = 2.10227 → Differenz
   ½·(7.45880 − 3.14777 − 2.10227) = 1.10438).
