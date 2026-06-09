# Oscar Daniel Alejandro Lopez Ramirez
# POO Python

import pyfiglet
from colorama import init, Fore, Style
init()
titulo = pyfiglet.figlet_format("Oscar")
print(Fore.BLUE + titulo + Style.RESET_ALL)

class Calculadora():
    def __init__(self, num1, num2):
        self._num1 = num1 # Almacena el primer número
        self._num2 = num2  # Almacena el segundo número

    def suma(self):
        resultado = self._num1 + self._num2 # Suma los dos números
        print(f"El resultado de la suma es: {self._num1} + {self._num2} = {resultado}")

    def resta(self):
        resultado = self._num1 - self._num2  # Resta los dos números
        print(f"El resultado de la suma es: {self._num1} - {self._num2} = {resultado}")

    def division(self):
        resultado = self._num1 // self._num2  # division los dos números
        print(f"El resultado de la suma es: {self._num1} // {self._num2} = {resultado}")

    def multiplicacion(self):
        resultado = self._num1 * self._num2  # Multiplicacion los dos números
        print(f"El resultado de la suma es: {self._num1} * {self._num2} = {resultado}")

    # Crear objetos y realizar operaciones
operacion = Calculadora( 32, 4)
operacion.suma()

operacion = Calculadora(84, 29)
operacion.resta()

operacion = Calculadora(123, 3)
operacion.division()

operacion = Calculadora(10, 23)
operacion.multiplicacion()



