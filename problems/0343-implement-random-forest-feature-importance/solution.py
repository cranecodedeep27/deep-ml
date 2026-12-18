# Cell 1
def random_forest_feature_importance(trees: list, n_features: int) -> list:
    if not trees:
        return [0.0] * n_features  # если лес пуст, вернуть список нулей.
    result = [0.0] * n_features
    # надо циклом пройтись для каждого словаря и просуммировать все значения impurity_decrease.
    for tree in trees:
        # вторым списком будем перебирать узлы разрезов.
        for node in tree:
            feature_index = node["feature_index"]
            result[feature_index] += node["impurity_decrease"]
    # массив заполнен, теперь нужно выполнить нормализацию результата.
    total_importance = sum(result)
    result = [x / total_importance for x in result]
    
    return result