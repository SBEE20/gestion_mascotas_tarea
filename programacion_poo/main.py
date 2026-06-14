# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

if __name__ == "__main__":
    print("--- Gestión de Mascotas (Enfoque POO) ---\n")

    # Creación e instanciación del primer objeto Mascota
    mascota1 = Mascota("Thor", "Perro", 3)

    # Creación e instanciación del segundo objeto Mascota
    mascota2 = Mascota("Misha", "Gato", 2)

    # Ejecución de los métodos definidos para el objeto 1
    print("[Datos Objeto 1]")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    print("-" * 40)

    # Ejecución de los métodos definidos para el objeto 2
    print("[Datos Objeto 2]")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()