# Animal_Salvaje
from Modelo_animal import ModeloAnimal

class AnimalSalvaje(ModeloAnimal):
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color):
        super().__init__(nombre, edad, habitat, dieta, tamaño, color)

    def alimentarse(self):
        return f"{self.nombre} caza o busca su alimento en la naturaleza."

    def adaptacion(self):
        return f"{self.nombre} se adapta a condiciones extremas en su hábitat salvaje."




    