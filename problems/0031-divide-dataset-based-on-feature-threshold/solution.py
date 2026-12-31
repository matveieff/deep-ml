import numpy as np

def divide_on_feature(X, feature_i, threshold):
    # Your code here
    A = X[X[:, feature_i] >= threshold]
    B = X[X[:, feature_i] < threshold]

    return A, B
