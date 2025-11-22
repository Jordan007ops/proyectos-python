# Base_Datos
from Animal_Salvaje import AnimalSalvaje
from Animal_Domestico import AnimalDomestico

animales = []  # "Base de datos" en memoria

class BaseDatos():

  def registrar_animal():
    print("\n--- Registrar Animal ---")
    tipo = input("Tipo (salvaje/domestico): ").lower()
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    habitat = input("Hábitat: ")
    dieta = input("Dieta: ")
    tamaño = input("Tamaño: ")
    color = input("Color: ")

    if tipo == "salvaje":
        animal = AnimalSalvaje(nombre, edad, habitat, dieta, tamaño, color)
    elif tipo == "domestico":
        animal = AnimalDomestico(nombre, edad, habitat, dieta, tamaño, color)
    else:
        print("Tipo inválido.")
        return

    animales.append(animal)
    print(f" {nombre} ha sido registrado correctamente.")

  def mostrar_animales():
    print("\n--- Lista de Animales ---")
    if not animales:
        print("No hay animales registrados.")
    else:
        for i, a in enumerate(animales, start=1):
            print(f"{i}. {a.nombre} ({a.__class__.__name__}) - {a.habitat}")

  def buscar_animal():
    nombre = input("\nIngrese el nombre del animal a buscar: ")
    for a in animales:
        if a.nombre.lower() == nombre.lower():
            print(f"\nEncontrado: {a.nombre}, tipo {a.__class__.__name__}")
            print(a.moverse())
            print(a.alimentarse())
            print(a.interaccion_social())
            return
    print(" Animal no encontrado.")

  def eliminar_animal():
    nombre = input("\nIngrese el nombre del animal a eliminar: ")
    for a in animales:
        if a.nombre.lower() == nombre.lower():
            animales.remove(a)
            print(f" {nombre} eliminado correctamente.")
            return
    print(" No se encontró ese animal.")
