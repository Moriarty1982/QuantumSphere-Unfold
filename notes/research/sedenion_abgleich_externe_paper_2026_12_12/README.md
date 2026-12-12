# Erkundung: Abgleich unseres Sedenion-Bestands mit externen Sedenion-Papieren (12.12.2026)

**Status:** Erkundung (Literaturabgleich), keine H-Nummer, keine Rechnung gegen den Bestand, rückwärts bestimmt. Seed-Liste und Register v5.13.0 unverändert. OP1–OP5 offen.

## Ausgangspunkt
Anlass: Prüfung der offenen OPs gegen fremde Physikliteratur (OP1–OP5) und den Bereich Kryptoanalyse. Der engste strukturelle Kontakt sind externe Arbeiten, die ebenfalls mit 16-dimensionalen Sedenionen (Cayley-Dickson) arbeiten.

## Die externen Arbeiten

| Papier | Algebra | Generationen-Mechanismus | Eichgruppe | Massen |
|---|---|---|---|---|
| arXiv:2308.14768 (Tang & Tang, Symmetry 16(5):626, 2024, doi:10.3390/sym16050626) | reelle Sedenionen S | drei Oktonion-Unteralgebren von S, je eine Generation | 24 SU(5)-Generatoren aus Sedenion-Basis (5×5-Lambda-Matrizen, GUT-Link) | keine Koide-/Massen-Vorhersage; Higgs bleibt |
| arXiv:1904.03186 (EPJC 79:446, 2019, doi:10.1140/epjc/s10052-019-6967-1) | komplexifizierte Sedenionen C⊗S | primitiver Idempotent spaltet C⊗S in drei C⊗O-Unteralgebren mit gemeinsamem Quaternion-Anteil; minimale Linksideale von Cℓ(6) = je eine Generation | SU(3)c × U(1)em ungebrochen gehalten | keine |
| preprints.org 202511.0427; Zenodo 14721382 (Tang-Gruppe) | nicht-assoziative sedenionische QED | Assoziator physikalisch (Self-Energy), keine UV-Divergenzen | — | Zenodo-Preprint behauptet „unified mass formula" (Koide-artig), nicht etabliert |

## Unser Modell daneben
- Gleiche Algebra: reale Sedenionen N=16, Cayley-Dickson (wie 2308.14768).
- Generationen anders: nicht drei Oktonion-Unteralgebren, sondern drei Kopien je Cayley-Dickson-Verdopplung (ℍ→𝕆→𝕊, Bedingung t₂(3t₁²−t₂²)=0, H477); B4 = relatives S₃-Element Kopie↔Generation (H466). H576: die 0°/60°/120°-Marken sind Differenzen a−b mod 3, keine Kopien-Bahn.
- Komplexifizierung: 1904.03186 lebt in C⊗S; unser H583 (v5-r92, k856) zeigte G e1 = −(e1 e8)/2 ≠ 0 — i = L_{e1} macht G nicht ℂ-linear, das äußere i ist kein Algebra-Element. Auf dem Kern V = span{e0,e8} ist die Algebra exakt M₂(R), assoziativ; die Nicht-Assoziativität sitzt außerhalb.
- Massen: K = 2/3 aus der Zählregel auf dem 2-dim Kern (Gewicht 2, H474); gemessen K_PDG = 0,6666605115 = 2/3 − 6,2·10⁻⁶ (0,91σ, Erkundung koide_pdg_abweichung_2026_12_12). Volles Register v5.13.0 mit Massen und Mischungen. Keines der externen Paper kennt β_sym = 0,5494056410 oder die Register-Kopplungen (z. B. H112: s12·cos²θ13 = Ω_M).

## Kryptoanalyse-Berührungspunkte (Randnotiz)
- Cayley-Dickson-Algebren sind bereits Krypto-Werkzeug: Oktonionen für Key-Exchange/RSA-Generalisierung (AAECC 2021, doi:10.1007/s00200-019-00402-1), rauschfreie FHE über Sedenionen (post-quantum), Cayley-Dickson über Z_p (Axioms 13, 351, doi:10.3390/axioms13060351), Clifford-Calibration-PQC (arXiv:2608.00636). Die Nicht-Assoziativität ist dort das Sicherheitsmerkmal.
- Mess-Seite (OP3/Z2): Device-independent QKD (Reviews 2025/26), Sicherheit über Entropic Uncertainty Relations + Entropy Accumulation (arXiv:2507.07365), Randomness Certification aus Bell-Verletzungen (arXiv:2601.18534), PR-Boxen/No-Signaling. Unser Z2 („Kern-Zustand ist Ausgang der HC-Messung im J_B-Kanal") ist strukturell dasselbe Muster wie die DI-Zertifizierung über Korrelationen.

## Vergleichsergebnis
- Konfliktpotenzial gering, aber real: Die C⊗S-Konstruktion (1904.03186) setzt ℂ-Linearität voraus, die unser Bestand nicht hergibt (H583); umgekehrt erklären deren Unteralgebren die Drei, die wir über die Kopien (H477) erhalten.
- Keines der Paper leitet β_sym = 0,5494… her oder begründet Koide-2/3 aus anerkannten ersten Prinzipien — OP1 bleibt Alleinstellungsmerkmal.

## Mögliche Folgetests (Vorschläge, Entscheidung des Autors)
1. Sind die „drei Kopien je Verdopplung" (H477) strukturell dieselben drei (C⊗)O-Unteralgebren mit gemeinsamem Quaternion-Anteil, die 1904.03186/2308.14768 nutzen? Prüfbar an der Sedenion-Multiplikationstafel (Kopie ↔ Unteralgebra).
2. Primitiver Idempotent (1904.03186) gegen unseren Kernprojektor (Seite (1+J)/2 des Lichtrands, H475/H476).
3. Assoziator: Tang-Gruppe macht ihn physikalisch (QED); bei uns ist die Algebra auf V assoziativ — klären, in welchen Unteralgebren der Assoziator nicht verschwindet.

## Quellen
- arXiv:2308.14768 — https://arxiv.org/abs/2308.14768 (Symmetry 16(5):626, doi:10.3390/sym16050626)
- arXiv:1904.03186 — https://arxiv.org/abs/1904.03186 (EPJC 79:446, doi:10.1140/epjc/s10052-019-6967-1)
- preprints.org 202511.0427; Zenodo 14721382 (Tang-Gruppe, sedenionische QED/Massenformel)
- Koide-Literatur: Wikipedia Koide formula; arXiv:hep-ph/0505220; arXiv:1201.2067; arXiv:1809.00425; philarchive IRMT
- Kryptoanalyse: doi:10.1007/s00200-019-00402-1; doi:10.3390/axioms13060351; arXiv:2608.00636; arXiv:2507.07365; arXiv:2601.18534; arXiv:2505.14243; Rev.Mod.Phys. 94, 045007; arXiv:2112.06784; PRX Quantum 5, 010340
- OP-Definitionen: wiki/Offene-Probleme.md; Issues #10 (OP1), #189 (OP2), #131 (OP3), #11 (OP4), #12 (OP5), #17 (Register)
