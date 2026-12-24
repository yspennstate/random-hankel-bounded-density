"""Data for the figures. Run: python fig.py  (numpy only, seeded)."""
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def save(name, header, *cols):
    with open(os.path.join(HERE, name), "w", newline="\n") as f:
        f.write(header + "\n")
        for row in zip(*cols):
            f.write(" ".join("%.6f" % v for v in row) + "\n")


# the functions f_k of the density lemma
r = np.linspace(0.0, 5.0, 251)
cols = [r]
fact = 1.0
for k in range(5):
    if k:
        fact *= 2 * k
    cols.append(r ** (2 * k + 1) * np.exp(-r * r / 2) / fact)
save("fig_modes.dat", "r a b c d e", *cols)

# one example of the two increasing eigenvalues of S + xP + Y
S = np.array([[0.8, -0.3], [-0.3, -0.5]])
P = np.array([[1.0, 0.4], [0.4, 0.6]])
Y = np.array([[0.5, 0.7], [0.7, -0.5]])
x = np.linspace(-3.0, 2.0, 201)
ev = np.array([np.linalg.eigvalsh(S + t * P + Y) for t in x])
save("fig_cross.dat", "x low high", x, ev[:, 0], ev[:, 1])
w, V = np.linalg.eigh(P)
Pmh = V @ np.diag(w ** -0.5) @ V.T
zeros = np.sort(-np.linalg.eigvalsh(Pmh @ (S + Y) @ Pmh))
print("zeros of the two branches", zeros)

# eigenvalues of Gaussian Hankel matrices
rng = np.random.default_rng(20261224)
n, samples = 400, 16
idx = np.add.outer(np.arange(n), np.arange(n))
ev = np.concatenate(
    [np.linalg.eigvalsh(rng.standard_normal(2 * n - 1)[idx] / np.sqrt(n)) for _ in range(samples)]
)
edges = np.linspace(-3.5, 3.5, 57)
count, _ = np.histogram(ev, bins=edges)
dens = count / (ev.size * np.diff(edges))
save("fig_hist.dat", "x density", edges, np.append(dens, 0.0))
print("largest bar", dens.max(), "bar next to 0", dens[len(dens) // 2])
print("m2", np.mean(ev ** 2), "m4", np.mean(ev ** 4), "outside window", np.mean(np.abs(ev) > 3.5))
