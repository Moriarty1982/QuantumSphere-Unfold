# v5-r231: H717 — c-Status-Sonde (Zerfall der c-Wahl nach H167–H170)

Runde v5-r231 des Quantum Sphaera Companion (30.12.2026). Test H717 (k992/k992b), Autor „weiter“.
Vorab-Notiz vor der Rechnung committet und gepusht (900c9389).

## Befund

**H717: trägt (c-Status-Sonde).** Die H716-Kante „c-Wahl" ist in ihrem Bestandszustand aufgeklärt:

- **K0 + Numerik (mpmath 50):** χ = arctan 1 = π/4; **tan(2φ) = 0,0793204104 = ρ\* auf 4,9e-11**
  (H167d2/H169e); Identität −cos 2(δ−χ) = [(c²−1)cos 2δ − 2c sin 2δ]/(1+c²) exakt; Paritäts-Reinheit:
  c = ±1 → Term = ∓ sin 2δ (σ-ungerade), c = 0 → −cos 2δ (σ-gerade), c = ½ gemischt; δ_e aus ρ\*
  rückwärts 0,2222220471 (2,4e-11).
- **16/16 Fundstellen** mit Zitaten; **c-Kette 11/11 Knoten** klassifiziert:
  - **1 widerlegt:** r42-Projektor-Lesart (H169a — „erzwingt c = 1 nicht", Lesart zurückgenommen;
    die k278-Frage ist durch Widerlegung erledigt).
  - **5 hergeleitet:** Paritätsklassen c = 0/±1 (H169d); −i-Schritt neutral→geladen (Real-/Imaginärteil,
    H170); Sektorverschiebung π/12 = Paritätstausch (H169); Oktant π/12 aus c = 1 + Spin-1-Term (H167a);
    Zweigwahl durch Ordnung 6/die Skala (H167b).
  - **2 offen:** Realisierungswahl (warum der geladene Sektor Cσ-symmetrisch ist / den Imaginärteil liest;
    Vorzeichen/Spiegelzweige offen, H169e) und ρ-Festlegung (keine native Zahl, H167d1).
  - **1 gemessen:** Versatz x (H716-Kette, +0,445σ an H158d); **1 Identität:** ρ\* = tan 2x;
    **1 set:** H99-Überbau (Brannen-Form Neutrinos; „Alles steht unter H99", H168).
- Negative Kontrolle: 3/3 Zitate (42 Kandidaten 0 Treffer; Vorzeichen nicht festgelegt;
  Beinahe-Treffer β_sym 7e-4 ausgeschlossen).

## Lesart

Die c-Wahl ist keine nackte Setzung mehr, sondern eine Realisierungsfrage zwischen zwei hergeleiteten
Paritätsfällen. Die Identität δ_e = π/12 − ½ arctan(ρ\*) mit ρ\* = tan 2x macht den H167-Mechanismus zur
Brücke zwischen Paritätsklasse und gemessenem Versatz und verknüpft die c-Kette mit der x-Kette (H716).
Angriffsfläche #10/#131: d3/P8 (Bindung), Realisierungswahl, ρ-Festlegung. OP1/OP3 offen.

## Dateien

- `rounds/v5_r231_round.tex` — Tex-Runde (outline 229, guards 0, lokaler Build candidate-built,
  0 LaTeX-Fehler).
- Test-Ordner: `../op1_c_status_sonde_h717/` (Vorab, Skript k992, Gegenprobe k992b,
  vergleich992.json 23/23, Ergebnis, QAM-Receipt 6af83afe28a5672b / Record 40D118CC, continue).

## Guards

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 offen —
kein OP wird als geschlossen dargestellt; nichts veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre).
