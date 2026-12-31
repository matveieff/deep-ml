import numpy as np

def compressed_col_sparse_matrix(dense_matrix):
    """
    Convert a dense matrix into its Compressed Column Sparse (CSC) representation.

    :param dense_matrix: List of lists representing the dense matrix
    :return: Tuple of (values, row indices, column pointer)
    """
    a = np.array(dense_matrix).T

    values = a[a != 0]
    _, row_indexes = np.nonzero(a)
    counts = np.count_nonzero(a, axis=1)
    col_ptr = np.insert(np.cumsum(counts), 0, 0)
    return values.tolist(), row_indexes.tolist(), col_ptr.tolist()
