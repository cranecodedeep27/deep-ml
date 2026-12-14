def match(taste, movie):
    score = 0
    for i in range(len(taste)):
        score += (movie[i] * taste[i])
    return score
