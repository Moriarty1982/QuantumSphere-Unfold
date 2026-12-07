# Methoden für alle Sprachmodelle

Jede Methode liegt als lesbare Datei `SKILL.md` vor. Wähle die Methode passend zur Aufgabe und lade nur deren Datei und die benötigten Referenzen. Bei einem Modell ohne automatische Skill-Erkennung genügt es, die Datei direkt zu öffnen oder ihm als Projektdatei zu geben. Zusätzliche Werkzeuge sind in den einzelnen Methoden als mögliche Ausführungswege beschrieben.

| Aufgabe | Methode |
|---|---|
| Von einer Beobachtung auf notwendige Modellbedingungen zurückschließen | [Modellprüfung vom Ziel rückwärts](backward-model-check/SKILL.md) |
| Einen mathematischen Zustand einer Messgröße zuordnen | [Physikalische Auslese](physical-readout-matching/SKILL.md) |
| Vermittlung, propagierende Pole, Stabilität und Lichtkegel prüfen | [Vermittler und Kausalität](mediator-causality-check/SKILL.md) |
| Produkte, Assoziatoren und Unterräume in Cayley–Dickson-Algebren prüfen | [Oktonionen und Sedenionen](octonion-sedenion-check/SKILL.md) |
| Weyl-Relation, CCR, Stone–von Neumann oder einen endlichen Zyklus prüfen | [Weyl-Darstellungen](finite-weyl-representations/SKILL.md) |
| Zeitentwicklung analytisch fortsetzen | [Wick-Rotation](wick-rotation-check/SKILL.md) |
| Rechen-Frame, invariante und übersetzte Teile eines Werkzeugs bestimmen (Pflicht in jeder Vorab-Notiz) | [Frame-Werkzeug-Matrix](../notes/anleitungen/frame-werkzeug-matrix.md), Modul [`tools/framematrix/`](../tools/framematrix/README.md) |
| Planck-Skalen, Vakuumenergie, gravitative Kopplung und Frames vergleichen | [Gravitative Skalen](gravitational-scale-check/SKILL.md) |
| Auswahlregeln, Feinabstimmung und Schleifenkorrekturen prüfen | [Symmetrieschutz](symmetry-protection-check/SKILL.md) |
| Höhere Ableitungen eliminieren und die Kompatibilität einer Quelle prüfen | [Finite-Jet-Kompatibilität](finite-jet-compatibility/SKILL.md) |
| Gespeicherte QAM/MMA-Belege, Prämissenspuren oder Maschinenvergleiche prüfen | [QAM-Belegprüfung](qsc-qam-evidence/SKILL.md) |
| Vorhersagen festschreiben oder eine neue Messung auswerten | [Vorhersage-Register](qsc-prediction-register/SKILL.md) |
| Messbare Parameterkombinationen und Entartungen bestimmen | [Parameter-Identifizierbarkeit](parameter-identifiability/SKILL.md) |
| Beziehungen zwischen Feldgleichungen, Quellen und Randflüssen herleiten | [Noether-Identitäten](noether-identity-check/SKILL.md) |
| Schwere Felder eliminieren und Kopplungen an einer Schwelle abgleichen | [Effektive Kopplungen und Schwellenabgleich](eft-threshold-matching/SKILL.md) |
| Orientierungen und Vorzeichen bis zur Messgröße verfolgen | [Händigkeit und Vorzeichen](orientation-sign-audit/SKILL.md) |
| Schaltkreise, Messstatistik und ihre klassische Auswertung prüfen | [Quantenprotokolle](quantum-protocol-verification/SKILL.md) |
| Zählregeln, Entartungen und Zustandssummen vergleichen | [Zählregeln und Zustandssummen](state-counting-audit/SKILL.md) |
| QAM-Aussagen, MML-Anfragen und MMA-Quittungen anlegen, prüfen und einordnen (Frame, Status, Prämissen, Hash, Register, Kern, feste Regeln) | [QAM, MML, MMA](qam-mma-mml/SKILL.md) |
| Folgen und Residuen auf Wiederholung, Periode und Übergänge prüfen (Frequenz, Kasiski, Friedman, Markov, Vernam) | [Krypto-Musterscan](crypto-pattern-scan/SKILL.md) |
| Periode in Strom oder Schwingungssignal finden und nachschärfen (Kasiski, Hash, Markov, Bombe/Sieb, Menü-Auslese, Newton, gedämpfte Schwingung) | [Krypto-geführte Persistenz-Analyse](persistence-analysis/SKILL.md) |
| Treffer und Muster gegen Zufall und durchsuchte Lesarten abwägen | [Zufall und Look-elsewhere](chance-look-elsewhere/SKILL.md) |

Die [Projektabläufe](../notes/anleitungen/README.md) regeln Sitzungsstart, Hypothesentests, Rundeneinbau und Veröffentlichung. Für getrennte Prüfaufträge stehen auch die modellübergreifenden Rollen [Theorieprüfung](../agents/theory_auditor.md), [Release-Prüfung](../agents/release_guardian.md) und [Werkzeug-Extraktion](../agents/tool_extractor.md) zur Verfügung. Die schreibgeschützte QAM-Prüfrolle nutzt die gleichnamige Methode. Oberflächen-Metadaten oder Delegationsadapter verweisen auf diese Dateien.

[VM-Stack und Rechnernachweis](VM-STACK.md) dokumentiert die geprüfte Bereitstellung der Methoden im QAM-Kontext und die verbleibenden Voraussetzungen für Turing-Vollständigkeit.
