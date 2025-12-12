if number > 0:
    max_digit = 0
    n = number
    while n > 0:
        digit = n % 10
        if digit > max_digit:
            max_digit = digit
        n = n // 10
    print(f"Наибольшая цифра в числе {number}: {max_digit}")