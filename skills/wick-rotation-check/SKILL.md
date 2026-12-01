---
name: wick-rotation-check
description: Prüfe Wick-Rotation, euklidische Fortsetzung und Transferoperatoren bei Zeitentwicklung, diskreten Zyklen, Felddualitäten und KMS-Fragen.
---

# Wick-Rotation prüfen

Identifiziere, was fortgesetzt werden soll: Zeit- oder Boostparameter, Korrelator, Metrik, Wirkung oder Feldvariable. Eine interne Feldphase ist zunächst eine Feldtransformation. Prüfe ihre Kommutation mit der Raumzeitwirkung, bevor du sie mit imaginärer Zeit identifizierst.

- **Hamiltonoperator oder diskreter Zyklus.** Bestimme zuerst die physikalische Einparametergruppe `U(t)=exp(−itH/ℏ)` und ihre Domäne. Bei einem diskreten unitären S mit `S=U(T)` sind Logarithmuszweig und T offene Daten, solange die Dynamik sie nicht bestimmt. Addiere bei Wiederholungen auch die Möglichkeit verschiedener ganzzahliger Zweige im selben Eigenraum. Vergleiche `exp(−τH/ℏ)` zwischen den zulässigen Zweigen. Prüfe Selbstadjungiertheit und untere Schranke, bei Zustandssummen auch Spurbarkeit. Eine KMS-Aussage braucht den Zustand, die Algebra und die ausgewählte Dynamik.
- **Feldtheorie oder Geometrie.** Kläre analytisches Gebiet, Singularitäten, Kontur und Randbedingungen. Setze Metrik, Quellen und Constraints konsistent fort. Prüfe elliptischen Operator und Spektralbereich. Für die Rückgewinnung einer unitären lorentzschen Theorie aus euklidischen Daten prüfe die erforderliche Positivität, etwa Osterwalder–Schrader-Reflexionspositivität bei Schwingerfunktionen.
- **Vergleich.** Halte beobachtbare Konsequenz und Annahmen der Fortsetzung fest. Eine Periodizität oder ein gewählter Logarithmus kann eine Konstruktion kontrollieren. Die physikalische Zeitskala und der Generator müssen aus unabhängigen Modellbedingungen folgen.

In Quantum Sphaera korrigiert [r07](../../notes/research/v4_10_0_r07/Erkundung_Gravitation_Tachyonframe_Dualitaet.md) die Gleichsetzung der Drehung `z=E+iB → iz` mit der Zeitfortsetzung. [H300](../../notes/research/hilbert_shift_felder_2026_11_24/bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md) prüft, ob der interne Strom den Generationenzyklus erzeugt. Siehe auch [Weyl-Darstellungen](../finite-weyl-representations/SKILL.md) und [gravitative Skalen](../gravitational-scale-check/SKILL.md).
