# Sistema de Gestión de Mascotas

Este repositorio contiene la tarea práctica enfocada en el análisis y desarrollo de soluciones utilizando dos paradigmas de programación distintos: Programación Tradicional y Programación Orientada a Objetos (POO).

## Información del Estudiante
* **Nombre Completo:** Samuel Elias Bonilla Erraez
* **Institución:** Universidad Estatal Amazónica

---

## Descripción de los Programas Desarrollados

### 1. Programación Tradicional (`programacion_tradicional`)
Consiste en una solución estructurada donde no se emplean clases ni objetos. El flujo se controla mediante funciones específicas (`registrar_mascota` y `mostrar_informacion`) que manipulan variables nativas y capturan la información interactuando directamente con el usuario por medio del teclado.

### 2. Programación Orientada a Objetos (`programacion_poo`)
Consiste en una solución equivalente modularizada en dos archivos. Define un molde o clase llamado `Mascota` encargado de encapsular las características esenciales (atributos) y los comportamientos específicos (métodos como `mostrar_informacion()` y `hacer_sonido()`). La ejecución principal (`main.py`) se encarga de instanciar a los objetos concretos.

---

## Reflexión sobre las diferencias encontradas

1. **Organización del código:** En la programación tradicional, el código tiende a ser secuencial y los datos están separados de las funciones que los procesan. En la POO, los datos y el comportamiento se agrupan de forma lógica en una sola entidad (la clase), lo que facilita el orden.
2. **Reutilización y Escalabilidad:** Si el sistema de mascotas necesitara crecer (por ejemplo, agregar citas médicas o dueños), la POO permite expandir el código de forma mucho más limpia creando nuevas clases o heredando atributos, mientras que el enfoque tradicional requerir que creemos múltiples diccionarios o listas globales difíciles de mantener.
3. **Abstracción:** La POO permite pensar en el problema simulando objetos del mundo real, traduciendo directamente el concepto de "Mascota" al entorno de desarrollo de manera intuitiva.