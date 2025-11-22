# Animal_Domestico
from Modelo_animal import ModeloAnimal

class AnimalDomestico(ModeloAnimal):
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color):
        super().__init__(nombre, edad, habitat, dieta, tamaño, color)

    def interaccion_social(self):
        return f"{self.nombre} convive de forma cercana con los humanos."

    def descansos(self):
        return f"{self.nombre} descansa cómodamente en el hogar."


