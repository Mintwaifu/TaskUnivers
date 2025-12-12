def task7():
    filename = "2-МЗ-4.txt"

    with open(filename, 'w', encoding='utf-8') as file:
        print("Вводите данные студентов (для завершения введите 'стоп'):")
        while True:
            surname = input("Фамилия: ")
            if surname == 'стоп':
                break
            email = input("Email: ")
            file.write(f"{surname}: {email}\n")

    print("\nСписок студентов:")
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            print(line)
