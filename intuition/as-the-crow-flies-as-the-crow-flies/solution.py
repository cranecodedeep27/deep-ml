def distance(a, b):
    c = 0
    for i in range(len(a)):
        c += ((a[i] - b[i]))**2
    return c**0.5
