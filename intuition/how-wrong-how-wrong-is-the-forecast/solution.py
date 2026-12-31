def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    error = 0
    for i in range(len(actual)):
        error += (actual[i] - forecast[i])**2
    return error / len(actual)
    
