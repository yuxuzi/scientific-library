"""Smoothing of one-dimensional numerical sequences."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


def check_window(values: NDArray[np.float64], window: int) -> None:
    """Raise ``ValueError`` unless ``values`` and ``window`` suit a moving average.

    Parameters
    ----------
    values : numpy.ndarray
        Coerced input; must be one-dimensional.
    window : int
        Window length; must be between 1 and ``values.size``.

    Raises
    ------
    ValueError
        If ``values`` is not one-dimensional or ``window`` is out of range.
    """
    if values.ndim != 1:
        raise ValueError(f"values must be one-dimensional, got {values.ndim} dimensions")
    if not 1 <= window <= values.size:
        raise ValueError(f"window must be between 1 and {values.size}, got {window}")


def moving_average(values: ArrayLike, window: int) -> NDArray[np.float64]:
    """Return the simple moving average of a one-dimensional sequence.

    Each output is the mean of ``window`` consecutive inputs, so the output
    has ``len(values) - window + 1`` elements.

    Parameters
    ----------
    values : array_like
        One-dimensional real numbers.
    window : int
        Number of consecutive values in each average, at least 1 and at most
        ``len(values)``.

    Returns
    -------
    numpy.ndarray
        The averages, as a float64 array.

    Raises
    ------
    ValueError
        If ``values`` is not one-dimensional or ``window`` is out of range.

    See Also
    --------
    numpy.convolve : The general operation this function specialises.

    Examples
    --------
    >>> moving_average([1, 2, 3, 4], window=2)
    array([1.5, 2.5, 3.5])
    """
    arr = np.asarray(values, dtype=np.float64)
    check_window(arr, window)
    kernel = np.full(window, 1.0 / window, dtype=np.float64)
    result: NDArray[np.float64] = np.convolve(arr, kernel, mode="valid").astype(np.float64)
    return result
