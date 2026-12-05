# Vorab H467 · Folgt die Grundenergie mit Überlapp-Kopplung aus dem Bestand und wählt sie die Register-Konfiguration?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k697 (Python), Gegenprobe k697b (Wolfram). Ordner `ueberlapp_grundenergie_h467/`.
Auftrag des Autors (Karte nach H466: „Grundenergie mit Überlapp prüfen“).

## Frage
H466 (nachträglich): In der H440-Form E₀ = −√(J² + 4Γ²) mit J = |ov|, ov = Σ_m R_m·I_m (Überlapp der Re- und Im-Felder, H462), ist unter den
sechs relativen S₃-Elementen (σ_rel, j) genau (σ_rel = +1, j = 0), die Register-Konfiguration Z01, das einzige Minimum (|ov|: −3,605 gegen
−2,531, −2,469, −2,000). Andere Formen wählen anders (|Re W| j = 2, |W| entartet, Zweig ++ σ_rel = −1). Gebraucht werden drei Dinge:
die Form J = |ov|, der Zweig „Grundzustand“ und eine Regel, nach der die Energie zwischen den Konfigurationen auswählt (H465: sonst getrennte
Hamiltonoperatoren ohne Auswahl).
**Hypothese:** Alle drei folgen aus dem Bestand.

## Teile
- A Form: Bildet die H440-Kopplung J = 4 q₁·q₂ (reelles Skalarprodukt) unter einem Wörterbuch ohne Wahl auf ov ab? Vergleich der Kandidaten ov
  (bilinear), ⟨R, I⟩ hermitesch, Re W, Im W, |W| mit Fundstelle; welche Struktur des Bestands (Produktformel H290: Kernanteil von R·I; Killing-Form;
  Prüfgleichung) liefert ov? Hinweis H466: Kernanteil S_K(R·I) und ov hängen eng zusammen; prüfen, ob ov = Kernanteil der Produktformel.
- B Zweig: Gibt es eine Regel, die (Re, Im) als Grundzustand liest (Kandidaten: Leptonen = Vakuum W₀, `Bilanz_Feldgleichung_2026_11_27.md`;
  HS(0) stabil H324; H440)? Widerspricht eine andere Regel (S6 nur Ein-Teilchen, H465)?
- C Auswahl: Behandelt der Bestand die sechs S₃-Elemente als Zustände eines Systems (gemeinsamer Hamiltonoperator, Übergänge) oder als getrennte
  Anfangsbedingungen? Gibt es einen Prozess (HC, Fluss, Relaxation H286), der zwischen ihnen wechselt?
- D Robustheit: Minimum (σ_rel = +1, j = 0) über alle (N)-Tripel, δ ∈ {π/12, φ-Wert}, Γ-Werte (Γ ≪ |ov|, Γ ~ |ov|, Γ ≫ |ov|), mit und ohne
  Prüfgleichung im Re-Sektor; Lage zur gespiegelten Lösung (ε = −, δ_CP 258,5°).
- E Kontrollen: H466 E₀-Werte, H462 W = −(i/2)Σ⟨R_m, I_m⟩, H440 E₀.

## Kriterien
- K1: Die Form J = |ov| folgt ohne Wahl (eindeutiges Wörterbuch oder Bestandsgröße, z. B. Kernanteil der Produktformel), mit Fundstelle.
- K2: Der Zweig „Grundzustand“ gilt für (Re, Im) nach einer Bestandsregel mit Fundstelle, und keine andere Regel gibt für dasselbe Objekt einen anderen.
- K3: Der Bestand macht die Energie zur Auswahl zwischen den S₃-Elementen (ein System, ein Prozess), nicht nur Vergleich getrennter Welten.
- K4: Das Minimum (σ_rel = +1, j = 0) ist eindeutig und robust (Teil D, alle Fälle), und es ist Z01 mit s_b = +1.

## Urteilsregel
- trägt: K1–K4 ⇒ σ_rel und j hergeleitet; Vorschlag an den Autor, B4 zu prüfen (Zahl sinkt nur, wenn auch t über j für alle t folgt, H466: t ↔ j nur
  für t = 0 gesichert).
- trägt teilweise: K1 und K4 erfüllt, K2 oder K3 nur mit benannter Lesart ⇒ Kandidat mit Lesarten im B4-Vermerk.
- widerlegt: K1 nicht erfüllt oder K4 verletzt ⇒ Überlapp-Minimum ist Zufall der gewählten Form; „ein g“ bleibt in B4.
Seed-Eintrag, den der Test senken könnte: B4 (bei σ_rel, j und t zugleich); sonst Inhalt von B4.

## Vorwissen geprüft
H466 (`auswahlregel_diskret_h466/`, Überlapp-Minimum nachträglich), H465 (`positive_energie_h465/`, getrennte Hamiltonoperatoren), H464, H463, H462
(`kopplung_w_h462/`, W, ov, Kernanteil, C1), H440 (`schwankung_zweite_ordnung_h440/`), H290/H291 (Produktformel, Kernanteil), H324, H286
(Relaxationsmodell), `Bilanz_Feldgleichung_2026_11_27.md` (Leptonen = Vakuum W₀).

## Blindheit
Nicht blind für K4 in der Grundform (H466 kennt die Werte). Offen und entscheidend sind K1 (Form ohne Wahl), K2 (Zweig) und K3 (Auswahl).
