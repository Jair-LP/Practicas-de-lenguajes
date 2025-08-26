
print("Reto 1")
for valor in range(1, 101):
    mult3 = valor % 3
    mult5 = valor % 5

    if mult3 == 0 and mult5 == 0:
        print(valor,"fizzbuzz")
    elif mult3 == 0:
        print(valor,"fizz")
    elif mult5 == 0:
        print(valor,"buzz")
    else:
        print(valor)