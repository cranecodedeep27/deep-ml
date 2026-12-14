def all_scores(movies, tastes) -> list[list]:
    # 1. Список, где будем хранить итоговую таблицу table будем возвращать.
    table = []
    # 2. Вложеные циклы.
    for i in range(len(movies)):  # по каждому фильму.
        lst = []
        for j in range(len(tastes[0])):  # по каждому пользвателю.
            score = 0
            for k in range(len(movies[i])):  # по каждому жанру из фильма.
                score += movies[i, k] * tastes[k, j]
            lst.append(score)
        table.append(lst)

    return table