# Principal
from Base_Datos import BaseDatos

def menu():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Registrar animal")
        print("2. Mostrar animales")
        print("3. Buscar animal")
        print("4. Eliminar animal")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            BaseDatos.registrar_animal()
        elif opcion == "2":
            BaseDatos.mostrar_animales()
        elif opcion == "3":
            BaseDatos.buscar_animal()
        elif opcion == "4":
            BaseDatos.eliminar_animal()
        elif opcion == "5":
            print(" Saliendo del programa...")
            break
        else:
            print(" Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    menu()
