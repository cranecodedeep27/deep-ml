# Cell 1
import math
from collections import Counter

def calculate_entropy(labels: list) -> float:
    """Calculate the entropy of a list of labels."""
    counts = Counter(labels)  # Объект счётчика, который считает 'No' и 'Yes'.
    n = len(labels)
    entropy = 0.0
    
    # цикл нужен для накапливания энтропии.
    for count in counts.values():
        p_k = count / n  # доля объектов в узле, принадлежащих классу k.
        entropy += -p_k*math.log2(p_k)  # здесь накапливаем энтропию.
        return entropy

def calculate_information_gain(
    examples: list[dict], 
    attr: str, 
    target_attr: str) -> float:
    """Calculate the information gain of splitting on attr."""
    # сначала нужно извлечь метки целевой переменной из массива examples.
    labels = [example[target_attr] for example in examples]
    # посчитаем энтропию родительского узла.
    total_entropy = calculate_entropy(labels)
    # возьмём уникальные значения меток из массива attr.
    unique_values = {example[attr] for example in examples}
    
    weighted_entropy = 0.0  # обнуляем энтропию.
    n = len(examples)
    for value in sorted(unique_values):
        # список объектов, которые попадут в конкретный дочерний узел при разбиении.
        subset = [
            example for example in examples 
            if example[attr] == value
            ]
            
        subset_labels = [example[target_attr] for example in subset]  # извлечь метки классов дочернего узла.
        weight = len(subset) / n  # вес дочернего узла.
        subset_entropy = calculate_entropy(subset_labels)  # энтропия дочернего узла.
        weighted_entropy += weight*subset_entropy  # накапливаем энтропию дочерних узлов.
        print(value)  # значение признака.
        print(subset)  # объекты в дочернем узле.
        print(subset_labels)  # метки классов.
    ig = total_entropy - weighted_entropy
    
    return ig
            
def majority_class(examples: list[dict], target_attr: str) -> str:
    """Return the majority class. Break ties alphabetically."""
    labels = [example[target_attr] for example in examples]  # извлечём метки целевого класса.
    count = Counter(labels)  # посчитаем кол-во объектов каждого класса.
    max_count = max(count.values())  # найдём максимальное кол-во объектов класса.
    # выберем класс с учетом алфовитного порядка.
    candidates = [
        label for label, quantity in count.items() 
        if quantity == max_count
        ]
    
    return min(candidates)  # возвращаем классы в алфовитном порядке, если их одинаковове кол-во.

def learn_decision_tree(examples: list[dict], attributes: list[str], target_attr: str) -> dict:
    """Build a decision tree using the ID3 algorithm."""
    # нужно для начала извлечь метки классов текущего узла.
    labels = [example[target_attr] for example in examples]
    # если в узле все объекты принадлежат одному классу.
    if len(set(labels)) == 1:
        return labels[0]
    # если признаки закончились возвращаем мажоритарный класс.
    if len(attributes) == 0:
        return majority_class(examples, target_attr)
    
    best_attr = None  # название наилучшего найденного признака.
    best_gain = -math.inf  # максимальный найденный информационный выигрыш (-inf нужно для первого разбиения).
    
    for attr in attributes:
        # считаем ig по признаку
        gain = calculate_information_gain(examples, attr, target_attr)
        # если признак имеет больший ig выбираем этот признак лучшим.
        if gain > best_gain:
            best_gain = gain
            best_attr = attr
    
    tree = {best_attr: {}}  # структура дерева.
    unique_values = {
        example[best_attr] for example in examples
        }  # значения признаков.
    
    remaining_attributes = [
        attr for attr in attributes 
    if attr != best_attr
    ]  # список оставшихся признаков.
    
    for value in sorted(unique_values):
        subset = [
            example for example in examples 
            if example[best_attr] == value
        ]  # Разбиваем объекты на дочерний узел.
        
        tree[best_attr][value] = learn_decision_tree(
            subset,  # продолжаем разбивать по подмножеству.
            remaining_attributes,  # берём для разбивки уже оставшиеся признаки.
            target_attr
        )
        
    return tree