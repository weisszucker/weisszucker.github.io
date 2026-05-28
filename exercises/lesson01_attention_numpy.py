"""Lesson 1 exercise: scaled dot-product attention with NumPy.

Run:
    python3 exercises/lesson01_attention_numpy.py
"""

import math

import numpy as np


def softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    """Return a numerically stable softmax over the requested axis."""
    # TODO: subtract the max along axis, exponentiate, then normalize.
    raise NotImplementedError("Implement softmax")


def scaled_dot_product_attention(
    q: np.ndarray,
    k: np.ndarray,
    v: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Compute Attention(Q, K, V) = softmax(QK^T / sqrt(d_k))V."""
    # TODO: compute attention weights and return (output, weights).
    raise NotImplementedError("Implement scaled_dot_product_attention")


def _reference_softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    shifted = x - np.max(x, axis=axis, keepdims=True)
    exp = np.exp(shifted)
    return exp / np.sum(exp, axis=axis, keepdims=True)


def run_checks() -> None:
    q = np.array(
        [
            [1.0, 0.0, 0.5],
            [0.2, 1.2, -0.3],
        ]
    )
    k = np.array(
        [
            [1.0, 0.1, 0.2],
            [0.0, 1.0, 0.4],
            [0.3, -0.2, 1.0],
        ]
    )
    v = np.array(
        [
            [10.0, 0.0],
            [0.0, 10.0],
            [4.0, 4.0],
        ]
    )

    weights_expected = _reference_softmax(q @ k.T / math.sqrt(q.shape[-1]), axis=-1)
    output_expected = weights_expected @ v

    output, weights = scaled_dot_product_attention(q, k, v)

    assert weights.shape == (2, 3)
    assert output.shape == (2, 2)
    np.testing.assert_allclose(weights.sum(axis=-1), np.ones(2), atol=1e-7)
    np.testing.assert_allclose(weights, weights_expected, atol=1e-7)
    np.testing.assert_allclose(output, output_expected, atol=1e-7)
    print("All Lesson 1 attention checks passed.")


if __name__ == "__main__":
    run_checks()
