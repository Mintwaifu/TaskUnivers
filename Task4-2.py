n = int(input("Введите число n: "))

sum = 0
factorial = 1

for i in range(1, n + 1):
factorial *= i
    sum +=  factorial

print(f"Сумма факториалов от 1! до {n}! равна: { sum}")
