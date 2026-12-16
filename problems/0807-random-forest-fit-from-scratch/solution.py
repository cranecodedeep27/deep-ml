# Cell 1
import numpy as np
from collections import Counter

def random_forest_fit_predict(
    X_train, 
    y_train, 
    X_test, 
    n_trees: int = 5, 
    max_depth: int = 3, 
    max_features: int = 2, 
    seed: int = 0
):
    rng = np.random.RandomState(seed)  # генератор seed.
    # Превратили всё в NumPy-массивы.
    X_train = np.array(X_train)
    y_train = np.array(y_train)
    X_test = np.array(X_test)

    N, D = X_train.shape  # распаковываем кортеж: N = объекты, D = признаки.
    
    trees = []  # список, в который будем складывать наши деревья обученные на bootstrap-подвыборках.
        
    for i in range(n_trees):
        # заполним массив индексами объектов.
        bootstrap_indices = rng.choice(N, size=N, replace=True)
        # сделаем bootstrap-подвыборки для объектов и таргетов.
        X_bootstrap = X_train[bootstrap_indices]  
        y_bootstrap = y_train[bootstrap_indices]
        # обучаем дерево на этих бутстрэп-подвыборках.
        tree = build_tree(
            X_bootstrap,
            y_bootstrap,
            max_features,
            max_depth,
            rng, depth=0
        )
        trees.append(tree)  # добавляем дерево в список обученных.
        
    predictions = []
    # внешний цикл по объектам тестовой выборки.
    for x in X_test:
        votes = []  # здесь будем хранить предсказания каждого дерева.
        # внутренний цикл обученным деревьям.
        for tree in trees:
            y_pred = predict_tree(tree, x)
            votes.append(y_pred)
            
        # нужно определить преобладающий класс и положить его в predictions.
        tree_class = majority_class(votes)
        predictions.append(int(tree_class))
        
    return predictions
        
        
def predict_tree(tree, x):
    '''x - один объект их X_test.'''
    # Мы получили дерево, теперь нужно пройти по нему до листьев.
    # условие остановки рекурсии.
    if not isinstance(tree, dict):
        # проверяем является у нас узел словарём, если нет возвращаем метку класса.
        return tree
    
    feature  = tree['feature']  # взяли индекс признака разбиения.
    threshold = tree['threshold']  # взяли порог разбиения.
    
    if x[feature] <= threshold:
        return predict_tree(tree['left'], x)  # движется по левому поддереву.
    else:
        return predict_tree(tree['right'], x)  # движется по правому поддереву.
    


def gini_impurity(y_train) -> float:
    count = Counter(y_train)
    N = len(y_train)
    squared_sum = 0.0
    
    for i in count.values():
        p_k = i / N
        squared_sum += p_k**2
        
    g = 1 - squared_sum
    
    return g

# у нас может быть и не бинарная классификация.
def majority_class(y_train):
    count = Counter(y_train)
    max_count = max(count.values())  # сначала найдём максимальное кол-во объектов среди классов.
    # Проходимся по словарю и ищем есть ли такое же кол-во объектов другого класса?
    candidates = []
    
    for key, value in count.items():
        if value == max_count:
            candidates.append(key)
            
    # теперь выбираем наименьшую метку класса:
    return min(candidates)

# функция, которая ищет лучшее разбиение в узлах.
def find_best_split(X_train, y_train, max_features, rng):
    N, D = X_train.shape
    features = rng.choice(D, size=min(max_features, D), replace=False)  # replace=False - выбор без возвращения.
    
    best_gini = float('inf')
    best_feature = None  # индекс признака по которому выгоднее всего разделить объекты.
    best_threshold = None  # лучший порог для разбиения.
    
    # на каждой итерации работаем только с одним признаком.
    for feature in features:
        values = X_train[:, features]  # получаем всевозможные значения признака.
        unique_values = np.unique(values)  # оставляем только уникальные.
    
        # порогами являются середины между соседними уникальными значениями признаков.
        thresholds = []
        for i in range(len(unique_values) - 1):
            t = (unique_values[i] + unique_values[i+1]) / 2
            thresholds.append(t)
        
        # теперь нужно выбрать лучший порог, по которому минимальный критерий Джини:
        for t in thresholds:
            left_mask = X_train[:, feature] <= t  # в левый узел.
            right_mask = X_train[:, feature] > t  # в правый узел.
        
            y_left = y_train[left_mask]  # здесь метки классов левого узла,
            y_right = y_train[right_mask]  # а здесь правого.
            
            if len(y_left) == 0 or len(y_right) == 0:
                continue
        
            # взвешенная энтропия дочернего узла:
            gini = (len(y_left) / N * gini_impurity(y_left)
            + len(y_right) / N * gini_impurity(y_right)
            )
        
            if best_gini > gini:
                best_gini = gini  # обновление лучшего gini
                best_feature = feature  
                best_threshold = t
        
    return best_feature, best_threshold


def build_tree(X_train, y_train, max_features, max_depth, rng, depth=0):
    # должны построить левое и правое поддеревья после разбиения лучшим порогом.
    # Перед этим нужно записать условия остановки рекурсии (когда узлы становятся листьями и возвращают преобладающий класс)
    if (
        len(np.unique(y_train)) == 1  # когда все объекты принадлежат одному классу.
        or len(y_train) < 2           # когда объектов в листе уже меньше двух.
        or depth >= max_depth         # когда дерево превышает допустимую глубину дерева.
    ):
        return majority_class(y_train)  # предсказываем класс в листе.
    
    # нужно найти лучшее разбиение
    best_feature, best_threshold = find_best_split(
        X_train, y_train, max_features, rng
    )
    # проверить четвёртое условие остановки:
    if best_feature is None:
        return majority_class(y_train)  # если разбиения нет, превращаем этот узел в лист.
    
    left_mask = X_train[:, best_feature] <= best_threshold  # левое поддерево по лучшему порогу.
    right_mask = X_train[:, best_feature] > best_threshold  # Правое.
    
    X_left = X_train[left_mask]  # объекты левого поддерева.
    y_left = y_train[left_mask]  # таргеты левого поддерева.
    
    X_right = X_train[right_mask]  # объекты правого поддерева.
    y_right = y_train[right_mask]  # таргеты правого поддерева.
    
    # теперь нужно повторять пока дерево не построит все ветви до листьев.
    
    # строим левое поддерево:
    left_tree = build_tree(
        X_left, y_left, max_features, max_depth, rng, depth + 1
    )
    
    # строим правое поддерево:
    right_tree = build_tree(
        X_right, y_right, max_features, max_depth, rng, depth + 1
    )
    # Возвращаем результат разбиения
    return {
        "feature": best_feature,
        "threshold": best_threshold,
        "left": left_tree,
        "right": right_tree
    }