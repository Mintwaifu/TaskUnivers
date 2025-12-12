total = 0
print("Вводите числа по одному. Для завершения введите -1")
while True:
    num = float(input())
    if num == -1:
        break
    total += num
print(f"Сумма введенных чисел: {total}")