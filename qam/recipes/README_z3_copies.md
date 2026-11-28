# Z3/Z6 copy recipes (`qam/recipes/z3_copies.py`)

Exact MMA `READOUT` recipes for the Z3 rule of the three G2 copies in the sedenions and for the Z2 of Z6 (branch sign).
They come from round v4.10.0-r76 (Theoremlets r76.5, r76.6, r76.9). Sources are H241, H242 and H245 under
`notes/research/hilbert_shift_felder_2026_11_24/` (`xor_kopien_h241/`, `kernel_xor_h242/`, `z6_zweig_h245/`).

```
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/recipes/examples/z3_copy_rule_mml.json --summary
python -m unittest discover -s qam/recipes -p "test_z3*.py"
```

## Recipes

| `arguments.recipe` | arguments (exact key sets) | what is checked |
|---|---|---|
| `z3.copy-rule` | `assignment: [g1, g2, g3]` (each 0, 1 or 2), or `enumerate: true`, or `phases: [a1, a2, a3]` | H242: is span{1, K1, K2, K3} closed, with K_k = u_{a_k}(e_k) and e3 = e1 e2? The squared residue is computed exactly and compared with sin²(a1+a2+a3). `enumerate` gives all 27 assignments: 9 close, exactly those with g1+g2+g3 ≡ 0 (mod 3). |
| `z3.product-rule` | `alpha`, `beta` or `copies: [g1, g2]` / `copies: "all"`; optional `p`, `q` | H241: checks u_a(p) u_b(q) = −(p·q)[cos(b−a) + sin(b−a) e8] + u_{−(a+b)}(p × q) by exact sedenion multiplication. Without `p`, `q` it checks all 49 pairs of basis units. For copies it gives the table V_i V_j → V_k and the charge k1+k2+k3 ≡ 0 (mod 3). |
| `z6.branch-reflection` | `delta`, `sector` (`"Im"` or `"Re"`) | H245: reduces delta to the fundamental domain [0, π/3] (δ → −δ, δ → δ + 2π/3) and forms the mirror π/3 − δ. It gives the exact signs of cos 3δ on both and the validity conditions in the sector, and says which of the two branches is admissible. |

Angles are rational strings in units of π, for example `"1/12"` for π/12. The product and closure recipes work in Q(√3), so their angles must be
multiples of π/6. Coefficients of `p` and `q` are integers or bounded rational strings. `p` or `q` may also be a basis index 1..7. A malformed
request raises `ValueError`, and the MMA status becomes `reject`.

## Status mapping

- `continue`: the identity holds; or the triple closes; or delta satisfies the validity condition of its sector.
- `guard`:
  - an assignment or phase triple that does not close (as with the marked-ring certificate, a failed structural property is an obligation);
  - in the Im sector, δ > π/12 in the fundamental domain: √m ≥ 0 is violated and a charged-lepton root is negative;
  - in the Re sector, δ > π/6: N̂ real (H173) is violated, b² < 0;
  - any disagreement between the exact computation and the H241/H242 statements (not expected).
- `reject`: wrong keys, wrong types, out of range, or an angle off the π/6 grid where the recipe needs it.

## Derived, set, not blind

Each result carries a `status` block taken from the result notes:

- **Derived:**
  - the product rule, symbolic in k457b, found after the fact while computing (k457c);
  - the Z3 law;
  - the closing residue |sin Σα| and the 9 of 27;
  - the ranges [0, π/12] and [0, π/6], the reflection and the sign of cos 3δ.
- **Set** (also listed in `set_premises` of the receipt):
  - copies of H138 with phase g·2π/3;
  - the Cayley–Dickson convention of k457;
  - the reading "XOR" (H241);
  - the embedding i ↦ e8 and e3 = e1 e2 (H242);
  - N̂ real (H173);
  - √m ≥ 0 as the reading of the measured quantity;
  - circulant sector, tree level, K = 2/3, common rotation φ (H221);
  - sectors under H99.
- **Not blind:** H241 B1/B3, H242 N1–N4 and H245 A–D and F were analytically foreseeable. The blind random control E of H245 is not
  reproduced here.
- **Author decision of 28 Nov 2026, 22:37 (r76.9):** the branch sign is carried as a consequence of the validity conditions. It is a
  consequence only *given* these conditions, and N̂ real is itself set.

## Limits

- Exact only on the π/6 grid for the product rule and the closure. `z6.branch-reflection` accepts any bounded rational multiple of π.
- It does not compute φ, and it does not reproduce the branch choice as a function of φ (k462 part C) or the random control (part E).
- It says nothing physical: copies = generations is not shown (H140–H143). OP4 and OP1–OP5, C5 and C6/T2 stay open.
- Independent check: `checks/z3_copies_gegenprobe.wl` with its actual output in `checks/z3_copies_gegenprobe_out.txt`. It agrees with the
  recipe on all common numbers.
