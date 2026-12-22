"""
Ejemplo de herencia Multiple en Python
"""


class Volador:
    def volar(self):
        return "Estoy volando"


class Nadador:
    def nadar(self):
        return "Estoy nadando"


class Pato(Volador, Nadador):
    def __init__(self, nombre):
        self.nombre = nombre

    def presentarse(self):
        return f"Soy {self.nombre}"


if __name__ == "__main__":
    pato = Pato("Donald")

    print(pato.presentarse())
    print(pato.volar())
    print(pato.nadar())

    # MRO (Method Resolution Order): indica el orden en que Python busca métodos.
    print(Pato.__mro__)
