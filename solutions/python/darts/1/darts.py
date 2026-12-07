def score(x, y):
    point = 0
    distance = (x ** 2 + y ** 2) ** 0.5
    if distance > 10:
        return point
    if distance <= 10 and distance > 5:
        point += 1
        return point
    if distance <= 5 and distance > 1:
        point += 5
        return point
    if distance <= 1 and distance >= 0:
        point += 10
        return point