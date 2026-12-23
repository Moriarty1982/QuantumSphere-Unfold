# Beweis-Auftrag, Hinweise und Proben (H639)

Arbeitsunterlagen aus dem Container, unverändert übernommen. Sie sind kein Kriterium des Tests und nicht Teil der QAM-Akte.
Sie liegen hier, damit nachvollziehbar ist, wie die Lean-Beweise entstanden sind und was vor der Vorab-Notiz schon in Lean
gelaufen ist. Die Berichte in `../gegenlesen/` nennen diese Ordner unter ihren Container-Pfaden (`/tmp/leanwork/hinweise/`,
`/tmp/leanwork/probe/`).

- `AGENT_REGELN.md`: der Auftrag an die Beweis-Agenten (ein Agent je Datei), geschrieben nach dem Commit der Vorab-Notiz.
  Er erlaubt neben privaten Hilfssätzen auch private Definitionen und lokale Makros. Das geht über den Wortlaut der
  Vorab-Notiz hinaus („Hilfssätze dürfen dazukommen, aber nur als `private`“) und ist in der Ergebnis-Notiz als Abweichung
  geführt.
- `hinweise/`: Beweisskizzen je Datei von dem Modell, das die Zielaussagen geschrieben hat (von Hand geprüft, nicht in Lean),
  geschrieben nach dem Commit der Vorab-Notiz. `ergaenzung.md` gehört zu den 17 Zusatzaussagen aus dem Nachtrag.
- `proben_vor_vorab/`: Proben aus der Zeit vor der Vorab-Notiz.
  - `K1.lean`, `K2.lean`: die Hilfssätze zu den Koordinaten, `conj_imag` und `gesetzeR_von_ring`. Sie stehen fertig bewiesen
    im vorab festgeschriebenen `Grund.lean`.
  - `K3.lean`, `K4.lean`: Proben der Taktik `cd_linear` und des Koordinatenauszugs. `K4.lean` endet mit einem Platzhalter.
  - `P1.lean`: das linke Alternativgesetz der Oktonionen über jedem kommutativen Ring. Das ist die erste Hälfte der
    Zielaussage `okt_alternativ`; sie war also vor der Vorab-Notiz als Probe bewiesen.
  - `P2.lean`: endliche Auswertungen mit `decide +kernel` über ℤ (Vorzeichenformel für k = 0, 3, 4; χ auf der Basis für
    j = 2, 3; Norm; Zählungen bis j = 2).
  - `P3.lean`, `P5.lean`: Stichproben über ℚ(√3) mit `#eval` (Listen bis j = 2, Produktregel, Alternator).

Die Pfade `/tmp/leanwork/...` und `/opt/lean/...` in den Dateien sind Pfade des Containers. Das in `AGENT_REGELN.md` genannte
Skript `pruefe_aussagen.py` war der Vorläufer von `../k914_aussagen_vergleich.py` und ist nicht übernommen.

Dateizeiten im Container (UTC, nicht durch Commits belegt): Proben 04:20 bis 05:12, Auftrag und Hinweise 05:22 bis 05:33,
`hinweise/ergaenzung.md` 06:01. Die Vorab-Notiz ist um 05:21 committet (adfb7a1).
