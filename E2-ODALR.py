# Oscar Daniel Alejandro Lopez Ramirez
# POO Python

import pyfiglet
from colorama import init, Fore, Style
init()
titulo = pyfiglet.figlet_format("Oscar")
print(Fore.BLUE + titulo + Style.RESET_ALL)

class Estudiante():
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def imprimir(self):
        print(f"Nombre: {self.nombre} \nNota: {self.nota}")

    def resultados(self):
        if self.nota >= 60:
            print("Has APROBADO!")
        else:
            print("Has REPROBADO!")

# Crear primer objeto Estudiante
estudiante1 = Estudiante("Oscar", 60)
estudiante1.imprimir()
estudiante1.resultados()
