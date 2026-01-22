def menu_cafes():
    print(' ---- Menu de Café ---- ')
    print("1. Espresso... $2.00")
    print("2. Latte... $2.50")
    print("3. Cappuccino... $3.00")
    print("4. Salir")

    opcion = int(input('Ingrese el número de su opción: '))
    return opcion


def pedir_cafe():
    opcion = menu_cafes()
    while True:
        match opcion:
            case 1:
                print("Has pedido un Espresso.")
                with open("historial.txt", "a", encoding="utf-8") as archivo:
                    archivo.write("Espresso - $2.00\n")
            case 2:
                print("Has pedido un Latte.")
                with open("historial.txt", "a", encoding="utf-8") as archivo:
                    archivo.write("Latte - $2.50\n")
            case 3:
                print("Has pedido un Cappuccino.")
                with open("historial.txt", "a", encoding="utf-8") as archivo:
                    archivo.write("Cappuccino - $3.00\n")
            case 4:
                print("Saliendo del menú de café.")
                break
            case _:
                print("Opción no válida.")
        
        opcion = menu_cafes()