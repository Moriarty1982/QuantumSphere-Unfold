---
test: H717
blind: partial
not_blind: ["H166–H170, k278/k282 und die wiki-Offene-Probleme-Zeilen wurden in der Vorbefund-Suche scharf gelesen", "Issue #10/#131-Kontext (Restdefekt explizit) lag vor", "Autor „weiter“ (Anschluss an H716: neue offene Kante c-Wahl)"]
---

# Ergebnis H717: c-Status-Sonde — Die c-Wahl zerfällt: r42-Lesart widerlegt (H169), Paritätsklassen und −i-Schritt hergeleitet, Reste = Realisierungswahl und ρ-Festlegung; tan 2x = ρ\* numerisch bestätigt (4,9e-11)

**30.12.2026. Vorab `Vorab_H717_c_Status_Sonde.md` (Commit 900c9389, vor der Rechnung). Skript `k992_h717_c_status.py` (`k992_out.txt`, `k992_daten.json`); Gegenprobe `k992b_gegenprobe.py` (mpmath 50, umgekehrte Traversale, Substring-Zitate) (`k992b_out.txt`); `vergleich992.json` 23/23 in Toleranz. Status: H717a–d — Urteil: **trägt (c-Status-Sonde)**: K0 exakt (Register 27/15/21, Klassen 14/3/3/1, 44 set-Items, 7 β-LB) und Numerik bestätigt die H169-Kette auf mpmath 50: χ = arctan 1 = π/4; **tan(2φ) = 0,0793204104 = ρ\* auf 4,9e-11** (H167d2/H169e); die Identität −cos 2(δ − χ) = [(c² − 1) cos 2δ − 2c sin 2δ]/(1 + c²) exakt; **Paritäts-Reinheit**: bei c = ±1 verschwindet der cos-Koeffizient exakt (Term = ∓ sin 2δ, σ-ungerade), bei c = 0 der sin-Koeffizient (Term = −cos 2δ, σ-gerade), bei c = ½ gemischt (0,6/0,8) — die H169d-Klassen sind scharf. δ_e aus ρ\* rückwärts: 0,2222220471 (|diff| = 2,4e-11). **16/16 Fundstellen** mit Zitaten (H166 Dipol; H167 Oktant/Ordnung 6/ρ\*/42 Kandidaten; H168 Zweige/„warum c = 0 und 1“/„Alles steht unter H99“; H169 Projektor widerlegt/Paritätsklassen/Vorzeichen nicht festgelegt; H170 Imaginärteil/Beinahe-Treffer; k278 r42-Frage; wiki-Zeilen H169/H170). **c-Kette 11/11 Knoten klassifiziert: 1 widerlegt** (r42-Projektor-Lesart — H169a: „erzwingt c = 1 nicht“, Lesart „zurückgenommen“; die k278-offene Frage ist durch Widerlegung erledigt), **5 hergeleitet** (Paritätsklassen c = 0/±1 als feste σ-Parität des Spin-1-Terms, H169d; −i-Schritt neutral→geladen als Real-/Imaginärteil der holomorphen quadratischen Form, H170; Sektorverschiebung π/12 = Paritätstausch, H169; Oktant π/12 aus c = 1 + Spin-1-Term, H167a; Zweigwahl π/12/π/4 durch Ordnung 6/die Skala, H167b), **2 offen** (Realisierungswahl: warum der geladene Sektor Cσ-symmetrisch ist bzw. den Imaginärteil liest, H169/H170; ρ-Festlegung: keine native Zahl, H167d1), **1 gemessen** (Versatz x, H716-Kette, +0,445σ an H158d), **1 Identität** (ρ\* = tan 2x, H167d2/H169e, numerisch bestätigt), **1 set** (H99-Überbau: Brannen-Form für Neutrinos; „Alles steht unter H99“, H168). Negative Kontrolle: 3/3 Zitate (H167d1 42 Kandidaten 0 Treffer; H169e Vorzeichen nicht festgelegt, Spiegelzweige; H170 Beinahe-Treffer β_sym 7e-4 als Gleichung ausgeschlossen). OP1/OP3 bleiben offen — kein OP wird als geschlossen dargestellt.**

## Kontrollen

- K0: Register exakt; tan(2φ) vs ρ\* ≤ 1e-7 (erreicht 4,9e-11); Identität/Parität ≤ 1e-30 (exakt 0); Rückwärts-δ_e ≤ 1e-9 (erreicht 2,4e-11). PASS.
- Gegenprobe: k992b (mpmath 50, umgekehrte Traversale, Substring-Zitate) — `vergleich992.json` 23/23 in Toleranz.
- Entwicklungsläufe offengelegt: (i) mpmath-Import `arctan` → `atan` vor dem ersten vollständigen Lauf; (ii) das H167b-Muster „Erst Ordnung 6“ stand so nur in der Vorab-Notiz, nicht im Ergebnis — Muster vor dem finalen Lauf auf den Ergebnis-Wortlaut erweitert; (iii) die „zurückgenommen“-Prüfung lag außerhalb des ±250-Fensters (steht in H169s Lesart) — Umstellung auf Volltext-Prüfung vor dem finalen Lauf. Kein Vorab-Kriterium geändert.
- Frame: Audit mit leichter Numerik; δ, χ, x dimensionslose Winkel; σ/C sind Bestands-Strukturabbildungen (k282), keine Frame-Übersetzung — kein Urteil der auditierten Runden geändert.
- QAM `htest_record make` für H717 (Receipt siehe tex-Kontrollabschnitt).

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | Register exakt; tan(2φ) = ρ\* (4,9e-11); Parität exakt; δ_e rückwärts 2,4e-11 | Schranken | PASS |
| H717a Fundstellen | 16/16 aufgelöst mit Zitaten | ≥ 11, 0 fehlende | erfüllt |
| H717b c-Kette | 11/11 klassifiziert: 1 widerlegt, 5 hergeleitet, 2 offen, 1 gemessen, 1 Identität, 1 set | ≥ 10, 0 Lücken | erfüllt |
| H717c Antwort | r42 widerlegt/zurückgenommen (H169a); Paritätsklassen + −i-Schritt hergeleitet; Reste: Realisierungswahl, ρ, x; H99 tragend; Dokumentations-Lage ohne Gap | Zitate je Aussage | erfüllt |
| H717d negative Kontrolle | 3/3 Zitate (42 Kandidaten; Vorzeichen; Beinahe-Treffer) + Numerik | PASS | erfüllt |

## Lesart

Die H716-Kante „c-Wahl“ ist in ihrem Bestandszustand aufgeklärt: **keine nackte Setzung**. Der Chiralitätsprojektor aus r42 erzwingt c = 1 nicht (H169 — die Lesart ist zurückgenommen, die k278-Frage durch Widerlegung erledigt); stattdessen sind c = 0 und c = ±1 die beiden hergeleiteten Paritätsklassen des Spin-1-Terms (σ-gerade/σ-ungerade, H169d), die Sektor-Verschiebung π/12 ist der Paritätstausch (H169), und −i ist der Schritt vom neutralen zum geladenen Term (Real-/Imaginärteil, H170). Was bleibt, sind drei benannte Reste: die **Realisierungswahl** (warum der geladene Sektor den Cσ-symmetrischen Fall bzw. den Imaginärteil realisiert — Vorzeichen/Spiegelzweige offen, H169e), die **ρ-Festlegung** (keine native Zahl trifft, H167d1) und der **Versatz x** (gemessen, H716-Kette). Die ganze Sektor-Analyse steht unter H99 (Brannen-Form für Neutrinos) — der tragende Überbau. Neu in dieser Runde ist die Verknüpfung mit der Massenkanal-Provenienz: ρ\* = tan 2x schließt die c-Kette an die x-Kette aus H716 an (numerisch auf 4,9e-11), und die Identität δ_e = π/12 − ½ arctan(ρ\*) macht den H167-Mechanismus zur Brücke zwischen Paritätsklasse und gemessenem Versatz. Die Angriffsfläche von Issue #10/#131 liegt jetzt auf: d3/P8 (Bindung), Realisierungswahl (Cσ/Imaginärteil), ρ-Festlegung. OP1/OP3 offen; menschliches Gegenlesen steht aus. Seed-Liste 6/1/8, Register v5.16.0 unverändert (Audit liest nur), nichts veröffentlicht.
