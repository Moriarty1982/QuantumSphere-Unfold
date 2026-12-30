# Vorab H712 (k987, v5-r226): Kann der Zählkanal eine frame-neutrale Masse tragen? Frame-Indizierung der Zählwerte gegen die Koide-Region der Massenformel

**Datum:** 30.12.2026. **Autor:** „weiter" (Fortsetzung nach H711: d3/P8 ist das isolierte Setzungsstück; hier wird die Kanal-KLASSEN-Wahl strukturell geprüft). **Teilweise blind:** H694–H711 lagen vor (H708: K = 2/3 extern bestätigt, σ_K = 5,08e-6; H699: 6φ einziger skalar kodierter Treffer; H710: Doppel-Anker-Selektion; H711: Zähl-γ ist kein Winkel); die Existenzregion der Massenformel, der T-Zweig m_τ(γ_T) und die Frame-Spreizung sind blind (nach Überschlag erwartet: γ_T-Wurzel knapp unter 0,49, m_τ(γ_T) weit unter 1600 MeV).

## Frage

Die Zählregeln des Bestands (r67.P) sind frame-indiziert: T zählt nur Spin ½ (2·exp(−π√3·γ_T) = 1 → γ_T = ln 2/(π√3) = 0,1273840), M zählt alle Spins (Σ_j 2·exp(−2πγ_M·√(j(j+1))) = 1 → γ_M = γ_Z = 0,2375329580). Die Zählwerte sind also per Regel frame-gebettet und unterscheiden sich um den Faktor γ_L = 1,8646998. Die Massenformel m_τ(g) (Koide-Parametrisierung s_k = 1 + 2√r2·cos(θ + 2πk/3), θ = (π/4 − g/2)/3, Wurzel r2 aus dem e/μ-Verhältnis) verlangt eine Wurzel r2 in der Koide-Region [0,49; 0,52] — denn es gilt exakt **K = (1 + 2·r2)/3** (alle s_k > 0 vorausgesetzt): r2 = ½ ist der Koide-Punkt K = 2/3, und K = 2/3 ist extern bestätigt (H708, z_K = −0,43).

**Kann der Zählkanal die Masse tragen?** Falls ja, müsste die Massenformel mit den Zählwerten eine frame-neutrale, Koide-konsistente Masse liefern. Prüfung: (i) Existenzregion der Massenformel in g (Wurzel in [0,49; 0,52]); (ii) der T-Zweig m_τ(γ_T) mit weitem Suchintervall ([0,30; 0,80], H494-Konvention) und sein K gegen den externen Anker; (iii) die Frame-Spreizung des Zählkanals |m_τ(γ_M) − m_τ(γ_T)|. Falls der T-Zweig die Koide-Region verfehlt und um Größenordnungen am K-Anker vorbeiliegt, ist der Zählkanal strukturell als Massenkanal ausgeschlossen — die Kanalwahl (Massen = Skalar-Kanal 6φ, Zählung = Zähl-Kanal γ_Z) wäre dann nicht nur daten-erzwungen (H710), sondern auch strukturell erzwungen, und die H699-Prämisse hätte ihr Fundament in der Frame-Indizierung der Zählwerte.

## Festgelegtes Verfahren (vor der Rechnung)

- K0: β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10; T-Gleichung 2·exp(−π√3·γ_T) − 1 = 0 (≤ 1e-15); M-Zählgleichung Σ_{j=½,1,…} 2·exp(−2πγ_Z√(j(j+1))) − 1 = zv mit |zv| ≤ 1e-9 (j bis 1999,5); m_τ(6φ) z = +0,427.
- H712a Frame-Indizierung: Werte γ_T, γ_M = γ_Z, Verhältnis γ_L = γ_M/γ_T (Bericht; beide aus den r67.P-Regeln).
- H712b Existenzregion: Scan g ∈ (0,05; 1,00) (Schritt 0,0005, danach Grenzen per Bisektion): für welche g hat die Massenformel eine Wurzel r2 in der Koide-Region [0,49; 0,52]? Bestimme [g_min, g_max]. Klassifiziere γ_T = 0,1273840, γ_W = 0,2374758275, 6φ = 0,2374638, γ_M = 0,2375329580: innen/außen. Für jeden Innen-Kandidaten: r2(g), K(g) = (1 + 2r2)/3, z_K(g) = (K − 2/3)/5,08e-6, m_τ(g), z vs PDG.
- H712c T-Zweig: Wurzel für γ_T im weiten Intervall [0,30; 0,52] (H494-Konvention; Vorzeichenwechsel prüfen, alle s_k > 0 am Ergebnis verlangen); r2_T, K_T, z_K(T), m_τ(γ_T), z vs PDG (1776,93 ± 0,09). Falls keine Wurzel: Bericht „T-Zweig trägt keine Masse" (noch stärker).
- H712d Frame-Spreizung: |m_τ(γ_M) − m_τ(6φ)|/0,09 (bekannt ≈ 1,84σ, Kontrolle) und |m_τ(γ_M) − m_τ(γ_T)|/0,09 (die Zählkanal-interne Frame-Spreizung, neu).

## Entscheidung (vor der Rechnung festgelegt)

- **Trägt (struktureller Zwang)**, wenn: (i) die γ_T-Wurzel außerhalb der Koide-Region [0,49; 0,52] liegt, UND (ii) im weiten Intervall |z_K(T-Zweig)| ≥ 100 (K-Anker massiv verletzt), UND (iii) die Frame-Spreizung |m_τ(γ_M) − m_τ(γ_T)|/σ_PDG ≥ 100. Dann: Der Zählkanal ist strukturell als Massenkanal ausgeschlossen (frame-indiziert; der T-Zweig ist Koide-widrig und datenfern); die Kanal-Klassen-Wahl ist damit dreifach erzwungen (Daten H710, Koide-Anker H708/H709, Struktur H712); die H699-Prämisse (Masse = Skalar) ist in der Frame-Indizierung der Zählwerte fundiert, nicht frei gesetzt.
- **Trägt teilweise**, wenn die γ_T-Wurzel außerhalb liegt, aber eine der Margen (ii)/(iii) unter 100.
- **Widerlegt**, wenn die γ_T-Wurzel INNERHALB der Koide-Region läge (dann trüge der Zählkanal den Frame-Wechsel doch, und die Skalar-Prämisse bliebe frei gesetzt).

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1/OP3 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht. Keine neue Λ-Rechnung (OP5-Sperre unberührt). Die Identität K = (1 + 2·r2)/3 wird in der Rechnung verifiziert (Kontrolle), nicht vorausgesetzt.
