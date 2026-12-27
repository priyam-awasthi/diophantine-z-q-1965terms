# $\mathbb{Z}$ is Diophantine in $\mathbb{Q}$: 138-variable, degree-4, **1,965-term** quartic

Improves the Big O Speedrun `/other/z-diophantine-in-q` record from **2,059 terms** (`Gigabyte0x1337/diophantine-z-q-quartic` @ `233a7e96b371ca3977051e3c091951eaf005da2b`) down to **1,965 terms** (**−94 terms, −4.57%**), strictly beating the leaderboard ranking tuple `(degree, variables, terms, coefficient)`:

| Metric | Upstream (`diophantine-z-q-quartic`) | This submission |
|---|---:|---:|
| Degree | 4 | 4 |
| Variables | 138 | 138 |
| **Terms** (ranked before bits) | 2,059 | **1,965 (−94)** |
| Content | 1 | 1 |
| Max coefficient bits | 314 | 341 |
| Max absolute coefficient | `2.3748×10^94` | `3.2085×10^102` |
| `quartic.txt` bytes | 61,028 | 65,657 |

*(Big O Speedrun ranking rule: "Results rank by degree, then variables, then terms, then coefficient, each lower is better." We also note an alternate 2,059-term, 312-bit certificate in our research history if height-only comparison is ever desired.)*

## Certificate Summary

- `15` nonzero rational witness scalings (`x2..x138` only; input variable `x1` untouched)
- `58` invertible operations (`38` primitive row additions `b*r_i + a*r_j` with `i ≠ j, b > 0`, `20` unitriangular witness shears `x_i ← x_i + (a/b)*x_j` with `i ≥ 2, i ≠ j`)
- `9` positive integer weights (all other rows have weight `1`), guaranteeing $\sum w_i r_i^2 = 0 \iff \forall i, r_i = 0$ over $\mathbb{R}$ (hence over $\mathbb{Q}$)

## Verification

Run from this directory (Python ≥ 3.10, stdlib only):

```sh
python3 -B build.py
python3 -B verify_inverse.py
```

`build.py` checks `source.json` SHA-256 (`d15f0fd58a8e4af8776bdf6ab0e2565030743a917f496b606eec754cb1ec01e0`), replays every operation in `certificate.json` over exact integers/rationals, confirms `variables=138, degree=4, terms=1965, content=1`, and matches `quartic.txt` byte-for-byte. `verify_inverse.py` independently validates invertibility over $\mathbb{Q}$ and rejects 3 negative controls (zero scale, scaling `x1`, zero weight).

## Attribution & AI disclosure

- Upstream source system & `build.py`: `Gigabyte0x1337/diophantine-z-q-quartic` @ `233a7e96b371ca3977051e3c091951eaf005da2b` (see [LICENSE](LICENSE), [NOTICE.md](NOTICE.md)).
- 1,965-term invertible certificate & `verify_inverse.py`: Priyam Awasthi, assisted by Antigravity (Google DeepMind).
