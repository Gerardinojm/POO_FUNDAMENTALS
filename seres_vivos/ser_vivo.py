class SerVivo:
    def __init__(self, nombre, edad, especie, habitat):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
        self.habitat = habitat
        self.vivo = True

    def alimentarse(self):
        print(f"{self.nombre} se está alimentando.")

    def respirar(self):
        print(f"{self.nombre} está respirando.")

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Especie: {self.especie}")
        print(f"Hábitat: {self.habitat}")
        print(f"Vivo: {'Sí' if self.vivo else 'No'}")