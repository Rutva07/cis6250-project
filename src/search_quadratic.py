import numpy as np
from scipy.optimize import linprog

from model import step


def search(h):
    R = np.kron(np.eye(3), [[0, -1], [1, 0]])
    M = step(0, 1, h, 2)

    def sym(B):
        return B + B.T + R.T @ (B + B.T) @ R

    basis = np.unique([sym(E.reshape(6, 6)) for E in np.eye(36)], axis=0)
    families = [basis, 0.99**2 * basis - M.T @ basis @ M]
    cons = []
    for it in range(300):
        if not it:
            P = np.eye(6)
        else:
            res = linprog(
                np.zeros(len(basis)),
                A_ub=-np.array(cons),
                b_ub=-np.ones(len(cons)),
                bounds=(-10000, 10000),
            )
            if not res.success:
                return
            P = np.einsum("i,ijk->jk", res.x, basis)
        done = True
        for X, B in zip([P, 0.99**2 * P - M.T @ P @ M], families):
            e, V = np.linalg.eigh(X)
            for v in V[:, e < 0.01].T:
                cons.append(v @ B @ v)
                done = False
        if done:
            for scale in [1, 10, 100, 1000]:
                Q = np.rint(P / abs(P).max() * scale).astype(int)
                if (
                    np.linalg.eigvalsh(Q).min() > 0
                    and np.linalg.eigvalsh(0.99**2 * Q - M.T @ Q @ M).min() > 0
                ):
                    print(h, it, Q)
                    return
            print(h, it, P)
            return


for h in [0.05, 0.1, 0.125, 0.15, 0.2, 0.22, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.30]:
    search(h)
