def greater(t):
    return t > 100

celcius = [36.5, 37.0, 39.2, 35.6, 38.7]
farenhiet = list(map(lambda a: 1.8 * a + 32, celcius))
now = list(filter(greater, farenhiet))
print(now)
