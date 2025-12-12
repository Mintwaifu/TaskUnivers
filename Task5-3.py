def rectangle(a,b):
    return a*b
def krug(r):
    return 3.14 * r * r
def treug(a,h):
    return 1/2 * a * h
print("Площаль какой фигуры вам нужно рассчитать?")
print("1 - прямоугольник")
print("2 - круга")
print("3 - треугольника")
vibor = input("Введите номер")
if vibor == "1":
    a = float(input("введите длину:"))
    b = float(input("введите ширину:"))
    print("Площадь прямоугольника равна :", rectangle(a,b))
elif vibor == "2":
    r=float(input("введите радиус:"))
    print("Площадь круга равна:", treug(a,r))
elif vibor == "3":
    a = float(input("введите основание треугольника:"))
    h = float(input("введите высоту;"))
    print("Площаль треугольника равна:", treug(a,h))
else:
    print("Такой фигуры нет")
