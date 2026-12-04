# Pair-correlation decay and a zero-temperature obstruction in the pure bond-SSH model

Replay the finite checks for pair-correlation decay and a zero-temperature obstruction in the pure bond-SSH model.

**Preprint, sole author: Davis Rens.**

Quick check (see dependencies below): `python -B replay/replay.py`.


[Davis Rens](https://github.com/davrens101)  
SuperMatics (acquired 2026)  
[ORCID 0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197)  
Version 1.0.0

Paper DOI: [10.5281/zenodo.24694280](https://doi.org/10.5281/zenodo.24694280). Supplement DOI: [10.5281/zenodo.24694281](https://doi.org/10.5281/zenodo.24694281).  
Source repository: https://github.com/davrens101/pure-ssh-pair-correlations

## Plain-language summary

Spinful electrons in the pure bond-SSH model hop on a periodic square lattice, with one quantum oscillator on each nearest-neighbor bond and no on-site interaction. At sufficiently high temperature, the magnitude of the equal-time on-site singlet pair correlation has an exponential upper bound in distance, uniform in lattice size, chemical potential, and positive oscillator frequency. At fixed total or exactly balanced spin populations, the bound applies to a thermodynamic limsup at interior densities, not to individual finite lattices. At zero coupling and half filling with positive hopping, the correlation instead falls as an inverse square along a staircase ray when the infinite-lattice limit is taken before zero temperature; small bond coupling alone cannot guarantee exponential decay uniformly in inverse temperature times hopping.

![Exact exponential theorem envelope and algebraic free zero-temperature endpoint at odd graph distances](paper/figures/pair_bound.png)

### Results at a glance

Here $\beta$ is inverse temperature, $t$ is the bare hopping amplitude, $g$ couples hopping to bond displacement, $K$ is the spring constant, $M$ is the oscillator mass, and $\mu$ is the chemical potential. The on-site singlet pair field is $\Delta_x$ and $d_L(x,y)$ is graph distance on the square torus of side $L$.

| Result | Conditions | Finding and limitation |
| :-- | :-- | :-- |
| Thermal decay (proved; Theorem 1) | Pure nearest-neighbor bond-SSH model with no on-site interaction, square torus of side $L\ge4$; $K,M>0$, $\Omega=\sqrt{K/M}>0$; real $t,g,\mu$; $\beta>0$ and $\beta(\lvert t\rvert+g^2/K)\le2^{-10}$. | For distinct sites, $\lvert\langle\Delta_x^\dagger\Delta_y\rangle\rvert\le Aq^{d_L(x,y)}$, with $A=341/103$, $q=32/341$; uniform in $L,\mu,\Omega$. The absolute equal-time row sum including the diagonal is at most $24718511/9834543<3$. |
| Canonical transfer (proved; Theorem 1) | Pure nearest-neighbor bond-SSH model with no on-site interaction, square tori of side $L_j\ge4$ with $L_j\to\infty$; $K,M>0$, real $t,g$, $\beta>0$, $\beta(\lvert t\rvert+g^2/K)\le2^{-10}$; fixed $\beta,t,g,K,M$ and fixed nonzero lattice displacement $r\in\mathbb Z^2$. Either fixed total $N_j$ with $N_j/L_j^2\to n\in(0,2)$, or exact spin balance $N_{j\uparrow}=N_{j\downarrow}$ with $N_{j\uparrow}/L_j^2\to a\in(0,1)$. | Limsup of the absolute equal-time canonical pair correlator at $r$ at most $Aq^{\lVert r\rVert_1}$, with $A=341/103$, $q=32/341$. Not a finite-volume canonical bound. |
| Free endpoint (proved; Proposition 1) | Pure nearest-neighbor bond-SSH model with no on-site interaction, square tori; $g=\mu=0$, $t>0$; fixed staircase-ray displacement $r_m=(m,m-1)$, $m\ge1$; thermodynamic limit before $\beta t\to\infty$. | Exact limit $4/(\pi^4d_m^2)$ at $d_m=2m-1$. No common exponential bound follows from small $\beta g^2/K$ alone if $g=0$ and arbitrary $\beta t$ are allowed. A strict limiting violation of the theorem envelope occurs at $d_m=3$, hence at sufficiently large finite $\beta t,L$. |
| Instantaneous sector comparison (proved; Proposition 2) | Four-site ring $C_4$ at total population $N=4$, instantaneous electronic operator $-(g^2/2K)\sum_bT_b^2$, where $T_b$ is bond hopping. | Minimum $-6g^2/K$ in the fully even sector and in its odd-containing complement, also within the spin-balanced subspace. Not a full phonon-Hamiltonian gap. |
| Shift-method limitation (proved; Appendix E) | Adjacent bonds; fixed $g\ne0$, $K>0$, $\beta>0$ as $\Omega\downarrow0$. | The hopping commutator has norm $2$, so the local shifts do not commute. The free-thermal shift factor diverges and cannot serve as a frequency-uniform small parameter. These results do not rule out every unitary approach. |

The complete hypotheses and formulas appear in Table 1 of the [manuscript](paper/main.pdf).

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
grep -vE ' [*]?(\./)?(README\.md|CITATION\.cff)$' MANIFEST.sha256 | sha256sum -c -
```

Rebuild the manuscript with Tectonic 0.17.0. Reproducible builds use the pinned epoch `1795996800` (2026-11-30 00:00 UTC). The release PDF has 8 pages (152,670 bytes; SHA-256 `a30bf958c450fe2e26f271b7381199bfb5c348786cbb55f7e8209e0e40ce6b5f`).

```sh
cd paper
mkdir -p ../build
SOURCE_DATE_EPOCH=1795996800 tectonic -X compile main.tex --keep-logs --outdir ../build
cp ../build/main.pdf main.pdf
```

## Licenses and provenance

The manuscript is distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) through the paper record. The replay code and repository documentation use Apache-2.0.

AI agents generated the proofs, code and drafts under D. Rens' direction, and separate AI agents performed the independent reviews. This preprint has not been peer reviewed.

AI agents drafted code, proofs and manuscripts under my review; disclosed in each paper.
