import numpy as np
def precision(y_true, y_pred):
    # Your code here
    TP = ((y_true == 1) & (y_pred == 1)).sum()
    FP = ((y_true == 0) & (y_pred == 1)).sum()

    if TP + FP == 0:
        return 0

    return TP / (TP + FP)
