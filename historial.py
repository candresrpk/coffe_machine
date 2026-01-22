archivo_pedidos = "historial.txt"


def ver_historial():
    print("----- Historial de Pedidos -----")
    try:
        with open(archivo_pedidos, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            if contenido:
                print(contenido)
            else:
                print("No hay pedidos en el historial.")
    except FileNotFoundError:
        print("No se ha encontrado el archivo de historial.")