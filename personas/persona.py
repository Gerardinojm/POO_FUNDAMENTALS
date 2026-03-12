from mamiferos.mamiferos import Mamifero

class Persona(Mamifero):
    def __init__(self, nombre, edad, especie="humano", habitat="terrestre", tipo_pelo="pelo", gestacion_meses="9", profesion="trabajador", idioma="español"):
        super().__init__(nombre, edad, especie, habitat, tipo_pelo, gestacion_meses)
        self.profesion = profesion
        self.idioma = idioma
        self.piensa = True

    def alimentarse(self):
        print(f"{self.nombre} esta comiendo alimentos variados.")

    def trabajar(self):
        print(f"{self.nombre} esta trabajando como {self.profesion}.")

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Profesión: {self.profesion}")
        print(f"Idioma: {self.idioma}")
        print(f"Piensa: {'Sí' if self.piensa else 'No'}")