# Cell 1
import numpy as np
def performance_metrics(actual: list[int], predicted: list[int]) -> tuple:
    """actual -- список истинных меток класса,
    predicted -- список предсказанных меток класса."""
    
    actual = np.array(actual, dtype=float)
    predicted = np.array(predicted, dtype=float)
    
    # TP, TN, FP, FN:
    TP = np.sum((actual == 1) & (predicted == 1))
    TN = np.sum((actual == 0) & (predicted == 0))
    FP = np.sum((actual == 0) & (predicted == 1))
    FN = np.sum((actual == 1) & (predicted == 0))
    
    confusion_matrix = [[TP, FN], [FP, TN]]
    
    accuracy = 0.0 if (TP + TN + FP + FN) == 0 else (TP + TN) / (TP + TN + FP + FN)
    
    # Precision
    P = 0.0 if (TP + FP) == 0 else TP / (TP + FP)
    
    # Recall
    R = 0.0 if (TP + FN) == 0 else TP / (TP + FN)

    # F1-Score
    f1 = 0.0 if P + R == 0 else 2*P*R / (P + R)
        
    # specificity
    specificity = 0.0 if (TN + FP) == 0 else TN / (TN + FP)
    
    # NVP
    negativePredictive = 0.0 if (TN + FN) == 0 else TN / (TN + FN)
          
    return confusion_matrix, round(accuracy, 3), round(f1, 3), round(specificity, 3), round(negativePredictive, 3)