# main_test_animal.py
from com.mx.curso.poo.Herencia import Animal, Perro, Gato


def probar_animal(animal: Animal):
    print(f"{animal.nombre} dice: {animal.hacer_sonido()}")


def main():
    animales = [
        Perro("Rex"),
        Gato("Mishi"),
        Perro("Firulais"),
    ]

    for animal in animales:
        probar_animal(animal)

    print("\nPrueba directa de los métodos hacer_sonido:")

    perro = Perro("Max")
    gato = Gato("Gato")
    perro.hacer_sonido()
    gato.hacer_sonido()

    print(f"{perro.nombre} dice: {perro.hacer_sonido()}")
    print(f"{gato.nombre} dice: {gato.hacer_sonido()}")


if __name__ == "__main__":
    main()