# Oscar Daniel Alejandro Lopez Ramirez
# POO Python

import pyfiglet
from colorama import init, Fore, Style
init()
titulo = pyfiglet.figlet_format("Oscar")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Se define la clase llamada Alumno
class Alumno:
    def __init__(self, nombre, promedio):
        # Se crea un atributo llamado 'nombre' y se le asigna el valor recibido por parámetro
        self.nombre = nombre
        # Se crea un atributo llamado 'promedio' y se le asigna el valor recibido por parámetro
        self.promedio = promedio

    # Método para obtener el nombre del alumno (getter)
    def obtener_nombre(self):
        return self.nombre

    # Método para obtener el promedio del alumno (getter)
    def obtener_promedio(self):
        return self.promedio

    # Método para obtener el promedio del alumno (setter)
    def cambiar_promedio(self, nuevo_promedio):
        self.promedio = nuevo_promedio

    # Se solicita el usuario que ingrese el nombre del alumno, convirtiéndolo a float
    nombre_ingresado = float(input("Ingrese el nombre del alumno: "))

    # Se solicita el usuario que ingrese el promedio del alumno, convirtiéndolo a float
    promedio_ingresado = float(input("Ingrese el promedio del alumno: "))

    # Se crea un objeto de la clase Alumno con los datos ingresado por el usuario
    alumno1 = Alumno(nombre_ingresado, promedio_ingresado)

    # Se crea un objeto de la clase Alumno usando el método obtener_nombre()
    print("Nombre del alumno: ", alumno1.obtener_nombre())

    # Se crea un objeto de la clase Alumno usando el método obtener_Promedio()
    print("Promedio del alumno: ", alumno1.obtener_Promedio())

    # Se solicita un nuevo promedio del alumno para modificar el dato existente
    nuevo_promedio = float(input("ingrese un nuevo promedio para el alumno: "))

    #Se llama al método cambiar_promedio para actualizar el promedio del alumno
    alumno1.cambiar_promedio(nuevo_promedio)

    # Se muestra el nuevo promedio actualizado
    print("Nuevo promedio actualizado:", alumno1.obtener_promedio())

