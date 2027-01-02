# H725 — Z1-Tensor und M-Punktauswahl

**Urteil: widerlegt** für die geprüfte Herleitungsroute. H725a liefert im deklarierten Quellenkreis einen Negativbefund (4/4 Pflichtbrücken nicht erfüllt); H725b ist durch die Isotropie-Obstruktion widerlegt. Alle numerischen Kontrollen bestehen. OP1 bleibt offen.

## Festgelegte Abfolge

- Vorab-Notiz vor der Rechnung: `36bf68340519ebd8340548d3c009edc66b8b7091`.
- Datierter Werkzeug-Nachtrag vor der mpmath-Gegenprobe: `3b0a2016c66870fa741a72cd3cca526842543594`.
- Hauptrechnung und Gegenprobe: `caf875e854a56c10ed9f3a5c0b0b2c1cba0218fd`.
- Ergebnisnotiz: `2f43e1d4ac2512141fb88dbaae1077f2544a41e8`.
- Finale QAM-Dateien und diese README werden im anschließenden Buchführungscommit versioniert.

## Rechnung und Gegenprobe

- `k1000_z1_tensor.py`: mpmath 80 Stellen, K = 256, sympy-Tensoralgebra und zitierbasierter Audit T1–T4.
- `k1000b_gegenprobe.py`: unabhängige mpmath-Rechnung mit 50 Stellen, K = 192, 200 Bisektionsschritten und 90 Guard-Stellen nur für die Restintervalle.
- `vergleich.json`: zwölf Werte, abs und rel höchstens `1e-11`; alle zwölf bei den ausgegebenen 35 Stellen gleich.
- `k1000b_entwicklung.md`: nicht aktivierter Wolfram-Lauf, API-Abbruch und der preserved erste mpmath-Lauf mit Intervallrundung.
- `k1000b_wolfram_partial.txt`: erfolgreiche Wolfram|Alpha-Einzelabfragen, ausdrücklich nur Spot-Checks. Eine vollständige Wolfram-Gegenprobe bleibt offen.
- `k1000_reviews.md`: unabhängige Read-only-Reviews einschließlich der T2-Bewertungsdifferenz (0/4 streng gegen 1/4 eingeschränkt; Urteil unverändert).

## QAM/MMA

Finale Erzeugung nach dem Ergebniscommit:

```text
python -m qam.tools.htest_record make notes/research/op1_z1_tensor_h725 --test H725 --compare notes/research/op1_z1_tensor_h725/vergleich.json
```

Ergebnis:

- **MMA-Status:** `continue`
- **Receipt:** `f49162e8608ef5f9`
- **Record:** `ED459197`
- **Dateien im QAM-Rollenschema:** 15
- **Vergleiche:** 12/12 `agree: true`
- **Blindheit:** `partial`, vier `not_blind`-Gründe
- **Git-Reihenfolge:** `vorab_before_computation: true`
- **Verify:** `notes/research/op1_z1_tensor_h725/qam: H725 ok (continue)`

`k1000_fundstellen.md`, `k1000_reviews.md` und `k1000b_entwicklung.md` sind committed, werden aber von `role_of` als weitere Markdown-Dokumente nicht in das QAM-Rollenschema aufgenommen; nur `Vorab*` und `Ergebnis*` haben dort eine Markdown-Rolle.

**Lokale Grenze:** `qamcheck` wurde nicht ausgeführt, weil im Checkout weder die Binary noch Lake/Lean installiert ist. Das ist kein bestandener `qamcheck`; die CI-Prüfung bleibt getrennt.

## Guards

Seed-Liste **6 Zahlen, 1 Bit, 8 Setzungen** und Register v5.16.0 unverändert. OP1–OP5, C5 und C6/T2 bleiben offen; H102 bleibt widerlegt/eingefroren; CT-001/CT-002 unverändert. Keine Veröffentlichung und kein Zenodo-/Tag-/Release-Schritt. Die QAM-Quittung ist Buchführung und schließt weder die fehlende vollständige Wolfram-Prüfung noch ein offenes Problem.

Nächste freie Nummern: **H726, k1001, v5-r240**.
