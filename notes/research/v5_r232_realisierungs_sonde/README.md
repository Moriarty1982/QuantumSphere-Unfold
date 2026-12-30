# v5-r232: H718 — Realisierungswahl-Sonde (warum geladen = Cσ/Imaginärteil)

Runde v5-r232 des Quantum Sphaera Companion (30.12.2026). Test H718 (k993/k993b), Autor „weiter“.
Vorab-Notiz vor der Rechnung committet und gepusht (235c7243); datierter Nachtrag vor dem finalen Lauf (cf4129be).

## Befund

**H718: trägt (Realisierungswahl-Sonde).** Der erste der beiden H717-Reste ist in seinem Bestandszustand aufgeklärt:

- **K0 + Numerik (mpmath 50):** Register exakt (27/15/21, 14/3/3/1, 44 set-Items, 7 β-LB); tan(2φ) = ρ\* auf
  4,9·10⁻¹¹; Paritäts-Koeffizienten exakt (c = 1: |cos| = 0; c = 0: |sin| = 0; c = ½: 0,6/0,8); δ_e rückwärts 2,4·10⁻¹¹.
- **H718a (Majorana-Ausschluss, exakt):** T(δ) − T(−δ) = −4c·sin 2δ/(1+c²) — die Majorana-Identifizierung
  erzwingt sin 2χ = 0, also c = 0 (im endlichen Familienbereich; der Rand χ = π/2 ist nach H169d der zweite
  σ-gerade Fall, kein endliches Familienmitglied); c = 1 bricht die Identifizierung. σ-ungerade Reinheit ⟺
  cos 2χ = 0 ⟺ c = ±1 (H169d bestätigt, Rest 0).
- **H718b (eine Form, exakt):** G(−δ) = conj(G(δ)) (G = −(s + iv)², H170c) — Re G σ-gerade, Im G σ-ungerade;
  T_Re·r² = Re G und T_Im·r² = Im G exakt. Die beiden Sekortermen sind genau Real- und Imaginärteil der einen
  holomorphen Form.
- **H718c (Vorzeichen-Rest erledigt):** Die σ-Spiegelung δ → −δ ist Spektrum-invariant (Multimengen exakt gleich;
  Permutation k ↦ −k mod 3; 96 Stichproben worst 8,7·10⁻⁵¹) — das Beimischungsvorzeichen (H169e) ist das
  σ-Eichpaar, Konvention. Die r76.9-Z₂ δ → π/3 − δ ist eine andere Spiegelung (cos 3δ dreht um, exakt; Multimengen
  verschieden), deren Zweigvorzeichen aus den Gültigkeitsbedingungen hergeleitet ist (H245; √m ≥ 0, N̂ reell
  gesetzt). Zwei getrennte Vorzeichenfragen, beide besiedelt, kein Widerspruch. H222-Produktidentität bestätigt
  (5,4·10⁻⁵¹); Brannen-Tripel exakt Σx = 3, Σx² = 6, also K_roh ≡ 0,5. Koide-Panel (8 Lesarten) trifft 0,4247
  nicht (0,50–0,78) — gemäß Nachtrag cf4129be als r76.9-Zitat offengelegt, trägt kein Urteil.
- **H718d (Fundstellen):** 23/23 aufgelöst mit Zitaten (H166–H172, k282, r76.9, Bilanz der Setzungen, H717, H168,
  wiki-Zeilen H169/H170/H171).
- **H718e (Kette 15/15):** 1 Lesart (σ = Ladungskonjugation, k282), 2 exakt (σ: δ → −δ; Re/Im-Parität),
  1 gesetzt (Majorana-Lesart Re-Sektor), 7 hergeleitet (Vanishing; c_Re = 0; eine Form H170; Re liest Re G;
  Im liest Im G; c_Im = ±1; r76.9-Zweigvorzeichen), 1 Konvention (Beimischungsvorzeichen), 1 offen (ρ-Festlegung,
  H167d1, 42 Kandidaten 0 Treffer), 1 gemessen (x, H716-Kette), 1 set (H99-Überbau).

## Lesart

Die Realisierungswahl ist **keine nackte Setzung** mehr: Der identifizierte (Majorana-)Sektor kann nur den
σ-geraden Teil der einen Form tragen (Vanishing exakt: T = −T ⟹ T ≡ 0), liest also Re G (c_Re = 0); dem geladenen
Sektor bleibt der komplementäre σ-ungerade Teil Im G (c_Im = ±1, Cσ-invariant nach H169d). H169 hatte die Lesart
angedeutet, aber vor dem Vanishing-Schritt angehalten; k993 schließt genau diesen Schritt. Die offene Wahl ist
gewandert, nicht entfernt: Sie ruht jetzt auf drei benannten Stücken (σ-Lesart k282; Majorana-Lesart Re-Sektor,
gesetzt; H99-Überbau mit der einen Form H170). Angriffsfläche #10/#131: d3/P8 (Bindung), ρ-Festlegung, die Lesarten,
Versatz x.

## Kontrollen

- Gegenprobe k993b (mpmath 50, umgekehrte Traversale, t = tan χ-Parametrisierung, Substring-Zitate):
  `vergleich993.json` 49/49 in Toleranz.
- Entwicklungsläufe offengelegt: h166-Muster-Zeilenumbruch (vor dem finalen Lauf behoben, danach 23/23);
  0,4247-Nachtrag cf4129be vor dem finalen Lauf; erster htest_record-Lauf ohne Ergebnis-Notiz
  (Receipt 467af517b6e0eab4), finaler Record danach.
- Frame: M-Bild wie H166–H172; σ/C sind Strukturabbildungen (k282), keine Frame-Übersetzung; Matrix-Zeilen
  `ruhemassen`/`mischungswinkel` (belegt). Kein Urteil auditieter Runden geändert.
- QAM: Receipt 67359c8bd47331f7, Record 8A9A3EC1, Status continue.
- Build: `build_v5_documents` candidate-built, Compile-log 0 Fehler; outline 230 Einträge; guards 0.

## Guard

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 bleiben offen;
kein OP wird als geschlossen dargestellt; nichts veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre).

Nächste freie Nummern: H719, k994, v5-r233.
