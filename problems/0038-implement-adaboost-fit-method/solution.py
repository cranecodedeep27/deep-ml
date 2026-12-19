# Cell 1
import numpy as np
import math

def adaboost_fit(X, y, n_clf):
    n_samples, n_feature = np.shape(X)
    w = np.full(n_samples, (1 / n_samples))
    
    clfs = []
    
    for i in range(n_clf):
        
        min_error = float('inf')
        
        # сначала необходимо пройтись по всем признакам.
        for j in range(n_feature):
            thresholds = np.unique(X[:, j])  # извлечь все уникальные значения текущего признака.
            
            # перебираем все возможные пороги.
            for threshold in thresholds:
                p = 1
                predictions = np.where(X[:, j] >= threshold, 1, -1)
                # вычисляем взвешенную ошибку.
                error = np.sum(w[predictions != y])
                
                # Условие переворота полярности.
                if error > 0.5:
                    p = -1
                    error = 1 - error
                    predictions *= -1
                
                # сохраняем лучшее дерево.
                if error < min_error:
                    min_error = error  # лучшая минимальная ошибка.
                    best_predictions = predictions.copy()  # лучшие предсказания.
                    
                    save_dict = {}  # словарь в котором храним итоговую структуру.
                    # сохраняем полярность, порог, индекс признака.
                    save_dict["polarity"] = p  
                    save_dict["threshold"] = threshold
                    save_dict["feature_index"] = j
        # вычисление лучшего веса дерева.  
        alpha = 0.5 * np.log((1 - min_error) / (min_error + 1e-10))
        save_dict["alpha"] = alpha
        # обновление весов объектов    
        w = w*np.exp(-alpha*y*best_predictions)
        # норамализация весов, чтобы их сумма равнялась единице:
        w = w / np.sum(w)
                    
        # добавляем дерево в ансамбль.
        clfs.append(save_dict)    
    
    return clfs