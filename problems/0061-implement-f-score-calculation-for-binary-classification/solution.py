# Cell 1
import numpy as np

def f_score(y_true, y_pred, beta):
    TP = np.sum((y_true == 1) & (y_pred == 1))
    FN = np.sum((y_true == 1) & (y_pred == 0))
    FP = np.sum((y_true == 0) & (y_pred == 1))
    
    # Precision.
    if (TP + FP) == 0:
        P = 0
    else:
        P = TP / (TP + FP)
    # Recall.
    if (TP + FN) == 0:
        R = 0
    else:
        R = TP / (TP + FN)
    
    # проверка знаменателя F-Score:
    if (beta**2 * P + R) == 0:
        return 0.0
    else:
         # Считаем F-Score:
        F = (1 + beta**2) * P*R / (beta**2 * P + R)
    return round(F, 3)