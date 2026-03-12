from seres_vivos.ser_vivo import SerVivo

class Mamifero(SerVivo):
    def __init__(self, nombre, edad, especie, habitat, tipo_pelo, gestacion_meses):
        super().__init__(nombre, edad, especie, habitat)
        self.tipo_pelo = tipo_pelo
        self.gestacion_meses = gestacion_meses
        self.amamanta = False

    def alimentarse(self):
        if self.amamanta:
            print(f"{self.nombre} esta amamantando a sus crías.")
        else:
            print(f"{self.nombre} no esta amamantando a sus crias, busca comida.")

    def parir(self):
        print(f"{self.nombre} ha dado a luz a sus crias despues de {self.gestacion_meses} meses de gestacion.")

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Tipo de pelo: {self.tipo_pelo}")
        print(f"Meses de gestación: {self.gestacion_meses}")
        print(f"Amamanta a sus crias: {'Si' if self.amamanta else 'No'}")