# Cell 1
import numpy as np

def recall(y_true, y_pred):
    TP = np.sum((y_true == 1) & (y_pred == 1))
    FN = np.sum((y_true == 1) & (y_pred == 0))
    # проверка условия для знаменателя:
    if (TP + FN) == 0:
        return 0.0
    return TP / (TP + FN)