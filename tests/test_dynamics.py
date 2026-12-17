import json
from pathlib import Path

import numpy as np
import pytest

from extended import direct, lift
from model import necklaces, prod, rate, step

cfg = json.loads(Path("config.json").read_text())


@pytest.mark.parametrize("D", range(7))
def test_history(D):
    rng = np.random.default_rng(D)
    x = rng.normal(size=(D + 2, 2))
    h = 0.17
    for a in range(D + 1):
        b = D - a
        for bx, by in [(0.0, 0.0), (1.0, 2.0), (2.0, 3.0)]:
            expected = [
                x[0, 0] - h * 2 * ((1 + bx) * x[a, 1] - bx * x[a + 1, 1]),
                x[0, 1] + h / 2 * ((1 + by) * x[b, 0] - by * x[b + 1, 0]),
            ]
            y = step(a, D, h, bx, by, 2) @ x.ravel()
            np.testing.assert_allclose(y[:2], expected)
            np.testing.assert_equal(y[2:], x.ravel()[:-2])
            for z in [0.0, 1.0, 1j, 0.5 + 0.3j]:
                p = z**D * (
                    z ** (D + 2) * (z - 1) ** 2
                    + h * h * ((1 + bx) * z - bx) * ((1 + by) * z - by)
                )
                assert (
                    abs(
                        np.linalg.det(z * np.eye(len(y)) - step(a, D, h, bx, by, 2)) - p
                    )
                    < 1e-11
                )


def test_period():
    m = [step(i, 1, 1 / 3, 2) for i in range(2)]
    assert rate(cfg["stable"], m) < 1 < rate(cfg["unstable"], m)
    assert np.linalg.norm(m[0] @ m[1] - m[1] @ m[0]) > 0
    for p in range(1, 9):
        for w in necklaces(p):
            assert rate(w, m) == pytest.approx(rate(w[1:] + w[0], m), abs=1e-10)
            assert rate(w, m) == pytest.approx(rate(w * 2, m), abs=1e-10)


def test_svd_and_direct():
    A = np.array([[0.9, 0.1], [-0.1, 0.2]])
    s = np.linalg.svd(A, compute_uv=False)
    M = [lift(A, 1 / 3, i) for i in range(2)]
    for w in [cfg["stable"], cfg["unstable"]]:
        r = max(rate(w, [step(i, 1, x / 3, 2) for i in range(2)]) for x in s)
        assert rate(w, M) == pytest.approx(r, abs=1e-10)
        x = np.arange(12.0)
        x /= np.linalg.norm(x)
        g, history = direct(A, w, 1 / 3, x, 12)
        np.testing.assert_allclose(np.exp(12 * g), np.linalg.norm(prod(w, M) @ x))


def test_boundaries():
    for D, b, h in [(0, 1, 1 / np.sqrt(3)), (1, 2, 1 / np.sqrt(8))]:
        assert rate([0], [step(0, D, h, b)]) == pytest.approx(1, abs=1e-12)
        assert (
            rate([0], [step(0, D, h * 0.999, b)])
            < 1
            < rate([0], [step(0, D, h * 1.001, b)])
        )


def test_cubics():
    Q = np.array(cfg["quadratic"])
    for h in [0.245, 0.25]:
        for i in [0, 1]:
            M = step(i, 1, h, 2)
            assert np.linalg.eigvalsh(0.99**2 * Q - M.T @ Q @ M).min() > 0
