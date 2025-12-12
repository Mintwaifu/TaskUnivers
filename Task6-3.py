import operator

def task6_3():
    monthly_precipitation = {'Январь': 45, 'Февраль': 30, 'Март': 40, 'Апрель': 60, 'Май': 55,
                             'Июнь': 80, 'Июль': 75, 'Август': 85, 'Сентябрь': 50, 'Октябрь': 65,
                             'Ноябрь': 70, 'Декабрь': 35
                             }

    sorted_months = sorted(monthly_precipitation.items(), key=operator.itemgetter(1))
    print(sorted_months)
