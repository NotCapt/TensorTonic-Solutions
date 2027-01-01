from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x = np.asarray(x)

    mean = float(np.mean(x))
    median = float(np.median(x))

    counts = Counter(x)
    max_count = max(counts.values())
    mode = float(min(k for k, v in counts.items() if v == max_count))

    return {
        "mean": mean,
        "median": median,
        "mode": mode
    }