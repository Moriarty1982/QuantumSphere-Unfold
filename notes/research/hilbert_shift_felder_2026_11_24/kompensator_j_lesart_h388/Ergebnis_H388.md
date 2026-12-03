# H388 · Welches J meint der Heisenberg-Kompensator ½(1 + J) im Bestand: J_B oder L8⁻¹R8? Ergebnis

03.12.2026. Vorab `Vorab_H388.md` (054defe). Katalog `k616_katalog.md`, Hauptrechnung k616 (Python, `k616_test_h388.py` → `k616_out.txt`), Gegenprobe
k616b (Wolfram, `k616b_out.txt`, 9 exakte Prüfungen, 7 davon trennend). Katalog und Rechnung von einem kleinen Modell, Hypothese, Kriterium und
Urteil vom starken Modell. Python und Wolfram stimmen überein.

**Urteil: trägt teilweise.** Der Bestand benutzt unter dem Namen „Kompensator“ mindestens zwei verschiedene Objekte, und sie trennen sich sauber:
Die Stellen, die mit dem Frame-Tausch rechnen, stimmen nur mit J_B, die Stellen der Kern-Projektion nur mit L8⁻¹R8. Das Feld 𝓗_C der Feldwirkung
stützt sich aber auf keine dieser Stellen. Seine Verweiskette endet bei einem abstrakten J mit J² = 1. Die Weggabel für 𝓗_C entscheidet der Bestand
damit nicht. Seed-Liste: **gleich**.

## A · Katalog
574 Treffer in 30 Dateien, zu 287 Stellen gebündelt; 82 einzeln aufgenommen, 76 mit überprüfbarer Aussage, 205 reine Erwähnungen. Dazu 17 Ergebnis-Notizen
mit „Kompensator“ (Lesart nur stichprobenhaft).

## B · Lesart je Stelle (29 Aussagengruppen)
| Gruppe | Stellen | Lesart |
|---|---|---|
| Frame-Kompensator | r02–r04, r10, r16.1, r23/r24, r28, r30, r51(d), r70, r83, `prop:compensator` (z × J_B z = 2E × B) | **nur J_B** (15) |
| Kern-Projektion | r79.1(b)/(c), H311/v5-r04, r82 (−G² = 2C + ¼), `12_structural_core.tex:722` (Bild = Kern), `thm:lorentz`, v480-r04.1 („linear“) | **nur L8⁻¹R8** (7) |
| abstrakt | C + A = 1, C² = C, CA = 0 (v470/12, 15:3462, 26:82) | beide (nur J² = 1) (2) |
| eigene Lesart | r42/r43: J = i·L_{e7} | dritte (1) |
| unstimmig | `thm:hc-quasiconformal` (μ = b_sym²) | keine (1) |
| ohne Träger | Hardy-Raum (`thm:unitary-equiv`), r30.10, M16, abstrakter lokaler HC | nicht anwendbar (4) |

Trennende Kennzeichen (Wolfram exakt): J_B antilinear ({J_B, L8} = 0), Rang C = 8, auf dem Kern σ_x; L8⁻¹R8 linear, kommutiert mit G, Rang C = 2, auf dem
Kern die Identität. Nur mit L8⁻¹R8 gilt −G² = 2C + ¼; nur mit J_B gelten der Port-Tausch i·C·i⁻¹ = A und z × J z = 2E × B. L8⁻¹R8 ist auf dem
Frame-Doublet nicht definiert; die einzige natürliche Fortsetzung (Identität) verfehlt dort alle Aussagen (gewählte Fortsetzung, offen gesagt).

## C · Das Feld 𝓗_C
𝓗_C = ρ[M16, P_C7]†[M16, P_C7] + σ R_C†R_C (`10_sphaera_and_physics.tex:2289–2301`), verwendet in D_μ (Z. 2065), Ω (Z. 2095), U_HC (Z. 2221). Kette:
𝓗_C → Λ[M16, P_C7] → M16, die „globale Kompensator-Matrix“ (`16_master_model.tex:323`, `26_…:57–68`) → C = ½(id + J) mit MC = CM und C = Π_spec(M)
(`12_structural_core.tex:250–278, 614–622`) → J nur als „Involution, J² = id“. Weder M16 noch P_C7 sind als Matrix gegeben. Keine J_B-Stelle und keine
L8⁻¹R8-Stelle liegt in der Kette.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| Zwei (mit r42/r43 drei) Objekte heißen „Kompensator“; die rechnenden Stellen trennen sich sauber | hergeleitet (blind) |
| 𝓗_C der Feldwirkung hängt nur an einem abstrakten J² = 1 | hergeleitet (Verweiskette) |
| Welche Lesart 𝓗_C hat | **offen**, Weggabel bleibt |
| Mehrheit der rechnenden Stellen ist J_B-artig (15 gegen 7) | Zählung, kein Argument |
| `thm:hc-quasiconformal` stimmt mit keiner Lesart | nachträglich, eigene Prüfung wert |

## Folgen
- **Seed-Liste:** Zahl gleich. Z2-Weggabel bleibt offen; ergänzt: der Bestand entscheidet sie nicht (H388).
- **Namensvorschlag für die nächste Runde** (append-only, nur neue Texte): „Frame-Kompensator“ C_HC = ½(1 + J_B) und „Kern-Projektor“ Π_K = ½(1 + L8⁻¹R8);
  𝓗_C bleibt „Heisenberg-Kompensator-Feld“ mit offenem J.
- **Weggabel bei Marc:** (a) Strang Z2 anhalten, H382–H388 als Runde v5-r10 mit dem Namensvorschlag einbauen (Empfehlung); (b) die Lesart von 𝓗_C
  setzen (J_B oder L8⁻¹R8) als ausdrückliche Setzung; (c) zurück zu OP5.
