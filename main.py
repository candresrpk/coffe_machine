from menu import mostrar_opciones
from pedidos import pedir_cafe
from historial import ver_historial

def main():
    mostrar_opciones()
    opcion = int(input("Seleccione una opción (1-3): "))
    
    while True:
        match opcion:
            case 1:
                # pedir cafe
                pedir_cafe()
            case 2:
                # ver historial
                ver_historial()
            case 3:
                # terminar
                print("Opción 3 seleccionada.")
                break
            case _:
                print("Opción no válida.")
        
        mostrar_opciones()
        opcion = int(input("Seleccione una opcion (1-3): "))
            
            
if __name__ == "__main__":
    main()