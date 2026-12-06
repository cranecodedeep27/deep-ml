# Cell 1
import numpy as np

def f_score(y_true, y_pred, beta):
    TP = np.sum((y_true == 1) & (y_pred == 1))
    FN = np.sum((y_true == 1) & (y_pred == 0))
    FP = np.sum((y_true == 0) & (y_pred == 1))
    # Precision.
    P = TP / (TP + FP)
    if (TP + FP) == 0:
        P = 0
    # Recall.
    R = TP / (TP + FN)
    if (TP + FN) == 0:
        R = 0
    
    # Считаем F-Score:
    F = (1 + beta**2) * P*R / (beta**2 * P + R)
    # проверка знаменателя F-Score:
    if (beta**2 * P + R) == 0:
        return 0.0
    return round(F, 3)