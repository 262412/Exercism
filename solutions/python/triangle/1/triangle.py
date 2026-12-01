def is_valid_triangle(sides):
    a, b, c = sides
    if a <= 0 or b <= 0 or c <= 0:
        return False
    return a + b >= c and b + c >= a and a + c >= b
    
def equilateral(sides):
    return is_valid_triangle(sides) and len(set(sides)) == 1

def isosceles(sides):
    return is_valid_triangle(sides) and len(set(sides)) <= 2


def scalene(sides):
    return is_valid_triangle(sides) and len(set(sides)) == 3
