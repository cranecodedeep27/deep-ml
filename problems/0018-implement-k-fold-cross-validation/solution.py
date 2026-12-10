# Cell 1
import numpy as np
from typing import List, Tuple

def k_fold_cross_validation(n_samples: int, k: int = 5, shuffle: bool = True) -> List[Tuple[List[int], List[int]]]:
    # Создадим список, в котором будем хранить разделённую выборку.
    crossing_list = []
    # проверка параметра shuffle.
    indices = np.arange(n_samples)  # генерация массива индексов.
    if shuffle:
        np.random.shuffle(indices)  # перемешиваем индексы.
        
    # сколько объектов должно быть в одном фолде.
    one_fold = n_samples // k
    remainder = n_samples % k  # остаток от деления.
    # remainder - это кол-во фолдов, которым необходимов выделить ещё по одному объекту.
    
    # цикл, надо разбить объекты по фолдам, записав в массив crossing_list.
    start = 0  # индекс начала окна.
    for i in range(k):
        if i < remainder:
            fold_size = one_fold + 1
        else:
            fold_size = one_fold
    
        end = start + fold_size  # индекс конца окна.
        test_indices = indices[start:end].tolist()  # берём объекты в валидацию.
        train_indices = np.concatenate((indices[:start], indices[end:])).tolist()  # берём, обучающие индексы. Объединяем два среза через np.concatenate()
        # to.list() - приводи NumPy-массивы в обычные питоновские списки.
        # добавляем в список crossing_list кортеж из 2-ух списков.
        crossing_list.append((train_indices, test_indices))
        start = end  # приравниваем начало окна к его концу.
    
    return crossing_list