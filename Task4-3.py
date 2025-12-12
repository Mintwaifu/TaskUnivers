visota = int(input("Введите высоту елочки:"))
simvol = (input("Введите символ для елочки:"))

for x in range(1, visota - 1):
     print(" " * (visota - x - 1) + simvol * x + "||" + simvol * x)

print("  " * (visota - 3) + "||")
print("  " * (visota - 3) + "||")
