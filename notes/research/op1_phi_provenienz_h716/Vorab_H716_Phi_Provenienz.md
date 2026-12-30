# Vorab H716 (k991, v5-r230): φ-Provenienz-Sonde — Woher kommt der Messwert φ = 0,0395773 und der Massenkanalwert 6φ; wo genau sitzt d3/P8?

**Zeitpunkt:** vor der Rechnung, 30.12.2026 (Commit dieses Vorabs). **Autor:** „weiter“ (nach H714/H715: die Inventur ist je Zeile komplett; die nächste präzise Frage ist die Herkunft des einzigen Messwertes des Leptonen-Bildes, φ, denn der Massenkanalwert 6φ = 6·Z3 trägt darauf).
**Blindheit:** teilweise blind — Register-φ-Zeile, k525-Zeilen 29/50/61, H158d, H168, H547, H711, H693 lagen vor (scharf gelesen in der Vorbefund-Suche); blind sind die vollständige Fundstellen-Bilanz und die numerische Konsistenzkette.

## Vorwissen geprüft

- **Register** `register_v5_16_0.json`, model_state: „common rotation angle phi=0.0395773 | class: measured | kind: measured input | source: the one measured number of the lepton picture; its sign phi>0 follows (r76.9); … not a symmetric spread of the kernel phase (H292) nor a mixture of the direction phase (H294, r82.11, r82.12); no closed phase sum of the kernel fixes it (H290, H291, r82.9, r82.10)“ — φ ist einer der 3 measured-Zeilen, mit Negativkontrollen.
- **k525** `Abhaengigkeiten_Modellgroessen.md`: Zeile 29: „φ | 0,0395773407 ± 7,8·10⁻⁷ | **Messzahl** (aus m_e/m_μ unter J) | H158d, H168 | geht ein in: H227, Mischung (H207, K2-min, volles Modell)“. Zeile 61: „**(h)** φ = π/12 − θ_e, wobei θ_e die Brannen-Phase aus m_e/m_μ bei festem K ist.“ Zeile 50: „**(s)** H102: Fluss der geladenen Leptonen 3θ_e = π/4 − γ_M/2. Dazu wird ρ² aus m_e/m_μ bestimmt, Ergebnis ist m_τ.“ — die Definition ist (h), die H102-Bindung ist (s).
- **H158d** (`generationszahl_h138/Ergebnis_H158_Albert_Zyklus_und_delta.md`): δ_exp = 0,2222217 ± 7,8·10⁻⁷ (2/9 liegt 0,66σ daneben); 720 Kandidaten, Treffer 0 — bestätigt: kein Treffer. (δ_exp ist die Brannen-Phase δ_e des geladenen Tripels: π/12 − φ = 0,2222221, innerhalb 7,8e-7.)
- **H168** (`delta_h168/Ergebnis_H168_Skala_und_Sektoren.md`): H168a: bei c = 1 liegen die Minima bei π/12 und π/4 (symbolisch bestätigt); „erst Ordnung 6 wählt (H167)“; π/6 − π/12 = π/12 ist die Verschiebung zwischen den Sektoren. H168b: „δ_e = π/12 − x, δ_ν(H99) = π/6 − x mit x = 0,0395773407; Differenz 0; als Mischung c_e = 0,9238205, c_ν = −0,0395980 | Identität 10⁻¹² | bestätigt“. Offener Punkt H168: „warum c = 0 und 1“.
- **H547** (`deck_kern_z2_h547/Ergebnis_H547_...md`): „Unter J_B und X invariant sind genau die Tripel bei 15° + n·30° (…) das ist die Phase π/12 des Im-Baums (H293: Felder bei π/12). Das ist eine Beobachtung nach der Rechnung, kein Test.“
- **H711** (`op1_winkel_h711/Ergebnis_H711_Winkel.md`): „die Leptonenphase θ_e liegt um genau den gesetzten Versatz unter dem verwurzelten Im-Baum-Raster (π/12 − θ_e = Z3)“; d3/P8 ist das isolierte Setzungsstück der Massenformel.
- **Namens-Lage:** Der Bogen nennt φ auch „Z3“ (H695: „γ_M = 6·Z3 = 0,2374638 (Koide-Lesart)“; Skripte: Z3 = 0.0395773). Das Register enthält dagegen ein anderes „Z3“: „the assignment generation -> copy t in Z3 (formerly Z5, a_0 = 30 deg) is the bit B4“ — ein Wörterbuch/eine Zuordnung, kein Zahlenwert. Namens-Kollision dokumentieren.
- **H96-Auslöser** (runde-pflicht-Check, 30.12.2026): nicht gefeuert (DR3 nicht erschienen; siehe H715). Ausweg-Liste: kein Auslöser.
- Nummern: H716/k991 frei (main max H715/k990, keine offenen PRs).

## Aufbau (k991, Audit + leichte Numerik — kein Modelllauf)

- **K0 (Register + Numerik):** Register-Reproduktion (27/15/21; Klassen 14/3/3/1; 44 set-Items; 7 β-LB; φ-Zeile eine der 3 measured). Numerische Kette (float und mpmath 50 im Skript): δ_e = π/12 − φ; z(δ_e vs δ_exp) = (δ_e − 0,2222217)/7,8e-7; x = 0,0395773407; 6φ; γ_H102 = 2(π/4 − 3δ_e); Konsistenz |6φ − γ_H102|; Bericht der Rundungsdifferenz zum Bogen-Wert 0,2374638 (Bogen nutzt Z3 = 0,0395773, 7 Dezimalen).
- **H716a (Fundstellen, ≥ 10):** (1) Register-φ-Zeile (measured, sign r76.9, Negativkontrollen H290–H294); (2) k525 Zeile 29 (Messzahl, H158d/H168); (3) k525 Zeile 61 ((h)-Definition); (4) k525 Zeile 50 ((s) H102); (5) H158d (δ_exp = 0,2222217 ± 7,8e-7, 720 Kandidaten, 0 Treffer); (6) H168a (π/12/π/4-Zweige bei c=1, symbolisch, Ordnung 6 wählt, H167); (7) H168b (x = 0,0395773407, δ_e = π/12 − x, δ_ν = π/6 − x, Differenz 0, Identität 1e-12); (8) H168 offener Punkt („warum c = 0 und 1“); (9) H547 (J_B/X-Invarianz der Tripel bei 15°+n·30°, π/12 des Im-Baums, H293); (10) H711 (π/12 − θ_e = Z3 als gesetzter Versatz; d3/P8 isoliert); (11) Namens-Kollision: Register-„Z3 (formerly Z5, a_0 = 30 deg)“ vs. Bogen-„Z3 = φ“. Je Fundstelle: Datei + Muster + Zitat (Fenster ±250).
- **H716b (Provenienz-Graph):** Knoten mit Klassifikation: m_e, m_μ (PDG, measured); K = 2/3 (postulate J, extern bestätigt H708); Brannen-Form geladener Sektor (set, r4); π/12-Zweig (c = 1, symbolisch H168a; J_B-Invarianz H547/H293; c-Wahl offen); δ_e (gemessen aus m_e/m_μ bei festem K: H158d/Kette); x := π/12 − δ_e (Definition, (h)); φ (Register, measured); δ_ν = π/6 − x (Kreuzprobe H168b, Identität 1e-12); 6φ (Kanalwert, 6×Definitionsgröße); γ = 6φ (Bindung, d3/P8, (s), H102/H711). Kriterium: alle Knoten klassifiziert (measured/set/derived/definition), 0 unklassifiziert, jede Kante mit Fundstellen-Verweis.
- **H716c (Antwort):** (i) Der Wert 6φ wird ohne γ extrahiert (nur Massen + K + Brannen-Form + π/12-Zweig) — Zitate H168b/k525 (h). (ii) Die Bindung γ = 6φ ist das Setzungsstück d3/P8 — Zitate k525 (s)/H711. (iii) Neue dokumentierte offene Kante: c-Wahl (0/1, H168). (iv) Restdefekt-Graph v3 für den Kanalwert: d3/P8 trägt die Bindung; der Wert trägt auf 2 internen Sets (Brannen-Form; c-Wahl), 1 extern entlasteten (K, H708), 2 Messgrößen (m_e, m_μ), 1 doppelt gestützten symbolischen Zweig (π/12: H168a + H547/H293).
- **H716d (negative Kontrolle):** (i) Zitate der Register-Negativkontrollen (H290–H294: φ nicht aus Kern-Phase fixiert); (ii) Neutrino-Kreuzprobe (H168b) als Zwei-Sektoren-Check; (iii) numerische Kontrolle z(δ_e) ≤ 2; (iv) Namens-Kollision mit beiden Zitaten.

## Frame und Versatz

Audit mit leichter Numerik (π, Massenverhältnisse, Differenzen) — keine Modell-Zahlenabbildung. Frame-Werkzeug-Matrix-Zeile „Ruhemassen, Polmassen: invariant (Lorentz-Skalar)“: Ruhemassen sind invariant, θ_e/δ_e/φ sind dimensionslose Winkel, keine Übersetzung nötig; Vergleich in M unverändert. Das Audit ändert kein Urteil der auditierten Runden.

## Hypothesen und Kriterien

- **K0:** Register exakt; z(δ_e vs δ_exp) ≤ 2; |6φ − γ_H102| ≤ 1e-6 (Rundungsboden dokumentiert).
- **H716a:** ≥ 10 Fundstellen aufgelöst, je Zitat; 0 fehlende.
- **H716b:** Provenienz-Graph vollständig (10 Knoten, alle klassifiziert, 0 Lücken).
- **H716c:** Antwort (i)–(iv) mit Zitaten; insbesondere: extrahiert der Wert 6φ ohne γ? (Falls die Quellen zeigen, dass die Extraktion DOCH γ verwendet — Kreisabhängigkeit real — dann anders berichten, Urteil „trägt“ nur mit vollständig dokumentierter Kreis-Kante.)
- **H716d:** Kontrollen PASS (numerisch + Zitate).
- **Urteil:** **trägt**, wenn K0, H716a–d alle erfüllt. **Trägt nicht**, wenn eine Fundstelle fehlt, der Graph lückenhaft ist oder die numerische Kette bricht (dann Unterschied benennen).
- **Erwartung vorab (nicht bindend):** trägt; Wert ohne d3/P8 extrahiert, Bindung = d3/P8; c-Wahl als neue offene Kante; Namens-Kollision nur Dokumentation.

## Folge, vorab festgelegt

- Trägt: Die Herkunft des Massenkanalwerts ist bis auf die PDG-Massen zurückverfolgt und je Kante klassifiziert: Der Wert 6φ ist eine 6-fache Definitionsgröße (π/12 − δ_e) mit gemessenem δ_e; die Bindung an den Zähl-Skalar ist allein d3/P8. Die Angriffsfläche für Issue #10/#131 präzisiert sich: d3/P8 (Bindung) und die c-Wahl (Zweig) sind die beiden verbleibenden internen offenen Stücke der Kanalwert-Kette; π/12 ist doppelt gestützt. OP1/OP3 bleiben offen — kein OP wird als geschlossen dargestellt.
- Trägt nicht: Lücken offen benennen; die Provenienz bleibt bei H714/H715-Stand (Z3 „unter J extrahiert“, Details undokumentiert).

## Guard

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre). Audit-Familie, keine Modell-Änderung. Gegenprobe k991b (mpmath 50, umgekehrte Traversale, Substring-Zitate), `vergleich991.json`.
