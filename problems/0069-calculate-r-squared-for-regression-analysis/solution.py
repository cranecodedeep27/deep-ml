# Cell 1
import numpy as np

def r_squared(y_true, y_pred):
    ss_res = np.sum((y_true - y_pred)**2)  # SSE -- сумма квадратов остатков (ошибок модели).
    ss_tot = np.sum((y_true - np.mean(y_true))**2)  # SST -- сумма квадратов отклонений от среднего.
    rs = 1 - (ss_res / ss_tot)
    return rs