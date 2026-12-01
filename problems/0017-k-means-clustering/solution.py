import numpy as np

def k_means_clustering(points: list[tuple[float, ...]], 
    k: int, 
    initial_centroids: list[tuple[float, ...]], 
    max_iterations: int
    ) -> list[tuple[float, ...]]:
    # Your code here
    
    points = np.array(points, dtype=float)  # массив, где храним координаты объектов.
    centroids = np.array(initial_centroids, dtype=float)  # массив, где будем хранить пересчитанные координаты центроидов.
    labels = np.zeros(len(points))  # массив меток, какому объекту какой центроид назначен.
    
    lp = len(points) # количество объектов.
    distances = np.zeros((lp, k))  # массив, где будем хранить расстояния от объектов до центроидов.
    
    # Проходимся по всем объектам указанное число итераций.
    for _ in range(max_iterations):
        # два вложенных цикла - вычисление расстояний.
        for i in range(k):
            for j in range(lp):
                distance = np.sum((points[j] - centroids[i])**2) # квадрат евклидова расстояния от объекта до центроида.
                distances[j][i] = distance
                
        # назначаем метки всем объектам.
        labels = np.argmin(distances, axis=1)  # axis=0 по столбцам, axis=1 по строкам индекс минимального.
        # пересчитываем координаты всех центроидов.
        for i in range(k):
            centroids[i] = np.mean(points[labels == i], axis=0)  # высчитывание новых координат первого центроида по среднему значению координат объектов отнесённых к этому центроиду.
    
    # округляем и возвращаем результат.
    final_centroids = centroids.round(4)
    
    # переписать координаты центроидов в виде кортежей.
    final_centroids = [tuple(i) for i in final_centroids]
    
    return final_centroids