# Vorab-Notiz H347 (k574): Rückwärts-Test. Messgrößen einsetzen und bestimmen, welche Setzungen und Vorzeichenbits das Modell im Materie-Frame braucht

Stand 02.12.2026, vor der Rechnung. **Überwiegend nicht blind** (siehe unten). Anlass: Autor 02.12.2026, 15:44 und 15:45 MEZ: „ist es
legitim wenn wir für einen testlauf mal bekannte größen aus der physik einsetzen und rückwärts rechnen? man muss den ganzen größen nur
irgendwie beibringen, dass wir uns im materieframe befinden“ und „mach das mal, evtl. wird man manche sachen nicht herleiten können, weil
wir den urseed noch nicht gefunden haben“. Bezug: OP4, OP1 (β_sym), Register. Nummern: H347 und k574 sind diesem Thread zugesagt
(Vermerke in H346 und H348); gegen `main` (Stand 22b6f1f, vergeben bis H354 und k582) und die offenen Zweige geprüft.
**Wörterbuch:** Kopien-Wörterbuch (Mischung); der Abgleich mit J_CKM benutzt die Setzung S1 aus H125 (Dixon-Wörterbuch) und wird so genannt.

## Status dieses Tests (Vorhersage-Regel)
Das ist **keine Herleitung und keine Vorhersage**. Alles, was hier aus Messwerten zurückgerechnet wird, heißt „rückwärts bestimmt“ und
zählt als gesetzt bzw. als gemessene Eingabe. Das Register v5.9.0 und die Vorhersage von H125 bleiben unverändert, bei jedem Ausgang.
Legitim ist der Lauf als Verträglichkeitsprüfung: Er zeigt, welche Eingaben das Modell braucht, wie stark die Daten sie festlegen und ob
Größen, die beim Rückrechnen **nicht** benutzt wurden, dazu passen.

## Vorwissen geprüft
- **k525** (`notes/research/abhaengigkeiten_modellgroessen_k525/k525_modell.py`): Rechenmodell aller Registerzeilen als Funktion der
  Eingaben β, K, φ, λ (Anteil ⅔, H261), a0 (30°, H263), Massen, Δm²₃₁, m_Z; Bits s (SÂ, H272), s_b, Kante (Z01/Z11), Ebene.
- **k526/k527:** Abstände der heutigen Daten am Registerpunkt (sin²θ₁₃ −1,22σ, sin²θ₂₃ +1,44σ u. a.), eine Bestanpassung von β, K, λ, a0 an
  sechs Daten „nur zur Orientierung“, β rückwärts aus m_W, Ω_m, sin²θ₁₂ (H9), m_τ. Das ist der nächste Vorbefund; neu sind hier die
  Trennung in benutzte Größen und Kontrollgrößen, die Bits und die Frame-Übertragung.
- **H272:** Bit SÂ messbar an |U_e1|² (0,681 gegen 0,649). **H324/H325/H343/H345:** Das Vorzeichen von δ_CP ist der Zweig (Seite der
  Wand); relativ zur Zeit-Einheit sin δ_CP < 0 unter den Setzungen (a′), (b), (c). **H125:** S1 + J_CKM > 0 ⇒ sin δ_PMNS < 0.
- **H45, H134:** Übertragung der Mischung in den Materie-Frame als Maske D = exp(ε·W_l), W_l = diag(0, 0, −3), ε = artanh β_sym = 0,6175;
  Lesart ohne Herleitung; im vollen Modell (H261 ff.) nicht benutzt.
- **Daten im Bestand:** m_W = 80,3625 ± 0,0077 (⊕ 0,0018) GeV; sin²θ₁₂ = 0,3036 ± 0,0064 (JUNO 2026); sin²θ₁₃ = 0,02248 ± 0,00056 und
  sin²θ₂₃ = 0,470 +0,017/−0,014 (NuFIT 6.1); Δm²₂₁ = (7,537 ± 0,097)·10⁻⁵ eV², Δm²₃₁ = (2,511 ± 0,0205)·10⁻³ eV² (NuFIT 6.1);
  Ω_m = 0,2975 ± 0,0086 (DESI DR2); δ_CP = 212° +26°/−41° (NuFIT, normale Ordnung, nicht gaußisch; k257); J_CKM > 0; Massen PDG.

## Aufbau (k574 Python mit dem Modell k525; k574b Wolfram für die geschlossenen Teile)
**Benutzte Messgrößen (rückwärts):** m_W; m_e, m_μ, m_τ; sin²θ₁₂, sin²θ₁₃; Δm²₃₁; δ_CP (nur für das Zweig-Bit).
**Kontrollgrößen (beim Rückrechnen nicht benutzt):** Ω_m; sin²θ₂₃; Δm²₂₁/Δm²₃₁; Vorzeichen von J_CKM.
- **Teil A (stetiger Seed).** β aus m_W (H15); K aus den drei Massen (Koide-Wert) und φ aus m_e/m_μ bei diesem K; Skala aus Δm²₃₁;
  λ und a0 exakt aus (sin²θ₁₂, sin²θ₁₃) bei den Bits des Registers. Fehler durch lineare Fortpflanzung (numerische Jacobi-Matrix).
  Abstand jedes rückwärts bestimmten Werts zum gesetzten Wert (β: Zählpostulat 0,5494056 und ½ ln 3; K = ⅔; λ = ⅔; a0 = 30°).
- **Teil B (Bits).** Alle 16 Kombinationen (s, s_b, Kante, Ebene) bei den gesetzten λ, a0: χ² gegen (sin²θ₁₂, sin²θ₁₃). Zusätzlich je
  Kombination: Gibt es reelle (λ, a0), die beide Winkel exakt treffen (dann legen die Daten das Bit nicht fest)? Zweig-Bit (Spiegel
  δ ↦ −δ): Abstand von 101,5° und 258,5° zu δ_CP = 212° +26/−41.
- **Teil C (Materie-Frame).** Maske D = exp(ε·W_l) auf der Matrix der geladenen Leptonen (Variante A) bzw. auf beiden (Variante B), mit
  neu angepassten Massen; bei gesetzten λ, a0 wird ε aus (sin²θ₁₂, sin²θ₁₃) bestimmt. Vergleich mit ε = 0 und ε = artanh β_sym.
- **Teil D (Kontrollen).** Aus dem rückwärts bestimmten Seed: Ω_m = β², sin²θ₂₃, Δm²₂₁/Δm²₃₁ (H227 mit φ), jeweils mit fortgepflanztem
  Fehler, gegen die Messung. J_CKM: Zweig-Bit aus δ_CP zusammen mit S1 (H125) gibt ein Vorzeichen; Vergleich mit dem gemessenen.
- **Teil E (Liste, kein Kriterium).** Der „Seed“: alle Eingaben, aus denen die Registerzeilen folgen, mit Klasse (Postulat, Setzung,
  Messzahl, Bit), rückwärts bestimmtem Wert und der Angabe, welche Messung sie festlegt; dazu die Setzungen dieses Threads ohne Zahl.

## Entscheidungskriterien (fest)
- **K1 (stetiger Seed):** Jeder der vier rückwärts bestimmten Werte (β, K, λ, a0) liegt höchstens 2σ vom gesetzten Wert (für β zählt das
  Zählpostulat).
- **K2 (Bits):** Die Kombination des Registers hat das kleinste χ²; für jedes der vier Bits wird einzeln entschieden: „von den Daten
  festgelegt“ (jede Kombination mit dem anderen Wert hat Δχ² ≥ 4 und trifft die Winkel auch mit freien λ, a0 nicht) oder „nicht festgelegt“.
- **K3 (Kontrollen):** Ω_m, sin²θ₂₃ und Δm²₂₁/Δm²₃₁ liegen je höchstens 2σ von der Messung (Fehler: Messung ⊕ Seed); das Vorzeichen von
  J_CKM stimmt.
- **K4 (Materie-Frame, Bericht mit Entscheidung):** ε = 0 liegt höchstens 2σ vom rückwärts bestimmten ε, und ε = artanh β_sym mindestens
  3σ entfernt. Dann braucht das volle Modell keine zusätzliche Übertragung der Mischung.
- **Urteil:** *trägt (als Verträglichkeit)*, wenn K1 und K3 erfüllt sind und die Kombination des Registers das kleinste χ² hat. *Trägt
  teilweise*, wenn ein Wert oder eine Kontrolle zwischen 2σ und 3σ liegt. *Widerlegt*, wenn ein Seed-Wert oder eine Kontrolle mehr als 3σ
  abweicht oder eine andere Bit-Kombination um Δχ² ≥ 4 besser ist.

## Was nicht blind ist
Bekannt vor der Rechnung: die Abstände am Registerpunkt aus k526 (u. a. sin²θ₁₃ −1,22σ, sin²θ₂₃ +1,44σ, m_τ Koide +0,43σ); β aus m_W
(k527, nahe dem Zählpostulat); Ω_m = β² ≈ 0,3019 gegen 0,2975 (+0,5σ); δ_CP: 258,5° liegt etwa 1,8σ, 101,5° etwa 2,7σ von 212° (überschlagen),
also Zweig-Bit „sin δ < 0“; J_CKM rückwärts war schon in H325 als nachträglich mit Quote ½ vermerkt; SÂ aus H272.
**Erwartung:** trägt oder trägt teilweise (sin²θ₂₃ ist der wahrscheinlichste Ausreißer).
**Blind** sind: λ und a0 rückwärts mit Fehlern, sin²θ₂₃ aus dem rückwärts bestimmten Seed, die Tabelle der Bits s_b, Kante, Ebene mit und
ohne freie λ, a0, das rückwärts bestimmte ε der Maske, Δm²₂₁/Δm²₃₁ mit Fehler.

## Folge, vorab festgelegt
Kein Registerwert wird geändert und nichts wird nachjustiert. Die Ergebnis-Notiz führt die rückwärts bestimmten Werte als „rückwärts
bestimmt“, nennt die Kontrollen getrennt und enthält die Liste der Eingaben, die zusammen der Seed wären.
