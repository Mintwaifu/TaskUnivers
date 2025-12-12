def max(n):
    max_cifra = 0
    while n > 0:
        cifra = n % 10
        if cifra > max_cifra:
            max_cifra = cifra
        n = n // 10
    return max_cifra
n = int(input("Введите число:"))
print("Самая большая цифра:", max(n))
