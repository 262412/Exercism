def is_armstrong_number(number):
    if number < 0:
        return False
    num = str(number)
    n = len(num)
    ans = sum(int(d) ** n for d in num)
    return ans == number