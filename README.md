# Pair-correlation decay and a zero-temperature obstruction in the pure bond-SSH model

[Davis Rens](https://github.com/davrens101)  
SuperMatics Inc.  
[ORCID 0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197)  
Version 1.0.0

Paper DOI: [10.5281/zenodo.24694280](https://doi.org/10.5281/zenodo.24694280). Supplement DOI: [10.5281/zenodo.24694281](https://doi.org/10.5281/zenodo.24694281).  
Source repository: https://github.com/SuperMatics-Inc/pure-ssh-pair-correlations

## Plain-language summary

Spinful electrons in this pure bond-SSH model hop on square tori, with one quantum oscillator on each nearest-neighbor bond and no on-site interaction. At positive temperature, if $\beta(|t|+g^2/K)\le2^{-10}$, the equal-time on-site singlet-pair correlation at distinct sites is bounded by $(341/103)(32/341)^d$, uniformly in torus size, chemical potential, and positive oscillator frequency. The canonical result is only a thermodynamic limsup at interior fixed-total density or exactly balanced spin density, not a finite-volume canonical bound. At $g=\mu=0$, $t>0$, the thermodynamic limit followed by zero temperature gives the exact staircase-ray value $4/(\pi^4d^2)$; this refutes a uniform-in-$\beta t$ exponential bound from small $\beta g^2/K$ alone but does not show pair order, locate a transition, or predict material behavior. The four-site result compares an instantaneous electronic operator, not a gap of the full finite-frequency phonon Hamiltonian; this preprint has not been peer reviewed.

![Exact exponential theorem envelope and algebraic free zero-temperature endpoint at odd graph distances](paper/figures/pair_bound.png)

### Results at a glance

| Result | Conditions | Finding and limitation |
|---|---|---|
| Thermal decay (proved; Theorem 1) | Square tori with $L\ge4$; $K,M>0$, $\Omega=\sqrt{K/M}>0$; real $t,g,\mu$; $\beta>0$ and $\beta(|t|+g^2/K)\le2^{-10}$. | For distinct sites, $|\langle\Delta_x^\dagger\Delta_y\rangle|\le Aq^d$, with $A=341/103$, $q=32/341$; uniform in $L,\mu,\Omega$. The absolute row sum including the diagonal is at most $24718511/9834543<3$. |
| Canonical transfer (proved; Theorem 1) | Square tori with $L_j\to\infty$, $K,M>0$, real $t,g$, $\beta>0$, $\beta(|t|+g^2/K)\le2^{-10}$; fixed nonzero $r$ and fixed $\beta,t,g,K,M$; either $N_j/L_j^2\to n\in(0,2)$ or $N_{j\uparrow}=N_{j\downarrow}$ with $N_{j\uparrow}/L_j^2\to a\in(0,1)$. | Limsup at most $Aq^{\|r\|_1}$. This is not a finite-volume canonical estimate. |
| Free endpoint (proved; Proposition 1) | $g=\mu=0$, $t>0$; fixed staircase ray $r_m=(m,m-1)$, $m\ge1$; thermodynamic limit before $\beta t\to\infty$. | Exact limit $4/(\pi^4d_m^2)$ at $d_m=2m-1$. A strict limiting violation of the theorem envelope occurs at $d_m=3$, hence at sufficiently large finite $\beta t,L$. |
| Instantaneous sector comparison (proved; Proposition 2) | $C_4$, $N=4$, instantaneous operator $-(g^2/2K)\sum_bT_b^2$. | Minimum $-6g^2/K$ in fully even and odd-containing sectors, also spin-balanced; not a full phonon-Hamiltonian gap. |
| Shift-method limitation (proved; Appendix E) | Adjacent bonds; fixed $g\ne0$, $K>0$, $\beta>0$ as $\Omega\downarrow0$. | Hopping commutator norm $2$ and free-thermal shift factor diverges. This rules out commuting local shifts and estimates based on that factor, not every unitary approach. |

The complete hypotheses and formulas appear in Table~1 of the manuscript.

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

Rebuild the manuscript with Tectonic. Reproducible builds use the pinned epoch `1795996800` (2026-11-30 00:00 UTC); the reviewed release artifact has 7 pages (143,724 bytes; SHA-256 `a85071268c00e34ce2d83d0a65ed2cd48affe5b88375f77c9dd4403b53e28831`).

```sh
cd paper
SOURCE_DATE_EPOCH=1795996800 tectonic -X compile main.tex --keep-logs --outdir ../build
cp ../build/main.pdf main.pdf
```

## Licenses and provenance

The manuscript is distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) through the paper record. The replay code and repository documentation use Apache-2.0.

AI agents generated the proofs, code and drafts under D. Rens' direction, and separate AI agents performed the independent reviews. This preprint has not been peer reviewed.
