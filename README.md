# Chromatic completion counterexamples

A research note and reproducible verification concerning the disjoint-union conjecture of Eunice Gogo Mphako-Banda and Johan Kok, *Stability in respect of chromatic completion of graphs*, Open Journal of Discrete Applied Mathematics **5**(2), 11–18 (2022).

- [Journal article — DOI: 10.30538/psrp-odam2022.0074](https://doi.org/10.30538/psrp-odam2022.0074), Conjecture 1 (journal HTML), Section 4.
- [Preprint — arXiv:1810.13328v1](https://arxiv.org/abs/1810.13328), Conjecture 4.2.

## Main result

The conjectured construction combines optimal minimum-color colorings of the components. Even when both components admit balanced chromatic colorings, this construction need not maximize chromatic completion of their union.

For $G=C_5\cup P_4$, the best separate-coloring construction allows 18 added edges, whereas the exact chromatic completion number is 19.

| Coloring | Cycle (cyclic order) | Path (linear order) | Combined class sizes | Added edges |
|---|---|---|---|---:|
| Best componentwise minimum-color coloring | ABABC | ACAC | 4, 3, 2 | 18 |
| Optimal union coloring | ABABC | CABC | 3, 3, 3 | 19 |

More generally, for $G_t=C_5\cup P_{6t+4}$, with integer $t\geq0$,

$$\zeta(G_t)=12t^2+30t+19,$$

$$R(G_t)=9t^2+27t+18,$$

where $R$ denotes the best completion obtainable when each component uses only its own chromatic number of colors. Thus

$$\zeta(G_t)-R(G_t)=3t^2+3t+1.$$

The gap is unbounded. The note proves these identities without computational assumptions.

| t | Path order | R | Exact | Gap |
|---:|---:|---:|---:|---:|
| 0 | 4 | 18 | 19 | 1 |
| 1 | 10 | 54 | 61 | 7 |
| 2 | 16 | 108 | 127 | 19 |
| 3 | 22 | 180 | 217 | 37 |

## Files

- [LaTeX source](research-note.tex): definitions, proof, and discussion of the published notation.
- [Verification script](verify.py): exhaustive enumeration for the nine-vertex example, and exact color-count dynamic programming for larger members of the family.
- [Verification output](verification.txt): recorded output of the script.

## Reproduce

Requires Python 3.8 or newer; no external dependencies.

```bash
python verify.py
```

Use `python verify.py --max-t 10` to test additional family members. The script counts all 720 proper labeled three-colorings of the base example, and checks the unrestricted and componentwise-restricted optima. The dynamic program tracks attainable path color counts, not every individual coloring.

To rebuild the note with a standard LaTeX installation:

```bash
pdflatex research-note.tex
pdflatex research-note.tex
```

## Scope and status

The printed conjecture uses a product where the cross-component edge count naturally calls for a sum. The note distinguishes the intended edge-counting interpretation from a literal reading and shows that the example defeats both under the stated conventions. It does not claim minimality or a first published disproof. A targeted literature search on 7 December 2026 did not identify an earlier disproof; priority is not established. This is a research note, not a peer-reviewed publication.
