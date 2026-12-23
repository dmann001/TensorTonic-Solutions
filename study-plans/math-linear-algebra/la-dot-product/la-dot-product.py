import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    return np.dot(np.array(x,dtype=np.float64), np.array(y,dtype=np.float64))