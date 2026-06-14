class Mascota:

    #Clase que representa a una Mascota.
    #Aplica el concepto de abstracción al modelar únicamente las características
    #esenciales del problema real (nombre, especie, edad).


    def __init__(self, nombre, especie, edad):

#Método constructor para inicializar los atributos de la mascota.

        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):

#Método para imprimir de forma organizada los atributos del objeto.

        print(f"Mascota: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self):

     #Método que simula el sonido que realiza la mascota según su especie.

        especie_clean = self.especie.lower()
        if "perro" in especie_clean:
            print(f"{self.nombre} dice: Guau guau")
        elif "gato" in especie_clean:
            print(f"{self.nombre} dice: Miau miau")
        else:
            print(f"{self.nombre} hace un sonido característico de su especie.")