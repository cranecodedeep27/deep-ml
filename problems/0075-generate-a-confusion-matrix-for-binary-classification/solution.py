# Cell 1
def confusion_matrix(data):
    # сначала прировняем все элементы матрицы к нулю.
    TP, FN, FP, TN = 0, 0, 0, 0
    # циклом пройдёмся по всем элементам массива data и проверим на принадлежность к элементам.
    for i in range(len(data)):
        if data[i] == [1, 1]:  # TP
            TP += 1
        elif data[i] == [1, 0]:  # FN
            FN += 1
        elif data[i] == [0, 1]:  # FP
            FP += 1
        elif data[i] == [0, 0]:  # TN
            TN += 1
    # создадим матрицу с подсчитанными значениями, которую будем возвращать.
    conf_m = [[TP, FN], [FP, TN]]
    return conf_m