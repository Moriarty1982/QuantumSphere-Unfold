# I9 – Vom Wandkontakt bis zum gegenüberliegenden Detektor

Erkundung vom 21.12.2026 auf dem Stand 32a6bf22 nach v5.16.0.
Die Zielwerte waren bekannt. Die Rechnungen ergänzen die
[Grundlagen der Zwei-Sonden-Auslesung](../README.md). OP5 bleibt offen.
Die Zählregeln, die Seed-Liste und das Vorhersageregister bleiben unverändert.

## Was bleibt beim Weiterflug erhalten?

Die beiden Messalternativen beschreiben jeweils **ein ganzes Sondenpaar**.
Bei der untersuchten Präparation am geordneten Wandkontakt beträgt der
Betrag ihres Skalarprodukts 1/2. Derselbe unitäre Paartransport in beiden
Alternativen erhält diesen Wert bis zur Auswahl einzelner Detektorausgänge.
Die beiden Flugrichtungen dürfen dabei unterschiedliche Entwicklungen haben.
Der Erhaltungssatz gilt für jeden Anfangswert. Die Präparation bleibt zu erklären.

Die [Prüfung des Kontaktverlusts](i9_contact_loss.md) trennt den räumlichen
Stromüberlapp in W1 von der internen Besetzung der Kernmoden in H512.
Bei den symmetrisch durchlaufenen endlichen Paketen ist der Kontakt am
Mittelpunkt maximal. Im geraden Beispiel mit zwei unabhängigen Zeigern und
vorgegebenen 45° pro vollständigem Durchgang fällt die Restkohärenz von
1/2 am Mittelpunkt auf null beim Austritt. Eine Kopplung ausschließlich
auf dem Hinweg würde die Hälfte erhalten. Die untersuchten Terme liefern
keine solche Richtungswahl. Auch die Zuordnung zur Rapidität bleibt offen.

## Leseweg durch die 29 Notizen

| Frage | Rechnungen |
|---|---|
| Welche Messung liefert die Hälfte? | [Wandkontakt und Überlappung](i9_phase_overlap.md), [bedingter Dreierschritt](i9_hc_relative.md), [zwei Zeiger](i9_pair_step.md), [Identifikation von Ein- und Ausgang](i9_hc_identification.md) |
| Welche Wege sind unterscheidbar? | [Parität](i9_hc_parity.md), [Wandaustausch](i9_wall_exchange.md), [Dualität](i9_dual_surface.md), [Zeitordnung](i9_op5_order.md) |
| Welches Paar wird präpariert? | [Duale Moden](i9_dual_pair.md), [Regularität](i9_regularity_pair.md), [Casimir und Paarzahl](i9_pair_casimir.md), [stetige Verklebung](i9_pair_glue.md) |
| Wo wird gemessen? | [Naht](i9_pair_seam.md), [globaler Transport](i9_pair_global.md), [136 Zweibosonenzustände](i9_band136.md), [offene Arme](i9_open_arc.md) |
| Was lesen die Detektoren aus? | [Differenzsignale](i9_detector_current.md), [Referenzspeicher](i9_reference_memory.md), [Kernreferenz](i9_core_reference.md), [H561-Kontakt](i9_h561_reference.md) |
| Wo bleibt die Information? | [Kern](i9_core_record.md), [Halo](i9_halo_marks.md), [HC-Projektion](i9_hc_orbit.md) |
| Was geschieht auf dem vollständigen Flug? | [Detektor am Gegenende](i9_full_detector.md), [geometrische Phase](i9_geometric_phase.md), [kontinuierliche Wand](i9_continuous_wall.md) |
| Wann endet die Messkopplung? | [HC am Mittelpunkt](i9_hc_switch.md), [Normalenumkehr und Dualität](i9_normal_hc.md), [räumliche Trennung](i9_contact_loss.md) |

## Reproduktion

Die 41 Python-Skripte aus dem Stamm des Repositorys mit NumPy, SciPy,
SymPy und Qiskit ausführen. Für die jüngste Rechnung genügen die beiden
folgenden Aufrufe.

```sh
python -B notes/research/i9_sonden_hc/weiterflug/i9_contact_loss.py
python -B notes/research/i9_sonden_hc/weiterflug/i9_contact_loss_check.py
```

Zu jedem Python-Skript liegt die gleichnamige Textausgabe bei. Die
Skripte verwenden auch die Matrizen und Routinen im übergeordneten
I9-Ordner. Alle 41 Läufe reproduzierten ihre Ausgaben beim Einbau
bis auf Zeilenenden und nachgestellte Leerzeichen. Die optionale
[Wolfram-Kontrolle](i9_hc_orbit_check.wl) blieb wegen fehlender
Aktivierung der lokalen Engine ungeprüft.
