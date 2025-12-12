import random
secret_number = random.randint(1, 10)
attempts = 3
success = False
print("Угадайте число от 1 до 10. У вас 3 попытки.")
while attempts > 0:
    print(f"\nПопытка {attempts} из 3")
    attempts -= 1
    guess = int(input("Ваш вариант: "))
    if guess == secret_number:
        print(f"Поздравляем! Вы угадали число {secret_number}!")
        success = True
        break
    elif guess < secret_number:
        print("Загаданное число больше.")
    else:
        print("Загаданное число меньше.")
if not success:
    print(f"\nGame over.\nЗагаданное число было: {secret_number}")