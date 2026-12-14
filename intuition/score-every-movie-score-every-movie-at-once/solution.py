def scores(movies, taste):
    list_scores = []
    for i in range(len(movies)):
        score = 0
        for j in range(len(taste)):
            score += (movies[i][j]*taste[j])
        list_scores.append(score)
    
    return list_scores
        
