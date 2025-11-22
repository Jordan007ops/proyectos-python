# Modelo_Animal

class ModeloAnimal:
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color):
        self.nombre = nombre
        self.edad = edad
        self.habitat = habitat
        self.dieta = dieta
        self.tamaño = tamaño
        self.color = color

    # Métodos base
    def moverse(self):
        return f"{self.nombre} se está moviendo."

    def comunicacion(self):
        return f"{self.nombre} se comunica con otros animales."

    def reproduccion(self):
        return f"{self.nombre} se está reproduciendo."

    def alimentarse(self):
        return f"{self.nombre} se alimenta de acuerdo a su dieta: {self.dieta}."

    def adaptacion(self):
        return f"{self.nombre} se adapta a su hábitat: {self.habitat}."

    def instintos(self):
        return f"{self.nombre} actúa guiado por sus instintos naturales."

    def descansos(self):
        return f"{self.nombre} está descansando."

    def sueño(self):
        return f"{self.nombre} está durmiendo."

    def interaccion_social(self):
        return f"{self.nombre} interactúa con otros de su especie."
