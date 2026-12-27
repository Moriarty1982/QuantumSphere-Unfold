---
test: H675
blind: partial
not_blind: ["H271-Tabelle (m_W-Formel, PDG 80,3625+-0,0077, Korridor [0,549074;0,549784], z_W -0,13/-1,47/-0,62/-0,68) lag vor", "H319-Korridore (m_tau [0,549126;0,549388], Zaehlpostulat nicht im m_tau-Bereich) lagen vor", "H102/m_tau-Formel (k908), gamma_T, PDG-Massen lagen vor", "H670/H673: z_tau(gamma_Z)=2,2678, z_tau(gamma_W)=0,7473 lagen vor", "Autor-Wahl Kandidat 2 ('dann versuche das')"]
---

# Ergebnis H675: β_sym ist m_W-optimal, aber m_τ-disfavoriert (2,27σ); nur ln3/2, Fixpunkt und 2^(1−γ_L) überleben beide scharfen Korridore

**27.12.2026. Vorab-Notiz `Vorab_H675_mW_Korridor.md` (Commit df7444c1, vor der Rechnung). Skript `k950_op1_mw_korridor.py` (mpmath 40, wie k908/k488), Ausgabe `k950_out.txt` + `k950_daten.json`; unabhängige Gegenprobe `k950b_gegenprobe.py` (float + Gitter+Bisektion; Wolfram Engine nicht aktiviert, dokumentiert), `k950b_out.txt`; `vergleich.json` 13/13 in Toleranz. Status: H675a/b nach Wortlaut — Urteil: **trägt teilweise** (die Korridor-Analyse schärft OP1: β_sym (Z1) liegt am m_W-Minimum, aber außerhalb des m_τ-2σ-Korridors; im Schnitt beider Korridore liegen nur ln3/2, der Fixpunkt und 2^(1−γ_L) — keine davon registergetragen).**

## Kontrollen

- K0: reproduziert H271/H319/H670 — m_W-Korridor [0,54907422; 0,54978390] (H271: [0,549074; 0,549784]), m_τ-Korridor [0,54912628; 0,54938809] (H319: [0,549126; 0,549388]), z_W(β_sym) = −0,1317 (H271: −0,13), z_τ(β_sym) = 2,2684 (H670: 2,2678), z_τ(ln3/2) = 0,7473 (H670: 0,7473). PASS.
- Gegenprobe: 13/13 in Toleranz.
- Frame: Ruhemassen (Matrix 2.3, belegt) + Zählregeln (2.2); m_W, m_τ sind M-Ablesungen (Skalare, kein Transportfaktor). Übersetzung ändert das Urteil nicht.

## Ergebnis (Tabelle)

| Kandidat | β | z_W | z_τ | überlebt beide (|z|≤2)? | im 2σ-Schnitt m_W∩m_τ? |
|---|---|---|---|---|---|
| β_sym (Z1, Wurzel) | 0,5494056410 | −0,13 | **+2,27** | **nein** | nein |
| β_pair (H668) | 0,5494056410 | −0,13 | +2,27 | nein | nein |
| 2^(1−γ_L) | 0,5491607 | −1,51 | −1,47 | ja | ja |
| Fixpunkt β=2^(1−γ(β)) | 0,5493155 | −0,64 | +0,89 | ja | ja |
| ln3/2 | 0,5493061 | −0,69 | +0,75 | ja | ja |

Schnitt m_W∩m_τ (2σ) = [0,5491263; 0,5493881]; K1-Scan (20 000 β im m_W-Korridor, Saat 675): 36,9 % des m_W-Korridors erfüllt auch m_τ; β_sym liegt im 41,7-Perzentil von |z_τ| (nicht ausgezeichnet); argmin|z_W| = 0,5494290 (β_sym ist innerhalb 2,3e-5 das m_W-Minimum).

## Warum es teilweise trägt / was es leistet

Die Korridor-Analyse schärft die OP1-Spannung präzise: β_sym (Z1) ist der m_W-optimale Wert (z_W = −0,13, nahe dem Korridor-Minimum 0,5494290), liegt aber mit z_τ = +2,27σ außerhalb des m_τ-2σ-Korridors — konsistent mit H319/k527 („Zählpostulat liegt im m_τ-Bereich nicht, +2,3σ“). Umgekehrt überleben ln3/2, der Fixpunkt und 2^(1−γ_L) beide scharfen Korridore; ln3/2 ist dabei der einzige ausgezeichnete Wert — aber genau die E4-Lesart, die die Zählgleichung um 4,7e-4 verletzt (H673b). Keine der überlebenden Kandidaten ist registergetragen, also wird Z1 nicht hergeleitet — aber die offene globale Frage ist jetzt quantitativ fixiert: β_sym steht am m_W-Minimum und 1,76e-5 oberhalb der m_τ-Korridor-Kante.

## Lesart

Z1 bleibt gesetzt, S2 bleibt gesetzt; Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. OP1 lokal geschlossen im erklärten Rahmen (v5-r184), global offen — mit der scharfen Formulierung: β_sym = m_W-optimum bei m_τ-Spannung +2,27σ. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
