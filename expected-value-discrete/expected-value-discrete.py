import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    a = np.asarray(x, dtype=float)
    b = np.asarray(p, dtype=float)
    return np.sum(a*b)