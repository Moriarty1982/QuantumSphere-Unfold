---
name: backward-model-check
description: Leite für ein physikalisches Modell vom beobachtbaren Ziel rückwärts notwendige Bedingungen her und schließe unpassende Mechanismen vor aufwendigen Parametersuchen aus.
---

# Modellprüfung vom Ziel rückwärts

1. Schreibe Ziel-Observable, Messframe, Einheit, Genauigkeit und getestete Modellklasse auf. Markiere, ob Referenzwert, Skala, Vorzeichen oder Zerlegung schon in den Eingaben stehen.
2. Leite notwendige Bedingungen aus Symmetrie, Erhaltungssätzen, Vorzeichen, Rang, Grenzfällen oder zulässigen Kopplungen ab. Prüfe, ob jede Bedingung tatsächlich aus dem Ziel folgt und in der betrachteten Klasse gilt.
3. Suche vorhandene Operationen und Belege zu jeder Bedingung. Fehlt im Modell eine Operation, formuliere die fehlende Abbildung. Ein neues Feld, eine Kopplung oder ein repräsentativer Grenzfall sind zusätzliche Eingaben.
4. Löse erst rückwärts nach erlaubten Kandidaten, simuliere dann diese vorwärts. Verwende einen bekannten Fehlschlag und, falls verfügbar, eine erfüllende Vergleichskonstruktion als Kontrollen.
5. Bilanziere, was hergeleitet wurde und wohin eine offene Wahl gewandert ist. Begrenze einen Ausschluss auf die tatsächlich geprüfte Klasse. Für einen Test mit Entscheidungskriterium gilt die Projektregel zur Vorab-Notiz.

Projektbeispiele: [OP5-Dipoltransport](../../wiki/OP5-Dipoltransport.md#rückwärtssuche-nach-einer-physikalisch-erhaltenen-größe) und [Stabilitäts-Rückwärtssuche H215](../../notes/research/hilbert_shift_felder_2026_11_24/stabilitaet_rueckwaerts_h215/Ergebnis_H215_Stabilitaet_Rueckwaertssuche.md). Für den Zusammenhang mit einer Messgröße siehe [physikalische Auslese](../physical-readout-matching/SKILL.md).
