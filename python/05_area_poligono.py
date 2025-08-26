from symbol import return_stmt


def calcularArea(poligono):
    if poligono == 1:
        longitud = int(input("ingresa la longitud de un lado: "))
        area = longitud * longitud
        print("La area de un lado es: ",area)
    elif poligono == 2:
        largo = int(input("ingresa el largo de un lado: "))
        ancho = int(input("ingresa la ancho de un lado: "))
        area = largo * ancho
        print("La area de un lado es: ",area)
    elif poligono == 3:
        altura = int(input("ingresa la altura de un lado: "))
        base = int(input("ingresa la base de un lado: "))
        area = (base * altura)/2
        print("La area de un lado es: ",area)
    else:
        print("poligono no disponible")
    return exit()

if __name__ == '__main__':

    print("Selecciona una opcion para calcular")
    print("1_Cuadrado")
    print("2_Rectangulo")
    print("3_Triangulo")
    poligono = int(input("Escribe la opcion: "))
    print(calcularArea(poligono))