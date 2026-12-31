import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    m = np.array(matrix)
    if mode == "column":
        return np.mean(m, axis=0).tolist()
    if mode == "row":
        return np.mean(m, axis=1).tolist()
    
    raise ValueError
