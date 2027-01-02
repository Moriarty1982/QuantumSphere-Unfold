# H725/k1000b: Entwicklungsläufe und Werkzeuggrenzen

Stand 02.01.2027. Vorab-Commit `36bf68340519ebd8340548d3c009edc66b8b7091`; Werkzeug-Nachtrag `3b0a2016c66870fa741a72cd3cca526842543594` vor der Alternativ-Gegenprobe.

## Wolfram

1. Der direkte lokale Lauf mit `k1000b_lauf1_lokal_nicht_aktiviert.wl` endete mit `not_activated`; die unveränderte Meldung liegt in `k1000b_out_lauf1_nicht_aktiviert.txt`. Der lokale Evaluationsweg des Connectors meldete denselben Status. Es wurde keine Aktivierung versucht und kein Secret abgefragt.
2. Einzelne Wolfram|Alpha-Short-Answers-Abfragen waren erfolgreich und sind in `k1000b_wolfram_partial.txt` wörtlich festgehalten. Sie sind nur Spot-Checks. Die folgende Bisektion und der Full-Results-Endpunkt brachen mit Transportfehlern ab; `k1000b_api_bisektion.json` enthält das Abbruchprotokoll. Eine vollständige Wolfram-Gegenprobe bleibt offen.
3. Nicht interpretierbare API-Formen (`FindRoot` mit symbolischer Summe sowie `Solve`/`Reduce`/`ReplaceAll`) wurden nicht als rechnerische Belege verwendet.

## mpmath-Gegenprobe

1. Lauf 1 mit 50 Stellen bestand alle ausgegebenen Checks, rundete aber die Restintervallbreiten unter etwa `1e-58` bei der Subtraktion zu `0.0`. Die Dateien `k1000b_out_lauf1_intervallrundung.txt` und `k1000b_daten_lauf1_intervallrundung.json` bleiben erhalten. Dieser Lauf wird nicht als Nachweis der Intervallbreiten verwendet.
2. Vor Lauf 2 wurde nur die Auswertung der Restintervalle in einen `workdps(90)`-Kontext gelegt. Wurzel, Summen (50 Stellen, K = 192), Bisektion (200 Schritte), Hypothesen und Schranken blieben unverändert. Lauf 2 weist `A_width = 1.24388352634e-60` und `V_width = 1.41302001236e-58` aus; alle Checks sind PASS.
3. `vergleich.json` vergleicht zwölf Werte zwischen `k1000_out.txt` und `k1000b_out.txt` mit abs und rel höchstens `1e-11`. Vor der QAM-Akte wurden alle zwölf Patterns aufgelöst; keine Abweichung bei den ausgegebenen 35 Stellen.

Keine dieser Korrekturen ändert eine Physikannahme oder ein Vorab-Kriterium. Die fehlende vollständige Wolfram-Prüfung wird im Ergebnis nicht als erfolgreich dargestellt.
