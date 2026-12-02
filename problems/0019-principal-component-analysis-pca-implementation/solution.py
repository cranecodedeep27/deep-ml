import numpy as np

def pca(data: np.ndarray, k: int) -> np.ndarray:
    """
    Perform PCA and return the top k principal components.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        k: Number of principal components to return
    
    Returns:
        Principal components of shape (n_features, k), rounded to 4 decimals.
        Each eigenvector's sign is fixed so its first non-zero element is positive.
    """
    # Your code here
    # сначала нужно стандартизировать данные.
    standarded_data = (data - np.mean(data, axis=0)) / np.std(data, axis=0)
    
    # вычислить ковариационную матрицу.
    cov_matrix = np.cov(standarded_data, rowvar=False) # rowvar=False - вычисление ковариации по признакам.

    # найти собственные значения и собственные векторы ковариационной матрицы.
    eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)  # возвращает два массива - собственных значений и векторов.
    # yже остортированные в порядке возрастания массивы.

    # нужно выбрать k собственных векторов, соответствующим самым большим собственным значениям.
    final_vectors = eigenvectors[:, ::-1][:, :k]
    # цикл по k собственным векторам.
    for i in range(k):
        # цикл по каждому значеню внутри вектора.
        for j in range(final_vectors.shape[0]):
            if np.abs(final_vectors[j, i]) > 1e-10:  # проверка величины по условию.
                if final_vectors[j, i] < 0:
                    final_vectors[:, i] *= -1
                    break

    return np.round(final_vectors, 4)