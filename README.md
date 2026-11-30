# Pair-correlation decay and a zero-temperature obstruction in the pure bond-SSH model

[Davis Rens](https://github.com/davrens101)  
SuperMatics Inc.  
[ORCID 0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197)  
Version 1.0.0

Paper DOI: [10.5281/zenodo.24694280](https://doi.org/10.5281/zenodo.24694280). Supplement DOI: [10.5281/zenodo.24694281](https://doi.org/10.5281/zenodo.24694281).  
Source repository: https://github.com/SuperMatics-Inc/pure-ssh-pair-correlations

## Scope and evidence

With no on-site interaction, the spinful bond-SSH model on square tori of side at least four has exponentially decaying equal-time on-site singlet pair correlations if `beta (|t| + g^2/K) <= 2^-10`. The bound at distance `d >= 1` is `(341/103)(32/341)^d`, uniformly in torus size, chemical potential, and positive oscillator frequency. It transfers to thermodynamic canonical sequences with interior total or balanced spin densities. The prior [attractive-Hubbard SSH bound](https://doi.org/10.5281/zenodo.24406987) assumes a positive on-site penalty and does not cover the pure model with nonzero hopping.

In the free half-filled model, after taking the thermodynamic limit and then the zero-temperature limit, the pair correlator instead equals `4/(pi^4 d^2)` along a staircase ray. Thus small bond coupling alone does not give exponential decay uniform in `beta t`. A separate finite-ring computation excludes a positive even-to-odd sector gap in the specified instantaneous electronic operator. The paper bounds a selected field under stated conditions; it does not locate a transition temperature or establish anything about a material. This preprint has not been peer reviewed.

## Contents and replay

- `paper/main.tex` and `paper/release-ids.tex` build the preprint; `paper/main.pdf` is the corresponding release PDF.
- `replay/replay.py` checks selected finite identities and constants in exact integer, rational, and outward-rounded interval arithmetic. Its mutant mode checks that all 12 guarded defects are rejected. The replay does not formalize the analytic proof.
- `replay/ed_check.py` runs independent-of-proof, floating-point, finite-oscillator-basis sanity checks on a dimer and a four-site ring.
- `MANIFEST.sha256` pins each file in this repository except itself.

With Python 3.12+, install the replay dependencies and run:

```sh
python -m pip install mpmath numpy scipy
python -B replay/replay.py
python -B replay/replay.py --all-mutants
python -B replay/ed_check.py
sha256sum -c MANIFEST.sha256
```

Rebuild the manuscript with Tectonic:

```sh
cd paper && tectonic main.tex
```

## Licenses and provenance

The manuscript is distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) through the paper record. The replay code and repository documentation use Apache-2.0.

AI agents generated the proofs, code and drafts under D. Rens' direction, and separate AI agents performed the independent reviews. This preprint has not been peer reviewed.
