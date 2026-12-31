import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    a = np.asarray(X)
    mean = np.mean(a, axis=axis, keepdims=True)
    stdev = np.std(a, axis=axis, keepdims=True)
    newstd = np.where(stdev > eps, stdev, 1.0)
    return (a - mean) / newstd
    