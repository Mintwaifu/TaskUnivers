    if n == 0:
        return "0"
    dvoich = ""
    while n > 0:
          dvoich= str(n%2) + dvoich
          n = n//2
    return dvoich
perevod = int(input("Введите десятичное число:"))
print("Число в двоичной системе будет:", des(perevod))
