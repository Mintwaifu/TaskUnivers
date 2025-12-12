import random

def task6_1():
    numbers = [random.randint(0, 100) for _ in range(5)]
    num = int(input())

    if num in numbers:
        print("Поздравляю, Вы угадали число!")
    else:
        print("Нет такого числа!")
