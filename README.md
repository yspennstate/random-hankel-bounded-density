# A bounded density for the limit law of random Hankel matrices

The paper proves that the limit law of random Hankel matrices with independent, identically distributed entries of
variance one has a density bounded by e^{-1/2}. For Gaussian entries the same bound holds for the expected empirical
spectral distribution at every size n ≥ 2, also after adding any deterministic real symmetric matrix.

Yitzchak Shmalo

The paper is [`main.pdf`](main.pdf) and its source is `main.tex`. To rebuild it, run `pdflatex main.tex` until the references
settle.

`fig.py` computes `fig_modes.dat`, `fig_cross.dat` and `fig_hist.dat`, the data for the figures. It needs NumPy and
uses fixed random seeds.

Math Brain: https://github.com/yspennstate/math-brain-public and https://yspennstate.github.io/math-brain/

DOI: [10.5281/zenodo.25603003](https://doi.org/10.5281/zenodo.25603003)
