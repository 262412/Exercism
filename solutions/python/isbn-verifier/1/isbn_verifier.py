def is_valid(isbn):
    number = isbn.replace('-', '')
    if len(number) != 10:
        return False
    for i in number[:9]:
        if not i.isdigit():
            return False
    last = number[-1]
    if not (number.isdigit() or last == 'X'):
        return False
    total = 0
    for i in range(10):
        text = number[i]
        value = 10 if text == 'X' else int(text)
        weight = 10 - i
        total += value * weight
    return total % 11 == 0
    
