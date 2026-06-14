def registrar_mascota():
    #Función para solicitar los datos de la mascota por teclado.
    #Retorna un diccionario con la información recolectada.

    print("--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")
    #Guardamos los datos en un diccionario
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    return mascota

#Función que recibe los datos de una mascota y los muestra de forma organizada en la consola.

def mostrar_informacion(mascota):
    print("\n=================================")
    print("      INFORMACIÓN DE LA MASCOTA  ")
    print("=================================")
    print(f"Nombre:  {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad:    {mascota['edad']} años")
    print("=================================\n")

# Bloque principal de ejecución
if __name__ == "__main__":
    # Llamamos a la función de registro
    nueva_mascota = registrar_mascota()
    # Llamamos a la función para mostrar los datos
    mostrar_informacion(nueva_mascota)