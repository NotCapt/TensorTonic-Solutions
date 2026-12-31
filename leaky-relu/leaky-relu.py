import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    A = np.asarray(x)
    A = np.where(A < 0, np.dot(alpha, A), A)
    return A