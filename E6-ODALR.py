# Oscar Daniel Alejandro Lopez Ramirez
# POO Python

import pyfiglet
from colorama import init, Fore, Style
init()
titulo = pyfiglet.figlet_format("Oscar")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Clase base Marino
class Marino():
    def hablar(self):
        print("Hola soy un animal marino!")

class Pulpo(Marino):
    def hablar(self):
        print("Hola soy un animal marino!")

class Foca(Marino):
    def hablar(self, mensaje):
        self.mensaje = mensaje
        print("Hola soy un animal marino!")

marino = Marino()
marino.hablar()

pulpo = Pulpo()
pulpo.hablar()

foca = Foca()
foca.hablar("Hola soy una foca!")
