# Zeitmaß des Frame-Registers und Kugelmoden

Für eine einzelne Kugelmode vom Grad l fällt die Amplitude durch isotrope Diffusion mit exp[−l(l+1)s], s=Dt. Bei Gleichsetzung ihrer Abschwächung mit dem dokumentierten Registerwert b=1/γ_L ist s=log(γ_L)/(l(l+1)). Für die Grade 1, 2 und 3 folgt:

| Grad | s | Rückkehrfraktion | m_τ [MeV] |
|---:|---:|---:|---:|
| 1 | 0,311550028 | 0,005389397 | 1774,07068 |
| 2 | 0,103850009 | 0,000002081 | 1777,13297 |
| 3 | 0,051925005 | rund 7·10⁻¹⁰ | 1777,13416 |

Die aus dem Tau-Zentralwert rückgerechnete Zeit 0,187599485 verlangt eine Abklingrate 3,32143799, zwischen den Raten 2 und 6. Auch der aus dem Tau-Fehler übertragene Zeitbereich [0,172488;0,198433] liegt vollständig zwischen den Zeiten für Grad 1 und 2. Kein einzelner ganzzahliger Grad reproduziert daher diese Auslese. Die Halbierung der Dipolzeit ergibt beispielhaft 1777,08106 MeV, liefert aber ebenfalls nicht den Zentralwert und ist keine Auswahlregel.

Mit einer konvexen Kombination aus Dipol und Quadrupol wäre der Registerwert zur benötigten Zeit erreichbar. Aus b=f exp(−2s)+(1−f) exp(−6s) folgt f=0,584021 am Zentralwert und etwa 0,513 bis 0,630 über das Tau-Intervall. Dies ist eine Rückrechnung, keine aus H297 hergeleitete Mischung. Das dokumentierte Register ist ein Bloch-Vektor, sodass eine Quadrupolkomponente der Auslese zusätzlich zu begründen wäre. Die drei berechneten Zeiten und Tau-Ausgaben verwenden das vorherige Diffusionsmodell, nicht eine neue physikalische Wirkung. Wolfram Language liefert die Moden- und Massenrechnung; für den sehr kleinen Grad-3-Rückfluss wurde der in der Datei angegebene endliche Modenausbau verwendet. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
