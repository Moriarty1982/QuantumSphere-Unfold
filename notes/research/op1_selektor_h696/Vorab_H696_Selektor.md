# Vorab H696 (k971, v5-r211) — Selektionsregel für γ_Z vs 6φ: welcher Wert wann (Frame/Sektor)?

**Zeitpunkt:** vor der Rechnung, 29.12.2026 (Commit dieses Vorabs).
**Autor:** „Ja, mache das so“ — H696: Selektionsregel Frame/Sektor für γ_Z (β_sym/γ_L) vs 6φ (m_τ/Koide) testen.
**Blindheit:** teilweise blind — H683 (β via γ_Z, 2,5e-11), H694 (PDG 2026 final: K=⅔ z_K=−0,43, H102 z=2,27 widerlegt), H695 (Koide-γ verfehlt β_sym um 1,2e-4; β_sym braucht γ_Z exakt, γ_M*/Z3 = 6,00175), H416/H417 (85 Welten, 8 diskrete Wahlen, kein Maß), H475/H476 (Kernprojektor-Wahl gesetzt), H633 (x=γ/6, Lesarten L1–L4) lagen vor; blind ist der Selektor-Scan selbst.

## Vorwissen geprüft
- H683/v5-r198: β_sym = β(γ_Z/γ_T(½)), γ_T(½) = ln2/(π√3); γ_Z = 0,2375329580.
- H694/v5-r209 + H695/v5-r210: m_τ via Koide γ=6φ=6·Z3 = 0,2374638 (Z3 = 0,0395773); β_sym via γ_Z; γ_Z/(6φ) = 1,0002917.
- H416/H417 (v5-r15/r16): kein Stabilitätsprinzip wählt die Bits; 85 Welten aus 8 Wahlen ohne Maß → Selektor nicht aus Dynamik.
- H633: x = γ/6 Identität; γ_Z gibt m_τ = 1777,134 (+2,27σ, H102, jetzt widerlegt), γ_W(E4) = 0,2374758 gibt 1776,997; Z3 enspricht γ* = 0,2374640.
- Frame-Werkzeug-Matrix: γ_L = cosh 2η Energiedichte (belegt), als Lorentz-Faktor Lesart Z1 (gesetzt); β(γ_L) = sqrt((γ_L−1)/(γ_L+1)) M-Abbildung (T6). γ = 6φ aus Versatz φ = π/12−θ_e (Polmassen, M). γ_Z aus Zählregel (Frame/Horizont-Zählung).

## Frame und Versatz (Pflicht)
- Beide γ sind M-Frame-Größen; β-Abbildung in M; kein zusätzlicher Faktor. Die Selektor-Frage ist: welcher Frame/Sektor liest γ_Z (Frame/Horizont) vs 6φ (Masse/Pol) — Matrix-Zeilen „Ruhemassen invariant (Ablesung = Zählpostulat)“ und „γ_L als Energiedichte belegt / als Lorentz-Faktor Lesart Z1“.

## Aufbau (k971)
- **K0:** beide Pfade reproduzieren: β(γ_Z/γ_T) auf ≤1e-10 von β_sym_voll; m_τ(γ=6φ) = 1776,969 (Koide), z vs PDG 2026 = 0,43.
- **H696a (Selektor-Scan):** Verhältnis r = γ_Z/(6φ) = 1,0002917… gegen 83 Register-Floats + Tokens + Kombinationen (Shifts {0,±½}) bei 5e-8: gibt es einen Kandidaten, der r reproduziert (d.h. eine Größe, die den Umschaltwert kodiert)?
- **H696b (γ_L-Doppelung):** γ_L(γ_Z) = 1,8646998 vs γ_L(6φ) = 1,8641569; prüfe, ob die Differenz Δγ_L = 5,43e-4 im Bestand (Floats/Tokens/Kombis) auftaucht.
- **H696c (Struktur):** H416/H417: 85 Welten, 8 Wahlen, kein Maß → folgt: Selektor ist nicht aus der Dynamik herleitbar; bleibt gesetzte Zuordnung (Frame-Größen ← γ_Z, Massen ← 6φ). Dokumentieren.

## Hypothesen und Kriterien
- **H696a:** Treffer bei 5e-8 → Selektor-Kandidat gefunden (würde OP1-Schritt bedeuten); sonst keiner.
- **H696b:** Treffer bei 5e-8 für Δγ_L.
- **Kontrolle K0:** beide Pfade reproduziert. Gegenprobe k971b (mpmath 50), vergleich.json.

## Folge, vorab festgelegt
- Kein Selektor-Treffer: OP1 bleibt strukturell offen; die Zuordnung „γ_Z für Frame-Größen (β_sym, γ_L), 6φ für Massen (m_τ)“ bleibt eine gesetzte, aber daten-konsistente Aufteilung (PDG bestätigt 6φ-Seite, H683 die γ_Z-Seite). Seed-Liste/Register unverändert.
- Treffer: entsprechender Kandidat wird als möglicher Selektor gemeldet (neue Vorab nötig vor Herleitung).

## Guard
Register v5.16.0 und Seed-Liste unverändert; veröffentlichte TeX/PDF eingefroren; nichts veröffentlicht; Zenodo nur mit Freigabe des Autors.
