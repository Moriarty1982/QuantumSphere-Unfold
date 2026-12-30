# Vorab H714 (k989, v5-r228): OP1-Restdefekt-Graph v2 — Konsolidierungs-Audit des Massen-Bogens H693–H713

**Zeitpunkt:** vor der Rechnung, 30.12.2026 (Commit dieses Vorabs). **Autor:** „weiter" (Übergabe nach H713: OP1-Restdefekt-Graph v2 als natürlicher nächster Schritt; Issue #10: „Restdefekt/Zusatzannahmen explizit angeben").
**Blindheit:** teilweise blind — H692 (Restdefekt-Graph, 7 load-bearing set-Items der β-Kette, 44 set-Items, Receipt vorliegend), H693–H713 (Massen-Bogen mit Eindeutigkeitskette H710/H712/H713) und die Register-Sonde lagen vor; blind ist allein die Konsolidierungs-Zahl (wie viele neue load-bearing set-Items der Massenkanal-Schluss trägt und ob der Graph lückenlos ist).

## Vorwissen geprüft

- `notes/research/op1_restdefekt_graph_h692/` (k967/k967b): Audit nach Wortlaut auf Register v5.16.0 — 27 entries, 15 blocks, 21 model_state, 44 set-Items, **7 load-bearing** der β-Kette (Zähl-Postulat S2, postulate J/K=2/3, γ/β-Readings); K1-negativ: nur der β_sym-Token selbst innerhalb 5e-8. OP1 lokal geschlossen (v5-r184), global offen.
- `notes/research/op1_global_h693/` bis `op1_registersonde_h713/` (21 Runden): Massen-Bogen — H695 Koide-Pfad 6·Z3 (kein β-Treffer, Spannung bleibt), H699 Skalar-Prämisse (offen markiert: „Standardphysik, nicht aus dem Bestand hergeleitet"), H703 Massenseite anpassbar (t = 0,9996413, rel. 3,6e-4 genügen; θ-Form nicht erzwungen), H706 c-Fenster [5,99770; 6,00149], H708 K = 2/3 extern (z_K = −0,43), H709 m_τ(6φ) Koide-exakt (−0,0065σ), H710 Doppel-Anker eindeutig 6φ (Margin γ_W 0,314σ; Prämisse entlastet), H711 Zählung ist Bit-Summe, H712 Kanalwahl dreifach erzwungen (Existenzfenster [0,1872521; 0,3325609], T-Zweig z = −2617), H713 Register-Sonde 0 Treffer (register-weit robust).
- Wiki `Offene-Probleme.md`: Uhrfenster-Herleitungstext (r65) verloren — die θ-Relationsform hat keinen erhaltenen Herleitungstext im Bestand.
- Ausweg-Liste: kein Auslöser getroffen (kein Zwei-Frame-Scheitern, kein β_sym-Verhältnis-Rechenlauf, kein neuer Datenauslöser).
- Nummern: H714/k989 frei (github/main max H713/k988, keine offenen PRs).

## Aufbau (k989, Audit — kein Modelllauf)

- **K0 (H692-Reproduktion):** Register `qam/recipes/data/register_v5_16_0.json` unverändert — Reproduktion der H692-Kontrollen: 27 entries, 15 blocks, 21 model_state, 44 set-Items, 7 β-LB, β_sym-Token vorhanden. Schranke: exakt (Integer-Gleichheit).
- **H714a (Bogen-Graph):** 21 Runden-Ordner H693–H713 als Knoten; je Knoten muss Vorab- und Ergebnis-Datei existieren und ein Urteil (trägt/widerlegt/trägt teilweise …) im Ergebnis stehen; Kanten aus den Vorab-„Vorwissen"-Verweisen auf frühere H-Nummern. Kriterium: 21/21 Knoten auflösbar, 0 ohne Urteil.
- **H714b (Massenkanal-Kette, 14 Glieder, fest):** (1) 6φ = 6·Z3 Kanalwert [H706/H710/H713], (2) θ(γ) = (π/4 − γ/2)/3 [H703], (3) Koide-Wurzel/Ansatz r2 ∈ [0.49, 0.52] [H695/H703/H710], (4) m_e, m_μ Eingabemassen [H703], (5) PDG-m_τ 1776,93 ± 0,09 [H703], (6) K = 2/3 [H694/H708], (7) Doppel-Anker-Kriterium |z_PDG| ≤ 2, |z_diff| ≤ 0,1 [H709/H710], (8) Skalar-Prämisse [H699/H710], (9) Zählkanal-Ausschluss γ_Z [H700/H712/H713], (10) Wand-Ausschluss γ_W [H697/H698/H699], (11) Bit-Summe [H711], (12) β-Kette (7 LB set-Items, H692), (13) Z3 = 0,0395773 Register-Messzahl [H695], (14) Frame-Abbildung β_of(γ_L), T6 [H683/H695]. Je Glied: Fundstelle (Datei + Muster), Klassifikation nach Wortlaut mit fester Token-Tabelle — **set**: „gesetzt", „Prämisse", „Ansatz", „Postulat", „Konvention", „offen markieren", „nicht aus dem Bestand hergeleitet"; **derived**: „hergeleitet", „erzwungen", „erzwingt", „belegt", „folgt", „widerlegt", „robust", „trägt"; **measured**: „PDG", „Messzahl", „gemessen", „extern bestätigt" — plus Belegzitat. Kriterium: 14/14 klassifiziert, 0 ohne Fundstelle.
- **H714c (Konsolidierung):** n_LB_neu = Zahl der Ketten-Glieder mit Status set (ohne die 7 alten); Gesamt-Restdefekt v2 = 7 + n_LB_neu − overlap (Token-Abgleich gegen die H692-7er-Liste); vollständige Liste drucken. Kriterium: Restdefekt als Zahl + Liste angebbar, keine Lücke.
- **H714d (negative Kontrolle):** (i) Widerspruchsfreiheit: kein Glied mit konfligierenden Status-Token über Dateien hinweg ohne dokumentierten Übergang (Übergänge zählen und benennen; erwartbar: Skalar-Prämisse set → entlastet, H710). (ii) Spezifität: gemessene Anker (Glieder 4–6, 13) dürfen nicht als set klassifiziert werden. Kriterium: 0 unklassifizierte Widersprüche; 0 fälschlich set.

## Frame und Versatz

Audit, kein Rechenlauf, keine Zahlenabbildung — Werkzeug ist Textparsing, die Frame-Werkzeug-Matrix ist nicht am Werk. Die auditierten Runden selbst rechnen im M-Frame: β_of(γ_L) = sqrt((γ_L−1)/(γ_L+1)) als Abbildung nach M (T6, thm:symmetric-frame, Zeile „Ruhemassen, Polmassen: invariant"), Ruhemassen invariant; kein zusätzlicher Faktor, Vergleich in M. Das Audit prüft nur, ob dieser Status im Wortlaut so steht; es ändert kein Urteil der auditierten Runden.

## Hypothesen und Kriterien

- **H714a:** 21/21 Knoten mit Vorab + Ergebnis + Urteil → Bogen-Graph lückenlos; sonst Lücke benennen.
- **H714b:** 14/14 Ketten-Glieder mit Fundstelle und Klassifikation → Kette explizit; sonst trägt nicht.
- **H714c:** Restdefekt v2 = 7 + n_LB_neu − overlap als Zahl und Liste; Erwartung vorab (nicht bindend): n_LB_neu ≈ 4 (θ-Form, Koide-Ansatz, Doppel-Anker-Konvention, Skalar-Prämisse) — der Wortlaut entscheidet, nicht diese Erwartung.
- **H714d:** 0 unklassifizierte Widersprüche, 0 fälschlich gesetzte Messanker.
- **Kontrolle K0:** H692-Reproduktion exakt (27/15/21/44/7). Schranken nicht lockern.
- **Urteil:** **trägt**, wenn K0 exakt, H714a 21/21, H714b 14/14, H714c lückenlos, H714d erfüllt. **Trägt nicht**, wenn irgendeine Lücke (Knoten ohne Urteil, Glied ohne Fundstelle/Klassifikation, K0-Reproduktion scheitert — dann Register- oder Methodenänderung benennen).

## Folge, vorab festgelegt

- Trägt: Der Restdefekt der OP1-Massen-Seite ist nach dem Bogen H693–H713 als Graph v2 explizit: die alten 7 β-LB-Items (Zählseite, Register unverändert) plus die n_LB_neu neuen set-Items der Massenseite, mit Übergängen und Anpassbarkeits-Befunden (H703: 3,6e-4). OP1 bleibt offen — der Restdefekt ist dokumentiert, nicht getilgt; kein OP wird als geschlossen dargestellt. Nächster Sinn: die verbliebenen set-Items (allen voran die θ-Form ohne erhaltenen Herleitungstext) benennen die offenen Punkte von Issue #10 präzise.
- Trägt nicht: Lücken offen benennen; OP1-Restdefekt bleibt bei H692-Stand (Zählseite) plus undokumentierter Massenseite — beides sagen.

## Guard

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht. Audit-Familie, keine Modell-Änderung. Gegenprobe k989b (andere Traversale, Rohtext-Regex), `vergleich989.json`.
