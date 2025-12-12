def task6_2():
    my_classmates = ["Шахаева", "Шляхтенко", "Комарова", "Степанова", "Калинина",
                     "Джурабаева", "Телятников", "Ленина", "Коробков", "Вишневская"]

    other_fictional_students = ["Петров", "Гончаров", "Комкова", "Федорова", "Мирная",
                                "Иванов", "Котова", "Сайрова", "Кит", "Мышкин"]

    team = tuple(my_classmates[:5] + other_fictional_students[:5])

    print("Моя группа:", my_classmates)
    print("Другая группа:", other_fictional_students)
    print("\nСпортивная команда:", team)

    print("\nДлина кортежа команды:", len(team))

    sorted_team = tuple(sorted(team))
    print("\nОтсортированная команда:", sorted_team)

    target = "Иванов"
    count = team.count(target)
    print(f"\nФамилия '{target}' в команде: {'да' if target in team else 'нет'}")
    print(f"Фамилия '{target}' встречается {count} раз(а)")
