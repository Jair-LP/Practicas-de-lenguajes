from collections import Counter #importar coenter para crear un lista de los calacteres de las cadenas

def anagrama(cad1, cad2):

    return Counter(cad1) == Counter(cad2) and cad1 != cad2

if __name__ == '__main__':

    #pedir al usuario que ingrese las palabres con input
    cadena1 = input("Ingresa la primera palabra: ")
    cadena2 = input("Ingresa la segunda palabra: ")

    print(anagrama(cadena1, cadena2))