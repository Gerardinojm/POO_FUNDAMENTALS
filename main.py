from seres_vivos.ser_vivo import SerVivo
from mamiferos.mamiferos import Mamifero
from personas.persona import Persona

def mostrar_poo():
     # Crear un arbol como ser vivo
    arbol = SerVivo(nombre="Árbol", edad=5, especie="Planta", habitat="Bosque")
    arbol.mostrar_informacion()
    arbol.alimentarse()

    print("\n")

    # Crear perro como mamifero
    perro = Mamifero(nombre="Rex", edad=3, especie="Perro", habitat="Casa", tipo_pelo="Corto", gestacion_meses=2)
    perro.mostrar_informacion()
    perro.alimentarse()
    perro.parir()

    print("\n")

    # Crear una persona
    jose_gerardino = Persona(nombre="Jose Gerardino", edad=25, profesion="Ingeniero de Sistemas", idioma="Español")
    jose_gerardino.mostrar_informacion()
    jose_gerardino.alimentarse()
    jose_gerardino.trabajar()

    print("\n")

if __name__ == "__main__":
    mostrar_poo()

    # PRUEBA DE CURSO
    # Vamos aveer
    